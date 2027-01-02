"""Sound cues for Richard Gerbeth Jr. Water, a radio, and what is missing: almost nothing in the naked dark, a thin whine in the goggles, only a ringing after the mortar."""
H1,H2,GOG=3.20,52.35,41.50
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
def splash_(d=1.1,g=1): t=T(d); return (bp(rng.normal(size=len(t)),300,6500)*np.exp(-t*5)+np.sin(2*np.pi*np.cumsum(120*np.exp(-t*6)+40)/SR)*np.exp(-t*7)*.8)*g
def bubble(f=500): t=T(.09); return np.sin(2*np.pi*np.cumsum(f*(1+5*t))/SR)*np.sin(np.pi*t/.09)*.3
def lap(d=.7,hi=1800): t=T(d); return bp(rng.normal(size=len(t)),250,hi)*np.sin(np.pi*(t/d)**.6)**2*.5
def static(d,g=1): t=T(d); return bp(rng.normal(size=len(t)),700,3200)*(.6+.4*(np.sin(2*np.pi*13*t+2*np.sin(2*np.pi*3*t))>0))*np.minimum(1,np.minimum(t/.01,(d-t)/.02)).clip(0)*.5*g
def squelch(g=1): add_=np.concatenate([static(.10),np.zeros(int(.02*SR)),np.sin(2*np.pi*1150*T(.07))*.25]); return add_*g
def sonar(f,d=.6): t=T(d); return np.sin(2*np.pi*f*t)*np.exp(-t*7)*.3
def morse(a,s,g=.10,f=760):
    for ch in s:
        if ch==' ': a+=.16; continue
        d=.055 if ch=='.' else .16; t=T(d); add(fx,np.sin(2*np.pi*f*t)*np.minimum(1,np.minimum(t/.004,(d-t)/.004)).clip(0)*.5,a,g,.3); a+=d+.055
def whine(d,f=6100): t=T(d); return (np.sin(2*np.pi*np.cumsum(f*(1-.35*np.exp(-t*9)))/SR)*.10+np.sin(2*np.pi*2*np.cumsum(f*.5*(1-.35*np.exp(-t*9)))/SR)*.03)*np.minimum(1,np.minimum(t/.05,(d-t)/.1)).clip(0)
def rifle_(t,g=.3,p=0): add(fx,shot(1),t,g,p); add(fx,bp(boom(.35,80),None,600),t,g*.5,p)
lane(wind,Z((0,3.35,.06),(5.05,6.4,.06),(6.5,10.6,.05),(13.2,17.5,.11),(17.6,39.0,.05),(39.1,41.3,.025),(41.6,45.3,.04),(45.4,49.4,.11),(49.5,52.3,.10),(62.0,63.7,.02),(72.15,75,.07))); lane(rumble,Z((0,3.3,.22),(5.05,6.4,.24),(24.4,26.8,.28),(30.3,33.8,.26),(49.5,52.3,.14)))
lane(room,Z((10.65,13.15,.30),(59.3,63.7,.15))); lane(hum,Z((10.65,13.15,.05),(62.0,63.7,.03))); lane(sea,Z((0,3.1,.05),(28.8,30.3,.07),(32.2,33.8,.07),(72.15,75,.05)))
crick(17.7,24.3,.05); crick(33.9,38.9,.05); crick(39.2,41.2,.035); crick(72.3,74.8,.05)
# the hook: running, the slip, the water, under it
for a in np.arange(.12,1.6,.33): add(fx,foot(.9),a,.34,.2)
for i,a in enumerate((.30,.46,.62,1.10,1.26,1.74,1.90,2.06)): rifle_(a,.18,.5)
for a in (.55,1.35,1.95,2.5): add(fx,crack(.8),a,.20,rng.uniform(-.5,.5))
add(fx,scrape(.35),1.66,.50); add(fx,crumble(.5,30),1.75,.34)
add(fx,snap(),H1,1.4); add(fx,splash_(1.2,1.4),H1,1.5); add(fx,thud(1.1),H1,1.5); add(fx,boom(1.0,60),H1,.7)
q=bp(rng.normal(size=int(1.62*SR)),25,210)*np.hanning(int(1.62*SR))**.3; add(fx,q,3.43,1.1)
for i in range(34): add(fx,bubble(rng.uniform(240,900)),3.5+1.45*rng.random()**1.3,.34,rng.uniform(-.5,.5))
add(fx,heart(),4.72,.6)
for a in np.arange(5.1,6.4,.32): add(fx,foot(1),a,.36+.1*(a-5.1))
for a in (5.2,5.75,6.2): add(fx,crack(.9),a,.24,rng.uniform(-.5,.5))
for a in (5.15,5.29,5.43,5.57): rifle_(a,.15,.4)
# home
birds(6.6,10.5,9,.22); add(fx,engine_(1.6),6.45,.10,.4); add(fx,foot(.8),6.78,.3); [add(fx,step(150,1800,.9),a,.24) for a in (7.15,7.52,7.89)]; add(fx,paper(.2),6.9,.2)
# the radio room
morse(10.75,'-.-. --.- / .- -... -.'.replace('/',' '),.13); morse(12.55,'.-. --.',.11); add(fx,static(.5),11.9,.05,-.3); add(fx,bp(boom(2.3,26),None,80),10.7,.3)
# Iraq
add(fx,diesel(2.3),13.15,.34,-.1); add(fx,diesel(1.6,30),14.0,.24,.5); [add(fx,step(200,2400,.9),a,.22) for a in np.arange(15.5,17.5,.53)]; add(fx,squelch(),16.55,.42,.2); add(fx,static(.45),16.72,.20,.2); add(fx,squelch(.8),17.18,.30,.2)
# the men at the road
add(fx,leafr(.5),17.75,.16); add(fx,breath(.7,500,1900),18.5,.10); add(fx,latch(.5),19.52,.30); [add(fx,bp(dig(1,.25),None,1500),a,.30) for a in (19.85,20.55,21.15)]
for i,a in enumerate(np.arange(21.45,24.3,.59)): add(fx,leafr(.34),a,.22,-.2+.1*i); add(fx,step(150,1400,.7),a+.1,.16)
add(fx,leafr(.3),24.1,.1)
# fire, and fire back
for i in range(3):
    for j in range(11):
        if (j+i)%4!=3: rifle_(24.4+.35+.11*i+.17*j,.20 if 24.72<24.75+.17*j<26.5 else .2,(-.2,0,.25)[i])
for i,a in enumerate((25.55,25.8,26.05,26.3,26.5,26.66)): add(fx,crack(1),a,.26,rng.uniform(-.6,.6)); add(fx,bp(shot(1),None,900),a+.05,.16,-.3)
# the jam
add(fx,latch(.9),26.92,.40); add(fx,latch(1.0),27.36,.55); add(fx,scrape(.16),27.38,.34); add(fx,latch(1.2),27.72,.70); add(fx,thud(.4),27.73,.5); add(fx,tink(3100,.4),28.05,.20,.3)
for a in (28.3,28.55): add(fx,crack(.7),a,.15,.4)
# the canal
add(fx,splash_(.9,.6),29.16,.50); [add(fx,lap(.8),a,.40) for a in (28.9,29.6,30.0)]; add(fx,gasp(.4),29.9,.14)
for a in np.arange(30.35,32.2,.34): add(fx,foot(1),a,.42)
for a in (30.55,30.95,31.3,31.75,32.1): add(fx,crack(1),a,.26,rng.uniform(-.6,.6)); add(fx,bp(shot(1),None,900),a+.05,.18,.5)
for i in range(7): add(fx,snap(),30.4+.24*i,.14); add(fx,crumble(.2,20),30.42+.24*i,.14)
add(fx,splash_(.9,.7),32.48,.60); huff(32.3,33.7,.16,.42); [add(fx,lap(.9),a,.40) for a in (32.3,32.9,33.4)]; add(fx,scuffle and scrape(.4),33.2,.26)
for i in range(8): add(fx,bubble(rng.uniform(900,1600)),32.7+.13*i,.12,rng.uniform(-.3,.3))
# the dark, the radio
add(fx,breath(.8,500,1900),34.3,.12); add(fx,breath(.8,700,2600),35.2,.11); add(fx,squelch(),36.0,.60); add(fx,static(.4),37.6,.10); add(fx,squelch(.9),38.95,.5)
add(fx,lap(.6),40.9,.14); add(fx,breath(.5,500,1600),41.0,.08)
add(fx,latch(.7),41.30,.50); add(fx,latch(.9),GOG-.02,.60); add(fx,whine(3.75),GOG,.34); add(fx,bp(boom(1.6,50),None,160),GOG,.5)
add(fx,(lambda t:bp(rng.normal(size=len(t)),900,5200)*(.5+.5*np.sin(2*np.pi*17*t)**2)*np.minimum(1,np.minimum(t/.3,(2.3-t)/.4)).clip(0)*.4)(T(2.3)),41.55,.16,-.2)
for a in np.arange(41.9,43.7,.28): add(fx,bp(foot(.7),None,900),a,.10,.3)
add(fx,sonar(1244,.5),42.02,.18); add(fx,sonar(1244,.5),42.12,.14)
add(fx,paper(.3),43.95,.2); add(fx,squelch(.7),45.1,.3)
# October
for a in np.arange(45.45,47.2,.35): add(fx,step(200,2200,.9),a,.24)
add(fx,bp(fire if 'fire' in globals() else rumble,60,500)[:int(1.9*SR)]*np.hanning(int(1.9*SR)),45.35,.24) ; add(fx,chime(440),48.2,.22)
# the checkpoint
add(fx,diesel(2.8,24),49.5,.20,-.5); [add(fx,step(200,2400,.9),a,.24) for a in np.arange(49.65,52.3,.52)]; add(fx,bp(boom(1.5,60),None,300),50.9,.30,.5)
shell_(H2,1.7); add(fx,ring_(3.2),H2+.10,2.0)
t=T(8.6); add(fx,(np.sin(2*np.pi*3150*t)+.5*np.sin(2*np.pi*3163*t)+.25*np.sin(2*np.pi*4710*t))*np.interp(t,[0,.3,3,6.2,8.6],[0,1,.75,.28,0])*.085,H2+.25,1.0)
for a in np.arange(53.05,59.3,.86): add(fx,bp(heart(1),None,140),a,1.0)
for a,d in ((55.9,1.5),(57.8,1.4)): add(fx,bp(breath(d,90,420),None,380),a,.7,-.2)
add(fx,bp(diesel(3.2,24),None,140),56.0,.4,.5)
# after
add(fx,breath(.9,500,1800),59.5,.12); add(fx,cloth_ if 'cloth_' in globals() else leafr(.3),60.9,.1)
for a in (62.1,62.7,63.05,63.6): add(fx,foot(.9),a,.34,rng.uniform(-.2,.3)); add(fx,scrape(.3),a+.14,.18)
add(fx,tink(2600,.7),63.95,.20); [add(fx,key(.5),64.0+.10*i,.09) for i in range(8)]; add(fx,tink(2100,.7),66.35,.24); add(fx,scrape(.7)*.5,68.75,.14); add(fx,tink(1900,.9),69.75,.22)
[add(fx,lap(.8),a,.30,rng.uniform(-.4,.4)) for a in (72.5,73.4,74.3)]; add(fx,leafr(.9),72.9,.10,.3)
for c in (3.42,5.05,6.45,8.2,10.65,13.2,15.4,17.6,19.55,21.3,24.4,26.8,28.8,30.3,32.2,33.8,35.9,45.35,47.2,49.5,62.0,63.75,66.2,68.45,72.15): add(fx,whoosh(.36),c-.24,.09)
# score: two notes that call and wait for an answer, like a radio; the answer comes with the light, and again at the end
for c,a,b,g,br in (('Dm',0,3.1,.32,560),('Dm',3.45,5.0,.34,260),('Am',5.1,6.4,.32,600),('F',6.5,8.1,.30,1000),('C',8.25,10.5,.32,1100),('Am',10.7,13.1,.26,700),('G',13.25,15.3,.28,900),('Dm',15.4,17.5,.28,700),('Dm',17.65,21.2,.26,420),('Am',21.3,24.2,.30,460),('E',24.4,26.7,.38,580),('Am',26.8,28.7,.26,440),('Dm',28.8,30.2,.30,360),('E',30.3,32.2,.38,620),('F',32.2,33.7,.34,900),('Dm',33.9,35.8,.20,340),('Am',35.9,38.8,.22,420),
 ('F',41.52,43.0,.40,1300),('C',43.0,45.2,.38,1200),('Am',45.4,47.1,.28,620),('F',47.2,49.3,.30,800),('Dm',49.5,52.2,.28,500),('Am',56.3,59.0,.18,300),('F',59.4,61.9,.26,700),('Dm',62.0,63.7,.26,560),('F',63.8,66.1,.32,1000),('G',66.2,68.4,.32,1050),('Am',68.5,70.3,.30,900),('F',70.3,72.0,.32,1000),('C',72.15,75,.44,1400)): pad(A[c],a,b,g,br)
def pulse(a,b,f=55,r=2.0,g=.34):
    for i,x in enumerate(np.arange(a,b,1/r)): t=T(.3); add(mu,(np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*2*f*t))*np.exp(-t*13)*(1-np.exp(-t*500)),x,g*(1 if i%4==0 else .6))
pulse(.05,3.0,49,4,.5); pulse(5.1,6.3,49,4,.5); pulse(17.7,24.2,55,2,.36); pulse(24.45,26.7,49,4,.5); pulse(30.3,32.1,49,4,.52); pulse(36.0,38.8,55,2,.3); pulse(49.6,52.2,49,2,.4)
def call(a,f1=440,f2=659.3,g=.34): add(mu,pluck(f1,2.0),a,g,-.15); add(mu,pluck(f2,2.4),a+.24,g,.15)
def answer(a,f1=880,f2=698.5,g=.30): add(mu,pluck(f1,2.4),a,g,.3); add(mu,pluck(f2,2.8),a+.24,g,-.3)
for a in (6.6,8.4,9.5,10.9,13.3,15.5): call(a)
call(18.0,293.7,440,.26); call(20.0,293.7,440,.26); call(22.2,329.6,440,.26); call(36.3,293.7,440,.28); call(38.0,293.7,440,.28)
call(41.60,523.25,784,.36); answer(42.3,1046.5,880); answer(43.2,1046.5,784); call(44.0,523.25,659.3,.3); call(45.6,440,523.25,.26); call(47.5,349.2,523.25,.28); answer(48.4,698.5,523.25,.20)
call(59.7,349.2,440,.26); call(62.2,293.7,440,.24); call(64.0,349.2,523.25,.30); answer(65.0,698.5,880,.22); call(66.4,392,587.3,.30); answer(67.4,784,987.8,.22); call(68.8,440,659.3,.28); call(70.5,349.2,523.25,.30); call(72.2,523.25,784,.34); answer(72.9,1046.5,880,.28); answer(73.8,1046.5,1318.5,.24)
for f,a,d in ((220,.2,2.7),(261.6,8.4,2.0),(196,13.4,3.4),(146.8,18.0,2.8),(349.2,32.3,1.3),(523.25,41.7,2.6),(220,45.5,1.6),(349.2,47.3,1.9),(349.2,59.6,2.1),(349.2,64.0,1.9),(392,66.4,1.8),(440,68.7,1.5),(392,72.3,2.5)): add(mu,reed(f,d),a,.28)
