"""Sound cues for Pirga. Same scope as every cues.py (see engine/mix.py). The hits sit on HIT1 and HIT2 from story.py."""
H1,H2=24.0,28.95
S=dict(s02=3.1,s03=6.95,s04=8.6,s05=11.4,s06=14.9,s07=17.65,s08=19.8,s09=21.3,s10=22.75,s10b=24.95,s11=27.2,s11b=30.5,s12=31.8,s13=33.65,s14=36.4,s15=39.2,s16=41.65,s17=44.6,s18=47.9,s18b=50.9,s19=54.45,s20=56.65,s21=58.55,s21b=60.5,s22=64.0,s23=67.0,s24=69.0)
def thud(f=70,d=.4): t=T(d); return np.sin(2*np.pi*f*t*(1-.3*t))*np.exp(-t*13)*.8+bp(rng.normal(size=len(t)),200,1800)*np.exp(-t*30)*.5
def stone(d=.5): t=T(d); return bp(rng.normal(size=len(t)),180,1500)*(np.exp(-t*7)*(.55+.45*np.sin(2*np.pi*23*t+2*np.sin(9*t))))*.8
def crumble(d=1.2,g=14):
    x=np.zeros(int((d+.2)*SR))
    for a in np.sort(rng.uniform(0,1,int(d*g))**1.6*d): t=T(.07); q=(bp(rng.normal(size=len(t)),700,5200)*np.exp(-t*70))*rng.uniform(.2,.9); i=int(a*SR); x[i:i+len(q)]+=q
    return x
def step(): t=T(.12); return bp(rng.normal(size=len(t)),120,1100)*np.exp(-t*38)*.8
def paper(): t=T(.22); return bp(rng.normal(size=len(t)),1800,8000)*np.sin(np.pi*np.minimum(1,t/.2))**2*.35
def bell(f,d=1.5): t=T(d); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(2+k))*g for k,g in ((1,.5),(2.76,.3),(5.4,.15)))
# air: morning breeze, sea, fire, silence under the rubble
w=bp(rng.normal(size=N),250,1300)*(1+.4*np.sin(2*np.pi*.27*tt))
fx+=(w*env([(0,.07),(3,.05),(8.5,.05),(8.7,.012),(11.3,.012),(11.5,.07),(14.8,.07),(15,.05),(17.6,.05),(28.9,.05),(30.4,.09),(31.75,.05),(31.9,.004),(33.6,.004),(33.7,.07),(39.2,.06),(41.6,.05),(41.8,.006),(47.8,.012),(48,.06),(54.4,.05),(54.5,.008),(58.5,.008),(58.7,.035),(64,.05),(71.9,.05)]))[:,None]
sea=bp(rng.normal(size=N),120,900)*(.5+.5*np.sin(2*np.pi*.19*tt))**2; fx+=(sea*env([(0,0),(6.9,0),(7.1,.16),(8.5,.16),(8.6,0),(11.35,0),(11.5,.17),(14.8,.17),(14.95,0),(71.9,0)]))[:,None]
cr=bp(rng.normal(size=N)*(rng.random(N)>.9987)*13,500,5000)+bp(rng.normal(size=N),70,420)*.07
fx+=(cr*env([(0,.42),(3.0,.42),(3.15,0),(20,0),(20.2,.3),(27.2,.3),(28.2,.3),(28.4,0),(28.94,0),(29.3,.25),(31.7,.35),(31.9,.03),(33.6,.03),(33.7,.4),(41.6,.4),(41.8,.03),(47.8,.03),(48,.16),(54.4,.1),(54.5,0),(66.9,0),(67.1,.3),(68.9,.3),(69.1,0),(71.9,0)]))[:,None]
# birds in the morning, one last peace
for a in (3.5,4.4,5.3,6.2,9.6,10.7,15.6,16.8,64.6,65.7):
    t=T(.16); q=np.sin(2*np.pi*(2900*t+2300*t*t+40*np.sin(60*t)))*np.sin(np.pi*t/.16)*.10
    for k in (0,.2): add(fx,q,a+k,.5,rng.uniform(-.7,.7))
t=T(1.5); add(fx,np.tanh(sum(np.sin(2*np.pi*f*t) for f in (110,146.8,165)))*np.sin(np.pi*t/1.5)**.6*.25,12.0,.45,-.3)   # ship's horn
# engines
eng=np.zeros(N)
for f in (71,73.4,107,110.2,143): eng+=(((np.cumsum(f*(1+.01*np.sin(2*np.pi*.5*tt+f)))/SR)%1)*2-1)*(70/f)
eng=bp(eng,45,900)*.2+bp(rng.normal(size=N),70,800)*.08
fx+=(eng*env([(0,0),(16.9,0),(17.6,.12),(19.75,.9),(19.95,.35),(20.6,.25),(21.3,.3),(22.3,.2),(22.8,.12),(23.9,.2),(24.6,.05),(27.2,.12),(28.6,.2),(29.3,.03),(31.8,0),(33.6,0),(33.8,.65),(34.5,.9),(35.0,.35),(35.5,.9),(36.2,.5),(36.8,.1),(38,0),(60.3,0),(60.8,.2),(62,.35),(63.8,.15),(64.2,0),(71.9,0)]))[:,None]
# hook: stones settling
add(fx,crumble(1.6,16),.05,.7); add(fx,boom(2.0,50),0,.5); add(fx,crumble(.8,12),2.0,.4,.3)
# the bombs
add(fx,boom(1.6,85),20.1,.55,.05); add(fx,crumble(.9,20),20.35,.2); add(fx,boom(1.4,70),20.57,.3,.4)
add(fx,boom(1.6,90),21.72,.6,-.1); add(fx,crumble(.9,22),21.95,.22)
crack=lambda: (lambda t: bp(rng.normal(size=len(t)),300,9000)*np.exp(-t*60)*1.6)(T(.12))
t=T(1.0); fade=np.minimum(1,(1.0-t)/.35); add(fx,np.sin(2*np.pi*(1500*t-430*t*t))*t*fade*.10,H1-1.12,.5)   # falling bomb
add(fx,boom(1.8,105),H1,1.0); add(fx,crack(),H1,1.0); add(fx,crumble(1.0,20),H1+.25,.2)
add(fx,bell(1250,1.2),25.0,.10,.2); [add(fx,bell(1700,.3),25.05+.17*k,.05*(.8**k),.2) for k in range(9)]; add(fx,crumble(1.8,9),25.1,.4)
add(fx,boom(2.6,115),H2,1.35); add(fx,crack(),H2,1.7)
for k,a in enumerate((.42,.62,.85,1.05,1.42)): add(fx,boom(1.4,46-4*k),H2+a,(.3,.2,.2,.25,.7)[k],(-.4,.3,-.2,.4,0)[k])
add(fx,crumble(1.0,14),H2+.3,.15); add(fx,crumble(1.3,30),30.35,.6); rt=T(2.4); add(fx,bp(rng.normal(size=len(rt)),35,260)*np.interp(rt,[0,.2,.4,1.1,1.45,2.4],[0,.5,.2,.2,.55,0]),H2+.25,1.0)
# in the dark: ears ringing, a heart, a few grains
t=T(1.8); add(fx,np.sin(2*np.pi*3150*t)*np.exp(-t*1.8)*.05,31.85,.9)
for a in (32.1,32.95,41.9,42.75,43.6,44.45,45.3): add(mu,tick(46),a,.95); add(mu,tick(43),a+.21,.6)
add(fx,crumble(.9,6),32.5,.35,-.3)
# the second and third wave, far bombs
for a,g,p in ((34.2,.4,-.5),(35.1,.35,.5),(35.9,.4,.2)): add(fx,boom(1.8,60),a,g,p)
add(fx,gun(.55),34.55,.16,-.3); add(fx,gun(.5),35.65,.16,.3)
# running, digging
for i,a in enumerate(np.arange(39.25,41.6,.17)): add(fx,step(),a+rng.uniform(-.02,.02),.55*(.6+.4*(i%2)),rng.uniform(-.4,.4))
for a in (39.7,40.5,41.2): add(fx,stone(.4),a,.35,.3); add(fx,thud(60),a+.3,.3,.3)
for i,a in enumerate((.55,1.05,1.5,1.85,2.15,2.4,2.6)): add(fx,stone(.5),41.65+a-.12,.75,(-.3,.3)[i%2]); add(fx,crumble(.6,16),41.65+a+.1,.4,(-.3,.3)[i%2]); add(mu,pluck([196,220,261.6,293.7,329.6,392,440][i],2.2),41.65+a,.42)
add(fx,crumble(.8,8),44.7,.3); t=T(.25); add(fx,bp(rng.normal(size=len(t)),150,1400)*np.exp(-((t-.05)/.03)**2)*.8,46.28,.55)   # hands meet
# after
fl=bp(rng.normal(size=N),200,1400)*(np.sin(2*np.pi*2.1*tt+1.5*np.sin(2*np.pi*.6*tt))>.55); fl=bp(fl,None,1200); fx+=(fl*env([(0,0),(14.85,0),(15,.10),(17.6,.10),(17.7,0),(47.85,0),(48,.17),(50.8,.17),(51,0),(68.95,0),(69.1,.11),(71.9,.08)]))[:,None]
for i,a in enumerate(np.arange(50.95,54.3,.605)): add(fx,step(),a,.32,-.2); add(fx,step(),a+.12,.26,.2)
for k in range(8): add(fx,paper(),54.5+.12+k*.23,.7,(.4,-.4)[k%2])
add(fx,bell(2100,1.6),56.8,.10); add(mu,pluck(587.3,2.6),56.72,.4); add(mu,pluck(880,2.4),56.95,.3)
for i,a in enumerate(np.arange(60.6,63.9,.714)): add(fx,step(),a,.28,-.2)
for c in [S[k] for k in ('s02','s03','s04','s05','s06','s07','s08','s09','s10','s10b','s11','s13','s14','s15','s18','s18b','s19','s20','s21','s21b','s22','s23','s24')]: add(fx,whoosh(.38),c-.25,.24)
# score: low and plain. It stops at the collapse and again before the hands meet
pad(A['Am'],0,2.9,.28,480); pad(A['F'],3.1,6.95,.22); pad(A['C'],6.95,11.3,.22); pad(A['F'],11.4,14.8,.24,700); pad(A['G'],14.9,17.5,.22)
pad(A['Dm'],17.65,21.3,.26,600); pad(A['Am'],21.3,23.6,.26,700); pad(A['F'],25.0,27.2,.20,420); pad(A['E'],27.2,28.3,.28,700)
pad(A['Am'],33.7,36.4,.30,600); pad(A['F'],36.4,39.1,.26,520); pad(A['Dm'],39.2,41.6,.32,750); pad(A['G'],41.65,44.5,.26,900)
pad(A['C'],46.35,47.8,.30,1200)
for ch,a,b in (('Am',47.9,50.9),('F',50.9,54.4),('C',54.45,56.6),('G',56.65,58.5),('F',58.55,60.5),('C',60.5,64),('G',64,67),('Am',67,69),('F',69,70.6)): pad(A[ch],a,b,.26,900)
for n,a in ((440,3.3),(523.25,4.1),(392,5.0),(349.2,5.9),(329.6,7.0),(392,7.8),(523.25,8.8),(440,9.7),(349.2,11.5),(440,12.3),(523.25,13.1),(659.3,13.9),(587.3,15.0),(493.9,15.9),(392,16.8),(440,48.0),(329.6,49.3),(392,50.3),(349.2,51.2),(440,52.5),(523.25,53.9),(392,54.6),(329.6,55.6),(698.5,58.7),(523.25,59.6),(659.3,60.6),(523.25,61.6),(392,62.6),(587.3,64.1),(493.9,65.1),(392,66.1),(440,67.1),(329.6,68.1),(349.2,69.05),(440,69.9),(523.25,70.8)): add(mu,pluck(n,2.6),a,.38,rng.uniform(-.3,.3))
q=60/96/2; a=17.7; k=0
while a<28.6:
    if not 24.0<a<25.4: add(mu,bp(np.tanh(tick(55 if k%8<6 else 65.4)*3),None,900),a,(.16+.14*(a-17.7)/11)*(1.35 if k%4==0 else .8))
    a+=q; k+=1
a=39.2
while a<44.4: add(mu,bp(np.tanh(tick(55)*3),None,900),a,.26); a+=q
