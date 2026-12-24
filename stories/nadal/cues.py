"""Sound cues for Nadal. Same scope as every cues.py (see engine/mix.py). Hits: HIT1 27.25 (grenade), HIT2 55.3 (white phosphorus)."""
H1,H2=27.25,55.3
CUTS=(3.77,5.1,7.2,9.95,12.2,15.7,17.05,20.15,22.6,26.8,28.55,29.95,31.9,33.8,35.3,36.75,37.85,39.65,41.0,45.6,47.5,49.35,50.75,52.6,54.15,60.0,63.05,65.1,66.8,69.35,71.85,73.75)
def shot(d=.35,f=140,g=1):   # one far rifle shot
    t=T(d); return (bp(rng.normal(size=len(t)),250,3200)*np.exp(-t*42)+np.sin(2*np.pi*f*t)*np.exp(-t*28)*.5+bp(rng.normal(size=len(t)),150,900)*np.exp(-t*9)*.22)*g
def snap(): t=T(.09); return bp(rng.normal(size=len(t)),1800,9000)*np.exp(-t*75)*1.1   # a round going past
def mg(n=9,rate=10.5):
    x=np.zeros(int((n/rate+.5)*SR))
    for k in range(n): q=shot(.3,115,rng.uniform(.8,1.1)); i=int((k/rate+rng.uniform(0,.006))*SR); x[i:i+len(q)]+=q[:len(x)-i]
    return x
def step(): t=T(.13); return bp(rng.normal(size=len(t)),120,1300)*np.exp(-t*34)*.8
def grass(d=.4): t=T(d); return bp(rng.normal(size=len(t)),1600,7500)*np.sin(np.pi*t/d)**2*(.6+.4*np.sin(2*np.pi*13*t))*.4
def crumble(d=1.2,g=14):
    x=np.zeros(int((d+.2)*SR))
    for a in np.sort(rng.uniform(0,1,int(d*g))**1.6*d): t=T(.07); q=bp(rng.normal(size=len(t)),700,5200)*np.exp(-t*70)*rng.uniform(.2,.9); i=int(a*SR); x[i:i+len(q)]+=q
    return x
def click(f=2600): t=T(.12); return (np.sin(2*np.pi*f*t)*np.exp(-t*90)+np.sin(2*np.pi*f*1.53*t)*np.exp(-t*70)*.6+bp(rng.normal(size=len(t)),1500,9000)*np.exp(-t*150))*.7
def crack(): t=T(.12); return bp(rng.normal(size=len(t)),300,9000)*np.exp(-t*60)*1.6
def static(d): t=T(d); return bp(rng.normal(size=len(t)),900,3000)*(.5+.5*(np.sin(2*np.pi*7*t+3*np.sin(19*t))>-.2))*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.05)*.22
# air
w=bp(rng.normal(size=N),250,1300)*(1+.4*np.sin(2*np.pi*.27*tt))
fx+=(w*env([(0,.05),(17,.05),(43.55,.05),(43.7,.09),(45.5,.07),(56.4,.05),(56.9,.10),(60,.09),(63,.06),(66.8,.07),(69.3,.07),(69.4,.01),(71.8,.01),(71.9,.05),(75.5,.08)]))[:,None]
# insects in the grass, only when the guns stop
ins=bp(rng.normal(size=N),4200,6400)*(np.sin(2*np.pi*17*tt)>.1)*(.6+.4*np.sin(2*np.pi*.8*tt)); fx+=(ins*env([(0,0),(43.7,0),(44.2,.045),(45.4,.03),(45.6,0),(58.4,0),(59.4,.02),(63,.02),(63.1,.05),(65,.05),(65.2,0),(66.8,0),(67.2,.04),(69.3,.04),(69.4,0),(75.5,0)]))[:,None]
# rotor: two blades, about eleven beats a second, plus turbine
ph=(tt*10.8)%1; whop=bp(rng.normal(size=N),60,650)*np.exp(-ph*7)*2.2+np.sin(2*np.pi*38*tt)*np.exp(-ph*6)*1.1; tur=bp(rng.normal(size=N),2400,5200)*.10+np.sin(2*np.pi*(1850+20*np.sin(2*np.pi*.6*tt))*tt)*.012
fx+=((whop+tur)*env([(0,0),(4.7,0),(5.1,.30),(5.5,.85),(6.2,.55),(7.1,.7),(7.3,.42),(9.9,.42),(10.1,.70),(11.4,.62),(12.1,.5),(12.3,.28),(15.6,.28),(15.8,.55),(16.7,.45),(17.1,.18),(18.2,0),(65.0,0),(65.2,.10),(66.7,.08),(66.9,0),(75.5,0)]))[:,None]
# the fight: far rifles, rounds passing. It stops for the radio in the grass and for the white wall
for a,b,r,g in ((0,3.7,6,.34),(3.8,5.0,4,.16),(17.1,20.1,8,.36),(20.2,22.5,5,.26),(22.6,26.7,5,.25),(27.8,28.5,6,.2),(28.6,31.9,8,.32),(31.9,33.8,9,.36),(33.8,35.3,3,.14),(35.3,37.8,3,.14),(37.9,39.6,7,.30),(39.7,41,9,.36),(45.7,47.5,7,.28),(47.5,49.3,8,.28),(49.4,50.7,4,.16),(52.6,53.4,6,.26),(54.2,56.1,6,.28),(63.1,65.0,3,.14),(71.9,73.6,5,.2)):
    for x in np.sort(rng.uniform(a,b,int((b-a)*r))): add(fx,shot(.35,rng.uniform(100,170)),x,g*rng.uniform(.4,1),rng.uniform(-.9,.9))
    for x in np.sort(rng.uniform(a,b,int((b-a)*r*.35))): add(fx,snap(),x,g*rng.uniform(.4,.9),rng.uniform(-.9,.9))
for a in (.05,1.5,2.75,17.6,19.2,30.9,32.4,38.8,46.4,48.4): add(fx,mg(7),a,.26,rng.uniform(-.6,.6))
for a in (.35,.9,1.5,2.1,2.75,3.3,20.45,21.0,21.45,21.9,22.25,23.0,23.7,24.3): add(fx,crumble(.35,16),a,.26,rng.uniform(-.5,.5))
# radio
add(fx,static(.5),1.95,.5); add(fx,static(.35),3.80,.8,.2); add(fx,static(.25),4.62,.5,.2); add(fx,static(.4),49.4,.6); add(fx,click(1500),4.6,.4)
# landing, boots
for a in (10.95,11.15,11.4): add(fx,step(),a,.6,-.2)
for i,a in enumerate(np.arange(15.75,17.05,.24)): add(fx,step(),a,.45,.1)
for i,a in enumerate(np.arange(22.7,28.4,.42)): add(fx,step(),a,.22,-.2+.4*(i%2)); add(fx,crumble(.25,14),a+.08,.18)
for r0,r1,q,g in ((28.6,29.9,.2,.3),(30.05,31.8,.19,.4),(37.9,39.6,.17,.45),(39.65,41,.15,.5),(41,42.9,.15,.45),(60.1,63,.42,.3),(65.1,66.7,.33,.22),(72.1,73.6,.19,.45),(73.9,75.1,.27,.4)):
    for i,a in enumerate(np.arange(r0,r1,q)): add(fx,step(),a+rng.uniform(-.015,.015),g*(.75+.25*(i%2)),-.15+.3*(i%2))
for a in (30.5,38.3,39.8,40.4,41.3,42.1,60.6,61.7,62.4,72.7): add(fx,grass(.5),a,.35)
# grenades
add(fx,crack(),H1,1.25); add(fx,boom(1.6,100),H1,1.0,.1); add(fx,crumble(1.1,24),H1+.15,.4); add(fx,boom(1.4,85),H1+.72,.62,-.3); add(fx,crumble(.9,20),H1+.9,.3,-.3)
# bayonets
t=T(.3); add(fx,bp(rng.normal(size=len(t)),3000,9000)*np.sin(np.pi*t/.3)**2*.25,36.85,.6); add(fx,click(2900),37.17,.9); add(fx,click(2100),37.21,.6)
for a,p in ((36.0,-.5),(36.3,.5),(36.55,-.2),(37.5,.4),(37.7,-.4)): add(fx,click(rng.uniform(2300,3200)),a,.22,p)
# the machine gun, then nothing
add(fx,mg(22,11),41.45,.95,.1); [add(fx,snap(),a,.6,rng.uniform(-.8,.8)) for a in np.arange(41.55,43.4,.11)]; add(mu,tick(41),43.62,1.1); add(mu,tick(38),43.85,.7); t=T(1.5); add(fx,np.sin(2*np.pi*2950*t)*np.exp(-t*2)*.04,43.6,.8)
add(fx,static(.5),44.55,.22,.2)
# guns far away
for a,p in ((51.03,0),(51.47,.4),(51.87,-.4)): add(fx,crack(),a,.38,p); add(fx,boom(1.6,95),a,.45,p); add(fx,click(900),a+.35,.25,p)
def fizz(d): t=T(d); return bp(rng.normal(size=len(t)),2500,9000)*np.exp(-t*1.1)*(1+.5*np.sin(2*np.pi*23*t))*.35
for a,g,p in ((52.92,.36,.1),(53.30,.3,-.4),(53.62,.28,.4),(54.40,.32,.3),(54.77,.3,-.3)): add(fx,boom(1.6,70),a,g,p); add(fx,fizz(1.6),a+.05,g*.6,p)
t=T(.9); add(fx,np.sin(2*np.pi*(1300*t-380*t*t))*t*.10,H2-.9,.3)
add(fx,crack(),H2,1.7); add(fx,boom(2.8,115),H2,1.3); add(fx,fizz(2.6),H2+.08,.75); [add(fx,crack(),H2+q,.10,rng.uniform(-.7,.7)) for q in (.3,.42,.6,.75,.95,1.2)]
rt=T(2.6); add(fx,bp(rng.normal(size=len(rt)),35,260)*np.interp(rt,[0,.2,1.2,2.6],[0,.5,.3,0]),H2+.2,.9)
for a in (57.1,57.9,58.75,59.6): add(mu,tick(46),a,.85); add(mu,tick(43),a+.21,.5)
# night, then help
for a,p in ((63.4,-.3),(64.0,.4),(64.55,-.1)): add(fx,boom(1.8,60),a,.34,p)
for c in CUTS: add(fx,whoosh(.38),c-.25,.2)
t=T(.2); add(fx,bp(rng.normal(size=len(t)),150,1500)*np.exp(-t*22),74.75,.5)
# score: low, plain. Nothing under the radio in the grass, one held chord in the white
pad(A['Am'],0,3.7,.28,520); pad(A['F'],5.1,9.9,.26,900); pad(A['C'],9.95,12.1,.26,900); pad(A['G'],12.2,17,.24,800)
pad(A['Dm'],17.05,20.1,.28,620); pad(A['Am'],20.15,22.5,.26,480); pad(A['F'],22.6,26.7,.26,560); pad(A['Dm'],28.55,31.8,.28,700); pad(A['Am'],31.9,35.2,.30,600)
pad(A['E'],35.3,37.8,.30,760); pad(A['Am'],37.85,41.3,.34,900)
pad(A['Dm'],45.7,49.3,.26,520); pad(A['E'],50.8,54.9,.30,760); pad(A['F'],56.9,59.9,.20,900); pad(A['C'],60.0,63.0,.32,1200)
for ch,a,b in (('Dm',63.05,65.0),('G',65.1,66.7),('Am',66.8,69.3),('F',69.35,71.8),('Am',71.85,73.7),('C',73.75,74.6)): pad(A[ch],a,b,.27,950)
for n,a in ((440,5.3),(523.25,6.3),(659.3,7.3),(587.3,8.4),(523.25,9.4),(392,10.2),(440,12.5),(493.9,13.6),(392,14.8),(329.6,16),(220,20.3),(261.6,21.4),(220,22.7),(293.7,24.0),(261.6,25.4),(349.2,28.7),(293.7,30.1),(329.6,33.9),(261.6,34.7),(293.7,45.8),(349.2,46.8),(329.6,47.7),(261.6,48.6),(523.25,60.1),(659.3,60.9),(587.3,61.7),(493.9,62.4),(349.2,63.2),(440,64.2),(493.9,65.2),(587.3,66),(440,66.9),(329.6,67.9),(261.6,68.8),(349.2,69.5),(440,70.4),(523.25,71.2),(440,72),(329.6,72.9),(523.25,73.9),(392,74.7)): add(mu,pluck(n,2.6),a,.38,rng.uniform(-.3,.3))
q=60/104/2
for a0,a1,g0,g1 in ((0,3.7,.2,.22),(17.05,26.6,.15,.26),(28.55,33.7,.24,.28),(35.3,43.3,.2,.40),(50.8,55.1,.2,.36)):
    a=a0; k=0
    while a<a1: add(mu,bp(np.tanh(tick(55 if k%8<6 else 65.4)*3),None,900),a,(g0+(g1-g0)*(a-a0)/(a1-a0))*(1.35 if k%4==0 else .8)); a+=q; k+=1
