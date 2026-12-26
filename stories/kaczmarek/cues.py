"""Sound cues for Walter Kaczmarek. Gunfire far off in a wet city, boots in a corridor, then sun-dry green; quiet after each blow, and a cabin hum at the end. H1 = backblast, H2 = grenade, H3 = mortar."""
H1=25.40; H2=46.45; H3=58.62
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
wind=bp(rng.normal(size=N),180,900)*(1+.5*np.sin(2*np.pi*.21*tt)); room=bp(rng.normal(size=N),70,300); city=bp(rng.normal(size=N),90,600)*(1+.3*np.sin(2*np.pi*.17*tt)); rumble=bp(rng.normal(size=N),28,120)*(1+.7*np.sin(2*np.pi*.6*tt)); jeta=bp(rng.normal(size=N),60,520)+.25*bp(rng.normal(size=N),1200,3000); fire=bp(rng.normal(size=N),200,1400)*(.6+.4*np.sin(2*np.pi*5.3*tt)*np.sin(2*np.pi*1.7*tt))
cr=(np.sin(2*np.pi*4100*tt)*(np.sin(2*np.pi*17*tt)>0)*(np.sin(2*np.pi*.9*tt)>.1)+np.sin(2*np.pi*3350*tt)*(np.sin(2*np.pi*13*tt+1)>0)*(np.sin(2*np.pi*.7*tt+2)>0)*.8)*.10
def lane(x,p):
    global fx
    fx+=(x*env(p))[:,None]
Z=lambda *q:[(0,0)]+[r for a,b,g in q for r in ((a-.03,0),(a+.08,g),(b-.08,g),(b+.03,0))]+[(D,0)]
lane(wind,Z((0,2.4,.08),(2.45,6.5,.10),(13.15,20.1,.09),(20.1,23.3,.20),(26.75,29.1,.07),(35.2,38,.13),(48.05,50.7,.12),(50.75,58.3,.10),(59.65,62.1,.05)))
lane(rumble,Z((0,6.5,.4),(13.2,25.3,.42),(29.2,35.1,.28),(43.2,46.4,.3))); lane(room,Z((6.5,9.5,.12),(30.5,35.1,.14),(38.1,46.4,.13),(62.15,64.5,.16))); lane(city,Z((9.5,13.1,.16),(68.15,69.8,.14))); lane(cr,Z((38.1,43.1,.30),(52.4,58.2,.5))); lane(fire,Z((38.1,43.15,.20))); lane(jeta,Z((64.5,65.95,.30),(71.55,75,.20)))
# the straws, the gate, the windows
for a in (.5,.62): add(fx,scrape(.16),a,.14,.2)
add(fx,scrape(.4),.98,.32,.1); add(fx,tink(2300,.12),1.42,.10,.1)
for a in np.arange(4.35,6.3,.17): add(fx,crack(.8),a+rng.uniform(0,.08),.10,rng.uniform(-.8,.8))
for a,p in ((2.6,-.5),(3.5,.5),(4.6,-.3),(5.6,.4)): add(fx,far(1),a,.45,p); add(fx,boom(1.4,70),a,.16,p)
# shop, street
for a in np.arange(6.6,9.4,.60): add(fx,scrape(.34),a,.17,.1)
add(fx,metal(1900,.2),8.3,.05,.3)
for a in np.arange(10.95,12.4,.43): add(fx,step(300,2600,.9),a,.32,.1)
for a in (9.9,10.6,12.8): add(fx,bird(rng.uniform(3100,3900)),a,.4,rng.uniform(-.5,.5))
add(fx,wood(.8,190),12.75,.4,.2)
# Hue
for a,p in ((13.5,-.5),(14.6,.4),(15.5,-.2),(16.9,.6),(17.9,-.6),(18.8,.1),(21.0,.5),(22.4,-.5)): add(fx,far(1),a,.42,p); add(fx,boom(1.6,65),a,.22,p)
t=T(3.2); h=huey(3.2); add(fx,h*np.interp(t,[0,1.4,3.2],[.1,.55,.05])[:len(h)],13.2,.26,-.4)
for a in np.arange(16.6,18.2,.45): add(fx,step(120,1500,.8),a,.16,.2)
for a in np.arange(20.2,23.2,.36): add(fx,blow(.16,24),a,.10,.35)
# the big gun: load, a breath, and the wrong end of it
add(fx,metal(1300,.5),23.55,.12,.2); add(fx,scrape(.45),23.75,.28,.2); add(fx,metal(900,.6),24.35,.20,.2)
for a in (24.72,25.05): add(fx,step(),a,.26,-.2)
add(fx,snap(),H1,2.6); add(fx,boom(2.6,120),H1,1.7); add(fx,blow(1.4,4.5),H1,1.3); add(fx,crumble(.9,22),H1+.12,.2); add(fx,wood(.9,80),H1+.55,.35,-.4); add(fx,ring_(3.0),H1+.15,.75)
for a in (26.85,27.08,27.29,27.48,27.65): add(fx,metal(1250,.16),a,.07*(28.2-a),.1)
add(fx,scrape(.3),28.25,.22); add(fx,scrape(.25),28.7,.18)
for a in np.arange(29.2,30.5,.476): add(fx,step(),a,.30,0); add(fx,step(),a+.21,.18,.5)
for a in np.arange(30.6,33.1,.323): add(fx,step(260,3000,1.1),a,.34,rng.uniform(-.15,.15))
for a in (31.2,32.1,32.9): add(fx,paper(.2),a,.3,.3)
for a,p in ((30.95,-.6),(31.85,.6),(32.7,-.6)): add(fx,bp(shot(1),None,900),a,.35,p)
for a in (33.35,33.85): add(fx,step(260,3000,.9),a,.22,-.2)
# rope and pulley
for a in np.arange(35.3,37.9,.33): add(fx,scrape(.24),a,.20,.1); add(fx,metal(2100,.10),a+.12,.045,.2)
for a in np.arange(36.6,38.0,.34): add(fx,blow(.18,22),a,.14,.3)
# canteen, beer, cola, rice
for a in (38.3,38.5,38.7): add(fx,scrape(.10),a,.10)
add(fx,tink(1500,.2),39.2,.10); add(fx,tink(3900,.12),40.0,.12,-.3); add(fx,pourl(1.6),40.35,.34,-.2); add(fx,tink(2900,.12),41.35,.10,.3); add(fx,pourl(1.35),41.95,.34,.2)
# the grenade: it comes in, it bounces, it rolls
add(fx,rush(.4),43.6,.14); 
for a,g in ((44.06,1),(44.38,.75),(44.62,.55),(44.82,.4)): add(fx,metal(1700,.22),a,.30*g,.05); add(fx,wood(.7,240),a,.4*g)
r_=scrape(1.15); add(fx,r_*np.linspace(1,.15,len(r_)),44.9,.26,-.1)
add(fx,snap(),H2,2.6); add(fx,boom(2.4,125),H2,1.6); add(fx,blow(.9,8),H2,1.1); add(fx,crumble(1.0,26),H2+.15,.35); add(fx,ring_(2.6),H2+.2,.5)
# back to the green
t=T(1.8); h=huey(1.8,12.2); add(fx,h*np.interp(t,[0,.3,1.8],[.7,.9,.15])[:len(h)],50.7,.40,-.3)
for a in np.arange(50.9,54.1,.50): add(fx,step(700,4200,.7),a,.24,.1)
for a in (54.2,54.42,54.62,54.85): add(fx,blow(.22,16),a,.20,rng.uniform(-.5,.6))
add(fx,metal(2700,.18),55.45,.16,-.3); add(fx,metal(2300,.18),55.75,.14,.4)
# a pop far away, and then it falls
add(fx,tubeshot(),56.72,.75,.5)
add(fx,rush(1.35),H3-1.36,.75); add(fx,snap(),H3,2.7); add(fx,boom(3.0,92),H3,1.8); add(fx,blow(1.3,5),H3,1.1); add(fx,crumble(1.2,26),H3+.25,.35); add(fx,ring_(3.0),H3+.4,.5)
# film, lamp, engines
add(fx,paper(.3),59.75,.4,.2); add(fx,tink(1200,.12),60.55,.12)
for a in (61.17,61.38,61.60,61.72): add(fx,tink(1500,.10),a,.07)
for a in (62.5,63.3,64.1): add(fx,metal(3600,.22),a,.07,rng.uniform(-.3,.3))
for a in np.arange(62.2,64.4,.92): add(fx,chime(880)*.5,a,.10,.2)
for a,g in ((66.2,1),(67.0,.9),(67.4,.9)): add(fx,metal(3100,.35),a,.13*g,.1)
add(fx,paper(.25),69.15,.4,.2); add(fx,chime(659.3),68.25,.14); add(fx,chime(523.3),68.55,.14)
for a in np.arange(69.9,71.5,.476): add(fx,step(),a,.30,0); add(fx,step(),a+.21,.16,.5)
add(fx,scrape(.6),71.75,.14); add(fx,chime(587.3),73.3,.16); add(fx,chime(440),73.7,.14)
for c in (2.45,4.3,6.5,9.5,13.15,16.5,18.35,20.1,23.35,24.7,29.15,30.55,33.15,35.2,36.55,38.05,39.95,43.2,44.85,48.05,50.75,52.4,54.15,55.6,56.8,62.15,64.5,65.95,68.15,69.85,71.55): add(fx,whoosh(.38),c-.25,.12)
# score: plucked and low through the city, out at each blow; warm when the seat turns up
for c,a,b,g,br in (('Dm',0,2.4,.30,480),('Am',2.5,6.3,.30,520),('F',6.5,9.4,.28,950),('C',9.5,13.0,.28,1000),('Dm',13.2,16.4,.31,560),('Am',16.5,20.0,.31,560),('F',20.1,23.2,.32,1000),('E',23.4,25.2,.30,560),('Am',28.2,30.5,.29,700),('Dm',30.6,33.1,.32,620),('F',33.2,35.1,.30,900),('C',35.2,38.0,.34,1200),('G',38.1,43.0,.27,950),('E',43.2,46.2,.30,480),('Dm',47.4,50.6,.24,520),('F',50.8,52.3,.29,1000),('Am',52.4,55.5,.30,560),('E',55.6,58.2,.32,520),('Dm',60.4,62.1,.18,460),('F',62.2,64.4,.29,850),('C',64.5,68.1,.33,1200),('G',68.2,69.8,.32,1100),('Dm',69.9,71.4,.28,560),('F',71.5,73.0,.34,1250),('C',73.0,75,.38,1400)): pad(A[c],a,b,g,br)
for f,a,d in ((174.6,6.7,2.4),(196,9.8,2.6),(220,20.4,2.4),(261.6,35.4,2.4),(196,38.6,2.2),(220,41.0,2.0),(146.8,48.2,2.2),(174.6,62.6,1.6),(261.6,64.7,2.8),(329.6,66.6,1.6),(293.7,68.3,1.5),(349.2,71.7,1.6),(392,73.1,1.8)): add(mu,reed(f,d),a,.30)
SC={'Dm':(293.7,349.2,440),'E':(329.6,415.3,493.9),'F':(349.2,440,523.25),'C':(392,523.25,659.3),'G':(392,493.9,587.3),'Am':(329.6,440,523.25)}
for c,a,b,s_ in (('Dm',.15,2.3,.55),('Am',2.6,6.2,.45),('F',6.7,9.3,.55),('C',9.7,13.0,.5),('Dm',13.3,16.3,.6),('Am',16.7,19.9,.45),('F',20.3,23.1,.45),('E',23.5,24.8,.4),('Am',28.4,30.4,.5),('Dm',30.7,33.0,.323),('F',33.3,35.0,.45),('C',35.3,37.9,.4),('G',38.3,42.9,.5),('E',43.4,45.4,.5),('Dm',48.2,50.5,.8),('F',50.9,52.2,.45),('Am',52.6,55.4,.5),('E',55.7,56.6,.4),('F',62.4,64.3,.55),('C',64.6,68.0,.4),('G',68.3,69.7,.4),('Dm',70.0,71.3,.5),('F',71.7,72.9,.4),('C',73.1,74.6,.4)):
    for i,a_ in enumerate(np.arange(a,b,s_)): add(mu,pluck(SC[c][i%3]*(2 if c in 'FCG' and i%4==3 else 1),2.4),a_,.32,rng.uniform(-.3,.3))
