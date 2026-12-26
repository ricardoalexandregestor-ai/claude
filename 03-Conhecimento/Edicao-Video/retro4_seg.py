import json, subprocess
B='/tmp/claude-0/-home-user-claude/1930cdf2-18a9-5285-b798-743e8c5d5b19/scratchpad/fabrica'; R1=B+'/retro'; O=B+'/retro4/seg/'
info={x['i']:x['f'] for x in json.load(open(R1+'/info.json'))}; rw=lambda i:R1+'/raw/'+info[i]
# preto e branco de cinema: contraste alto, leve tom quente, granulado
BW="hue=s=0,eq=contrast=1.32:brightness=-0.04:gamma=0.95,colorbalance=rh=0.04:gh=0.02:bh=-0.03,curves=preset=strong_contrast,noise=alls=10:allf=t,vignette=angle=PI/3.6"
def run(a): subprocess.run(['ffmpeg','-v','error','-y']+a,check=True)
def clip(src,ini,dur,out,slow=1.0,punch=True):
    sp=f"setpts=(PTS-STARTPTS)*{slow},minterpolate=fps=30:mi_mode=blend," if slow!=1 else "setpts=PTS-STARTPTS,"
    n=int(dur*30)
    z=f"if(gt(on,{n-5}),1.06+0.04*(on-{n-5}),1.06+0.0012*on)" if punch else "1.06+0.0012*on"
    vf=f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,{sp}{BW},zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,trim=0:{dur},setpts=PTS-STARTPTS,format=yuv420p,setsar=1"
    run(['-ss',str(ini),'-t',str(dur/slow+0.4),'-i',src,'-an','-vf',vf,'-c:v','libx264','-crf','18','-preset','veryfast',out])
def foto(i,dur,out):
    N=int(round(dur*30))
    run(['-loop','1','-i',rw(i),'-vf',f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,scale=2160:3840,zoompan=z='1.0+0.14*on/{N}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={N}:s=1080x1920:fps=30,{BW},format=yuv420p,setsar=1",'-frames:v',str(N),'-c:v','libx264','-crf','18','-preset','veryfast',out])
plan=[('f',47,0,2.4),('f',35,0,2.4),
      ('v',rw(31),2.0,1.2),('v',rw(23),0.6,1.2),('v',rw(52),2.0,1.2),('v',rw(54),1.0,1.2),('v',rw(59),0.5,1.2),('f',37,0,1.2),
      ('f',38,0,0.6),('f',42,0,0.6),('f',45,0,0.6),('v',rw(63),0.1,0.6),
      ('v',B+'/vd02/c7698.mp4',1.0,2.4,1.5),('v',B+'/vd01s/c7687.mp4',1.2,2.4,1.4),
      ('v',rw(27),0.8,1.2),('f',40,0,1.2),
      ('v',B+'/video1/bruto.mp4',20.0,2.4,1.3),('v',B+'/vd01b/c7701.mp4',0.2,2.4,1.5),
      ('v',rw(26),0.2,0.6),('f',34,0,0.6),('f',46,0,0.6),('v',rw(11),3.0,0.6),
      ('v',B+'/vd02/c7695.mp4',0.5,2.4,1.6),('v',B+'/vd01/c7713.mp4',1.5,2.4,1.3),('v',rw(0),10.5,2.4,1.2)]
for k,p in enumerate(plan):
    out=O+f'{k:02d}.mp4'
    if p[0]=='f': foto(p[1],p[3],out)
    else: clip(p[1],p[2],p[3],out,slow=p[4] if len(p)>4 else 1.0)
print(len(plan))
