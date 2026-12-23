"""librosa: does each big hit in the picture have its sound on it? Also reads the beat grid of any music file.
run.py <slug> sync      -> checks st.HITS against the finished sound; exit 1 when one is off
python engine/sync.py song.wav -> bpm and beat times, for cutting to a supplied, licensed track"""
import sys,json,numpy as np
TOL=.07
def grid(path):
    import librosa
    y,sr=librosa.load(path,sr=None,mono=True); _,b=librosa.beat.beat_track(y=y,sr=sr,tightness=400,units='time')
    if len(b)<8: return None
    i=np.arange(len(b)); T,t0=np.polyfit(i,b,1); r=float(np.abs(b-(t0+i*T)).max())   # a line through all beats beats the reported tempo
    return dict(bpm=round(60/T,2),first=round(float(t0),3),beat=round(float(T),4),worst_ms=round(r*1000),steady=r<.03,beats=[round(float(x),3) for x in b])
def main(st,W):
    import librosa
    y,sr=librosa.load(W+'/fx.wav',sr=22050,mono=True); hop=128; e=librosa.onset.onset_strength(y=y,sr=sr,hop_length=hop); tt=librosa.times_like(e,sr=sr,hop_length=hop); bad=0
    for h in getattr(st,'HITS',[]):
        t=h[0]; m=(tt>t-.5)&(tt<t+.5); p=float(tt[m][e[m].argmax()]); loud=float(e[m].max()/(np.percentile(e,95)+1e-9)); ok=abs(p-t)<=TOL and loud>1; bad+=not ok
        print(f"{'PASS' if ok else 'FAIL'} hit {t:6.2f}: nearest strong sound at {p:6.2f} ({(p-t)*1000:+.0f} ms), {loud:.1f}x the busy level")
    cuts=[a for a,_ in st.T.values()][1:]; on=librosa.onset.onset_detect(onset_envelope=e,sr=sr,hop_length=hop,units='time',backtrack=False)
    far=[c for c in cuts if len(on)==0 or np.abs(on-c).min()>.2]; print(f'{len(cuts)-len(far)} of {len(cuts)} cuts have a sound within 0.2 s; silent cuts: {[round(c,2) for c in far]}'); sys.exit(1 if bad else 0)
if __name__=='__main__': print(json.dumps(grid(sys.argv[1]),indent=1))
