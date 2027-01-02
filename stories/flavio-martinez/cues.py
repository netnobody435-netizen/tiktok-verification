"""Sound cues for Flavio Martinez. Footsteps on one road: thirteen men, one running, four with a stretcher, one alone."""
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
def pulse(a,b,f=55,r=2.0,g=.34):
    for i,x in enumerate(np.arange(a,b,1/r)): t=T(.3); add(mu,(np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*2*f*t))*np.exp(-t*13)*(1-np.exp(-t*500)),x,g*(1 if i%4==0 else .6))

B=23.80
def bike(d,f0=62,f1=92): t=T(d); f=f0+(f1-f0)*(t/d); p=2*np.pi*np.cumsum(f)/SR; return (np.tanh(2.2*np.sin(p))*.5+.35*np.sin(2*p+.5)+.25*np.sin(4*p))*.35+bp(rng.normal(size=len(t)),300,2600)*(.5+.5*np.sin(p))*.28
def swell_(x,a,b): return x*np.linspace(a,b,len(x))**1.6
def walk_(a,b,r=.545,g=.24,lo=150):
    for x in np.arange(a,b,r): add(fx,step(lo,1900,.9),x+rng.uniform(-.012,.012),g,rng.uniform(-.25,.25))
def many(a,b,n,g=.09):
    for x in rng.uniform(a,b,n): add(fx,step(200,1700,.8),x,g,rng.uniform(-.7,.7))
def hiss(d): t=T(d); return bp(rng.normal(size=len(t)),900,6500)*np.minimum(1,np.minimum(t/.12,(d-t)/.3)).clip(0)*.5
lane(wind,Z((0,5.5,.10),(5.6,8.8,.05),(14.2,23.7,.10),(27.9,37.0,.07),(37.1,43.3,.08),(43.4,46.2,.12),(46.4,54.7,.09),(54.8,61.4,.10),(61.5,64.3,.04),(64.4,66.2,.08),(68.4,70.4,.10)))
lane(rumble,Z((11.8,14.2,.16),(41.3,43.4,.22),(54.8,57.5,.14),(64.4,66.2,.26),(70.5,74.5,.20))); lane(hum,Z((8.9,11.75,.05),)); lane(room,Z((8.9,11.75,.22),(70.5,74.5,.22)))
# in front; and what comes from behind
walk_(.15,2.4); many(.1,2.4,16); add(fx,leafr(.4),1.2,.06)
add(fx,swell_(bike(1.55),.35,1),2.43,.34); add(fx,swell_(bike(1.6,74,98),.10,1),3.95,.40,.4); walk_(4.05,5.4,.52,.16); add(fx,rush(.5)*.5,5.05,.30)
# home
add(fx,engine_(1.0)*0,5.6,0); birds(5.8,8.7,5,.10); add(fx,bp(boom(2.6,26),None,90),5.8,.25)
for a in np.arange(9.0,11.7,.57): add(fx,foot(.8),a,.26); add(fx,tink(4300,.22),a+.06,.05,.3)
add(fx,latch(1.0),8.95,.22,-.5); add(fx,bp(clunk(1),None,1800),11.35,.24,.5)
# Afghanistan
add(fx,bp(prop_(2.4,58),None,700),11.8,.16); walk_(14.3,19.8,.545,.14); many(14.3,22.2,60,.07)
add(fx,swell_(bike(2.35,58,86),.04,.8),20.5,.34,.1); add(fx,swell_(bike(1.1,86,74),.45,1),22.65,.34,.3); walk_(22.3,23.7,.53,.24)
# the blast, then nothing
shell_(B,1.45); add(fx,boom(2.6,58),B,1.3); add(fx,crumble(2.2,26),B+.35,.40)
t=T(5.2); add(fx,(np.sin(2*np.pi*3150*t)+.5*np.sin(2*np.pi*3163*t))*np.interp(t,[0,.3,2.0,5.2],[0,1,.55,0])*.06,B+.4,1.0)
for a in np.arange(25.3,29.6,.84): add(fx,bp(heart(1),None,140),a,.8)
add(fx,crumble(2.0,9),25.5,.14); add(fx,choke(.3),26.3,.10); add(fx,scrape(.5),26.4,.16); add(fx,breath(.7,500,1900),27.2,.10)
add(fx,scrape(.35),27.95,.24); add(fx,latch(.8),28.5,.30); huff(28.8,32.8,.12,.70)
# treats him, gives him the front
for a in (33.1,33.6,34.2,34.8): add(fx,paper(.25),a,.16,rng.uniform(-.3,.3)); add(fx,leafr(.2),a+.1,.08)
add(fx,latch(.8),35.4,.28,.3); add(fx,thud(.3),35.9,.18); [add(fx,foot(.9),a,.28) for a in (36.25,36.55,36.82)]
for i,a in enumerate(np.arange(37.1,38.4,.327)): add(fx,foot(1),a,.46-.08*i)
huff(37.2,39.8,.14,.45); [add(fx,paper(.2),a,.16) for a in (38.6,39.0,39.4)]; add(fx,tink(3300,.3),40.02,.24); add(fx,clunk(.3),40.42,.18); add(fx,hiss(1.2),40.35,.30,.3); add(fx,bp(hiss(2.0),None,2500),41.4,.10)
add(fx,diesel(2.1,30),41.3,.42,.1); add(fx,diesel(1.4,34),42.0,.30,.5)
# with the stretcher
add(fx,huey(2.9),43.4,.26,-.3)
for a in np.arange(43.5,46.2,.21): add(fx,foot(.8),a,.20,rng.uniform(-.4,.4))
# six, two
add(fx,chime(392),46.5,.20); add(fx,chime(523.25),49.8,.20); add(fx,chime(440),50.9,.20); add(fx,leafr(.9),48.2,.06)
add(fx,swell_(bp(bike(2.6,60,70),None,500),.1,.6),52.0,.22); [add(fx,bp(foot(.9),None,900),a,.24,.2*(-1)**i) for i,a in enumerate(np.arange(52.2,54.6,.40))]
# they go; he goes in
add(fx,huey(2.9)*np.interp(T(2.9),[0,2.9],[1,.05]),54.75,.34,-.2); walk_(56.3,61.3,.72,.26); add(fx,tink(2500,.25),60.1,.07,.4)
add(fx,scrape(.25),62.75,.12); add(fx,paper(.35),63.05,.24); add(fx,leafr(.35),63.45,.10)
# home with them
add(fx,bp(engine_(1.9),None,500)*.6,64.35,.20); add(fx,bp(rng.normal(size=int(1.9*SR)),60,900)*np.hanning(int(1.9*SR)),64.35,.20); add(fx,tink(2600,.7),66.4,.16); walk_(68.5,70.4,.545,.26)
t=T(4.0); add(fx,bp(rng.normal(size=len(t)),50,320)*np.minimum(1,t/.4),70.47,.16)
for c in (2.45,3.98,8.85,11.8,14.2,16.85,19.95,22.25,27.85,30.2,32.9,35.2,37.05,38.45,39.95,41.3,43.4,46.3,52.0,54.75,58.0,64.35,66.25,68.4): add(fx,whoosh(.36),c-.24,.07)
# score: a walking bass under every trip down the road, each time slower; the tune is only whole at the end
for c,a,b,g,br in (('Dm',0,2.4,.32,600),('Dm',2.45,3.9,.34,420),('E',3.98,5.45,.38,620),('F',5.6,8.8,.30,1050),('C',8.9,11.7,.28,900),('Am',11.8,14.1,.30,850),('F',14.2,16.8,.28,900),('Dm',16.9,19.8,.28,560),('Am',19.95,22.2,.32,480),('E',22.3,23.75,.40,600),
 ('Dm',28.0,30.1,.18,300),('Am',30.2,32.8,.24,420),('F',32.9,35.1,.28,620),('G',35.2,37.0,.30,760),('Dm',37.1,39.9,.36,560),('Am',40.0,41.3,.32,700),('F',41.3,43.3,.36,1000),('Dm',43.4,46.2,.30,620),('F',46.4,49.5,.26,620),('Am',49.6,51.9,.26,620),('C',52.0,54.6,.32,1000),('Dm',54.8,57.9,.24,480),('Am',58.0,61.0,.18,340),
 ('F',64.3,66.2,.32,900),('C',66.3,68.3,.32,1050),('Dm',68.4,70.4,.28,700),('F',70.5,72.3,.34,950),('C',72.3,74.5,.42,1300)): pad(A[c],a,b,g,br)
pulse(.05,5.3,49,2,.5); pulse(17.0,23.7,49,2,.42); pulse(37.1,43.2,49,3,.46); pulse(43.5,46.2,49,2,.40); pulse(56.3,60.8,44,1.38,.32)
def tune(a,N_,g=.30,dt=.36):
    for i,f in enumerate(N_): add(mu,pluck(f,2.4),a+i*dt,g,(-.2,.2)[i%2])
tune(5.8,(349.2,440,523.25)); tune(7.3,(523.25,440)); tune(9.1,(392,523.25,659.3),.24); tune(14.4,(440,523.25),.24); tune(33.1,(349.2,440,523.25),.24); tune(41.4,(523.25,698.5,880),.28,.28)
tune(46.6,(349.2,440,523.25),.24,.5); tune(49.8,(440,),.28); tune(50.8,(523.25,),.28); tune(52.2,(523.25,659.3,784),.28,.5); tune(58.4,(440,),.18); tune(60.2,(392,),.16)
tune(64.5,(349.2,440,523.25,698.5),.30); tune(66.5,(523.25,659.3,784),.26); tune(68.6,(293.7,349.2,440),.26); tune(70.6,(349.2,440,523.25,698.5),.30,.42); tune(72.4,(659.3,784,1046.5),.32,.46)
for f,a,d in ((220,.2,2.1),(349.2,5.8,2.8),(440,14.4,2.3),(293.7,46.6,2.7),(349.2,49.8,2.0),(392,52.2,2.3),(349.2,64.5,1.6),(349.2,70.7,1.6),(523.25,72.4,2.0)): add(mu,reed(f,d),a,.26)
