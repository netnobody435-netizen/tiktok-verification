"""Sound cues for Craig: the sea is the bed. H1, H2 = shells (HIT1, HIT2 in story.py), H3 = bomb (HIT3)."""
H1=29.47; H2=31.07; H3=60.47; DIVE=39.5
def step(lo=120,hi=1100,g=.8): t=T(.12); return bp(rng.normal(size=len(t)),lo,hi)*np.exp(-t*38)*g
def metal(f=2600,d=.5): t=T(d); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(9+6*k))*g for k,g in ((1,.5),(1.47,.4),(2.33,.3),(3.61,.2)))+bp(rng.normal(size=len(t)),3000,12000)*np.exp(-t*120)*.8
def clang(f=310,d=.7): t=T(d); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(6+4*k))*g for k,g in ((1,.6),(1.59,.45),(2.41,.35),(3.9,.2)))+bp(rng.normal(size=len(t)),500,6000)*np.exp(-t*60)*.7
def wood(g=1): t=T(.18); return (np.sin(2*np.pi*170*t)*np.exp(-t*34)+bp(rng.normal(size=len(t)),200,1800)*np.exp(-t*60)*.8)*g
def paper(d=.22): t=T(d); return bp(rng.normal(size=len(t)),1800,8000)*np.sin(np.pi*np.minimum(1,t/d))**2*.35
def lap(d=.7,hi=1800): t=T(d); return bp(rng.normal(size=len(t)),250,hi)*np.sin(np.pi*(t/d)**.6)**2*.5
def splash_(d=1.1,g=1): t=T(d); return (bp(rng.normal(size=len(t)),300,6500)*np.exp(-t*5)+np.sin(2*np.pi*np.cumsum(120*np.exp(-t*6)+40)/SR)*np.exp(-t*7)*.8)*g
def wail(d,a=1500,b=650): t=T(d); f=a-(a-b)*(t/d); return (np.sin(2*np.pi*np.cumsum(f)/SR)*.28+bp(rng.normal(size=len(t)),500,4200)*.7)*(t/d)**2
def reed(f,d,g=.25): t=T(d); v=1+.004*np.sin(2*np.pi*4.6*t); return sum(np.sin(2*np.pi*f*k*t*v)*a for k,a in ((1,.6),(2,.34),(3,.22),(4,.10),(5,.08)))*g*np.minimum(1,np.minimum(t/.12,(d-t)/.35)).clip(0)
def bubble(f=500): t=T(.09); return np.sin(2*np.pi*np.cumsum(f*(1+5*t))/SR)*np.sin(np.pi*t/.09)*.3
def far(g=1): t=T(.9); return bp(rng.normal(size=len(t)),40,260)*np.exp(-t*6)*2.2*g   # a gun a long way off
sea_=bp(rng.normal(size=N),120,900)*(1+.7*np.sin(2*np.pi*.23*tt+1)); wind=bp(rng.normal(size=N),220,1100)*(1+.45*np.sin(2*np.pi*.19*tt)); fire=bp(rng.normal(size=N),60,700)*(1+.3*np.sin(2*np.pi*1.7*tt)*np.sin(2*np.pi*.6*tt)); deep=bp(rng.normal(size=N),25,160)
def lane(x,p):
    global fx
    fx+=(x*env(p))[:,None]
lane(sea_,[(0,.15),(6.2,.12),(6.35,.05),(8.7,.05),(8.85,0),(18.5,0),(18.7,.10),(23.1,.10),(23.3,.18),(27.4,.12),(31.6,.10),(33.1,.08),(33.3,0),(38.0,0),(38.2,.08),(39.45,.08),(39.55,0),(42.2,0),(42.4,.13),(45.7,.12),(45.8,0),(48.25,0),(48.4,.13),(54.1,.15),(54.3,.05),(56.3,.05),(56.5,.03),(58.5,.03),(58.7,.10),(63,.06),(63.2,.10),(65.4,.08),(65.6,0),(70.3,0),(70.5,.14),(72.8,.10),(72.95,.05),(75,.06)])
lane(wind,[(0,.05),(6.3,.04),(8.8,.01),(11,.05),(12.7,.05),(16,.07),(16.2,0),(65.4,0),(65.6,.06),(70.3,.05),(70.5,.03),(75,.04)])
lane(fire,[(0,0),(29.4,0),(29.7,.16),(31.5,.24),(33.2,.24),(33.3,.10),(38,.10),(38.2,.34),(39.45,.34),(39.55,0),(60.4,0),(60.8,.22),(61.1,.16),(61.2,.04),(63.0,.02),(63.1,0),(75,0)])
lane(deep,[(0,0),(39.5,0),(39.6,.75),(42.1,.55),(42.35,0),(45.7,0),(45.85,.6),(48.15,.55),(48.35,0),(75,0)])
eng=np.sign(np.sin(2*np.pi*38*tt+.4*np.sin(2*np.pi*3*tt)))*.3+np.sin(2*np.pi*76*tt)*.2; eng=bp(eng,30,420)
lane(eng,[(0,0),(18.7,0),(18.9,.12),(23.1,.14),(23.3,.42),(27.3,.36),(27.5,.22),(29.4,.2),(31.6,.06),(33,0),(58.6,0),(58.8,.12),(60.4,.12),(60.55,0),(63.1,0),(63.3,.14),(65.4,.12),(65.6,0),(75,0)])
dsl=bp(np.sign(np.sin(2*np.pi*27*tt)+.4*np.sin(2*np.pi*13.5*tt)),50,900); lane(dsl,[(0,0),(50.2,0),(50.9,.12),(52.2,.26),(52.4,.18),(54.0,.14),(54.2,0),(75,0)])
for a in (.35,1.3,2.35,3.4,4.5,42.6,43.7,44.3,45.1,48.6,49.3,50.1,50.9,51.6,70.7,71.6,72.3,73.4,74.3): add(fx,lap(rng.uniform(.6,.9)),a,.42,rng.uniform(-.5,.5))
# shed, car, post office, table
for k in range(12): t=T(.03); add(fx,bp(rng.normal(size=len(t)),2500,9000)*np.exp(-t*160)*.8,9.55+k*.25 if k<6 else 9.55+k*.25,.30,.2)
for a in (8.9,9.1,9.3): add(fx,metal(2100,.14),a,.18,-.2)
t=T(.5); add(fx,(np.sin(2*np.pi*np.cumsum(420+260*np.sin(2*np.pi*3.1*t))/SR)*.12+bp(rng.normal(size=len(t)),900,4000)*.10)*np.sin(np.pi*t/.5),11.15,.8); add(fx,clang(210,.4),11.75,.28)
for i,a in enumerate(np.arange(12.85,16.1,.655)): add(fx,step(400,3600,.8) if a<14.6 else step(),a,.5)
add(fx,paper(.42),16.42,1.4); add(fx,paper(.36),16.95,1.2)
for a,b in ((17.33,17.77),(18.0,18.4)):
    for q in np.arange(a,b,.055): t=T(.05); add(fx,bp(rng.normal(size=len(t)),2200,7500)*np.hanning(len(t))*.5,q,.55,.2)
# night: far guns, her own guns, the two shells
for a in (22.35,22.62,22.85): add(fx,far(),a,.4,rng.uniform(-.4,.4))
for a in (23.7,24.25,24.75,25.15): add(fx,boom(.7,120),a,.42); add(fx,far(),a+.35,.3)
for a in (25.6,26.0,26.4,26.8,27.2,27.75,28.2,28.6,29.02): add(fx,far(1.2),a,.55,-.4)
for a,s_ in ((28.3,-.5),(28.75,.4),(29.05,0)): add(fx,splash_(.9,.7),a,.35,s_)
add(fx,wail(.5),H1-.5,.34,-.4); add(fx,boom(1.6,120),H1,1.35); add(fx,clang(240,.9),H1,.6); add(fx,(lambda t:bp(rng.normal(size=len(t)),300,9000)*np.exp(-t*45)*1.8)(T(.2)),H1,1.2)
for a in (30.02,30.28,30.52,30.85): add(fx,far(1.2),a,.45,.5)
add(fx,wail(.45,1800,800),H2-.45,.32,.5); add(fx,boom(1.8,140),H2,1.45); add(fx,clang(290,.9),H2,.65); add(fx,(lambda t:bp(rng.normal(size=len(t)),300,9000)*np.exp(-t*45)*1.8)(T(.2)),H2,1.3)
# below: fists on steel, then the gear comes away
for a in (33.3,33.48,33.66,33.95,34.13,34.31): add(fx,clang(150,.35),a,.42)
for h,f in zip((.70,1.15,1.55,1.95,2.35,2.55),(330,260,210,370,240,190)): add(fx,metal(1700,.2),34.45+h-.22,.35,-.2); add(fx,clang(f,.7),34.45+h+.30,.50,rng.uniform(-.2,.3))
for i in range(4): add(fx,step(),37.35+i*.2,.5)
# the jump: everything stops
add(fx,step(),38.45,.8); add(fx,splash_(1.0,1.2),DIVE-.02,1.0)
for i in range(26): add(fx,bubble(rng.uniform(260,900)),DIVE+.12+1.7*rng.random()**1.4,.40,rng.uniform(-.5,.5))
for i in range(14): add(fx,bubble(rng.uniform(300,800)),45.9+2.2*rng.random(),.25,rng.uniform(-.5,.5))
for a in (46.35,47.2): t=T(1.3); add(fx,bp(rng.normal(size=len(t)),40,240)*np.sin(np.pi*t/1.3)**2*1.8,a,.6,(-.5,.5)[a>47])   # something large goes by
for k in range(14): t=T(.03); add(fx,bp(rng.normal(size=len(t)),1800,7000)*np.exp(-t*150)*.9,48.4+k*.139,.32)   # the hours
# out of the water
add(fx,wood(1.0),52.45,.6); add(fx,splash_(.9,.7),52.85,.7); add(fx,splash_(.7,.4),53.3,.5); add(fx,wood(1.1),53.95,.6)
for i in range(7): t=T(.05); add(fx,np.sin(2*np.pi*(1500+300*(i%3))*t)*np.exp(-t*80)*.4,54.35+i*.29,.30,rng.uniform(-.3,.3))   # drops
for i,a in enumerate(np.arange(56.5,58.5,.66)): add(fx,wood(.8),a,.42)
for a,f in ((56.7,3200),(57.6,3000),(7.0,3150),(7.9,2950)): t=T(.32); add(fx,np.sin(2*np.pi*np.cumsum(f-900*t/.32+200*np.sin(2*np.pi*14*t))/SR)*np.sin(np.pi*t/.32)*.10,a,.45,.4)
# Sicily
for i in range(9): add(fx,far(.8),58.67+i*.24,.38,rng.uniform(-.5,.5))
add(fx,wail(.85),H3-.85,.42); add(fx,boom(2.0,120),H3,1.45); add(fx,clang(200,1.0),H3,.6); add(fx,(lambda t:bp(rng.normal(size=len(t)),300,9000)*np.exp(-t*45)*1.8)(T(.2)),H3,1.3)
for a in (63.40,63.55,63.90,64.10,64.35,64.65,64.95,65.15): add(fx,boom(.8,110),a,.27,rng.uniform(-.3,.3))
for i,a in enumerate(np.arange(65.6,67.3,.64)): add(fx,step(),a,.5)
for a in (67.5,68.4,69.6,73.2,74.1): t=T(.2); f=rng.uniform(3300,4000); add(fx,np.sin(2*np.pi*np.cumsum(f+500*np.sin(2*np.pi*20*t))/SR)*np.sin(np.pi*t/.2)*.10,a,.45,rng.uniform(-.5,.5))
t=T(.10); [add(fx,sum(np.sin(2*np.pi*f*np.arange(int(.22*SR))/SR) for f in (349,440))*np.hanning(int(.22*SR))*.12,a,.35,.5) for a in (69.3,69.6)]
for c in (3.1,6.35,8.8,11.0,12.75,16.15,18.65,21.2,23.2,25.4,27.4,29.9,33.2,38.1,42.3,44.0,45.75,48.3,50.75,56.4,58.55,63.1,65.5,67.3,70.4,72.85): add(fx,whoosh(.38),c-.25,.17)
# score: slow swell in D minor, out for the shells and for the dive, back with the sun
pad(A['Dm'],0,3.0,.26,560); pad(A['Am'],3.1,6.2,.26,640); pad(A['F'],6.4,8.7,.26,900); pad(A['C'],8.8,12.6,.26,950); pad(A['G'],12.75,16.0,.26,900); pad(A['E'],16.15,17.3,.24,620); pad(A['F'],17.3,18.6,.26,850)
pad(A['Dm'],18.7,23.1,.30,460); pad(A['Am'],23.2,25.3,.32,620); pad(A['E'],25.4,29.2,.32,640); pad(A['Dm'],33.3,35.9,.26,480); pad(A['Am'],35.9,38.0,.28,700)
pad(A['Dm'],40.3,42.2,.20,300); pad(A['F'],42.3,44.0,.29,900); pad(A['G'],44.0,45.7,.27,850); pad(A['Dm'],45.8,48.2,.26,380); pad(A['F'],48.3,49.5,.29,850); pad(A['G'],49.5,50.7,.31,1000); pad(A['C'],50.75,54.0,.36,1250)
pad(A['Am'],56.4,58.5,.28,850); pad(A['E'],58.6,60.2,.28,560); pad(A['Dm'],61.3,63.0,.22,440); pad(A['G'],63.1,65.4,.28,800); pad(A['F'],65.5,67.3,.30,1050); pad(A['C'],67.3,70.3,.31,1150); pad(A['Am'],70.4,72.7,.28,800); pad(A['C'],72.85,74.3,.36,1300)
for f,a,d in ((146.8,.1,2.9),(220,3.2,3),(174.6,6.45,2.2),(261.6,8.9,2),(329.6,10.9,1.8),(293.7,12.8,3),(146.8,18.8,4.2),(146.8,33.4,2.4),(349.2,42.4,1.6),(392,44.1,1.6),(440,48.4,1.2),(493.9,49.6,1.2),(523.3,50.9,1.7),(659.3,52.5,1.5),(220,56.5,1.9),(146.8,61.4,1.6),(349.2,65.6,1.7),(392,67.4,1.4),(329.6,68.9,1.4),(220,70.5,2.2),(261.6,72.9,1.6)): add(mu,reed(f,d),a,.32)
for n,a in ((293.7,.2),(440,.95),(349.2,1.7),(293.7,2.45),(329.6,3.3),(440,4.1),(523.25,4.9),(440,5.6),(349.2,6.5),(523.25,7.2),(698.5,7.9),(659.3,8.9),(523.25,9.6),(783.99,10.3),(659.3,11.1),(523.25,11.9),(587.3,12.9),(493.9,13.7),(783.99,14.5),(587.3,15.3),(329.6,16.3),(440,17.5),(523.25,18.1),(293.7,18.9),(220,20.1),(293.7,21.4),(349.2,22.4),
 (293.7,40.5),(349.2,41.3),(523.25,42.4),(698.5,43.1),(587.3,44.1),(783.99,44.9),(293.7,46.0),(349.2,46.9),(698.5,48.4),(880,49.0),(783.99,49.6),(987.8,50.2),(1046.5,50.9),(1318.5,51.6),(1046.5,52.4),(1568,53.2),(440,54.6),(659.3,56.5),(523.25,57.4),(293.7,61.5),(220,62.3),(587.3,63.2),(493.9,64.2),(698.5,65.6),(880,66.4),(1046.5,67.4),(783.99,68.2),(659.3,69.0),(1046.5,69.7),(440,70.5),(523.25,71.3),(659.3,72.1),(783.99,72.95),(1046.5,73.6),(1318.5,74.2)): add(mu,pluck(n,2.4),a,.36,rng.uniform(-.3,.3))
