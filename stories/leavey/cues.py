"""Sound cues for Leavey. Same scope as every cues.py (see engine/mix.py). H1, H2 and CK sit on HIT1, HIT2 and CLICK in story.py."""
H1,H2,CK=27.85,50.62,63.45
S=dict(s01b=1.6,s02=5.4,s03=6.8,s04=9.75,s05=11.75,s07=13.7,s08=16.95,s09=19.15,s09b=21.65,s10=23.75,s11=25.6,s12=28.7,s13=31.35,s14=35.5,s15=39.1,s16=42.3,s17=44.85,s17b=47.05,s18=49.45,s18b=51.2,s19=52.25,s20=54.0,s21=57.55,s22=61.5,s23=64.0,s24=65.45,s25=68.4,s26=70.0)
def step(lo=120,hi=1100,g=.8): t=T(.12); return bp(rng.normal(size=len(t)),lo,hi)*np.exp(-t*38)*g
def paw(): t=T(.06); return bp(rng.normal(size=len(t)),500,3200)*np.exp(-t*85)*.5
def crumble(d=1.2,g=14):
    x=np.zeros(int((d+.2)*SR))
    for a in np.sort(rng.uniform(0,1,int(d*g))**1.6*d): t=T(.07); q=(bp(rng.normal(size=len(t)),700,5200)*np.exp(-t*70))*rng.uniform(.2,.9); i=int(a*SR); x[i:i+len(q)]+=q
    return x
def paper(d=.22): t=T(d); return bp(rng.normal(size=len(t)),1800,8000)*np.sin(np.pi*np.minimum(1,t/d))**2*.35
def pant(n=5,r=5.0):
    x=np.zeros(int((n/r+.3)*SR))
    for k in range(n): t=T(.15); q=bp(rng.normal(size=len(t)),(900,600)[k%2],(3800,2400)[k%2])*np.sin(np.pi*t/.15)**1.5; i=int(k/r*SR); x[i:i+len(q)]+=q*(1,.7)[k%2]
    return x*.5
def sniff(n=4):
    x=np.zeros(int((n*.16+.2)*SR))
    for k in range(n): t=T(.09); q=bp(rng.normal(size=len(t)),1500,6500)*np.sin(np.pi*t/.09)**2; i=int(k*.16*SR); x[i:i+len(q)]+=q
    return x*.45
def metal(f=2600,d=.5): t=T(d); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(9+6*k))*g for k,g in ((1,.5),(1.47,.4),(2.33,.3),(3.61,.2)))+bp(rng.normal(size=len(t)),3000,12000)*np.exp(-t*120)*.8
def creak(d=.35): t=T(d); return bp(np.sign(np.sin(2*np.pi*(70+60*t/d)*t))*(.6+.4*rng.random(len(t))),300,1800)*np.sin(np.pi*t/d)*.35
# air: desert wind, dust hush, sea breeze, room tone, snow quiet
w=bp(rng.normal(size=N),220,1100)*(1+.45*np.sin(2*np.pi*.23*tt))
fx+=(w*env([(0,.10),(1.6,.05),(5.3,.05),(5.5,.035),(11.7,.035),(11.9,.08),(16.9,.06),(19.1,.05),(19.3,.10),(27.2,.07),(27.84,.03),(28.6,.05),(28.8,.015),(35.3,.03),(35.6,.10),(39,.10),(39.2,.07),(42.2,.05),(42.4,.05),(47,.04),(47.1,.008),(52.2,.008),(65.3,.02),(65.5,.05),(68.3,.05),(68.5,.045),(74.8,.05)]))[:,None]
sea=bp(rng.normal(size=N),120,900)*(.5+.5*np.sin(2*np.pi*.19*tt))**2; fx+=(sea*env([(0,0),(42.2,0),(42.5,.16),(44.7,.16),(44.9,0),(74.8,0)]))[:,None]
# hook: the blast is already rolling away, ears ring
add(fx,boom(2.2,60),0,.65); add(fx,crumble(1.5,16),.15,.5)
t=T(3.4); add(fx,np.sin(2*np.pi*3150*t)*np.exp(-t*1.0)*np.minimum(1,t/.05)*.045,1.65,.9)
for a in (1.8,2.65): add(mu,tick(46),a,.9); add(mu,tick(43),a+.21,.55)
add(fx,creak(.4),3.15,.55); add(fx,crumble(.6,12),3.2,.35)
# the two of them
add(fx,pant(5),5.5,.55); add(fx,pant(5),8.2,.35,-.3)
for a in (9.85,10.5): add(fx,sniff(4),a,.75)
for a in np.arange(9.8,11.1,.165): add(fx,paw(),a,.4)
add(fx,metal(3400,.25),11.2,.12)
def walk(a,b,g=.4,lo=120,hi=1100):
    for i,q in enumerate(np.arange(a,b,.56)): add(fx,step(lo,hi),q+rng.uniform(-.02,.02),g,(-.15,.15)[i%2])
    for q in np.arange(a+.05,b,.157): add(fx,paw(),q+rng.uniform(-.01,.01),g*.55,-.25)
walk(11.8,16.9); walk(19.3,23.7,.3); walk(25.7,27.7,.3); walk(35.6,39.0,.42); walk(42.4,44.8,.35); walk(51.25,52.2,.35); walk(44.9,47.0,.22)
add(fx,sniff(5),21.8,.6); add(fx,sniff(3),26.0,.4)
# leash clip on the vest
add(fx,metal(2700,.4),17.72,.45); add(fx,creak(.3),18.0,.3); add(fx,pant(4),18.2,.3,-.3)
# truck behind them
dz=np.zeros(N)
for f in (38,57,76.5): dz+=(((np.cumsum(f*(1+.012*np.sin(2*np.pi*.7*tt+f)))/SR)%1)*2-1)
fx+=(bp(dz,40,420)*.10*env([(0,0),(11.7,0),(12,.8),(13.6,.8),(13.8,.2),(16.8,.2),(17,0),(19.1,0),(19.4,.45),(23.6,.7),(23.8,.2),(25.5,.2),(25.7,.45),(27.6,.45),(27.84,0),(74.8,0)]))[:,None]
# the roof: everything thins out, one low note
add(fx,crumble(.5,8),24.1,.25,.4)
# the bomb
add(fx,boom(2.8,115),H1,1.35); add(fx,(lambda t:bp(rng.normal(size=len(t)),300,9000)*np.exp(-t*60)*1.7)(T(.12)),H1,1.7); add(fx,crumble(1.0,26),H1+.3,.4); add(fx,boom(1.6,45),H1+.30,.35)
# under water: slow air, then nothing but ringing and a heart
rt=T(3.0); add(fx,bp(rng.normal(size=len(rt)),30,170)*np.interp(rt,[0,.4,2.0,3.0],[0,.9,.5,0]),28.5,.9); add(fx,whoosh(1.5)[:],28.8,.35); add(fx,creak(.5),29.8,.25)
t=T(4.2); add(fx,np.sin(2*np.pi*3150*t)*np.exp(-t*.9)*np.minimum(1,t/.05)*.05,28.7,.9)
for a in (31.45,32.35,33.2,33.95): add(mu,tick(46),a,1.0); add(mu,tick(43),a+.21,.6)
add(fx,creak(.45),32.05,.7); add(fx,creak(.3),33.25,.4)
for a in (33.55,33.7,33.86,34.0): add(fx,paw(),a,.6)
t=T(.6); add(fx,bp(rng.normal(size=len(t)),700,4200)*np.abs(np.sin(2*np.pi*11*t))*np.sin(np.pi*t/.6)*.5,34.5,.5)   # he shakes the dust off
add(fx,metal(3400,.25),34.62,.12); add(fx,pant(4),35.0,.5)
# distant fight, houses
for a,g,p in ((36.3,.28,-.5),(38.0,.3,.4)): add(fx,boom(1.6,55),a,g,p)
add(fx,gun(.4,9),37.2,.10,-.5)
# medevac: rotor
rot=(np.maximum(0,np.sin(2*np.pi*11*tt))**6)*bp(rng.normal(size=N),60,700)*1.5+bp(rng.normal(size=N),900,4000)*.06
fx+=(rot*env([(0,0),(38.7,0),(39.2,.75),(40.4,.65),(42.0,.28),(42.6,.06),(43.2,0),(74.8,0)]))[:,None]
# gate, paper, stamp
add(fx,metal(900,.7),46.75,.16,.3); add(fx,paper(.7),47.1,.8); add(fx,paper(.25),48.4,.3)
t=T(.5); add(fx,(np.sin(2*np.pi*62*t*(1-.3*t))*np.exp(-t*11)*1.5+bp(rng.normal(size=len(t)),150,3500)*np.exp(-t*50)*1.6),H2,1.35); add(fx,boom(1.0,60),H2,.55)
add(fx,sniff(3),51.4,.5)
# four years on a hook
for k in range(7): add(fx,step(1500,5000,.5),52.3+k*.25,.22,(.3,-.3)[k%2])
# kennel: slow breath, claws, chain link
for a in (54.4,55.9): t=T(1.1); add(fx,bp(rng.normal(size=len(t)),300,1500)*np.sin(np.pi*t/1.1)**2*.35,a,.45)
add(fx,metal(1500,.5),54.05,.10,-.3)
# signatures pile up
for k in range(26): add(fx,paper(rng.uniform(.10,.2)),57.6+3.1*(k/26)**.75+.35,.5,rng.uniform(-.6,.6))
# the clip closes: silence before it, nothing over it
add(fx,creak(.3),62.2,.18); add(fx,metal(2500,.9),CK,1.5); add(fx,metal(1700,.5),CK+.03,.7)
for q in np.arange(64.0,65.4,.13): add(fx,step(200,900,.5),q,.22,.2)
add(fx,pant(7),64.1,.6,-.2)
# snow
f=2.9/1.75
for k in range(6):
    for d in (0,.09): t=T(.2); add(fx,bp(rng.normal(size=len(t)),900,4500)*np.exp(-t*22)*.6,65.5+k/f+d,.5)
add(fx,pant(6),66.8,.35)
add(fx,creak(.4),72.6,.2); add(fx,pant(5,4.5),73.3,.35)
for c in [S[k] for k in ('s02','s03','s04','s05','s07','s08','s09','s09b','s10','s11','s14','s15','s16','s17','s17b','s18','s18b','s19','s20','s21','s22','s24','s25','s26')]: add(fx,whoosh(.38),c-.25,.2)
# score: plain, warm on the two of them. It stops at the bomb and before the clip
pad(A['Am'],0,5.2,.24,420); pad(A['F'],5.4,9.7,.24,800); pad(A['C'],9.75,13.6,.24,850); pad(A['G'],13.7,16.9,.24,800); pad(A['F'],16.95,19.1,.24,800)
pad(A['Dm'],19.15,23.7,.27,600); pad(A['Am'],23.75,25.6,.28,480); pad(A['E'],25.6,27.0,.30,650)
pad(A['F'],34.1,35.4,.32,1100); pad(A['C'],35.5,39.0,.26,800); pad(A['Am'],39.1,42.2,.28,700); pad(A['F'],42.3,44.8,.26,950); pad(A['Dm'],44.85,49.4,.27,700); pad(A['E'],49.45,50.4,.24,600)
pad(A['Am'],52.25,53.9,.22,480); pad(A['F'],54.0,57.4,.24,520); pad(A['Dm'],57.55,59.5,.26,800); pad(A['G'],59.5,61.9,.28,1000)
pad(A['C'],63.6,65.3,.36,1300); pad(A['G'],65.45,68.3,.28,1200); pad(A['Am'],68.4,69.9,.28,900); pad(A['F'],70.0,72.1,.28,900); pad(A['C'],72.1,73.6,.30,1100)
for n,a in ((440,5.5),(523.25,6.3),(698.5,7.1),(659.3,8.0),(523.25,8.9),(392,9.9),(523.25,10.7),(659.3,11.8),(587.3,12.7),(493.9,13.8),(392,14.7),(587.3,15.6),(440,17.0),(523.25,17.9),(440,19.3),(349.2,20.7),(293.7,22.1),(329.6,23.9),(261.6,24.8),
 (698.5,34.25),(880,34.6),(523.25,35.7),(659.3,36.8),(392,37.9),(440,39.3),(329.6,40.5),(261.6,41.5),(698.5,42.5),(523.25,43.3),(440,44.1),(349.2,45.0),(293.7,46.2),(440,47.3),(349.2,48.4),(329.6,52.5),(261.6,53.2),(349.2,54.3),(261.6,55.6),(440,56.7),(293.7,57.7),(349.2,58.4),(440,59.0),(392,59.6),(493.9,60.2),(587.3,60.8),
 (523.25,63.6),(659.3,63.75),(1046.5,63.95),(783.99,64.6),(587.3,65.6),(783.99,66.4),(987.8,67.2),(659.3,68.5),(523.25,69.2),(440,70.1),(349.2,71.1),(523.25,72.2),(659.3,72.9),(783.99,73.6)): add(mu,pluck(n,2.6),a,.38,rng.uniform(-.3,.3))
q=60/92/2; a=19.2; k=0
while a<27.5: add(mu,bp(np.tanh(tick(55 if k%8<6 else 49)*3),None,900),a,(.12+.18*(a-19.2)/8.4)*(1.35 if k%4==0 else .8)); a+=q; k+=1
a=57.6
while a<61.4: add(mu,bp(np.tanh(tick(55)*3),None,900),a,.24); a+=q
