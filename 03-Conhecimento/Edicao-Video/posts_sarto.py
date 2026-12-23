"""Posts da Sarto Oficial (identidade "Carta Náutica"): carrossel 4:5, estático 4:5 e stories 9:16, em HTML renderizado com Playwright.
uso: python posts_sarto.py <kit> <fontes> conteudo.json <saida_dir>
conteudo.json: {"formato": "carrossel"|"estatico"|"story", "foto": "caminho.jpg", "handle": "@sarto.oficial", "slides": [ {...}, ... ]}
tipos de slide:
  capa   {kicker, titulo, destaque, foto?}        foto à direita com corte diagonal, título Lora, faixa laranja com o destaque
  texto  {kicker, titulo, corpo}                  fundo areia, título azul, corpo Montserrat, rosa dos ventos d'água
  termo  {n, en, pt, quando, exemplo, nao?}      cartão do termo em inglês: nº, termo grande, tradução, quando usar, exemplo de rádio
  cta    {titulo, corpo, botao}                   fundo azul, faixas diagonais, logo, botão laranja
Regras: rosto livre de texto; logo/handle discretos no rodapé; numeração 01/07 no topo; nada infantil.
"""
import sys, json, base64, subprocess, html
from pathlib import Path
KIT, FX, CONT, OUT = (Path(a).resolve() for a in sys.argv[1:5])
OUT.mkdir(parents=True, exist_ok=True)
C = json.loads(CONT.read_text(encoding="utf-8"))
TAM = {"carrossel": (1080, 1350), "estatico": (1080, 1350), "story": (1080, 1920)}[C.get("formato", "carrossel")]
def b64(p, mime): return f"data:{mime};base64," + base64.b64encode(Path(p).read_bytes()).decode()
FOTO = b64(CONT.parent.parent / C["foto"] if not Path(C["foto"]).is_absolute() and not Path(C["foto"]).exists() else C["foto"], "image/jpeg") if C.get("foto") else ""
SIMB = b64(KIT / "simbolo_branco.png", "image/png"); LOGO_V = b64(KIT / "logo_v_areia.png", "image/png")
LOGO_H = b64(KIT / "logo_h_branco.png", "image/png"); LOGO_HC = b64(KIT / "logo_h_cor.png", "image/png")
e = lambda s: html.escape(s or "").replace("\n", "<br>")
ROSA = '''<svg viewBox="-50 -50 100 100" class="{c}"><g fill="currentColor">
<polygon points="0,-48 6,-6 0,0 -6,-6"/><polygon points="0,48 6,6 0,0 -6,6"/><polygon points="48,0 6,6 0,0 6,-6"/><polygon points="-48,0 -6,6 0,0 -6,-6"/>
<polygon points="26,-26 4,-4 0,0 0,-6" /><polygon points="-26,26 -4,4 0,0 0,6"/><polygon points="26,26 4,4 0,0 6,0"/><polygon points="-26,-26 -4,-4 0,0 -6,0"/></g></svg>'''

CSS = f"""
@font-face {{ font-family: Lora; src: url('file://{FX}/Lora[wght].ttf'); font-weight: 400 700; }}
@font-face {{ font-family: Lora; font-style: italic; src: url('file://{FX}/Lora-Italic[wght].ttf'); font-weight: 400 700; }}
@font-face {{ font-family: Mont; src: url('file://{FX}/Montserrat.ttf'); font-weight: 100 900; }}
:root {{ --azul:#164194; --azul2:#0B2457; --lar:#EC6608; --areia:#EBE1BF; --branco:#FAF8F2; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
body {{ width:{TAM[0]}px; height:{TAM[1]}px; overflow:hidden; font-family:Mont; }}
.s {{ position:relative; width:{TAM[0]}px; height:{TAM[1]}px; overflow:hidden; }}
.kick {{ font:700 26px Mont; letter-spacing:7px; text-transform:uppercase; }}
.num {{ position:absolute; top:58px; right:70px; font:700 24px Mont; letter-spacing:4px; }}
.rod {{ position:absolute; bottom:54px; left:70px; right:70px; display:flex; justify-content:space-between; align-items:center; font:600 24px Mont; letter-spacing:2px; }}
.rod img {{ height:52px; }}
.rumo {{ position:absolute; inset:0; background: repeating-linear-gradient(62deg, transparent 0 138px, rgba(255,255,255,.05) 138px 140px); }}
.rosa-dagua {{ position:absolute; width:620px; height:620px; right:-170px; bottom:-140px; opacity:.07; }}
.diag {{ position:absolute; transform:skewX(-18deg); }}
/* capa */
.capa {{ background:var(--azul2); color:var(--branco); }}
.capa .foto {{ position:absolute; top:0; right:-120px; width:760px; height:100%; transform:skewX(-10deg); overflow:hidden; border-left:14px solid var(--lar); }}
.capa .foto div {{ position:absolute; inset:0 -80px; transform:skewX(10deg); background:url({FOTO}) center 18%/cover; }}
.capa .veu {{ position:absolute; inset:0; background:linear-gradient(90deg, var(--azul2) 30%, rgba(11,36,87,.0) 62%), linear-gradient(0deg, rgba(11,36,87,.95) 0%, rgba(11,36,87,0) 45%); }}
.capa .txt {{ position:absolute; left:70px; bottom:200px; width:560px; }}
.capa h1 {{ font:700 76px/1.05 Lora; text-transform:uppercase; margin:22px 0 26px; text-shadow:0 4px 18px rgba(0,0,0,.35); }}
.faixa {{ display:inline-block; background:var(--lar); color:#fff; font:italic 700 54px Lora; padding:10px 34px 14px; transform:skewX(-14deg); }}
.faixa span {{ display:inline-block; transform:skewX(14deg); }}
.logo-top {{ position:absolute; top:58px; left:70px; height:64px; }}
""" + ("""
.capa .foto { top:0; right:0; left:0; width:auto; height:1250px; transform:none; border-left:0; border-bottom:14px solid var(--lar); clip-path:polygon(0 0,100% 0,100% 88%,0 100%); }
.capa .foto div { inset:0; transform:none; background-position:center 20%; }
.capa .veu { background:linear-gradient(0deg, var(--azul2) 30%, rgba(11,36,87,0) 52%), linear-gradient(180deg, rgba(11,36,87,.6) 0%, rgba(11,36,87,0) 18%); }
.capa .txt { width:940px; bottom:230px; }
.capa h1 { font-size:92px; }
""" if TAM[1] > 1500 else "") + f"""
/* texto */
.texto {{ background:var(--areia); color:var(--azul2); }}
.texto .bloco {{ position:absolute; left:90px; right:90px; top:250px; }}
.texto h2 {{ font:700 76px/1.08 Lora; color:var(--azul); margin:24px 0 40px; }}
.texto h2 em {{ font-style:italic; color:var(--lar); }}
.texto p {{ font:500 38px/1.45 Mont; }}
.texto p b {{ color:var(--azul); font-weight:800; }}
.fio {{ width:150px; height:10px; background:var(--lar); transform:skewX(-30deg); margin-top:36px; }}
/* termo */
.termo {{ background:var(--azul); color:var(--branco); }}
.termo .n {{ position:absolute; top:112px; right:90px; font:700 190px/1 Lora; color:rgba(235,225,191,.22); }}
.termo .cart {{ position:absolute; left:80px; right:80px; top:300px; background:var(--areia); color:var(--azul2); padding:70px 64px 56px; clip-path:polygon(4% 0,100% 0,96% 100%,0 100%); }}
.termo .tag {{ position:absolute; top:268px; left:120px; background:var(--lar); color:#fff; font:800 24px Mont; letter-spacing:6px; padding:10px 26px; transform:skewX(-18deg); z-index:2; }}
.termo .en {{ font:700 104px/1 Lora; color:var(--azul); }}
.termo .pt {{ font:600 40px Mont; margin-top:18px; display:flex; align-items:center; gap:16px; }}
.termo .pt svg {{ width:34px; height:34px; color:var(--lar); flex:none; }}
.termo .quando {{ position:absolute; left:90px; right:90px; font:500 36px/1.42 Mont; }}
.termo .quando b {{ color:var(--areia); }}
.termo .radio {{ position:absolute; left:90px; right:90px; border-left:8px solid var(--lar); padding:18px 0 18px 34px; background:rgba(11,36,87,.55); }}
.termo .radio small {{ display:block; font:700 22px Mont; letter-spacing:5px; color:var(--areia); margin-bottom:10px; }}
.termo .radio i {{ font:italic 600 40px/1.3 Lora; }}
.termo .nao {{ font:700 30px Mont; color:var(--lar); margin-top:22px; }}
/* cta */
.cta {{ background:var(--azul); color:var(--branco); text-align:center; }}
.cta .lv {{ position:absolute; top:130px; left:50%; transform:translateX(-50%); width:330px; }}
.cta h2 {{ position:absolute; top:{'580' if TAM[1] < 1500 else '900'}px; left:90px; right:90px; font:700 58px/1.15 Lora; }}
.cta p {{ position:absolute; top:{'840' if TAM[1] < 1500 else '1150'}px; left:110px; right:110px; font:500 34px/1.45 Mont; color:var(--areia); }}
.cta .bt {{ position:absolute; top:{'1040' if TAM[1] < 1500 else '1360'}px; left:50%; transform:translateX(-50%) skewX(-14deg); background:var(--lar); color:#fff; font:800 34px Mont; letter-spacing:3px; padding:22px 54px; white-space:nowrap; }}
.cta .bt span {{ display:inline-block; transform:skewX(14deg); }}
.cta .f1 {{ left:-100px; right:-100px; bottom:150px; height:26px; background:var(--lar); transform:skewY(-4deg); position:absolute; }}
.cta .f2 {{ left:-100px; right:-100px; bottom:110px; height:12px; background:var(--areia); transform:skewY(-4deg); position:absolute; }}
"""

def slide(s, i, n):
    t = s["tipo"]; num = f'<div class="num">{i:02d}/{n:02d}</div>' if n > 1 else ""
    rosa_bg = ROSA.format(c="rosa-dagua")
    if t == "capa":
        return f'''<div class="s capa"><div class="foto"><div></div></div><div class="veu"></div>
<img class="logo-top" src="{LOGO_H}"><div class="num" style="color:var(--areia)">{'' if n == 1 else f'{i:02d}/{n:02d}'}</div>
<div class="txt"><div class="kick" style="color:var(--areia)">{e(s["kicker"])}</div><h1>{e(s["titulo"])}</h1>
<div class="faixa"><span>{e(s["destaque"])}</span></div></div>
<div class="rod" style="color:var(--areia)"><span>{e(C.get("handle",""))}</span><span>{'arraste →' if n > 1 else ''}</span></div></div>'''
    if t == "texto":
        return f'''<div class="s texto"><div style="color:var(--azul)">{rosa_bg}</div>{num.replace('class="num"', 'class="num" style="color:var(--azul)"')}
<div class="bloco"><div class="kick" style="color:var(--lar)">{e(s["kicker"])}</div><h2>{s["titulo"]}</h2><p>{s["corpo"]}</p><div class="fio"></div></div>
<div class="rod" style="color:var(--azul)"><img src="{LOGO_HC}"><span>{e(C.get("handle",""))}</span></div></div>'''
    if t == "termo":
        y = 300 + 420
        nao = f'<div class="nao">✕ {e(s["nao"])}</div>' if s.get("nao") else ""
        return f'''<div class="s termo"><div class="rumo"></div><div style="color:#fff">{rosa_bg}</div>{num.replace('class="num"', 'class="num" style="color:var(--areia)"')}
<div class="n">{s["n"]}</div><div class="tag">TERMO</div>
<div class="cart"><div class="en">{e(s["en"])}</div><div class="pt">{ROSA.format(c="")}{e(s["pt"])}</div>{nao}</div>
<div class="quando" style="top:{y + 40}px">{s["quando"]}</div>
<div class="radio" style="top:{y + 230}px"><small>NO RÁDIO</small><i>“{e(s["exemplo"])}”</i></div>
<div class="rod" style="color:var(--areia)"><img src="{LOGO_H}"><span>{e(C.get("handle",""))}</span></div></div>'''
    if t == "cta":
        return f'''<div class="s cta"><div class="rumo"></div><img class="lv" src="{LOGO_V}">{num.replace('class="num"', 'class="num" style="color:var(--areia)"')}
<h2>{s["titulo"]}</h2><p>{s["corpo"]}</p><div class="bt"><span>{e(s["botao"])}</span></div><div class="f1"></div><div class="f2"></div>
<div class="rod" style="color:var(--areia);justify-content:center"><span>{e(C.get("handle",""))}</span></div></div>'''
    raise ValueError(t)

paginas = []
n = len(C["slides"])
for i, s in enumerate(C["slides"], 1):
    p = OUT / f"slide_{i:02d}.html"
    p.write_text(f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{slide(s, i, n)}</body></html>", encoding="utf-8")
    paginas.append(str(p))
js = OUT / "_render.js"
js.write_text("""const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: %d, height: %d }, deviceScaleFactor: 1 });
for (const f of %s) { await pg.goto('file://' + f); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(150);
  await pg.screenshot({ path: f.replace('.html', '.png') }); }
await b.close(); })();""" % (TAM[0], TAM[1], json.dumps(paginas)))
subprocess.run(["node", str(js)], check=True)
for p in paginas: Path(p).unlink()
js.unlink()
print("ok", OUT, n, "slides")
