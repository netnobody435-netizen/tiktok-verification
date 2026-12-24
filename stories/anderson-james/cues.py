"""Sound cues for Anderson. A clarinet tune starts at home, breaks off in the jungle, and is finished at the end."""
H1,H2,H3=.40,35.45,43.40
CUTS=[2.4,4.35,7.1,10.9,13.2,15.3,17.0,20.3,24.6,27.6,29.95,33.55,35.8,37.9,39.85,42.5,44.0,53.4,55.6,57.45,59.7,62.3,65.35,69.0,71.0]
def cl(f,d,g=1):
    t=T(d+.12); v=1+.004*np.sin(2*np.pi*5.1*t)*np.clip((t-.25)/.4,0,1); ph=2*np.pi*np.cumsum(f*v)/SR; e=np.minimum(1,t/.05)*np.minimum(1,np.maximum(0,(d+.12-t)/.12))*(1-.18*t/(d+.12))
    x=sum(np.sin(k*ph)*a for k,a in ((1,1),(2,.05),(3,.42),(4,.04),(5,.2),(7,.10),(9,.05))); return (bp(x,120,3200)*.34+bp(rng.normal(size=len(t)),900,3500)*.012)*e*g
def thud(f=70,d=.4): t=T(d); return np.sin(2*np.pi*f*t*(1-.3*t))*np.exp(-t*13)*.8+bp(rng.normal(size=len(t)),200,1800)*np.exp(-t*30)*.5
def knock(): t=T(.3); return np.sin(2*np.pi*190*t)*np.exp(-t*32)*.9+np.sin(2*np.pi*1450*t)*np.exp(-t*45)*.25+bp(rng.normal(size=len(t)),300,5000)*np.exp(-t*45)*1.3
def crack(): t=T(.14); return bp(rng.normal(size=len(t)),500,9000)*np.exp(-t*55)*1.6
def zip_(): t=T(.16); return bp(rng.normal(size=len(t)),2200,9000)*np.exp(-((t-.05)/.022)**2)*.8
def step(): t=T(.12); return bp(rng.normal(size=len(t)),120,1100)*np.exp(-t*38)*.8
def rustle(d=.35): t=T(d); return bp(rng.normal(size=len(t)),1500,7500)*np.sin(np.pi*t/d)**2*(.6+.4*np.sin(2*np.pi*21*t))*.5
def bell(f,d=1.5): t=T(d); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(2+k))*g for k,g in ((1,.5),(2.76,.3),(5.4,.15)))
# air
w=bp(rng.normal(size=N),250,1300)*(1+.4*np.sin(2*np.pi*.27*tt))
fx+=(w*env([(0,.05),(7,.05),(7.2,.05),(13.1,.05),(13.3,.01),(17,.01),(17.1,.05),(24.5,.06),(48.3,.05),(48.5,.0),(49.6,.012),(50.8,.03),(53.4,.05),(55.5,.05),(55.7,.01),(57.4,.01),(57.5,.05),(62.2,.05),(62.4,.008),(65.3,.008),(65.4,.10),(68.9,.10),(69.1,.035),(74.3,.035)]))[:,None]
# insects of the jungle; they stop with everything else
ins=bp(rng.normal(size=N),4200,6800)*(.5+.5*np.sin(2*np.pi*17*tt))*(.6+.4*np.sin(2*np.pi*.7*tt)); fx+=(ins*env([(0,.035),(7,.035),(7.1,0),(24.6,0),(24.8,.07),(27.5,.07),(28,.03),(30,.07),(35.3,.07),(35.6,.015),(48.3,.02),(48.4,0),(50.9,0),(53.3,.045),(53.4,0),(68.9,0),(69.2,.05),(70.9,.05),(71.1,0),(74.3,0)]))[:,None]
sea=bp(rng.normal(size=N),120,900)*(.5+.5*np.sin(2*np.pi*.19*tt))**2; fx+=(sea*env([(0,0),(65.2,0),(65.5,.3),(68.8,.3),(69.1,0),(74.3,0)]))[:,None]
for a in (7.6,8.5,9.7,11.3,12.4,24.9,26.2,30.6,32.3,51.8,52.7,69.4,70.2,71.6,73.0):
    t=T(.16); q=np.sin(2*np.pi*(2900*t+2300*t*t+40*np.sin(60*t)))*np.sin(np.pi*t/.16)*.09
    for k in (0,.2): add(fx,q,a+k,.5,rng.uniform(-.7,.7))
# rotors
rot=np.zeros(N); ph=(tt*13.5)%1; rot=bp(rng.normal(size=N),50,700)*np.exp(-ph*5)*1.5+np.sin(2*np.pi*27*tt)*.35*np.exp(-ph*3)
fx+=(rot*env([(0,0),(19.6,0),(20.4,.55),(22,.75),(24.2,.3),(24.9,0),(74.3,0)]))[:,None]
# far firing, near firing. It goes dull when we are close to his face
def fire(a,b,g,dens,lo=None,seed=1):
    r=np.random.default_rng(seed); t0=a
    while t0<b:
        d=r.uniform(.15,.5); q=gun(d,r.uniform(9,12)); q=bp(q,None,lo) if lo else q; add(fx,q,t0,g*r.uniform(.5,1),r.uniform(-.8,.8)); t0+=d+r.uniform(.05,dens)
fire(.55,2.35,.14,.4,1600,2); fire(2.4,4.3,.13,.4,1500,3); fire(4.4,7.0,.09,.5,500,4)
fire(27.7,29.8,.34,.15,2600,5); fire(29.95,33.4,.05,1.0,400,6)
fire(35.6,37.85,.50,.08,None,7); fire(35.8,39.8,.34,.15,3000,8); fire(39.9,42.45,.16,.3,420,9); fire(42.5,43.2,.10,.3,380,10); fire(43.6,46.3,.05,.6,300,11)
for a in (.8,1.3,1.9,2.7,3.3,3.9,4.9,5.8,28.2,28.7,29.2,35.7,36.0,36.3,36.7,37.1,37.4,37.8,38.1,38.5,39.0,39.4): add(fx,zip_(),a,.45,rng.uniform(-.8,.8))
# the three hits
t=T(.38); add(fx,bp(rng.normal(size=len(t)),500,2600)*np.sin(np.pi*t/.38)**2*.10,H1-.38,.5,-.5)
add(fx,knock(),H1,1.5); add(fx,thud(85,.5),H1,1.1); add(fx,rustle(.3),H1+.12,.4); add(fx,thud(60,.3),.66,.25)
add(fx,crack(),H2,1.9); add(fx,knock(),H2,1.0); add(fx,boom(1.0,90),H2,.5); add(fx,rustle(.5),H2+.1,.5)
add(fx,knock(),H3,1.6); add(fx,thud(85,.5),H3,1.2); add(fx,rustle(.3),H3+.12,.35)
# feet
for i,a in enumerate(np.arange(7.2,10.8,.64)): add(fx,step(),a,.35,.1)
for i,a in enumerate(np.arange(11.0,12.0,.3)): add(fx,step(),a,.18,.4)
for i,a in enumerate(np.arange(17.05,20.25,.561)): [add(fx,step(),a+rng.uniform(-.015,.015),.55,rng.uniform(-.7,.7)) for _ in range(4)]
for a in np.arange(24.7,27.5,.62): add(fx,rustle(.3),a,.16,rng.uniform(-.4,.4))
for a in np.arange(30.0,35.3,.6): add(fx,step(),a,.4,-.2); add(fx,rustle(.35),a+.1,.45,rng.uniform(-.5,.5))
for a in (35.62,35.7,35.78): add(fx,thud(65),a,.7,rng.uniform(-.5,.5)); add(fx,rustle(.3),a,.5)
# his hand; then a heart; then light, one far soft blow, and nothing
add(fx,rustle(.5),44.4,.5,-.3); add(fx,rustle(.25),45.0,.5); add(fx,rustle(.5),45.5,.45,-.4); add(fx,rustle(.6),46.6,.3)
for a in (39.95,40.8,41.65,44.1,44.95,45.8,46.65,47.45): add(mu,tick(46),a,1.0); add(mu,tick(43),a+.21,.65)
b=bp(boom(1.4,60),None,170); add(fx,b,48.36,.8)
for i in range(44): a=48.75+rng.uniform(0,1.9); t=T(.07); add(fx,bp(rng.normal(size=len(t)),600,3000)*np.sin(np.pi*t/.07)**2,a,.10*(1-(a-48.6)/2.6),rng.uniform(-.7,.7))
# after
add(fx,rustle(.4),51.5,.35); add(fx,step(),52.2,.3); fl=bp(rng.normal(size=N),200,1400)*(np.sin(2*np.pi*2.1*tt+1.5*np.sin(2*np.pi*.6*tt))>.55); fl=bp(fl,None,1200); fx+=(fl*env([(0,0),(53.3,0),(53.5,.07),(55.5,.07),(55.6,0),(74.3,0)]))[:,None]
add(fx,bell(2100,1.6),55.75,.10); add(fx,knock(),57.7,.18)
t=T(1.6); add(fx,np.tanh(sum(np.sin(2*np.pi*f*t) for f in (87.3,110,130.8)))*np.sin(np.pi*t/1.6)**.6*.22,65.9,.5,-.3)
for a in (66.4,67.5,68.2): t=T(.3); add(fx,np.sin(2*np.pi*(1500*t-900*t*t))*np.sin(np.pi*t/.3)*.07,a,.6,.4)
for c in CUTS: add(fx,whoosh(.36),c-.24,.18)
# score. The tune: at home whole phrases, over the jungle pieces of it, then only the end
C4,D4,E4,F4,G4,A4,B4,C5,D5,E5=261.6,293.7,329.6,349.2,392,440,493.9,523.3,587.3,659.3
def tune(ns,g=.55,p=0):
    for f,a,d in ns: add(mu,cl(f,d),a,g,p)
tune([(E4,7.15,.45),(G4,7.6,.45),(C5,8.05,.9),(B4,8.95,.3),(A4,9.25,.6),(G4,9.85,.9),(A4,10.95,.45),(G4,11.4,.45),(E4,11.85,.9),(D4,12.75,.42)],.42)
tune([(E4,13.2,.45),(G4,13.65,.45),(C5,14.1,.9),(D5,15.0,.3),(E5,15.3,.75),(D5,16.05,.45),(C5,16.5,.5)],.62)
tune([(A4,17.1,.45),(C5,17.55,.45),(B4,18.0,.9),(G4,18.9,.9),(A4,20.4,.6),(G4,21.0,.6),(E4,21.6,1.3),(D4,23.0,1.4)],.36)
tune([(E4,25.0,.6),(G4,25.6,.6),(C5,26.2,1.2)],.26); tune([(E4,30.4,.6),(G4,31.0,.6),(B4,31.6,1.7)],.2); tune([(E4,33.9,.5),(G4,34.4,.98)],.2)   # and there it stops
tune([(E4,54.2,.7),(G4,54.9,.7),(A4,55.7,1.4)],.24)
tune([(E4,69.05,.5),(G4,69.55,.5),(C5,70.05,.95),(D5,71.0,.35),(E5,71.35,.85),(D5,72.2,.45),(C5,72.65,1.45)],.60)
pad(A['Am'],0,6.9,.20,420)
for ch,a,b in (('C',7.1,8.9),('F',8.95,10.8),('Am',10.9,12.6),('G',12.7,13.1),('C',13.2,14.9),('G',15.0,15.9),('C',16.0,16.9),('F',17.05,18.8),('G',18.9,20.2)): pad(A[ch],a,b,.24,900)
pad(A['Am'],20.35,24.4,.26,700); pad(A['F'],24.6,27.4,.22,520); pad(A['Dm'],27.6,29.8,.30,700); pad(A['Am'],30.0,33.4,.24,560); pad(A['F'],33.55,35.2,.22,480)
pad(A['E'],35.8,39.7,.26,650); pad(A['Am'],39.9,42.3,.16,300); pad([82.4,164.8],43.9,47.6,.16,260)
for ch,a,b in (('F',50.95,53.2),('C',53.4,55.4),('F',55.6,57.2),('Am',57.45,59.5),('F',59.7,62.1),('C',62.3,65.1),('F',65.35,67.1),('G',67.15,68.7),('Am',69.05,69.95),('F',70.05,70.95),('G',71.0,72.4),('C',72.65,73.9)): pad(A[ch],a,b,.26,900)
for n,a in ((C4,53.45),(G4,54.4),(F4,55.65),(A4,56.1),(C5,56.6),(A4,57.5),(E4,58.5),(F4,59.75),(A4,60.7),(C5,61.5),(G4,62.35),(C5,62.95),(E5,63.9),(D5,64.7),(A4,65.4),(F4,66.2),(D5,67.2),(B4,68.0)): add(mu,pluck(n,2.6),a,.36,rng.uniform(-.3,.3))
q=60/96/2; a=35.8; k=0
while a<39.7:
    add(mu,bp(np.tanh(tick(55 if k%8<6 else 65.4)*3),None,900),a,.24*(1.3 if k%4==0 else .8)); a+=q; k+=1
