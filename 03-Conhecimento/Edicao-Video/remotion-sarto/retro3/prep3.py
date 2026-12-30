import subprocess, sys
S='/tmp/claude-0/s/360821394362/scratchpad/'; O=S+'rv/public/r3/'
G=open(S+'r3/grade2.txt').read().strip()
import os; os.makedirs(O+'f',exist_ok=True); os.makedirs(O+'c',exist_ok=True)
def run(a): subprocess.run(['ffmpeg','-v','error','-y']+a,check=True)
FOT=['p02','p06','p14','p15','p16','p17','p18','p19','p20','p21','p27','p31','p33','p34','p38','p44','p46','p47','p01','p03','p26','p09']
POST=['p22','p23','p24','p25']
if 'f' in sys.argv:
    for p in FOT:
        run(['-i',S+f'r3/src/{p}.jpg','-filter_complex',f"scale=1296:2304:force_original_aspect_ratio=increase:flags=lanczos,crop=1296:2304,{G}",'-q:v','2',O+f'f/{p}.jpg'])
    for p in POST:
        run(['-i',S+f'r3/src/{p}.jpg','-vf','scale=900:-2:flags=lanczos,unsharp=5:5:0.3','-q:v','2',O+f'f/{p}.jpg'])
C=[('A2','fim/src/mar.mp4',21.5,4.0,'full',1.0),('M','fim/src/mar.mp4',52,4.2,'full',1.0),
   ('R1','fim/src2/wa1.mp4',2.0,3.6,'full',1.0),
   ('D','fim/igv/DecyoUjpLRU.mp4',5.45,3.4,'win',1.0),('B','fim/igv/DeMr88sJe0c.mp4',9.05,4.9,'win',1.0),
   ('E','fim/igv/DepoF6vJpY8.mp4',15.65,2.5,'win',1.0),('F','fim/igv/DewyMw5prgx.mp4',54.1,3.3,'win',1.0),
   ('C2','fim/src/b9463.mov',0,2.4,'full',1.4),('J2','fim/src/b9457.mov',0,2.0,'full',1.4),
   ('K1','fim/igv/Df7fzvSBiUu.mp4',4,2.0,'reel',1.0),('K2','fim/igv/DfE3xpqJ7I9.mp4',20,2.0,'reel',1.0),
   ('K3','fim/igv/DgQMB0zhcqL.mp4',6,2.0,'reel',1.0),('K4','fim/igv/DfU-AQNpYfR.mp4',10,2.0,'reel',1.0),
   ('N','fim/igv/DfnqsquxY_r.mp4',12,3.6,'win',1.0)]
CY={'B':140,'N':60}
if 'c' in sys.argv:
    for n,s,ss,d,mode,sl in C:
        cy=CY.get(n,100)
        if mode=='win': vf=f"crop=720:812:0:{cy},hqdn3d=1.5:1.5:4:4,scale=1080:1218:flags=lanczos,{G}"
        elif mode=='reel': vf=f"hqdn3d=1.5:1.5:4:4,scale=1080:1920:flags=lanczos,{G}"
        else: vf=f"scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,{G}"
        if sl!=1.0: vf=f"setpts={sl}*PTS,minterpolate=fps=30:mi_mode=blend,"+vf
        run(['-ss',str(ss),'-t',str(d),'-i',S+s,'-filter_complex',vf+',fps=30,format=yuv420p',
             '-c:v','libx264','-crf','14','-preset','medium','-c:a','aac','-b:a','192k','-ar','48000','-ac','2',O+f'c/{n}.mp4'])
        print(n,flush=True)
