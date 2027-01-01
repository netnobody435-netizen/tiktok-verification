"""Sound cues for Frank Volock. Earth is the thread: digging, clods, a drag. Tins with pebbles rattle; the shells do not. Silence after the one that finds him."""
H1,POP,H16,H2,H3=1.64,32.02,42.35,46.80,51.04
def step(lo=120,hi=1100,g=.8): t=T(.12); return bp(rng.normal(size=len(t)),lo,hi)*np.exp(-t*38)*g
def wood(g=1,f=170): t=T(.2); return (np.sin(2*np.pi*f*t)*np.exp(-t*30)+bp(rng.normal(size=len(t)),200,2200)*np.exp(-t*55)*.9)*g
def scrape(d): t=T(d); return bp(rng.normal(size=len(t)),160,1700)*(.55+.45*np.sin(2*np.pi*31*t))*np.sin(np.pi*np.minimum(1,t/d))**.6*.7
def metal(f=2600,d=.5): t=T(d); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(9+6*k))*g for k,g in ((1,.5),(1.47,.4),(2.33,.3),(3.61,.2)))+bp(rng.normal(size=len(t)),3000,12000)*np.exp(-t*120)*.8
def far(g=1): t=T(.7); return (bp(rng.normal(size=len(t)),50,420)*np.exp(-t*9)*2.0+bp(rng.normal(size=len(t)),400,2400)*np.exp(-t*34)*.6)*g
def crack(g=1): t=T(.16); return (bp(rng.normal(size=len(t)),1400,9000)*np.exp(-t*70)*1.5+bp(rng.normal(size=len(t)),200,1200)*np.exp(-t*34)*.6)*g
def blow(d=.9,k=9): t=T(d); return bp(rng.normal(size=len(t)),200,8000)*np.exp(-t*k)*1.4
def snap(): t=T(.2); return bp(rng.normal(size=len(t)),300,9000)*np.exp(-t*45)*1.8
def rush(d): t=T(d); f=900-420*(t/d); return (np.sin(2*np.pi*np.cumsum(f)/SR)*.22+bp(rng.normal(size=len(t)),350,3800)*.8)*(t/d)**2.4
def paper(d=.22): t=T(d); return bp(rng.normal(size=len(t)),1800,8000)*np.sin(np.pi*np.minimum(1,t/d))**2*.35
def reed(f,d,g=.25): t=T(d); v=1+.004*np.sin(2*np.pi*4.6*t); return sum(np.sin(2*np.pi*f*k*t*v)*a for k,a in ((1,.6),(2,.34),(3,.22),(4,.10),(5,.08)))*g*np.minimum(1,np.minimum(t/.12,(d-t)/.35)).clip(0)
def bird(f): t=T(.2); return np.sin(2*np.pi*np.cumsum(f+500*np.sin(2*np.pi*20*t))/SR)*np.sin(np.pi*t/.2)*.10
def crumble(d=1.2,g=14):
    x=np.zeros(int((d+.2)*SR))
    for a in np.sort(rng.uniform(0,1,int(d*g))**1.6*d): t=T(.07); q=(bp(rng.normal(size=len(t)),700,5200)*np.exp(-t*70))*rng.uniform(.2,.9); i=int(a*SR); x[i:i+len(q)]+=q
    return x
def slosh(g=1): t=T(.42); return (bp(rng.normal(size=len(t)),250,1500)*np.sin(np.pi*np.minimum(1,t/.42))**2*.8+bp(rng.normal(size=len(t)),1200,4500)*np.exp(-t*16)*.35)*g
def huey(d,f=10.6): t=T(d); return bp(rng.normal(size=len(t)),45,700)*(np.maximum(0,np.sin(2*np.pi*f*t))**5)*2.2+bp(rng.normal(size=len(t)),900,2600)*.10
def shot(g=1): t=T(.22); return (bp(rng.normal(size=len(t)),500,8000)*np.exp(-t*42)*1.3+bp(rng.normal(size=len(t)),90,700)*np.exp(-t*20)*.9)*g
def engine_(d): t=T(d); f=31+2.2*np.sin(2*np.pi*.7*t); p=2*np.pi*np.cumsum(f)/SR; return (np.sin(p)+.7*np.sin(2*p+.4)+.45*np.sin(3*p))*.22+bp(rng.normal(size=len(t)),60,420)*(.6+.4*np.sin(p*2))*.7+bp(rng.normal(size=len(t)),900,3200)*(np.maximum(0,np.sin(2*np.pi*7.3*t))**6)*.22
def ring_(d=2.6): t=T(d); return np.sin(2*np.pi*3150*t)*np.exp(-t*1.4)*.10
def lane(x,p):
    global fx
    fx+=(x*env(p))[:,None]
Z=lambda *q:[(0,0)]+[r for a,b,g in q for r in ((a-.03,0),(a+.08,g),(b-.08,g),(b+.03,0))]+[(D,0)]
def tink(f=5200,d=.35): t=T(d); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(14+9*k))*g for k,g in ((1,.5),(1.38,.35),(1.91,.2)))
def pourl(d): t=T(d); return bp(rng.normal(size=len(t)),700,3800)*(.55+.45*np.sin(2*np.pi*23*t+3*np.sin(2*np.pi*3.1*t)))*np.sin(np.pi*np.minimum(1,t/d))**.5*.5
def tubeshot(): t=T(.5); return (np.sin(2*np.pi*(150+120*np.exp(-t*30))*t)*np.exp(-t*13)*1.1+bp(rng.normal(size=len(t)),200,1500)*np.exp(-t*22)*.8)
def chime(f): t=T(1.8); return (np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*2*f*t))*np.exp(-t*2.6)*(1-np.exp(-t*200))*.35
def tank(d,f0=24): t=T(d); f=f0+1.5*np.sin(2*np.pi*.5*t); p=2*np.pi*np.cumsum(f)/SR; clk=np.maximum(0,np.sin(2*np.pi*8.3*t))**9; return (np.sin(p)+.8*np.sin(2*p+.3)+.5*np.sin(3.02*p)+.3*np.sin(5*p))*.30+bp(rng.normal(size=len(t)),40,300)*(.7+.3*np.sin(p))*1.0+bp(rng.normal(size=len(t)),900,4200)*clk*.55+bp(rng.normal(size=len(t)),2400,5200)*(np.maximum(0,np.sin(2*np.pi*3.1*t+1))**14)*.35
def prop_(d,f=88): t=T(d); p=2*np.pi*f*t; return (np.sin(p)+.6*np.sin(2*p)+.4*np.sin(3*p+1))*.25*(.8+.2*np.sin(2*np.pi*11*t))+bp(rng.normal(size=len(t)),200,1600)*.25
def horn(d=1.5): t=T(d); return sum(np.sin(2*np.pi*f*t)*g for f,g in ((92,.6),(184,.4),(138,.35),(276,.2),(368,.1)))*np.minimum(1,np.minimum(t/.12,(d-t)/.4)).clip(0)*.5
def turn(d=.5): t=T(d); u=t/d; return (bp(rng.normal(size=len(t)),900,7000)*np.sin(np.pi*u)**1.5*.8+bp(rng.normal(size=len(t)),200,900)*np.exp(-((u-.9)/.06)**2)*1.2)
def key(g=1): t=T(.07); return (bp(rng.normal(size=len(t)),1500,8000)*np.exp(-t*110)+np.sin(2*np.pi*240*t)*np.exp(-t*70)*.5)*g
def bell_(f=2100,d=1.2): t=T(d); return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.01*t))*np.exp(-t*4)*.3
wind=bp(rng.normal(size=N),180,900)*(1+.5*np.sin(2*np.pi*.21*tt)); room=bp(rng.normal(size=N),70,300); city=bp(rng.normal(size=N),90,600)*(1+.3*np.sin(2*np.pi*.17*tt)); rumble=bp(rng.normal(size=N),28,120)*(1+.7*np.sin(2*np.pi*.6*tt)); sea=bp(rng.normal(size=N),120,1400)*(1+.7*np.sin(2*np.pi*.33*tt))*(1+.4*np.sin(2*np.pi*.91*tt)); rn=bp(rng.normal(size=N),1400,8000)*.8+bp(rng.normal(size=N),300,1400)*.5

def clunk(g=1): t=T(.9); return (np.sin(2*np.pi*(62+50*np.exp(-t*40))*t)*np.exp(-t*9)*1.5+sum(np.sin(2*np.pi*f*t)*np.exp(-t*(10+k*5))*a for k,(f,a) in enumerate(((310,.5),(487,.4),(760,.3),(1210,.2))))+bp(rng.normal(size=len(t)),300,5000)*np.exp(-t*70)*1.2)*g
def latch(g=1): t=T(.3); return (sum(np.sin(2*np.pi*f*t)*np.exp(-t*(26+k*8))*a for k,(f,a) in enumerate(((900,.5),(1430,.4),(2350,.3))))+bp(rng.normal(size=len(t)),1500,9000)*np.exp(-t*120))*g
def creak(d,f=240): t=T(d); w=f*(1+.25*np.sin(2*np.pi*.9*t)+.05*np.sin(2*np.pi*7*t)); return np.tanh(3*np.sin(2*np.pi*np.cumsum(w)/SR))*(np.sin(2*np.pi*31*t)>.2)*np.sin(np.pi*np.minimum(1,t/d))*.16
def breath(d,lo=500,hi=2600,g=1): t=T(d); return bp(rng.normal(size=len(t)),lo,hi)*np.sin(np.pi*np.minimum(1,t/d))**1.6*g
def gasp(d=.6): t=T(d); return bp(rng.normal(size=len(t)),700,4200)*(t/d)**.5*np.minimum(1,(d-t)/.10).clip(0)*.9
def choke(d=.35): t=T(d); return bp(rng.normal(size=len(t)),300,1700)*(.4+.6*(np.sin(2*np.pi*27*t)>0))*np.sin(np.pi*t/d)*.9
def heart(g=1): t=T(.5); return (np.sin(2*np.pi*54*t)*np.exp(-t*15)+np.roll(np.sin(2*np.pi*48*t)*np.exp(-t*17)*.7,int(.19*SR))*(t>.19))*1.3*g
def diesel(d,f0=27): t=T(d); f=f0+1.2*np.sin(2*np.pi*.5*t); p=2*np.pi*np.cumsum(f)/SR; return (np.sin(p)+.8*np.sin(2*p+.3)+.55*np.sin(3*p)+.3*np.sin(6*p))*.28+bp(rng.normal(size=len(t)),50,380)*(.7+.3*np.sin(p))*.9+bp(rng.normal(size=len(t)),700,2600)*(np.maximum(0,np.sin(p*2))**6)*.25
def muff(x,f=420): return bp(x,None,f)

def foot(g=1): t=T(.16); return (np.sin(2*np.pi*88*t)*np.exp(-t*42)*.9+bp(rng.normal(size=len(t)),500,4200)*np.exp(-t*48)*.55)*g
def steps(a,b,rate=2.67,g=.4,p0=0,p1=0,lo=None):
    for i,x in enumerate(np.arange(a,b,1/rate)): u=(x-a)/max(.01,b-a); q=foot(rng.uniform(.8,1.05)); add(fx,bp(q,None,lo) if lo else q,x+rng.uniform(-.008,.008),g,p0+(p1-p0)*u)
def huff(a,b,g=.16,r=.75):
    for i,x in enumerate(np.arange(a,b,r)): add(fx,breath(.34,500 if i%2 else 800,2200 if i%2 else 3200,1),x,g)
def chain(d=.5,n=14,g=1):
    x=np.zeros(int((d+.25)*SR))
    for a in np.sort(rng.uniform(0,d,n)): q=tink(rng.uniform(2600,5200),.16)*rng.uniform(.3,1); i=int(a*SR); x[i:i+len(q)]+=q
    return x*g
def thud(g=1): t=T(.5); return (np.sin(2*np.pi*(55+70*np.exp(-t*35))*t)*np.exp(-t*12)*1.5+bp(rng.normal(size=len(t)),150,1500)*np.exp(-t*26)*1.1)*g
def scuffle(a,b,g=.3):
    x=a
    while x<b: add(fx,scrape(rng.uniform(.15,.4)),x,g*rng.uniform(.4,1),rng.uniform(-.4,.4)); add(fx,paper(rng.uniform(.12,.3)),x+.08,g*.9,rng.uniform(-.4,.4)); x+=rng.uniform(.22,.42)
hum=(np.sin(2*np.pi*120*tt)*.5+np.sin(2*np.pi*240*tt)*.3+np.sin(2*np.pi*360*tt)*.14)*(1+.06*np.sin(2*np.pi*.7*tt))
gen=bp(rng.normal(size=N),60,260)*(.7+.3*np.sin(2*np.pi*27*tt))

def dig(g=1,d=.28): t=T(d); return (bp(rng.normal(size=len(t)),250,2600)*np.sin(np.pi*np.minimum(1,t/d))**.8*.8+bp(rng.normal(size=len(t)),90,420)*np.exp(-t*18))*g
def leafr(d=.35,g=1): t=T(d); return bp(rng.normal(size=len(t)),2200,8500)*np.sin(np.pi*t/d)**1.4*g*.6
def squeak(f=3300): t=T(.07); return np.sin(2*np.pi*np.cumsum(f+900*np.sin(np.pi*t/.07))/SR)*np.sin(np.pi*t/.07)*.3
def rattle(d=.6,n=22,g=1):   # pebbles in a tin
    x=np.zeros(int((d+.25)*SR))
    for a in np.sort(rng.uniform(0,1,n)**1.5*d): t=T(.12); q=(np.sin(2*np.pi*rng.uniform(1500,2300)*t)*np.exp(-t*42)*.6+bp(rng.normal(size=len(t)),2000,7000)*np.exp(-t*90))*rng.uniform(.3,1); i=int(a*SR); x[i:i+len(q)]+=q
    return x*g
def mgun(a,b,g=.3,r=8.5):
    for x in np.arange(a,b,1/r): add(fx,shot(.8),x+rng.uniform(-.006,.006),g,.15)
def shell_(t,g=1.0,far_=False):
    if far_: add(fx,bp(boom(2.0,70),None,420),t,g); add(fx,crumble(.7,16),t+.25,g*.18); return
    add(fx,snap(),t,1.3*g); add(fx,boom(2.0,96),t,1.5*g); add(fx,blow(.8,7),t,.7*g); add(fx,crumble(1.0,26),t+.18,.4*g)
def birds(a,b,n,g=.3):
    for t in rng.uniform(a,b,n): f=rng.uniform(2400,4200); [add(fx,bird(f*(1+.08*k)),t+.11*k,g*rng.uniform(.5,1),rng.uniform(-.7,.7)) for k in range(rng.integers(1,4)) if t+.3<b]
def crick(a,b,g=.05):
    for x in np.arange(a,b,.62): t=T(.34); add(fx,np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*34*t)>0)*np.sin(np.pi*t/.34),x+rng.uniform(-.05,.05),g,.6)
lane(wind,Z((0,2.4,.10),(2.45,6.7,.10),(6.7,13.1,.05),(16.75,23.7,.10),(23.75,27.5,.10),(33.8,40.2,.09),(40.2,51.0,.11),(52.9,55.8,.13),(59.15,62.1,.07),(67.55,75,.08)))
lane(rumble,Z((0,2.4,.34),(23.75,27.5,.12),(38.05,40.2,.24),(40.2,51.0,.22),(49.15,51.0,.36),(64.55,67.5,.22)))
lane(room,Z((14.35,16.7,.14),(27.5,33.8,.20),(55.85,59.1,.13),(62.1,64.5,.13),(64.55,67.5,.10))); lane(sea,Z((21.4,23.7,.10))); lane(rn,Z((64.55,67.55,.07)))
# the hook
mgun(.06,1.50,.20); shell_(.22,.34,True); shell_(.72,.42,True); shell_(1.22,.55,True)
shell_(H1,1.6); add(fx,ring_(2.6),H1+.30,1.1)
add(fx,gasp(.5),2.92,.30); add(fx,leafr(.4),3.3,.22); add(fx,leafr(.5),4.75,.24,.3); shell_(5.6,.13,True)
# the farm
birds(6.8,13.1,10,.16); birds(67.7,74.6,12,.16); add(fx,leafr(.5),8.65,.2,-.3)
for a in np.arange(8.8,12.2,.52): add(fx,dig(),a,.26,rng.uniform(-.3,.3))
add(fx,leafr(.35),11.55,.40); add(fx,crumble(.4,20),11.8,.35); add(fx,dig(),11.6,.30)
add(fx,engine_(1.4),13.05,.16,-.2)
# the office; the lane; the gate; the ship
add(fx,creak(.5,300),14.72,.5); add(fx,step(),14.45,.25); add(fx,paper(.3),15.9,.30,.4); add(fx,wood(.5),16.3,.25,.4)
for i,a in enumerate(np.arange(16.85,19.2,.53)): add(fx,step(150,1800,.9),a,.24,.25); add(fx,step(200,2400,.8),a+.27,.20,-.25)
for a in np.arange(19.35,21.3,.52): add(fx,bp(dig(1,.2),900,6000),a,.34)
add(fx,horn(1.9),21.55,.34,-.3)
for a in (21.9,22.5,23.1): t=T(.3); add(fx,np.sin(2*np.pi*np.cumsum(1500-600*t/.3+120*np.sin(2*np.pi*14*t))/SR)*np.sin(np.pi*t/.3)*.25,a,.20,.5)
# Korea: the hole, the thief, the grenade
shell_(24.1,.18,True); shell_(25.1,.14,True)
for a in np.arange(25.62,27.4,.30): add(fx,dig(1.1),a,.36,rng.uniform(-.2,.2))
for a in np.arange(27.9,28.45,.055): add(fx,key(.5),a,.10,.4)
add(fx,squeak(),28.55,.35,.3); add(fx,paper(.3),28.7,.34,.1); add(fx,squeak(3700),28.95,.3,.2)
for a in np.arange(28.98,29.6,.05): add(fx,key(.5),a,.10,.5)
add(fx,dig(),30.1,.25); add(fx,tink(2900,.3),30.75,.26); add(fx,tink(3600,.25),31.15,.22)
add(fx,thud(1.2),POP,2.0); add(fx,bp(boom(.9,90),None,900),POP,1.1); add(fx,crumble(1.2,26),POP+.1,.5); add(fx,snap(),POP,.7)
add(fx,paper(.3),33.2,.16,.4)
# the tins
crick(33.9,38.9,.05); add(fx,rattle(.7,20),34.72,.40,-.1); add(fx,rattle(.4,9),35.5,.22,.3); add(fx,rattle(.25,5),36.35,.14,-.5)
shell_(39.32,.42); shell_(39.80,.55); add(fx,rattle(.8,34),39.40,.40,.2)
# the man with the food
for a in np.arange(40.3,42.3,.66): add(fx,tink(1400,.25),a,.10,.15); add(fx,step(200,1600,.7),a,.12,.15)
shell_(H16,.50); add(fx,tink(900,.7),H16+.35,.30,.3)
for a in (43.1,43.4,43.68,43.95,44.2,44.55): add(fx,foot(1),a,.36)
huff(43.2,44.8,.18,.45); add(fx,scrape(.25),44.86,.55); add(fx,thud(1),44.92,1.1); add(fx,paper(.25),44.9,.5); add(fx,scrape(.5),45.15,.34); add(fx,foot(1),45.5,.4)
shell_(H2,1.35); add(fx,ring_(1.8),H2+.3,.45); add(fx,crumble(1.6,18),H2+.5,.34)
# his turn
shell_(49.40,.34,True); shell_(50.0,.40,True); shell_(50.5,.48,True)
shell_(H3,1.9); add(fx,ring_(3.0),H3+.12,1.5); add(fx,bp(boom(1.6,40),None,90),H3+.5,.5)
for a in (52.0,52.45): add(fx,heart(),a,.7)
# dragged
for i,a in enumerate(np.arange(52.8,55.8,.63)): add(fx,bp(scrape(.55),None,1400),a,.50,-.1); add(fx,foot(.8),a+.02,.22,-.3); add(fx,breath(.36,500,2400),a+.30,.14,-.3)
# Osaka, the road, the house
for a in np.arange(56.0,57.5,.50): add(fx,step(500,3600,.7),a,.15)
add(fx,breath(.7,500,1900),57.75,.13)
add(fx,engine_(1.7)*np.linspace(.2,1,int(1.7*SR)+0)[:len(engine_(1.7))],59.2,.22,.3); add(fx,creak(.3,420),60.5,.35,.3)
for a in np.arange(60.8,62.05,.54): add(fx,step(200,2200,.9),a,.24)
crick(60.8,62.1,.06); add(fx,paper(.35),62.2,.34); add(fx,latch(.5),62.6,.22); add(fx,wood(.5),63.3,.2)
# thunder
for a,g in ((65.10,.42),(66.15,.38),(67.16,.60)): add(fx,bp(boom(2.0,60),None,500),a,g); add(fx,bp(blow(1.6,3),60,600),a+.05,.8*g)
add(fx,breath(.5,500,2200),65.5,.16)
# the black dirt
for a in np.arange(67.65,69.5,.55): add(fx,step(150,1700,.9),a,.22)
add(fx,dig(1,.45),69.85,.36); add(fx,dig(1,.3),70.25,.24); add(fx,crumble(.6,34),70.58,.32); add(fx,leafr(.9),71.7,.14,.3)
for c in (2.45,4.7,6.7,8.6,10.25,13.15,14.35,16.75,19.25,21.4,23.75,25.55,27.5,29.95,31.9,33.8,35.95,38.05,40.2,43.05,49.15,52.7,54.55,55.85,57.55,59.15,60.75,62.1,67.55,69.6): add(fx,whoosh(.36),c-.24,.09)
# score: a plain farm tune for plucked string, heard three times; low pulse in Korea; nothing at all after the last shell
for c,a,b,g,br in (('Dm',0,1.6,.34,620),('Am',2.9,6.5,.20,460),('C',6.75,10.2,.30,1000),('F',10.3,13.0,.28,950),('G',14.4,16.7,.26,900),('Am',16.8,19.1,.28,800),('F',19.3,21.3,.30,1000),('C',21.4,23.6,.34,1100),('Dm',23.8,27.3,.28,560),('E',27.6,29.8,.22,480),('E',30.0,31.8,.26,520),('Am',33.9,37.9,.24,460),('Dm',40.3,42.3,.28,560),('Dm',43.1,46.4,.34,520),('Am',47.4,49.0,.24,420),('E',49.2,50.9,.38,560),('Am',52.9,55.7,.26,480),('F',56,59,.30,850),('G',59.2,62,.30,950),('Am',62.2,64.4,.28,850),('Dm',64.7,67.3,.32,520),('F',67.6,69.5,.34,1100),('C',69.6,71.4,.34,1150),('G',71.5,72.9,.34,1200),('C',73.0,75,.44,1450)): pad(A[c],a,b,g,br)
def pulse(a,b,f=55,r=2.0,g=.34):
    for i,x in enumerate(np.arange(a,b,1/r)): t=T(.3); add(mu,(np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*2*f*t))*np.exp(-t*13)*(1-np.exp(-t*500)),x,g*(1 if i%4==0 else .6))
pulse(.05,1.5,49,4,.5); pulse(23.8,27.3); pulse(40.3,42.2,49,2); pulse(43.1,44.8,55,4,.46); pulse(49.2,50.9,49,4,.5)
TUNE=(261.6,329.6,392,329.6,440,392,329.6,293.7,261.6,293.7,329.6,261.6)
def tune(a,b,s_=.36,g=.34,k=1,shift=1.0):
    for i,x in enumerate(np.arange(a,b,s_)):
        if i%4!=3: add(mu,pluck(TUNE[i%12]*shift,2.4),x,g,rng.uniform(-.2,.2))
        if i%4==0: add(mu,pluck(TUNE[i%12]*shift/2,2.6),x,g*.7,-.2)
tune(6.8,13.0); tune(19.4,23.4,.40,.28); tune(56.2,64.2,.46,.24); tune(67.7,74.4,.36,.36)
for i,x in enumerate((27.7,28.0,28.3,28.95,29.2)): add(mu,pluck((164.8,174.6,164.8,207.7,196)[i],1.0),x,.36)
for f,a,d in ((220,3.0,3.4),(329.6,9.0,3.0),(261.6,16.9,2.2),(174.6,24.0,3.0),(207.7,35.9,2.0),(146.8,47.4,1.6),(220,53.0,2.8),(349.2,57.6,1.6),(392,60.8,1.5),(146.8,64.8,2.6),(349.2,68.0,1.8),(392,70.0,1.6),(523.25,72.8,2.1)): add(mu,reed(f,d),a,.28)
