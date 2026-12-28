import sys, math, subprocess, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS=1080,1920,30; TOT=46.8; NF=1404
FX='/home/user/claude/03-Conhecimento/Edicao-Video/fontes/'; KIT='/tmp/claude-0/s/360821394362/scratchpad/kit/'
D='/tmp/claude-0/s/360821394362/scratchpad/fim/'
AZUL,ESC,LAR,AREIA,BR=(22,65,148),(9,30,74),(236,102,8),(235,225,191),(250,248,242)
_f={}
def F(n,px,w):
    k=(n,px,w)
    if k not in _f:
        f=ImageFont.truetype(FX+{'lora':'Lora[wght].ttf','lorai':'Lora-Italic[wght].ttf','mont':'Montserrat.ttf'}[n],px)
        try: f.set_variation_by_axes([w])
        except Exception: pass
        _f[k]=f
    return _f[k]
def ease(p): p=min(max(p,0),1); return 1-(1-p)**3
def rosa(d,cx,cy,r,cor):
    for i in range(8):
        a=i*math.pi/4; rr=r if i%2==0 else r*.55; w=r*(.16 if i%2==0 else .12)
        d.polygon([(cx+rr*math.sin(a),cy-rr*math.cos(a)),(cx+w*math.sin(a+math.pi/2),cy-w*math.cos(a+math.pi/2)),(cx,cy),(cx+w*math.sin(a-math.pi/2),cy-w*math.cos(a-math.pi/2))],fill=cor)
def sprite(draw_fn,size=(W,260)):
    im=Image.new('RGBA',size,(0,0,0,0)); draw_fn(ImageDraw.Draw(im),im); return im
def shadow(im,blur=10,a=170,off=4):
    al=np.asarray(im)[...,3].astype(np.float32)*a/255
    sh=Image.fromarray(al.astype(np.uint8),'L').filter(ImageFilter.GaussianBlur(blur))
    o=Image.new('RGBA',im.size,(0,0,0,0)); o.paste((3,10,28,255),(off,off),sh); o.alpha_composite(im); return o
def spaced(d,x,y,txt,f,cor,tr,anc='l'):
    w=sum(d.textlength(c,font=f) for c in txt)+tr*(len(txt)-1)
    cx=x-w/2 if anc=='m' else x
    for c in txt: d.text((cx,y),c,font=f,fill=cor,anchor='lm'); cx+=d.textlength(c,font=f)+tr
    return w
def fit(txt,face,w,maxw,px):
    while px>40:
        f=F(face,px,w)
        if ImageDraw.Draw(Image.new('L',(1,1))).textlength(txt,font=f)<=maxw: return f
        px-=4
    return F(face,px,w)
def wrap(txt,f,maxw):
    d=ImageDraw.Draw(Image.new('L',(1,1))); out=[]; cur=''
    for wd in txt.split():
        t=(cur+' '+wd).strip()
        if d.textlength(t,font=f)<=maxw: cur=t
        else: out.append(cur); cur=wd
    out.append(cur); return out
MX=80
# ---------- sprites ----------
def kicker(txt,cor=AREIA,anc='l'):
    def fn(d,im):
        w=spaced(d,MX if anc=='l' else W/2,30,txt,F('mont',30,650),cor,6,anc)
        x0=MX if anc=='l' else W/2-w/2
        d.rectangle([x0,58,x0+70,63],fill=LAR)
    return sprite(fn,(W,80))
def titulo(lines,px=92,cor=BR,anc='l',face='lora',wt=700):
    f=min((fit(l,face,wt,W-2*MX,px) for l in lines),key=lambda f:f.size)
    lh=int(f.size*1.08)
    def fn(d,im):
        for i,l in enumerate(lines):
            d.text((MX if anc=='l' else W/2,i*lh+f.size*0.1),l,font=f,fill=cor,anchor='la' if anc=='l' else 'ma')
    return shadow(sprite(fn,(W,lh*len(lines)+30)),8,120,3)
def sub(txt,px=40,cor=AREIA,anc='l',maxw=W-2*MX):
    f=F('lorai',px,500); ls=wrap(txt,f,maxw); lh=int(px*1.3)
    def fn(d,im):
        for i,l in enumerate(ls): d.text((MX if anc=='l' else W/2,i*lh),l,font=f,fill=cor,anchor='la' if anc=='l' else 'ma')
    return shadow(sprite(fn,(W,lh*len(ls)+20)),8,140,3)
# panel
PANEL=Image.new('RGBA',(W,H),(0,0,0,0)); pd=ImageDraw.Draw(PANEL)
PY0,PY1=1205,1130   # left/right top edge (diagonal)
pd.polygon([(0,PY0),(W,PY1),(W,H),(0,H)],fill=ESC+(253,))
pd.line([(0,PY0),(W,PY1)],fill=LAR,width=7)
# subtle chart lines
for i in range(1,5):
    pd.line([(0,PY0+i*70+40),(W,PY1+i*70+40)],fill=AZUL+(90,),width=1)
SIMB=Image.open(KIT+'simbolo_branco.png').convert('RGBA'); SIMB=SIMB.resize((84,int(84*SIMB.height/SIMB.width)),Image.LANCZOS)
a=np.asarray(SIMB).copy(); a[...,3]=(a[...,3]*.55).astype(np.uint8); SIMB=Image.fromarray(a)
LOGO=Image.open(KIT+'logo_v_areia.png').convert('RGBA'); LOGO=LOGO.crop(LOGO.getbbox())
LOGO=LOGO.resize((560,int(560*LOGO.height/LOGO.width)),Image.LANCZOS)
# vignettes
def grad(top,bot,a0,a1,col=(3,10,28)):
    g=np.zeros((H,W,4),np.uint8); g[...,:3]=col
    y=np.arange(H); al=np.clip((y-top)/(bot-top),0,1)*(a1-a0)+a0
    g[...,3]=(al[:,None]*255).astype(np.uint8); return Image.fromarray(g,'RGBA')
VIG_SEA=Image.alpha_composite(grad(0,700,.55,0),grad(700,H,0,.75))
def radial(a=.6):
    y,x=np.mgrid[0:H,0:W]; r=np.sqrt(((x-W/2)/W)**2+((y-H/2)/H)**2)
    g=np.zeros((H,W,4),np.uint8); g[...,:3]=(3,10,28); g[...,3]=(np.clip(r*1.6,0,1)*a*255).astype(np.uint8); return Image.fromarray(g,'RGBA')
VIG=radial(.5)
# end card bands
END=Image.new('RGBA',(W,H),(0,0,0,0)); ed=ImageDraw.Draw(END)
ed.rectangle([0,0,W,H],fill=ESC+(205,))
for k,(c,off,th) in enumerate([(LAR,0,46),(AREIA,62,14),(AZUL,90,30)]):
    ed.polygon([(W-420+off,0),(W-420+off+th,0),(W+off+th-60,H*0+620),(W+off-60,620)],fill=c+(255,))
for k,(c,off,th) in enumerate([(LAR,0,46),(AREIA,62,14),(AZUL,90,30)]):
    ed.polygon([(-off-th+60,H-620),(-off+60,H-620),(420-off,H),(420-off-th,H)],fill=c+(255,))
# ---------- timeline of elements: (sprite, x, y, s, e, delay, anim) ----------
EL=[]
def put(sp,y,s,e,dl=0,x=0,kind='up',out=0.22):
    EL.append(dict(sp=sp,x=x,y=y,s=s+dl,e=e,kind=kind,out=out))
# S1 sea intro
put(kicker('SARTO OFICIAL',anc='m'),770,0.15,3.45)
put(titulo(['2026'],330,AREIA,'m'),830,0.25,3.45,kind='zoom')
put(sub('o ano em que o inglês subiu a bordo.',46,BR,'m'),1210,0.6,3.45)
# panel sections
KY,TY=1262,1312
def sec(kick,lines,s,e,subtxt=None,px=92,suby=None):
    put(kicker(kick),KY,s,e,0.05)
    t=titulo(lines,px); put(t,TY,s,e,0.12)
    if subtxt: put(sub(subtxt),suby or TY+t.height+4,s,e,0.25)
sec('RETROSPECTIVA 2026',['COMEÇOU','DENTRO DO MAR…'],3.6,7.2)
sec('RETROSPECTIVA 2026',['E CHEGOU ATÉ','A SALA DE AULA.'],7.2,10.8)
put(kicker('O QUE APRENDEMOS JUNTOS'),KY,10.8,19.2,0.05)
terms=['RÁDIO VHF','TIE × SECURE','SAY AGAIN','CAPTAIN × MASTER','RESTART × RESUME','CARRY OUT','JOIN THE VESSEL']
for i,tm in enumerate(terms):
    s=10.8+i*1.2; put(titulo([tm],96),TY+6,s,s+1.2,0.0 if i else 0.1,kind='slide',out=0.12)
put(sub('Inglês de bordo, de verdade.'),TY+128,10.8,19.2,0.3)
sec('O GRANDE PASSO',['O CURSO SARTO OFICIAL','SAIU DO PAPEL.'],19.2,25.2,'Feito por quem viveu 12 anos a bordo.',84)
sec('DE CORAÇÃO',['OBRIGADA.'],25.2,31.2,'A cada aluno que confiou num método feito por quem vive o que ensina.',120)
# S7 2027
put(kicker('VEM AÍ',anc='m'),560,31.35,39.45)
put(titulo(['2027'],330,AREIA,'m'),620,31.45,39.45,kind='zoom')
items=['NOVAS TURMAS','ESTRUTURA AMPLIADA','MESMO MÉTODO,','MESMO COMPROMISSO']
def item(txt,bullet=True):
    def fn(d,im):
        f=F('lora',62,700); w=d.textlength(txt,font=f); x0=W/2-w/2+(30 if bullet else 30)
        if bullet: rosa(d,x0-56,48,26,LAR)
        d.text((x0,48),txt,font=f,fill=BR,anchor='lm')
    return shadow(sprite(fn,(W,100)),10,180,3)
put(item(items[0]),1060,33.0,39.45); put(item(items[1]),1170,34.8,39.45)
put(item(items[2]),1280,36.6,39.45); put(item(items[3],False),1370,36.75,39.45)
# S8 end
put(LOGO,520,40.0,46.8,x=(W-LOGO.width)//2,kind='fade',out=0.01)
put(titulo(['FELIZ 2027'],120,BR,'m'),1150,40.5,46.8,out=0.01)
put(sub('Que o próximo embarque seja a sua melhor viagem.',46,AREIA,'m',820),1320,40.9,46.8,out=0.01)
put(kicker('OBRIGADA, TRIPULAÇÃO',anc='m'),1520,41.4,46.8,out=0.01)
# ---------- frame ----------
def frame(t):
    im=Image.new('RGBA',(W,H),(0,0,0,0))
    if t<3.6 or 31.2<=t<39.6: im.alpha_composite(VIG_SEA)
    if 3.6<=t<31.2:
        im.alpha_composite(VIG)
        p=ease((t-3.6)/0.45) if t<4.5 else (1-ease((t-30.85)/0.35) if t>30.85 else 1)
        off=int((1-p)*700)
        if p>0: im.alpha_composite(PANEL,(0,off)) if off==0 else im.paste(Image.alpha_composite(Image.new('RGBA',(W,H),(0,0,0,0)),PANEL).crop((0,0,W,H-off)),(0,off),Image.alpha_composite(Image.new('RGBA',(W,H),(0,0,0,0)),PANEL).crop((0,0,W,H-off)))
        im.alpha_composite(SIMB,(W-84-56,150))
    if t>=39.6:
        p=ease((t-39.6)/0.5); e=END.copy()
        if p<1: a=np.asarray(e).copy(); a[...,3]=(a[...,3]*p).astype(np.uint8); e=Image.fromarray(a)
        im.alpha_composite(e)
    for el in EL:
        if not(el['s']<=t<=el['e']): continue
        pin=ease((t-el['s'])/0.4); pout=ease((el['e']-t)/el['out']) if el['out']>0.02 else 1
        a=min(pin,pout); sp=el['sp']; x,y=el['x'],el['y']
        if el['kind']=='up': y+=int((1-pin)*36)
        elif el['kind']=='slide': x+=int((1-pin)*60); a=min(ease((t-el['s'])/0.18),pout)
        elif el['kind']=='zoom':
            sc=1+0.12*(1-ease((t-el['s'])/0.9)); 
            if sc>1.001:
                sp=sp.resize((int(sp.width*sc),int(sp.height*sc)),Image.BILINEAR); x-= (sp.width-W)//2; y-=(sp.height-el['sp'].height)//2
        if a<=0: continue
        if a<1: arr=np.asarray(sp).copy(); arr[...,3]=(arr[...,3]*a).astype(np.uint8); sp=Image.fromarray(arr)
        im.alpha_composite(sp,(max(x,0),y)) if x>=0 else im.alpha_composite(sp.crop((-x,0,sp.width,sp.height)),(0,y))
    # flashes on turns
    for ft in (10.8,39.6):
        if ft<=t<ft+0.35:
            a=int(150*(1-(t-ft)/0.35)); im.alpha_composite(Image.new('RGBA',(W,H),AREIA+(a,)))
    return im
if __name__=='__main__':
    if sys.argv[1]=='test':
        base=sys.argv[2]
        for t in map(float,sys.argv[3:]):
            subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',base,'-frames:v','1',D+'_b.png'])
            b=Image.open(D+'_b.png').convert('RGBA'); b.alpha_composite(frame(t)); b.convert('RGB').save(D+f'_test_{t:05.2f}.jpg',quality=88)
    else:
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-i',D+'base.mp4','-f','rawvideo','-pix_fmt','rgba','-s','1080x1920','-r','30','-i','-',
            '-i',D+'trilha.wav','-filter_complex','[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[v]','-map','[v]','-map','2:a',
            '-c:v','libx264','-crf','16','-preset','medium','-profile:v','high','-c:a','aac','-b:a','320k','-movflags','+faststart','-shortest',sys.argv[1]],stdin=subprocess.PIPE)
        for i in range(NF):
            p.stdin.write(frame(i/FPS).tobytes())
        p.stdin.close(); p.wait()
