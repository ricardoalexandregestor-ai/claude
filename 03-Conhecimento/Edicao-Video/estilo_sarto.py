"""Estilo Sarto ("Carta Náutica") — Reels da Sarto Oficial (inglês marítimo/offshore). Motor independente: só ffmpeg + Pillow + numpy.
Identidade: azul Sarto #164194, laranja #EC6608, areia #EBE1BF; Lora Bold (títulos, termos em inglês) + Montserrat (legenda, etiquetas);
cortes diagonais e rosa dos ventos do manual da marca. Nada de dourado (AJ) nem azul-gelo (JR).

Peças (todas no plano JSON, tempos em segundos do vídeo já cortado):
  titulo   {kicker, titulo, s, e}            kicker em Montserrat espaçado + título Lora caixa alta com fio laranja (topo, y 250)
  termo    [{en, pt, s, e, y?}]              cartão areia: termo em inglês (Lora azul) + tradução (Montserrat) + aba laranja "TERMO"
  nome     {nome, cargo, s, e, y?}           lower-third: placa azul com corte diagonal, faixa laranja, nome areia + cargo branco
  palavras [{w, s, e, en?, quebra?}]         legenda: até 4 palavras; a falada numa pílula laranja; palavra em inglês em Lora itálico areia
  traducao [{s, e, txt}]                     linha pequena em areia abaixo da legenda (legenda dupla, para áudio em inglês)
  marca    true                              símbolo (bolha + rosa dos ventos) branco 55% no topo direito
  final    {dur, kicker, cta, sub}           cartão final: fundo azul, faixas diagonais laranja/areia, logo, CTA de matrícula
uso:
  python estilo_sarto.py <kit> <fontes> compor plano.json saida.mp4
  python estilo_sarto.py <kit> <fontes> capa frame.png saida.jpg 'kicker' 'LINHA 1' 'DESTAQUE' [zoom] [cx] [cy]
<kit> = pasta com simbolo_branco.png, logo_v_areia.png, logo_h_branco.png (extraídos do zip da logo com alfa).
"""
import sys, json, math, subprocess
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

KIT, FX = Path(sys.argv[1]), Path(sys.argv[2])
W, H, FPS = 1080, 1920, 30
AZUL, AZUL_ESC, LARANJA, AREIA, BRANCO = (22, 65, 148), (9, 30, 74), (236, 102, 8), (235, 225, 191), (250, 248, 242)
_f = {}
def F(nome, px, peso):
    k = (nome, px, peso)
    if k not in _f:
        arq = {"lora": "Lora[wght].ttf", "lorai": "Lora-Italic[wght].ttf", "mont": "Montserrat.ttf"}[nome]
        f = ImageFont.truetype(str(FX / arq), px)
        try: f.set_variation_by_axes([peso])
        except Exception: pass
        _f[k] = f
    return _f[k]
def ease(p): p = min(max(p, 0), 1); return 1 - (1 - p) ** 3
def janela(t, s, e, ent=0.35, sai=0.25):   # 0→1 na entrada, 1→0 na saída
    if t < s or t > e: return 0.0
    return min(ease((t - s) / ent), ease((e - t) / sai))
def larg(d, txt, f, track=0): return d.textlength(txt, font=f) + track * max(len(txt) - 1, 0)
def texto_esp(d, x, y, txt, f, cor, track, anc="m"):
    w = larg(d, txt, f, track); cx = x - w / 2 if anc == "m" else x
    for c in txt:
        d.text((cx, y), c, font=f, fill=cor, anchor="lm"); cx += d.textlength(c, font=f) + track
def sombra(camada, blur=12, alfa=150, off=5):
    a = np.asarray(camada)[..., 3].astype(np.float32) * alfa / 255
    sh = Image.fromarray(a.astype(np.uint8), "L").filter(ImageFilter.GaussianBlur(blur))
    out = Image.new("RGBA", camada.size, (0, 0, 0, 0)); out.paste((4, 12, 30, 255), (off, off), sh)
    out.alpha_composite(camada); return out
def com_alfa(img, a):
    if a >= 1: return img
    arr = np.asarray(img).copy(); arr[..., 3] = (arr[..., 3] * a).astype(np.uint8); return Image.fromarray(arr, "RGBA")
def diag(d, x0, y0, x1, y1, cor, inc=0.32):  # paralelogramo com corte diagonal (assinatura do manual)
    k = (y1 - y0) * inc
    d.polygon([(x0 + k, y0), (x1, y0), (x1 - k, y1), (x0, y1)], fill=cor)
def rosa(d, cx, cy, r, cor, centro=None):   # rosa dos ventos de 8 pontas (desenho do símbolo)
    for i in range(8):
        a = i * math.pi / 4; rr = r if i % 2 == 0 else r * 0.55; w = r * (0.16 if i % 2 == 0 else 0.12)
        p = [(cx + rr * math.sin(a), cy - rr * math.cos(a)), (cx + w * math.sin(a + math.pi / 2), cy - w * math.cos(a + math.pi / 2)),
             (cx, cy), (cx + w * math.sin(a - math.pi / 2), cy - w * math.cos(a - math.pi / 2))]
        d.polygon(p, fill=cor)
    if centro: d.ellipse([cx - r * .09, cy - r * .09, cx + r * .09, cy + r * .09], fill=centro)

# ---------- peças ----------
def p_titulo(t, P):
    a = janela(t, P["s"], P["e"], 0.45, 0.3)
    if a <= 0: return None
    L = Image.new("RGBA", (W, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    texto_esp(d, W / 2, 60, P["kicker"].upper(), F("mont", 30, 700), AREIA, 7)
    f = F("lora", 92, 700); txt = P["titulo"].upper()
    while larg(d, txt, f) > 960: f = F("lora", f.size - 4, 700)
    d.text((W / 2, 165), txt, font=f, fill=BRANCO, anchor="mm")
    p = ease((t - P["s"] - 0.15) / 0.5); fw = 200 * p
    diag(d, W / 2 - fw, 238, W / 2 + fw, 250, LARANJA, 0.6)
    L = sombra(L); dy = int((1 - ease((t - P["s"]) / 0.45)) * 40)
    return com_alfa(L, a), (0, P.get("y", 190) + dy)

def p_termo(t, P):
    a = janela(t, P["s"], P["e"], 0.4, 0.3)
    if a <= 0: return None
    L = Image.new("RGBA", (W, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    fe = F("lora", 76, 700); fp = F("mont", 38, 600)
    en, pt = P["en"], P["pt"]
    while larg(d, en, fe) > 820: fe = F("lora", fe.size - 4, 700)
    while larg(d, pt, fp) > 820: fp = F("mont", fp.size - 2, 600)
    cw = max(larg(d, en, fe), larg(d, pt, fp) + 70) + 120; x0 = (W - cw) / 2; x1 = x0 + cw
    p = ease((t - P["s"]) / 0.4); x1a = x0 + (x1 - x0) * p
    diag(d, x0, 60, x1a, 290, AREIA + (245,), 0.12)
    diag(d, x0 + 10, 30, x0 + 210, 82, LARANJA, 0.4)
    texto_esp(d, x0 + 112, 56, "TERMO", F("mont", 26, 800), BRANCO, 5)
    if p > 0.6:
        d.text((W / 2, 150), en, font=fe, fill=AZUL, anchor="mm")
        pw = larg(d, pt, fp); rosa(d, W / 2 - pw / 2 - 34, 238, 15, LARANJA)
        d.text((W / 2 + 6, 238), pt, font=fp, fill=AZUL_ESC, anchor="mm")
    return com_alfa(sombra(L, 16, 120, 6), a), (0, P.get("y", 330))

def p_nome(t, P):
    a = janela(t, P["s"], P["e"], 0.4, 0.3)
    if a <= 0: return None
    L = Image.new("RGBA", (W, 220), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    fn, fc = F("lora", 56, 700), F("mont", 30, 600)
    w = max(larg(d, P["nome"].upper(), fn), larg(d, P["cargo"], fc)) + 120
    p = ease((t - P["s"]) / 0.45); x0 = -40 + (1 - p) * -w
    diag(d, x0, 40, x0 + w + 60, 190, AZUL + (235,), 0.3)
    diag(d, x0, 182, x0 + w * 0.7, 196, LARANJA, 0.6)
    d.text((x0 + 90, 92), P["nome"].upper(), font=fn, fill=AREIA, anchor="lm")
    d.text((x0 + 92, 150), P["cargo"], font=fc, fill=BRANCO, anchor="lm")
    return com_alfa(sombra(L, 10, 120, 4), a), (0, P.get("y", 1130))

def grupos(pal, mx=4):
    gs, g = [], []
    for w in pal:
        g.append(w)
        if len(g) >= mx or w.get("quebra") or w["w"].endswith((".", "?", "!", ",")): gs.append(g); g = []
    if g: gs.append(g)
    return gs

def p_legenda(t, G, trad, y=1390):
    g = next((g for g in G if g[0]["s"] - 0.05 <= t <= g[-1]["e"] + 0.25), None)
    if not g: return None
    L = Image.new("RGBA", (W, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    fpt, fen = F("mont", 64, 800), F("lorai", 70, 700)
    itens = []
    for w in g:
        f = fen if w.get("en") else fpt; txt = w["w"] if w.get("en") else w["w"].upper()
        itens.append((w, txt, f, larg(d, txt, f)))
    esp = 22; tot = sum(i[3] for i in itens) + esp * (len(itens) - 1)
    while tot > 980:
        fpt, fen = F("mont", fpt.size - 4, 800), F("lorai", fen.size - 4, 700)
        itens = [(w, txt, fen if w.get("en") else fpt, larg(d, txt, fen if w.get("en") else fpt)) for w, txt, _, _ in itens]
        tot = sum(i[3] for i in itens) + esp * (len(itens) - 1)
    x = (W - tot) / 2
    for w, txt, f, lw in itens:
        if t < w["s"] - 0.05: x += lw + esp; continue          # entra palavra a palavra
        sub = int((1 - ease((t - w["s"] + 0.05) / 0.18)) * 18)
        falada = w["s"] <= t <= w["e"] + 0.08
        if falada:
            d.rounded_rectangle([x - 14, 70 + sub, x + lw + 14, 150 + sub], 16, fill=LARANJA)
            d.text((x, 110 + sub), txt, font=f, fill=BRANCO, anchor="lm")
        else:
            cor = AREIA if w.get("en") else BRANCO
            d.text((x, 110 + sub), txt, font=f, fill=cor, anchor="lm", stroke_width=3, stroke_fill=(6, 16, 40))
        x += lw + esp
    tr = next((r for r in trad if r["s"] <= t <= r["e"]), None)
    if tr:
        ft = F("mont", 40, 600); txt = tr["txt"]
        while larg(d, txt, ft) > 940: ft = F("mont", ft.size - 2, 600)
        d.text((W / 2, 200), txt, font=ft, fill=AREIA, anchor="mm", stroke_width=3, stroke_fill=(6, 16, 40))
    return sombra(L, 8, 140, 3), (0, y)

_marca = {}
def p_marca():
    if "m" not in _marca:
        m = Image.open(KIT / "simbolo_branco.png").convert("RGBA"); m.thumbnail((112, 112), Image.LANCZOS)
        _marca["m"] = com_alfa(m, 0.55)
    return _marca["m"], (W - 112 - 56, 92)

def degrade():
    g = np.zeros((H, W, 4), np.uint8); y = np.arange(H)
    g[..., 3] = np.maximum(np.clip((520 - y) / 520, 0, 1) * 150, np.clip((y - 1150) / 770, 0, 1) ** 1.3 * 200)[:, None]
    g[..., 0], g[..., 1], g[..., 2] = 6, 16, 40
    return Image.fromarray(g, "RGBA")

def quadro_overlay(t, P, G, DEG):
    im = DEG.copy()
    pecas = []
    if P.get("titulo"): pecas.append(p_titulo(t, P["titulo"]))
    for tm in P.get("termo", []): pecas.append(p_termo(t, tm))
    if P.get("nome"): pecas.append(p_nome(t, P["nome"]))
    pecas.append(p_legenda(t, G, P.get("traducao", []), P.get("y_legenda", 1390)))
    if P.get("marca", True): pecas.append(p_marca())
    for pc in pecas:
        if pc: im.alpha_composite(pc[0], (int(pc[1][0]), int(pc[1][1])))
    return im

def cartao_final(t, D, P):
    im = Image.new("RGBA", (W, H), AZUL + (255,)); d = ImageDraw.Draw(im)
    # rumo: linhas finas de carta náutica
    for i in range(-6, 14):
        d.line([(i * 140, 0), (i * 140 + 900, H)], fill=(36, 82, 168), width=2)
    p = ease(t / 0.6)
    diag(d, -200, 1500 + (1 - p) * 500, W + 200, 1620 + (1 - p) * 500, LARANJA, -1.4)
    diag(d, -200, 1640 + (1 - p) * 600, W + 200, 1690 + (1 - p) * 600, AREIA, -1.4)
    logo = Image.open(KIT / "logo_v_areia.png").convert("RGBA"); logo.thumbnail((520, 600), Image.LANCZOS)
    s = 0.92 + 0.08 * ease((t - 0.1) / 0.7); lg = logo.resize((int(logo.width * s), int(logo.height * s)), Image.LANCZOS)
    im.alpha_composite(com_alfa(lg, ease((t - 0.1) / 0.5)), (int(W / 2 - lg.width / 2), int(330 + (1 - s) * 200)))
    a = ease((t - 0.45) / 0.5)
    if a > 0:
        L = Image.new("RGBA", (W, 520), (0, 0, 0, 0)); dl = ImageDraw.Draw(L)
        texto_esp(dl, W / 2, 40, P.get("kicker", "TURMAS 2027").upper(), F("mont", 32, 700), AREIA, 8)
        f = F("lora", 84, 700); txt = P.get("cta", "MATRÍCULAS ABERTAS").upper()
        while larg(dl, txt, f) > 940: f = F("lora", f.size - 4, 700)
        bw = larg(dl, txt, f) + 90
        diag(dl, W / 2 - bw / 2, 95, W / 2 + bw / 2, 225, LARANJA, 0.25)
        dl.text((W / 2, 160), txt, font=f, fill=BRANCO, anchor="mm")
        dl.text((W / 2, 300), P.get("sub", "Fale com a equipe no WhatsApp da bio"), font=F("mont", 38, 600), fill=BRANCO, anchor="mm")
        im.alpha_composite(com_alfa(L, a), (0, int(1010 + (1 - a) * 40)))
    return im

# ---------- render ----------
def ff(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)

def render_camadas(dur, fn, saida, alpha=True):
    pix = "rgba" if alpha else "rgb24"
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", pix, "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-c:v", "qtrle" if alpha else "libx264", *([] if alpha else ["-crf", "16", "-pix_fmt", "yuv420p"]), saida]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for k in range(int(round(dur * FPS))):
        im = fn(k / FPS); pr.stdin.write((im if alpha else im.convert("RGB")).tobytes())
    pr.stdin.close(); pr.wait()

def whoosh(saida, d=0.6):
    ff("-f", "lavfi", "-i", f"anoisesrc=d={d}:c=pink:a=0.5", "-af",
       f"highpass=f=300,lowpass=f=5000,afade=t=in:d={d*0.6}:curve=exp,afade=t=out:st={d*0.6}:d={d*0.4},volume=0.35,aformat=channel_layouts=stereo:sample_rates=48000", saida)

def compor(plano, saida):
    P = json.loads(Path(plano).read_text(encoding="utf-8")); tmp = Path(saida).with_suffix(""); tmp.mkdir(exist_ok=True)
    src, ini, fim = P["src"], P["ini"], P["fim"]; D = fim - ini
    zoom = P.get("zoom", 1.0); grade = P.get("cor", "eq=contrast=1.08:saturation=1.08:gamma=0.98,colorbalance=rs=0.03:bs=-0.02:rh=0.02,vignette=PI/5")
    vf = (f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},"
          f"scale=iw*{zoom}:-1,crop={W}:{H},{grade},fps={FPS},format=yuv420p")
    af = P.get("audio", "highpass=f=120,lowpass=f=7000,acompressor=threshold=-20dB:ratio=3,aformat=channel_layouts=stereo:sample_rates=48000")
    ff("-ss", str(ini), "-t", f"{D:.3f}", "-i", src, "-vf", vf, "-af", af, "-c:v", "libx264", "-crf", "14", "-preset", "fast",
       "-c:a", "pcm_s16le", str(tmp / "base.mov"))
    G = grupos(P.get("palavras", []), P.get("max_palavras", 4)); DEG = degrade()
    render_camadas(D, lambda t: quadro_overlay(t, P, G, DEG), str(tmp / "ov.mov"))
    ff("-i", str(tmp / "base.mov"), "-i", str(tmp / "ov.mov"), "-filter_complex", "[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[v]",
       "-map", "[v]", "-map", "0:a", "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-c:a", "pcm_s16le", str(tmp / "corpo.mov"))
    Fp = P.get("final")
    if not Fp:
        fonte = str(tmp / "corpo.mov"); total = D
    else:
        fd = Fp.get("dur", 2.4); xd = 0.45
        render_camadas(fd, lambda t: cartao_final(t, fd, Fp), str(tmp / "fim.mp4"), alpha=False)
        whoosh(str(tmp / "wh.wav"))
        ff("-i", str(tmp / "corpo.mov"), "-i", str(tmp / "fim.mp4"), "-f", "lavfi", "-t", str(fd), "-i", "anullsrc=r=48000:cl=stereo",
           "-i", str(tmp / "wh.wav"), "-filter_complex",
           f"[0:v][1:v]xfade=transition=diagtr:duration={xd}:offset={D - xd:.3f},format=yuv420p[v];"
           f"[0:a][2:a]acrossfade=d={xd}[a0];[3:a]adelay={int((D - xd - 0.25) * 1000)}|{int((D - xd - 0.25) * 1000)}[w];"
           f"[a0][w]amix=inputs=2:duration=first:normalize=0[a]",
           "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "14", "-c:a", "pcm_s16le", str(tmp / "junto.mov"))
        fonte = str(tmp / "junto.mov"); total = D + fd - xd
    ff("-i", fonte, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:v", "libx264", "-crf", "16", "-preset", "slow", "-profile:v", "high",
       "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", saida)
    print(f"ok {saida} ({total:.1f}s)")

def capa(frame, saida, kicker, l1, l2, zoom=1.0, cx=None, cy=None):
    im = Image.open(frame).convert("RGB"); z = float(zoom)
    s = max(W / im.width, H / im.height) * z; im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    cx = im.width // 2 if cx is None else int(float(cx) * s); cy = im.height // 2 if cy is None else int(float(cy) * s)
    x0 = min(max(cx - W // 2, 0), im.width - W); y0 = min(max(cy - H // 2, 0), im.height - H)
    im = im.crop((x0, y0, x0 + W, y0 + H)).convert("RGBA"); im.alpha_composite(degrade()); d = ImageDraw.Draw(im)
    m = Image.open(KIT / "logo_h_branco.png").convert("RGBA"); m.thumbnail((300, 120), Image.LANCZOS)
    im.alpha_composite(m, (int(W / 2 - m.width / 2), 90))
    texto_esp(d, W / 2, 1300, kicker.upper(), F("mont", 34, 700), AREIA, 8)
    f1 = F("lora", 116, 700)
    while larg(d, l1.upper(), f1) > 980: f1 = F("lora", f1.size - 4, 700)
    d.text((W / 2 + 4, 1420), l1.upper(), font=f1, fill=(4, 12, 30), anchor="mm"); d.text((W / 2, 1415), l1.upper(), font=f1, fill=BRANCO, anchor="mm")
    f2 = F("lorai", 100, 700)
    while larg(d, l2, f2) > 900: f2 = F("lorai", f2.size - 4, 700)
    bw = larg(d, l2, f2) + 110; diag(d, W / 2 - bw / 2, 1500, W / 2 + bw / 2, 1630, LARANJA, 0.25)
    d.text((W / 2, 1562), l2, font=f2, fill=BRANCO, anchor="mm")
    rosa(d, W / 2, 1720, 26, AREIA, LARANJA)
    im.convert("RGB").save(saida, quality=94); print("ok", saida)

if __name__ == "__main__":
    cmd = sys.argv[3]
    if cmd == "compor": compor(sys.argv[4], sys.argv[5])
    elif cmd == "capa": capa(*sys.argv[4:])
