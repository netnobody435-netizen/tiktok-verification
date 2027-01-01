"""Sound cues for Cole Stasney. A heavy door; an engine; one blow; then the inside of a steel box: ticking metal, muffled guns, breath."""
H1=19.15; H2=21.75; CUT=49.10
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
inside=Z((2.1,5.2,.20),(27.5,38.0,.20),(39.6,51.9,.20))
lane(wind,Z((7.3,10.3,.10),(10.4,16.9,.12),(16.9,19.0,.10),(22.3,27.4,.10),(38.1,39.5,.10),(52.6,56.4,.12),(71.45,75,.12))); lane(room,inside); lane(rumble,Z((2.1,5.2,.28),(5.3,7.3,.5),(27.5,38,.26),(39.6,49,.28),(60.9,62.3,.45))); lane(city,Z((59.1,60.8,.10),(62.4,69.0,.06)))
# the door
q=diesel(2.05); add(fx,q*np.interp(T(2.05)[:len(q)],[0,1.25,1.3,2.0,2.05],[.5,.5,.26,.26,0]),0,.34); add(fx,creak(.8,210),.42,.30,.3); add(fx,clunk(),1.29,1.15); add(fx,latch(),1.46,.55,.2); add(fx,step(),1.75,.3)
# upside down
add(fx,bp(boom(1.6,40),None,110),2.06,.55); add(fx,ring_(3.0),2.1,.9)
for a in (2.3,3.15,4.2): add(fx,choke(),a,.42)
for a in (2.7,3.9): add(fx,creak(.7,180),a,.16,-.4)
for a in np.arange(2.1,5.1,.72): add(fx,heart(),a,.55)
for a in np.arange(5.4,7.1,1.05): add(fx,heart(.8),a,.55)
# the road
for a,d,g,p0,p1 in ((10.4,3.2,.18,0,0),(13.6,1.6,.42,-.2,.3),(15.2,1.7,.48,0,0),(16.9,1.72,.34,.2,0)): q=diesel(d); add(fx,q*np.interp(T(d)[:len(q)],[0,.1,d*.6,d-.08,d],[.3,.8,1,.9,0]),a,g,(p0+p1)/2)
add(fx,diesel(.5)*np.interp(T(.5)[:int(.5*SR)],[0,.1,.45,.5],[0,1,.2,0]),14.5,.35,.5)
for a in (17.5,18.0,18.35): add(fx,crumble(.25,26),a,.10,.3)
# the blow, the two turns, the landing
add(fx,snap(),H1,3.2); add(fx,boom(3.4,115),H1,2.5); add(fx,blow(1.6,3.6),H1,1.6); add(fx,crumble(2.2,34),H1+.3,.34)
for a in (20.35,21.0): add(fx,bp(whoosh(.5,True),None,1600),a,.8,-.2)
add(fx,snap(),H2,2.6); add(fx,boom(2.6,80),H2,2.2); add(fx,metal(260,1.4),H2+.01,.9); add(fx,metal(420,1.1),H2+.02,.6); add(fx,crumble(1.3,30),H2+.1,.5); add(fx,ring_(4.0),H2+.4,.6)
for a,f in ((22.7,1500),(23.25,1900),(23.9,1250)): add(fx,metal(f,.35),a,.10,.3)
add(fx,creak(1.0,150),23.2,.16,.2)
# the last truck
for a in (24.55,24.93,25.27): add(fx,bp(rush(.28),None,3500),a,.25,-.5); add(fx,boom(1.3,80),a+.27,.42,.1); add(fx,blow(.5,9),a+.27,.2,.1)
fire_=bp(rng.normal(size=N),60,800)*(1+.35*np.sin(2*np.pi*1.7*tt)*np.sin(2*np.pi*.6*tt)); lane(fire_,Z((25.2,27.4,.16)))
for a,d in ((26.3,.35),(26.95,.3)): add(fx,bp(gun(d,10),None,2200),a,.30,.4)
# waking
for a in np.arange(27.7,38.0,.80): add(fx,heart(),a,.55)
for a,f in ((27.9,2100),(28.6,1700),(30.0,1900),(32.9,1600),(34.4,2000),(35.3,1500),(44.6,1700),(47.6,1900)): add(fx,metal(f,.3),a,.09,.4)
add(fx,gasp(.35),28.92,.55)
add(fx,turn(.9),29.1,.35)
for a in (30.9,31.9,32.5,33.2): add(fx,choke(),a,.40)
for a in (30.5,33.8,36.2,40.2,43.2): add(fx,creak(.8,170),a,.15,-.4)
for a,d in ((28.2,.4),(30.3,.3),(32.0,.5),(34.0,.4),(35.9,.35),(37.5,.4),(40.3,.4),(42.1,.5),(44.0,.3),(46.0,.4)): add(fx,muff(gun(d,11)),a,.55,rng.uniform(-.6,.6))
for a in (33.9,40.9,45.1): add(fx,muff(far(1),300),a,.5,.5)
for a in (35.6,35.9,36.15,36.4): add(fx,latch(.6),a,.34)
# outside, nobody
for a,x,y in ((38.45,0,0),(38.9,0,0),(39.25,0,0)): add(fx,crack(),a,.55,-.3); add(fx,crumble(.25,30),a+.03,.2,.2)
# the man above
add(fx,paper(.3),39.9,.14,.3); add(fx,creak(.9,140),40.4,.24,.3); add(fx,scrape(.35),41.3,.12,.3); add(fx,breath(.7,400,1800),42.0,.28,.3)
for a in np.arange(39.7,47.6,.85): add(fx,heart(.7),a,.42)
add(fx,paper(.25),44.8,.2,.2); add(fx,scrape(.3),45.3,.14,.2); add(fx,latch(1.2),46.22,.75,.2); add(fx,paper(.35),46.35,.35); add(fx,bp(step(60,900,1.6),None,800),46.98,1.3); add(fx,metal(330,.7),46.98,.22); add(fx,scrape(.3),47.2,.16)
# the strap
for i,a in enumerate(np.arange(47.95,49.02,.21)): add(fx,scrape(.17),a,.30,-.2)
add(fx,snap(),CUT,.75); add(fx,wood(1,320),CUT,.5); add(fx,bp(whoosh(1.1,False),None,1400),CUT+.12,.45)
add(fx,gasp(.75),50.40,1.0); add(fx,breath(.7,350,1900),51.22,.55)
# the door, the other way
add(fx,latch(1.3),51.98,.7); add(fx,clunk(.7),52.18,.6); add(fx,creak(.7,230),52.30,.22)
for a in np.arange(54.0,56.4,.36): add(fx,step(400,3400,.8),a,.26,rng.uniform(-.4,.4)); add(fx,scrape(.15),a+.12,.07)
q=huey(2.6,8.8); add(fx,q*np.interp(T(2.6)[:len(q)],[0,.25,1.5,2.5,2.6],[0,.8,1,.5,0]),56.45,.62,0)
# the quiet room
for a in (59.25,60.15): t=T(.12); add(fx,np.sin(2*np.pi*980*t)*np.sin(np.pi*t/.12)*.12,a,.5,-.4)
add(fx,bp(boom(1.2,35),None,110),60.9,.45)
# home
add(fx,latch(.5),62.78,.30,.2); add(fx,creak(.5,520),62.95,.10,.3)
for a in (64.55,64.8,65.15,65.6): add(fx,tink(rng.uniform(4200,5600)),a,.20,.1)
def birds(a,b,n,g=.35):
    for t in rng.uniform(a,b,n): f=rng.uniform(2400,4200); [add(fx,bird(f*(1+.08*k)),t+.11*k,g*rng.uniform(.5,1),rng.uniform(-.7,.7)) for k in range(rng.integers(1,4)) if t+.3<b]
birds(62.6,68.8,13,.28)
for a in np.arange(66.6,68.8,.62): add(fx,paper(.3),a,.10,-.3)
# the echo
add(fx,creak(.35,210),69.2,.24,.2); add(fx,clunk(),69.62,1.0); add(fx,latch(1.2),70.18,.5); add(fx,clunk(.6),70.34,.5)
q=huey(3.5,8.8); add(fx,bp(q,None,900)*np.interp(T(3.5)[:len(q)],[0,.5,3.4,3.5],[0,.15,.7,.5]),71.45,.50,0)
for c in (2.05,5.25,7.3,10.4,13.6,15.2,22.2,27.5,30.2,31.75,33.4,35.35,36.55,38.1,39.55,42.7,44.5,46.1,47.75,53.95,59.05,62.4,64.4,66.3,71.4): add(fx,whoosh(.36),c-.24,.09)
# score: low and held inside the truck, nothing for the blow, one line that rises when the strap goes
for c,a,b,g,br in (('F',0,2.0,.24,800),('Dm',2.1,5.1,.36,460),('Am',5.3,7.0,.18,360),('F',7.35,10.3,.30,1000),('C',10.4,13.5,.30,1050),('G',13.6,16.8,.28,900),('Dm',16.9,18.6,.34,480),('Dm',24.7,27.3,.30,480),('Am',28.2,30.1,.22,420),('Dm',30.2,33.3,.34,460),('E',33.4,35.2,.32,460),('Dm',35.35,38.0,.34,520),('Am',38.1,39.5,.26,560),('E',39.6,41.0,.32,480),('F',41.0,44.4,.30,720),('G',44.5,47.6,.30,800),('E',47.75,49.0,.30,560),('C',50.5,53.8,.32,1200),('F',53.95,56.4,.32,1100),('G',56.5,58.9,.30,1100),('Am',59.05,62.3,.26,620),('F',62.4,66.2,.30,1000),('C',66.3,68.9,.30,1100),('Dm',69.0,70.1,.26,520),('G',70.15,71.3,.30,1100),('C',71.4,75,.42,1400)): pad(A[c],a,b,g,br)
for f,a,d in ((174.6,2.4,2.4),(261.6,7.6,2.4),(329.6,10.7,2.6),(293.7,13.9,2.6),(146.8,30.5,2.5),(174.6,35.6,2.2),(220,41.3,2.8),(246.9,44.8,2.6),(261.6,50.7,1.6),(329.6,52.2,1.7),(349.2,54.2,2.1),(293.7,56.8,2.0),(220,59.4,2.6),(261.6,62.7,3.2),(329.6,66.6,2.2),(293.7,70.3,1.0),(261.6,71.6,1.8),(392,73.2,1.7)): add(mu,reed(f,d),a,.30)
SC={'Dm':(293.7,349.2,440),'E':(329.6,415.3,493.9),'F':(349.2,440,523.25),'C':(392,523.25,659.3),'G':(392,493.9,587.3),'Am':(329.6,440,523.25)}
for c,a,b,s_ in (('F',.1,1.9,.45),('F',7.5,10.2,.41),('C',10.5,13.4,.41),('G',13.7,16.7,.38),('Dm',17.0,18.4,.35),('Dm',24.8,27.2,.5),('F',41.2,44.2,.62),('G',44.6,47.5,.5),('E',47.9,48.9,.35),('C',50.7,53.7,.5),('F',54.0,56.3,.41),('G',56.6,58.8,.41),('Am',59.3,60.8,.65),('F',62.6,66.1,.5),('C',66.4,68.8,.5),('G',70.3,71.2,.41),('C',71.5,74.6,.41)):
    for i,a_ in enumerate(np.arange(a,b,s_)): add(mu,pluck(SC[c][i%3]*(2 if c in 'FCG' and i%4==3 else 1),2.4),a_,.32,rng.uniform(-.3,.3))
