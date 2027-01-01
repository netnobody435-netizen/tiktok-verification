"""Sound cues for Richard Poles. A tank in a wood full of birds; one blow; then almost nothing."""
H1=40.20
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
cr=(np.sin(2*np.pi*4300*tt)*(np.sin(2*np.pi*23*tt)>0)*(.6+.4*np.sin(2*np.pi*.8*tt))+np.sin(2*np.pi*3900*tt)*(np.sin(2*np.pi*19*tt+1)>0)*.7)*.08
lane(wind,Z((0,9.1,.06),(9.1,15.4,.10),(22.8,40.1,.07),(44.5,48.8,.07),(50.9,54.4,.10),(54.5,61.5,.13),(61.6,71.3,.11),(71.35,75,.06))); lane(cr,Z((11.8,15.4,.14),(64.9,71.3,.30))); lane(rumble,Z((0,9.1,.45),(33.0,39.5,.45),(39.5,40.2,.5),(71.4,75,.35))); lane(sea,Z((15.5,18.6,.22),(18.65,20.6,.70),(20.65,22.7,.30))); lane(room,Z((48.9,50.8,.14)))
def birds(a,b,n,g=.35):
    for t in rng.uniform(a,b,n): f=rng.uniform(2400,4200); [add(fx,bird(f*(1+.08*k)),t+.11*k,g*rng.uniform(.5,1),rng.uniform(-.7,.7)) for k in range(rng.integers(1,4)) if t+.3<b]
birds(.3,9.0,7,.25); birds(22.9,33.0,20,.38); birds(50.9,54.3,7,.3); birds(61.7,71.2,14,.3); birds(71.5,74.8,4,.25)
# the tank, close then along the row then from the wood
q=tank(6.4,26); add(fx,q*np.interp(T(6.4)[:len(q)],[0,1.85,2.9,3.55,3.65,6.4],[.75,.8,1.25,1.3,.6,.55]),0,.50,0); q=tank(2.8,26); add(fx,q*np.interp(T(2.8)[:len(q)],[0,1,2.8],[.35,.5,.3]),6.33,.42,.3)
for a in (.5,1.3,2.4,3.1,4.4,5.5): add(fx,metal(rng.uniform(700,1400),.3),a,.09,rng.uniform(-.4,.4))
# three names, heels
for a in (9.25,10.05,10.85): add(fx,step(150,1600,1.1),a,.28)
# the mortar
add(fx,metal(1900,.35),12.15,.10,-.2); add(fx,scrape(.5),12.2,.16); add(fx,metal(1300,.4),13.0,.20,.05); add(fx,scrape(.3),13.25,.18)
add(fx,tubeshot(),14.02,1.5); add(fx,snap(),14.02,.8); add(fx,bp(far(1),None,500),15.0,.35,.4)
# harbour, gangplank
add(fx,horn(1.5),15.55,.36,-.3)
for a in (15.9,16.5,17.3,18.1): add(fx,bird(rng.uniform(1900,2400)),a,.35,rng.uniform(-.5,.5))
for a in np.arange(15.5,17.0,.36): add(fx,step(),a,.24)
for a in np.arange(17.1,18.6,.31): add(fx,wood(.6,140),a,.20,rng.uniform(-.3,.3)); add(fx,step(),a+.1,.22)
# the river
for a in np.arange(18.75,20.5,.6): add(fx,slosh(1.3),a,.8,-.3); add(fx,slosh(1.0),a+.16,.6,.35); add(fx,wood(.5,90),a+.1,.2)
for a in np.arange(20.7,22.7,.30): add(fx,wood(.7,100),a,.22,rng.uniform(-.4,.4)); add(fx,step(),a+.05,.2)
# green hills
q=tank(2.1,24); add(fx,bp(q,None,900),22.8,.22,.1)
for a in np.arange(25.0,26.8,.34): add(fx,step(500,4200,.7),a,.26,rng.uniform(-.4,.4)); add(fx,crumble(.25,26),a,.10)
add(fx,metal(2200,.3),27.0,.10); add(fx,pourl(.5),27.6,.16); add(fx,paper(.3),28.3,.2,-.4)
for a in np.arange(29.0,30.5,.35): add(fx,step(400,3600,.7),a,.24)
# someone else
add(fx,scrape(.25),30.9,.10,-.3); add(fx,metal(2700,.22),31.9,.14,.2); add(fx,crumble(.5,16),32.4,.15)
q=tank(2.1,26); add(fx,q,33.0,.36,0); q=tank(2.4,16); add(fx,q,35.1,.28,.2)
for a in (35.6,36.3,36.95): add(fx,step(150,1500,1.1),a,.35,-.2); add(fx,metal(rng.uniform(800,1500),.3),a+.05,.16,-.2)
q=tank(2.75,29); add(fx,q*np.interp(T(2.75)[:len(q)],[0,1.9,2.05,2.68,2.75],[.8,1.0,.75,1.0,0]),37.5,.50,0)
# the strike
add(fx,snap(),H1,3.0); add(fx,boom(3.2,105),H1,2.1); add(fx,blow(1.3,4.5),H1,1.3); add(fx,metal(420,1.2),H1+.02,.55); add(fx,crumble(1.3,26),H1+.3,.35); add(fx,ring_(4.0),H1+.35,.75)
add(fx,bp(step(60,700,1.5),None,600),41.38,1.3); add(fx,crumble(1.2,10),41.6,.16); add(fx,metal(1500,.35),42.75,.12,-.4); add(fx,metal(1500,.3),42.98,.08,-.4)
for a,d in ((44.5,.42),(45.05,.3),(45.5,.6)): add(fx,gun(d,13),a,.75,.35)
for a in np.arange(44.55,46.0,.21): add(fx,crumble(.2,30),a,.22,rng.uniform(-.5,.5))
add(fx,gun(.3,11),46.5,.10,.5); add(fx,far(1),47.6,.25,-.5)
for a in (46.7,47.4,48.1): add(fx,paper(.3),a,.25,.2); add(fx,scrape(.16),a+.1,.08)
# canvas, road, field
add(fx,paper(.25),49.3,.2,.3); add(fx,bp(slosh(.6),None,900),50.1,.14)
for a in np.arange(50.95,52.5,.36): add(fx,step(260,2800,.9),a,.30)
add(fx,step(),52.75,.2); add(fx,metal(2600,.3),53.3,.06)
# the weapon; slowed flight; the hatch
add(fx,scrape(.4),54.6,.10); add(fx,metal(900,.5),54.75,.16,.2); u=T(1.75); add(fx,(bp(rng.normal(size=len(u)),90,900)*(.25+(u/1.75)**2)*np.interp(u,[0,.1,1.68,1.75],[0,1,1,0])),56.0,.9,.1)
add(fx,bp(boom(2.4,60),None,160),57.8,.9); add(fx,metal(330,1.0),58.5,.10,.2)
add(fx,bp(boom(2.0,50),None,130),59.55,.45)
# afterwards
add(fx,wood(.4,130),66.9,.18); add(fx,scrape(.4),67.1,.08); add(fx,wood(.5,300),68.0,.14,.3)
q=tank(3.65,25); add(fx,q*np.interp(T(3.65)[:len(q)],[0,.3,2.2,3.65],[.2,.75,.45,.15]),71.35,.42,0)
for c in (1.85,3.6,6.35,9.1,11.8,13.6,15.45,17.05,18.65,20.6,22.75,24.9,26.85,28.9,30.55,33.0,35.1,37.5,44.45,46.2,48.85,50.85,52.55,54.45,56.0,61.55,64.85,66.7,68.6,71.35): add(fx,whoosh(.38),c-.25,.10)
# score: plucked and walking; held breath in the trees; nothing after the strike; one reed; the walking tune comes back
for c,a,b,g,br in (('F',0,3.5,.28,800),('C',3.6,6.3,.28,900),('Dm',6.4,9.0,.34,540),('F',9.1,11.7,.30,1050),('C',11.8,15.4,.31,1150),('G',15.45,18.6,.31,1050),('Dm',18.65,20.5,.34,680),('F',20.6,22.7,.33,1000),('C',22.8,26.8,.30,1100),('Am',26.9,30.5,.28,800),('Dm',30.55,32.9,.34,480),('E',33.0,35.0,.32,500),('F',35.1,37.4,.28,800),('Dm',37.5,39.9,.34,560),('Am',46.3,48.7,.16,450),('F',48.85,50.8,.26,850),('C',50.85,52.4,.30,1100),('Am',52.55,54.3,.26,600),('Dm',54.5,57.7,.32,480),('E',57.8,59.3,.22,420),('Am',61.6,64.8,.27,800),('F',64.9,68.5,.30,950),('G',68.6,71.3,.31,1050),('C',71.4,75,.40,1400)): pad(A[c],a,b,g,br)
for f,a,d in ((220,.3,2.6),(261.6,3.8,2.2),(174.6,6.6,2.2),(220,9.3,2.2),(261.6,12.0,2.8),(246.9,15.7,2.6),(174.6,18.9,1.6),(220,20.8,1.8),(261.6,23.0,3.2),(220,27.1,3.0),(146.8,30.7,2.0),(220,49.0,1.7),(220,52.8,1.4),(220,61.9,2.6),(261.6,65.1,3.0),(246.9,68.8,2.2),(261.6,71.6,2.0),(329.6,73.4,1.5)): add(mu,reed(f,d),a,.30)
SC={'Dm':(293.7,349.2,440),'E':(329.6,415.3,493.9),'F':(349.2,440,523.25),'C':(392,523.25,659.3),'G':(392,493.9,587.3),'Am':(329.6,440,523.25)}
for c,a,b,s_ in (('F',.1,3.5,.45),('C',3.7,6.2,.45),('Dm',6.5,8.8,.6),('F',9.2,11.6,.41),('C',11.9,15.3,.41),('G',15.5,18.5,.45),('Dm',18.7,20.4,.35),('F',20.7,22.6,.4),('C',22.9,26.7,.45),('Am',27.0,30.4,.5),('Dm',30.7,32.6,.8),('E',33.1,34.9,.45),('F',35.2,37.3,.41),('Dm',37.6,39.4,.35),('F',49.0,50.7,.5),('C',50.9,52.3,.41),('Am',52.7,54.0,.65),('Am',61.8,64.7,.55),('F',65.0,68.4,.5),('G',68.7,71.2,.45),('C',71.5,74.6,.41)):
    for i,a_ in enumerate(np.arange(a,b,s_)): add(mu,pluck(SC[c][i%3]*(2 if c in 'FCG' and i%4==3 else 1),2.4),a_,.32,rng.uniform(-.3,.3))
