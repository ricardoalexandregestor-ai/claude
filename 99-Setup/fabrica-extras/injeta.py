import json,sys,os
F=os.environ.get("FABRICA",os.path.expanduser("~/fabrica-de-conteudo"))
from pathlib import Path
sys.path.insert(0,F+"/tools/video-use/helpers")
import storyboard as sb
plano_p=Path(sys.argv[1]); slug=sys.argv[2]; dur=float(sys.argv[3])
plano=json.load(open(plano_p))
cad=Path(f"{F}/videos/reels/_trabalho/{slug}/rascunho")
dec=plano_p.parent/f"{slug}.storyboard"/"decisoes.json"
doc=json.load(open(dec))
pec=sorted(sb._pecas_do_plano(plano,cad,dur),key=lambda p:p["t0"])
n=max([c.get("n",0) for k in ("cards","pecas","camera","sons") for c in doc.get(k,[])]+[0])
for p in pec: n+=1; p["n"]=n
doc["pecas"]=pec; json.dump(doc,open(dec,"w"),ensure_ascii=False)
print(len(pec),"peças injetadas")
