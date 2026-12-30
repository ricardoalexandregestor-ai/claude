import numpy as np, soundfile as sf, sys
from scipy.signal import butter, sosfilt
SR=48000; rng=np.random.default_rng(4)
def bp(x,lo,hi): return sosfilt(butter(2,[lo/(SR/2),hi/(SR/2)],'band',output='sos'),x)
def lp(x,f): return sosfilt(butter(2,f/(SR/2),'low',output='sos'),x)
n=int(2.6*SR); y=np.zeros(n)
# assobio de subida (0–0.6 s)
t=np.arange(int(0.6*SR))/SR; f=900+1500*t/0.6
w=np.sin(2*np.pi*np.cumsum(f)/SR)*(t/0.6)**1.5*0.12+bp(rng.standard_normal(len(t)),2000,5000)*0.05*(t/0.6)
y[:len(t)]+=w
# estouro em 0.6 s
i0=int(0.6*SR); tb=np.arange(n-i0)/SR
boom=lp(rng.standard_normal(len(tb)),500)*np.exp(-tb*7)*1.4+np.sin(2*np.pi*55*tb)*np.exp(-tb*6)*0.8
y[i0:]+=boom
# crepitar
for k in range(140):
    tc=0.75+rng.uniform(0,1.6)**1.3; j=int(tc*SR)
    if j>=n-600: continue
    c=bp(rng.standard_normal(500),2500,9000)*np.exp(-np.arange(500)/60)*rng.uniform(0.15,0.5)*np.exp(-(tc-0.75)*1.2)
    y[j:j+500]+=c
y=np.tanh(y*1.2); y/=np.abs(y).max()*1.1
st=np.stack([y,np.roll(y,int(0.008*SR))],1)
sf.write(sys.argv[1],st.astype(np.float32),SR)
