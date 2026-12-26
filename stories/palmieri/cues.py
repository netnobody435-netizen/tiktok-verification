"""Sound cues for Vincent Palmieri. Shelling outside, muffled inside; it stops for his neck, for the 84, and after the direct hit. H1 = the tank, H2 = the bunker."""
H1=26.15; H2=49.8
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
wind=bp(rng.normal(size=N),180,900)*(1+.5*np.sin(2*np.pi*.21*tt)); room=bp(rng.normal(size=N),70,300); city=bp(rng.normal(size=N),90,600)*(1+.3*np.sin(2*np.pi*.17*tt)); rumble=bp(rng.normal(size=N),28,120)*(1+.7*np.sin(2*np.pi*.6*tt))
cr=(np.sin(2*np.pi*4100*tt)*(np.sin(2*np.pi*17*tt)>0)*(np.sin(2*np.pi*.9*tt)>.1)+np.sin(2*np.pi*3350*tt)*(np.sin(2*np.pi*13*tt+1)>0)*(np.sin(2*np.pi*.7*tt+2)>0)*.8)*.10
def lane(x,p):
    global fx
    fx+=(x*env(p))[:,None]
Z=lambda *q:[(0,0)]+[r for a,b,g in q for r in ((a-.03,0),(a+.08,g),(b-.08,g),(b+.03,0))]+[(D,0)]
lane(wind,Z((0,2.5,.09),(7.95,10.25,.20),(10.25,12.5,.12),(26.9,28.7,.06),(28.75,33.4,.10),(37.8,40.0,.12),(51.3,55.0,.10),(66.35,69.2,.10),(69.2,71.1,.16),(71.1,75,.14)))
lane(cr,Z((14.85,17.8,.6),(17.9,26.1,.22),(62.8,66.3,.35))); lane(rumble,Z((0,6.3,.55),(33.5,37.75,.6),(44.7,49.75,.6))); lane(room,Z((2.5,6.3,.16),(57.35,60.1,.14))); lane(city,Z((60.1,62.7,.16),(62.75,66.3,.08)))
# the hook: shells walking about outside, then heard through a roof
for a,g,p in ((.55,1.2,.5),(1.5,1.2,-.5),(2.1,1.0,.2)): add(fx,far(g),a,.75,p); add(fx,boom(1.4,70),a,.28,p)
for a,g in ((2.8,.9),(4.6,.5),(5.25,.8)): add(fx,bp(boom(1.6,60),None,300),a,.62*g); add(fx,crumble(.7,22),a+.08,.36*g)
# Korea, a street, a parade ground, the file
for a in np.arange(8.05,10.2,.62): add(fx,step(500,3800,.7),a,.24,rng.uniform(-.3,.3))
for a in np.arange(10.4,12.45,.5): add(fx,step(300,2600,.9),a,.32,.1)
for a in np.arange(12.6,14.8,.526): [add(fx,step(120,1500,.9),a+rng.uniform(0,.035),.24,rng.uniform(-.6,.6)) for _ in range(4)]
for a in np.arange(14.95,17.8,.31): add(fx,step(400,3200,.55),a,.16,rng.uniform(-.6,.6)); 
for a in (15.3,16.2,17.1): add(fx,metal(1900,.10),a,.03,.3)
# the tank
e=engine_(9.2); t=T(9.2); add(fx,e*np.interp(t,[0,.4,3.4,5.6,8.2,9.2],[0,.5,.75,1,.9,.12])[:len(e)],17.85,.40)
for a in np.arange(21.4,26.0,.476): add(fx,step(),a,.26,-.2)
add(fx,rush(.55),H1-.56,.5,.5); add(fx,snap(),H1,1.35); add(fx,boom(2.2,115),H1,1.35); add(fx,blow(.9,8),H1,.9); add(fx,crumble(1.0,24),H1+.15,.34); add(fx,ring_(2.0),H1+.12,.5)
for a in (27.15,27.9): add(fx,scrape(.28),a,.16)
# the hill
t=T(2.7); h=huey(2.7); add(fx,h*np.interp(t,[0,.6,2.0,2.7],[.3,.8,.6,.1])[:len(h)],28.7,.36,.4)
for a,g,p in ((33.75,1,-.5),(34.05,1,.5),(34.35,1.2,-.1),(34.65,1,.6),(34.9,1.2,-.6),(35.2,1.1,.1),(35.95,1.3,.5),(36.55,1.2,-.5),(37.1,1.4,.4)): add(fx,far(g),a,.62,p); add(fx,boom(1.6,75),a,.38,p); add(fx,crumble(.5,20),a+.12,.22,p)
for a in (38.3,38.75,39.25,39.6): add(fx,metal(rng.uniform(3200,4300),.35),a,.05,rng.uniform(-.3,.3))
for a in (40.05,41.35): add(fx,wood(.8,95),a+.75,.5,-.2); add(fx,scrape(.3),a+.1,.22,-.2)
for a in (40.85,42.1): add(fx,wood(.9,80),a,.5,.15)
for a in (40.6,41.9): add(fx,scrape(.3),a,.24,.5)
add(fx,whoosh(1.5),42.8,.30); add(fx,bp(boom(1.6,60),None,260),43.95,.5); add(fx,crumble(.6,20),44.0,.3)
# trying to break through
for a in np.arange(44.75,46.2,.13): add(fx,crack(.8),a+rng.uniform(0,.05),.20,rng.uniform(-.8,.8))
for a in (44.95,45.55): add(fx,far(1.2),a,.6,rng.uniform(-.6,.6)); add(fx,boom(1.4,75),a,.3)
for a in (46.35,46.62,46.89,47.16,47.43): add(fx,shot(1),a,.55,.1); add(fx,metal(2700,.18),a+.12,.04,.4)
for a,g in ((48.05,.8),(48.45,1.0)): add(fx,bp(boom(1.6,60),None,300),a,.7*g); add(fx,crumble(.6,24),a+.05,.4)
add(fx,rush(.80),H2-.81,.85); add(fx,snap(),H2,1.5); add(fx,boom(3.0,92),H2,1.6); add(fx,blow(1.3,5),H2,1.0); add(fx,crumble(1.4,30),H2+.25,.5); [add(fx,wood(1.2,q),H2+a,.6,p) for q,a,p in ((110,.32,-.3),(90,.55,.3),(130,.8,0))]
# after it
add(fx,ring_(3.4),H2+.5,.55)
for a in (51.7,52.6,53.2): add(fx,crumble(.6,10),a,.16,rng.uniform(-.4,.4))
add(fx,wood(.5,70),52.2,.25,-.3); add(fx,scrape(.35),53.95,.32)
# gate, letters, tower, desert
for a in np.arange(55.2,57.3,.61): add(fx,step(200,2000,.8),a,.28)
for a in (57.55,58.45,59.35): add(fx,paper(.24),a,.55,.2); add(fx,wood(.35,420),a+.36,.22,.3)
add(fx,whoosh(2.2),60.2,.22)
def bird(f): t=T(.2); return np.sin(2*np.pi*np.cumsum(f+500*np.sin(2*np.pi*20*t))/SR)*np.sin(np.pi*t/.2)*.10
for a in (55.5,56.4,71.9,73.1,73.9): add(fx,bird(rng.uniform(3100,3900)),a,.4,rng.uniform(-.5,.5))
for a in (66.7,67.1,67.5,68.2,68.6): add(fx,metal(1500,.10),a,.10,.2)
for c in (2.5,4.05,6.35,7.95,10.25,12.5,14.85,17.85,21.3,23.6,28.75,31.3,33.5,35.6,37.8,40.0,42.6,44.7,46.2,47.7,53.6,55.05,57.35,60.1,62.75,64.4,66.35,69.2,71.1): add(fx,whoosh(.38),c-.25,.13)
# score: low under the hill, out at the neck, at the 84 and at the hit; it opens up only at the end
pad(A['Dm'],0,3.9,.30,480); pad(A['Am'],4.0,6.3,.29,480); pad(A['F'],6.4,7.9,.28,850); pad(A['C'],7.95,10.2,.28,900); pad(A['G'],10.3,14.8,.30,1000); pad(A['Am'],14.9,17.8,.31,620)
pad(A['F'],17.9,21.2,.29,850); pad(A['C'],21.3,23.5,.28,800); pad(A['E'],23.6,25.8,.28,560); pad(A['Am'],28.2,31.2,.28,850); pad(A['F'],31.3,33.4,.33,1150); pad(A['Dm'],33.5,37.7,.32,560)
pad(A['Dm'],38.3,39.8,.15,420); pad(A['Am'],40.0,42.5,.28,700); pad(A['E'],42.6,44.6,.29,520); pad(A['Dm'],44.7,47.6,.32,560); pad(A['E'],47.7,49.5,.31,500)
pad(A['Dm'],52.0,53.5,.14,420); pad(A['F'],53.75,55.0,.24,800); pad(A['Am'],55.1,57.3,.27,850); pad(A['C'],57.4,60.0,.29,1000); pad(A['G'],60.1,62.7,.32,1200); pad(A['F'],62.8,66.3,.32,1150); pad(A['C'],66.4,69.1,.32,1200); pad(A['Dm'],69.25,71.0,.24,480); pad(A['F'],71.15,72.9,.34,1250); pad(A['C'],72.9,75,.38,1400)
for f,a,d in ((174.6,6.5,2.4),(196,10.4,2.6),(220,15.1,2.4),(174.6,18.1,2.8),(261.6,31.4,2.0),(146.8,38.4,1.4),(220,40.2,2.0),(174.6,53.9,1.2),(261.6,57.5,2.4),(293.7,60.2,2.4),(349.2,63,2.8),(329.6,66.5,2.4),(146.8,69.4,1.5),(349.2,71.3,1.6),(392,73.0,1.8)): add(mu,reed(f,d),a,.30)
SC={'Dm':(293.7,349.2,440),'E':(329.6,415.3,493.9),'F':(349.2,440,523.25),'C':(392,523.25,659.3),'G':(392,493.9,587.3),'Am':(329.6,440,523.25)}
for c,a,b,s_ in (('Dm',.15,3.8,.6),('Am',4.1,6.2,.7),('F',6.5,7.8,.5),('C',8.0,10.1,.55),('G',10.4,14.6,.5),('Am',15.0,17.7,.6),('F',18.0,21.1,.5),('C',21.4,23.4,.5),('E',23.7,25.6,.6),('Am',28.9,31.1,.55),('F',31.4,33.3,.45),('Dm',33.6,37.6,.34),('Am',40.1,42.4,.55),('E',42.7,44.5,.6),('Dm',44.8,47.5,.34),('E',47.8,49.0,.4),('F',53.9,54.9,.55),('Am',55.2,57.2,.6),('C',57.5,59.9,.45),('G',60.2,62.6,.3),('F',62.9,66.2,.5),('C',66.5,69.0,.45),('Dm',69.4,70.9,.7),('F',71.2,72.8,.45),('C',73.0,74.6,.45)):
    for i,a_ in enumerate(np.arange(a,b,s_)): add(mu,pluck(SC[c][i%3]*(2 if c in 'FCG' and i%4==3 else 1),2.4),a_,.32,rng.uniform(-.3,.3))
