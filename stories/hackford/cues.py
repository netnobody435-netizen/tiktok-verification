"""Sound cues for Hackford. Same scope as every cues.py (see engine/mix.py). H1 and H2 are HIT1 and HIT2 in story.py."""
H1,H2=23.33,46.0; SH=57.25
S=dict(s02=3.8,s02b=5.45,s03=7.85,s04=11.3,s05=13.7,s06=16.42,s06b=19.3,s07=20.4,s08=22.1,s09=23.75,s10=26.7,s10b=28.0,s11=29.5,s11b=30.9,s12=32.3,s13=34.8,s14=37.4,s15=40.3,s16=42.5,s17=44.75,s18=47.35,s19=49.65,s20=51.95,s20b=53.75,s21=55.7,s22=59.2,s22b=61.15,s24=62.7,s24b=65.2,s25=67.8,s26=70.75)
def noise_(d): return rng.normal(size=int(d*SR))
def lay(sig,pts,pan=0): e=env(pts); fx[:,0]+=sig*e*np.sqrt((1-pan)/2)*1.41; fx[:,1]+=sig*e*np.sqrt((1+pan)/2)*1.41
def gate(spans,edge=.12):   # [(start,end,level)] -> envelope points, silent between
    p=[(0,0)]
    for a,b,g in spans: p+=[(max(0,a-.001),0),(a+edge,g),(b-edge,g),(b,0)] if a>0 else [(0,g),(b-edge,g),(b,0)]
    return p+[(D,0)]
# --- the helicopter: five blades, 17 beats a second, and a thin turbine on top
ph=(tt*17.0)%1; slap=np.exp(-ph*7)*(1+.25*np.sin(2*np.pi*3.4*tt)); w0=rng.normal(size=N)
heli=bp(w0,60,420)*slap*1.5+np.sin(2*np.pi*17*tt)*.12+bp(w0,500,2200)*slap*.28; tur=(np.sin(2*np.pi*2310*tt+1.2*np.sin(2*np.pi*5*tt))+.6*np.sin(2*np.pi*3480*tt))*.018+bp(rng.normal(size=N),2500,6000)*.02
H=heli+tur; far=bp(heli,None,260)
lay(H,gate([(0,3.8,.36),(5.45,7.8,.60),(37.4,40.3,.34),(42.5,44.75,.46),(44.75,47.35,.26),(47.35,49.65,.30),(49.65,51.95,.36),(51.95,53.7,.62)]))
lay(far,[(0,0),(3.8,0),(3.9,.5),(5.4,.5),(5.45,0),(35.6,0),(37.4,.65),(37.5,0),(53.7,0),(53.8,.62),(55.6,.10),(55.7,0),(70.7,0),(71.0,.30),(74.0,.24),(75,.12)])
# --- jets
jet=bp(rng.normal(size=N),70,900)*.8+bp(rng.normal(size=N),900,4200)*.35
lay(jet,[(0,0),(16.4,0),(16.6,.26),(18.4,.46),(19.2,.40),(19.35,.15),(20.35,.15),(20.45,.34),(22.0,.62),(22.2,.38),(23.3,.55),(23.8,.24),(25,.22),(26.6,.12),(26.75,.20),(27.5,.10),(28.0,0),(62.6,0),(62.8,.08),(64.2,.40),(65.1,.26),(65.25,0),(75,0)])
wh=np.sin(2*np.pi*np.cumsum(1500+260*np.sin(2*np.pi*.6*tt))/SR)*.03; lay(wh,[(0,0),(23.7,0),(24,1),(26.6,.7),(26.75,0),(75,0)])   # an engine that is not well
prop4=bp(np.sign(np.sin(2*np.pi*58*tt))*.5+np.sin(2*np.pi*61*tt)*.4,40,700)*.5+bp(rng.normal(size=N),80,700)*.2
lay(prop4,[(0,0),(13.6,0),(13.9,.10),(15.0,.36),(16.3,.20),(16.42,0),(40.2,0),(40.4,.55),(41.2,.42),(42.4,.16),(42.5,0),(75,0)])
# --- air: wind, jungle insects, birds
wind=bp(rng.normal(size=N),200,1100)*(1+.5*np.sin(2*np.pi*.23*tt)); lay(wind,[(0,.10),(3.7,.10),(3.8,.03),(7.8,.05),(7.9,.10),(11.2,.08),(11.35,.03),(16.3,.04),(27.9,.05),(28.05,.17),(29.4,.17),(30.8,.06),(34.8,.02),(47.3,.02),(47.4,.08),(53.7,.10),(53.9,.17),(55.6,.17),(55.75,.04),(59.1,.03),(59.3,0),(67.7,0),(67.9,.06),(70.7,.07),(71,.15),(75,.12)])
ins=bp(rng.normal(size=N),4200,7600)*(.5+.5*np.sign(np.sin(2*np.pi*13*tt)))*(.6+.4*np.sin(2*np.pi*.37*tt))+bp(rng.normal(size=N),2600,3600)*(np.sin(2*np.pi*4.2*tt)>.3)*.6
lay(ins,gate([(7.95,11.2,.028),(30.95,32.3,.05),(32.35,34.8,.085),(34.85,36.6,.045)],.2),-.2)
def bird(f,d=.18): t=T(d); return np.sin(2*np.pi*(f*t+f*.35*t*t/d))*np.sin(np.pi*t/d)*.12
for a,f,p in ((8.4,1500,-.5),(9.6,1750,.5),(10.6,1400,-.3),(32.6,1300,.6),(33.6,1650,-.6),(34.3,1250,.4)): add(fx,bird(f),a,.6,p); add(fx,bird(f*1.15),a+.24,.5,p)
# --- guns and tracer
def heavy(d,rate=7.5):
    x=np.zeros(int((d+.6)*SR))
    for a in np.arange(0,d,1/rate): t=T(.32); s=np.tanh((np.sin(2*np.pi*(72*t+18*np.exp(-t*30)))*np.exp(-t*16)+bp(rng.normal(size=len(t)),200,3800)*np.exp(-t*32)*1.2)*1.6)*.6; i=int((a+rng.uniform(0,.006))*SR); x[i:i+len(s)]+=s
    return x
def zip_(): t=T(.16); return bp(rng.normal(size=len(t)),1800,6500)*np.exp(-((t-.05)/.03)**2)*.7
add(fx,heavy(1.35,11),3.95,.62); 
for a,b,g,p in ((.4,1.0,.12,.5),(2.1,1.2,.13,-.5),(5.7,1.6,.17,.4),(22.2,1.0,.16,-.4),(29.7,1.1,.16,.3),(38.7,1.3,.14,-.4),(44.85,1.05,.09,.3),(46.35,.9,.08,-.3),(52.0,1.6,.22,.3)): add(fx,heavy(b,8),a,g,p)
for a in (.9,1.8,2.7,3.3,6.0,6.6,7.2,22.5,23.0,30.1,38.9,39.6,45.2,45.6,46.5,52.2,52.6,53.0,53.4): add(fx,zip_(),a,.42,rng.uniform(-.8,.8))
def flak(): return boom(.9,120)*.8
for q,g in ((.05,.25),(.22,.3),(.42,.34),(.60,.3),(1.0,.35)): add(fx,flak(),22.1+q,g,rng.uniform(-.6,.6))
add(fx,boom(1.8,60),22.1,.34); add(fx,boom(1.8,55),22.34,.34,.3)
for q in (.35,.8,1.3): add(fx,flak(),51.95+q,.42,rng.uniform(-.6,.6))
# --- the two hits
crack=lambda: (lambda t: bp(rng.normal(size=len(t)),300,9000)*np.exp(-t*60)*1.6)(T(.12))
def clang(f=310,d=.9): t=T(d); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(6+3*k))*g for k,g in ((1,.5),(2.32,.4),(3.9,.3),(5.7,.2)))
add(fx,boom(2.0,100),H1,1.25); add(fx,crack(),H1,1.6); add(fx,clang(210),H1,.6)
add(fx,boom(.8,110),H2,.75); add(fx,crack(),H2,1.9); add(fx,clang(330,.6),H2,.6); add(fx,crack(),H2+.16,.6,.4); add(fx,clang(420,.6),H2+.16,.35,.4)
add(fx,crack(),H2+1.05,.6); add(fx,clang(280,.6),H2+1.05,.3); add(fx,boom(.6,90),H2+1.05,.2); add(fx,clang(450,.4),H2+1.19,.15,-.4)
# --- fire on the jet
cr=bp(rng.normal(size=N)*(rng.random(N)>.9985)*13,500,5000)+bp(rng.normal(size=N),70,420)*.09; lay(cr,[(0,0),(23.3,0),(23.5,.4),(23.8,.6),(26.6,.5),(26.75,.25),(27.9,0),(75,0)])
# --- canopy, seat, parachute
add(fx,boom(.5,150),26.88,.5); t=T(.75); add(fx,bp(rng.normal(size=len(t)),200,5200)*np.interp(t,[0,.03,.45,.75],[0,1,.6,0])*.9,27.12,.85)
t=T(.5); add(fx,bp(rng.normal(size=len(t)),150,1600)*np.exp(-((t-.08)/.05)**2)*1.1,28.0,.8); 
for a in (28.45,28.95): add(fx,bp(noise_(.3),300,1600)*np.hanning(int(.3*SR))*.3,a,.4,.2)
# --- running in the brush, gun wheel, leaves
def step(): t=T(.12); return bp(rng.normal(size=len(t)),120,1400)*np.exp(-t*38)*.8
for i,a in enumerate(np.arange(30.95,32.25,.21)): add(fx,step(),a,.34,rng.uniform(-.5,.5))
for i in range(12): add(fx,step()*.6,35.0+i*.10,.30,.2)   # traverse ratchet
for a in (47.5,47.75,48.05,48.35): add(fx,bp(noise_(.4),1400,7000)*np.hanning(int(.4*SR))*.4,a,.55,rng.uniform(-.5,.5))
# --- the winch
t=T(4.6); win=(((np.cumsum(170+4*np.sin(2*np.pi*7*t))/SR)%1)*2-1); win=bp(win,150,1500)*.16*np.interp(t,[0,.1,4.4,4.6],[0,1,1,0]); add(fx,win[:int(2.2*SR)]*np.interp(T(2.2),[0,.08,2.1,2.2],[0,1,1,0]),42.55,.8); add(fx,win[:int(2.2*SR)]*1.12*np.interp(T(2.2),[0,.08,2.1,2.2],[0,1,1,0]),47.4,.55)
add(fx,clang(520,.3),42.55,.12)
# --- the photograph
for a,g in ((SH-.02,1.0),(SH+.07,.8)): t=T(.05); add(fx,bp(rng.normal(size=len(t)),900,8000)*np.exp(-t*110)*1.3,a,g)
t=T(.3); add(fx,bp(rng.normal(size=len(t)),1500,8000)*np.exp(-((t-.12)/.05)**2)*.30,SH+.2,.8)
def bell(f,d=1.5): t=T(d); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(2+k))*g for k,g in ((1,.5),(2.76,.3),(5.4,.15)))
add(fx,bell(1760,1.6),59.35,.10,-.3); add(fx,bell(1976,1.6),59.6,.09,.3); add(fx,bell(2100,1.6),61.3,.10)
for a in (65.7,66.5,67.2): add(fx,bp(noise_(.2),2200,7500)*np.hanning(int(.2*SR))*.25,a,.5,.3)   # pencil, paper
for c in [S[k] for k in S if k not in('s10b','s20b','s12','s21','s26')]: add(fx,whoosh(.36),c-.24,.20)
# --- score: a low drone and a plucked figure that climbs; it stops under the parachute and after the escape
pad(A['Dm'],0,3.7,.28,520); pad(A['Am'],3.8,7.7,.30,620)
pad(A['F'],7.9,11.2,.24,800); pad(A['C'],11.3,13.6,.24,800); pad(A['G'],13.7,16.3,.24,850)
pad(A['Dm'],16.42,20.3,.26,650); pad(A['Am'],20.4,23.2,.30,750); pad(A['Dm'],23.8,26.6,.24,420)
pad(A['E'],30.9,32.3,.22,420); pad(A['Am'],32.4,34.7,.18,380); pad(A['E'],34.8,37.3,.28,560)
pad(A['Am'],37.4,40.2,.32,800); pad(A['F'],40.3,42.4,.30,800); pad(A['Dm'],42.5,45.9,.26,520); pad(A['Am'],47.4,49.6,.26,700); pad(A['F'],49.65,51.9,.30,800); pad(A['G'],51.95,53.6,.34,1000)
for ch,a,b in (('C',57.3,59.2),('F',59.2,61.1),('C',61.15,62.6),('G',62.7,65.1),('Am',65.2,67.7),('F',67.8,70.7),('C',70.8,73.6)): pad(A[ch],a,b,.26,900)
for n,a in ((293.7,8.0),(349.2,8.7),(440,9.5),(523.25,10.4),(392,11.4),(329.6,12.2),(392,13.0),(293.7,13.8),(392,14.5),(493.9,15.3),(440,47.45),(523.25,48.0),(659.3,48.6),(783.99,49.2),(523.25,57.35),(392,58.1),(659.3,58.7),(440,59.3),(698.5,60.2),(523.25,61.2),(783.99,61.9),(587.3,62.8),(493.9,63.7),(392,64.5),(440,65.3),(523.25,66.2),(659.3,67.0),(349.2,67.9),(440,68.7),(523.25,69.6),(392,70.85),(523.25,71.7),(659.3,72.5),(783.99,73.4)): add(mu,pluck(n,2.6),a,.38,rng.uniform(-.3,.3))
def pulse(a,b,bpm,g,f=36.7*1.5):
    k=0
    while a<b: add(mu,bp(np.tanh(tick(f)*3),None,900),a,g*(1.35 if k%4==0 else .8)); a+=60/bpm/2; k+=1
pulse(.1,7.6,100,.20); pulse(16.5,23.1,104,.24); pulse(37.4,45.8,108,.30); pulse(49.7,53.5,116,.34)
for a in (32.6,33.5,34.4): add(mu,tick(46),a,.8); add(mu,tick(43),a+.2,.5)
