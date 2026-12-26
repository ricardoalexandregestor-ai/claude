"""Monta um reel a partir de uma especificação JSON.
spec = {"saida": "...mp4", "trechos": [
   {"src": arquivo, "a": s, "b": s, "trans": "fade"|"slideleft"|..., "zoom": 1.0,
    "cobre": [{"src": arquivo, "em": s_no_trecho, "dur": s, "de": s_na_fonte (vídeo) | null (foto), "zoom": "in"|"out"}]}
 ], "T": 0.2}
O áudio é sempre o do trecho (a fala); "cobre" troca só a imagem (b-roll / foto / post).
Gera também <saida>.tempos.json com o início de cada trecho no vídeo final (para remontar a legenda).
"""
import json, subprocess, sys, tempfile
from pathlib import Path

spec = json.load(open(sys.argv[1]))
T = spec.get("T", 0.2)
tmp = Path(tempfile.mkdtemp())
AF = "highpass=f=80,afftdn=nf=-25,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,loudnorm=I=-16:TP=-1.5:LRA=9,aresample=48000"
FOTO = (".jpg", ".jpeg", ".png", ".JPG", ".PNG", ".JPEG")


def run(c):
    subprocess.run(c, check=True)


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)]))


def vf_cheio(zoom=1.0):
    z = f",scale=iw*{zoom}:ih*{zoom},crop=1080:1920" if zoom != 1.0 else ""
    return f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920{z},fps=30,format=yuv420p"


partes = []
for i, t in enumerate(spec["trechos"]):
    d = t["b"] - t["a"]
    a_wav = tmp / f"a{i}.wav"
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", str(t["a"]), "-to", str(t["b"]), "-i", t["src"], "-vn",
         "-af", AF + f",afade=t=in:d=0.03,afade=t=out:st={max(0, d - 0.06)}:d=0.06", "-ac", "2", "-c:a", "pcm_s16le", str(a_wav)])
    base = tmp / f"v{i}.mp4"
    if t.get("video"):        # imagem já pronta (ex.: recorte composto)
        run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", t["video"], "-t", str(d), "-vf", "fps=30,format=yuv420p,tpad=stop_mode=clone:stop_duration=2",
             "-t", str(d), "-an", "-c:v", "libx264", "-preset", "fast", "-crf", "17", str(base)])
    else:
        run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", str(t["a"]), "-to", str(t["b"]), "-i", t["src"], "-an",
             "-vf", vf_cheio(t.get("zoom", 1.0)), "-c:v", "libx264", "-preset", "fast", "-crf", "17", str(base)])
    # coberturas
    for k, c in enumerate(t.get("cobre", [])):
        cv = tmp / f"c{i}_{k}.mp4"
        n = int(c["dur"] * 30)
        if c["src"].endswith(FOTO):
            zi = "min(zoom+0.0012,1.15)" if c.get("zoom", "in") == "in" else "if(eq(on,0),1.15,max(zoom-0.0012,1.0))"
            run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-loop", "1", "-i", c["src"], "-filter_complex",
                 f"[0]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,split[a][b];"
                 f"[b]boxblur=30:5[bg];[a]scale=1080:1920:force_original_aspect_ratio=decrease[fg];"
                 f"[bg][fg]overlay=(W-w)/2:(H-h)/2,scale=2160:3840,zoompan=z='{zi}':d={n}:s=1080x1920:fps=30:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)',format=yuv420p",
                 "-frames:v", str(n), "-c:v", "libx264", "-preset", "fast", "-crf", "18", str(cv)])
        else:
            zz = 1.08 if c.get("zoom") else 1.0
            run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", str(c.get("de", 0)), "-i", c["src"], "-t", str(c["dur"]), "-an",
                 "-vf", vf_cheio(zz), "-c:v", "libx264", "-preset", "fast", "-crf", "18", str(cv)])
        nb = tmp / f"v{i}_{k}.mp4"
        e0, e1 = c["em"], c["em"] + c["dur"]
        run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(base), "-i", str(cv), "-filter_complex",
             f"[1:v]setpts=PTS-STARTPTS+{e0}/TB[c];[0:v][c]overlay=0:0:enable='between(t,{e0},{e1})':eof_action=pass,format=yuv420p",
             "-c:v", "libx264", "-preset", "fast", "-crf", "17", str(nb)])
        base = nb
    s = tmp / f"s{i}.mp4"
    da = dur(a_wav)
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(base), "-i", str(a_wav), "-filter_complex",
         f"[0:v]tpad=stop_mode=clone:stop_duration=1,trim=0:{da},setpts=PTS-STARTPTS[v]", "-map", "[v]", "-map", "1:a",
         "-t", str(da), "-c:v", "libx264", "-preset", "fast", "-crf", "17", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", str(s)])
    partes.append((s, t.get("trans", "fade"), da))

cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y"]
for p, _, _ in partes:
    cmd += ["-i", str(p)]
fc, inicio = [], [0.0]
acc = partes[0][2]
vprev, aprev = "[0:v]", "[0:a]"
for i in range(1, len(partes)):
    tr = partes[i][1]
    tt = 0.04 if tr == "corte" else T
    vt = "fade" if tr == "corte" else tr
    off = acc - tt
    inicio.append(off)
    fc.append(f"{vprev}[{i}:v]xfade=transition={vt}:duration={tt}:offset={off:.3f}[v{i}]")
    fc.append(f"{aprev}[{i}:a]acrossfade=d={tt}:c1=tri:c2=tri[a{i}]")
    vprev, aprev = f"[v{i}]", f"[a{i}]"
    acc = acc + partes[i][2] - tt
cmd += ["-filter_complex", ";".join(fc), "-map", vprev, "-map", aprev, "-c:v", "libx264", "-preset", "fast", "-crf", "16",
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", spec["saida"]]
run(cmd)
json.dump({"inicio": inicio, "trechos": [{"src": t["src"], "a": t["a"], "b": t["b"]} for t in spec["trechos"]]},
          open(spec["saida"] + ".tempos.json", "w"))
print("ok", spec["saida"], round(dur(spec["saida"]), 2))
