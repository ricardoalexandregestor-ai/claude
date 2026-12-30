import numpy as np, sys, wave
from scipy.signal import fftconvolve, butter, sosfilt
import soundfile as sf
SR=48000; BPM=76; B=60/BPM; BAR=4*B; NB=22; TOT=NB*BAR+4.0
N=int(SR*TOT); L=np.zeros(N); R=np.zeros(N)
rng=np.random.default_rng(11)
mt=lambda m:440*2**((m-69)/12)
def lp(x,f,o=2): return sosfilt(butter(o,min(f,SR/2.2)/(SR/2),'low',output='sos'),x)
def hp(x,f,o=2): return sosfilt(butter(o,f/(SR/2),'high',output='sos'),x)
def bp(x,lo,hi): return sosfilt(butter(2,[lo/(SR/2),hi/(SR/2)],'band',output='sos'),x)
def put(sig,t0,pan=0.0,g=1.0,bus=None):
    i=int(t0*SR); j=min(N,i+len(sig))
    if j<=i: return
    s=sig[:j-i]*g; a=np.sqrt((1-pan)/2); b=np.sqrt((1+pan)/2)
    (bus or (L,R))[0][i:j]+=s*a; (bus or (L,R))[1][i:j]+=s*b
def adsr(n,a,d,s,r):
    e=np.full(n,float(s)); na,nd,nr=int(a*SR),int(d*SR),int(r*SR)
    na=max(na,1); e[:na]=np.linspace(0,1,na)
    e[na:na+nd]=np.linspace(1,s,len(e[na:na+nd]))
    if nr: e[-nr:]*=np.linspace(1,0,nr)**1.5
    return e
# ---------- instruments
def piano(m,dur,vel=0.7):
    f=mt(m); n=int((dur+2.5)*SR); t=np.arange(n)/SR; y=np.zeros(n); Bc=0.00035
    for k in range(1,14):
        fk=f*k*np.sqrt(1+Bc*k*k)
        if fk>16000: break
        amp=(1/k**1.15)*(0.55+0.45*vel)**(k*0.35)
        dec=np.exp(-t*(0.9+0.55*k)*(1+f/900))
        for det in (-0.6,0.6):
            y+=amp*dec*np.sin(2*np.pi*(fk+det*k*0.08)*t+rng.uniform(0,6.28))
    ham=lp(rng.standard_normal(int(0.012*SR)),2500+3000*vel)*np.linspace(1,0,int(0.012*SR))
    y[:len(ham)]+=ham*0.25
    off=int(dur*SR);
    if off<n: y[off:]*=np.exp(-np.arange(n-off)/SR*6)
    y*=np.minimum(1,np.arange(n)/(0.002*SR))
    return lp(y,5000+4000*vel)*vel*0.32
def saw(f,t,vib=0.0):
    ph=np.cumsum(f*(1+vib*np.sin(2*np.pi*5.2*t+rng.uniform(0,6))) /SR)
    return 2*(ph%1)-1
def strings(m,dur,g=1.0,att=0.7,rel=1.2,bright=2600,voices=6):
    n=int((dur+rel)*SR); t=np.arange(n)/SR; y=np.zeros(n)
    for v in range(voices):
        det=(v-(voices-1)/2)*0.07
        y+=saw(mt(m)*2**(det/12),t,0.0035)
    y/=voices; y=lp(y,bright,4); y=hp(y,90)
    return y*adsr(n,att,0.2,0.9,rel)*g*0.22
def choir(m,dur,g=1.0):
    n=int((dur+1.6)*SR); t=np.arange(n)/SR; src=np.zeros(n)
    for v in range(4): src+=saw(mt(m)*2**((v-1.5)*0.05/12),t,0.006)
    y=bp(src,650,950)*1.0+bp(src,1000,1300)*0.6+bp(src,2600,3100)*0.25
    return y*adsr(n,1.1,0.2,0.9,1.6)*g*0.35
def sub(m,dur,g=1.0):
    n=int((dur+1)*SR); t=np.arange(n)/SR
    return np.sin(2*np.pi*mt(m)*t)*adsr(n,0.4,0.1,1,1.0)*g*0.25
def boom(g=1.0):
    n=int(3.0*SR); t=np.arange(n)/SR
    f=45+90*np.exp(-t*9); y=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*1.6)
    y+=lp(rng.standard_normal(n),900)*np.exp(-t*18)*0.5
    return np.tanh(y*1.6)*g*0.8
def taiko(g=1.0):
    n=int(1.2*SR); t=np.arange(n)/SR
    f=70+60*np.exp(-t*25); y=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*5)
    y+=bp(rng.standard_normal(n),150,900)*np.exp(-t*30)*0.6
    return y*g*0.55
def tick(g=1.0):
    n=int(0.25*SR); t=np.arange(n)/SR
    return hp(rng.standard_normal(n),6000)*np.exp(-t*70)*g*0.022
def riser(dur,g=1.0):
    n=int(dur*SR); t=np.arange(n)/SR; x=rng.standard_normal(n)
    y=np.zeros(n); seg=int(0.05*SR)
    for i in range(0,n,seg):
        fc=400+7000*(i/n)**2; y[i:i+seg]=bp(x[i:i+seg+200],fc*0.8,fc*1.2)[:len(y[i:i+seg])]
    return y*(t/dur)**2*g*0.5
# ---------- harmony
CH={'Bm':(35,[59,62,66,71]),'G':(31,[55,59,62,67]),'D':(38,[57,62,66,69]),'A':(33,[57,61,64,69]),
    'Asus':(33,[57,62,64,69])}
PROG=['Bm','G', 'Bm','G','D','A', 'Bm','G','D','A','G', 'D','A', 'Bm','G','D', 'G','Asus', 'D','A','G', 'D']
PRO={0,1};C1={2,3,4,5};C2={6,7,8,9,10};C3={11,12};C4={13,14,15};BRE={16};RIS={17};CLX={18,19,20};FIN={21}
bt=lambda bar,beat=0:(bar*4+beat)*B
for b,c in enumerate(PROG):
    bass,ch=CH[c]; t0=bt(b)
    g=0.45 if b in PRO else 0.6 if b in C1 else 0.85 if b in C2|C3 else 1.05 if b in C4 else 0.5 if b in BRE else 0.75 if b in RIS else 1.35 if b in CLX else 1.0
    for i,m in enumerate(ch): put(strings(m-12 if b in PRO else m,BAR,g,att=1.0 if b in PRO|RIS else 0.6,bright=1600 if b in PRO|C1 else 2600 if b not in CLX|FIN else 3600),t0,pan=(i-1.5)*0.4)
    if b not in PRO|BRE:
        put(strings(bass+12,BAR,0.9 if b in C1|C2 else 1.2,att=0.4,bright=900,voices=4),t0,-0.1)
        put(sub(bass,BAR,0.55 if b in C1|C2 else 0.8),t0)
    if b in PRO:
        for k,(bb,m,v) in enumerate([(0,74,0.55),(2,73,0.5),(3,69,0.45)] if b==0 else [(0,71,0.55),(2,74,0.5),(3,78,0.45)]):
            put(piano(m,B*2,v),t0+bb*B,0.15)
    elif b not in RIS:
        pat=[0,1,2,3,4,3,2,1]; tones=[bass+12]+ch
        for e in range(8):
            m=tones[pat[e]]+(12 if b in C4|CLX|FIN and pat[e]>=3 else 0)
            v=0.42+0.12*(e==0)+(0.1 if b in C4 else 0)
            put(piano(m,B*0.6,v),t0+e*B/2,(e%2-0.5)*0.3,g=0.55 if b in CLX else 0.9)
    if b in CLX|FIN:
        for m in ch[1:]: put(choir(m,BAR,0.9 if b in CLX else 1.1),t0,0)
    if b in C2|C3|C4:
        put(taiko(0.55),t0); put(taiko(0.4),t0+2*B)
        if b>=8:
            for s in range(8): put(tick(0.6 if s%2==0 else 0.3),t0+s*B/2,0.4)
    if b in CLX:
        for k in range(4): put(taiko(0.9 if k==0 else 0.6),t0+k*B)
        put(taiko(0.45),t0+3.5*B)
        for s in range(16): put(tick(0.7 if s%2==0 else 0.4),t0+s*B/4,-0.3)
MEL=[(6,[(66,2),(64,2)]),(7,[(62,2),(59,2)]),(8,[(57,2),(62,2)]),(9,[(64,2),(61,2)]),
     (13,[(74,2),(73,2)]),(14,[(71,2),(74,2)]),(15,[(76,2),(78,2)]),
     (18,[(78,2),(81,2)]),(19,[(76,2),(73,2)]),(20,[(74,2),(71,2)]),(21,[(74,4)])]
for b,notes in MEL:
    tt=bt(b)
    for m,d in notes:
        oc=-12 if b<10 else 0
        put(strings(m+oc,d*B,0.9 if b<10 else 1.15,att=0.35,rel=0.8,bright=3200,voices=5),tt,0.1)
        if b>=18: put(strings(m-12,d*B,0.6,att=0.35,rel=0.8,bright=2500,voices=4),tt,-0.2)
        tt+=d*B
for b in (0,2,6,11,13): put(boom(0.8 if b==0 else 0.6),bt(b))
put(riser(BAR*0.92,1.0),bt(17)); put(boom(1.25),bt(18)); put(boom(0.9),bt(21))
gap0=int((bt(18)-0.2*B)*SR); gap1=int(bt(18)*SR)
L[gap0:gap1]*=np.linspace(1,0.02,gap1-gap0); R[gap0:gap1]*=np.linspace(1,0.02,gap1-gap0)
# ---------- reverb
def ir(sec=3.6,seed=3):
    r=np.random.default_rng(seed); n=int(sec*SR); t=np.arange(n)/SR
    x=r.standard_normal(n)*np.exp(-t*3.0/sec*2.3); x=lp(x,6000); x[:int(0.025*SR)]=0
    return x/np.sqrt((x**2).sum())
wetL=fftconvolve(L,ir(seed=3))[:N]; wetR=fftconvolve(R,ir(seed=5))[:N]
oL=L*0.75+wetL*0.9; oR=R*0.75+wetR*0.9
st=np.stack([oL,oR],1); st=hp(st.T,35).T
st/=np.abs(st).max(); st=np.tanh(st*1.6)/np.tanh(1.6)
end=int((NB*BAR+3.5)*SR); st=st[:end]; fo=int(3.0*SR); st[-fo:]*=np.linspace(1,0,fo)[:,None]**2
sf.write(sys.argv[1],st.astype(np.float32),SR)
print('dur',len(st)/SR,'B',B)
