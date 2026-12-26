import json, subprocess
B='/tmp/claude-0/-home-user-claude/1930cdf2-18a9-5285-b798-743e8c5d5b19/scratchpad/fabrica'
R1=B+'/retro'; R3=B+'/retro3'; O=R3+'/seg/'
info={x['i']:x['f'] for x in json.load(open(R1+'/info.json'))}
rw=lambda i:R1+'/raw/'+info[i]
CINE="eq=contrast=1.16:brightness=-0.03:saturation=0.88,colorbalance=rs=-0.05:bs=0.07:rh=0.06:gh=0.01:bh=-0.05,curves=preset=medium_contrast,vignette=angle=PI/4,noise=alls=5:allf=t"
def run(args): subprocess.run(['ffmpeg','-v','error','-y']+args,check=True)
def clip(src,ini,dur,out,w=1080,h=1920,slow=1.0,z=0.003,grade=CINE):
    sp=f"setpts=(PTS-STARTPTS)*{slow},minterpolate=fps=30:mi_mode=blend," if slow!=1 else "setpts=PTS-STARTPTS,"
    vf=f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},fps=30,{sp}{grade},zoompan=z='1.04+{z}*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={w}x{h}:fps=30,trim=0:{dur},setpts=PTS-STARTPTS,format=yuv420p,setsar=1"
    run(['-ss',str(ini),'-t',str(dur/slow+0.4),'-i',src,'-an','-vf',vf,'-c:v','libx264','-crf','18','-preset','veryfast',out])
def foto(i,dur,out,w=1080,h=1920):
    N=int(round(dur*30))
    run(['-loop','1','-i',rw(i),'-vf',f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},scale={2*w}:{2*h},zoompan=z='1.0+0.12*on/{N}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={N}:s={w}x{h}:fps=30,{CINE},format=yuv420p,setsar=1",'-frames:v',str(N),'-c:v','libx264','-crf','18','-preset','veryfast',out])
GAP="0x0A1124"
def tri(srcs,out,dur=2.4):  # 3 painéis verticais entrando um por batida
    parts=[]
    for k,(s,ini) in enumerate(srcs):
        p=O+f'_t{k}.mp4'; clip(s,ini,dur,p,w=352,h=1920); parts.append(p)
    fc=f"color=c={GAP}:s=1080x1920:r=30:d={dur}[bg];"
    for k in range(3): fc+=f"[{k}:v]setpts=PTS-STARTPTS[p{k}];"
    last='bg'
    for k in range(3):
        x=k*364; t0=k*0.6
        fc+=f"[{last}][p{k}]overlay=x='{x}':y='if(lt(t,{t0}),1920,if(lt(t,{t0+0.3}),1920*(1-pow((t-{t0})/0.3,0.5)),0))':shortest=0[o{k}];"; last=f'o{k}'
    fc=fc[:-1].rsplit('[',1)[0]+'[v]' if False else fc+f"[{last}]format=yuv420p[v]"
    run(sum([['-i',p] for p in parts],[])+['-filter_complex',fc.replace(f"[{last}]format","["+last+"]format"),'-map','[v]','-t',str(dur),'-c:v','libx264','-crf','18','-preset','veryfast',out])
def duo(a,b,out,dur=2.4):  # tela dividida em cima/embaixo com fio dourado
    pa,pb=O+'_da.mp4',O+'_db.mp4'; clip(a[0],a[1],dur,pa,h=954); clip(b[0],b[1],dur,pb,h=954)
    run(['-i',pa,'-i',pb,'-filter_complex',f"color=c=0xD9B26A:s=1080x1920:r=30:d={dur}[bg];[bg][0:v]overlay=0:0[x];[x][1:v]overlay=x='if(lt(t,0.6),1080*(1-(t/0.6)),0)':y=966,format=yuv420p[v]",'-map','[v]','-t',str(dur),'-c:v','libx264','-crf','18','-preset','veryfast',out])
def mosaico(srcs,out,dur=2.4):
    ps=[]
    for k,(s,ini) in enumerate(srcs):
        p=O+f'_m{k}.mp4'; clip(s,ini,dur,p,w=532,h=952,grade="null"); ps.append(p)
    pos=[(0,0),(548,0),(0,968),(548,968)]
    fc=f"color=c={GAP}:s=1080x1920:r=30:d={dur}[bg];"; last='bg'
    for k,(x,y) in enumerate(pos):
        fc+=f"[{last}][{k}:v]overlay={x}:{y}:enable='gte(t,{k*0.3})'[o{k}];"; last=f'o{k}'
    run(sum([['-i',p] for p in ps],[])+['-filter_complex',fc+f"[{last}]format=yuv420p[v]",'-map','[v]','-t',str(dur),'-c:v','libx264','-crf','18','-preset','veryfast',out])
r3=lambda n:R3+'/raw/'+n
clip(r3('bast_0305.mov'),1.0,2.4,O+'01.mp4',slow=1.3)
tri([(rw(22),0.3),(rw(25),0.8),(rw(30),0.5)],O+'02.mp4')
clip(rw(12),3.0,2.4,O+'03.mp4',z=0.006)
duo((rw(16),2.0),(rw(19),3.0),O+'04.mp4')
for k,(i,ini) in enumerate([(18,1.5),(20,4.0),(15,6.0),(None,0.5)]):
    clip(r3('bast_0344.mov') if i is None else rw(i),ini,0.6,O+f'05{k}.mp4',z=0.008)
clip(rw(51),2.0,2.4,O+'06.mp4')
tri([(rw(58),3.0),(rw(60),4.0),(rw(65),2.0)],O+'07.mp4')
clip(r3('bast_CF47.mov'),6.0,2.4,O+'08.mp4',grade="null")
duo((r3('maria_imersao.mov'),8.0),(r3('bast_ACFB.mov'),10.0),O+'09.mp4')
for k,i in enumerate([36,41,44]): foto(i,0.8,O+f'10{k}.mp4')
duo((rw(48),4.0),(rw(57),5.0),O+'11.mp4')
for k,(i,ini) in enumerate([(61,14.0),(62,6.0),(67,2.0),(55,6.0)]): clip(rw(i),ini,0.6,O+f'12{k}.mp4',z=0.008)
clip(rw(64),3.0,2.4,O+'13.mp4',grade=CINE+",boxblur=12:2,eq=brightness=-0.12")
clip(B+'/vd02/c7692.mp4',0.6,2.4,O+'14.mp4',slow=1.7)
mosaico([(B+'/vd01s/final.mp4',4.9),(B+'/vd01b/final.mp4',22.0),(B+'/vd02e/final.mp4',9.0),(R1+'/final2.mp4',10.5)],O+'15.mp4')
clip(B+'/vd01/c7709.mp4',5.4,2.4,O+'16.mp4',slow=1.4)
print('ok')
