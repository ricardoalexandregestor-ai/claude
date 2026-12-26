"""Estilo Papel (editorial) por cima do receitas.py: peça 'item' numerada que se empilha.
uso: python estilo_papel.py <zip> compor plano.json"""
import sys
sys.path.insert(0, sys.argv[1])
import receitas as R

def p_item(n, txt, **_):
    W, H = 800, 130
    f = R.ajusta(txt, "sg", 50, 560)[0]
    def quadro(t, D):
        p = R.ease(t / 0.28)
        tela = R.Tela(W, H)
        tela.caixa(10, 10, W - 40, 100, raio=14)
        tela.caixa(26, 22, 76, 76, fill="mk", raio=10, sombra=0, borda=4)
        tela.texto(64, 60, f"{n:02d}", R.fonte("mono", 40), "ink", "mm")
        tela.texto(128, 61, txt, f, "ink", "lm")
        return R.move(tela.pronto(), dx=-90 * (1 - p), rot=0, alfa=p * min(1, (D - t) / R.SAI))
    return (W, H), quadro

R.TIPOS["item"] = p_item; R.POS["item"] = (140, 500); R.DUR["item"] = 2.0
if __name__ == "__main__":
    R.compor(sys.argv[3])
