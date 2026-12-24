"""Sound cues for Davis. Same scope as every cues.py (see engine/mix.py). The hit sits on HIT1 from story.py."""
H1,G1,G2=42.87,40.05,40.75
S=dict(s02=2.17,s03=3.95,s04=6.0,s04b=8.75,s05=10.5,s06=14.25,s06b=17.2,s07=18.6,s08=21.65,s09=25.0,s10=28.9,s11=32.5,s12=34.05,s13=37.35,s14=39.1,s15=41.4,s15b=43.25,s17=47.4,s18=49.2,s19=52.2,s20=55.9,s21=59.2,s22=61.2,s23=64.75,s24=66.7,s24b=68.65,s25=70.4,s26=72.55)
Z=74.9
def bed(x,*p): 
    global fx
    fx+=(x*env([(0,p[0][1]),*p,(Z,p[-1][1])]))[:,None]
def thud(f=70,d=.4): t=T(d); return np.sin(2*np.pi*f*t*(1-.3*t))*np.exp(-t*13)*.8+bp(rng.normal(size=len(t)),200,1800)*np.exp(-t*30)*.5
def clods(d=1.2,g=14,lo=300,hi=3000):
    x=np.zeros(int((d+.2)*SR))
    for a in np.sort(rng.uniform(0,1,int(d*g))**1.6*d): t=T(.07); q=(bp(rng.normal(size=len(t)),lo,hi)*np.exp(-t*60))*rng.uniform(.2,.9); i=int(a*SR); x[i:i+len(q)]+=q
    return x
def step(): t=T(.12); return bp(rng.normal(size=len(t)),120,1100)*np.exp(-t*38)*.8
def clang(f=420,d=.9): t=T(d); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(5+2*k))*g for k,g in ((1,.5),(1.51,.4),(2.76,.3),(4.1,.2),(6.3,.12)))
def bell(f,d=1.5): t=T(d); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(2+k))*g for k,g in ((1,.5),(2.76,.3),(5.4,.15)))
def horn(d=1.7): t=T(d); return np.tanh(sum(np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t) for f in (55,55.4,110))*.9)*np.minimum(1,t/.18)*np.minimum(1,(d-t)/.5)*.35   # the liner's deep whistle
crack=lambda: (lambda t: bp(rng.normal(size=len(t)),300,9000)*np.exp(-t*60)*1.6)(T(.12))
# wind over open ground
bed(bp(rng.normal(size=N),250,1200)*(1+.4*np.sin(2*np.pi*.23*tt)),(0,.05),(2.1,.05),(3.9,.03),(6,.03),(10.4,.03),(10.6,.06),(18.5,.06),(18.7,.03),(32.4,.04),(37.3,.03),(37.5,.10),(39.0,.10),(41.5,.05),(43.3,.03),(47.3,.03),(47.45,.004),(49.1,.004),(49.3,.05),(55.8,.05),(56,.03),(59.1,.02),(59.3,.006),(61.1,.006),(61.3,.05),(70.3,.05),(70.5,.09),(72.5,.09),(72.6,.05),(Z,.05))
# sea
sea=bp(rng.normal(size=N),120,900)*(.5+.5*np.sin(2*np.pi*.19*tt))**2+bp(rng.normal(size=N),600,3000)*(.5+.5*np.sin(2*np.pi*.19*tt+.6))**4*.25
bed(sea,(0,0),(10.35,0),(10.6,.20),(18.5,.22),(18.65,0),(61.1,0),(61.35,.10),(66.6,.10),(66.8,.24),(70.3,.24),(70.45,0),(72.45,0),(72.65,.17),(Z,.15))
# tank engines and tracks
eng=np.zeros(N)
for f in (41,43.2,61.7,82.6,86): eng+=(((np.cumsum(f*(1+.02*np.sin(2*np.pi*.6*tt+f)))/SR)%1)*2-1)*(50/f)
eng=bp(eng,35,700)*.22*(1+.25*np.sin(2*np.pi*11*tt))+bp(rng.normal(size=N),60,600)*.10
bed(eng,(0,.35),(1.9,.8),(2.15,.8),(2.3,0),(8.7,0),(8.9,.3),(10.4,.4),(10.55,0),(18.55,0),(18.7,.35),(21.4,.75),(21.7,.35),(24.9,.25),(25.1,.5),(28.7,.5),(28.95,.35),(32.4,.45),(32.55,.75),(34.0,.7),(34.2,.35),(37.2,.55),(37.4,.18),(38.9,.05),(39.2,.04),(41.3,.04),(41.5,.40),(42.86,.42),(42.95,0),(49.1,0),(49.4,.14),(51.8,.45),(52.15,.2),(52.35,.35),(55.6,.75),(55.95,0),(Z,0))
def tracks(a,b,g,rate=9.5):
    for t0 in np.arange(a,b,1/rate): t=T(.05); add(fx,(bp(rng.normal(size=len(t)),700,3800)*np.exp(-t*85)+np.sin(2*np.pi*rng.uniform(900,1300)*t)*np.exp(-t*90)*.35)*g*rng.uniform(.5,1)*(.6+.4*(t0-a)/(b-a)),max(0,t0+rng.uniform(-.012,.012)),1,rng.uniform(-.25,.25))
for a,b,g in ((.0,2.12,.30),(8.9,10.4,.14),(18.7,21.6,.24),(21.7,24.9,.13),(25.1,28.8,.24),(32.5,34.0,.26),(34.3,37.3,.28),(52.3,55.8,.24)): tracks(a,b,g)
# fire
cr=bp(rng.normal(size=N)*(rng.random(N)>.9985)*13,500,5000)+bp(rng.normal(size=N),60,380)*.10*(1+.4*np.sin(2*np.pi*3.1*tt+np.sin(tt*5)))
bed(cr,(0,0),(2.1,0),(2.2,.75),(3.9,.75),(4.0,0),(43.1,0),(43.5,.45),(45.2,.75),(47.3,.6),(47.45,0),(49.2,0),(49.35,.16),(52.1,.10),(52.25,.05),(55.8,.05),(56,0),(Z,0))
add(fx,boom(1.8,60),2.17,.75); add(fx,whoosh(.5),1.85,.6)
# birds: training camp, village, the last road
for a in (6.4,7.3,8.2,20.0,71.0,71.9):
    t=T(.16); q=np.sin(2*np.pi*(2900*t+2300*t*t+40*np.sin(60*t)))*np.sin(np.pi*t/.16)*.10
    for k in (0,.2): add(fx,q,a+k,.45,rng.uniform(-.7,.7))
def gull(a,p):
    t=T(.32); f=1500+500*np.sin(np.pi*t/.32)-500*t; q=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*np.sin(np.pi*t/.32)*.05
    for k in (0,.42,.8): add(fx,bp(q,900,3500),a+k,.6,p)
gull(11.3,-.5); gull(13.0,.4); gull(62.6,.5); gull(65.4,-.4); gull(73.0,.5)
for i,a in enumerate(np.arange(8.8,10.45,.604)): add(fx,step(),a,.7,-.2); add(fx,step(),a+.02,.5,.2)     # marching
add(fx,horn(1.9),10.55,.55,-.2); add(fx,horn(1.3),17.3,.8,.1)
# church bell far away in the village
add(fx,bell(620,2.2),19.3,.10,-.5); add(fx,bell(620,2.2),20.7,.08,-.5)
# German attack: the barrage in the mist
for a,g,p in ((25.15,.5,-.5),(25.7,.35,.5),(26.5,.4,.1),(27.5,.3,-.4),(28.3,.35,.4)): add(fx,boom(1.8,58),a,g,p)
for i,a in enumerate(np.arange(25.3,28.7,.52)): add(fx,step(),a,.3,(-.4,.4)[i%2])
# mounting up: boots, hatches, starters
for i,a in enumerate(np.arange(29.0,31.4,.185)): add(fx,step(),a+rng.uniform(-.02,.02),.45,rng.uniform(-.4,.4))
for a,p in ((30.3,-.3),(31.2,.3),(32.0,0)): add(fx,clang(300,.5),a,.16,p); add(fx,thud(80,.3),a,.35,p)
# shells beside the road (dirt goes up at these times in s12)
for a,g,p in ((.50,.42,-.5),(1.05,.38,.5),(1.75,.36,-.5),(2.35,.45,.5)): add(fx,boom(1.7,85),34.05+a,g,p); add(fx,clods(.9,26),34.05+a+.25,.45,p)
# the guns
for g_,p,k in ((G1,-.2,1.0),(G2,.1,.7)): add(fx,crack(),g_,1.3*k,p); add(fx,boom(1.6,110),g_,.85*k,p)
add(fx,clang(900,.3),40.4,.12,-.2)
# the hit: armour rings, then nothing but fire
add(fx,boom(2.6,120),H1,1.35); add(fx,crack(),H1,1.9); add(fx,clang(210,2.2),H1+.01,.85); add(fx,clang(333,1.4),H1+.03,.4); add(fx,clods(1.1,18,500,5000),H1+.45,.6,-.3); add(fx,clang(520,.5),H1+.62,.14,-.5); add(fx,clang(640,.4),H1+.86,.10,.4)
t=T(3.4); add(fx,np.sin(2*np.pi*3050*t)*np.exp(-t*1.2)*np.minimum(1,t/.05)*.045,H1+.15,.9)
wf=T(1.5); add(fx,bp(rng.normal(size=len(wf)),50,420)*np.sin(np.pi*np.minimum(1,wf/1.5))**1.5*.8,43.4,.8)
# paper, a pencil, one clock
t=T(.4); add(fx,bp(rng.normal(size=len(t)),1800,8000)*np.sin(np.pi*t/.4)**2*.3,47.42,.5,.2)
for a in (47.75,48.25,48.75): t=T(.04); add(fx,bp(rng.normal(size=len(t)),1500,6000)*np.exp(-t*120)*.35,a,.5)
# night: far guns
for a,g,p in ((52.55,.35,-.6),(53.3,.3,.4),(54.1,.35,-.2),(54.8,.3,.6)): add(fx,boom(2.0,45),a+.12,g,p)
# Paris: a bell across the roofs, then the medal
add(fx,bell(392,2.6),56.2,.16,.3); add(fx,bell(392,2.6),57.7,.11,.3); add(fx,bell(2100,1.6),59.4,.09)
# gangway and dock
for i,a in enumerate(np.arange(61.3,66.5,.30)): add(fx,step(),a+rng.uniform(-.02,.02),.42*(1 if a<64.7 else .5),rng.uniform(-.3,.3))
add(fx,horn(1.8),65.0,.95,.1); add(fx,horn(1.4),68.7,.5,.2)
for c in [S[k] for k in S if k not in ('s02','s15b','s17','s24b')]: add(fx,whoosh(.38),c-.25,.22)
# score: low and plain. It stops dead at the hit, and comes back with the ship
pad(A['Am'],0,2.1,.26,480); pad(A['F'],4.0,6.0,.24); pad(A['C'],6.0,8.7,.22); pad(A['G'],8.75,10.4,.22); pad(A['F'],10.5,14.2,.26,800); pad(A['C'],14.25,18.5,.28,900)
pad(A['G'],18.6,21.6,.22); pad(A['Am'],21.65,25,.24,520); pad(A['Dm'],25,28.9,.28,600); pad(A['F'],28.9,32.4,.26,650); pad(A['Dm'],32.5,37.3,.28,700); pad(A['E'],37.4,41.9,.22,420)
pad(A['Am'],49.3,52.1,.24,520); pad(A['F'],52.2,55.8,.26,560); pad(A['Dm'],55.9,59.1,.24,650); pad(A['G'],59.2,61.1,.24,800)
pad(A['F'],61.2,64.7,.26,900); pad(A['C'],64.75,68.6,.30,1200); pad(A['G'],68.65,70.4,.28,1100); pad(A['Am'],70.4,72.5,.24,700); pad(A['C'],72.55,73.9,.30,1200)
for n,a in ((440,4.1),(349.2,5.0),(392,6.1),(523.25,7.0),(659.3,7.9),(587.3,8.8),(493.9,9.6),(349.2,10.7),(523.25,11.6),(440,12.6),(698.5,13.5),(659.3,14.4),(523.25,15.4),(392,16.4),(783.99,17.4),(493.9,18.8),(587.3,19.8),(392,20.8),(440,22.0),(329.6,23.3),(440,49.5),(329.6,50.6),(349.2,52.4),(440,53.7),(349.2,55.0),(293.7,56.1),(440,57.3),(349.2,58.4),(587.3,59.3),(493.9,60.2),(523.25,61.4),(440,62.3),(698.5,63.3),(783.99,64.9),(659.3,65.8),(523.25,66.8),(783.99,67.7),(587.3,68.8),(987.8,69.5),(440,70.5),(329.6,71.5),(523.25,72.7),(659.3,73.3),(783.99,73.9)): add(mu,pluck(n,2.6),a,.38,rng.uniform(-.3,.3))
q=60/92/2; a=25.0; k=0
while a<41.3:   # a pulse from the attack to the guns, thinner when the tanks are alone
    if not 37.3<a<39.8: add(mu,bp(np.tanh(tick(55 if k%8<6 else 65.4)*3),None,900),a,(.16+.14*(a-25)/16)*(1.35 if k%4==0 else .8))
    a+=q; k+=1
for a in (37.5,38.3,39.1,42.0): add(mu,tick(46),a,.95); add(mu,tick(43),a+.21,.6)
