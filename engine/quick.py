"""python engine/quick.py <slug> [s01,s02,...] [frames=5] [pct=28]  cheap motion check, one process per shot, two at a time; a broken shot does not stop the others.
Writes work/<slug>/quick/<shot>.jpg and sheets work/<slug>/q0.jpg, q1.jpg ... (5 shots each); prints seconds per frame at render size with time=1"""
import sys,os,subprocess,importlib.util
E=os.path.dirname(os.path.abspath(__file__)); slug=sys.argv[1]
if len(sys.argv)>2 and sys.argv[2]=='-one':
    n,k,p=sys.argv[3],int(sys.argv[4]),int(sys.argv[5]); sys.argv=[sys.argv[0],slug,'none']; exec(open(E+'/run.py').read().replace('__file__','"'+E+'/run.py"')); import cv2,numpy as np,time
    fr,_=build(n); fast(); r=[]; f=f'/tmp/_q_{slug}_{n}.jpg'; ts=[]
    for i in range(k):
        a=time.time(); fr((nfr(n)-1)*i/(k-1)/FPS); shoot(n,0,f,p); ts.append(time.time()-a); r.append(cv2.imread(f))
    cv2.putText(r[0],n,(6,30),0,.8,(255,255,255),2); os.makedirs(W+'/quick',exist_ok=True); cv2.imwrite(f'{W}/quick/{n}.jpg',np.hstack(r)); print(f'OK {n} {sorted(ts)[k//2]:.1f}s a frame at {p}%'); sys.exit()
from concurrent.futures import ThreadPoolExecutor
sp=importlib.util.spec_from_file_location('story',f'{E}/../stories/{slug}/story.py'); sys.path.insert(0,E); st=importlib.util.module_from_spec(sp); sp.loader.exec_module(st)
S=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2] not in('','all') else list(st.T); k=sys.argv[3] if len(sys.argv)>3 else '5'; p=sys.argv[4] if len(sys.argv)>4 else '28'
def go(n):
    r=subprocess.run([sys.executable,__file__,slug,'-one',n,k,p],capture_output=True,text=True); l=[x for x in r.stdout.splitlines() if x.startswith('OK ')]; print(l[0] if l else f'FAIL {n}: '+' | '.join(r.stderr.strip().splitlines()[-3:]),flush=True); return n if l else None
with ThreadPoolExecutor(2) as ex: G=[n for n in ex.map(go,S) if n]
import cv2,numpy as np
W=f'{E}/../work/{slug}'
for j in range(0,len(G),5): cv2.imwrite(f'{W}/q{j//5}.jpg',np.vstack([cv2.imread(f'{W}/quick/{n}.jpg') for n in G[j:j+5]]))
