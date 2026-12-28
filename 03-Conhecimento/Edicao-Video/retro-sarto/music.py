import numpy as np, sys
from scipy.signal import fftconvolve, butter, sosfilt
import wave
SR=48000; BPM=100; B=60/BPM; TOT=46.8
N=int(SR*TOT); L=np.zeros(N); R=np.zeros(N)
rng=np.random.default_rng(7)
def mtof(m): return 440*2**((m-69)/12)
def add(sig,t0,pan=0,g=1.0):
    i=int(t0*SR); j=min(N,i+len(sig)); s=sig[:j-i]*g
    L[i:j]+=s*np.sqrt((1-pan)/2); R[i:j]+=s*np.sqrt((1+pan)/2)
def env(n,a,r):
    e=np.ones(n); na=int(a*SR); nr=int(r*SR)
    e[:na]=np.linspace(0,1,na) if na else 1
    if nr: e[-nr:]*=np.linspace(1,0,nr)
    return e
def lp(x,f): return sosfilt(butter(2,f/(SR/2),'low',output='sos'),x)
def hp(x,f): return sosfilt(butter(2,f/(SR/2),'high',output='sos'),x)
# chords I-V-vi-IV in C (one per bar = 4 beats)
CH=[[48,55,60,64,67],[43,50,55,59,62],[45,52,57,60,64],[41,48,53,57,60]]
BAR=4*B
def section(t): 
    return 'intro' if t<10.8 else 'drive' if t<25.2 else 'calm' if t<31.2 else 'build' if t<39.6 else 'end'
nb=int(TOT/BAR)+1
for b in range(nb):
    t0=b*BAR; ch=CH[b%4]; d=BAR+0.6
    n=int(d*SR); tt=np.arange(n)/SR
    pad=np.zeros(n)
    for m in ch:
        for det in (-0.08,0.08):
            f=mtof(m+12)*(1+det/100)
            pad+=np.sin(2*np.pi*f*tt+rng.random()*6)+.3*np.sin(4*np.pi*f*tt)
    pad=lp(pad,2200 if section(t0)!='calm' else 1400)*env(n,0.5,0.6)*0.035
    add(pad,t0,0,1.0 if t0<39.6 else 1.2)
    # bass
    if t0>=3.6 and section(t0)!='calm':
        for k in range(8):
            tb=t0+k*B/2; nn=int(B/2*SR); tb_=np.arange(nn)/SR
            s=np.sin(2*np.pi*mtof(ch[0]-12)*tb_)+.4*np.sin(4*np.pi*mtof(ch[0]-12)*tb_)
            add(lp(s,500)*np.exp(-tb_*5)*0.22,tb)
# arpeggio pluck (8ths)
def pluck(m,d=0.6,g=0.12):
    n=int(d*SR); tt=np.arange(n)/SR; f=mtof(m)
    s=sum(np.sin(2*np.pi*f*h*tt)/h**1.3 for h in range(1,6))
    return s*np.exp(-tt*6)*g
for k in range(int(TOT/(B/2))):
    t=k*B/2
    if t<3.6 or t>=45.0: continue
    sec=section(t)
    b=int(t/BAR); ch=CH[b%4]; pat=[0,2,3,4,2,3,1,4]
    m=ch[pat[k%8]]+12
    g=0.10 if sec in('calm','end') else 0.08
    if sec=='calm' and k%2: continue
    add(pluck(m,0.8,g),t,0.35 if k%2 else -0.35)
# drums
def kick():
    n=int(0.45*SR); tt=np.arange(n)/SR; f=45+75*np.exp(-tt*30)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*7)*0.9
def clap():
    n=int(0.3*SR); tt=np.arange(n)/SR
    return hp(rng.standard_normal(n),1200)*np.exp(-tt*18)*0.25
def hat():
    n=int(0.08*SR); tt=np.arange(n)/SR
    return hp(rng.standard_normal(n),7000)*np.exp(-tt*60)*0.12
for k in range(int(TOT/B)):
    t=k*B; s=section(t)
    if s in('drive','build'):
        add(kick(),t)
        if k%2: add(clap(),t,0.1)
        add(hat(),t+B/2,0.3)
        if s=='build' and t>=36.0: add(hat(),t,-0.3)
    if s=='intro' and t>=7.2 and k%2==0: add(kick()*0.5,t)
# riser into 39.6 and into 10.8
def riser(d):
    n=int(d*SR); tt=np.arange(n)/SR
    x=rng.standard_normal(n); y=np.zeros(n); fc=np.linspace(300,9000,n)
    # crude time-varying lowpass
    a=np.exp(-2*np.pi*fc/SR); acc=0
    for i in range(0,n,256):
        seg=x[i:i+256]; y[i:i+256]=lp(seg,fc[i])
    return y*np.linspace(0,1,n)**2*0.18
add(riser(3.6),39.6-3.6); add(riser(1.8)*0.7,10.8-1.8); add(riser(1.2)*0.5,31.2-1.2)
# impacts
def boom(g=1):
    n=int(3.5*SR); tt=np.arange(n)/SR; f=38+60*np.exp(-tt*8)
    s=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*1.4)
    s+=lp(rng.standard_normal(n),1800)*np.exp(-tt*4)*0.5
    return s*0.8*g
add(boom(),39.6); add(boom(0.6),10.8); add(boom(0.45),0.0); add(boom(0.4),31.2)
# whooshes on cuts
def whoosh(d=0.5):
    n=int(d*SR); tt=np.arange(n)/SR; x=rng.standard_normal(n)
    x=hp(lp(x,3500),400); e=np.sin(np.pi*tt/d)**2
    return x*e*0.12
for t in [3.6,7.2,19.2,25.2,31.2]: add(whoosh(),t-0.25,0)
# shimmer on logo
n=int(2.5*SR); tt=np.arange(n)/SR
sh=sum(np.sin(2*np.pi*mtof(m)*tt+i) for i,m in enumerate([84,88,91,96]))*np.exp(-tt*1.5)*0.05
add(sh,40.2,0.2)
# reverb
ir_n=int(2.2*SR); ir=rng.standard_normal(ir_n)*np.exp(-np.arange(ir_n)/SR*3); ir/=np.abs(ir).sum()/6
L2=L+fftconvolve(L,ir)[:N]*0.35; R2=R+fftconvolve(R,ir[::-1].copy())[:N]*0.35
fade=np.ones(N); nf=int(2.5*SR); fade[-nf:]=np.linspace(1,0,nf)
st=np.stack([L2*fade,R2*fade],1); st/=np.abs(st).max()*1.05
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((st*32767).astype('<i2').tobytes()); w.close()
