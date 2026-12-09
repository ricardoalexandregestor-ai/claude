"""Capa de Reels no padrão RA. uso: python capa.py src.png saida.jpg 'kicker' 'LINHA 1' 'DESTAQUE' face_x face_y [corFaixa] [corTextoFaixa] [zoom]"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
FX='/tmp/claude-0/-home-user-claude/1930cdf2-18a9-5285-b798-743e8c5d5b19/scratchpad/fontes_extra/'
LOGO='/tmp/claude-0/-home-user-claude/1930cdf2-18a9-5285-b798-743e8c5d5b19/scratchpad/fabrica/video1/logo_mono.png'
src,out,kicker,l1,l2,fx,fy=sys.argv[1:8]; fx,fy=int(fx),int(fy)
faixa=sys.argv[8] if len(sys.argv)>8 else '#D9B26A'; tfaixa=sys.argv[9] if len(sys.argv)>9 else '#06184A'; z=float(sys.argv[10]) if len(sys.argv)>10 else 1.25
hexrgb=lambda h:tuple(int(h.lstrip('#')[i:i+2],16) for i in (0,2,4))
def F(n,px,w):
    f=ImageFont.truetype(FX+n,px)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
im=Image.open(src).convert('RGB'); W0,H0=im.size
im=im.resize((int(W0*z),int(H0*z)),Image.LANCZOS)
cx=min(max(int(fx*z)-540,0),im.width-1080); cy=min(max(int(fy*z)-820,0),im.height-1920)
im=im.crop((cx,cy,cx+1080,cy+1920))
im=ImageEnhance.Contrast(im).enhance(1.12); im=ImageEnhance.Color(im).enhance(0.88); im=ImageEnhance.Brightness(im).enhance(0.9)
W,H=im.size; g=np.zeros((H,W,4),np.uint8); y=np.arange(H)
g[...,3]=np.maximum((np.clip((y-900)/700,0,1)**1.2*240),(np.clip((430-y)/430,0,1)*160))[:,None].astype(np.uint8); g[...,0]=4;g[...,1]=8;g[...,2]=18
im=im.convert('RGBA'); im.alpha_composite(Image.fromarray(g,'RGBA')); d=ImageDraw.Draw(im)
GOLD=(217,178,106); WHITE=(245,243,238)
k=F('Montserrat.ttf',30,600); txt='RICARDO ALEXANDRE  ·  ESTRATEGISTA DIGITAL'
x=W/2-sum(d.textlength(c,font=k)+5 for c in txt)/2
for c in txt: d.text((x,215),c,font=k,fill=GOLD,anchor='lm'); x+=d.textlength(c,font=k)+5
mono=Image.open(LOGO); im.alpha_composite(mono,(int(W/2-mono.width/2),70))
d.text((W/2,1320),kicker,font=F('CormorantGaramond-Italic.ttf',60,500),fill=GOLD,anchor='mm')
def fit(t,px,mx):
    while True:
        f=F('Montserrat.ttf',px,850)
        if d.textlength(t,font=f)<=mx: return f
        px-=2
f1=fit(l1,108,960); f2=fit(l2,96,880)
d.text((W/2+4,1415),l1,font=f1,fill=(0,0,0),anchor='mm'); d.text((W/2,1410),l1,font=f1,fill=WHITE,anchor='mm')
bw=d.textlength(l2,font=f2)+80; d.rectangle([W/2-bw/2,1490,W/2+bw/2,1615],fill=hexrgb(faixa)); d.text((W/2,1553),l2,font=f2,fill=hexrgb(tfaixa),anchor='mm')
d.rectangle([W/2-90,1675,W/2+90,1678],fill=GOLD)
im.convert('RGB').save(out,quality=94)
