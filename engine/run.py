"""python engine/run.py <slug> tts | still <shot> t,t | sheet | render | blend | audio | sync | compose | qc
Everything story-specific lives in stories/<slug>/story.py. Work files go to work/<slug>/ (not committed)."""
import sys,os,importlib.util,glob,subprocess
E=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(E); sys.path.insert(0,E)
slug,mode=sys.argv[1:3]; W=os.path.join(ROOT,'work',slug); os.makedirs(W,exist_ok=True); SD=os.path.join(ROOT,'stories',slug)
sp=importlib.util.spec_from_file_location('story',os.path.join(SD,'story.py')); st=importlib.util.module_from_spec(sp); sp.loader.exec_module(st)
FPS=st.FPS; T=st.T
def nfr(n): return round(T[n][1]*FPS)-round(T[n][0]*FPS) if n in T else 30
REAL=getattr(st,"REAL",False) is True   # instancing, surfaces, wet ground, bloom and light beams: engine/real.py
def build(n):
    import bpy,lp; from lp import ANIM; lp._REAL[0]=REAL
    camf=getattr(st,n)(); cam=bpy.context.scene.camera
    if REAL: import real; real.finish()
    for o in [q for q in bpy.context.scene.objects if q.type=='MESH' and not REAL]: o.visible_diffuse=False; o.visible_glossy=False
    def frame(t):
        for o,f in ANIM: f(t)
        camf(t)
    return frame,cam
def shoot(n,t,path,pct=100):
    if REAL: import real; return real.shoot(path,pct)
    import bpy; s=bpy.context.scene; s.render.resolution_percentage=pct; s.render.filepath=path; bpy.ops.render.render(write_still=True)
PCT=getattr(st,'PCT',100)   # 67: a third of the time; captions.py cleans and enlarges the frames. AO then takes 1 ray, not 4
def fast():
    import bpy
    if PCT<100:
        for m in bpy.data.materials:
            for q in m.node_tree.nodes:
                if q.type=='AMBIENT_OCCLUSION': q.samples=1
def bake(n,frame,cam):
    import bpy; from lp import ANIM
    s=bpy.context.scene; N=nfr(n); s.frame_start=1; s.frame_end=N; obs=[]
    for o,_ in ANIM:
        if o not in obs: obs.append(o)
    obs.append(cam)
    for i in range(N):
        frame(i/FPS)
        for o in obs:
            if isinstance(o,bpy.types.NodeSocket): o.keyframe_insert('default_value',frame=i+1); continue
            for p in ('location','scale','rotation_quaternion' if o.rotation_mode=='QUATERNION' else 'rotation_euler'): o.keyframe_insert(p,frame=i+1)
if mode=='still':
    n=sys.argv[3]; fr,_=build(n)
    for a in sys.argv[4].split(','): fr(float(a)); shoot(n,float(a),f'{W}/still_{n}_{float(a):.2f}.jpg'); print(f'{W}/still_{n}_{float(a):.2f}.jpg')
elif mode=='sheet':   # cheap motion check: 8 small frames per shot, 6 shots per sheet
    import cv2,numpy as np; rows=[]
    for n in T:
        fr,_=build(n); r=[]
        for k in range(8):
            fr((nfr(n)-1)*k/7/FPS); shoot(n,0,'/tmp/_m.jpg',20); im=cv2.imread('/tmp/_m.jpg')
            if k==0: cv2.putText(im,n,(4,22),0,.6,(255,255,255),2)
            r.append(im)
        rows.append(np.hstack(r))
    for j in range(0,len(rows),6): cv2.imwrite(f'{W}/sheet{j//6}.jpg',np.vstack(rows[j:j+6])); print(f'{W}/sheet{j//6}.jpg')
elif mode=='render':  # resumable; one process per shot keeps memory flat
    if len(sys.argv)>3:
        n=sys.argv[3]; d=f'{W}/frames/{n}'; os.makedirs(d,exist_ok=True); fr,_=build(n); fast()
        for i in range(nfr(n)):
            p=f'{d}/{i:04d}.jpg'
            if os.path.exists(p): continue
            fr(i/FPS); shoot(n,0,p[:-4]+'_tmp.jpg',PCT); os.rename(p[:-4]+'_tmp.jpg',p)
    else:
        for n in T:
            r=subprocess.run([sys.executable,__file__,slug,'render',n],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); print(n,'ok' if r.returncode==0 else 'FAILED',flush=True)
elif mode=='blend':
    import bpy; os.makedirs(f'{W}/blend',exist_ok=True)
    for n in T: fr,c=build(n); bake(n,fr,c); bpy.ops.wm.save_as_mainfile(filepath=f'{W}/blend/{n}.blend',compress=True)
elif mode=='tts': import voice; voice.main(st,SD,W)
elif mode=='audio': import mix; mix.main(st,SD,W)
elif mode in('compose','preview'): import captions; captions.main(st,SD,W,ROOT,sys.argv[3] if mode=='preview' else None)
elif mode=='sync': import sync; sync.main(st,W)
elif mode=='qc': import qc; qc.main(st,W,ROOT)
