"""Sound cues for Curtis Patton. The night is full of insects, until a machine gun clicks and everything holds its breath. H1 = rocket, H2 = the gear left behind."""
H1=24.5; H2=51.45; CLICK=42.45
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
wind=bp(rng.normal(size=N),180,900)*(1+.5*np.sin(2*np.pi*.21*tt)); rain_=bp(rng.normal(size=N),1200,7000); lake=bp(rng.normal(size=N),150,900)*(1+.7*np.sin(2*np.pi*.33*tt)); room=bp(rng.normal(size=N),70,300)
cr=(np.sin(2*np.pi*4100*tt)*(np.sin(2*np.pi*17*tt)>0)*(np.sin(2*np.pi*.9*tt)>.1)+np.sin(2*np.pi*3350*tt)*(np.sin(2*np.pi*13*tt+1)>0)*(np.sin(2*np.pi*.7*tt+2)>0)*.8)*.10
frog=np.sin(2*np.pi*(310+40*np.sin(2*np.pi*27*tt))*tt)*(np.sin(2*np.pi*27*tt)>0)*(np.sin(2*np.pi*.43*tt)>.72)*.10
def lane(x,p):
    global fx
    fx+=(x*env(p))[:,None]
Z=lambda *q:[(0,0)]+[r for a,b,g in q for r in ((a-.03,0),(a+.08,g),(b-.08,g),(b+.03,0))]+[(D,0)]
lane(cr+frog,Z((.05,6.95,.75),(33.1,42.43,.75),(46.6,51.40,.65),(70.25,72.2,.55)))
lane(wind,Z((7.0,10.6,.08),(25.0,27.3,.17),(29.95,33.05,.10),(42.5,46.5,.05),(52.4,56.1,.09),(56.2,57.8,.05),(70.25,72.2,.07)))
lane(rain_,Z((17.5,19.4,.10))); lane(lake,Z((66.7,70.15,.13),(72.3,74.95,.06))); lane(room,Z((57.85,66.6,.12)))
# the walk: slow feet in water
for i,a in enumerate((.25,.85,1.45,2.0,2.55)): add(fx,slosh(.7),a,.34,(-.3,.3)[i%2])
add(fx,slosh(1.1),4.05,.55); add(fx,metal(2300,.12),3.35,.05)
for a in np.arange(5.0,6.9,.62): add(fx,slosh(.6),a,.20,.3)
# day: a bank, helicopters, the field
for a in np.arange(8.95,10.6,.53): add(fx,step(120,1200,.9),a,.36,rng.uniform(-.3,.3))
h=huey(2.8); t=T(2.8); add(fx,h*np.interp(t,[0,.5,2.0,2.8],[.7,1,.45,.15])[:len(h)],10.5,.50,.1)
for a in np.arange(13.25,15.8,.42): add(fx,step(150,1400,.8),a,.24,rng.uniform(-.4,.4))
for a in np.arange(15.9,17.5,.18): add(fx,step(),a,.34,rng.uniform(-.3,.3))
for a in (15.95,16.07,16.19,16.5,16.62,16.9,17.02,17.14,17.3): add(fx,crack(),a,.34,rng.uniform(-.6,.6)); add(fx,far(.6),a+.05,.26)
for a in np.arange(19.45,20.6,.19): add(fx,step(),a,.34,rng.uniform(-.3,.3))
for a in (19.5,19.62,19.95,20.07,20.65,20.75,20.85,21.05,21.12,21.3,21.42,21.6,21.68): add(fx,crack(.8),a,.24,rng.uniform(-.7,.7)); add(fx,far(.8),a+.04,.34)
# the rockets
for a,p in ((22.0,-.5),(22.45,.4),(22.75,0)): add(fx,rush(1.3),a,.26,p)
add(fx,far(1.3),23.45,.6,-.5); add(fx,rush(.78),H1-.80,.85)
add(fx,snap(),H1,1.4); add(fx,boom(2.4,110),H1,1.45); add(fx,blow(1.0,7),H1,1.0); add(fx,crumble(1.1,20),H1+.2,.35)
# nothing but wind. Then the helicopter
t=T(3.2); add(fx,huey(3.2)*np.interp(t,[0,.4,1.6,3.2],[.5,.85,.6,.05]),27.25,.42,.2)
for a in (30.05,30.85,31.35): add(fx,scrape(.32),a,.40,rng.uniform(-.2,.2)); add(fx,crumble(.3,24),a+.3,.22)
add(fx,wood(.6,190),32.15,.32); add(fx,scrape(.2),32.18,.2)
# tape
for a in (35.0,35.55,36.05): add(fx,scrape(.36),a,.26); add(fx,paper(.25),a+.05,.45)
add(fx,metal(1900,.15),36.75,.06)
for a in np.arange(37.95,42.0,.58): add(fx,slosh(.6),a,.24,rng.uniform(-.4,.4))
# the click. The insects stop with it
add(fx,metal(1350,.25),CLICK,.95); add(fx,wood(1.4,420),CLICK,.75); add(fx,metal(1750,.22),CLICK+.17,.9); add(fx,wood(1.2,520),CLICK+.17,.6)
for a in (42.95,43.35,43.95,44.35): t=T(.3); add(fx,np.sin(2*np.pi*52*t)*np.exp(-t*16)*.9,a,.5)
for a in (44.6,45.0,45.4,45.8): add(fx,scrape(.26),a,.13,-.2)
for a in (45.35,45.95): add(fx,slosh(.5),a,.16,.3)
for a in (46.3,): add(fx,wood(.6,700),a,.25)
for a in np.arange(47.75,49.3,.56): add(fx,slosh(.6),a,.24,rng.uniform(-.4,.4))
for a in (49.42,49.84,50.26): add(fx,tick(1900),a,.10)
add(fx,snap(),H2,1.3); add(fx,boom(3.0,88),H2,1.5); add(fx,blow(1.3,5),H2,.85); add(fx,far(1.4),H2+.24,.7,-.4); add(fx,far(1.1),H2+.62,.5,-.3)
# the hill, the sand, Virginia
for a in np.arange(52.5,54.8,.66): add(fx,step(200,1800,.8),a,.26,rng.uniform(-.3,.3))
for a in (53.0,53.9,56.4,57.1,67.0,68.0,69.3,73.0,74.2): add(fx,bird(rng.uniform(3100,3900)),a,.42,rng.uniform(-.5,.5))
add(fx,scrape(.3),55.2,.2)
# cardboard
add(fx,scrape(.5),58.55,.42); add(fx,wood(.9,110),59.25,.5); add(fx,paper(.3),59.3,.4)
for a in (60.05,60.35,60.65,60.94): add(fx,whoosh(.28),a,.10)
for a in (62.1,63.3): add(fx,step(),a,.28)
add(fx,scrape(.4),63.0,.26); add(fx,scrape(.5),64.62,.36); add(fx,paper(.3),64.95,.4); add(fx,paper(.3),69.15,.25)
for c in (1.75,3.05,4.75,7.0,8.9,10.6,13.2,15.85,17.5,19.4,20.6,21.8,27.3,29.95,31.6,33.1,34.9,36.5,37.85,46.1,47.7,49.35,52.35,54.8,56.2,57.85,61.8,64.45,66.7,68.3,70.2,72.25): add(fx,whoosh(.38),c-.25,.13)
# score: low strings under the night, out at his death and at the click
pad(A['Dm'],0,3.0,.30,480); pad(A['Am'],3.0,6.9,.29,480); pad(A['F'],7.0,10.5,.29,900); pad(A['C'],10.6,13.1,.30,1000); pad(A['G'],13.2,15.8,.29,950)
pad(A['Dm'],15.85,19.3,.33,700); pad(A['E'],19.4,21.7,.32,650); pad(A['Dm'],21.8,24.4,.30,520)
pad(A['Dm'],27.6,29.9,.17,480); pad(A['F'],29.95,33.0,.24,620); pad(A['E'],33.1,34.8,.28,520); pad(A['Dm'],34.9,37.8,.28,520); pad(A['Am'],37.85,40.9,.30,520); pad(A['E'],40.95,42.35,.27,420)
pad(A['Am'],46.2,49.3,.27,560); pad(A['E'],49.35,51.3,.30,560); pad(A['F'],52.4,54.8,.32,1150); pad(A['C'],54.85,57.8,.30,1000); pad(A['Am'],57.85,59.9,.24,560); pad(A['Dm'],60.0,61.7,.25,600)
pad(A['F'],61.8,64.4,.28,950); pad(A['G'],64.45,66.6,.32,1200); pad(A['C'],66.7,70.1,.34,1250); pad(A['Dm'],70.25,72.1,.24,460); pad(A['F'],72.25,73.6,.34,1200); pad(A['C'],73.6,75,.38,1350)
for f,a,d in ((174.6,7.1,3),(196,10.7,2.2),(246.9,13.3,2.3),(146.8,27.8,2),(174.6,30.0,2.8),(220,38.0,2.6),(261.6,52.5,2.2),(329.6,55,2.6),(220,58,1.8),(349.2,64.6,1.9),(392,66.8,3),(146.8,70.4,1.6),(349.2,72.3,1.3),(392,73.6,1.4)): add(mu,reed(f,d),a,.30)
SC={'Dm':(293.7,349.2,440),'E':(329.6,415.3,493.9),'F':(349.2,440,523.25),'C':(392,523.25,659.3),'G':(392,493.9,587.3),'Am':(329.6,440,523.25)}
for c,a,b,s_ in (('Dm',.15,2.9,.7),('Am',3.1,6.8,.8),('F',7.1,10.4,.6),('C',10.7,13.0,.5),('G',13.3,15.7,.5),('Dm',15.9,19.2,.34),('E',19.45,21.6,.34),('Dm',21.9,24.1,.45),('F',30.1,32.9,.95),('E',33.2,34.7,.6),('Dm',35.0,37.7,.6),('Am',38.0,40.8,.6),('E',41.0,42.1,.5),('Am',46.4,49.2,.6),('E',49.4,51.2,.42),('F',52.6,54.7,.5),('C',55.0,57.7,.55),('Am',58.0,59.7,.8),('Dm',60.05,61.6,.3),('F',61.9,64.3,.5),('G',64.6,66.5,.45),('C',66.8,70.0,.5),('Dm',70.5,71.9,.7),('F',72.35,73.5,.4),('C',73.7,74.7,.45)):
    for i,a_ in enumerate(np.arange(a,b,s_)): add(mu,pluck(SC[c][i%3]*(2 if c in 'FCG' and i%4==3 else 1),2.4),a_,.32,rng.uniform(-.3,.3))
