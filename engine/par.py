"""python engine/par.py <slug> [s01,s02]  renders all shots, two at a time, one process per shot; resumable. Prints one line a shot."""
import sys,os,subprocess,importlib.util
from concurrent.futures import ThreadPoolExecutor
E=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,E); g=sys.argv[1]
sp=importlib.util.spec_from_file_location('story',f'{E}/../stories/{g}/story.py'); st=importlib.util.module_from_spec(sp); sp.loader.exec_module(st)
S=sys.argv[2].split(',') if len(sys.argv)>2 else list(st.T)
def go(n): r=subprocess.run([sys.executable,E+'/run.py',g,'render',n],capture_output=True,text=True); print(n,'ok' if r.returncode==0 else 'FAILED '+r.stderr[-400:],flush=True)
with ThreadPoolExecutor(2) as e: list(e.map(go,S))
print('ALL DONE',flush=True)
