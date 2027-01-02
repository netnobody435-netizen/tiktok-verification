"""Sound cues for Robert Cloninger. Counting is the thread: one plucked note a step, marks on paper, footsteps. Insects fill the jungle and stop dead before the ambush; nothing at all after the grenade."""
H1,H2=21.12,37.30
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

def insects(a,b,g=.07):   # a wall of cicadas that can be cut off
    lane(bp(rng.normal(size=N),3600,6800)*(.55+.45*np.sin(2*np.pi*31*tt))*(1+.35*np.sin(2*np.pi*.7*tt)),Z((a,b,g)))
def squelch(g=1): t=T(.34); return (bp(rng.normal(size=len(t)),180,1300)*np.exp(-t*14)*1.1+bp(rng.normal(size=len(t)),900,3600)*np.sin(np.pi*np.minimum(1,t/.34))**3*.5+np.sin(2*np.pi*70*t)*np.exp(-t*30)*.7)*g
def mark(g=1): t=T(.10); return bp(rng.normal(size=len(t)),1200,6500)*np.sin(np.pi*t/.10)**.7*.8*g
def bellring(d=.62): t=T(d); return (np.sin(2*np.pi*1380*t)+.7*np.sin(2*np.pi*1720*t)+.3*np.sin(2*np.pi*2760*t))*(.5+.5*np.sign(np.sin(2*np.pi*24*t)))*np.minimum(1,np.minimum(t/.01,(d-t)/.05)).clip(0)*.3
lane(wind,Z((0,2.5,.08),(4.25,6.5,.10),(6.6,9.2,.07),(17.95,21.0,.16),(21.05,23.45,.10),(51.2,53.5,.13),(70.95,75,.09)))
lane(sea,Z((2.55,4.25,.30),)); lane(rumble,Z((4.25,6.5,.16),(15.8,21.0,.24),(21.05,23.5,.34),(34.7,37.28,.30)))
lane(rn,Z((27.6,28.7,.20),(28.72,30.25,.22))); lane(room,Z((12.85,15.8,.10),(43.1,46.1,.16),(48.4,51.15,.12),(57.35,60.45,.10),(60.45,66.4,.14))); lane(city,Z((53.45,57.35,.16)))
insects(23.5,26.8,.055); insects(26.8,27.6,.085); insects(30.25,33.12,.060)
# the square; the one
for a in np.arange(1.0,2.5,.48): add(fx,step(160,2400,.9),a,.24,.2+.2*(a-1))
birds(2.6,4.2,4,.12); add(fx,slosh(.9),3.1,.22)
add(fx,prop_(2.3,84),4.25,.13,.3)
for a in np.arange(4.3,6.5,.526): add(fx,step(120,1400,1.0),a,.34,-.1); add(fx,step(140,1700,.8),a+.03,.26,.3); add(fx,step(140,1700,.8),a+.055,.20,-.4)
add(fx,leafr(.5),7.3,.10)
# the bus, the prints
add(fx,diesel(1.65),9.25,.22,.3); add(fx,creak(.35,320),9.4,.30,.1); crick(9.3,12.7,.045)
for a in (9.75,10.1,10.45): add(fx,step(120,1500,.9),a,.24,-.1)
for a,g in ((11.52,.55),(11.90,.60),(12.24,.34),(12.59,.34)): add(fx,foot(1),a,g,.1 if g>.5 else -.4); add(fx,step(140,1800,.9),a,g*.7)
# the pen
add(fx,paper(.3),12.95,.26)
for a in np.arange(13.42,14.95,.105): add(fx,mark(rng.uniform(.5,1)),a,.20,.1)
add(fx,wood(.4),15.3,.20,.3)
# Tet: a light over the line
lane(bp(rng.normal(size=N),2200,5200)*(1+.3*np.sin(2*np.pi*9*tt)),Z((15.8,17.95,.030)))
for a,g in ((15.95,.28),(16.35,.24),(16.75,.30),(17.15,.26),(17.5,.30)): shell_(a,g,True)
add(fx,prop_(3.0,92),18.0,.12,.1)
for i,a in enumerate(np.linspace(18.1,20.75,17)): shell_(a,rng.uniform(.12,.24),True)
shell_(H1,.48); add(fx,ring_(1.6),H1+.25,.15); shell_(21.97,.20); shell_(22.62,.18); scuffle(21.3,22.3,.16); add(fx,crumble(1.2,20),21.4,.35)
# the jungle
birds(23.6,26.8,7,.10)
for a in np.arange(23.6,25.0,.526): add(fx,step(150,1900,.8),a,.20); add(fx,leafr(.3),a+.1,.10,.3)
for a in (25.1,25.55,26.0,26.4): add(fx,slosh(1),a,.34,rng.uniform(-.3,.3))
add(fx,tink(1500,.2),26.95,.14); add(fx,slosh(.5),27.2,.20)
for a in np.arange(27.75,28.7,.6): add(fx,squelch(.8),a,.30)
for a in (29.06,29.58,30.10): add(fx,squelch(1.2),a,.60)
for a in (30.6,31.15,31.75,32.3): t=T(.06); add(fx,np.sin(2*np.pi*(900+900*t/.06)*t)*np.exp(-t*50),a,.16,rng.uniform(-.4,.4))
for a in (31.5,32.15): add(fx,heart(),a,.34)
# he lifts his hand: everything stops
add(fx,leafr(.25),32.95,.22,-.2); add(fx,latch(.5),33.25,.16,.3); add(fx,heart(),33.65,.42); add(fx,heart(),34.25,.5)
# the ambush
mgun(34.74,36.30,.34,10); mgun(34.80,36.0,.26,7.3)
for a in np.arange(34.8,36.2,.19): add(fx,crack(.8),a,.26,rng.uniform(-.8,.8))
scuffle(34.8,35.5,.22); add(fx,thud(.8),35.05,.5)
for a,g in ((36.22,.9),(36.48,.55),(36.70,.35)): add(fx,wood(1.1,240),a,g,.3); add(fx,tink(2100,.2),a,g*.25,.3)
add(fx,snap(),H2,1.3); add(fx,boom(2.0,96),H2,1.9); add(fx,blow(.8,7),H2,.8); add(fx,ring_(3.0),H2+.10,1.5); add(fx,crumble(1.4,24),H2+.3,.34)
# he does not know
for a in (38.70,38.87,39.04): add(fx,bp(shot(1),None,1500),a,.46,-.3)
for a in np.arange(40.45,42.9,.72): add(fx,heart(),a,.44)
add(fx,leafr(.5),38.0,.10); t=T(.10); add(fx,np.sin(2*np.pi*(700+500*t/.1)*t)*np.exp(-t*40),42.55,.30)
# the film
lane(hum,Z((43.1,46.15,.030))); add(fx,latch(.8),43.14,.35); add(fx,tink(2600,1.0),43.55,.28); add(fx,chime(1318),45.0,.16)
# dressing, helicopter, bed
for a in np.arange(46.2,47.3,.24): add(fx,paper(.2),a,.26)
add(fx,huey(1.3,12.5),47.35,.50,.1); add(fx,huey(1.2,12.5)*np.linspace(1,0,int(1.2*SR)),48.42,.16,.4)
add(fx,leafr(.5),48.7,.14)
for i in range(30): a=49.62+.96*i/29; add(fx,mark(1),a,.30,-.3+.02*i)
# back
for a in np.arange(51.25,53.4,.526): add(fx,step(150,1900,.9),a,.24)
# the hall, the curb
for a in np.arange(53.5,55.5,.555): add(fx,step(260,2600,.9),a,.24)
lane(bp(rng.normal(size=N),250,900)*(1+.8*np.sin(2*np.pi*2.3*tt)*np.sin(2*np.pi*.9*tt)),Z((53.45,55.6,.06)))
t=T(1.5); add(fx,(bp(rng.normal(size=len(t)),300,4200)*np.exp(-((t-.75)/.28)**2)),55.68,.50,.1); add(fx,engine_(1.5)*np.exp(-((T(1.5)-.75)/.35)**2)[:len(engine_(1.5))],55.68,.22)
# work
for a in np.arange(57.4,58.3,.12): add(fx,key(rng.uniform(.5,1)),a,.20,.3)
add(fx,bell_(2400,.8),58.32,.14,.3)
for a in (58.95,59.63,60.1): add(fx,scrape(.42),a,.42); add(fx,leafr(.3),a+.3,.14)
# the watch
for i,a in enumerate(np.arange(60.5,63.25,.5)): add(fx,key(.6) if i%2 else key(.45),a,.16,-.5)
crick(60.6,63.2,.05); add(fx,wood(.5,110),61.75,.30,.5)
for a in np.arange(63.5,65.6,.11): add(fx,mark(rng.uniform(.3,.8)),a,.13,.1)
for a in (63.7,65.05): add(fx,bp(scrape(.5),None,1200),a,.16,.3)
crick(63.4,66.3,.035); add(fx,paper(.3),65.75,.2)
# the map, the telephone
add(fx,scrape(.45),67.38,.32); add(fx,thud(.7),67.85,.5); add(fx,metal(2300,.6),68.05,.30)
add(fx,bellring(.52),69.02,.40); add(fx,latch(.9),69.72,.40); add(fx,paper(.2),69.9,.14)
# and the one
for a in np.arange(71.15,72.7,.555): add(fx,step(160,2400,.9),a,.30)
for a in (72.9,73.5,74.15): add(fx,bp(paper(.45),300,3000),a,.26,-.3)
for c in (2.55,4.25,6.55,9.25,10.9,12.85,15.8,17.95,23.5,25.0,26.8,30.25,40.4,43.1,46.15,47.4,48.4,49.6,51.2,53.45,55.6,57.35,58.85,60.45,63.3,66.45,69.0,70.95,72.75): add(fx,whoosh(.36),c-.24,.08)
# score: a counting figure for plucked string; low pulse at the base; insects alone before the ambush; nothing after the blast
for c,a,b,g,br in (('C',0,2.5,.30,1000),('F',2.6,4.1,.34,1200),('Am',4.3,6.4,.34,750),('F',6.6,9.1,.30,900),('Dm',9.3,12.6,.30,620),('G',12.9,15.6,.28,800),('Dm',15.9,17.9,.34,520),('E',18,20.9,.36,540),('Am',23.6,26.7,.24,560),('Dm',26.9,30.1,.28,540),('E',30.3,33.0,.26,440),('Am',40.6,43.0,.26,430),('Dm',43.2,46.0,.28,520),('F',46.2,49.5,.30,800),('E',49.7,51.0,.28,600),('Am',52.3,53.4,.20,420),('Dm',53.6,57.2,.30,620),('F',57.4,60.4,.32,950),('Am',60.6,63.1,.28,600),('F',63.4,66.3,.32,900),('G',66.5,70.8,.36,1100),('C',71.0,75,.46,1450)): pad(A[c],a,b,g,br)
def pulse(a,b,f=55,r=2.0,g=.34):
    for i,x in enumerate(np.arange(a,b,1/r)): t=T(.3); add(mu,(np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*2*f*t))*np.exp(-t*13)*(1-np.exp(-t*500)),x,g*(1 if i%4==0 else .6))
pulse(4.3,6.4,55,1.9); pulse(15.9,20.9,49,2,.42); pulse(23.6,26.7,55,1.9,.24); pulse(53.6,55.5,49,1.8,.24)
TUNE=(261.6,293.7,329.6,392,329.6,293.7,261.6,220)
def count(a,b,s_=.34,g=.32,k=1.0):
    for i,x in enumerate(np.arange(a,b,s_)):
        add(mu,pluck(TUNE[i%8]*k,2.2),x,g,rng.uniform(-.2,.2))
        if i%4==0: add(mu,pluck(TUNE[i%8]*k/2,2.6),x,g*.7,-.2)
count(.05,2.4); count(2.6,4.1,.34,.34,1.335); count(6.7,9.1,.42,.24); count(12.9,15.5,.42,.22,.75); count(46.3,49.4,.44,.20); count(49.62,50.6,.12,.20,1.0); count(57.4,60.3,.42,.26); count(63.4,66.2,.46,.24); count(66.6,70.7,.34,.30); count(71.0,74.4,.34,.38)
for f,a,d in ((220,4.4,2.0),(261.6,7.2,1.9),(174.6,9.6,2.6),(146.8,18.2,2.6),(207.7,30.6,2.2),(220,40.8,2.0),(174.6,43.6,2.2),(220,51.9,1.5),(146.8,53.9,2.9),(261.6,58.0,2.0),(220,61.0,2.0),(349.2,64.0,2.0),(392,67.3,2.4),(523.25,71.3,1.6),(659.3,73.0,1.9)): add(mu,reed(f,d),a,.26)
