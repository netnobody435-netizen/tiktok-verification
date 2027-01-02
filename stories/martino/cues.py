"""Sound cues for Amanda Martino. A hum in the wire; the same three notes each time a voice gets through."""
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

B,B2,POP=28.75,54.85,67.14
def bike(d,f0=62,f1=92): t=T(d); f=f0+(f1-f0)*(t/d); p=2*np.pi*np.cumsum(f)/SR; return (np.tanh(2.2*np.sin(p))*.5+.35*np.sin(2*p+.5)+.25*np.sin(4*p))*.35+bp(rng.normal(size=len(t)),300,2600)*(.5+.5*np.sin(p))*.28
def swell_(x,a,b): return x*np.linspace(a,b,len(x))**1.6
def walk_(a,b,r=.545,g=.24,lo=150):
    for x in np.arange(a,b,r): add(fx,step(lo,1900,.9),x+rng.uniform(-.012,.012),g,rng.uniform(-.25,.25))
def many(a,b,n,g=.09):
    for x in rng.uniform(a,b,n): add(fx,step(200,1700,.8),x,g,rng.uniform(-.7,.7))
def hiss(d): t=T(d); return bp(rng.normal(size=len(t)),900,6500)*np.minimum(1,np.minimum(t/.12,(d-t)/.3)).clip(0)*.5

def telering(d=.9): t=T(d); return (np.sin(2*np.pi*440*t)+np.sin(2*np.pi*480*t))*(.6+.4*(np.sin(2*np.pi*20*t)>0))*np.minimum(1,np.minimum(t/.01,(d-t)/.05)).clip(0)*.22
def buzz(d=.32): t=T(d); return (np.sin(2*np.pi*160*t)+.5*np.sin(2*np.pi*320*t)+.3*np.sin(2*np.pi*480*t))*np.minimum(1,np.minimum(t/.01,(d-t)/.03)).clip(0)*.4
def zing(d,f=880): t=T(d); return sum(np.sin(2*np.pi*f*k*t+.6*np.sin(2*np.pi*5*t))*a for k,a in ((1,.4),(1.5,.25),(2,.2),(3,.1)))*np.sin(np.pi*np.minimum(1,t/d))**.7*.22
def popb(): t=T(.16); return (bp(rng.normal(size=len(t)),500,11000)*np.exp(-t*85)*2.6+np.sin(2*np.pi*210*t)*np.exp(-t*60)*1.2)
def bounce(g=1): t=T(.28); return (np.sin(2*np.pi*(95+60*np.exp(-t*50))*t)*np.exp(-t*22)*1.3+bp(rng.normal(size=len(t)),300,1800)*np.exp(-t*70)*.6)*g
lane(wind,Z((7.5,9.85,.05),(16.3,18.8,.10),(21.2,23.25,.07),(23.35,25.95,.09),(26.0,28.7,.06),(31.8,33.65,.08),(35.2,36.8,.09),(44.8,48.5,.10),(55.9,58.0,.09),(70.4,72.5,.05)))
lane(hum,Z((9.95,12.6,.06),(18.9,21.1,.04),(41.75,44.7,.03))); lane(room,Z((0,4.55,.22),(12.7,16.25,.18),(18.9,21.1,.20),(29.7,31.7,.10),(33.75,35.15,.22),(36.9,38.25,.25),(38.35,39.95,.22),(41.75,44.7,.20),(58.1,59.9,.12),(67.6,70.3,.25))); lane(rumble,Z((0,4.55,.26),(33.75,35.15,.14),(38.35,39.95,.24),(60.0,63.6,.10)))
# the back of the truck
add(fx,bp(diesel(4.5,29),None,500),.02,.34); [add(fx,bp(thud(.6),None,500),a,.22,rng.uniform(-.4,.4)) for a in (.7,1.9,3.3)]; add(fx,tink(3100,.3),.75,.06,.5); [add(fx,bp(heart(1),None,140),a,.55) for a in (2.75,3.55,4.25)]; add(fx,paper(.3),3.35,.18); huff(.1,2.8,.07,.55)
# home
birds(4.7,9.8,9,.10); [add(fx,foot(.8),a,.26) for a in np.arange(7.6,9.85,.53)]; add(fx,leafr(.4),8.0,.05)
# the board: the plug goes in
add(fx,scrape(.3),10.3,.06); add(fx,latch(1.0),11.42,.50); add(fx,key(1),11.46,.35); add(fx,tink(1900,.3),11.47,.14); add(fx,zing(1.0,784),11.55,.22)
# the building at night
crick(12.8,16.2,.035); lane(gen,Z((12.75,16.2,.12),)); [add(fx,tink(f,.2),a,.07,.4) for a,f in ((13.1,2600),(13.55,3100),(14.9,2700),(15.5,3300))]; add(fx,scrape(.3),14.3,.08)
# the wire
add(fx,zing(2.5,523.25),16.32,.50); add(fx,swell_(rush(1.2),.3,1)*.5,16.4,.08); add(fx,zing(1.6,587.3),35.22,.46)
# gym, ramp
[add(fx,foot(.8),a,.20) for a in np.arange(19.0,21.1,.70)]; [add(fx,clunk(.6),a,.14,p) for a,p in ((19.25,-.5),(20.35,.5))]; add(fx,bp(prop_(2.2,62),None,900),21.15,.16); [add(fx,foot(.9),a,.24) for a in np.arange(21.3,23.2,.57)]
# the convoy
add(fx,swell_(diesel(2.7,31),.35,1),23.3,.38,-.1); add(fx,swell_(diesel(1.5,34),.3,1),24.5,.26,.4); add(fx,crumble(2.4,16),23.4,.12)
# parked. Then not
crick(26.05,28.6,.045); add(fx,bp(diesel(2.7,25),None,420),26.0,.24); add(fx,static(.25),27.0,.05)
shell_(B,1.5); add(fx,boom(2.8,54),B,1.3); add(fx,crumble(2.0,26),B+.30,.36)
t=T(5.0); add(fx,(np.sin(2*np.pi*3150*t)+.5*np.sin(2*np.pi*3163*t))*np.interp(t,[0,.3,2.0,5.0],[0,1,.5,0])*.06,B+.35,1.0); [add(fx,bp(heart(1),None,140),a,.8) for a in (29.75,30.5,31.25)]; add(fx,muff(static(.5)),30.9,.18); add(fx,breath(.6,500,1900),31.1,.10)
[add(fx,foot(.95),a,.28,rng.uniform(-.4,.4)) for a in np.arange(31.8,33.65,.115)]; huff(31.8,33.6,.10,.42); add(fx,latch(.9),33.3,.20)
# a phone
add(fx,bp(diesel(1.5,27),None,400),33.7,.20); add(fx,key(.8),34.55,.22); add(fx,sonar(988,.3),34.7,.22)
add(fx,bp(boom(1.6,50),None,300),36.9,.22); [add(fx,buzz(),a,.42,.2) for a in (37.28,37.72)]
add(fx,bp(diesel(1.7,29),None,500),38.3,.26); add(fx,bp(static(1.6),600,2400),38.35,.045,.3)
add(fx,swell_(diesel(1.75,36),.25,1),39.98,.44); add(fx,swell_(rush(.6),.4,1),41.1,.18)
# the ward
[add(fx,sonar(880,.22),a,.10,.5) for a in (41.95,42.85,43.75,44.55)]; add(fx,bp(swell_(diesel(2.8,30),.4,1),None,260),41.8,.20)
# one of their own
add(fx,bell_(392,2.4),44.95,.24); add(fx,bell_(523.25,2.2),47.35,.18); add(fx,leafr(.9),46.6,.05)
# the gunner's screen
lane(hum,Z((48.65,54.8,.05),)); add(fx,swell_(bp(bike(1.8,70,92),300,3000),.4,1),48.65,.22); add(fx,swell_(bp(bike(2.0,92,66),300,3000),1,.35),50.55,.20,.3); [add(fx,key(.5),a,.10) for a in (48.7,50.5,52.32)]
add(fx,swell_(bp(bike(2.55,66,104),300,3000),.3,1),52.3,.30); add(fx,bp(boom(2.2,64),None,260),B2,1.0); add(fx,static(.95,1.0),B2+.02,.22)
add(fx,bp(heart(1),None,140),55.35,.5); add(fx,crumble(1.8,8),56.0,.12); add(fx,breath(.5),57.4,.08)
add(fx,tink(2600,.9),58.15,.22,-.3); add(fx,tink(2450,.9),58.95,.24,.3)
# the parkway
t=T(2.72); add(fx,(bp(rng.normal(size=len(t)),60,700)*.8+np.sin(2*np.pi*74*t)*.14),59.95,.24); add(fx,rush(.5)*.5,61.5,.16,-.6); [add(fx,tink(5600+300*i,.5),a,.10+.03*i,.5) for i,a in enumerate((61.45,62.0,62.45))]
[add(fx,bp(heart(1),None,140),a,.9) for a in (62.70,63.20)]; t=T(1.9); add(fx,(np.sin(2*np.pi*3150*t)+.5*np.sin(2*np.pi*3163*t))*np.interp(t,[0,.9,1.5,1.9],[0,1,.8,0])*.035,62.7,1.0)
add(fx,bp(diesel(1.6,29),None,800),63.65,.40); add(fx,wind[:int(1.6*SR)]*np.hanning(int(1.6*SR)),63.65,.20); add(fx,bp(static(.4),500,2400),63.9,.07); add(fx,bp(boom(1.4,40),None,120),63.66,.5)
# the balloon
birds(65.3,67.0,5,.10); add(fx,squeak(1500),66.0,.05); add(fx,popb(),POP,1.25); t=T(.42); add(fx,(np.sin(2*np.pi*3150*t))*np.exp(-t*9)*.05,POP+.05,1.0)
# a court; the street
add(fx,leafr(.25),68.88,.30); [add(fx,bounce(),a,g) for a,g in ((69.55,.42),(70.05,.24))]; [add(fx,squeak(2300),a,.035,.4) for a in (67.9,68.35)]
[add(fx,foot(.8),a,.22) for a in np.arange(70.5,72.5,.60)]; add(fx,zing(2.0,523.25),70.6,.30); crick(70.4,72.5,.025)
birds(72.6,74.7,7,.13); add(fx,leafr(1.2),72.7,.05); add(fx,breath(1.0,400,1800),73.9,.05)
for c in (2.85,4.6,7.5,9.9,12.65,16.3,18.85,21.15,23.3,26.0,33.7,35.2,36.85,38.3,40.0,41.7,44.75,48.6,52.3,55.85,58.05,59.95,65.25,67.55,70.35,72.55): add(fx,whoosh(.36),c-.24,.07)
# score
for c,a,b,g,br in (('Am',0,2.8,.30,480),('F',2.85,4.5,.26,420),('C',4.6,7.4,.32,1100),('G',7.5,9.8,.30,950),('Am',9.9,12.6,.28,800),('F',12.65,16.2,.28,700),('C',16.3,18.8,.38,1200),('G',18.85,21.1,.32,1000),('C',21.15,23.2,.34,1100),('Dm',23.3,25.9,.34,620),('E',26.0,28.6,.26,420),
 ('Am',31.8,33.6,.28,420),('Dm',33.7,35.1,.22,420),('F',35.2,36.8,.30,900),('F',36.9,38.2,.14,380),('Am',38.3,39.9,.24,520),('E',40.0,41.6,.32,600),('F',41.75,44.7,.28,720),('Dm',44.8,48.5,.28,560),('Am',48.65,52.2,.26,360),('E',52.3,54.75,.36,480),
 ('Dm',55.9,58.0,.22,420),('F',58.1,59.9,.34,1000),('C',60.0,62.4,.26,800),('E',63.7,65.2,.38,420),('C',65.3,67.0,.24,900),('F',67.6,70.2,.36,1150),('G',70.4,72.4,.32,950),('C',72.5,75.0,.44,1350)): pad(A[c],a,b,g,br)
pulse(.05,4.5,49,2,.34); pulse(23.4,28.6,49,2,.40); pulse(40.0,41.6,55,3,.42); pulse(48.7,54.7,44,2,.40)
def tune(a,N_,g=.30,dt=.36):
    for i,f in enumerate(N_): add(mu,pluck(f,2.4),a+i*dt,g,(-.2,.2)[i%2])
tune(4.7,(523.25,659.3,784),.28); tune(7.7,(493.9,587.3,784),.24); tune(13.0,(440,523.25),.20); tune(16.4,(523.25,784,1046.5),.34,.42); tune(19.0,(493.9,587.3),.24); tune(21.3,(523.25,659.3,784),.28)
tune(35.3,(523.25,784,1046.5),.28,.34); tune(38.6,(440,),.18); tune(42.0,(523.25,440),.22,.6); tune(45.0,(440,349.2,293.7),.24,.7); tune(58.3,(523.25,698.5),.28,.5); tune(60.1,(523.25,659.3),.22); tune(67.8,(523.25,698.5,880),.30); tune(70.6,(493.9,587.3,784),.26,.42); tune(72.7,(523.25,784,1046.5),.38,.48)
for f,a,d in ((220,.2,2.4),(392,7.7,2.0),(523.25,16.4,2.2),(293.7,45.0,3.2),(349.2,58.2,1.6),(349.2,67.8,2.2),(523.25,72.7,2.2)): add(mu,reed(f,d),a,.24)
