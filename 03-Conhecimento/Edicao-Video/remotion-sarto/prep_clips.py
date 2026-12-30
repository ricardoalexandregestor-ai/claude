import subprocess
F='fim/'; O='rv/public/clips/'
LUT='/home/user/claude/03-Conhecimento/Edicao-Video/lut/RA_Navy_Cinema.cube'
G=f"lut3d='{LUT}':interp=tetrahedral,eq=contrast=1.06:saturation=1.05,unsharp=5:5:0.6,noise=alls=5:allf=t"
# name, src, ss, dur, mode(win|full), rate
C=[('A','src/mar.mp4',24,3.6,'full',1),
   ('B','igv/DeMr88sJe0c.mp4',9.05,4.25,'win',1),
   ('C','src/b9463.mov',0,2.1,'full',1),
   ('D','igv/DecyoUjpLRU.mp4',5.45,3.0,'win',1),
   ('E','igv/DepoF6vJpY8.mp4',15.65,2.25,'win',1),
   ('F','igv/DewyMw5prgx.mp4',54.1,2.6,'win',1),
   ('G','igv/DfE3xpqJ7I9.mp4',10.0,3.85,'win',1),
   ('I','igv/DfM5nPnpklg.mp4',1.5,4.6,'win',1),
   ('J','src/b9456.mov',0,3.0,'full',1),
   ('K1','src/mar.mp4',13,3.0,'full',1),
   ('K2','src/mar.mp4',44,3.0,'full',1),
   ('L','igv/DfU-AQNpYfR.mp4',9.2,4.4,'win',1),
   ('M','src/mar.mp4',52,6.0,'full',1)]
CY={'B':140}
import sys
only=sys.argv[1:]
for n,s,ss,d,mode,r in C:
    if only and n not in only: continue
    cy=CY.get(n,100)
    if mode=='win': vf=f"crop=720:812:0:{cy},scale=1080:1218:flags=lanczos,{G}"
    else: vf=f"scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,{G}"
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ss),'-t',str(d),'-i',F+s,'-vf',vf+',fps=30,format=yuv420p',
      '-c:v','libx264','-crf','14','-preset','medium','-c:a','aac','-b:a','192k','-ar','48000','-ac','2',O+n+'.mp4'],check=True)
    print(n,flush=True)
