"""Corte guiado pela energia da voz (não corta fim de palavra e descarta estalos colados na palavra).
uso: python recorte.py <zip> bruto_limpo.mp4 palavras.json corte.mp4 palavras_corte.json"""
import sys, json, subprocess
import numpy as np
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import ferramentas as FT
video, palavras, saida, psaida = sys.argv[2:6]
pal = json.loads(Path(palavras).read_text(encoding="utf-8"))
manter, rep = FT.trechos(pal)
SR, HOP = 16000, 160                     # janelas de 10 ms
a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                 capture_output=True, check=True).stdout, np.float32)
n = len(a) // HOP
env = 20 * np.log10(np.sqrt((a[:n * HOP].reshape(n, HOP) ** 2).mean(1)) + 1e-9)
env = np.convolve(env, np.ones(3) / 3, "same")
D = len(a) / SR
THR = max(float(np.percentile(env, 20)) + 8, -45.0)   # piso de ruído + 8 dB (mín. -45)
# trechos com voz (energia acima do limiar), unindo buracos < 0,12 s
voz = env > THR
runs, k = [], 0
while k < n:
    if voz[k]:
        j = k
        while j < n and voz[j]: j += 1
        if runs and k - runs[-1][1] < 12: runs[-1][1] = j
        else: runs.append([k, j])
        k = j
    else:
        k += 1
runs = [(a0 / 100, b0 / 100) for a0, b0 in runs if b0 - a0 >= 4]
# fica só a voz que cai nas palavras mantidas (hesitação e frase repetida ficam de fora)
spans = [(w["s"], w["e"]) for w in manter]
keep = [r for r in runs if any(min(r[1], e) - max(r[0], s) > 0.03 for s, e in spans)]
segs = []
for r0, r1 in keep:
    a0, b0 = max(0, r0 - 0.04), min(D, r1 + 0.09)
    if segs and a0 - segs[-1][1] <= 0.22:
        segs[-1][1] = b0
    else:
        if segs and a0 < segs[-1][1]: a0 = segs[-1][1]
        segs.append([a0, b0])
def novo_t(t):
    acc = 0.0
    for a0, b0, *_ in segs:
        if t < a0: return acc
        if t <= b0: return acc + t - a0
        acc += b0 - a0
    return acc
ws = [dict(w=w["w"], s=w["s"], e=w["e"], S=w["s"], E=w["e"]) for w in manter]
segs = [[a0, b0, []] for a0, b0 in segs]
filt, pares, t0, novas = [], [], 0.0, []
for k, (ini, fim, wl) in enumerate(segs):
    filt.append(f"[0:v]trim={ini:.3f}:{fim:.3f},setpts=PTS-STARTPTS[v{k}]")
    filt.append(f"[0:a]atrim={ini:.3f}:{fim:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={max(0, fim - ini - 0.03):.3f}:d=0.03[a{k}]")
    pares.append(f"[v{k}][a{k}]")
    t0 += fim - ini
filt.append("".join(pares) + f"concat=n={len(segs)}:v=1:a=1[vc][ac]")
filt.append("[vc]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,format=yuv420p[vo]")
sc = Path(saida).with_suffix(".filtro.txt"); sc.write_text(";\n".join(filt), encoding="utf-8")
FT.rodar(["ffmpeg", "-v", "error", "-y", "-threads", "2", "-i", video, "-filter_complex_script", str(sc), "-map", "[vo]", "-map", "[ac]",
          "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-c:a", "aac", "-b:a", "256k", saida])
novas = [dict(w=w["w"], s=round(novo_t(w["s"]), 3), e=round(max(novo_t(w["e"]), novo_t(w["s"]) + 0.05), 3)) for w in manter]
Path(psaida).write_text(json.dumps(novas, ensure_ascii=False), encoding="utf-8")
print(f"limiar {THR:.1f} dB; {len(segs)} trechos; {D:.1f}s -> {t0:.1f}s")
print("cortes:", " ".join(f"{a0:.2f}-{b0:.2f}" for a0, b0, _ in segs))
