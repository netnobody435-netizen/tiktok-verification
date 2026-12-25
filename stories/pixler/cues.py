"""Sound cues for Pixler: wind and crickets are the bed of the lost nights. B1 = first bomb, seen from far; H1 = second bomb (HIT1 in story.py)."""
B1=28.0; H1=39.35
def step(lo=120,hi=1100,g=.8): t=T(.12); return bp(rng.normal(size=len(t)),lo,hi)*np.exp(-t*38)*g
def metal(f=2600,d=.5): t=T(d); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(9+6*k))*g for k,g in ((1,.5),(1.47,.4),(2.33,.3),(3.61,.2)))+bp(rng.normal(size=len(t)),3000,12000)*np.exp(-t*120)*.8
def clang(f=310,d=.7): t=T(d); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(6+4*k))*g for k,g in ((1,.6),(1.59,.45),(2.41,.35),(3.9,.2)))+bp(rng.normal(size=len(t)),500,6000)*np.exp(-t*60)*.7
def wood(g=1): t=T(.18); return (np.sin(2*np.pi*170*t)*np.exp(-t*34)+bp(rng.normal(size=len(t)),200,1800)*np.exp(-t*60)*.8)*g
def paper(d=.22): t=T(d); return bp(rng.normal(size=len(t)),1800,8000)*np.sin(np.pi*np.minimum(1,t/d))**2*.35
def wail(d,a=1500,b=650): t=T(d); f=a-(a-b)*(t/d); return (np.sin(2*np.pi*np.cumsum(f)/SR)*.28+bp(rng.normal(size=len(t)),500,4200)*.7)*(t/d)**2
def reed(f,d,g=.25): t=T(d); v=1+.004*np.sin(2*np.pi*4.6*t); return sum(np.sin(2*np.pi*f*k*t*v)*a for k,a in ((1,.6),(2,.34),(3,.22),(4,.10),(5,.08)))*g*np.minimum(1,np.minimum(t/.12,(d-t)/.35)).clip(0)
def far(g=1): t=T(.9); return bp(rng.normal(size=len(t)),40,260)*np.exp(-t*6)*2.2*g   # a gun a long way off
wind=bp(rng.normal(size=N),220,1100)*(1+.45*np.sin(2*np.pi*.19*tt)); gust=bp(rng.normal(size=N),400,2600)*(1+.6*np.sin(2*np.pi*.27*tt+1)); low=bp(rng.normal(size=N),25,160); air=bp(rng.normal(size=N),90,420)
fire=bp(rng.normal(size=N),60,700)*(1+.3*np.sin(2*np.pi*1.7*tt)*np.sin(2*np.pi*.6*tt))
cr=np.sin(2*np.pi*4100*tt)*(np.sin(2*np.pi*21*tt)>0)*(np.sin(2*np.pi*1.35*tt)>.1)*.10+np.sin(2*np.pi*3650*tt)*(np.sin(2*np.pi*17*tt)>0)*(np.sin(2*np.pi*.95*tt+2)>.3)*.07; cr=bp(cr,2500,7000)
rot=np.abs(np.sin(np.pi*9.2*tt))**7; heli=bp(rng.normal(size=N),40,1000)*(.25+1.6*rot)+np.sin(2*np.pi*46*tt)*rot*.6
dsl=bp(np.sign(np.sin(2*np.pi*31*tt)+.4*np.sin(2*np.pi*15.5*tt)),50,900); clk=bp(rng.normal(size=N),900,5000)*(np.abs(np.sin(np.pi*8.5*tt))**9)
def lane(x,p):
    global fx
    fx+=(x*env(p))[:,None]
Z=lambda *q:[(0,0)]+[r for a,b,g in q for r in ((a-.03,0),(a+.08,g),(b-.08,g),(b+.03,0))]+[(D,0)]
lane(wind,Z((.1,4.95,.10),(8.4,9.9,.07),(47.8,56.95,.09),(57.05,60.55,.05),(72.05,75.2,.08),(13.98,15.7,.16),(65.5,65.6,0)))
lane(cr,Z((.1,4.95,.55),(49.0,56.95,.6),(57.05,60.5,.4),(72.05,75.2,.45)))
lane(gust,Z((9.98,11.98,.10),(12.02,13.9,.26),(15.78,17.27,.10),(17.32,20.8,.09),(69.4,71.95,.07)))
lane(dsl,[(0,0),(20.85,0),(21,.10),(23.05,.12),(23.15,.26),(24.55,.26),(24.65,.12),(26.1,.24),(26.2,.16),(27.85,.42),(27.93,0),(31.2,0),(31.35,.05),(35.25,.05),(35.35,.26),(37.9,.24),(39.3,.30),(39.42,.0),(62.9,0),(63.2,.07),(65.3,.05),(65.45,0),(D,0)])
lane(clk,[(0,0),(23.1,0),(23.2,.16),(24.55,.16),(24.65,.05),(26.2,.06),(27.85,.22),(27.93,0),(35.3,0),(35.4,.13),(39.3,.16),(39.4,0),(D,0)])
lane(fire,[(0,0),(B1,0),(B1+.2,.16),(29.1,.10),(29.2,0),(31.2,0),(31.3,.09),(35.2,.07),(35.3,0),(H1,0),(H1+.1,.30),(40.1,.22),(40.2,0),(D,0)])
lane(low,[(0,0),(29.15,0),(29.3,.22),(31.2,.18),(31.3,0),(D,0)])
lane(air,Z((40.2,43.75,.10),(43.85,45.7,.12),(60.65,63.05,.10)))
lane(heli,[(0,0),(32.6,0),(33.3,.10),(34.2,.55),(34.7,.45),(35.25,.22),(35.35,0),(45.7,0),(45.8,.60),(46.9,.50),(47.7,.28),(48.4,.07),(49.0,0),(D,0)])
for i,a in enumerate(np.arange(.95,2.2,.62)): add(fx,step(),a,.35)
def crunch(g=1): t=T(.16); return bp(rng.normal(size=len(t)),500,4200)*np.exp(-t*22)*(1+.8*np.sin(2*np.pi*70*t))*g
for a in np.arange(10.1,11.95,.55): add(fx,crunch(),a,.50,-.1); add(fx,crunch(.7),a+.24,.45,.2)
for a in (16.0,16.55,16.95): add(fx,crunch(),a,.5)
for a in np.arange(17.4,19.05,.57): add(fx,crunch(),a,.55)
for a in np.arange(19.15,20.7,.30): add(fx,crunch(.6),a,.38,rng.uniform(-.4,.4))
for a in np.arange(69.45,71.9,.42): add(fx,crunch(.7),a,.42,rng.uniform(-.3,.3))
# first bomb: far off, then nothing
add(fx,boom(2.2,75),B1+.02,1.05); add(fx,far(1.6),B1+.30,.6)
for a in (31.7,31.82,31.93,32.5,32.6,33.0): add(fx,far(.7),a,.28,.5)
def click(f=2400): t=T(.05); return (np.sin(2*np.pi*f*t)*.4+bp(rng.normal(size=len(t)),2000,9000))*np.exp(-t*110)
def static(d): t=T(d); return bp(rng.normal(size=len(t)),900,3200)*np.minimum(1,np.minimum(t/.02,(d-t)/.05)).clip(0)*(1+.5*np.sin(2*np.pi*9*t))
add(fx,click(),31.45,.5); add(fx,static(.32),31.48,.14)
for k in range(5): add(fx,gun(.26,11),34.35+k*.17,.16,.2)
add(fx,(lambda t:bp(rng.normal(size=len(t)),300,9000)*np.exp(-t*45)*1.8)(T(.2)),H1,1.4); add(fx,boom(2.0,120),H1,1.55); add(fx,clang(230,.9),H1,.65)
for a,f in ((.38,330),(.55,240),(.66,410)): add(fx,clang(f,.5),H1+a,.32,rng.uniform(-.5,.5))
# the ward: a drip, then a door
for a in (40.5,41.35,42.2,43.05): t=T(.05); add(fx,np.sin(2*np.pi*(1700)*t)*np.exp(-t*80)*.4,a,.32,.3)
for k in range(4): add(fx,metal(1900,.12),42.05+k*.21,.05,.3)
for i,a in enumerate(np.arange(43.95,45.7,.54)): add(fx,step(300,2400,.9),a,.6)
add(fx,wood(1),44.05,.3)
# the sky: one soft note for each star, then the pointer
for i,a in enumerate((51.1,51.2,51.3,51.4,51.5,51.6,51.7)): add(mu,pluck((587.3,659.3,784,880,1046.5,1174.7,1318.5)[i],1.6),a,.30,-.3+.1*i)
add(fx,whoosh(.6),51.92,.20); add(mu,pluck(1568,3.0),52.48,.62); add(mu,pluck(784,3.0),52.48,.4)
for i,a in enumerate(np.arange(53.2,56.95,.545)): add(fx,step(),a,.42)
for i in range(8): add(fx,click(1500),56.02+i*.045,.10,-.6+i*.17)
# the wrong base
add(fx,click(900),57.12,.9); add(fx,clang(420,.3),57.12,.35); t=T(1.3); add(fx,(np.sin(2*np.pi*100*t)+.5*np.sin(2*np.pi*200*t))*.10*np.minimum(1,(1.3-t)/.3),57.14,.7)
for a in (57.35,57.45,58.55): add(fx,metal(1500,.16),a,.40,-.4 if a<57.4 else .4)
for a in np.arange(60.75,61.8,.42): add(fx,wood(.6),a,.32)
for k in range(9): add(fx,click(1300),61.95+k*.075,.22,.2)
add(fx,wood(.7),61.98,.3); add(fx,static(.45),62.55,.10)
for i,a in enumerate(np.arange(63.25,65.4,.56)): add(fx,step(),a,.45)
add(fx,metal(2600,1.0),65.5,.10)
for a in np.arange(67.3,69.3,.55): add(fx,step(120,1500,.8),a,.5); 
for a in np.arange(67.3,69.3,.275): t=T(.09); add(fx,bp(rng.normal(size=len(t)),180,2600)*np.exp(-t*45)*.8,a,.22)   # a snare a long way off
for c in (2.4,5.0,8.35,9.95,12.0,13.95,15.75,17.3,19.1,20.85,23.1,24.6,26.2,31.25,33.2,35.3,37.9,43.8,45.75,49.65,51.0,53.1,55.2,60.6,61.9,63.1,65.45,67.2,69.35,72.0): add(fx,whoosh(.38),c-.25,.17)
# score: D minor for the lost nights, F and C for the mountain, silence after the first bomb and after the helicopter
pad(A['Dm'],0,2.5,.28,520); pad(A['Am'],2.4,5.0,.28,600); pad(A['F'],5.0,8.3,.28,950); pad(A['Dm'],8.35,10.0,.26,520); pad(A['F'],10.0,12.0,.28,1100); pad(A['Am'],12.0,14.0,.28,750); pad(A['Dm'],14.0,15.7,.28,500); pad(A['E'],15.75,17.3,.26,700); pad(A['F'],17.3,19.1,.30,1000); pad(A['C'],19.1,20.8,.33,1300)
pad(A['Am'],20.9,23.1,.28,800); pad(A['Dm'],23.1,26.1,.30,620); pad(A['E'],26.2,27.8,.34,560); pad(A['Dm'],31.2,33.1,.27,600); pad(A['Am'],33.2,35.3,.33,900); pad(A['F'],35.3,37.8,.28,700); pad(A['E'],37.9,39.2,.32,640)
pad(A['Dm'],40.4,42.0,.20,420); pad(A['Am'],42.0,43.8,.22,520); pad(A['F'],43.8,45.7,.30,950); pad(A['Dm'],45.8,47.7,.28,520)
pad(A['Dm'],49.7,51.0,.20,440); pad(A['F'],51.0,53.1,.32,1300); pad(A['C'],53.1,55.2,.32,1200); pad(A['G'],55.2,56.9,.32,1100); pad(A['E'],57.05,58.4,.32,520); pad(A['Dm'],58.45,60.6,.28,520); pad(A['Am'],60.6,63.0,.25,640)
pad(A['F'],63.1,65.4,.33,1100); pad(A['C'],65.45,67.2,.33,1250); pad(A['G'],67.2,69.3,.32,1100); pad(A['F'],69.35,72.0,.34,1150); pad(A['C'],72.0,74.4,.38,1350)
for f,a,d in ((146.8,.1,2.3),(220,2.5,2.4),(261.6,5.1,3),(146.8,8.4,1.5),(349.2,10.1,1.8),(146.8,14,1.6),(349.2,17.4,1.6),(392,19.2,1.5),(220,21,2),(164.8,26.3,1.5),(146.8,40.5,1.5),(174.6,43.9,1.7),(146.8,49.8,1.1),(523.3,52.5,1.6),(392,54.4,1.5),(349.2,63.2,2),(392,65.5,1.6),(293.7,67.3,1.8),(349.2,69.5,2.2),(392,72.1,2.2)): add(mu,reed(f,d),a,.30)
for n,a in ((293.7,.15),(440,.95),(349.2,1.75),(220,2.6),(329.6,3.5),(523.25,4.4),(349.2,5.2),(523.25,6.0),(698.5,6.8),(523.25,7.6),(293.7,8.5),(440,9.2),(698.5,10.1),(880,10.9),(659.3,12.1),(523.25,13.0),(293.7,14.1),(349.2,14.6),(440,15.1),(415.3,15.9),(329.6,16.7),(698.5,17.4),(880,18.2),(1046.5,19.2),(1318.5,20.0),(440,21.0),(523.25,21.8),(659.3,22.5),(293.7,23.3),(349.2,24.1),(440,24.9),(329.6,26.3),(311.1,27.0),
 (293.7,31.4),(440,32.3),(523.25,33.3),(659.3,34.1),(349.2,35.4),(440,36.2),(523.25,37.0),(329.6,38.0),(293.7,40.6),(349.2,41.4),(440,42.4),(329.6,43.2),(698.5,43.9),(880,44.6),(1046.5,45.2),(293.7,46.0),(440,49.8),(523.25,50.4),(1046.5,53.3),(783.99,54.0),(659.3,54.7),(783.99,55.4),(987.8,56.05),(1174.7,56.4),(329.6,57.3),(293.7,58.6),(349.2,59.5),(440,60.7),(523.25,61.5),(659.3,62.3),(698.5,63.2),(880,64.0),(1046.5,64.7),(783.99,65.6),(1046.5,66.4),(987.8,67.4),(783.99,68.3),(698.5,69.5),(880,70.3),(1046.5,71.1),(1046.5,72.1),(1318.5,72.9),(1568,73.7)): add(mu,pluck(n,2.4),a,.36,rng.uniform(-.3,.3))
