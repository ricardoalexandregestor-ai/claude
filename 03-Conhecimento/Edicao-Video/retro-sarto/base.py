import subprocess, os, sys
W='/tmp/claude-0/s/360821394362/scratchpad/fim'; os.makedirs(W+'/shots',exist_ok=True)
LUT='/home/user/claude/03-Conhecimento/Edicao-Video/lut/RA_Navy_Cinema.cube'
I=W+'/igv/'; S=W+'/src/'
# (arquivo, inicio_src, dur_saida, velocidade, extra)
SH=[
 (S+'mar.mp4',50.0,3.6,0.8,'sea'),
 (S+'b9463.mov',0.0,2.4,1.0,''),(S+'b9464.mov',0.0,1.2,1.0,''),
 (S+'b9456.mov',0.2,1.8,1.0,''),(S+'v0923.mp4',2.0,1.8,1.0,''),
 (I+'Df7fzvSBiUu.mp4',3.0,1.2,1,''),(I+'De2FHiJJM98.mp4',9.0,1.2,1,''),(I+'DepoF6vJpY8.mp4',13.0,1.2,1,'up'),
 (I+'DfE3xpqJ7I9.mp4',18.0,1.2,1,'up'),(I+'DfnqsquxY_r.mp4',20.0,1.2,1,''),(I+'DfxIQ_MJd8D.mp4',24.0,1.2,1,'up'),(I+'DecyoUjpLRU.mp4',7.0,1.2,1,'up'),
 (I+'DeMr88sJe0c.mp4',9.0,2.4,1,''),(I+'De2FHiJJM98.mp4',26.0,1.8,1,''),(I+'DfM5nPnpklg.mp4',30.0,1.8,1,''),
 (I+'DgQMB0zhcqL.mp4',0.5,1.8,1,''),(I+'DfU-AQNpYfR.mp4',26.0,2.4,1,''),(S+'b9457.mov',0.0,1.8,1,''),
 (S+'mar.mp4',24.0,2.4,1,'sea'),(S+'mar.mp4',33.0,2.4,1,'sea'),(S+'mar.mp4',44.0,3.6,1,'sea'),
 (S+'mar.mp4',56.0,7.2,0.75,'end'),
]
tot=0
for k,(f,ss,d,sp,ex) in enumerate(SH):
    nf=round(d*30); srcd=d*sp+0.2
    z0,z1=(1.0,1.08) if k%2==0 else (1.08,1.0)
    if ex=='up': z0,z1=1.16,1.22
    zoom=f"({z0}+({z1}-{z0})*t/{d})"
    vf=[f"setpts=(PTS-STARTPTS)/{sp}","fps=30",
        f"scale=w='trunc(1080*{zoom}/2)*2':h='trunc(1920*{zoom}/2)*2':eval=frame:force_original_aspect_ratio=increase:flags=lanczos",
        ("crop=1080:1920:(iw-1080)/2:ih-1920" if ex=='up' else "crop=1080:1920")]
    if ex in('sea','end'): vf+=["unsharp=5:5:0.8","noise=alls=6:allf=t"]
    vf+=[f"lut3d='{LUT}'"] if ex in('sea','end') else ["eq=saturation=1.05:contrast=1.03"]
    if ex=='end': vf+=["gblur=sigma=18","eq=brightness=-0.12"]
    cmd=['ffmpeg','-v','error','-y','-ss',str(ss),'-t',str(srcd),'-i',f,'-vf',','.join(vf),'-an','-frames:v',str(nf),
         '-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p',f'{W}/shots/{k:02d}.mp4']
    subprocess.run(cmd,check=True); tot+=nf
open(W+'/shots/list.txt','w').write(''.join(f"file '{W}/shots/{k:02d}.mp4'\n" for k in range(len(SH))))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',W+'/shots/list.txt','-c','copy',W+'/base.mp4'],check=True)
print('frames',tot)
