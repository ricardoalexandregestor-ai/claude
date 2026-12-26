import json, subprocess, sys
R='/tmp/claude-0/-home-user-claude/1930cdf2-18a9-5285-b798-743e8c5d5b19/scratchpad/fabrica/retro'
info={x['i']:x['f'] for x in json.load(open(R+'/info.json'))}
VINT="eq=contrast=1.05:saturation=0.62:brightness=-0.01,colorbalance=rs=0.08:gs=0.03:bs=-0.06:rh=0.06:bh=-0.05,curves=preset=vintage,noise=alls=9:allf=t,vignette=angle=PI/3.8"
EXEC="eq=contrast=1.1:brightness=-0.02:saturation=0.92,colorbalance=rs=-0.03:bs=0.05:rh=0.05:bh=-0.04,curves=preset=medium_contrast,vignette=angle=PI/4.5,noise=alls=3:allf=t"
def vid(i,ini,dur,out,grade=EXEC,slow=1.0,zoom=True):
    f=R+'/raw/'+info[i]
    sp=f"setpts=(PTS-STARTPTS)*{slow},minterpolate=fps=30:mi_mode=blend," if slow!=1.0 else "setpts=PTS-STARTPTS,"
    zp=f",zoompan=z='1.04+0.0015*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30" if zoom else ""
    vf=f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,{sp}{grade}{zp},trim=0:{dur},setpts=PTS-STARTPTS,format=yuv420p,setsar=1"
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ini),'-t',str(dur/slow+0.3),'-i',f,'-an','-vf',vf,'-c:v','libx264','-crf','18','-preset','veryfast',out],check=True)
def foto(i,dur,out,grade=EXEC):
    f=R+'/raw/'+info[i]; N=int(round(dur*30))
    vf=f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,scale=2160:3840,zoompan=z='1.0+0.10*on/{N}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={N}:s=1080x1920:fps=30,{grade},format=yuv420p,setsar=1"
    subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-i',f,'-vf',vf,'-frames:v',str(N),'-c:v','libx264','-crf','18','-preset','veryfast',out],check=True)
S=R+'/seg/'
# ATO 1 (vintage)
vid(24,1.0,2.8,S+'a1.mp4',VINT); vid(33,1.0,2.8,S+'a2.mp4',VINT,slow=1.25); vid(32,0.4,2.8,S+'a3.mp4',VINT); vid(29,1.4,2.8,S+'a4.mp4',VINT)
# ATO 2 (cortes de 1,2 s)
for k,(i,ini) in enumerate([(14,4.0),(66,2.4),(17,3.0),(49,5.0),(53,3.0),(None,0),(56,2.4),(64,2.0),(21,5.0)]):
    if i is None: foto(43,1.2,S+f'b{k+1}.mp4')
    else: vid(i,ini,1.2,S+f'b{k+1}.mp4')
# insertos do ATO 3
foto(39,1.5,S+'c_plan.mp4'); vid(13,1.0,1.2,S+'c_capt.mp4'); vid(28,2.0,2.2,S+'c_edit.mp4')
print('ok')
