"""Sound cues for Fike. Same scope as every cues.py (see engine/mix.py). H1 sits on HIT1 in story.py."""
H1=35.03
def step(lo=120,hi=1100,g=.8): t=T(.12); return bp(rng.normal(size=len(t)),lo,hi)*np.exp(-t*38)*g
def crumble(d=1.2,g=14):
    x=np.zeros(int((d+.2)*SR))
    for a in np.sort(rng.uniform(0,1,int(d*g))**1.6*d): t=T(.07); q=(bp(rng.normal(size=len(t)),700,5200)*np.exp(-t*70))*rng.uniform(.2,.9); i=int(a*SR); x[i:i+len(q)]+=q
    return x
def paper(d=.22): t=T(d); return bp(rng.normal(size=len(t)),1800,8000)*np.sin(np.pi*np.minimum(1,t/d))**2*.35
def metal(f=2600,d=.5): t=T(d); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(9+6*k))*g for k,g in ((1,.5),(1.47,.4),(2.33,.3),(3.61,.2)))+bp(rng.normal(size=len(t)),3000,12000)*np.exp(-t*120)*.8
def wood(g=1): t=T(.18); return (np.sin(2*np.pi*170*t)*np.exp(-t*34)+bp(rng.normal(size=len(t)),200,1800)*np.exp(-t*60)*.8)*g
def bell(f,d=3): t=T(d); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(.9+.8*k))*g for k,g in ((.5,.4),(1,.7),(1.19,.35),(1.56,.25),(2,.35),(2.74,.15)))*.4
def tone(fs,d,g=.3): t=T(d); return sum(np.sin(2*np.pi*f*t) for f in fs)*g*np.minimum(1,np.minimum(t,d-t)/.02)
def scream(d,a=1900,b=700):   # incoming rocket: falls in pitch, grows
    t=T(d); f=a+(b-a)*(t/d)**1.4; return (np.sin(2*np.pi*np.cumsum(f)/SR)*.30+bp(rng.normal(size=len(t)),500,4200)*.9)*(t/d)**2.2
# air
w=bp(rng.normal(size=N),220,1100)*(1+.45*np.sin(2*np.pi*.23*tt)); w2=bp(rng.normal(size=N),90,380)
fx+=(w*env([(0,.16),(1.15,.16),(1.25,.02),(5.8,.015),(6,.05),(9.1,.05),(9.25,.012),(17.9,.012),(18.1,.05),(21.1,.05),(21.3,.09),(25.1,.09),(25.3,.012),(29.6,.012),(29.8,.05),(31.6,.05),(31.7,.09),(35.0,.06),(35.8,.05),(38.2,.02),(38.4,.012),(47,.01),(47.2,.10),(50.5,.10),(50.7,.012),(57.3,.006),(57.5,.05),(60.4,.05),(60.6,.012),(70.9,.012),(71.1,.05),(73.8,.05)]))[:,None]
# hook: the rocket, then the quiet of his room
add(fx,scream(1.2,2100,1000),0,.9); t=T(1.2); add(fx,bp(rng.normal(size=len(t)),60,900)*np.minimum(1,(1.2-t)/.03)*.8,0,.55)
for a in (1.22,): t=T(1.1); add(fx,bp(rng.normal(size=len(t)),250,1100)*np.sin(np.pi*t/1.1)**2*.6,a,.7)
add(mu,tick(46),1.25,1.1); add(mu,tick(43),1.46,.7); add(mu,tick(46),2.05,1.1); add(mu,tick(43),2.26,.7)
add(fx,wood(),2.40,.4); add(fx,metal(3100,.7),4.62,.22)
# Christmas, shop
for k,(n,a) in enumerate(((1046.5,9.35),(1318.5,9.7),(1568,10.05),(1318.5,10.4),(2093,10.8))): add(mu,pluck(n,1.8),a,.22,.4-.2*k)
add(fx,paper(.35),10.4,.6); add(fx,paper(.3),11.1,.5); add(fx,wood(),11.75,.3)
for k in range(5): add(fx,metal(4200,.05),12.7+k*.5,.10,-.3)   # clocks
add(fx,metal(2300,1.2),12.62,.20,.4); add(fx,wood(),14.35,.25)
# the medal turns
add(fx,whoosh(.9),15.1,.55); add(fx,metal(2700,1.4),16.28,.42); add(fx,metal(3500,.8),16.62,.14)
# Italy, Watertown
add(fx,bell(392,3),18.05,.35,-.3); add(fx,bell(330,2.4),18.75,.28,-.3)
for i,a in enumerate(np.arange(19.45,21.15,.36)): add(fx,step(),a,.32,(-.15,.2)[i%2]); add(fx,step(),a+.13,.24,.3)
# the file of men, 1944: boots in leaves, thinning out
for i,a in enumerate(np.arange(21.25,25.1,.18)): add(fx,step(500,4200,.6),a+rng.uniform(-.03,.03),.55*np.interp(a,[21.2,23.2,25.1],[1,.6,.10]),rng.uniform(-.4,.4))
for a,g,p in ((21.6,.30,.5),(22.9,.36,-.4),(23.42,.5,.1)): add(fx,boom(1.8,50),a,g,p)
# the empty case, the search
add(fx,wood(),25.25,.35); 
for k in range(9): add(fx,step(1800,6000,.5),28.35+k*.13+rng.uniform(0,.04),.30,.1)
jet=bp(rng.normal(size=N),70,1400)*.8+w2*.7; fx+=(jet*env([(0,0),(29.55,0),(29.8,.42),(30.4,.36),(31.6,.10),(31.8,0),(73.8,0)]))[:,None]
# Bagram: a flag, wind, then the same rocket
for k in range(7): add(fx,bp(rng.normal(size=int(.12*SR)),200,1500)*np.hanning(int(.12*SR))*.7,31.8+k*.42+rng.uniform(0,.1),.30,.1)
add(fx,scream(H1-34.0,2100,800),34.0,.42)
add(fx,boom(2.8,115),H1,1.35); add(fx,(lambda t:bp(rng.normal(size=len(t)),300,9000)*np.exp(-t*60)*1.7)(T(.12)),H1,1.7); add(fx,crumble(1.4,26),H1+.25,.5); add(fx,boom(1.6,45),H1+.32,.35)
# inside: ringing, dust, breath
t=T(3.2); add(fx,np.sin(2*np.pi*3150*t)*np.exp(-t*1.1)*np.minimum(1,t/.05)*.05,35.6,.9); add(fx,crumble(1.8,9),36.0,.4); add(fx,wood(),37.1,.35)
for a in (35.9,36.75,37.6): add(mu,tick(46),a,1.1); add(mu,tick(43),a+.21,.7)
# hospital, two medals
for a in (38.4,39.1): add(fx,tone((880,),.09,.12),a,.35,.3)
add(fx,wood(),39.65,.5); add(fx,metal(2900,.8),39.72,.22); add(fx,whoosh(.8),41.35,.35); add(fx,metal(2300,.8),42.5,.20)
# yearbook, numbers, line dead
add(fx,wood(.8),43.4,.4); add(fx,paper(.55),43.75,1.1); add(fx,metal(2500,.4),44.5,.12)
for i in range(5): add(fx,paper(.15),45.56+.24*i,.9,-.2+.1*i)
for a in (45.55,46.05,46.55): add(fx,tone((480,620),.25,.10),a,.32,.3)
# snow
for i,a in enumerate(np.arange(47.2,49.0,.62)): add(fx,bp(rng.normal(size=int(.2*SR)),900,4500)*np.exp(-T(.2)*22)*.6,a,.35)
for i,a in enumerate(np.arange(49.15,50.6,.60)): add(fx,bp(rng.normal(size=int(.2*SR)),900,4500)*np.exp(-T(.2)*22)*.6,a,.45)
add(fx,bell(294,3.5),49.12,.50); add(fx,wood(1.2),50.6,.45)
# the nun; then only a telephone
add(fx,wood(.7),54.95,.25); add(fx,wood(.9),55.55,.65); add(fx,metal(1500,.25),55.60,.20)
t=T(.7); 
for a in (56.35,): add(fx,tone((440,480),1.0,.22),a,.55)
# August
for i,a in enumerate(np.arange(57.5,60.4,.21)): add(fx,step(),a+rng.uniform(-.03,.03),.25,rng.uniform(-.5,.5))
for a,f in ((57.6,3400),(58.3,3900),(59.5,3600)): t=T(.22); add(fx,np.sin(2*np.pi*np.cumsum(f+500*np.sin(2*np.pi*22*t))/SR)*np.sin(np.pi*t/.22)*.10,a,.5,.4)
cl=np.zeros(N)
for a in rng.uniform(60.45,65.0,620): t=T(.03); q=bp(rng.normal(size=len(t)),700,5200)*np.exp(-t*150)*rng.uniform(.2,1); i=int(a*SR); cl[i:i+len(q)]+=q
fx+=(cl*env([(0,0),(60.4,.0),(60.8,.42),(62.9,.40),(63.6,.16),(65.0,0),(73.8,0)]))[:,None]
add(fx,metal(2600,1.2),63.35,.22)
# rows of cases standing up
for k in range(12): add(fx,wood(.8),65.72+.10*k,.42*(.93**k),(-.4,.4)[k%2])
# the dresser again, and the walk
add(fx,wood(.8),69.52,.45); add(fx,metal(2700,.9),69.6,.28); add(fx,metal(2300,.6),70.3,.12)
for i,a in enumerate(np.arange(71.1,73.7,.68)): add(fx,step(300,2400),a,.42)
for a in (71.4,71.95,72.7,73.2):
    for k in range(3): t=T(.06); add(fx,np.sin(2*np.pi*4300*t)*np.sin(np.pi*t/.06)*.07,a+k*.07,.35,.5)   # crickets
for c in (5.9,9.2,12.6,18.0,19.4,21.2,25.2,28.25,29.7,38.3,43.35,45.5,47.1,49.1,57.4,60.5,63.1,65.65,68.6,71.0): add(fx,whoosh(.38),c-.25,.2)
# score: a small searching figure. It stops for the rocket, and again for the telephone
pad(A['Am'],0,2.3,.26,600); pad(A['F'],2.4,5.8,.24,750); pad(A['C'],5.9,9.1,.25,850); pad(A['F'],9.2,12.5,.26,1000); pad(A['Dm'],12.6,14.9,.24,650); pad(A['Am'],14.9,17.9,.28,800)
pad(A['F'],18.0,19.4,.26,1000); pad(A['C'],19.4,21.1,.26,950); pad(A['Dm'],21.2,23.2,.28,600); pad(A['Am'],23.2,25.1,.26,480); pad(A['E'],25.2,28.2,.26,620); pad(A['Am'],28.25,31.6,.27,750); pad(A['Dm'],31.65,34.3,.28,520)
pad(A['F'],38.3,41.4,.26,800); pad(A['G'],41.4,43.3,.26,850); pad(A['Am'],43.35,45.4,.27,850); pad(A['Dm'],45.5,47.0,.27,750); pad(A['F'],47.1,49.0,.27,850); pad(A['G'],49.1,50.5,.28,950); pad(A['Am'],50.6,52.9,.26,800); pad(A['F'],53.0,54.8,.30,1000)
pad(A['C'],57.4,60.4,.34,1300); pad(A['G'],60.5,63.0,.32,1250); pad(A['F'],63.1,65.6,.32,1150); pad(A['Am'],65.65,68.5,.28,900); pad(A['F'],68.6,70.9,.28,900); pad(A['C'],71.0,72.8,.32,1200)
for n,a in ((440,2.5),(523.25,3.3),(349.2,4.7),(523.25,6.1),(659.3,7.0),(392,8.0),(293.7,12.8),(349.2,13.6),(440,14.9),(523.25,15.6),(659.3,16.55),(440,17.2),(523.25,18.2),(698.5,18.8),(659.3,19.5),(523.25,20.4),(293.7,21.4),(440,22.4),(329.6,23.8),
 (329.6,25.4),(415.3,26.3),(329.6,27.2),(440,28.4),(523.25,28.9),(659.3,29.4),(440,30.2),(349.2,38.6),(440,39.7),(523.25,40.6),(493.9,41.6),(392,42.4),(440,43.5),(523.25,44.0),(659.3,44.5),(440,45.6),(349.2,46.2),(293.7,46.8),(349.2,47.3),(440,48.0),(523.25,48.6),(493.9,49.3),(587.3,49.9),(440,50.8),(523.25,51.8),(698.5,53.05),(880,53.7),(1046.5,54.4),
 (523.25,57.45),(659.3,57.6),(783.99,57.8),(1046.5,58.3),(783.99,59.1),(659.3,59.8),(587.3,60.6),(783.99,61.4),(987.8,62.2),(698.5,63.2),(880,63.9),(1046.5,64.6),(659.3,65.8),(523.25,66.6),(440,67.5),(349.2,68.7),(440,69.5),(523.25,70.3),(659.3,71.1),(523.25,71.8),(783.99,72.5),(1046.5,73.1)): add(mu,pluck(n,2.6),a,.38,rng.uniform(-.3,.3))
q=60/92/2; a=28.3; k=0
while a<33.9: add(mu,bp(np.tanh(tick(55 if k%8<6 else 49)*3),None,900),a,.22*(1.35 if k%4==0 else .8)); a+=q; k+=1
a=43.4; k=0
while a<50.4: add(mu,bp(np.tanh(tick(55 if k%8<6 else 49)*3),None,900),a,(.14+.14*(a-43.4)/7)*(1.35 if k%4==0 else .8)); a+=q; k+=1
