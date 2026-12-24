import os,json,subprocess,numpy as np,soundfile as sf
M=os.path.expanduser('~/.kokoro'); URL='https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/'
def main(st,SD,W):
    os.makedirs(M,exist_ok=True)
    for f in ('kokoro-v1.0.onnx','voices-v1.0.bin'):
        if not os.path.exists(f'{M}/{f}'): subprocess.run(['curl','-fsSL','-o',f'{M}/{f}',URL+f],check=True)
    from kokoro_onnx import Kokoro
    k=Kokoro(f'{M}/kokoro-v1.0.onnx',f'{M}/voices-v1.0.bin'); SR=24000; t=.05; out=[]; tl=[]
    for s,x,g in st.L:
        x_=x   # SAY={'1941':'nineteen forty-one'}: what the voice says; captions keep the written form
        for q,r in getattr(st,'SAY',{}).items(): x_=x_.replace(q,r)
        a,_=k.create(x_,voice=st.VOICE,speed=st.SPEED,lang='en-us'); w=np.convolve(np.abs(a),np.ones(240)/240,'same'); i=np.where(w>.008)[0]
        a=a[max(0,i[0]-240):i[-1]+900].copy(); a[-600:]*=np.linspace(1,0,600); d=len(a)/SR; tl.append(dict(shot=s,text=x,start=round(t,3),end=round(t+d,3))); out.append((t,a)); t+=d+g
        print(f"{tl[-1]['start']:6.2f} {tl[-1]['end']:6.2f} {s} {x}")
    v=np.zeros(int((t+.1)*SR),'f4')
    for t0,a in out: i=int(t0*SR); v[i:i+len(a)]+=a
    sf.write(f'{W}/voice.wav',v,SR); json.dump(dict(lines=tl,total=t),open(f'{SD}/timing.json','w'),indent=1); print('total',round(t,2))
