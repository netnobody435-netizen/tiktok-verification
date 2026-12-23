"""Synth kit + mixdown. Story cues live in stories/<slug>/cues.py"""
import numpy as np, soundfile as sf, json
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
SR=48000; rng=np.random.default_rng(3); T=lambda d:np.arange(int(d*SR))/SR
D=N=tt=fx=mu=None
def bp(x,lo,hi,o=2):
    if lo and hi: s=butter(o,[lo,hi],'band',fs=SR,output='sos')
    elif hi: s=butter(o,hi,'low',fs=SR,output='sos')
    else: s=butter(o,lo,'high',fs=SR,output='sos')
    return sosfilt(s,x)
def env(pts): return np.interp(tt,[p[0] for p in pts],[p[1] for p in pts])
def add(b,x,t,g=1,pan=0):
    i=int(t*SR); x=x[:max(0,N-i)]; b[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.41; b[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.41
def boom(d=2.2,f0=95):
    t=T(d); return np.tanh((np.sin(2*np.pi*np.cumsum(28+f0*np.exp(-t*9))/SR)*np.exp(-t*2.6)*1.4+bp(rng.normal(size=len(t)),40,900)*np.exp(-t*4.5)*1.5+bp(rng.normal(size=len(t)),900,7000)*np.exp(-t*20)*.8)*1.5)*.8
def whoosh(d=.45,up=True):
    t=T(d); n=rng.normal(size=len(t)); k=np.linspace(0,1,len(t)); e=np.sin(np.pi*k**(1.8 if up else .6)); return (bp(n,300,1200)*(1-k)+bp(n,1200,5000)*k)*e*.35
def gun(d,rate=12):
    x=np.zeros(int((d+.3)*SR))
    for a in np.arange(0,d,1/rate):
        t=T(.09); s=(bp(rng.normal(size=len(t)),150,3500)*np.exp(-t*55)+np.sin(2*np.pi*95*t)*np.exp(-t*40)*.6); i=int((a+rng.uniform(0,.008))*SR); x[i:i+len(s)]+=s
    return x*.6
def pluck(f,d=2.2,b=1):
    t=T(d); return sum(np.sin(2*np.pi*f*k*t*(1+.0004*k*k))*np.exp(-t*(1.6+k*1.1))/k**(1.5) for k in range(1,7))*(1-np.exp(-t*400))*.35*b
# music pads
def pad(fs,a,b,g,br=700):
    n=int((b-a+1.2)*SR); t=np.arange(n)/SR; x=np.zeros((n,2))
    for f in fs:
        for det,p in ((-.0035,-.7),(0,0),(.0035,.7)):
            ph=(f*(1+det)*t+rng.random())%1; s=(ph*2-1); x[:,0]+=s*(1-p)/2; x[:,1]+=s*(1+p)/2
    e=np.minimum(1,t/.5)*np.minimum(1,np.maximum(0,(b-a+1.2-t)/1.2)); x=np.stack([bp(x[:,c],60,br) for c in (0,1)],1)*e[:,None]*g/len(fs); i=int(a*SR); m=min(n,N-i); mu[i:i+m]+=x[:m]
A=dict(Am=[110,164.8,220,261.6],F=[87.3,130.8,174.6,220],C=[130.8,164.8,196,261.6],G=[98,146.8,196,246.9],Dm=[73.4,146.8,174.6,220],E=[82.4,164.8,207.7,246.9])
# pulse
def tick(f): t=T(.22); return np.sin(2*np.pi*f*t)*np.exp(-t*17)

def main(st,SD,W):
    global D,N,tt,fx,mu
    D=st.END; N=int(D*SR); tt=np.arange(N)/SR; fx=np.zeros((N,2)); mu=np.zeros((N,2)); g=globals()
    exec(compile(open(SD+'/cues.py').read(),'cues.py','exec'),g); fx,mu=g['fx'],g['mu']; sf.write(W+'/fx.wav',np.tanh(fx),SR)
    ir=rng.normal(size=(int(1.8*SR),2))*np.exp(-np.arange(int(1.8*SR))/SR*3.2)[:,None]; ir/=np.sqrt((ir**2).sum(0))
    wet=np.stack([fftconvolve(mu[:,c],ir[:,c])[:N] for c in (0,1)],1); m=mu*.8+wet*.42
    v,_=sf.read(W+'/voice.wav'); v=resample_poly(v,2,1); v=np.pad(v,(0,max(0,N-len(v))))[:N]
    v=bp(v,75,None); v=v+bp(v,None,220)*.35+bp(v,3000,None)*.25; r=np.sqrt(bp(v**2,None,8).clip(0)+1e-9); v=v*(np.maximum(r,.03)/.13)**-.35; v/=np.abs(v).max()
    act=(np.convolve(np.abs(v),np.ones(4800)/4800,'same')>.012).astype(float); h=np.hanning(12000); duck=1-.62*np.convolve(act,h/h.sum(),'same').clip(0,1)
    v2=np.tanh(v*1.25)*.80; vr=np.stack([fftconvolve(v2,ir[:,c]*np.exp(-np.arange(len(ir))/SR*6))[:N] for c in (0,1)],1)*.05
    fade=np.interp(tt,[0,D-.5,D-.02,D],[1,1,.35,.3])[:,None]; bed=(fx*.44+m*.62)*duck[:,None]*fade
    x=np.stack([v2,v2],1)+vr+bed; sf.write(W+'/mix.wav',np.tanh(x*1.75)/np.tanh(1.75)*.92,SR)
    db=lambda q:20*np.log10(np.sqrt((q**2).mean())+1e-9); bad=0
    for l in json.load(open(SD+'/timing.json'))['lines']:
        a,b=int(l['start']*SR),int(l['end']*SR); d=db(v2[a:b])-db(bed[a:b].mean(1)); bad+=d<1; print(f"{l['start']:5.1f} voice over bed {d:5.1f} dB {'  <-- too loud a bed' if d<1 else ''} {l['text'][:32]}")
    print('lines with a masked voice:',bad)
