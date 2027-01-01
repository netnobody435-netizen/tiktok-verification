"""Sound cues for Angelo Durante. Paper and glue at home, heavy tracks in dry grass, then rain. H1 = the tank fires, SH = one rifle shot, H3 = the shell."""
H1=34.28; SH=39.95; H3=50.85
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
lane(wind,Z((0,3.25,.10),(12.3,15.7,.08),(29.5,37.6,.12),(37.65,45.6,.09),(57.3,60.1,.07))); lane(cr,Z((1.25,3.2,.22),(37.65,41.3,.42),(43.05,45.5,.22))); lane(room,Z((3.25,5.5,.10),(7.65,10.4,.16),(15.75,19.1,.10),(20.45,23.4,.10),(54.1,57.2,.15),(60.15,64.4,.08),(67.35,75,.10))); lane(city,Z((5.5,7.6,.30),(64.5,67.3,.28))); lane(rumble,Z((0,3.2,.5),(29.5,34.2,.55),(47.3,50.7,.35))); lane(sea,Z((19.2,20.4,.20),(23.4,29.5,.55))); lane(rn,Z((45.6,50.75,.16),(50.9,54.05,.13)))
# the tanks, and then a table
q=tank(3.25); add(fx,q*np.interp(T(3.25)[:len(q)],[0,1.1,1.3,3.25],[.5,1.25,.75,1.0]),0,.55,.1); add(fx,metal(700,.4),.06,.10)
for a,p in ((1.5,-.5),(2.3,.5),(2.9,-.2)): add(fx,far(1),a,.35,p)
add(fx,paper(.3),3.45,.3,.2); add(fx,turn(.85),3.85,.35,.1); add(fx,wood(.5,120),4.72,.30,-.3); add(fx,paper(.2),5.0,.2)
# Brooklyn, the oath
for a in np.arange(5.6,7.6,.56): add(fx,step(),a,.28)
add(fx,horn(.35)*1.2,6.5,.10,.6); add(fx,bell_(1500,.9),7.0,.10,-.5)
for a in (7.95,8.05,8.14,8.22,8.3): add(fx,scrape(.18),a,.12,rng.uniform(-.5,.5))
add(fx,step(),8.45,.25)
# the camp stands up, the gun, the plane
for a,g in ((10.75,1),(10.85,.8),(10.95,.9),(11.05,1),(11.10,.7)): add(fx,turn(.35),a,.24*g,rng.uniform(-.4,.5)); add(fx,wood(.35,300),a+.33,.22*g,rng.uniform(-.4,.5))
for a in (11.45,11.75,12.05): add(fx,bp(step(),None,800),a,.25,.3)
for i in range(8): add(fx,shot(1),12.38+.15*i,.30,.05); add(fx,tink(4200,.14),12.46+.15*i,.05,.4)
pl=prop_(2.05); add(fx,pl*np.interp(T(2.05)[:len(pl)],[0,1.0,2.05],[.5,1,.8]),13.7,.36,-.1)
for i in range(10): add(fx,shot(.9),13.95+.16*i,.24,.1)
# glue, corners, pages
add(fx,paper(.35),15.85,.35,.3); add(fx,wood(.35,210),16.5,.25,.1); add(fx,scrape(.12),16.75,.16)
for a in (17.56,18.00,18.44): add(fx,turn(.6),a,.38); add(fx,wood(.3,140),a+.58,.18,-.4)
add(fx,horn(1.5),19.25,.34,-.3); 
for a in (19.5,20.0,20.3): add(fx,bird(rng.uniform(2300,2900)),a,.35,rng.uniform(-.5,.5))
add(fx,turn(.8),20.5,.38)
u=T(1.55); add(fx,(bp(rng.normal(size=len(u)),150,2600)*(u/1.55)**3)*.9,21.85,.42)
# the swell, the boats, the shore
for c in (23.4,25.6): q=engine_(2.1); add(fx,q,c,.20,.1)
for a,g in ((24.2,.7),(25.9,1),(26.7,1),(27.5,.7),(28.3,.6)): add(fx,bp(slosh(1.4),120,2600),a,.7*g,rng.uniform(-.4,.4)); add(fx,wood(.7,75),a,.35*g)
for a in np.arange(27.7,29.4,.33): add(fx,step(300,2600,.8),a,.13,.4)
# seventeen
q=tank(4.9,22); add(fx,q*np.interp(T(4.9)[:len(q)],[0,1.5,2.6,3.15,3.7,4.3,4.9],[.45,.75,.75,1.5,1.9,.55,.15]),29.45,.52,0); q=tank(4.3,27); add(fx,q*np.interp(T(4.3)[:len(q)],[0,2,4.3],[.4,.7,.1]),29.6,.34,.5)
add(fx,crumble(1.3,30),32.5,.35); add(fx,scrape(.9),32.9,.25); add(fx,metal(500,.6),33.3,.14,-.2)
add(fx,metal(900,.5),33.85,.20,.1); add(fx,scrape(.2),34.0,.2)
add(fx,snap(),H1,2.7); add(fx,boom(2.8,120),H1,1.9); add(fx,blow(1.2,5),H1,1.2); add(fx,crumble(1.0,20),H1+.2,.2); add(fx,ring_(2.6),H1+.25,.45)
for a in np.arange(34.95,37.6,.36): add(fx,step(160,1400,.8),a,.20,rng.uniform(-.4,.4)); add(fx,step(160,1400,.8),a+.13,.12,rng.uniform(-.6,.6))
# a week later: gravel, one rifle, quiet
for a in np.arange(37.8,39.3,.56): add(fx,step(300,3000,.9),a,.30)
for a in (39.45,39.9): add(fx,step(260,3200,1.2),a,.42)
add(fx,snap(),SH,1.5); add(fx,crack(1.3),SH,1.0); add(fx,far(1.2),SH+.16,.9,.4); add(fx,crumble(.5,22),SH+.05,.3); add(fx,scrape(.35),SH+.12,.3); add(fx,ring_(1.6),SH+.15,.15)
add(fx,blow(.3,9),41.4,.10); [add(fx,step(),a,.26) for a in np.arange(41.55,43.0,.58)]
for a in np.arange(43.2,45.5,.63): add(fx,step(260,2600,.9),a,.28*(45.9-a)/2.7+.08)
for a,p in ((43.5,.5),(44.05,-.4),(44.6,.3),(45.1,.5)): add(fx,bp(far(1),None,300),a,.45,p); add(fx,boom(1.8,55),a,.12,p)
# October
q=engine_(1.9); add(fx,q,45.55,.32,.2)
for a in np.arange(45.8,50.7,.46): add(fx,slosh(.9),a,.26,rng.uniform(-.3,.3))
for d_ in (.18,.42,.74,1.02,1.28,1.52): add(fx,bp(far(1),None,420),47.3+d_+.12,.55,rng.uniform(-.2,.6)); add(fx,boom(2.0,60),47.3+d_+.12,.22,.3)
add(fx,rush(1.05),H3-1.06,.95,.3); add(fx,snap(),H3,2.8); add(fx,boom(3.2,92),H3,2.0); add(fx,blow(1.4,4.5),H3,1.2); add(fx,crumble(1.5,30),H3+.3,.4); add(fx,ring_(3.4),H3+.35,.65)
for a,g in ((51.55,1),(51.78,.7),(52.0,.5),(52.2,.3)): add(fx,metal(1500,.3),a,.12*g)
for a in np.arange(52.75,54.0,.27): add(fx,scrape(.20),a,.16,.2)
# the ward, the desk, the yard
add(fx,wood(.5,160),54.3,.18,-.4); add(fx,scrape(.25),54.6,.10); add(fx,bird(3300),55.0,.25,.5)
for a in np.arange(55.58,57.2,.105): 
    if rng.random()<.85: add(fx,key(rng.uniform(.6,1)),a+rng.uniform(0,.03),.34,rng.uniform(-.1,.1))
add(fx,bell_(),56.55,.28,.1); add(fx,scrape(.25),56.62,.25)
q=engine_(2.9); add(fx,q,57.3,.20,-.5)
for a in (57.55,57.95,58.4,58.85,59.3,59.7): add(fx,metal(rng.uniform(1500,2400),.35),a,.13,rng.uniform(-.6,.6))
for a in np.arange(57.5,60.1,.6): add(fx,step(260,2600,.9),a,.22)
add(fx,metal(3100,.5),60.25,.14); add(fx,metal(3500,.5),61.45,.14); add(fx,metal(4200,.45),62.98,.20,.1); add(fx,wood(.3,320),62.98,.25)
for a in np.arange(64.7,67.3,.57): add(fx,step(),a,.28)
for a in (65.1,65.9,66.6): add(fx,bird(rng.uniform(2900,3900)),a,.4,rng.uniform(-.5,.5))
add(fx,bell_(1500,.9),66.2,.10,-.5); add(fx,wood(.4,150),67.5,.18); add(fx,paper(.3),70.5,.3); add(fx,scrape(.5),71.2,.08)
for a,g in ((72.8,1),(72.92,.8),(73.02,.9),(73.14,1),(73.26,.8),(73.38,1)): add(fx,turn(.4),a,.26*g,rng.uniform(-.4,.5)); add(fx,wood(.35,280),a+.4,.20*g,rng.uniform(-.4,.5))
for c in (1.25,3.25,5.5,7.65,10.45,12.3,13.7,15.75,19.2,23.4,25.6,27.4,29.5,37.65,39.3,41.4,43.05,45.6,47.3,49.2,54.1,57.3,60.15,61.35,64.5,67.35,70.35): add(fx,whoosh(.38),c-.25,.11)
# score: low and plucked under the tanks, warm and simple on paper, out after the shell, back with the street
for c,a,b,g,br in (('Dm',0,3.1,.34,520),('F',3.3,5.4,.28,950),('C',5.5,7.6,.31,1150),('F',7.65,10.4,.30,1050),('C',10.45,12.2,.34,1250),('G',12.3,15.7,.30,1050),('F',15.75,19.1,.30,1050),('Dm',19.2,21.6,.30,760),('Am',21.8,23.3,.28,700),('Dm',23.4,27.3,.32,700),('Am',27.4,29.4,.31,640),('Dm',29.5,32.0,.36,520),('E',32.1,34.1,.34,480),('Am',35.3,37.6,.22,480),('F',37.7,39.3,.27,800),('Am',41.4,43.0,.26,800),('Dm',43.05,45.5,.33,680),('Dm',45.6,47.2,.32,520),('E',47.3,50.6,.32,480),('Am',52.9,54.0,.15,420),('F',54.1,57.2,.28,950),('G',57.3,60.1,.30,1100),('F',60.15,64.4,.31,1050),('C',64.5,67.3,.37,1300),('Am',67.4,70.2,.29,850),('F',70.4,72.6,.30,950),('C',72.75,75,.42,1450)): pad(A[c],a,b,g,br)
for f,a,d in ((220,3.5,1.9),(261.6,5.7,2.0),(220,8.0,2.4),(261.6,10.7,1.6),(246.9,13.8,2.0),(220,16.0,3.0),(174.6,19.4,2.2),(146.8,24.0,3.0),(164.8,27.6,2.0),(164.8,41.6,1.6),(174.6,43.3,2.4),(174.6,54.3,2.6),(196,57.6,2.4),(220,60.5,3.4),(261.6,64.7,2.5),(220,67.6,2.5),(174.6,70.6,2.0),(261.6,72.9,2.0),(329.6,73.6,1.4)): add(mu,reed(f,d),a,.30)
SC={'Dm':(293.7,349.2,440),'E':(329.6,415.3,493.9),'F':(349.2,440,523.25),'C':(392,523.25,659.3),'G':(392,493.9,587.3),'Am':(329.6,440,523.25)}
for c,a,b,s_ in (('Dm',.1,3.1,.45),('F',3.4,5.3,.5),('C',5.6,7.5,.45),('F',7.75,10.3,.5),('C',10.6,12.2,.3),('G',12.4,15.6,.45),('F',15.9,19.0,.45),('Dm',19.3,21.5,.55),('Am',21.9,23.2,.4),('Dm',23.5,27.2,.5),('Am',27.5,29.3,.45),('Dm',29.6,32.0,.3),('E',32.2,33.8,.3),('F',37.9,39.2,.5),('Am',41.5,42.9,.5),('Dm',43.2,45.4,.55),('Dm',45.7,47.1,.45),('E',47.4,49.6,.4),('F',54.2,57.1,.5),('G',57.4,60.0,.4),('F',60.3,64.3,.45),('C',64.6,67.2,.38),('Am',67.6,70.1,.55),('F',70.5,72.5,.5),('C',72.8,74.6,.3)):
    for i,a_ in enumerate(np.arange(a,b,s_)): add(mu,pluck(SC[c][i%3]*(2 if c in 'FCG' and i%4==3 else 1),2.4),a_,.32,rng.uniform(-.3,.3))
