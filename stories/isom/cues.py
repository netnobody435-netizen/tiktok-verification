"""Sound cues for Isom. Same scope as every cues.py (see engine/mix.py). H1 = bomb on the deck (HIT1), BM = the magazine (BOOM in story.py)."""
H1=24.55; BM=26.10
def step(lo=120,hi=1100,g=.8): t=T(.12); return bp(rng.normal(size=len(t)),lo,hi)*np.exp(-t*38)*g
def crumble(d=1.2,g=14):
    x=np.zeros(int((d+.2)*SR))
    for a in np.sort(rng.uniform(0,1,int(d*g))**1.6*d): t=T(.07); q=(bp(rng.normal(size=len(t)),700,5200)*np.exp(-t*70))*rng.uniform(.2,.9); i=int(a*SR); x[i:i+len(q)]+=q
    return x
def paper(d=.22): t=T(d); return bp(rng.normal(size=len(t)),1800,8000)*np.sin(np.pi*np.minimum(1,t/d))**2*.35
def metal(f=2600,d=.5): t=T(d); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(9+6*k))*g for k,g in ((1,.5),(1.47,.4),(2.33,.3),(3.61,.2)))+bp(rng.normal(size=len(t)),3000,12000)*np.exp(-t*120)*.8
def wood(g=1): t=T(.18); return (np.sin(2*np.pi*170*t)*np.exp(-t*34)+bp(rng.normal(size=len(t)),200,1800)*np.exp(-t*60)*.8)*g
def bell(f,d=3): t=T(d); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(.9+.8*k))*g for k,g in ((.5,.4),(1,.7),(1.19,.35),(1.56,.25),(2,.35),(2.74,.15)))*.4
def reed(f,d,g=.25):   # small pump organ: porch and church
    t=T(d); v=1+.004*np.sin(2*np.pi*4.6*t); return sum(np.sin(2*np.pi*f*k*t*v)*a for k,a in ((1,.6),(2,.34),(3,.22),(4,.10),(5,.08)))*g*np.minimum(1,np.minimum(t/.12,(d-t)/.35)).clip(0)
def wail(d): t=T(d); f=1500-650*(t/d); return (np.sin(2*np.pi*np.cumsum(f)/SR)*.28+bp(rng.normal(size=len(t)),500,4200)*.7)*(t/d)**2
def whistle(d=1.4): t=T(d); return sum(np.sin(2*np.pi*f*t*(1+.012*np.minimum(1,t/.2)-.010*np.maximum(0,t-d+.3)/.3)) for f in (277.2,329.6,415.3,493.9))*.16*np.minimum(1,np.minimum(t/.12,(d-t)/.35)).clip(0)+bp(rng.normal(size=len(t)),800,4000)*.05*np.minimum(1,(d-t)/.3)
# air
w=bp(rng.normal(size=N),220,1100)*(1+.45*np.sin(2*np.pi*.23*tt)); sea_=bp(rng.normal(size=N),120,900)*(1+.7*np.sin(2*np.pi*.17*tt+1)); fire=bp(rng.normal(size=N),60,700)*(1+.3*np.sin(2*np.pi*1.7*tt)*np.sin(2*np.pi*.6*tt))
def lane(x,p): 
    global fx
    fx+=(x*env(p))[:,None]
lane(w,[(0,.10),(4.4,.10),(4.55,.02),(8,.02),(8.1,.02),(11.9,.05),(17.2,.06),(17.4,.01),(36.5,.01),(36.7,.07),(38.5,.07),(38.7,.008),(44,.006),(49.1,.01),(49.2,.06),(54.5,.09),(54.6,.008),(56.6,.01),(58.7,.05),(68.5,.06),(73.4,.07)])
lane(sea_,[(0,0),(4.45,0),(4.6,.12),(8,.12),(11.8,.10),(11.95,0),(17.2,0),(17.4,.13),(19.5,.12),(19.7,.0),(24.6,0),(24.8,.12),(26.0,.10),(26.1,0),(31.1,0),(31.3,.10),(33.5,.08),(33.7,0),(44.0,0),(44.3,.13),(49.1,.13),(49.2,0),(73.4,0)])
for i,a in enumerate(np.arange(.15,3.3,.64)): add(fx,step(),a,.5)
add(fx,wood(1.1),3.32,.6); add(fx,metal(1300,.3),3.36,.18); add(fx,paper(.4),3.75,.9)
lib_birds=((8.9,3200),(9.6,3000),(17.9,3100),(18.6,2900))
for a,f in lib_birds: t=T(.32); add(fx,np.sin(2*np.pi*np.cumsum(f-900*t/.32+200*np.sin(2*np.pi*14*t))/SR)*np.sin(np.pi*t/.32)*.10,a,.5,.4)   # gulls
for k in range(7): add(fx,step(500,5200,.9),11.95+k*.29+rng.uniform(0,.05),.55,rng.uniform(-.4,.4)); add(fx,metal(1900,.12),11.98+k*.29,.12,rng.uniform(-.4,.4))   # shovels
for k in range(6): add(fx,bp(rng.normal(size=int(.2*SR)),150,900)*np.hanning(int(.2*SR)),11.9+k*.33,.7,-.2)
for i,a in enumerate(np.arange(14.0,17.3,.64)): add(fx,step(),a,.45)
# the planes: a low drone that arrives before the picture
eng=sum(np.sign(np.sin(2*np.pi*f*tt+np.sin(2*np.pi*.7*tt+f)))*.25 for f in (71,73.5,76,142)); eng=bp(eng,60,700); lane(eng,[(0,0),(18.9,0),(19.7,.30),(22.8,.42),(23.0,.10),(24.4,.02),(24.6,0),(73.4,0)])
add(fx,wail(H1-22.95),22.95,.55)
add(fx,boom(.9,130),H1,1.1); add(fx,metal(420,1.0),H1,1.3); add(fx,(lambda t:bp(rng.normal(size=len(t)),300,9000)*np.exp(-t*70)*1.7)(T(.12)),H1,1.8)
# one second of water, then the magazine
add(fx,boom(3.2,120),BM,1.6); add(fx,boom(2.6,60),BM+.16,1.2); add(fx,(lambda t:bp(rng.normal(size=len(t)),200,8000)*np.exp(-t*9)*1.4)(T(.8)),BM,1.2); add(fx,crumble(2.2,16),BM+.6,.35)
lane(fire,[(0,0),(26.2,0),(26.7,.30),(28,.22),(31,.20),(31.2,.10),(33.5,.07),(33.7,0),(73.4,0)])
for k in range(8): add(fx,bp(rng.normal(size=int(.25*SR)),70,500)*np.hanning(int(.25*SR)),31.15+k*.30,.6)   # launch engine
# ward: a slow clock, three days
for k in range(6): add(fx,metal(3600,.05),33.75+k*.5,.18,-.3)
for a in (33.65,34.6,35.6): t=T(.9); add(fx,bp(rng.normal(size=len(t)),250,900)*np.sin(np.pi*t/.9)**2*.5,a,.6)
for a in (36.8,37.4,38.0):
    for k in range(3): t=T(.06); add(fx,np.sin(2*np.pi*4300*t)*np.sin(np.pi*t/.06)*.07,a+k*.07,.35,.5)
# table: paper only
add(fx,paper(.45),38.65,1.2); add(fx,wood(.7),39.2,.4); add(fx,paper(.38),40.75,1.4); add(fx,paper(.45),41.25,1.2); add(fx,wood(1.1),41.8,.6)
for k in range(4): add(fx,metal(3600,.05),42.2+k*.5,.12,-.3)
for i,a in enumerate(np.arange(49.25,51.0,.64)): add(fx,step(),a,.45)
for k,a in enumerate(np.arange(51.2,54.4,.42)): t=T(.40); add(fx,bp(rng.normal(size=len(t)),500,3200)*np.sin(np.pi*t/.40)**2*.5,a,.4,(-.4,.4)[k%2]); add(fx,wood(.4),a+.2,.18,-.4)
add(fx,paper(.2),55.70,1.4); add(fx,paper(.28),55.85,1.6)
# train
ch=np.zeros(N)
for k,a in enumerate(np.arange(56.4,58.9,.155)): t=T(.13); q=bp(rng.normal(size=len(t)),120,2200)*np.exp(-t*22)*(1.2 if k%4==0 else .8); i=int(a*SR); ch[i:i+len(q)]+=q
fx+=(ch*env([(0,0),(56.3,0),(56.7,.35),(58.4,.95),(58.65,.5),(59.1,.0),(73.4,0)]))[:,None]; add(fx,whistle(1.3),56.45,.55,-.2)
# school, ground, stones
for a in (58.85,60.75): add(fx,bell(294,3.6),a,.45)
for i,a in enumerate(np.arange(58.8,61.3,.27)): add(fx,step(),a+rng.uniform(-.05,.05),.14,rng.uniform(-.5,.5))
for a in (61.8,62.6,63.3,66.3,67.2,71.2): t=T(.2); f=rng.uniform(3300,4000); add(fx,np.sin(2*np.pi*np.cumsum(f+500*np.sin(2*np.pi*20*t))/SR)*np.sin(np.pi*t/.2)*.10,a,.5,rng.uniform(-.5,.5))
for k in range(5): add(fx,bp(rng.normal(size=int(.12*SR)),200,1500)*np.hanning(int(.12*SR))*.7,64.2+k*.44,.25,.3)
for c in (4.5,8.05,11.85,13.9,17.3,19.6,31.1,33.6,36.6,44.1,47.35,49.15,51.1,54.55,58.65,61.55,64.1,66.0,68.6,70.65): add(fx,whoosh(.38),c-.25,.18)
# score: a pump organ hymn shape of our own, with plucked notes. Out for the ship, out again for the second envelope
pad(A['Am'],0,3.2,.24,600); pad(A['Dm'],4.5,7.9,.26,620); pad(A['C'],8.05,11.8,.25,900); pad(A['F'],11.85,13.8,.25,900); pad(A['G'],13.9,15.6,.25,900); pad(A['C'],15.6,17.2,.26,950); pad(A['F'],17.3,19.5,.30,1000); pad(A['Dm'],19.6,22.9,.30,520)
pad(A['Dm'],31.2,33.5,.24,480); pad(A['F'],33.6,36.5,.24,560); pad(A['Am'],36.6,38.5,.26,620); pad(A['E'],38.6,41.6,.26,540)
pad(A['Am'],44.2,47.3,.26,700); pad(A['E'],47.35,49.0,.25,620); pad(A['F'],49.15,51.0,.26,850); pad(A['G'],51.1,54.4,.28,950); pad(A['E'],54.55,56.5,.26,700)
pad(A['Am'],56.65,58.6,.30,1000); pad(A['F'],58.65,61.5,.32,1100); pad(A['G'],61.55,64.0,.31,1100); pad(A['C'],64.1,65.9,.32,1200); pad(A['F'],66.0,68.5,.32,1150); pad(A['Am'],68.6,70.6,.27,750); pad(A['C'],70.65,72.4,.34,1200)
for f,a,d in ((220,.1,3),(261.6,1.6,1.6),(174.6,4.6,3.2),(261.6,8.1,1.9),(329.6,10.0,1.8),(349.2,11.9,1.9),(293.7,14.0,1.6),(329.6,15.6,1.6),(174.6,33.7,2.8),(220,36.7,1.8),(220,44.3,3),(261.6,49.2,1.8),(293.7,51.2,1.6),(246.9,52.8,1.6),(207.7,54.6,1.8),
 (261.6,56.8,1.8),(349.2,58.8,1.4),(440,60.2,1.3),(392,61.6,1.2),(493.9,62.8,1.2),(523.3,64.1,1.9),(440,66.1,1.2),(349.2,67.3,1.2),(329.6,68.7,1.9),(392,70.7,1.2),(523.3,71.9,1.4)): add(mu,reed(f,d),a,.34)
for n,a in ((440,.2),(523.25,.95),(659.3,1.7),(523.25,2.45),(440,3.4),(293.7,4.7),(349.2,5.7),(440,6.7),(523.25,8.2),(659.3,8.95),(783.99,9.7),(659.3,10.6),(698.5,12.0),(523.25,12.8),(587.3,14.1),(493.9,14.9),(523.25,15.7),(659.3,16.5),(698.5,17.4),(880,18.2),(698.5,19.0),
 (293.7,31.4),(349.2,32.4),(349.2,33.8),(440,34.8),(523.25,35.8),(440,36.8),(329.6,37.8),(415.3,39.0),(329.6,40.2),(440,44.5),(523.25,45.4),(659.3,46.3),(493.9,47.5),(415.3,48.3),(523.25,49.3),(698.5,50.2),(587.3,51.2),(783.99,52.0),(587.3,52.8),(493.9,53.6),(659.3,54.8),(415.3,55.7),
 (659.3,56.9),(880,57.5),(1046.5,58.1),(698.5,58.9),(880,59.6),(1046.5,60.4),(783.99,61.7),(987.8,62.5),(1174.7,63.3),(1046.5,64.2),(783.99,65.0),(698.5,66.1),(880,66.9),(1046.5,67.7),(659.3,68.8),(523.25,69.7),(783.99,70.8),(1046.5,71.6),(1318.5,72.3)): add(mu,pluck(n,2.6),a,.36,rng.uniform(-.3,.3))
