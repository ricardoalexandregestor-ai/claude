import json, subprocess
R='/tmp/claude-0/-home-user-claude/1930cdf2-18a9-5285-b798-743e8c5d5b19/scratchpad/fabrica/retro'; F=R.rsplit('/',1)[0]
info={x['i']:x['f'] for x in json.load(open(R+'/info.json'))}
VINT="eq=contrast=1.06:saturation=0.6:brightness=-0.02,colorbalance=rs=0.08:gs=0.03:bs=-0.06:rh=0.06:bh=-0.05,curves=preset=vintage,noise=alls=9:allf=t,vignette=angle=PI/3.8"
CINE="eq=contrast=1.16:brightness=-0.03:saturation=0.88,colorbalance=rs=-0.05:bs=0.07:rh=0.06:gh=0.01:bh=-0.05,curves=preset=medium_contrast,vignette=angle=PI/4,noise=alls=5:allf=t"
def vid(src,ini,dur,out,grade=CINE,slow=1.0,z=0.002):
    sp=f"setpts=(PTS-STARTPTS)*{slow},minterpolate=fps=30:mi_mode=blend," if slow!=1.0 else "setpts=PTS-STARTPTS,"
    vf=f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,{sp}{grade},zoompan=z='1.05+{z}*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,trim=0:{dur},setpts=PTS-STARTPTS,format=yuv420p,setsar=1"
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ini),'-t',str(dur/slow+0.4),'-i',src,'-an','-vf',vf,'-c:v','libx264','-crf','18','-preset','veryfast',out],check=True)
def foto(i,dur,out):
    N=int(round(dur*30))
    vf=f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,scale=2160:3840,zoompan=z='1.0+0.12*on/{N}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={N}:s=1080x1920:fps=30,{CINE},format=yuv420p,setsar=1"
    subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-i',R+'/raw/'+info[i],'-vf',vf,'-frames:v',str(N),'-c:v','libx264','-crf','18','-preset','veryfast',out],check=True)
O=R+'/seg2/'; rw=lambda i:R+'/raw/'+info[i]
vid(rw(24),1.0,2.4,O+'01.mp4',VINT); vid(rw(33),1.0,2.4,O+'02.mp4',VINT,slow=1.2); vid(rw(32),0.4,2.4,O+'03.mp4',VINT); vid(rw(29),1.4,2.4,O+'04.mp4',VINT)
for k,(i,ini) in enumerate([(14,4.0),(66,2.4),(17,3.0),(49,5.0),(53,3.0),(None,0),(56,2.4),(64,2.0)]):
    if i is None: foto(43,1.2,O+f'1{k}.mp4')
    else: vid(rw(i),ini,1.2,O+f'1{k}.mp4',z=0.004)
for k,(i,ini) in enumerate([(12,6.0),(50,3.0),(61,10.0),(21,5.0)]):
    vid(rw(i),ini,0.6,O+f'2{k}.mp4',z=0.006)
# evolução: vídeos de hoje em cortes rápidos + herói andando
vid(F+'/vd01s/talk.mp4',13.8,0.6,O+'30.mp4'); vid(F+'/vd01b/locucao_vis.mp4',1.0,0.6,O+'31.mp4',grade="null")
vid(F+'/vd02e/v1.mp4',9.0,0.6,O+'32.mp4',grade="null"); vid(F+'/vd01s/v1.mp4',17.9,0.6,O+'33.mp4',grade="null")
vid(F+'/vd02/c7692.mp4',1.0,2.4,O+'34.mp4',slow=1.6)
print('ok')
