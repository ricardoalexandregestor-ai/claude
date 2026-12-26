import json, subprocess
B='/tmp/claude-0/-home-user-claude/1930cdf2-18a9-5285-b798-743e8c5d5b19/scratchpad/fabrica'; R1=B+'/retro'; O=B+'/retro6/seg/'
info={x['i']:x['f'] for x in json.load(open(R1+'/info.json'))}; rw=lambda i:R1+'/raw/'+info[i]
NAT="eq=contrast=1.14:saturation=1.02:gamma=0.95,colorbalance=rs=0.03:gs=0.01:bs=-0.06:rm=0.05:gm=0.025:bm=-0.05:rh=0.04:gh=0.02:bh=-0.05,curves=preset=increase_contrast,unsharp=5:5:0.4,vignette=angle=PI/4"
BT=60/98.0; B2=2*BT; BAR=4*BT
def run(a): subprocess.run(['ffmpeg','-v','error','-y']+a,check=True)
def enc(out): return ['-c:v','libx264','-crf','18','-preset','veryfast',out]
def base(src,ini,dur,w,h,mov="in",slow=1.0,extra=""):
    sp=f"setpts=(PTS-STARTPTS)*{slow},minterpolate=fps=30:mi_mode=blend," if slow!=1 else "setpts=PTS-STARTPTS,"
    zx={"in":"1.10-0.10*min(on/6\\,1)+0.0012*on","esq":"1.12","dir":"1.12"}[mov]
    px={"in":"iw/2-(iw/zoom/2)","esq":"(iw-iw/zoom)*(on/40)","dir":"(iw-iw/zoom)*(1-on/40)"}[mov]
    return f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},fps=30,{sp}{NAT}{extra},zoompan=z='{zx}':x='{px}':y='ih/2-(ih/zoom/2)':d=1:s={w}x{h}:fps=30,trim=0:{dur+0.1},setpts=PTS-STARTPTS,format=yuv420p,setsar=1"
def full(src,ini,dur,out,mov="in",slow=1.0):
    run(['-ss',str(ini),'-t',str(dur/slow+0.5),'-i',src,'-an','-vf',base(src,ini,dur,1080,1920,mov,slow)]+enc(out))
def foto(i,dur,out):
    N=int(round(dur*30))+3; run(['-loop','1','-i',rw(i),'-vf',f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,scale=2160:3840,zoompan=z='1.0+0.10*on/{N}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={N}:s=1080x1920:fps=30,{NAT},format=yuv420p,setsar=1",'-frames:v',str(N)]+enc(out))
def split(a,b,out,dur=BAR):
    run(['-ss',str(a[1]),'-t',str(dur+0.5),'-i',a[0],'-ss',str(b[1]),'-t',str(dur+0.5),'-i',b[0],'-filter_complex',
         f"[0:v]{base(0,0,dur,1080,950,'esq')}[t];[1:v]{base(0,0,dur,1080,950,'dir')}[b];color=c=0xD9B26A:s=1080x1920:r=30:d={dur+0.1}[bg];[bg][t]overlay=0:0[x];[x][b]overlay=x='if(lt(t,0.4),-1080+1080*t/0.4,0)':y=970,format=yuv420p[v]",'-map','[v]','-t',str(dur+0.1)]+enc(out))
def band(src,ini,out,dur=BAR):  # faixa de cinema 2.39:1 sobre o mesmo vídeo desfocado
    run(['-ss',str(ini),'-t',str(dur+0.5),'-i',src,'-filter_complex',
         f"[0:v]split[a][b];[a]{base(0,0,dur,1080,1920,'in')},boxblur=30:3,eq=brightness=-0.18[bg];[b]{base(0,0,dur,1080,452,'esq')}[fg];[bg][fg]overlay=0:734,drawbox=x=0:y=730:w=1080:h=4:c=0xD9B26A:t=fill,drawbox=x=0:y=1186:w=1080:h=4:c=0xD9B26A:t=fill,format=yuv420p[v]",'-map','[v]','-t',str(dur+0.1)]+enc(out))
def pip(main,bg,out,dur=BAR):
    run(['-ss',str(bg[1]),'-t',str(dur+0.5),'-i',bg[0],'-ss',str(main[1]),'-t',str(dur+0.5),'-i',main[0],'-filter_complex',
         f"[0:v]{base(0,0,dur,1080,1920,'dir')},boxblur=18:2,eq=brightness=-0.1[bg];[1:v]{base(0,0,dur,760,1350,'in')},pad=776:1366:8:8:color=0xD9B26A[fg];[bg][fg]overlay=x=152:y='if(lt(t,0.35),1920-(1920-277)*t/0.35,277)',format=yuv420p[v]",'-map','[v]','-t',str(dur+0.1)]+enc(out))
def triple(srcs,out,dur=BAR):
    a=[]
    for s,ini in srcs: a+=['-ss',str(ini),'-t',str(dur+0.5),'-i',s]
    fc=f"color=c=0xD9B26A:s=1080x1920:r=30:d={dur+0.1}[bg];"
    for k in range(3): fc+=f"[{k}:v]{base(0,0,dur,352,1920,'in')}[p{k}];"
    fc+="[bg][p0]overlay=0:0[x0];[x0][p1]overlay=364:'if(lt(t,0.3),-1920+1920*t/0.3,0)'[x1];[x1][p2]overlay=728:'if(lt(t,0.6),1920-1920*(t-0.3)/0.3*gte(t,0.3)-0*1,0)',format=yuv420p[v]"
    run(a+['-filter_complex',fc,'-map','[v]','-t',str(dur+0.1)]+enc(out))

n=0
def nx():
    global n; n+=1; return O+f'{n:02d}.mp4'
# SUBIDA (pré-refrão): escritório, gravando clientes
for i,ini,m in [(57,6.0,"in"),(50,4.0,"esq"),(53,5.5,"dir"),(48,8.0,"in"),(59,0.5,"esq"),(62,7.0,"dir"),(56,3.0,"in"),(49,11.0,"esq")]: full(rw(i),ini,B2,nx(),m)
# REFRÃO entra: obra e praia, 1 tempo cada
for i,ini in [(14,9.0),(17,7.0),(13,3.0),(16,7.0),(19,7.0),(20,10.0),(12,15.0),(18,3.5)]: full(rw(i),ini,BT,nx(),"in")
# MIOLO com layouts
split((rw(15),8.0),(rw(21),2.0),nx())
full(rw(1),9.0,B2,nx(),"esq"); full(rw(8),15.0,B2,nx(),"dir")
band(rw(31),5.0,nx())
for i,ini in [(24,6.0),(28,5.0),(25,2.0),(29,0.4)]: full(rw(i),ini,BT,nx(),"in")
pip((rw(33),6.0),(rw(6),8.0),nx())
foto(41,B2,nx()); foto(47,B2,nx())
triple([(B+'/vd01s/c7682.mp4',4.0),(B+'/vd02/c7692.mp4',3.0),(B+'/vd01b/c7700.mp4',5.0)],nx())
full(B+'/video1/bruto.mp4',40.0,BAR,nx(),"in",slow=1.3); full(B+'/vd01/c7715.mp4',2.0,BAR,nx(),"in",slow=1.3)
print(n)
