"""Estilo Executivo Cinematográfico: preto/grafite + dourado, tipografia fina e elegante, sem adesivos.
Peças: palavra (palavra grande dourada com brilho), abertura (kicker serifado + título), servico (nº fino + fio + nome),
cta (chamada), brilho (faixa de luz passando), luz (vazamento de luz quente nas viradas). Legenda discreta (dourado sem caixa).
uso: python estilo_executivo.py <zip> <fontes_extra> compor plano.json"""
import sys, re, math
from pathlib import Path
sys.path.insert(0, sys.argv[1]); FX = Path(sys.argv[2])
import receitas as R
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S = R.S
GOLD, WHITE, GRAFITE = "#D9B26A", "#F5F3EE", "#12151B"
_f = {}
def F(nome, px, peso=None):
    k = (nome, px, peso)
    if k not in _f:
        f = ImageFont.truetype(str(FX / ("Montserrat.ttf" if nome == "mont" else "CormorantGaramond-Italic.ttf")), px * S)
        if peso:
            try: f.set_variation_by_axes([peso])
            except Exception: pass
        _f[k] = f
    return _f[k]
L = R.larg
ease = R.ease

def espaco(txt, f, track):  # largura com espaçamento entre letras
    return sum(L(c, f) for c in txt) + track * (len(txt) - 1)

def texto_esp(d, x, y, txt, f, cor, track, anc="m"):
    w = espaco(txt, f, track); cx = x - w / 2 if anc == "m" else x
    for c in txt:
        d.text((cx * S, y * S), c, font=f, fill=R.rgb(cor), anchor="lm"); cx += L(c, f) + track

def sombra(img, blur=10, alpha=170, off=4):
    a = np.asarray(img)[..., 3].astype(np.float32) * alpha / 255
    sh = Image.fromarray(a.astype(np.uint8), "L").filter(ImageFilter.GaussianBlur(blur))
    out = Image.new("RGBA", img.size, (0, 0, 0, 0)); out.paste((0, 0, 0, 255), (off, off), sh)
    out.alpha_composite(img); return out

def mascara_wipe(img, p):   # revela da esquerda para a direita
    if p >= 1: return img
    a = np.asarray(img).copy(); w = a.shape[1]; c = int(w * max(0, p))
    a[:, c:, 3] = 0; return Image.fromarray(a, "RGBA")

def p_palavra(txt, **_):
    W, H = 800, 260
    f = F("mont", 150, 900)
    while L(txt, f) > 740: f = F("mont", int(f.size / S) - 6, 900)
    def quadro(t, D):
        tela = R.Tela(W, H); p = ease(t / 0.35); track = 40 * (1 - p)
        texto_esp(tela.d, W / 2, H / 2, txt, f, GOLD, track)
        im = tela.pronto()
        # brilho passando
        x = -200 + (W + 400) * min(1, max(0, (t - 0.25) / 0.6))
        band = Image.new("L", (W, H), 0); ImageDraw.Draw(band).polygon([(x, 0), (x + 90, 0), (x + 30, H), (x - 60, H)], fill=180)
        band = band.filter(ImageFilter.GaussianBlur(18))
        a = np.asarray(im).astype(np.float32); b = np.asarray(band).astype(np.float32)[..., None] / 255
        a[..., :3] = a[..., :3] + (255 - a[..., :3]) * b * (a[..., 3:4] / 255)
        im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
        return R.move(sombra(im, 16, 200), esc=1.06 - 0.06 * p, alfa=p * min(1, (D - t) / 0.25))
    return (W, H), quadro

def p_abertura(kicker, titulo, **_):
    W, H = 800, 300
    fk, ft = F("serif", 70, 500), F("mont", 118, 800)
    while espaco(titulo.upper(), ft, 9) > 770: ft = F("mont", int(ft.size / S) - 4, 800)
    def quadro(t, D):
        tela = R.Tela(W, H)
        pk = ease(t / 0.3); pt = ease((t - 0.1) / 0.35); pl = ease((t - 0.3) / 0.4)
        tela.d.text((W / 2 * S, 70 * S), kicker, font=fk, fill=R.rgb("#E8C987", int(255 * pk)), anchor="mm")
        lay = R.Tela(W, H); texto_esp(lay.d, W / 2, 180, titulo.upper(), ft, WHITE, 3 + 6 * (1 - pt))
        tit = mascara_wipe(lay.pronto(), pt)
        base = tela.pronto(); base.alpha_composite(tit)
        d = ImageDraw.Draw(base); hw = 120 * pl
        d.rectangle([int(W / 2 - hw), 262, int(W / 2 + hw), 265], fill=R.rgb(GOLD))
        return R.move(sombra(base, 12, 190), alfa=min(1, (D - t) / 0.25))
    return (W, H), quadro

def p_servico(n, txt, total=6, **_):
    W, H = 800, 330
    fn, fx, fc = F("mont", 96, 250), F("mont", 64, 800), F("mont", 26, 600)
    pal = txt.upper().split(); linhas = [txt.upper()]
    if L(txt.upper(), fx) > 600:
        best = min(((max(L(" ".join(pal[:i]), fx), L(" ".join(pal[i:]), fx)), i) for i in range(1, len(pal))))
        linhas = [" ".join(pal[:best[1]]), " ".join(pal[best[1]:])]
    while max(L(l, fx) for l in linhas) > 600: fx = F("mont", int(fx.size / S) - 4, 800)
    def quadro(t, D):
        sai = min(1, (D - t) / 0.22)
        tela = R.Tela(W, H)
        pn = ease(t / 0.35); pl = ease((t - 0.1) / 0.4); pt = ease((t - 0.2) / 0.45)
        tela.d.text((40 * S, (60 - 20 * (1 - pn)) * S), f"{n:02d}", font=fn, fill=R.rgb(GOLD, int(255 * pn)), anchor="lm")
        texto_esp(tela.d, 210, 64, f"/ {total:02d}", fc, GOLD, 4, anc="l")
        base = tela.pronto(); d = ImageDraw.Draw(base)
        d.rectangle([44, 128, int(44 + 520 * pl), 131], fill=R.rgb(GOLD))
        lay = R.Tela(W, H)
        for i, l in enumerate(linhas):
            lay.d.text((44 * S, (190 + i * 74) * S), l, font=fx, fill=R.rgb(WHITE), anchor="lm")
        base.alpha_composite(mascara_wipe(lay.pronto(), pt))
        im = sombra(base, 12, 200)
        a = np.asarray(im).copy(); a[..., 3] = (a[..., 3] * sai).astype(np.uint8)
        return Image.fromarray(a, "RGBA")
    return (W, H), quadro

def p_cta(kicker, titulo, **_):
    W, H = 800, 290
    fk, ft = F("serif", 62, 500), F("mont", 84, 800)
    while L(titulo.upper(), ft) > 740: ft = F("mont", int(ft.size / S) - 4, 800)
    def quadro(t, D):
        tela = R.Tela(W, H)
        pk = ease(t / 0.45); pt = ease((t - 0.35) / 0.5); pl = ease((t - 0.7) / 0.5)
        tela.d.text((W / 2 * S, (70 + 15 * (1 - pk)) * S), kicker, font=fk, fill=R.rgb(GOLD, int(255 * pk)), anchor="mm")
        lay = R.Tela(W, H); lay.d.text((W / 2 * S, 175 * S), titulo.upper(), font=ft, fill=R.rgb(WHITE), anchor="mm")
        base = tela.pronto(); base.alpha_composite(mascara_wipe(lay.pronto(), pt))
        d = ImageDraw.Draw(base); hw = 160 * pl; d.rectangle([int(W / 2 - hw), 250, int(W / 2 + hw), 253], fill=R.rgb(GOLD))
        return R.move(sombra(base, 12, 200), alfa=min(1, (D - t) / 0.3))
    return (W, H), quadro

def p_brilho(**_):   # faixa de luz atravessando a tela (sobre o cartão da logo)
    W, H = 1080, 1920
    def quadro(t, D):
        x = -500 + 2100 * min(1, t / 1.1)
        m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).polygon([(x, 0), (x + 160, 0), (x - 240, H), (x - 400, H)], fill=110)
        m = m.filter(ImageFilter.GaussianBlur(40))
        im = Image.new("RGBA", (W, H), (255, 236, 200, 0)); im.putalpha(m); return im
    return (W, H), quadro

def p_luz(**_):    # vazamento de luz quente na virada de cena
    W, H = 1080, 1920
    yy, xx = np.mgrid[0:H:4, 0:W:4]
    def quadro(t, D):
        k = math.sin(math.pi * min(1, t / D))
        cx, cy = 200 + 700 * t / D, 500 + 300 * t / D
        g = np.exp(-(((xx - cx) / 420) ** 2 + ((yy - cy) / 620) ** 2)) * 150 * k
        a = Image.fromarray(g.astype(np.uint8), "L").resize((W, H), Image.BILINEAR)
        im = Image.new("RGBA", (W, H), (255, 170, 80, 0)); im.putalpha(a); return im
    return (W, H), quadro

R.TIPOS.update(palavra=p_palavra, abertura=p_abertura, servico=p_servico, cta=p_cta, brilho=p_brilho, luz=p_luz)
R.POS.update(palavra=(140, 830), abertura=(140, 1080), servico=(140, 1130), cta=(140, 1130), brilho=(0, 0), luz=(0, 0))
R.DUR.update(palavra=1.0, abertura=1.8, servico=1.8, cta=3.0, brilho=1.3, luz=0.6)

def gera_legenda(palavras, out, estilo="exec", cor_="gold", esconde=()):
    """Legenda animada: as palavras entram uma a uma (sobem e acendem), a falada fica dourada."""
    W, H = 800, 170
    f = F("mont", 60, 700)
    limpo = lambda t: re.sub(r"[.!?…,;:]+$", "", t)
    grupos = R.agrupa(palavras, 3, 720, f, False)
    n = int((palavras[-1]["e"] + 0.4) * R.FPS) + 1
    vazio = bytes(W * H * 4); cache = {}
    def estado(t):
        for gi, g in enumerate(grupos):
            ini = g[0]["s"] - 0.04
            nxt = grupos[gi + 1][0]["s"] - 0.04 if gi + 1 < len(grupos) else 1e9
            if ini <= t < min(g[-1]["e"] + 0.3, nxt):
                return gi
    def desenha(gi, t):
        g = grupos[gi]; ws = [limpo(w["w"]) for w in g]; esp = L(" ", f) + 6
        tot = sum(L(w, f) for w in ws) + esp * (len(ws) - 1); x = (W - tot) / 2
        tela = R.Tela(W, H)
        ativo = max((i for i, w in enumerate(g) if w["s"] - 0.04 <= t), default=0)
        for i, w in enumerate(ws):
            p = ease((t - (g[i]["s"] - 0.04)) / 0.16)
            if p > 0:
                cor = GOLD if i == ativo else WHITE
                c = R.rgb(cor, int(255 * min(1, p * 1.3)))
                tela.d.text((x * S, (H / 2 + 18 * (1 - p)) * S), w, font=f, fill=c, anchor="lm")
            x += L(w, f) + esp
        return sombra(tela.pronto(), 8, 220, 3).tobytes()
    def quadros():
        for k in range(n):
            t = k / R.FPS; gi = estado(t)
            if gi is None or any(a <= t < b for a, b in esconde): yield vazio; continue
            g = grupos[gi]
            animando = any(0 <= t - (w["s"] - 0.04) < 0.17 for w in g)
            chave = (gi, max((i for i, w in enumerate(g) if w["s"] - 0.04 <= t), default=-1))
            if animando: yield desenha(gi, t)
            else:
                if chave not in cache: cache.clear(); cache[chave] = desenha(gi, t)
                yield cache[chave]
    R.escreve(out, W, H, quadros())
    return dict(arquivo=str(out), w=W, h=H, dur=n / R.FPS)
R.gera_legenda = gera_legenda

if __name__ == "__main__":
    R.compor(sys.argv[4])
