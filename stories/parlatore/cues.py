"""Sound cues for Parlatore: jungle insects are the bed of the tree, a two-blade thump is the sound of help. H1 = gun hits the jet, H2 = helicopter hits the ground (HIT1, HIT2 in story.py)."""
H1=23.5; H2=47.6
def step(lo=120,hi=1100,g=.8): t=T(.12); return bp(rng.normal(size=len(t)),lo,hi)*np.exp(-t*38)*g
def clang(f=310,d=.7): t=T(d); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(6+4*k))*g for k,g in ((1,.6),(1.59,.45),(2.41,.35),(3.9,.2)))+bp(rng.normal(size=len(t)),500,6000)*np.exp(-t*60)*.7
def far(g=1): t=T(.9); return bp(rng.normal(size=len(t)),40,260)*np.exp(-t*6)*2.2*g
def crack(g=1): t=T(.16); return (bp(rng.normal(size=len(t)),1400,9000)*np.exp(-t*70)*1.5+bp(rng.normal(size=len(t)),200,1200)*np.exp(-t*34)*.6)*g   # a round going by
def wood(g=1): t=T(.18); return (np.sin(2*np.pi*210*t)*np.exp(-t*34)+bp(rng.normal(size=len(t)),300,2600)*np.exp(-t*60)*1.1)*g
def click(f=2400): t=T(.05); return (np.sin(2*np.pi*f*t)*.4+bp(rng.normal(size=len(t)),2000,9000))*np.exp(-t*110)
def static(d): t=T(d); return bp(rng.normal(size=len(t)),900,3200)*np.minimum(1,np.minimum(t/.02,(d-t)/.05)).clip(0)*(1+.5*np.sin(2*np.pi*9*t))
def creak(f=190,d=.7): t=T(d); return np.sin(2*np.pi*np.cumsum(f*(1+.12*np.sin(2*np.pi*2.2*t)))/SR)*(np.abs(np.sin(2*np.pi*17*t))**3)*np.sin(np.pi*t/d)*.35
def roar(d,k=.5): t=T(d); e=np.exp(-((t/d-k)*3.4)**2); return (bp(rng.normal(size=len(t)),70,900)+.5*bp(rng.normal(size=len(t)),900,4200))*e
def reed(f,d,g=.25): t=T(d); v=1+.004*np.sin(2*np.pi*4.6*t); return sum(np.sin(2*np.pi*f*k*t*v)*a for k,a in ((1,.6),(2,.34),(3,.22),(4,.10),(5,.08)))*g*np.minimum(1,np.minimum(t/.12,(d-t)/.35)).clip(0)
cr=np.sin(2*np.pi*4300*tt)*(np.sin(2*np.pi*26*tt)>0)*(.6+.4*np.sin(2*np.pi*.31*tt))*.09+np.sin(2*np.pi*3500*tt)*(np.sin(2*np.pi*15*tt)>0)*(np.sin(2*np.pi*.8*tt+2)>.2)*.07; cr=bp(cr,2400,7500)
wind=bp(rng.normal(size=N),220,1100)*(1+.45*np.sin(2*np.pi*.19*tt)); air=bp(rng.normal(size=N),90,420); jet=bp(rng.normal(size=N),90,1500)+.35*bp(rng.normal(size=N),1500,5000)
rot=np.abs(np.sin(np.pi*5.4*tt))**8; huey=bp(rng.normal(size=N),45,900)*(.18+1.9*rot)+np.sin(2*np.pi*52*tt)*rot*.7
rl=np.abs(np.sin(np.pi*13*tt))**4; loh=bp(rng.normal(size=N),120,2200)*(.3+1.1*rl)+np.sin(2*np.pi*620*tt)*.05
prp=bp(np.sign(np.sin(2*np.pi*78*tt)+.4*np.sin(2*np.pi*39*tt)),60,900)
def lane(x,p):
    global fx
    fx+=(x*env(p))[:,None]
Z=lambda *q:[(0,0)]+[r for a,b,g in q for r in ((a-.03,0),(a+.08,g),(b-.08,g),(b+.03,0))]+[(D,0)]
lane(cr,Z((.1,6.25,.55),(18.95,21.05,.18),(21.15,22.25,.55),(27.8,36.9,.55),(41.6,45.1,.25),(49.3,51.5,.35),(71.15,72.5,.55)))
lane(wind,Z((.1,6.25,.07),(27.8,36.9,.08),(49.2,51.5,.10),(71.15,75,.08)))
lane(jet,[(0,0),(6.25,0),(6.4,.16),(9.6,.13),(9.75,.09),(12.0,.09),(12.15,.15),(13.2,.20),(14.2,.30),(14.3,0),(22.3,.02),(23.4,.42),(23.5,.0),(24.15,0),(24.25,.30),(25.7,.34),(25.8,.22),(26.6,.12),(27.2,.03),(27.7,0),(64.5,0),(64.6,.10),(66.2,.10),(66.4,.34),(67.4,.24),(68.9,.10),(69.0,0),(D,0)])
lane(air,Z((14.3,16.35,.10),(59.4,64.4,.08),(69.0,71.0,.05)))
lane(prp,[(0,0),(16.4,0),(16.5,.05),(17.6,.13),(18.7,.20),(18.85,0),(18.9,.05),(21.0,.05),(21.1,0),(D,0)])
lane(huey,[(0,0),(36.2,0),(37.0,.10),(38.5,.42),(38.6,.40),(40.3,.48),(41.5,.48),(41.6,.20),(42.7,.20),(42.8,.30),(45.1,.34),(45.2,.32),(46.5,.34),(47.5,.42),(H2,0),(51.6,0),(52.3,.18),(54.0,.24),(56.7,.12),(57.9,.10),(58.0,.40),(59.3,.36),(59.4,0),(72.5,0),(72.7,.26),(74.0,.18),(D,.08)])
lane(loh,[(0,0),(53.9,0),(54.2,.10),(55.8,.26),(56.7,.26),(56.8,.36),(57.9,.34),(58.0,0),(72.5,0),(72.6,.16),(73.6,.06),(D,.02)])
# the tree: rounds that miss
for a,p in ((.35,-.3),(.72,.4),(1.12,-.5),(1.55,.2),(1.98,.5),(2.35,-.2),(2.80,.3),(3.05,-.4),(3.42,.5),(3.80,-.1),(4.5,.2),(5.3,-.3)): add(fx,crack(),a,.46,p); add(fx,far(.8),a+.13,.26,-p)
for a in (.55,1.25,1.95,3.0,3.45): add(fx,wood(.9),a,.42,-.3)
for a in (.9,28.6,30.9,34.9,71.5): add(fx,creak(170),a,.30)
# the camp and the supply plane
add(fx,boom(1.6,70),14.62,.55); add(fx,boom(1.6,65),15.42,.5)
for a in (16.8,17.7): add(fx,gun(.55,9),a,.26,-.5)
add(fx,clang(300,.4),17.02,.35)
# the hidden gun
add(fx,creak(120,.8),21.25,.5); add(fx,clang(520,.3),22.05,.5)
add(fx,gun(.7,9),22.72,.30,.3)
for i,g in ((0,1.5),(.13,1.0),(.26,1.0)): add(fx,(lambda t:(bp(rng.normal(size=len(t)),60,900)*np.exp(-t*26)*1.8+np.sin(2*np.pi*82*t)*np.exp(-t*18)))(T(.3)),H1+i,g*1.2)
add(fx,(lambda t:bp(rng.normal(size=len(t)),300,9000)*np.exp(-t*45)*1.8)(T(.2)),H1,1.3); add(fx,roar(1.2,.2),H1+.05,.40)
t=T(1.5); add(fx,(np.sin(2*np.pi*740*t)*(np.sin(2*np.pi*4.5*t)>0))*.10,24.2,.6)
for a in (26.05,26.41): add(fx,(lambda t:bp(rng.normal(size=len(t)),120,5000)*np.exp(-t*9)*1.4)(T(.6)),a,.70); add(fx,boom(.9,110),a,.45)
add(fx,(lambda t:bp(rng.normal(size=len(t)),200,1500)*np.exp(-t*12))(T(.4)),26.72,.5)
# awake
add(fx,step(),30.95,.5); add(fx,creak(210,.5),31.6,.35); add(fx,click(),33.35,.6); add(fx,static(.55),33.45,.16); add(fx,static(.30),34.5,.12)
add(fx,clang(520,.3),35.45,.40); add(fx,click(900),36.2,.7)
# two men out, and him down
for a in (40.85,41.17): add(fx,step(60,900,1.5),a,.8)
for a in np.arange(41.0,41.5,.16): add(fx,step(),a,.4)
for a in (41.7,42.25): add(fx,creak(230,.4),a,.35)
for a in np.arange(42.85,45.1,.23): add(fx,step(120,1400,.9),a,.42,rng.uniform(-.3,.3))
for a,p in ((44.15,.4),(44.32,-.3),(44.55,.2),(44.75,-.5),(44.95,.4),(45.3,.3),(45.62,-.4),(46.0,.2)): add(fx,crack(),a,.42,p)
add(fx,gun(1.0,9),44.2,.20,.5); add(fx,gun(.9,9),45.25,.24,.4)
for a,f in ((45.33,420),(45.57,360),(45.81,500),(46.10,330)): add(fx,clang(f,.4),a,.26)
t=T(1.9); add(fx,np.sin(2*np.pi*np.cumsum(620-150*t)/SR)*np.minimum(1,t/.4)*.12,45.65,.7)
add(fx,(lambda t:bp(rng.normal(size=len(t)),300,9000)*np.exp(-t*45)*1.8)(T(.2)),H2,1.2); add(fx,boom(2.2,95),H2,1.3); add(fx,clang(150,1.1),H2,.8)
for a,f in ((.16,330),(.34,240),(.52,410),(.85,290)): add(fx,clang(f,.5),H2+a,.36,rng.uniform(-.5,.5))
# dust, then the slow choice of a side
for a in (49.0,49.55,50.1): add(fx,creak(95,.9),a,.62)
add(fx,boom(1.5,70),51.02,.75); add(fx,clang(180,.8),51.03,.45); add(fx,clang(420,1.0),51.2,.18)
# the sky fills
add(fx,roar(2.0,.45),51.9,.62); add(fx,roar(1.8,.5),52.8,.45)
for a in (51.85,52.6,53.2): add(fx,boom(1.4,60),a,.40)
for a in np.arange(58.0,59.3,.2): add(fx,step(),a,.28,rng.uniform(-.4,.4))
for i,a in enumerate(np.arange(62.65,64.4,.53)): add(fx,step(300,2400,.9),a,.55)
add(fx,click(1500),65.2,.4)
for a in (72.55,): add(fx,whoosh(.5),a-.25,.2)
for c in (2.66,3.95,6.3,9.75,12.1,14.25,16.4,18.85,21.1,22.3,24.2,25.75,27.75,29.1,30.45,32.95,35.15,36.95,38.6,40.3,41.55,42.75,45.15,46.55,51.55,54.05,56.75,57.95,59.35,60.75,62.5,64.5,66.3,68.9): add(fx,whoosh(.38),c-.25,.16)
# score: D minor for the trap, a rising F when help comes; nothing after the ejection and after the crash
pad(A['Dm'],0,2.6,.28,560); pad(A['E'],2.66,3.9,.26,560); pad(A['Dm'],3.95,6.2,.28,520); pad(A['F'],6.3,9.7,.32,1200); pad(A['C'],9.75,12.0,.32,1100); pad(A['G'],12.1,14.2,.32,1100); pad(A['Am'],14.25,16.3,.30,800); pad(A['Dm'],16.4,18.8,.30,700); pad(A['E'],18.85,21.0,.28,620); pad(A['Dm'],21.1,23.3,.32,520); pad(A['E'],24.2,25.9,.32,700)
pad(A['Dm'],28.3,30.4,.18,420); pad(A['Am'],30.45,32.9,.24,560); pad(A['F'],32.95,35.0,.28,820); pad(A['E'],35.15,36.7,.30,560)
pad(A['F'],36.95,40.2,.34,1200); pad(A['C'],40.3,42.6,.34,1200); pad(A['Am'],42.75,45.0,.32,800); pad(A['E'],45.1,47.2,.34,640)
pad(A['Dm'],50.1,51.4,.16,420); pad(A['F'],51.55,54.0,.36,1300); pad(A['C'],54.05,56.7,.34,1250); pad(A['G'],56.75,59.3,.33,1150); pad(A['Am'],59.35,60.7,.28,900); pad(A['F'],60.75,62.4,.32,1050); pad(A['C'],62.5,64.4,.33,1200); pad(A['G'],64.5,66.2,.33,1200); pad(A['F'],66.3,68.8,.36,1400); pad(A['C'],68.9,71.0,.32,1050); pad(A['Dm'],71.1,72.5,.24,520); pad(A['F'],72.55,75,.38,1350)
for f,a,d in ((146.8,.1,2.4),(164.8,2.7,1.2),(146.8,4,2.1),(349.2,6.4,3),(261.6,9.8,2.1),(293.7,12.2,1.9),(220,14.3,1.9),(146.8,16.5,2.2),(164.8,21.2,1.9),(174.6,33,1.9),(164.8,35.2,1.4),(349.2,37.1,2.9),(392,40.3,2.2),(220,42.8,2.1),(349.2,51.7,2.2),(392,54.1,2.4),(293.7,56.8,2.3),(349.2,60.8,1.6),(392,62.6,1.8),(440,66.4,2.3),(392,69,2),(146.8,71.2,1.2),(349.2,72.7,2)): add(mu,reed(f,d),a,.30)
SC={'Dm':(293.7,349.2,440),'E':(329.6,415.3,493.9),'F':(349.2,440,523.25),'C':(392,523.25,659.3),'G':(392,493.9,587.3),'Am':(329.6,440,523.25)}
for c,a,b,s_ in (('Dm',.15,2.5,.8),('E',2.7,3.9,.6),('Dm',4.0,6.1,.8),('F',6.4,9.6,.55),('C',9.8,11.9,.55),('G',12.2,14.1,.5),('Am',14.3,16.2,.6),('Dm',16.5,18.7,.55),('E',18.9,20.9,.65),('Dm',21.2,23.2,.42),('E',24.3,25.7,.35),('Dm',28.4,30.2,.9),('Am',30.5,32.7,.8),('F',33.0,35.0,.7),('E',35.2,36.6,.6),('F',37.0,40.2,.45),('C',40.3,42.6,.45),('Am',42.8,45.0,.42),('E',45.2,47.0,.35),('F',51.6,54.0,.42),('C',54.1,56.6,.45),('G',56.8,59.2,.45),('Am',59.4,60.6,.55),('F',60.8,62.3,.55),('C',62.6,64.3,.5),('G',64.6,66.1,.5),('F',66.4,68.8,.42),('C',69.0,70.9,.55),('Dm',71.2,72.4,.7),('F',72.6,74.0,.45)):
    for i,a_ in enumerate(np.arange(a,b,s_)): add(mu,pluck(SC[c][i%3]*(2 if c in 'FCG' and i%4==3 else 1),2.3),a_,.34,rng.uniform(-.3,.3))
