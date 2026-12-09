"""Estilo Cinema + WhatsApp por cima do receitas.py (legenda 'impacto' Anton com cor verde).
Peças novas: kin (título que bate na tela), whats (conversa de WhatsApp), botao (botão verde pulsando).
uso: python estilo_cinema.py <zip> <fontes_extra> compor plano.json"""
import sys, math
from pathlib import Path
sys.path.insert(0, sys.argv[1]); FX = Path(sys.argv[2])
import receitas as R
from PIL import ImageFont, ImageDraw
S = R.S
VERDE, ESCURO, BOLHA_IN, BOLHA_OUT, HEAD = "#25D366", "#0B141A", "#202C33", "#005C4B", "#1F2C34"
_f = {}
def F(nome, px, peso=None):
    k = (nome, px, peso)
    if k not in _f:
        f = ImageFont.truetype(str(FX / "Montserrat.ttf") if nome == "mont" else str(R.AQUI / "fontes" / "Anton-Regular.ttf"), px * S)
        if peso:
            try: f.set_variation_by_axes([peso])
            except Exception: pass
        _f[k] = f
    return _f[k]
L = R.larg

def p_kin(l1, l2="", cor2=VERDE, **_):
    W = 800
    def fit(t, px):
        while px > 40 and L(t, F("anton", px)) > 760: px -= 4
        return F("anton", px), px
    f1, p1 = fit(l1.upper(), 104); f2, p2 = fit(l2.upper(), 124) if l2 else (None, 0)
    H = int(p1 * 1.15 + (p2 * 1.15 if l2 else 0) + 30)
    def quadro(t, D):
        sai = min(1, (D - t) / 0.15)
        base = R.Tela(W, H).pronto()
        for i, (txt, f, px, cor, atraso) in enumerate([(l1.upper(), f1, p1, "#FFFFFF", 0.0)] + ([(l2.upper(), f2, p2, cor2, 0.12)] if l2 else [])):
            q = (t - atraso) / 0.16
            if q <= 0: continue
            esc = 1.45 - 0.45 * R.ease(q) if q < 1 else 1.0
            treme = 4 * math.sin(t * 90) if 0.16 < t - atraso < 0.3 else 0
            lh = int(px * 1.15)
            tl = R.Tela(W, lh + 10)
            tl.d.text((W / 2 * S + 7 * S, (lh / 2 + 7) * S), txt, font=f, fill=(0, 0, 0, 200), anchor="mm")
            tl.d.text((W / 2 * S, lh / 2 * S), txt, font=f, fill=R.rgb(cor), anchor="mm", stroke_width=3 * S, stroke_fill=R.rgb("#000000"))
            y0 = 0 if i == 0 else int(p1 * 1.15)
            base.alpha_composite(R.move(tl.pronto(), esc=esc, dx=treme, alfa=min(1, q) * sai), (0, y0))
        return base
    return (W, H), quadro

def p_whats(msg_in, msg_out, **_):
    W, H = 800, 470
    fm = F("mont", 34, 600); fn = F("mont", 36, 800); fs = F("mont", 26, 500)
    def bolha(tela, x, y, texto, cor, direita, larg_max=560):
        linhas = R.quebra(texto, fm, larg_max)
        bw = max(L(l, fm) for l in linhas) + 48; bh = 46 * len(linhas) + 30
        x0 = x - bw if direita else x
        tela.d.rounded_rectangle([int(x0 * S), int(y * S), int((x0 + bw) * S), int((y + bh) * S)], radius=18 * S, fill=R.rgb(cor))
        for i, l in enumerate(linhas):
            tela.texto(x0 + 24, y + 38 + i * 46, l, fm, "#E9EDEF", "lm")
        return bh
    def quadro(t, D):
        p = R.ease(t / 0.3); sai = min(1, (D - t) / 0.2)
        tela = R.Tela(W, H)
        tela.d.rounded_rectangle([int(10 * S), int(10 * S), int((W - 10) * S), int((H - 10) * S)], radius=34 * S, fill=R.rgb(ESCURO), outline=R.rgb("#2A3942"), width=3 * S)
        tela.d.rounded_rectangle([int(10 * S), int(10 * S), int((W - 10) * S), int(120 * S)], radius=34 * S, fill=R.rgb(HEAD))
        tela.d.rectangle([int(10 * S), int(80 * S), int((W - 10) * S), int(120 * S)], fill=R.rgb(HEAD))
        tela.d.ellipse([int(36 * S), int(30 * S), int(106 * S), int(100 * S)], fill=R.rgb(VERDE))
        tela.texto(71, 66, "R", F("mont", 40, 900), "#FFFFFF", "mm")
        tela.texto(126, 50, "Ricardo Alexandre", fn, "#E9EDEF", "lm")
        tela.texto(126, 90, "online", fs, VERDE, "lm")
        if t > 0.35:
            if t < 0.95:   # digitando...
                tela.d.rounded_rectangle([int(36 * S), int(150 * S), int(156 * S), int(206 * S)], radius=18 * S, fill=R.rgb(BOLHA_IN))
                for k in range(3):
                    a = 0.4 + 0.6 * abs(math.sin(t * 8 + k))
                    tela.d.ellipse([int((62 + k * 30) * S), int(170 * S), int((78 + k * 30) * S), int(186 * S)], fill=R.rgb("#8696A0", int(255 * a)))
            else:
                bolha(tela, 36, 150, msg_in, BOLHA_IN, False)
        if t > 1.5:
            bolha(tela, W - 36, 300, msg_out, BOLHA_OUT, True)
        return R.move(tela.pronto(), dy=120 * (1 - p), alfa=p * sai)
    return (W, H), quadro

def p_botao(txt="Chama no WhatsApp", **_):
    W, H = 800, 170
    f = F("mont", 42, 850)
    def quadro(t, D):
        p = R.ease(t / 0.3); pul = 1 + 0.045 * math.sin(t * 7) if t > 0.4 else 1
        tela = R.Tela(W, H)
        bw = L(txt.upper(), f) + 150
        x0 = (W - bw) / 2
        tela.d.rounded_rectangle([int((x0 + 6) * S), int(26 * S), int((x0 + bw + 6) * S), int(146 * S)], radius=60 * S, fill=(0, 0, 0, 150))
        tela.d.rounded_rectangle([int(x0 * S), int(20 * S), int((x0 + bw) * S), int(140 * S)], radius=60 * S, fill=R.rgb(VERDE))
        tela.d.ellipse([int((x0 + 26) * S), int(42 * S), int((x0 + 102) * S), int(118 * S)], outline=R.rgb("#FFFFFF"), width=6 * S)
        tela.d.polygon([int(v * S) for v in (x0 + 34, 118, x0 + 46, 100, x0 + 58, 110)], fill=R.rgb("#FFFFFF"))
        tela.texto(x0 + 126, 82, txt.upper(), f, "#FFFFFF", "lm")
        return R.move(tela.pronto(), esc=(0.6 + 0.4 * p) * pul, alfa=p)
    return (W, H), quadro

import numpy as _np
from PIL import Image as _Im
def p_luz(**_):
    W, H = 1080, 1920
    yy, xx = _np.mgrid[0:H:4, 0:W:4]
    def quadro(t, D):
        k = math.sin(math.pi * min(1, t / D)); cx, cy = 200 + 700 * t / D, 500 + 300 * t / D
        g = _np.exp(-(((xx - cx) / 420) ** 2 + ((yy - cy) / 620) ** 2)) * 160 * k
        a = _Im.fromarray(g.astype(_np.uint8), "L").resize((W, H), _Im.BILINEAR)
        im = _Im.new("RGBA", (W, H), (255, 150, 60, 0)); im.putalpha(a); return im
    return (W, H), quadro
R.TIPOS.update(kin=p_kin, whats=p_whats, botao=p_botao, luz=p_luz); R.POS.update(luz=(0,0)); R.DUR.update(luz=0.6)
R.POS.update(kin=(140, 250), whats=(140, 1000), botao=(140, 1300))
R.DUR.update(kin=1.6, whats=3.0, botao=3.0)
if __name__ == "__main__":
    R.compor(sys.argv[4])
