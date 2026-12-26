"""Sound cues for Loren Anderson: a stone room that rings. H1 = shell into the altar, H2 = grenade (HIT1, HIT2 in story.py). At the camp there is only wind."""
H1=31.15; H2=33.55
def step(lo=120,hi=1100,g=.8): t=T(.12); return bp(rng.normal(size=len(t)),lo,hi)*np.exp(-t*38)*g
def wood(g=1,f=170): t=T(.2); return (np.sin(2*np.pi*f*t)*np.exp(-t*30)+bp(rng.normal(size=len(t)),200,2200)*np.exp(-t*55)*.9)*g
def scrape(d): t=T(d); return bp(rng.normal(size=len(t)),160,1700)*(.55+.45*np.sin(2*np.pi*31*t))*np.sin(np.pi*np.minimum(1,t/d))**.6*.7
def metal(f=2600,d=.5): t=T(d); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(9+6*k))*g for k,g in ((1,.5),(1.47,.4),(2.33,.3),(3.61,.2)))+bp(rng.normal(size=len(t)),3000,12000)*np.exp(-t*120)*.8
def far(g=1): t=T(.7); return (bp(rng.normal(size=len(t)),50,420)*np.exp(-t*9)*2.0+bp(rng.normal(size=len(t)),400,2400)*np.exp(-t*34)*.6)*g
def crack(g=1): t=T(.16); return (bp(rng.normal(size=len(t)),1400,9000)*np.exp(-t*70)*1.5+bp(rng.normal(size=len(t)),200,1200)*np.exp(-t*34)*.6)*g
def blow(d=.9,k=9): t=T(d); return bp(rng.normal(size=len(t)),200,8000)*np.exp(-t*k)*1.4
def snap(): t=T(.2); return bp(rng.normal(size=len(t)),300,9000)*np.exp(-t*45)*1.8
def rush(d): t=T(d); f=900-420*(t/d); return (np.sin(2*np.pi*np.cumsum(f)/SR)*.22+bp(rng.normal(size=len(t)),350,3800)*.8)*(t/d)**2.4
def crumble(d=1.2,g=14):
    x=np.zeros(int((d+.2)*SR))
    for a in np.sort(rng.uniform(0,1,int(d*g))**1.6*d): t=T(.07); q=(bp(rng.normal(size=len(t)),700,5200)*np.exp(-t*70))*rng.uniform(.2,.9); i=int(a*SR); x[i:i+len(q)]+=q
    return x
def paper(d=.22): t=T(d); return bp(rng.normal(size=len(t)),1800,8000)*np.sin(np.pi*np.minimum(1,t/d))**2*.35
def bell(f,d=3): t=T(d); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(.9+.8*k))*g for k,g in ((.5,.4),(1,.7),(1.19,.35),(1.56,.25),(2,.35),(2.74,.15)))*.4
def reed(f,d,g=.25): t=T(d); v=1+.004*np.sin(2*np.pi*4.6*t); return sum(np.sin(2*np.pi*f*k*t*v)*a for k,a in ((1,.6),(2,.34),(3,.22),(4,.10),(5,.08)))*g*np.minimum(1,np.minimum(t/.12,(d-t)/.35)).clip(0)
def bird(f): t=T(.2); return np.sin(2*np.pi*np.cumsum(f+500*np.sin(2*np.pi*20*t))/SR)*np.sin(np.pi*t/.2)*.10
wind=bp(rng.normal(size=N),180,900)*(1+.5*np.sin(2*np.pi*.21*tt)); room=bp(rng.normal(size=N),70,300); sea_=bp(rng.normal(size=N),120,900)*(1+.7*np.sin(2*np.pi*.17*tt+1)); eng=bp(np.sign(np.sin(2*np.pi*46*tt)+.5*np.sin(2*np.pi*23*tt)),40,500); cr=np.sin(2*np.pi*4100*tt)*(np.sin(2*np.pi*17*tt)>0)*(np.sin(2*np.pi*.9*tt)>.1)*.08
def lane(x,p):
    global fx
    fx+=(x*env(p))[:,None]
Z=lambda *q:[(0,0)]+[r for a,b,g in q for r in ((a-.03,0),(a+.08,g),(b-.08,g),(b+.03,0))]+[(D,0)]
lane(room,Z((.1,5.6,.16),(22.65,28.15,.14),(29.8,38.7,.15),(69.5,71.5,.14)))
lane(wind,Z((5.7,7.8,.05),(13.7,20.4,.08),(41.55,44.0,.10),(44.1,55.0,.15),(58.15,61.1,.06)))
lane(sea_,Z((10.2,12.05,.13),(63.35,64.9,.09)))
lane(eng,Z((12.15,13.6,.22),(47.95,50.85,.07)))
lane(cr,Z((13.7,18.8,.10)))
# under the bench
for a in (.55,.68,1.25,1.70,2.20,2.34,2.48,2.87,3.01,3.27): add(fx,far(.9),a,.55,rng.uniform(-.4,.4))
for a in (.9,1.8): t=T(.7); add(fx,bp(rng.normal(size=len(t)),300,1400)*np.sin(np.pi*t/.7)**2*.4,a,.5)
add(fx,snap(),3.97,.9); add(fx,boom(1.2,110),3.97,.55); add(fx,blow(.5,12),3.97,.40); add(fx,crumble(.9,18),4.05,.30); add(fx,rush(1.45),4.15,.85)
# Ohio, the ship, the road
for i,a in enumerate(np.arange(5.75,7.8,.63)): add(fx,step(),a,.4)
for a in (6.2,7.1,8.4): add(fx,bird(3400),a,.5,.4)
t=T(1.5); add(fx,sum(np.sin(2*np.pi*f*t) for f in (87,110,131))*np.minimum(1,np.minimum(t/.1,(1.5-t)/.3)).clip(0)*.16,10.3,.8)
for a in np.arange(12.15,13.6,.32): add(fx,step(150,1600,.9),a,.40,rng.uniform(-.4,.4))
# the patrol
for a in np.arange(13.8,18.8,.37): add(fx,step(90,800,.8),a,.34,rng.uniform(-.3,.3))
for a in (19.03,19.16,19.29,19.21,19.75,19.88,20.01,19.95,20.15): add(fx,crack(),a,.50,rng.uniform(-.5,.5)); add(fx,far(.7),a+.03,.35)
for a in np.arange(20.5,22.55,.17): add(fx,step(),a,.42,rng.uniform(-.3,.3))
for a in (20.55,20.75,20.95,21.25,21.35,21.75,22.05,22.15,22.35): add(fx,crack(.8),a,.34,rng.uniform(-.6,.6))
add(fx,scrape(.75),22.62,.8); add(fx,wood(1.3,120),23.35,.9); add(fx,scrape(.95),23.0,.55); add(fx,wood(1.2,140),23.98,.8)
for a in (22.72,22.84,23.2,23.32,24.4,24.6,25.3): add(fx,far(.7),a,.38)
for a in (24.25,24.6,24.95,25.3): add(fx,scrape(.3),a,.30,rng.uniform(-.3,.3))
add(fx,metal(1700,.2),26.5,.12); add(fx,wood(.8),26.9,.3)
# the gun, the shell, the altar
add(fx,snap(),28.62,.8); add(fx,boom(1.0,120),28.62,.6); add(fx,rush(.62),28.64,.7); add(fx,blow(.5,12),29.24,.45); add(fx,crumble(.5,18),29.3,.3)
add(fx,rush(1.30),H1-1.32,.75)
add(fx,snap(),H1,1.4); add(fx,boom(2.4,115),H1,1.45); add(fx,blow(1.0,7),H1,1.0); add(fx,crumble(1.6,20),H1+.25,.35); add(fx,metal(900,.5),H1+.45,.22,.4)
for u in (32.35,32.62,32.85,33.05): add(fx,wood(.8,320),u,.45); add(fx,metal(1500,.12),u,.14)
add(fx,snap(),H2,1.4); add(fx,boom(1.8,140),H2,1.25); add(fx,blow(.8,9),H2,.9); add(fx,crumble(1.3,18),H2+.2,.35)
for a in (34.25,34.49,34.67,35.0,35.25): add(fx,metal(rng.uniform(1900,2700),.3),a,.36,rng.uniform(-.3,.3))
t=T(3.4); add(fx,np.sin(2*np.pi*3150*t)*np.exp(-t*1.1)*.05,34.4,.8)
add(fx,metal(3100,.25),35.80,.30); add(fx,metal(3900,.2),35.95,.18); add(fx,crumble(1.2,6),36.1,.16)
t=T(1.0); add(fx,bp(rng.normal(size=len(t)),300,1500)*np.sin(np.pi*t)**2*.6,37.5,.55)
# tent, river road, wood
add(fx,paper(.3),39.0,.5); add(fx,step(),39.6,.3)
for a in np.arange(40.05,43.95,.36): add(fx,step(150,1500,.9),a,.34,rng.uniform(-.4,.4))
# the camp: wind, then feet that stop
for a in np.arange(48.0,50.8,.41): add(fx,step(90,700,.8),a,.20,rng.uniform(-.4,.4))
for a in (51.0,51.45,51.9,52.35): add(fx,step(),a,.36)
t=T(1.4); add(fx,np.sin(2*np.pi*np.cumsum(150*(1+.10*np.sin(2*np.pi*1.4*t)))/SR)*(np.abs(np.sin(2*np.pi*15*t))**3)*np.sin(np.pi*t/1.4)*.35,45.9,.22,-.4)
# paper, and the way out
for a in (55.35,56.35,57.35): add(fx,wood(1.0,130),a,.42); add(fx,paper(.3),a+.35,.7)
for a in np.arange(58.2,61.1,.63): add(fx,step(400,3600,.8),a,.42)
for a in np.arange(61.3,63.2,.75): add(fx,step(),a,.28)
for a in (61.6,62.5,63.9,65.3,67.3,68.2,69.0,72.2,73.4,74.1): add(fx,bird(rng.uniform(3200,3900)),a,.45,rng.uniform(-.5,.5))
for a in (65.0,71.62,73.3): add(fx,bell(392 if a<70 else 349.2,3.4),a,.40)
for a in np.arange(71.75,74.8,.56): add(fx,step(150,1400,.9),a,.40)
for c in (2.12,5.65,7.9,10.15,12.1,13.65,16.9,18.85,20.45,22.6,24.1,26.25,28.2,29.75,38.75,40.0,41.5,44.05,47.9,50.9,55.0,58.1,61.2,63.3,64.95,66.85,69.45,71.55): add(fx,whoosh(.38),c-.25,.15)
# score: a small organ. Out from the shell to the lifted head, nearly out at the camp
pad(A['Dm'],0,3.5,.28,520); pad(A['F'],5.7,7.9,.30,1100); pad(A['C'],7.95,10.1,.30,1050); pad(A['G'],10.2,12.0,.31,1100); pad(A['Am'],12.1,13.6,.30,900); pad(A['Dm'],13.7,16.8,.28,560); pad(A['E'],16.9,18.8,.28,600)
pad(A['Dm'],19.0,22.5,.33,620); pad(A['E'],22.6,26.2,.32,620); pad(A['Dm'],26.25,28.5,.30,480)
pad(A['Dm'],37.5,38.6,.16,480); pad(A['F'],38.8,41.4,.28,900); pad(A['E'],41.5,43.9,.25,520); pad(A['Dm'],44.1,46.5,.10,340); pad(A['Dm'],50.9,54.8,.12,360)
pad(A['Am'],55.1,58.0,.28,850); pad(A['F'],58.1,61.1,.32,1100); pad(A['C'],61.2,63.2,.33,1200); pad(A['G'],63.3,64.9,.34,1250); pad(A['C'],65.0,66.8,.34,1250); pad(A['F'],66.9,69.3,.31,1000); pad(A['Dm'],69.45,71.4,.24,500); pad(A['F'],71.55,73.2,.34,1200); pad(A['C'],73.2,75,.38,1350)
for f,a,d in ((146.8,.1,3),(174.6,5.8,2),(196,8.0,2),(246.9,10.3,1.7),(146.8,13.8,2.8),(164.8,17,1.7),(174.6,38.9,2.3),(164.8,41.6,2.2),(220,55.2,2.7),(261.6,58.2,2.7),(329.6,61.3,1.8),(392,63.4,1.5),(329.6,65.1,1.7),(261.6,67,2.2),(146.8,69.5,1.8),(349.2,71.6,1.6),(392,73.2,1.7)): add(mu,reed(f,d),a,.34)
SC={'Dm':(293.7,349.2,440),'E':(329.6,415.3,493.9),'F':(349.2,440,523.25),'C':(392,523.25,659.3),'G':(392,493.9,587.3),'Am':(329.6,440,523.25)}
for c,a,b,s_ in (('Dm',.15,3.4,.8),('F',5.8,7.8,.5),('C',8.0,10.0,.5),('G',10.2,12.0,.5),('Am',12.2,13.5,.5),('Dm',13.8,16.7,.75),('E',17.0,18.7,.6),('Dm',19.0,22.4,.36),('E',22.7,26.0,.42),('Dm',26.3,28.4,.7),('F',38.9,41.3,.6),('E',41.6,43.8,.75),('Am',55.2,57.9,.55),('F',58.2,61.0,.5),('C',61.3,63.1,.45),('G',63.4,64.8,.45),('C',65.1,66.7,.45),('F',67.0,69.2,.6),('Dm',69.6,71.3,.8),('F',71.7,73.1,.5),('C',73.3,74.6,.5)):
    for i,a_ in enumerate(np.arange(a,b,s_)): add(mu,pluck(SC[c][i%3]*(2 if c in 'FCG' and i%4==3 else 1),2.4),a_,.34,rng.uniform(-.3,.3))
