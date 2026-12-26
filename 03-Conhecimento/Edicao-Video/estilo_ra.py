"""Estilo RA (azul-marinho + dourado, inspirado na referência) por cima do receitas.py da Fábrica.
uso: python estilo_ra.py <pasta_do_zip> <pasta_fontes_extra> compor plano.json
     python estilo_ra.py <zip> <fontes> peca TIPO 'json' out.mov
"""
import sys, json, re
from pathlib import Path
ZIP, FX = Path(sys.argv[1]), Path(sys.argv[2])
sys.path.insert(0, str(ZIP))
import receitas as R
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

S = R.S
NAVY, GOLD, WHITE, INK = "#06184A", "#EBC77E", "#FFFFFF", "#0B0D12"
R.CORES.update(navy=NAVY, gold=GOLD)
_f = {}
def F(nome, px, peso=None):
    k = (nome, px, peso)
    if k not in _f:
        arq = {"mont": FX / "Montserrat.ttf", "serif": FX / "CormorantGaramond-Italic.ttf"}[nome]
        f = ImageFont.truetype(str(arq), px * S)
        if peso:
            try: f.set_variation_by_axes([peso])
            except Exception: pass
        _f[k] = f
    return _f[k]
L = R.larg
ease = R.ease

def sombra_texto(tela, x, y, t, f, fill, anc="mm", off=4, blur=6, alpha=150):
    """texto com sombra suave (desenha a sombra numa camada borrada)."""
    lay = Image.new("RGBA", tela.im.size, (0, 0, 0, 0))
    ImageDraw.Draw(lay).text(((x + off) * S, (y + off) * S), t, font=f, fill=(0, 0, 0, alpha), anchor=anc)
    lay = lay.filter(ImageFilter.GaussianBlur(blur * S))
    tela.im.alpha_composite(lay)
    tela.d = ImageDraw.Draw(tela.im)
    tela.d.text((x * S, y * S), t, font=f, fill=R.rgb(fill), anchor=anc)

def ajusta(txt, nome, peso, maxpx, maxw):
    px = maxpx
    while px > 30 and L(txt, F(nome, px, peso)) > maxw:
        px -= 3
    return F(nome, px, peso), px

# ── título da referência: linha pequena em serifa itálica + título grande em caixa alta + fio dourado
def p_titulo(titulo, kicker="", fundo=False, **_):
    W = 800
    titulo = titulo.upper()
    fT, pxT = ajusta(titulo, "mont", 800, 92, 760)
    linhas = [titulo]
    if L(titulo, F("mont", 92, 800)) > 760 and len(titulo.split()) > 1:   # quebra em 2 linhas se for longo
        ps = titulo.split(); best = None
        for i in range(1, len(ps)):
            a, b = " ".join(ps[:i]), " ".join(ps[i:])
            m = max(L(a, F("mont", 92, 800)), L(b, F("mont", 92, 800)))
            if best is None or m < best[0]: best = (m, a, b)
        linhas = [best[1], best[2]]
        fT, pxT = ajusta(max(linhas, key=lambda s: L(s, F("mont", 92, 800))), "mont", 800, 92, 760)
    fK = F("serif", 64, 600)
    kh = 74 if kicker else 0
    lh = pxT * 1.08
    H = int(kh + lh * len(linhas) + 40)
    def quadro(t, D):
        sai = min(1, (D - t) / R.SAI)
        tela = R.Tela(W, H)
        if fundo:   # placa azul translúcida atrás do título (leitura sobre fundo movimentado)
            pf = ease(t / 0.3)
            larg_max = max(L(ln, fT) for ln in linhas)
            larg_max = max(larg_max, L(kicker, fK) if kicker else 0) + 80
            x0 = (W - larg_max) / 2
            tela.d.rounded_rectangle([int(x0 * S), int(2 * S), int((x0 + larg_max) * S), int((H - 8) * S)], radius=22 * S,
                                     fill=R.rgb(NAVY, int(175 * pf)))
        base = tela.pronto()
        if kicker:
            pk = ease(t / 0.35)
            tk = R.Tela(W, kh)
            sombra_texto(tk, W / 2, kh / 2, kicker, fK, GOLD, alpha=170)
            base.alpha_composite(R.move(tk.pronto(), dy=-14 * (1 - pk), alfa=pk), (0, 0))
        for i, ln in enumerate(linhas):
            p = ease((t - 0.12 - 0.1 * i) / 0.35)
            if p <= 0: continue
            tl = R.Tela(W, int(lh + 10))
            sombra_texto(tl, W / 2, (lh + 10) / 2, ln, fT, WHITE, alpha=190)
            im = R.move(tl.pronto(), esc=0.9 + 0.1 * p, dy=26 * (1 - p), alfa=p)
            base.alpha_composite(im, (0, int(kh + i * lh)))
        # fio dourado que se desenha
        v = ease((t - 0.4) / 0.4)
        if v > 0:
            d = ImageDraw.Draw(base)
            y = int(kh + lh * len(linhas) + 14)
            hw = 90 * v
            d.rounded_rectangle([int(W / 2 - hw), y, int(W / 2 + hw), y + 6], radius=3, fill=R.rgb(GOLD))
        a = np.asarray(base).copy(); a[..., 3] = (a[..., 3] * sai).astype(np.uint8)
        return Image.fromarray(a, "RGBA")
    return (W, H), quadro

# ── etiquetas brancas arredondadas (pílulas), uma embaixo da outra
def p_pilulas(itens, tempos=None, icones=None, px=40, **_):
    W = 800
    f = F("mont", px, 750)
    PH, GAP = int(78 * px / 40), int(18 * px / 40)
    H = int(len(itens) * (PH + GAP) + 20)
    ts = tempos or [0.1 + 0.5 * i for i in range(len(itens))]
    def quadro(t, D):
        sai = min(1, (D - t) / R.SAI)
        base = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        for i, it in enumerate(itens):
            p = ease((t - ts[i]) / 0.25)
            if p <= 0: continue
            txt = it.upper()
            ic = (icones or [None] * len(itens))[i]
            tw = L(txt, f) + 70 + (PH * 0.7 + 8 if ic else 0)
            tl = R.Tela(W, PH + 14)
            x = (W - tw) / 2
            tl.d.rounded_rectangle([int((x + 3) * S), int(9 * S), int((x + tw + 3) * S), int((PH + 9) * S)], radius=PH / 2 * S, fill=(0, 0, 0, 90))
            tl.d.rounded_rectangle([int(x * S), int(4 * S), int((x + tw) * S), int((PH + 4) * S)], radius=PH / 2 * S, fill=R.rgb(WHITE), outline=R.rgb(GOLD), width=3 * S)
            if ic:
                r = PH * 0.35; k = r / 27; cx, cy = x + 12 + r, 4 + PH / 2
                tl.d.ellipse([int((cx - r) * S), int((cy - r) * S), int((cx + r) * S), int((cy + r) * S)], fill=R.rgb(NAVY))
                g = R.rgb(GOLD); lw = int(6 * k * S)
                if ic == "check":
                    tl.d.line([(cx - 12 * k) * S, cy * S, (cx - 3 * k) * S, (cy + 10 * k) * S, (cx + 13 * k) * S, (cy - 10 * k) * S], fill=g, width=lw, joint="curve")
                elif ic == "x":
                    tl.d.line([(cx - 10 * k) * S, (cy - 10 * k) * S, (cx + 10 * k) * S, (cy + 10 * k) * S], fill=g, width=lw)
                    tl.d.line([(cx - 10 * k) * S, (cy + 10 * k) * S, (cx + 10 * k) * S, (cy - 10 * k) * S], fill=g, width=lw)
                else:
                    tl.texto(cx, cy + 1, "!", F("mont", 40, 900), GOLD, "mm")
                tl.texto(x + 12 + 2 * r + 18, 4 + PH / 2 + 1, txt, f, NAVY, "lm")
            else:
                tl.texto(W / 2, 4 + PH / 2 + 1, txt, f, NAVY, "mm")
            esc = 0.6 + 0.48 * ease(p / 0.7) if p < 0.7 else 1.0
            base.alpha_composite(R.move(tl.pronto(), esc=min(esc, 1.06), alfa=p), (0, int(i * (PH + GAP))))
        a = np.asarray(base).copy(); a[..., 3] = (a[..., 3] * sai).astype(np.uint8)
        return Image.fromarray(a, "RGBA")
    return (W, H), quadro

# ── tarja com nome (lower third), azul-marinho com nome dourado
def p_nome(nome, cargo="", **_):
    W, H = 800, 150
    fn, fc = F("mont", 44, 800), F("serif", 38, 500)
    def quadro(t, D):
        p = ease(t / 0.4)
        tela = R.Tela(W, H)
        bw = max(L(nome.upper(), fn), L(cargo, fc)) + 70
        tela.d.rounded_rectangle([0, int(10 * S), int(bw * S), int(132 * S)], radius=12 * S, fill=R.rgb(NAVY, 235))
        tela.d.rectangle([0, int(10 * S), int(10 * S), int(132 * S)], fill=R.rgb(GOLD))
        tela.texto(36, 52, nome.upper(), fn, GOLD, "lm")
        tela.texto(36, 102, cargo, fc, WHITE, "lm")
        return R.move(tela.pronto(), dx=-120 * (1 - p), alfa=p * min(1, (D - t) / R.SAI))
    return (W, H), quadro

R.TIPOS.update(titulo=p_titulo, pilulas=p_pilulas, nome=p_nome)
R.POS.update(titulo=(140, 240), pilulas=(140, 1100), nome=(140, 1110))
R.DUR.update(titulo=2.6, pilulas=3.0, nome=3.4)

# ── legenda da referência: caixa alta, branca com sombra, palavra falada em dourado
def gera_legenda(palavras, out, estilo="ra", cor_="gold", esconde=()):
    W, H = 800, 200
    f = F("mont", 64, 850)
    limpo = lambda t: re.sub(r"[.!?…,;:]+$", "", t)
    grupos = R.agrupa(palavras, 3, 720, f, True)
    n = int((palavras[-1]["e"] + 0.5) * R.FPS) + 1
    vazio = bytes(W * H * 4); cache = {}
    def estado(t):
        for gi, g in enumerate(grupos):
            ini = g[0]["s"] - 0.04
            nxt = grupos[gi + 1][0]["s"] - 0.04 if gi + 1 < len(grupos) else 1e9
            if ini <= t < min(g[-1]["e"] + 0.25, nxt):
                return gi, max((i for i, w in enumerate(g) if w["s"] <= t), default=0)
    def desenha(gi, ativo):
        ws = [limpo(w["w"]).upper() for w in grupos[gi]]
        esp = L(" ", f) + 22
        tot = sum(L(w, f) for w in ws) + esp * (len(ws) - 1)
        x = (W - tot) / 2
        tela = R.Tela(W, H)
        lay = Image.new("RGBA", tela.im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        xx = x
        for w in ws:
            dl.text(((xx + 4) * S, (H / 2 + 5) * S), w, font=f, fill=(0, 0, 0, 200), anchor="lm"); xx += L(w, f) + esp
        tela.im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(5 * S))); tela.d = ImageDraw.Draw(tela.im)
        for i, w in enumerate(ws):
            if i == ativo:
                pw = L(w, f)
                tela.d.rounded_rectangle([int((x - 14) * S), int((H / 2 - 44) * S), int((x + pw + 14) * S), int((H / 2 + 42) * S)],
                                         radius=12 * S, fill=R.rgb(GOLD))
                tela.texto(x, H / 2, w, f, NAVY, "lm")
            else:
                tela.texto(x, H / 2, w, f, WHITE, "lm", contorno=2, cc=INK)
            x += L(w, f) + esp
        return tela.pronto().tobytes()
    def quadros():
        for k in range(n):
            st = estado(k / R.FPS)
            if st is None or any(a <= k / R.FPS < b for a, b in esconde):
                yield vazio
            else:
                if st not in cache:
                    cache.clear(); cache[st] = desenha(*st)
                yield cache[st]
    R.escreve(out, W, H, quadros())
    return dict(arquivo=str(out), w=W, h=H, dur=n / R.FPS)
R.gera_legenda = gera_legenda

if __name__ == "__main__":
    a = sys.argv[3:]
    if a[0] == "compor":
        R.compor(a[1])
    elif a[0] == "peca":
        print(R.gera_peca(a[1], json.loads(a[2]), None, a[3]))
