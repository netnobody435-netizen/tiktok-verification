"""Sound cues for Capers. Same scope as every cues.py (see engine/mix.py). HITS from story.py: mines, first drop, second drop."""
H1,H2,H3=23.72,45.72,52.05
CUT=(5.2,9.4,12.35,14.75,17.05,20.25,24.75,26.55,30.4,32.8,36.0,38.25,41.1,43.9,46.25,48.3,50.35,52.65,55.75,58.65,60.55,63.0,65.85,69.85)
nz=lambda: rng.normal(size=N)
def thud(f=70,d=.4): t=T(d); return np.sin(2*np.pi*f*t*(1-.3*t))*np.exp(-t*13)*.8+bp(rng.normal(size=len(t)),200,1800)*np.exp(-t*30)*.5
def clank(d=.9): t=T(d); return sum(np.sin(2*np.pi*f*t)*np.exp(-t*a)*g for f,a,g in ((310,9,.5),(523,12,.35),(887,16,.25),(1490,24,.15)))+bp(rng.normal(size=len(t)),900,6000)*np.exp(-t*45)*.5
def splat(d=.6): t=T(d); return bp(rng.normal(size=len(t)),500,5200)*np.exp(-t*11)*np.minimum(1,t/.01)*.7
def step(w=0): t=T(.14); return bp(rng.normal(size=len(t)),120,1100 if not w else 2600)*np.exp(-t*(38 if not w else 26))*.8
def cloth(d=.3): t=T(d); return bp(rng.normal(size=len(t)),700,4200)*np.sin(np.pi*t/d)**2*.4
def crumble(d=1.2,g=14):
    x=np.zeros(int((d+.2)*SR))
    for a in np.sort(rng.uniform(0,1,int(d*g))**1.6*d): t=T(.07); q=(bp(rng.normal(size=len(t)),700,5200)*np.exp(-t*70))*rng.uniform(.2,.9); i=int(a*SR); x[i:i+len(q)]+=q
    return x
def rotor(pts,rate):
    """four blades: a chopped low thump, engine under it. rate(t) in beats a second"""
    ph=np.cumsum(env(rate))/SR; q=ph%1; chop=np.exp(-q*7)*np.minimum(1,q/.04); x=bp(nz(),45,420)*chop*1.5+bp(nz(),400,2600)*chop*.22+np.sin(2*np.pi*(38*tt))*np.exp(-q*9)*.35
    e_=np.zeros(N)
    for f in (62,64.6,93,125): e_+=((np.cumsum(f*(.7+.3*env(rate)/13))/SR+f)%1*2-1)*(60/f)
    return (x+bp(e_,50,900)*.22)*env(pts)
# air
w=bp(nz(),250,1300)*(1+.4*np.sin(2*np.pi*.27*tt)); fx+=(w*env([(0,.08),(5.1,.08),(5.3,.05),(23.3,.04),(24,.10),(24.7,.03),(36,.05),(38.2,.05),(58.6,.05),(60.4,.05),(60.6,0),(65.8,0),(66,.06),(69.8,.06),(73,.05)]))[:,None]
bug=bp(nz(),3800,6500)*(.55+.45*np.sign(np.sin(2*np.pi*19*tt)))*(.5+.5*np.sin(2*np.pi*.33*tt)); fx+=(bug*env([(0,0),(9.3,0),(9.6,.05),(12.3,.05),(12.4,.02),(14.7,.02),(14.9,.06),(21.0,.06),(21.4,.0),(73,0)]))[:,None]   # insects: they stop before the mines
r1=bp(nz(),1400,9000); r2=bp(nz(),300,1500)*(.7+.3*np.sin(2*np.pi*.4*tt)); rn=env([(0,.17),(5.1,.17),(5.25,0),(38.1,0),(38.4,.15),(43.9,.16),(55.7,.16),(56.2,.11),(58.2,.08),(58.7,0),(65.8,0),(65.9,.13),(69.7,.13),(69.9,0),(73,0)]); fx+=((r1*.6+r2*.8)*rn)[:,None]
dr=bp(nz()*(rng.random(N)>.9993)*16,900,6000); fx+=(dr*rn*1.6)[:,None]
# the helicopter
fx+=(rotor([(0,.85),(1.5,1.0),(2.3,.75),(2.4,.5),(5.1,.5),(5.3,.22),(7.5,.34),(9.3,.12),(9.5,0),(40.4,0),(41.1,.55),(43.8,.6),(44.3,.7),(45.4,1.0),(45.7,.6),(46.2,.55),(50.3,.6),(50.9,.8),(51.7,1.05),(52.05,.55),(52.7,.55),(55.7,.6),(56.0,.34),(56.8,.42),(57.8,.75),(58.6,.55),(59.2,.45),(60.5,.15),(60.7,0),(65.7,0),(65.95,.55),(69.8,.6),(70.1,.6),(71.4,.4),(73,.14)],[(0,12.5),(1.6,13.5),(2.2,11.5),(5.2,12),(44,12),(45.4,14),(45.8,11.2),(50.4,12),(51.7,14.5),(52.1,11),(55.8,12),(57.2,13.5),(60,13),(66,12.3),(73,13)])*.62)[:,None]
# hook: the wheel touches, thunder far away
add(fx,clank(),2.05,.35,.2); add(fx,splat(),2.05,.6,.2); add(fx,splat(),.12,.35,.2)
t=T(3.0); add(fx,bp(rng.normal(size=len(t)),30,180)*np.interp(t,[0,.3,.7,1.2,1.7,3],[0,.7,.35,.55,.2,0]),1.0,1.0,-.3)
for a in (3.0,3.7,4.35): add(fx,cloth(.35),a,.7); add(fx,thud(85,.2),a+.15,.35)
# trail
for i,a in enumerate(np.arange(14.9,20.1,.5)): add(fx,step(1),a+rng.uniform(-.03,.03),.45,(-.3,.3)[i%2]); add(fx,cloth(.2),a+.2,.14,rng.uniform(-.5,.5))
for i,a in enumerate(np.arange(12.45,14.7,.59)): add(fx,step(),a,.3,-.2); add(fx,step(),a+.13,.22,.2)
for a in (5.9,7.3,10.2,11.3,15.8,17.7,18.9):
    t=T(.18); q=np.sin(2*np.pi*(2300*t+1900*t*t+30*np.sin(50*t)))*np.sin(np.pi*t/.18)*.07
    for k in (0,.22,.40): add(fx,q,a+k,.5,rng.uniform(-.7,.7))
# King: a low growl
t=T(.75); gr=bp((((82*t)%1)*2-1)*(.6+.4*np.sin(2*np.pi*27*t))+rng.normal(size=len(t))*.25,90,900)*np.sin(np.pi*t/.75)**.7; add(fx,gr,21.0,.42)
add(fx,gr*.8,22.05,.40)
# the mines
crack=lambda: (lambda t: bp(rng.normal(size=len(t)),300,9000)*np.exp(-t*60)*1.7)(T(.12))
add(fx,boom(2.4,120),H1,1.45); add(fx,crack(),H1,1.8); add(fx,boom(1.6,95),H1+.10,.5,.4); add(fx,boom(1.6,85),H1+.20,.5,-.4); add(fx,crumble(1.2,26),H1+.45,.45)
t=T(2.3); add(fx,np.sin(2*np.pi*3100*t)*np.exp(-t*1.5)*.055,H1+.35,.9)
for a in (24.7,25.4): add(mu,tick(46),a,.9); add(mu,tick(43),a+.2,.55)
# the fight, kept low under the words
for a,d,p in ((24.98,.17,-.4),(25.3,.17,.4),(25.7,.26,0),(26.1,.17,-.4),(26.35,.17,.4)): add(fx,gun(d),a,.30,p)
for a,d,p in ((27.4,.3,-.7),(28.6,.4,.7),(30.0,.3,-.6),(31.4,.35,.7)): add(fx,bp(gun(d),None,900),a,.30,p)
for a in (28.45,31.55): add(fx,cloth(.3),a,.5)
t=T(1.9); sq=bp(rng.normal(size=len(t)),900,3000)*(np.sin(2*np.pi*5.5*t)*np.sin(2*np.pi*2.3*t)>-.2)*.10; add(fx,sq,32.85,.45,.2)   # radio hiss
for a,g,p in ((33.18,.6,-.5),(33.88,.55,.5),(34.68,.75,0),(35.33,.6,-.3)): add(fx,boom(1.8,72),a,g,p); add(fx,crumble(.8,14),a+.35,.25,p)
# the walk
for i,a in enumerate((38.55,39.45,40.3)): add(fx,step(1),a,.7,.1); add(fx,thud(150,.12),a+.36,.30,-.1); add(fx,step(1),a+.55,.45,-.1)
for i,a in enumerate(np.arange(41.2,43.7,.5)): add(fx,step(1),a,.35,(-.3,.3)[i%2])
# lift, drop
for h,g in ((H2,1.0),(H3,1.15)): add(fx,boom(1.3,80),h,.8*g); add(fx,clank(1.1),h,.95*g); add(fx,crack(),h,1.0*g); add(fx,splat(.8),h+.02,.9*g); add(fx,clank(.5),h+.16,.25,.4)
t=T(1.1)
for h in (H2,H3): add(fx,bp((((np.cumsum(180+120*t)/SR)%1)*2-1),150,1400)*np.sin(np.pi*t/1.1)**1.5*.20,h-1.35,.6)
for a in (46.35,46.9,48.35,52.75,53.3): add(fx,cloth(.35),a,.8)
for a in (48.92,49.0,53.75,53.85,53.98): add(fx,thud(95,.22),a,.50,rng.uniform(-.3,.3)); add(fx,cloth(.2),a,.8)   # hands take hold
# third try: nearly nothing, then one note as the wheel leaves the grass
for k in range(6): add(fx,splat(.15),57.15+k*.21,.16-.02*k,.2)
add(mu,pluck(220,3),57.05,.55); add(mu,pluck(329.6,3),57.05,.45); add(mu,pluck(440,3),57.55,.45); add(mu,pluck(659.3,3),58.05,.40)
# after
def bell(f,d=1.6): t=T(d); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(2+k))*g for k,g in ((1,.5),(2.76,.3),(5.4,.15)))
add(fx,bell(2100),60.7,.10); add(fx,bell(1680),62.0,.06)
for q in range(700): a=63.0+rng.beta(1.3,1.6)*2.95; t=T(.03); add(fx,bp(rng.normal(size=len(t)),900,5200)*np.exp(-t*170),a,rng.uniform(.10,.26)*min(1,(a-62.95)/.35,(66.0-a)/.3+.05),rng.uniform(-.9,.9))
for c in CUT:
    if abs(c-55.75)>.01: add(fx,whoosh(.36),c-.24,.20)
# score. Rests at the mines and at the third try
pad(A['Am'],0,2.3,.30,520); pad(A['F'],2.3,5.0,.28,600)
pad(A['C'],5.2,9.3,.24,900); pad(A['G'],9.4,12.2,.22,800); pad(A['F'],12.35,14.6,.26,900); pad(A['C'],14.75,17,.20); pad(A['Dm'],17.05,20.1,.24,600); pad(A['E'],20.3,22.3,.22,500)
pad(A['Am'],24.9,28.4,.24,420); pad(A['F'],28.5,32.7,.26,520); pad(A['Dm'],32.8,35.7,.30,650); pad(A['E'],36.0,38.0,.24,600)
pad(A['Am'],38.25,41.0,.30,650); pad(A['F'],41.1,43.8,.30,700); pad(A['Dm'],43.9,45.5,.30,700); pad(A['Am'],46.3,50.2,.28,600); pad(A['Dm'],50.4,51.9,.32,750); pad(A['E'],52.6,55.2,.30,750)
pad(A['F'],57.1,58.7,.26,1100); pad(A['C'],58.7,60.5,.34,1300); pad(A['F'],60.6,63,.28,1000); pad(A['C'],63,65.8,.32,1200); pad(A['Am'],65.9,69.8,.30,700); pad(A['F'],69.85,71.4,.32,1100); pad(A['C'],71.4,72.3,.34,1300)
for n,a in ((220,.2),(261.6,2.4),(329.6,5.3),(392,6.3),(523.25,7.4),(392,8.5),(493.9,9.6),(392,10.7),(349.2,12.5),(440,13.3),(523.25,14.0),(329.6,15.0),(392,16.0),(293.7,17.3),(349.2,18.4),(440,19.4),(220,27.0),(261.6,28.7),(349.2,30.6),(293.7,33.0),(329.6,36.2),(415.3,37.2),(440,38.4),(329.6,39.6),(349.2,41.3),(440,42.5),(329.6,46.6),(261.6,48.5),(523.25,58.8),(659.3,59.5),(784,60.1),(698.5,60.7),(523.25,61.6),(440,62.4),(523.25,63.2),(659.3,64.2),(784,65.1),(440,66.1),(329.6,67.3),(261.6,68.5),(349.2,70.0),(523.25,70.9),(659.3,71.6),(784,72.2)): add(mu,pluck(n,2.6),a,.36,rng.uniform(-.3,.3))
# pulse: the walk's rhythm, slow, then quicker toward the third try
a=38.3
while a<55.3:
    if not (45.5<a<46.5 or 51.9<a<52.8): add(mu,bp(np.tanh(tick(55)*3),None,900),a,.16+.10*(a-38.3)/17)
    a+=.46 if a<44 else .36
a=17.1
while a<22.6: add(mu,bp(np.tanh(tick(49)*3),None,700),a,.16); a+=.62
