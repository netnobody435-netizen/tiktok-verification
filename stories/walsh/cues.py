"""Sound cues for Tyson Walsh. Footsteps are the clock: they pass the gate, they stop, they turn round. Chain and lock; a fight; quiet."""
H1,H2,BL=44.37,59.78,20.1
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
NI=((0,16.9,.08),(20.65,29.1,.09),(34.5,53,.08),(56.4,60,.08),(69.6,71.3,.08))
lane(wind,Z((0,16.9,.05),(16.95,20.6,.12),(20.65,29.1,.05),(29.15,31.7,.10),(34.5,60,.05),(60,64.4,.09),(69.55,75,.08))); lane(gen,Z(*NI)); lane(hum,Z((3,9.1,.018),(20.65,29.1,.022),(39.1,52.9,.020),(69.55,71.3,.02))); lane(room,Z((66.8,69.5,.16)))
lane(rumble,Z((3.0,7.1,.22),(44.5,52.9,.26),(53,56.3,.34),(56.4,59.7,.28)))
# the hook
steps(.12,2.95,2.67,.42); huff(.3,2.9,.10)
add(fx,thud(),3.02,.9); scuffle(3.1,7.0,.24); huff(3.2,7.1,.13,.45)
add(fx,paper(.35),5.72,.34); add(fx,scrape(.3),5.9,.16)
add(fx,bp(boom(1.4,38),None,110),7.2,.5); add(fx,step(),8.95,.25)
# the base, the road
q=prop_(3.7,62); add(fx,bp(q,None,500)*np.interp(T(3.7)[:len(q)],[0,.8,3.0,3.7],[0,.5,.5,0]),9.15,.20,.5)
steps(12.9,16.95,2.74,.40); huff(13.1,16.9,.14,.73)
# 2010
for a in np.arange(17.05,20.0,.52): add(fx,step(300,3000,.8),a,.20,rng.uniform(-.3,.3))
add(fx,bird(3100),17.5,.3,.5); add(fx,bird(2800),18.3,.25,-.4)
add(fx,snap(),BL,2.2); add(fx,boom(2.0,100),BL,1.9); add(fx,blow(.9,6),BL,1.0); add(fx,crumble(.5,34),BL+.1,.35)
# first look
steps(20.75,22.65,2.67,.36,-.6,.5); steps(22.75,26.05,2.67,.42,-.2,.3); huff(22.9,26,.10)
add(fx,chain(.25,5,.6),22.0,.10,.3)
add(fx,whoosh(.7,False),25.2,.28,.1)
add(fx,bp(boom(1.2,42),None,110),26.1,.35); add(fx,scrape(.2),27.9,.12); add(fx,step(),28.6,.25)
# what the others wear, what he was taught
for a in (29.5,30.1,30.75,31.3): add(fx,step(200,2400,.9),a,.18,(a-30.4)*.5)
q=sum(np.interp(tt,[0,1],[1,1])*0 for _ in (0,))
for a in np.arange(31.85,34.4,.27): add(fx,bp(foot(.9),None,1400),a,.26); add(fx,bp(foot(.7),None,900),a+.02,.22,.4)
# looting
add(fx,latch(.9),34.62,.30,-.3); add(fx,metal(1300,.5),35.2,.16,-.2); steps(36.0,37.3,2.4,.34); huff(36.1,37.3,.13)
# he turns
steps(37.42,38.0,2.6,.45); add(fx,foot(.9),38.06,.42); add(fx,scrape(.25),38.3,.30); add(fx,foot(.8),38.62,.34); huff(38.1,39,.12,.5)
# second look
for a in (39.2,39.72,40.25): add(fx,step(150,2200,.9),a,.30)
add(fx,chain(.6,16),39.9,.18,.2); add(fx,chain(1.3,34),40.78,.34); add(fx,tink(2100,.5),42.12,.34); add(fx,tink(2900,.4),42.5,.22)
# he goes
steps(43.1,44.15,3.1,.60,-.5,0); add(fx,whoosh(.35),43.98,.22)
add(fx,snap(),H1,1.9); add(fx,thud(1.3),H1,2.4); add(fx,boom(1.0,70),H1,.9); add(fx,thud(),H1+.33,1.2); add(fx,crumble(.5,26),H1+.34,.32); add(fx,chain(.5,18),H1+.2,.34)
scuffle(44.95,49.5,.30); huff(44.9,49.5,.16,.42)
for a in (45.3,46.05,47.2): add(fx,thud(.6),a,.5)
add(fx,paper(.4),46.56,.42); add(fx,latch(.5),47.0,.2)
for a in (47.95,48.5,49.0): add(fx,tink(3900,.18),a,.16)
for a in np.arange(49.6,55.2,.62): add(fx,heart(),a,.62)
scuffle(51.3,55.1,.22); huff(49.7,55.2,.15,.5)
add(fx,bp(thud(1.2),None,500),55.22,1.0)
# the second man
for i,a in enumerate(np.arange(56.75,59.7,.31)): add(fx,foot(1),a,.16+.05*i,.25)
add(fx,snap(),H2,1.9); add(fx,thud(1.3),H2,2.4); add(fx,boom(1.0,60),H2,.9)
add(fx,chain(.3,5,.7),60.15,.16); add(fx,tink(2100,.5),60.45,.14); add(fx,ring_(2.4),59.95,.8)
# the plan
for i in range(13): add(fx,np.sin(2*np.pi*(430)*T(.16))*np.exp(-T(.16)*26)*.5,61.55+.14*i,.22,rng.uniform(-.5,.5))
add(fx,tink(3300,.6),65.95,.22)
for a in np.arange(67.0,68.1,.17): add(fx,key(.6),a,.14,.3)
# again
steps(69.6,70.5,2.67,.36,.7,.3); add(fx,scrape(.2),70.55,.2,.3)
steps(71.4,72.2,2.67,.45); add(fx,foot(.9),72.24,.42); add(fx,scrape(.28),72.95,.30); add(fx,foot(.8),73.35,.32)
def birds(a,b,n,g=.3):
    for t in rng.uniform(a,b,n): f=rng.uniform(2400,4200); [add(fx,bird(f*(1+.08*k)),t+.11*k,g*rng.uniform(.5,1),rng.uniform(-.7,.7)) for k in range(rng.integers(1,4)) if t+.3<b]
birds(60.8,64.2,6,.14); birds(72.5,74.8,6,.2)
for c in (3.0,5.1,7.2,9.15,12.85,14.9,16.95,18.95,20.6,22.7,24.6,26.1,27.45,29.1,31.75,34.5,35.95,37.35,40.75,46.5,47.8,49.55,51.3,52.95,56.4,58.5,61.2,64.5,66.8,69.55,71.35): add(fx,whoosh(.36),c-.24,.09)
# score: a low pulse that runs with him, stops when he stops
for c,a,b,g,br in (('Am',0,2.9,.26,620),('Dm',3.0,7.0,.34,460),('Am',7.25,9.0,.20,420),('F',9.2,12.7,.30,950),('C',12.9,16.8,.28,950),('G',17.0,20.0,.26,900),('Am',20.7,24.5,.26,560),('Dm',24.6,26.0,.26,480),('E',26.15,29.0,.28,480),('F',29.15,31.6,.24,760),('G',31.8,34.4,.26,760),('Am',34.5,37.2,.26,520),('Am',39.2,40.7,.22,420),('E',40.8,42.9,.32,520),('Dm',44.9,49.4,.32,500),('E',49.6,52.8,.34,480),('Dm',53.0,55.2,.30,380),('Dm',56.4,59.6,.34,520),('Am',61.2,64.4,.28,760),('F',64.5,66.7,.32,1100),('C',66.8,69.4,.32,1150),('G',69.6,71.2,.28,900),('F',71.4,72.9,.32,1100),('C',73.0,75,.42,1400)): pad(A[c],a,b,g,br)
def run_(a,b,f=55,r=2.67,g=.34):
    for i,x in enumerate(np.arange(a,b,1/r)): t=T(.3); add(mu,(np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*2*f*t))*np.exp(-t*13)*(1-np.exp(-t*500)),x,g*(1 if i%4==0 else .6))
run_(.05,2.9); run_(12.9,16.8); run_(20.7,26.0); run_(35.9,37.9); run_(43.1,44.2,62,3.1,.5); run_(45.0,49.4,49,3.1,.42); run_(56.6,59.6,49,3.2,.45); run_(69.6,70.6)
for f,a,d in ((220,.3,2.4),(174.6,9.4,3.0),(196,13.2,3.2),(146.8,17.2,2.6),(164.8,26.3,2.4),(174.6,29.3,2.2),(207.7,40.9,1.9),(146.8,53.2,2.0),(220,61.4,2.8),(261.6,64.7,2.0),(329.6,67.0,2.3),(293.7,69.7,1.4),(349.2,71.6,1.4),(392,73.2,1.7)): add(mu,reed(f,d),a,.28)
SC={'Dm':(293.7,349.2,440),'E':(329.6,415.3,493.9),'F':(349.2,440,523.25),'C':(392,523.25,659.3),'G':(392,493.9,587.3),'Am':(329.6,440,523.25)}
for c,a,b,s_ in (('F',9.3,12.6,.41),('C',13.0,16.7,.375),('G',17.1,19.8,.41),('Am',20.8,24.4,.375),('E',26.3,28.9,.5),('F',29.3,31.5,.41),('G',31.9,34.3,.41),('Am',34.7,37.1,.45),('E',40.9,42.8,.35),('Am',61.5,64.2,.5),('F',64.6,66.6,.41),('C',66.9,69.3,.41),('G',69.7,71.1,.41),('F',71.5,72.8,.41),('C',73.1,74.6,.41)):
    for i,a_ in enumerate(np.arange(a,b,s_)): add(mu,pluck(SC[c][i%3]*(2 if c in 'FCG' and i%4==3 else 1),2.4),a_,.30,rng.uniform(-.3,.3))
