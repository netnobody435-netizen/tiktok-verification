"""Carl Parlatore: the bait. One tree, one crater, and what comes to it."""
import random
from lp import *
SLUG='parlatore'; FPS=30; END=75.0; PCT=67
VOICE='am_michael'; SPEED=1.15
SAY={'September 3rd, 1968':'September third, nineteen sixty-eight','F-4':'F four','Parlatore':'Parla torey','330':'three hundred and thirty'}
L=[
("s01","He's hanging in a tree. Someone is shooting at him.",0.2),
("s02","And they keep missing.",0.4),
("s03","He thinks he knows why. He's the bait.",0.4),
("s04","September 3rd, 1968. South Vietnam.",0.25),
("s05","Lieutenant Carl Parlatore flies in the back seat of an F-4 Phantom.",0.3),
("s06","A Special Forces camp is under siege.",0.2),
("s07","A hidden gun is hitting the supply planes. For hours, nobody can find it.",0.4),
("s08","On their first pass, the gun finds them.",1.0),
("s09","The jet rolls out of control. Both men eject.",0.75),
("s10","He wakes up in a tree, above a bomb crater.",0.4),
("s11","His shoulder is broken. So is his knee.",0.3),
("s12","With one good arm, he calls for help.",0.4),
("s13","But who flies into a trap?",0.5),
("s14","An Army helicopter does. It hovers over the crater.",0.3),
("s15","Two of the crew jump out, and get him down.",0.3),
("s16","They're carrying him back when the guns open up.",0.3),
("s17","The helicopter falls, almost on top of him.",1.1),
("s18","It rolls right. If it rolls left, he's dead.",0.5),
("s19","Now the sky fills with American aircraft.",0.35),
("s20","And one tiny helicopter lands in the crater.",0.35),
("s21","It takes him out. Others come for the crew.",0.3),
("s22","They all live. So does the pilot from the front seat.",0.5),
("s23","Seven months later, he's flying again. This time, in the front.",0.35),
("s24","He flies over 330 combat missions, and retires a colonel.",0.45),
("s26","Maybe he was the bait.",0.4),
("s27","They came for him anyway.",1.4),
]
T={'s01':(0,2.66),'s02':(2.66,3.95),'s03':(3.95,6.3),'s04':(6.3,9.75),'s05':(9.75,12.1),'s05b':(12.1,14.25),'s06':(14.25,16.4),'s07':(16.4,18.85),'s07b':(18.85,21.1),'s08':(21.1,22.3),'s08b':(22.3,24.2),'s09':(24.2,25.75),'s09b':(25.75,27.75),
   's10':(27.75,29.1),'s10b':(29.1,30.45),'s11':(30.45,32.95),'s12':(32.95,35.15),'s13':(35.15,36.95),'s14':(36.95,38.6),'s14b':(38.6,40.3),'s15':(40.3,41.55),'s15b':(41.55,42.75),'s16':(42.75,45.15),'s17':(45.15,46.55),'s17b':(46.55,48.75),'s18':(48.75,51.55),
   's19':(51.55,54.05),'s20':(54.05,56.75),'s21':(56.75,57.95),'s21b':(57.95,59.35),'s22':(59.35,60.75),'s22b':(60.75,62.5),'s23':(62.5,64.5),'s23b':(64.5,66.3),'s24':(66.3,68.9),'s24b':(68.9,71.1),'s26':(71.1,72.55),'s27':(72.55,75.0)}
HIT1=23.5; HIT2=47.6
_reset=reset
def reset(look):   # contact shadow only in the wide shots; flat facets stop after 2 rays, edges get 4
    s=_reset({**look,'ao':look.get('ao',0) if look.get('ao',0)>.5 else 0}); c=s.cycles; c.use_adaptive_sampling=True; c.adaptive_min_samples=2; c.adaptive_threshold=.02; return s
import importlib.util as _iu
def lib(n):   # models already built for earlier films
    k='_lib_'+n.replace('-','_')
    if k not in globals():
        sp=_iu.spec_from_file_location(k,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..',n,'story.py')); m=_iu.module_from_spec(sp); sp.loader.exec_module(m); globals()[k]=m
    return globals()[k]
def on(o,f): ANIM.append((o,f))
def moves(o,loc=None,rot=None): on(o,lambda t:(loc and setattr(o,'location',loc(t)),rot and setattr(o,'rotation_euler',rot(t))))
def at(n,x): return x-T[n][0]   # film time -> shot time
def join(J,f): on(J['body'],lambda t:f(t)); [on(J[n],lambda t:None) for n in ('root','head','armL','armR','foreL','foreR','legL','legR','shinL','shinR')]
SUIT='#66704a'; SKC='#dba27b'; HRC='#3c2a1d'; ODH='#59623f'; SKS=('#c98f68','#e0ae88','#8a5a3c','#d9a27c')
# ---------------------------------------------------------------- looks: a blue humid day in the air, late gold at the crater, evening at the end
AIR=dict(sun=(-.55,-.45,.62),sunc='#fff0cf',sunp=2.7,amb_up='#a9c4d8',amb_dn='#6f7a62',fog='#d7e2cc',fogd=700,sky_top='#3f86c0',sky_hor='#e9ead0',sky_bot='#d7e2cc',ao=2)
PIT=dict(sun=(-.52,-.55,.86),sunc='#ffdca2',sunp=2.9,amb_up='#9dabc4',amb_dn='#7c6650',fog='#e6cb9c',fogd=170,sky_top='#6c94b8',sky_hor='#f7ddae',sky_bot='#e6cb9c',ao=.9)
NEAR={**PIT,'ao':.4}; WIDE={**PIT,'fogd':420}
DUST=dict(sun=(-.52,-.55,.86),sunc='#ffd49a',sunp=2.5,amb_up='#b6a68e',amb_dn='#8a6a4c',fog='#dcb584',fogd=60,sky_top='#c9a67a',sky_hor='#ecc896',sky_bot='#dcb584',ao=.9)
EVE=dict(sun=(-.50,.70,.27),sunc='#ffbd80',sunp=2.7,amb_up='#8f8ac0',amb_dn='#7c5862',fog='#f3ae82',fogd=420,sky_top='#3f4a86',sky_hor='#ffc68e',sky_bot='#f3ae82',ao=.9)
DAWN=dict(sun=(.62,-.45,.34),sunc='#ffcf98',sunp=2.7,amb_up='#9aa4cc',amb_dn='#83706c',fog='#e8c4a4',fogd=420,sky_top='#5b7fbc',sky_hor='#ffd9a8',sky_bot='#e8c4a4',ao=.9)
# ---------------------------------------------------------------- aircraft
def f4(cols=SEA,seed=2,parent=None,load=True,burner=1,opened=False,crew=True):
    """McDonnell F-4C Phantom, nose +Y, real size in metres (17.7 long, 11.7 span). Drooped nose, two seats, wing tips bent up, tail planes bent down"""
    r=empty('F4',parent); M=[mat(c) for c in cols]; mi=camo_mi(seed); D,GL,ST=mat('#23262a'),mat('#8fb9c6'),mat('#7d7a72')
    st=_dense([(7.1,.50,.52,-.30),(6.2,.62,.66,-.20),(5.0,.72,.80,-.08),(3.0,.80,.92,.0),(1.0,.95,.95,-.02),(-2,1.0,.92,-.02),(-4.6,.95,.78,.05),(-6.0,.62,.50,.28),(-7.6,.28,.30,.50),(-8.7,.10,.14,.62)],2)
    loft([ring(*q,10) for q in st],M,mi,r,'fuselage'); loft([ring(9.0,.03,.03,-.50,10),ring(8.3,.26,.27,-.42,10),ring(7.1,.505,.525,-.30,10)],D,None,r,'radome'); loft([ring(7.9,.10,.09,-.80,6),ring(7.3,.17,.14,-.80,6),ring(6.0,.17,.12,-.80,6),ring(5.4,.05,.05,-.75,6)],M[3],None,r)
    if not opened: loft([ring(6.15,.16,.05,.44,8),ring(5.4,.44,.40,.62,8),ring(4.4,.48,.52,.74,8),ring(3.0,.48,.54,.78,8),ring(2.2,.44,.46,.78,8)],[GL,M[1]],lambda p:1 if p.normal.y<-.6 else 0,r,'canopy')
    if not opened: [loft([[(w*1.03*math.cos(a),y+d,z+h*1.03*math.sin(a)) for a in [pi*i/7 for i in range(8)]] for d in (-.05,.05)],M[1],None,r) for y,w,h,z in ((5.35,.445,.41,.62),(3.78,.48,.53,.76))]
    loft([ring(2.4,.44,.45,.78,8),ring(.5,.40,.40,.76,8),ring(-2,.30,.28,.72,8),ring(-5,.18,.16,.66,8)],M,mi,r,'spine')
    for sx in (1,-1):
        P=lambda y,x0,x1,z0,z1:[(sx*x0,y,z0),(sx*x1,y,z0+.12),(sx*x1,y,z1-.12),(sx*x0,y,z1)]
        loft([P(2.7,.86,1.36,-.62,.62),P(1.4,.80,1.48,-.76,.66),P(-2.5,.7,1.42,-.82,.52),P(-4.8,.5,1.22,-.74,.34),P(-6.0,.2,1.02,-.62,.20)],M,mi,r,'intake'); obj('mouth',[V(q)+V((0,.02,0)) for q in P(2.71,.90,1.32,-.54,.54)],[(0,1,2,3)],D,None,r); obj('ramp',[(sx*.82,3.6,-.52),(sx*.82,3.6,.52),(sx*.90,2.6,.56),(sx*.90,2.6,-.56)],[(0,1,2,3)],M[2],None,r)
        tube((sx*.56,-5.6,-.24),(sx*.56,-6.5,-.24),.50,.42,ST,r,10); disc(r,(sx*.56,-6.52,-.24),(0,-1,0),.36,mat('#ffb54a',1.2) if burner else D,10)
        if burner: f=empty('flame',r,(sx*.56,-6.5,-.24)); loft([[(a,0,b) for a,_,b in ring(0,.33,.33,0,8)],[(a,-1.3,b) for a,_,b in ring(0,.25,.25,0,8)],[(a,-3.3,b) for a,_,b in ring(0,.03,.03,0,8)]],mat('#ffa23c',1.1,.62),None,f); on(f,lambda t,f=f,sx=sx:setattr(f,'scale',(1,burner*(.86+.22*math.sin(t*61+sx)+.1*math.sin(t*37)),1)))
        _panel([(sx*1.0,2.0,-.62),(sx*1.0,-3.9,-.62),(sx*4.1,-4.55,-.58),(sx*4.1,-1.95,-.58)],(0,0,.13),M,r,mi); _panel([(sx*4.1,-1.60,-.57),(sx*4.1,-4.55,-.57),(sx*5.85,-4.95,-.12),(sx*5.85,-3.75,-.12)],(0,0,.07),M,r,mi)
        _panel([(sx*.35,-6.4,.38),(sx*.35,-8.2,.42),(sx*2.7,-9.0,-.55),(sx*2.7,-8.2,-.55)],(0,0,.06),M,r,mi)
        roundel_us(r,(sx*1.44,-1.2,-.05),(sx,0,.0),.33,(0,0,1))
        if load:
            loft([[(sx*3.3+a,y,-1.12+b) for a,_,b in ring(0,q,q,0,8)] for y,q in ((2.3,.03),(1.4,.24),(-.6,.30),(-2.6,.24),(-3.6,.04))],M[3],None,r,'tank'); box((.08,1.5,.4),M[3],r,(sx*3.3,-1.2,-.8))
            for x,z in ((1.55,-1.05),(1.95,-1.05),(1.75,-1.30)): loft([[(sx*x+a,yy,z+b) for a,_,b in ring(0,q,q,0,6)] for yy,q in ((1.5,.03),(1.1,.15),(-.1,.15),(-.6,.05))],mat('#56603f'),None,r,'bomb'); box((.30,.4,.03),mat('#56603f'),r,(sx*x,-.6,z))
    roundel_us(r,(-3.0,-2.4,-.40),(0,0,1),.62); _panel([(0,-4.2,.70),(0,-8.4,.70),(0,-9.35,2.75),(0,-8.05,2.75)],(.08,0,0),M,r,mi)
    if crew and not opened: [(ico(.17,mat('#efeadb'),r,(0,y,.88),1),box((.34,.12,.5),D,r,(0,y-.26,.82))) for y in (4.75,3.2)]
    return r
def loh(parent=None,crew=True,spin=1,door=True):
    """Hughes OH-6 (LOH-6 Cayuse): an egg with a glass nose, thin boom, V tail with a lower fin, four blades. Nose +Y, skids at z=0, 7 m long"""
    r=empty('loh',parent); G,G2,K,GL,IN=mat('#535f3b'),mat('#465131'),mat('#22252a'),mat('#93bccb'),mat('#2c3127')
    R=lambda y,w,z0,z1,n=12:[(w*math.cos(2*pi*(i+.5)/n),y,(z0+z1)/2+(z1-z0)/2*math.sin(2*pi*(i+.5)/n)) for i in range(n)]
    loft([R(1.62,.10,.85,1.05),R(1.42,.42,.60,1.35),R(1.05,.62,.48,1.68),R(.55,.70,.44,1.90)],[GL,G],lambda p:1 if p.normal.z<-.55 else 0,r,'bubble')
    q=[R(.55,.70,.44,1.90),R(.45,.71,.44,1.92)]; loft(q,G,None,r); loft([R(-.62,.70,.46,1.93),R(-1.2,.52,.62,1.80),R(-1.7,.24,.95,1.55),R(-1.95,.13,1.12,1.42)],[G,G2],lambda p:1 if p.normal.z<-.5 else 0,r,'aft')
    # cabin middle: floor, roof, open sides, one post
    loft([[(-.62,.46,.44),(.62,.46,.44),(.62,.46,.66),(-.62,.46,.66)],[(-.62,-.64,.46),(.62,-.64,.46),(.62,-.64,.66),(-.62,-.64,.66)]],[IN,G2],lambda p:1 if p.normal.z<.3 else 0,r); loft([[(-.60,.46,1.70),(.60,.46,1.70),(.30,.46,1.93),(-.30,.46,1.93)],[(-.60,-.64,1.70),(.60,-.64,1.70),(.30,-.64,1.94),(-.30,-.64,1.94)]],G,None,r); box((1.1,.05,1.1),IN,r,(0,-.60,1.15))
    for sx in (1,-1):
        box((.05,.09,1.15),G,r,(sx*.67,.42,1.17)); tube((sx*.76,1.25,.04),(sx*.76,-1.0,.04),.035,.035,K,r,6); tube((sx*.76,1.25,.04),(sx*.76,1.55,.17),.035,.03,K,r,6)
        for y in (.70,-.45): tube((sx*.76,y,.05),(sx*.42,y,.56),.035,.045,G2,r,5)
    loft([ring(-1.9,.13,.15,1.27,8),ring(-4.55,.07,.08,1.40,8)],G,None,r,'boom'); _panel([(0,-4.2,1.42),(0,-4.65,1.42),(.62,-5.0,2.25),(.62,-4.65,2.25)],(.02,0,.02),[G],r); _panel([(0,-4.2,1.38),(0,-4.6,1.38),(0,-4.85,.66),(0,-4.5,.66)],(.03,0,0),[G],r); _panel([(0,-4.25,1.44),(0,-4.6,1.44),(-.75,-4.75,1.85),(-.75,-4.45,1.85)],(0,0,.02),[G],r)
    tube((0,-.05,1.9),(0,-.05,2.18),.13,.08,K,r,7); m=empty('rotor',r,(0,-.05,2.2)); tr=empty('tailrotor',r,(-.14,-4.4,1.42))
    for i in range(4): a=pi*i/2; c,q_=math.cos(a),math.sin(a); obj('blade',[(c*.15-q_*.08,q_*.15+c*.08,0),(c*.15+q_*.08,q_*.15-c*.08,0),(c*4.0+q_*.085,q_*4.0-c*.085,.10),(c*4.0-q_*.085,q_*4.0+c*.085,.10)],[(0,1,2,3)],K,None,m)
    if spin: d=disc(r,(0,-.05,2.24),(0,0,1),4.0,mat('#c9cfc0',.8,.07),28); d.visible_shadow=False; td=disc(r,(-.15,-4.4,1.42),(1,0,0),.64,mat('#c9cfc0',.9,.16),14); td.visible_shadow=False
    box((.03,.10,1.24),K,tr); on(m,lambda t:setattr(m,'rotation_euler',(0,0,23*spin*t+.4))); on(tr,lambda t:setattr(tr,'rotation_euler',(41*spin*t,0,0)))
    if crew:
        for sx in (1,-1): p=empty('pilot',r,(sx*.29,.62,.70)); loft([ring_z(0,.17,.13),ring_z(.36,.19,.13),ring_z(.46,.09,.07)],mat('#5a6440'),None,p); ico(.12,mat(SKS[1]),p,(0,.02,.58),1); ico(.15,mat(ODH),p,(0,-.01,.63),2)
    return r
def spinner(h,fn,discs=lambda t:1):
    """replace a helicopter's rotor turning by fn(t) (angle); discs(t)=0 hides the blur"""
    rs=[c for c in h.children if c.name.startswith(('rotor','tailrotor'))]; ANIM[:]=[a for a in ANIM if a[0] not in rs]
    for c in rs:
        if c.name.startswith('rotor'): on(c,lambda t,c=c:setattr(c,'rotation_euler',(0,0,fn(t))))
        else: on(c,lambda t,c=c:setattr(c,'rotation_euler',(1.4*fn(t),0,0)))
    for c in h.children:
        if c.name.startswith('disc') and len(c.data.vertices)>=20: on(c,lambda t,c=c:setattr(c,'scale',(1,1,1) if discs(t) else (.0001,)*3))
    return rs
def hu(**k): return lib('nadal').huey(**{'text':False,**k})
def caribou(parent=None,cols=SEA):
    """twin-engine supply plane: high wing, blunt nose, tail swept up over a rear door. Nose +Y"""
    r=empty('caribou',parent); M=[mat(c) for c in cols]; mi=camo_mi(4,3.2,-.5); D,GL=mat('#23262a'),mat('#8fb9c6')
    loft([_rg(q,10) for q in _dense([(9.6,.30,.35,-.5),(9.0,.85,.90,-.25),(7.6,1.10,1.30,.0),(3,1.15,1.40,.05),(-3,1.15,1.40,.05),(-6,.85,1.05,.45),(-10.5,.32,.45,1.25)],2)],M,mi,r); loft([ring(8.95,.55,.12,.62,8),ring(8.3,.80,.42,.86,8),ring(7.3,.70,.36,1.05,8)],GL,None,r); quads([((sx*1.17,4.5-i*1.4,.35),(0,.22,0),(0,0,.25)) for i in range(6) for sx in (1,-1)],D,r)
    for sx in (1,-1):
        _panel([(sx*.4,2.9,1.45),(sx*.4,-.2,1.45),(sx*5.2,-.1,1.15),(sx*5.2,2.7,1.15)],(0,0,.24),M,r,mi); _panel([(sx*5.2,2.7,1.15),(sx*5.2,-.1,1.15),(sx*14.4,.5,1.75),(sx*14.4,1.9,1.75)],(0,0,.18),M,r,mi)
        loft([[(sx*4.4+a,y,1.05+b) for a,_,b in ring(0,q,q*1.1,0,9)] for y,q in ((5.0,.55),(4.4,.78),(2.0,.75),(-1.4,.25))],[M[1],D],lambda p:1 if p.normal.y>.9 else 0,r); prop(r,(sx*4.4,5.1,1.05),2.0)
        _panel([(sx*.1,-9.4,4.6),(sx*.1,-11.2,4.6),(sx*5.2,-11.1,4.7),(sx*5.2,-9.9,4.7)],(0,0,.09),M,r,mi); tube((sx*4.4,1.3,.6),(sx*4.4,1.3,-1.6),.12,.12,D,r,5); tube((sx*4.1,1.3,-1.7),(sx*4.7,1.3,-1.7),.52,.52,D,r,9); roundel_us(r,(sx*1.10,-3.9,.45),(sx,-.12,0),.5,(0,0,1))
    _panel([(0,-7.6,1.6),(0,-10.9,1.5),(0,-11.4,4.9),(0,-9.4,4.9)],(.14,0,0),M,r,mi); tube((0,7.4,-1.2),(0,7.4,-1.9),.08,.08,D,r,5); tube((-.2,7.4,-1.95),(.2,7.4,-1.95),.36,.36,D,r,8); return r
def birddog(parent=None):
    """small single-engine observation plane, pale grey, high wing on struts"""
    r=empty('birddog',parent); G,G2,D,GL=mat('#b9bfb8'),mat('#9da49d'),mat('#23262a'),mat('#8fb9c6')
    loft([ring(*q,8) for q in ((3.2,.30,.32),(2.9,.46,.46),(1.6,.48,.55,.05),(-.8,.42,.55,.1),(-4.4,.10,.16,.3))],[G,G2],lambda p:1 if p.normal.z<-.4 else 0,r); loft([ring(1.7,.40,.08,.62,8),ring(1.2,.43,.42,.75,8),ring(-.9,.36,.36,.72,8),ring(-1.7,.16,.08,.55,8)],GL,None,r)
    for sx in (1,-1): _panel([(0,1.3,1.18),(0,-.35,1.18),(sx*5.5,-.2,1.30),(sx*5.5,1.0,1.30)],(0,0,.10),[G],r); tube((sx*.45,.6,-.2),(sx*2.7,.5,1.18),.04,.04,G2,r,5); _panel([(0,-3.6,.35),(0,-4.6,.35),(sx*1.6,-4.6,.38),(sx*1.6,-4.0,.38)],(0,0,.05),[G],r); tube((sx*.4,1.3,-.4),(sx*1.0,1.3,-1.2),.05,.04,D,r,5); tube((sx*.92,1.3,-1.2),(sx*1.08,1.3,-1.2),.2,.2,D,r,8); roundel_us(r,(sx*3.9,.4,1.40),(0,0,1),.42)
    _panel([(0,-3.5,.45),(0,-4.7,.4),(0,-4.9,1.7),(0,-4.3,1.75)],(.05,0,0),[G],r); prop(r,(0,3.25,0),1.15,2); return r
# ---------------------------------------------------------------- the place: one crater, one tree
RC,RB,DP=12.0,5.5,3.2; TREE=V((-12.9,1.5,0)); PIV=V((-9.2,.6,10.2)); FEET=3.6
def zg(x,y):
    d=math.hypot(x,y); a=math.atan2(y,x); d*=1+.05*math.sin(a*3+1)+.03*math.sin(a*7)
    k=max(0,min(1,(d-RB)/(RC-RB))); z=-DP+(DP+.8)*k*k*(3-2*k)
    if d>RC: q=min(1,(d-RC)/4.5); z=.8*(1-q*q*(3-2*q))
    return z+.10*noise.noise(V((x*.7,y*.7,3)))
def place(look,cam=None,trees=True,grass=1500,seed=3,hz=(11,17),r0=19,far=True,fl=(),flon=lambda t:1):
    """crater at the origin, tree on its west rim. cam=(x,y): keep that side open"""
    s=reset(look); rd=random.Random(seed); n=78; S=44; vs=[];fs=[]
    for j in range(n+1):
        for i in range(n+1): x,y=(i/n-.5)*S+rd.uniform(-.17,.17),(j/n-.5)*S+rd.uniform(-.17,.17); vs.append((x,y,zg(x,y)))
    for j in range(n):
        for i in range(n): a=j*(n+1)+i; q=(a,a+1,a+n+2,a+n+1); fs+=[(q[0],q[1],q[2]),(q[0],q[2],q[3])] if (i+j)%2 else [(q[0],q[1],q[3]),(q[1],q[2],q[3])]
    C=[mat(c) for c in ('#7c4630','#8c5138','#9c6040','#b07a50','#8a8a4c','#7d8246')]
    def mi(p):
        c=p.center; d=math.hypot(c.x,c.y)+1.6*noise.noise(V((c.x*.5,c.y*.5,1))); 
        if d<RB*.8: return rd.randrange(2)
        if d<RC-.8: return 1+rd.randrange(2)
        if d<RC+2.6: return 2+rd.randrange(2)
        return 4+rd.randrange(2)
    obj('crater',vs,fs,C,mi); outer(S/2-.6)
    for i in range(46):   # clods thrown out of the hole
        a=rd.uniform(0,6.28); q=rd.uniform(5,17); x,y=q*math.cos(a),q*math.sin(a); ico(rd.uniform(.10,.34),C[rd.randrange(3)],None,(x,y,zg(x,y)+.05),1,.2,seed=i)
    for i,(x,y,h) in enumerate(((13.8,6.5,2.6),(9.5,12.4,3.6),(15.2,-3.5,1.9),(3.2,15.4,4.4))):   # snapped trunks
        z=zg(x,y)-.3; t=V((x+rd.uniform(-.4,.4),y+rd.uniform(-.4,.4),z+h)); tube((x,y,z),t,.30,.22,mat('#5a4634'),None,7); [tube(t,t+V((rd.uniform(-.2,.2),rd.uniform(-.2,.2),rd.uniform(.4,.9))),.09,.01,mat('#c79a62'),None,4) for _ in range(3)]
    for a,b in (((8,13.5,.6),(14.5,10.0,.9)),): tube(a,b,.32,.2,mat('#5f4a37'),None,7)
    ca=math.atan2(cam[1],cam[0]) if cam else None
    def skip(x,y):
        d=math.hypot(x,y)
        if d<r0+1.5*math.sin(math.atan2(y,x)*5): return True
        return ca is not None and abs((math.atan2(y,x)-ca+pi)%(2*pi)-pi)<.62
    if trees:
        canopy(jungle_kit(n=6,seed=seed),(-62,62),(-40,72),5.2 if far else 6,hz,seed,None,-.5,skip)
        for i in range(120):   # undergrowth that closes the foot of the wall
            a=rd.uniform(0,6.28); q=rd.uniform(r0+.5,r0+4); x,y=q*math.cos(a),q*math.sin(a)
            if skip(x,y): continue
            ico(rd.uniform(1.0,2.1),mat(rd.choice(JGREEN)),None,(x,y,rd.uniform(.2,1.4)),1,.16,(1.2,1,.85),i)
    if grass: tallgrass(grass,-24,24,-26,22,.7,seed,skip=lambda x,y:math.hypot(x,y)<RC+1.2,w=.05)
    bigtree(); 
    if fl: lib('nadal').flashes(fl,3,9,flon,.34)
    return s
def outer(h):   # everything beyond the square with the crater in it
    rd=random.Random(2); R=[]; N_=8
    for q in (h,h+9,h+24,h+60,h+180,h+600):
        P=[]
        for a,b in (((-1,-1),(1,-1)),((1,-1),(1,1)),((1,1),(-1,1)),((-1,1),(-1,-1))):
            for i in range(N_): u=i/N_; P.append((q*(a[0]+(b[0]-a[0])*u),q*(a[1]+(b[1]-a[1])*u),-.06+(rd.uniform(-.2,.2) if q>h else 0)))
        R.append(P)
    n=4*N_; vs=[v for P in R for v in P]; fs=[]
    for k in range(len(R)-1):
        for i in range(n): a,b,c,d=k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i; fs+=[(a,b,c),(a,c,d)]
    obj('outer',vs,fs,[mat(c) for c in ('#6f7a40','#7d8648','#66723c')],lambda p:rd.randrange(3))
def bigtree():
    B=[mat('#6b5642'),mat('#7a644c'),mat('#5c4a39')]; b=V((TREE.x,TREE.y,zg(TREE.x,TREE.y)-.4)); P=[b,V((-12.7,1.5,4.6)),V((-12.2,1.3,8.6)),V((-12.6,1.7,12.6)),V((-12.2,2.1,15.6))]; R=(.62,.46,.38,.26,.12)
    for i in range(4): tube(P[i],P[i+1],R[i],R[i+1],B[i%2],None,8)
    for a in range(5): q=2*pi*a/5; obj('root',[b+V((0,0,1.9)),b+V((1.5*math.cos(q),1.5*math.sin(q),.0)),b+V((.3*math.cos(q+1.5),.3*math.sin(q+1.5),.2))],[(0,1,2)],B[2])
    L=[(P[2],V((-10.6,.9,9.7)),.26,.18),(V((-10.6,.9,9.7)),V((-8.6,.5,10.45)),.18,.12),(V((-8.6,.5,10.45)),V((-7.1,.1,11.5)),.12,.04),(V((-10.6,.9,9.7)),V((-9.6,2.3,11.2)),.12,.04),(P[1],V((-14.9,.4,6.8)),.16,.06),(P[3],V((-15.6,2.6,14.8)),.2,.08),(P[3],V((-10.2,3.0,14.6)),.18,.07),(P[2],V((-13.8,-1.4,10.6)),.15,.05),(P[1],V((-11.7,.9,5.5)),.13,.09)]
    for a,c,r0,r1 in L: tube(a,c,r0,r1,B[1],None,6)
    rd=random.Random(5)
    for c,r in ((P[4],1.9),(V((-15.6,2.6,15)),1.7),(V((-10.2,3.0,15)),1.7),(V((-13.0,3.4,14)),1.5),(V((-13.9,-1.6,11)),1.1),(V((-15,.3,7.2)),.9),(V((-9.4,2.6,11.7)),.85),(V((-7.0,.1,11.8)),.55)):
        for k in range(3): ico(r*rd.uniform(.5,.78),mat(rd.choice(JGREEN)),None,V(c)+V((rd.uniform(-.7,.7),rd.uniform(-.7,.7),rd.uniform(-.3,.45)))*r,1,.17,(1.1,1.1,.7),rd.randrange(999))
CH=('#e8e0cc','#c9793a','#c9b88e','#6f7f52')
def silk(torn=True):   # the parachute, thrown over the limb
    rd=random.Random(8); n=9
    for side in (1,-1):
        for i in range(n):
            u,w=i/n,(i+1)/n; a,b=V((-11.0,1.0,9.98)).lerp(V((-7.7,.35,11.05)),u),V((-11.0,1.0,9.98)).lerp(V((-7.7,.35,11.05)),w); d=lambda q,k:V((.06*math.sin(q*23),side*(.45+.30*k+.14*math.sin(q*17+side)),-k*(1.2+.9*math.sin(q*9+side)**2)))
            obj('silk',[a,b,b+d(w,.55),a+d(u,.55),b+d(w,1.0),a+d(u,1.0),(a+b)/2+d((u+w)/2,1.30)],[(0,1,2,3),(3,2,4,5),(5,4,6)],[mat(CH[(i//2+(side<0))%4])])
def flyman(parent=None,loc=(0,0,0),rot=0,helmet=None,radio=False,harness=True):
    """him: bare head, the slipstream took helmet and gloves"""
    J=flyer(SUIT,SKC,HRC,helmet,parent,loc,rot); hd=J['head']
    if radio: J['radio']=radio_(J['foreL'])
    return J
def radio_(par,loc=(0,.035,-.33),k=1):
    e=empty('radio',par,loc); e.scale=(k,)*3; box((.075,.05,.15),mat('#4b5237'),e); box((.05,.012,.05),mat('#23262a'),e,(0,.028,.03)); tube((.02,0,.07),(.02,0,.44),.007,.005,mat('#c9cdc8'),e,5); box((.015,.02,.03),mat('#d9a52c'),e,(-.045,0,.02)); return e
def hanging(swing=lambda t:(.05*math.sin(t*1.5),.07*math.sin(t*1.15+.6),.25*math.sin(t*.7)),radio=False,rot=pi+.45,drop=lambda t:0):
    """returns J, pivot. Lines run from the limb to his shoulders"""
    p=empty('piv',None,PIV); moves(p,None,lambda t:(swing(t)[0],swing(t)[1],0)); e=empty('tw',p); L0=PIV.z-FEET; moves(e,lambda t:(0,0,-L0-drop(t)),lambda t:(0,0,rot+swing(t)[2])); J=flyman(e,radio=radio); W=mat('#d9d2be'); X=[]
    for sx in (1,-1):
        for i in range(4): o=tube((0,0,0),(0,0,1),.011,.011,W,p,4,'line'); X.append((o,V(((i-1.5)*.62,(.32 if i%2 else -.32),.55+.12*i)),V((sx*.13,0,1.60))))
        tube((sx*.13,0,1.60),(sx*.15,0,1.36),.022,.022,mat('#cfc6a4'),e,4)
    for o,a,b in X:
        o.rotation_mode='QUATERNION'
        def fn(t,o=o,a=a,b=b): q=Euler((0,0,rot+swing(t)[2])).to_matrix()@b+V((0,0,-L0-drop(t))); d=a-q; o.location=q; o.rotation_quaternion=d.to_track_quat('Z','Y'); o.scale=(1,1,d.length)
        on(o,fn)
    silk(); return J,p
def hurt(J,t,head=(.30,0,.0)):   # right arm and right knee do not work
    pose(J,body=(.05,.05,0),head=head,armR=(.04,.05,0),foreR=(.10,0,0),legL=(.22+.05*math.sin(t*1.7),0,0),shinL=(-.35,0,0),legR=(.06,0,-.06),shinR=(-.14,0,.0))
def dmat(c):   # soft two-tone dust: bright ambient, so the shaded side stays light
    k=('d',c)
    if k not in MATS:
        q=dict(LOOK); m=MATS.pop((c,0,1,True),None); LOOK.update(amb_up='#fff6ea',amb_dn='#d9c2ae',ao=0); MATS[k]=mat(c); MATS.pop((c,0,1,True)); LOOK.clear(); LOOK.update(q); MATS.update({(c,0,1,True):m} if m else {})
    return MATS[k]
def dust(*a,**k):
    q=set(bpy.data.objects); puffs(*a,**k); C=[dmat(c) for c in ('#9c7452','#a57c59','#946b4a','#ad8563')]
    for i,o in enumerate([o for o in bpy.data.objects if o not in q]): o.data.materials[0]=C[i%4]; o.visible_shadow=False
def shots_(src,dst,n=8,every=.2,seed=1,t0=0,t1=99,spread=1.2,col='#c8ff9a'): lib('nadal').tracers(src,dst,n,.26,every*.7,seed,col,spread,2.4,.05,t0,t1)
def chips(loc,t0,seed=1,n=12,sp=3.0,sz=.06,cols=('#d9b27c','#c59a62','#6b5a42')):
    rd=random.Random(seed)
    for i in range(n):
        o=box((sz*rd.uniform(.5,1.5),sz*.5,sz),mat(rd.choice(cols)),None); v=V((rd.uniform(-1,1),rd.uniform(-1.2,-.2),rd.uniform(-.2,1.2)))*sp
        on(o,lambda t,o=o,v=v,i=i:(setattr(o,'location',V(loc)+v*max(0,t-t0)+V((0,0,-4.9))*max(0,t-t0)**2),setattr(o,'rotation_euler',(9*t+i,7*t,i)),setattr(o,'scale',(1,1,1) if 0<=t-t0<.8 else (.0001,)*3)))
def leaves(box_,n=16,seed=2,v=.8,s=.09):
    rd=random.Random(seed); (x0,x1),(y0,y1),(z0,z1)=box_
    for i in range(n):
        o=box((s*1.4,s,.008),mat(rd.choice(('#8fae58','#6f9a48','#c2b860')))); a,b,q=rd.uniform(x0,x1),rd.uniform(y0,y1),rd.random()
        on(o,lambda t,o=o,a=a,b=b,q=q:(setattr(o,'location',(a+.5*math.sin(1.7*t+q*9),b,z1-(z1-z0)*((q+v*t/(z1-z0))%1))),setattr(o,'rotation_euler',(3*t+q*9,2.4*t,a))))
FL=[(-12,21,1.6),(-6,22,2.4),(1,22.5,1.4),(6,21.5,2.8),(12,20,1.7),(-17,17,2.0)]
HV=(15,-29,27)   # the high view, the same place each time
def high(s,k=lambda t:0,d=V((0,0,0)),tgt=V((-2.2,1.5,.6)),sh=lambda t:V((0,0,0)),lens=29): return lambda t:aim(s.camera,V(HV).lerp(tgt,k(t))+d*t+sh(t),tgt,lens,.0)
# ---------------------------------------------------------------- 1. the trap
def s01():
    s=place(NEAR,None,seed=3,fl=FL); J,p=hanging(); join(J,lambda t:hurt(J,t,(.30-.45*ease((t-.9)/.35),0,-.30*ease((t-1.25)/.3))))
    shots_([(-14,21,2.0),(-4,22,2.0),(4,21,2.4)],(-9.4,-1,5.6),9,.21,3,.1,9,2.6); [chips((-9.0+.5*i,.5,10.3-.2*i),q,i) for i,q in enumerate((.55,1.25,1.95))]; leaves(((-12,-6),(-2,2),(2,10)),14)
    return lambda t:aim(s.camera,V((-7.2+.35*t,-6.0+.30*t,3.3+.12*t))+shake(t,.05,4),V((-9.15,.6,4.15)),40,.05-.02*t)
def s02():   # past his shoulder, to the trees they shoot from
    s=place(NEAR,None,seed=3,fl=FL); J,p=hanging(rot=pi+.1); join(J,lambda t:(hurt(J,t,(.05,0,.75-.35*ease(t/.6)))))
    shots_([(-14,21,2.0),(-7,22,2.0),(-1,22,2.2)],(-8.3,-1.2,5.3),8,.17,5,0,9,.8); chips((-10.4,.9,9.6),.35,4,14); chips((-12.3,1.0,6.2),.80,5,16)
    return lambda t:aim(s.camera,V((-8.35+.12*t,-2.3,5.7))+shake(t,.05,9),V((-8.75,8,2.9)),26,-.03)
def s03():   # so small, so easy to see
    s=place(WIDE,HV[:2],seed=3,fl=FL,grass=1100); J,p=hanging(); join(J,lambda t:hurt(J,t)); shots_([(-14,21,2.0),(6,21,2.4)],(-8.6,-1,5.6),6,.42,3,0,9,1.6)
    A,B=V((-5.5,-9.5,8.2)),V(HV); return lambda t:aim(s.camera,A.lerp(B,ease(t/2.5)**1.0),V((-9.0,.6,4.6)).lerp(V((-2.2,1.5,.6)),ease(t/2.5)),29,0)
# ---------------------------------------------------------------- 2. the hunt
def world(look,seed=6,v=0,far=True):
    s=reset(look); g=empty('world'); terrain(3200,120,26,170,('#4f7a40','#5b8748','#47703a','#669150','#7d9a52'),(0,600,-120),seed).parent=g; rd=random.Random(seed)
    strip(lambda y:60+70*math.sin(y/190),-600,1700,22,13,-108,mat('#9fbfbd'),g)
    if far: ridge(2100,150,'#8fa99a',3,4200,z=-120); ridge(2700,240,'#aabfb4',5,5200,z=-120)
    for i in range(26): cloud(rd.uniform(16,38),seed*50+i,g,(rd.uniform(-380,380),rd.uniform(60,1100),rd.uniform(-62,-26)),mat('#fbf5e6'),6,.4)
    moves(g,lambda t:(0,-v*t,0)); return s
def s04():
    s=world({**AIR,'fogd':1500,'ao':0},v=62)
    for i,(x,y,z) in enumerate(((0,34,0),(-15,52,2.0))): f=f4(seed=2+i,burner=0); moves(f,lambda t,x=x,y=y,z=z,i=i:V((x,y,z))+shake(t+i*3,.5,.6),lambda t,i=i:(.02,-.10+.05*math.sin(t*1.1+i),0))
    return lambda t:aim(s.camera,V((15-4.0*t,-7+2.0*t,8.5-1.3*t))+shake(t,.10,3),V((-4.0,36,-1.6)),37,.10-.05*t)
def tub(f,y,b=.92):
    """open cockpit frames, seat and rails round a bust at station y"""
    G,D,Y=mat('#5b6a4a'),mat('#2b2f33'),mat('#e0b02c')
    for yy,w,h in ((y+.80,.47,.78),(y-.62,.50,.72)):
        P=[(w*math.cos(a),yy,b+h*1.02*math.sin(a)) for a in [pi*i/8 for i in range(9)]]; [tube(a,b,.035,.035,G,f,5) for a,b in zip(P,P[1:])]
    for sx in (1,-1): tube((sx*.48,y+.95,b),(sx*.51,y-.8,b),.04,.04,G,f,5)
    box((.46,.14,1.1),D,f,(0,y-.36,b+.1)); box((.40,.18,.24),mat('#6b7057'),f,(0,y-.36,b+.66)); [tube((sx*.10,y-.30,b+.76),(sx*.10,y-.24,b+.86),.018,.018,Y,f,6) for sx in (1,-1)]; tube((-.10,y-.24,b+.86),(.10,y-.24,b+.86),.018,.018,Y,f,6)
def pilot(f,y,visor_up=True,mask=False,skin=SKC,hair=HRC,z=.52):
    A=lib('hackford'); e=empty('him',f,(0,y,z)); e.scale=(.90,)*3; b,h=A.aviator(e,helmet='#efeadb',visor_up=visor_up,mask=mask,skin=skin,hair=hair); return e,b,h
def s05():   # the back seat
    s=world({**AIR,'fogd':1700,'ao':0,'sun':(.45,.62,.55)},7,v=-55); f=f4(burner=0,opened=True,load=False); tub(f,3.2,.94); e,b,h=pilot(f,3.2,z=1.02); f.rotation_euler=(0,0,0); moves(f,lambda t:shake(t,.03,2),lambda t:(0,.05*math.sin(t*1.2),0))
    on(h,lambda t:setattr(h,'rotation_euler',(.02*math.sin(t*2),0,.50-.72*ease((t-.45)/.7))))
    return lambda t:aim(s.camera,V((.62-.18*t,5.75-.08*t,1.62))+shake(t,.012,8),V((.0,3.2,1.42)),38,.03)
def s05b():   # both helmets, then the jet drops a wing and goes
    s=world({**AIR,'fogd':1500,'ao':0,'sun':(-.6,-.30,.55)},9,v=70); f=f4(burner=.9); k=lambda t:ease((t-1.0)/1.1)
    moves(f,lambda t:V((.6+1.2*t-8*k(t),27+2.5*t+9*k(t),-.4-9.5*k(t)**2))+shake(t,.12,1),lambda t:(.02-.22*k(t),-.06-1.0*k(t),-.62+.25*k(t)))
    return lambda t:aim(s.camera,V((7.4-.6*t,8.5,2.7))+shake(t,.05,4),V((1.4+.6*t-5*k(t),27+2*t,-.4-6.6*k(t))),33,.05)
def camp(look):
    s=reset(look); terrain(1500,56,5,90,('#4f7a40','#5b8748','#47703a','#669150'),(0,300,-5),6); K=jungle_kit(top_only=True); R=mat('#a8623f'); R2=mat('#b97650'); W=mat('#b9a27a'); T_=mat('#9aa3a0')
    Q=[V((58*math.cos(a),58*math.sin(a),0)) for a in (pi/2,pi/2+2*pi/3,pi/2+4*pi/3)]; obj('red',[(84*math.cos(2*pi*i/18),84*math.sin(2*pi*i/18),.25) for i in range(18)],[tuple(range(18))],R2); quads([((118,20,.3),(9,0,0),(0,150,0))],R)
    canopy(K,(-190,210),(-60,330),13,(11,19),5,None,-6,skip=lambda x,y:math.hypot(x,y)<96 or (abs(x-118)<19 and -140<y<180))
    for a,b in zip(Q,Q[1:]+Q[:1]):
        d=(b-a); n=int(d.length/7); u=d.normalized(); w=V((-u.y,u.x,0)); L=d.length
        for k in range(n):
            p=a+d*(k+.5)/n+w*(1.5 if k%2 else -1.5); box((7.4,2.6,2.0),R,None,p+V((0,0,.9)),(0,0,math.atan2(u.y,u.x)+(.42 if k%2 else -.42)),.7)
        for off in (-13,-19):
            for k in range(26): p=a+d*(k-1.2)/23.5+w*off; tube(p,p+V((0,0,1.7)),.12,.12,mat('#4c4a42'),None,3)
            tube(a+w*off-u*4+V((0,0,1.5)),b+w*off+u*4+V((0,0,1.5)),.09,.09,mat('#6b6a60'),None,3)
    for q in Q: box((9,9,2.6),W,None,q+V((0,0,1.3)),(0,0,.4),.85); box((7,7,.6),mat('#8d7a58'),None,q+V((0,0,2.8)),(0,0,.4))
    rd=random.Random(2)
    for i,(x,y,r) in enumerate(((-16,6,.2),(-3,-8,.2),(12,4,-.3),(2,20,.1),(18,-12,.5),(-22,-14,-.4),(-6,32,.2))): box((11,5.4,2.4),W,None,(x,y,1.2),(0,0,r)); loft([[V((x,y,2.4))+Euler((0,0,r)).to_matrix()@V(q) for q in ((-6,-3.2,0),(6,-3.2,0),(6,3.2,0),(-6,3.2,0))],[V((x,y,4.2))+Euler((0,0,r)).to_matrix()@V(q) for q in ((-6,-.1,0),(6,-.1,0),(6,.1,0),(-6,.1,0))]],T_)
    tube((0,0,0),(0,0,17),.18,.1,mat('#6b6a60'),None,4)
    for i in range(26): a=rd.uniform(0,6.28); q=rd.uniform(20,95); r=rd.uniform(1.4,3.4); disc(None,(q*math.cos(a),q*math.sin(a),.34),(0,0,1),r,mat('#6d3c28'),9)
    return s
def s06():
    s=camp({**AIR,'fogd':620,'ao':2.5,'fog':'#dfdabc','sky_hor':'#eee2be'}); column((-24,30,1),64,7,24,3,lean=(.35,.1)); column((46,-20,1),50,5.5,20,5,lean=(.35,.1)); pixel_fx('explosions/dirt-explosion',(-46,-34,0),1.5,t0=.35,face=(.1,-1)); pixel_fx('explosions/dirt-explosion',(30,-52,0),1.4,t0=1.15,face=(.1,-1))
    return lambda t:aim(s.camera,V((-52+16*t,-128+7*t,96-5*t)),V((6,4,-2)),33,.09-.04*t)
def s07():   # a supply plane comes in, and has to pull away
    s=reset({**AIR,'fogd':520,'ao':2,'fog':'#dfdabc'}); terrain(1200,46,2.5,60,('#5b8748','#4f7a40','#6b9450'),(0,300,-3),6); quads([((0,120,.05),(11,0,0),(0,210,0))],mat('#b06a45')); quads([((sx*5,120,.07),(.5,0,0),(0,210,0)) for sx in (1,-1)],mat('#9a5c3c'))
    canopy(jungle_kit(top_only=True),(-90,90),(4,300),9,(10,16),4,None,-4,skip=lambda x,y:abs(x)<21); c=caribou(); k=lambda t:ease((t-.75)/1.5)
    moves(c,lambda t:V((1.0+13*k(t)**1.6,118-27*t,17-3.2*t*(1-k(t))+13*k(t)**1.5))+shake(t,.25+.4*(t>.55),3),lambda t:(-.05+.20*k(t)+.03*math.sin(t*5),.62*k(t)+.06*math.sin(t*4)*(t>.5),pi-.45*k(t)))
    tracers([(-24,70,7),(-26,84,7),(-23,60,7)],lambda t:V((1.0+19*k(t)**1.6,112-27*t,15+13*k(t)**1.5)),13,1.7,2.6,4,L=3.0,r=.09,on=lambda t:t>.25); Trail(c,(-4.4,-1.5,1.1),4,24,.55,20,seed=4,on=lambda t:1 if t>.62 else 0)
    return lambda t:aim(s.camera,V((-6.5+.6*t,14,5.2))+shake(t,.08+.12*(t>1.4),7),V((.5+9.5*k(t),110-20*t,14.5+10*k(t))),34,-.03)
def s07b():   # one small plane over all that green
    s=reset({**AIR,'fogd':900,'ao':2.2,'sun':(-.55,.35,.62)}); floor_=terrain(700,30,3,60,('#33502f','#3b5a34','#2e472b'),(0,0,0),3); canopy(jungle_kit(JGREEN+('#7da552',),7,2),(-78,78),(-95,105),7.0,(15,25),6)
    b=birddog(); b.scale=(1.5,)*3; a=lambda t:.9+.62*t; moves(b,lambda t:V((21*math.cos(a(t)),23*math.sin(a(t)),52)),lambda t:(0,-.42,a(t))); 
    return lambda t:aim(s.camera,V((4-1.2*t,-26+1.0*t,134-3*t)),V((0,3,20)),34,.25+.07*t)
def s08():   # it was there all the time
    s=reset({**NEAR,'fogd':60,'sun':(.25,.35,.9),'sunc':'#fff0c4','amb_up':'#93ad8c','amb_dn':'#5f6a4a','fog':'#a9bb88','sky_top':'#9cc3cf','sky_hor':'#d5e2c0','sky_bot':'#a9bb88'}); terrain(90,34,.6,8,('#5a4e30','#4d4a2c','#66583a'),(0,0,-.2),4); K=jungle_kit(n=6,seed=8); rd=random.Random(6)
    for i in range(58):
        a=rd.uniform(0,6.28); q=rd.uniform(6.5,26); x,y=q*math.cos(a),q*math.sin(a)
        if y<0 and abs(x)<4: continue
        if y>0 and abs(x)<1.6+y*.12: continue
        inst(rd.choice(K),(x,y,0),(0,0,i),(8,8,rd.uniform(9,16)))
    g,yw,el=aagun((0,0,0),0,twin=False,sweep=lambda t:(.75-.95*ease(t/.95),.50+.42*ease((t-.1)/.9))); B=Batch()
    for i in range(46): a=rd.uniform(0,6.28); q=rd.uniform(1.9,5.2); x,y=q*math.cos(a),q*math.sin(a); (y<0 and abs(x)<1.3) or leafy(B,(x,y,0),rd.uniform(.6,1.25),rd)
    for i in range(11): leafy(B,(rd.uniform(-1.0,1.0),rd.uniform(-1.2,.2),.75+rd.uniform(0,.25)),rd.uniform(.45,.75),rd)
    B.done(); [box((.7,.36,.24),mat(('#a08c62','#8f7d58')[i%2]),None,(1.9*math.cos(a),1.9*math.sin(a),.12+.24*(i%2)),(0,0,a+pi/2)) for i,a in enumerate([pi*k/9 for k in range(19)])]
    return lambda t:aim(s.camera,V((-1.7+.25*t,-3.9+.25*t,.75)),V((.05,1.0,1.75)),27,.03)
def s08b():
    h=at('s08b',HIT1); s=reset({**AIR,'fogd':520,'ao':2,'fog':'#d9dcbe'}); terrain(1200,46,2.5,60,('#5b8748','#4f7a40','#6b9450'),(0,300,-6),6); canopy(jungle_kit(top_only=True),(-120,70),(40,260),8.5,(10,17),4,None,-6); f=f4(burner=.9,seed=2,load=True)
    P=lambda t:V((-56+42*t,104-24*t,30-3.0*t+(3.5*(t-h)**2*4 if t>h else 0))); K=lambda t:math.exp(-max(0,t-h)*2.2)*(t>h)
    moves(f,lambda t:P(t)+shake(t,.15+1.1*K(t),13),lambda t:(-.05+(.42*ease((t-h)/.6) if t>h else 0),-.12+.35*K(t)*math.sin((t-h)*17)+(1.0*ease((t-h-.15)/.6) if t>h else 0),-2.02))
    tracers([(-10,40,6),(-9,41,6),(-11,39,6)],lambda t:P(t)+V((3,-1,0)),15,2.4,1.6,4,L=4.5,r=.11,on=lambda t:t>.45)
    for i,(dt,y) in enumerate(((0,1.6),(.13,-1.2),(.26,-4.2))):
        o=ico(.95,mat('#ffd878',1.3),f,(-.5,y,-.9),1,.3,seed=i); o.visible_shadow=False; on(o,lambda t,o=o,q=h+dt:setattr(o,'scale',(1.15-(t-q)*6,)*3 if q<=t<q+.15 else (.0001,)*3))
        for j in range(6): d=V((random.Random(i*9+j).uniform(-1,1),random.Random(i*7+j).uniform(-1,0),random.Random(i*5+j).uniform(-1,.6)))*11; o=box((.07,.5,.07),mat('#ffcf6a',1.25),f); o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Y','Z'); on(o,lambda t,o=o,d=d,q=h+dt,y=y:(setattr(o,'location',V((-.5,y,-.9))+d*max(0,t-q)),setattr(o,'scale',(1,)*3 if q<t<q+.35 else (.0001,)*3)))
    Trail(f,(-.4,-5.0,-.3),20,26,.7,26,seed=3,on=lambda t:1 if t>h+.1 else 0)
    return lambda t:aim(s.camera,V((-14+4*t,14,11))+shake(t,.06+.9*K(t),12),P(t)+V((3.5,0,-2.0)),33,.05)
def s09():   # the horizon goes round
    s=world({**AIR,'fogd':1300,'ao':0},9,v=90); f=f4(burner=0,load=False); moves(f,lambda t:V((1.2*math.sin(t*3),23+1.5*math.sin(t*2),.8*math.cos(t*4)))+shake(t,.5,5),lambda t:(.12+.16*math.sin(t*5),.5+4.4*t+.4*math.sin(t*6),.16*math.sin(t*4))); Trail(f,(-.4,-5.4,-.2),18,40,.62,28,seed=5,seglen=2.6)
    return lambda t:aim(s.camera,V((2.5,0,4.2))+shake(t,.35,8),V((0,24,-.4)),29,.2-.95*t)
def s09b():   # two canopies, two seats, then nothing but wind
    s=world({**AIR,'fogd':1300,'ao':0,'sun':(-.6,-.35,.5)},9,v=20); f=f4(burner=0,load=False,opened=True); R=lambda t:(.03,-.18-.9*t*t*.45,-pi/2+.30); F=lambda t:V((-9+13*t,32,2.0-2.6*t-2.2*t*t)); moves(f,F,R); Trail(f,(-.4,-5.4,-.2),22,34,.7,26,seed=5); D=mat('#3a4038'); Rm=Euler(R(0)).to_matrix()
    for i,(y,t0,side) in enumerate(((3.2,.30,-1),(4.75,.66,1))):
        q=empty('seat'); J=flyer(parent=q,loc=(0,.12,-.75)); pose(J,legL=1.35,legR=1.35,shinL=-1.3,shinR=-1.3,head=-.15); reach(J,'L',(-.13,.22,.72)); reach(J,'R',(.13,.22,.72)); box((.55,.12,1.35),D,q,(0,-.22,.30)); box((.5,.5,.14),D,q,(0,.1,-.05)); box((.36,.16,.24),mat('#6b7057'),q,(0,-.22,1.05)); q.scale=(1.35,)*3
        def S(t,y=y,t0=t0,side=side): u=max(0,t-t0); b=F(min(t,t0))+Euler(R(min(t,t0))).to_matrix()@V((0,y,.6)); return b+V((4.0*u,side*1.5*u-1.5*u,19*u-7.5*u*u))
        moves(q,S,lambda t,t0=t0,side=side:((-.05-1.1*max(0,t-t0))*(1-ease((t-t0-.65)/.35)),side*.5*max(0,t-t0)*(1-ease((t-t0-.65)/.35)),-pi/2+.3))
        fl=obj('jet',[(0,-.1,-2.6),(.24,.05,0),(-.24,.05,0),(0,.3,0),(0,-.25,0)],[(0,1,3),(0,3,2),(0,2,4),(0,4,1),(1,2,3)],mat('#ffd878',1.25),None,q,(0,0,-.15)); on(fl,lambda t,t0=t0,fl=fl:setattr(fl,'scale',(1.2,1.2,1+.3*math.sin(t*70)) if t0<t<t0+.45 else (.0001,)*3))
        c=loft([[(w*math.cos(a),yy,h*math.sin(a)) for a in [pi*k/6 for k in range(7)]] for yy,w,h in ((.8,.4,.42),(-.7,.48,.55))],mat('#9fc6cf')); moves(c,lambda t,y=y,t0=t0:F(t)+Rm@V((0,y,.85))+V((-15,-1,12))*max(0,t-t0+.16),lambda t,t0=t0:(7*max(0,t-t0+.16),3*max(0,t-t0+.16),-pi/2+.3))
        for k in range(10): o=ico(1,mat(('#efe6d2','#d9cdb6')[k%2]),None,sub=1,jit=.15,seed=k); t1=t0+k*.035; b=S(t1)-V((0,0,1.3)); on(o,lambda t,o=o,t1=t1,b=b:(setattr(o,'location',b),setattr(o,'scale',(max(.0001,(.3+.7*out((t-t1)/.5))*(1-ease((t-t1-.3)/.9))) if t>t1 else .0001,)*3)))
        C=empty('ch'); c9_chute(C); moves(C,lambda t,S=S,t0=t0:S(t)+V((0,0,1.6)),lambda t:(.5-.35*t,0,.4)); on(C.children[0],lambda t:None); on(C,lambda t,C=C,t0=t0:setattr(C,'scale',(max(.0001,ease((t-t0-.72)/.4)),)*2+(max(.0001,ease((t-t0-.60)/.25)),)))
    return lambda t:aim(s.camera,V((1,1-.6*t,2.0))+shake(t,.25*math.exp(-abs(t-.35)*3),12),V((-3.2+4.2*t,32,3.2+4.6*ease((t-.3)/1.1))),32,.04)
# ---------------------------------------------------------------- 3. the bait
def s10():   # from under his boots, up the lines to the silk
    s=place({**NEAR,'fogd':300},None,seed=3,grass=0); J,p=hanging(rot=pi+.5); join(J,lambda t:hurt(J,t,(.62-.50*ease((t-.45)/.45),0,.25-.3*ease((t-.6)/.5)))); leaves(((-11,-7.5),(-.8,2),(3,10)),16,3,.7,.10)
    return lambda t:aim(s.camera,V((-7.9-.10*t,-1.7+.08*t,2.2+.10*t)),V((-9.1,.55,5.0)),27,.30-.12*t)
def s10b():  # and then what is under him
    s=place({**PIT,'fogd':400,'sun':(-.45,-.3,.8)},None,seed=3); J,p=hanging(rot=pi/2-.3); join(J,lambda t:hurt(J,t,(.55,0,.1)))
    return lambda t:aim(s.camera,V((-9.75,-1.15,8.3+.45*t)),V((-8.75,.35,-.6)),25,.15+.08*t)
def s11():
    s=place(NEAR,None,seed=3); J,p=hanging(rot=pi+.25,swing=lambda t:(.03*math.sin(t*1.4),.035*math.sin(t*1.1),.10*math.sin(t*.8)))
    def fn(t):
        hurt(J,t,(.25+.12*ease((t-.2)/.4),0,-.35*ease((t-.25)/.4)+.55*ease((t-1.45)/.4))); a=.16*ease((t-.4)/.25)*(1-ease((t-.8)/.18)); J['armR'].rotation_euler=(.04+a,.05,0); reach(J,'L',V((-.30,.10,-.10)).lerp(V((.10,.21,.34)),ease((t-.75)/.4)),(-.7,-.2,-.7))
    join(J,fn); leaves(((-11,-7.5),(-2,2),(2,8)),10,4)
    return lambda t:aim(s.camera,V((-8.6-.10*t,-3.4+.12*t,4.9-.12*t)),V((-9.2,.6,4.38-.20*ease((t-1.2)/.8))),34,-.02)
def trim(h):   # a ragged hairline instead of the straight front of crop_hair
    for o in list(h.children):
        if o.name.startswith('box') and abs(o.location.z-.318)<.002: bpy.data.objects.remove(o)
    H=mat(HRC)
    for i,x in enumerate((-.105,-.065,-.022,.022,.065,.105)): y=.166-1.6*x*x; obj('lock',[(x-.030,y-.02,.345),(x+.030,y-.02,.345),(x+.012*(-1)**i,y+.004,.262+.012*(i%3)),(x,y-.05,.30)],[(0,1,2),(0,2,3),(1,2,3),(0,1,3)],H,None,h)
def s12():
    s=place({**NEAR,'fogd':120},None,seed=3); p=empty('sw',None,(-9.2,.6,4.75)); A=lib('hackford'); b,h=A.aviator(p,skin=SKC,hair=HRC); trim(h); p.rotation_euler=(0,0,pi+.15); p.scale=(.9,)*3; moves(p,None,lambda t:(.03*math.sin(t*1.5),.04*math.sin(t*1.1),pi+.15+.06*math.sin(t*.9)))
    for sx in (1,-1): tube((sx*.17,.10,.20),(sx*.12,.0,1.9),.024,.020,mat('#cfc6a4'),p,5)
    k=lambda t:ease((t-.15)/.5); F=empty('fa',p); tube((0,0,0),(.0,.0,-.55),.062,.085,mat(SUIT),F,7); H=empty('hand',F); ico(.075,mat(SKC),H,(0,0,.03),1,scale=(.95,1,1.15)); [tube((-.055+.036*i,.055,.015),(-.052+.036*i,.075,.085),.018,.016,mat(SKC),H,5) for i in range(4)]; radio_(H,(0,.03,.10),1.15)
    moves(F,lambda t:V((-.50,.34,-.62)).lerp(V((-.23,.33,.30)),k(t)),lambda t:(-.12,-.30+.12*k(t),.25)); on(h,lambda t:setattr(h,'rotation_euler',(.16-.26*k(t),.0,.28*k(t)-.45*ease((t-1.35)/.45)))); leaves(((-11,-7.5),(-1,3),(3,7)),8,5)
    return lambda t:aim(s.camera,V((-8.95-.10*t,-1.95+.10*t,5.02)),V((-9.2,.6,5.06)),38,.02)
def s13():   # from inside the trap: leaves, a barrel, and one man far out in the light
    s=place({**PIT,'fogd':150},(-3,22),seed=3,r0=19,grass=0); J,p=hanging(rot=pi/2+.3); join(J,lambda t:hurt(J,t)); rd=random.Random(4)
    for k in range(26): sd=-1 if k%2 else 1; u=rd.random(); ico(rd.uniform(.10,.24),mat(rd.choice(('#26381f','#2f4527','#1f3020'))),None,(-3.9+sd*(.62+.45*u)+.1*rd.random(),20.1+rd.uniform(-.2,.2),.65+1.9*(1-u)*rd.random()+.2*u),1,.3,(1.3,1,.55),k)
    for k in range(14): ico(rd.uniform(.12,.22),mat(rd.choice(('#26381f','#2f4527'))),None,(-4.8+.14*k,20.0,.60+.12*rd.random()),1,.3,(1.3,1,.6),k+40)
    g=empty('barrel',None,(-3.0,20.8,1.35)); K=mat('#1f2224'); tube((0,0,0),(0,2.1,0),.045,.036,K,g,7); tube((0,2.0,0),(0,2.28,0),.060,.070,K,g,7); box((.16,.7,.2),K,g,(0,-.2,0)); moves(g,None,lambda t:(.12+.02*math.sin(t*2),0,pi-.40+.16*ease(t/1.6)))
    return lambda t:aim(s.camera,V((-3.35+.12*t,22.6-.25*t,1.95)),V((-7.6,.6,3.5)),40,.02)
# ---------------------------------------------------------------- 4. the helicopter
def fly(r,path,att=lambda t:(0,0,0)): on(r,lambda t:(setattr(r,'location',path(t)),setattr(r,'rotation_euler',att(t))))
def s14():
    s=place({**PIT,'fogd':230,'sun':(-.7,-.55,.42)},(2,-30),seed=3,fl=FL,flon=lambda t:t>.9); H=hu(); k=lambda t:ease(t/2.2); fly(H,lambda t:V((2-3*k(t),50-32*k(t),23-9.0*k(t))),lambda t:(.10+.12*k(t),.06*math.sin(t*2),pi-.18)); J,p=hanging(rot=.35); join(J,lambda t:(hurt(J,t,(-.35,0,-.2)),reach(J,'L',(-.30,.20,1.0),(-1,-.1,0))))
    return lambda t:aim(s.camera,V((-7.3+.3*t,-7.6,3.4+.2*t))+shake(t,.05,5),V((-6.3,18,9.4)),26,.02)
HX,HY,HZ=1.5,0.0,-1.0
def wash(t0=0,n=22,z=-2.7,c=(HX,HY)):   # dust driven outwards by the rotor, in a loop
    rd=random.Random(4)
    for i in range(n):
        o=ico(1,mat(('#c98f62','#b67a52','#d9a877')[i%3]),None,sub=1,jit=.2,seed=i); o.visible_shadow=False; a=rd.uniform(0,6.28); ph=rd.random(); q=rd.uniform(.35,.8)
        def fn(t,o=o,a=a,ph=ph,q=q):
            k=((t-t0)*.8+ph)%1; d=2.5+10.5*k; x,y=c[0]+d*math.cos(a+.3*k),c[1]+d*math.sin(a+.3*k); o.location=(x,y,max(z,zg(x,y))+.25+.6*k); o.scale=(q*(.3+1.1*k)*(1-k)**.5*(1 if t>t0 else 0)+.0001,)*3; o.rotation_euler=(k*4,k*3,a)
        on(o,fn)
def s14b():
    s=place(WIDE,HV[:2],seed=3,fl=FL,grass=1100); J,p=hanging(swing=lambda t:(.06*math.sin(t*2.6),.09*math.sin(t*2.1),.4*math.sin(t))); join(J,lambda t:hurt(J,t,(.1,0,0))); H=hu(text=True); fly(H,lambda t:V((HX,HY+1.5*(1-ease(t/1.6)),HZ+3.6*(1-ease(t/1.5))+.12*math.sin(t*3))),lambda t:(.04*(1-ease(t/1.4)),.03*math.sin(t*2.3),.06*math.sin(t*1.3))); wash(-.6)
    return high(s,lambda t:.10+.06*t,lens=29)
def crewman(i,loc=(0,0,0),rot=0): J=flyer('#5a6440',SKS[(i*2+1)%4],'#2b2018',ODH,None,loc,rot); return J
def running(J,t,ph=0,rate=2.6,amp=.8,lean=-.25):
    a=2*pi*rate*t/2+ph; q,c=math.sin(a),math.cos(a); pose(J,body=(lean,0,.05*q),legL=amp*q+.15,legR=-amp*q+.15,shinL=-.35-.75*max(0,c),shinR=-.35-.75*max(0,-c),armL=-.7*q,armR=.7*q,foreL=1.3,foreR=1.3); return .035*abs(c)
def s15():   # out of the door
    s=place({**NEAR,'fogd':140},(-10,-26),seed=3); H=hu(gunner=False); fly(H,lambda t:V((HX,HY,HZ+.08*math.sin(t*3))),lambda t:(0,.03*math.sin(t*2.3),.02)); wash(-2,16)
    for i,(y,t0) in enumerate(((.35,.10),(-.55,.42))):
        J=crewman(i)
        def fn(t,J=J,y=y,t0=t0,i=i):
            u=t-t0; x0=HX-1.35
            if u<0: pose(J,legL=.5,legR=.2,shinL=-.6,shinR=-.3,body=-.25,armL=.5,armR=.4,foreL=.6,foreR=.5); J['root'].location=(x0+.1,y,HZ+.82-.35); J['root'].rotation_euler=(0,0,pi/2); return
            f=.45
            if u<f: k=u/f; x=x0-1.5*k; g=zg(x0-1.5,y); J['root'].location=(x,y,(HZ+.5)*(1-k*k)+g*k*k+.35*math.sin(pi*k)); pose(J,legL=.7,legR=.35,shinL=-.9,shinR=-.6,body=-.12,armL=(.6,0,.4),armR=(.6,0,-.4),foreL=.5,foreR=.5)
            else: v=u-f; x=x0-1.5-3.6*v; b=running(J,t,i*1.5); cr=.30*max(0,1-v/.25); J['root'].location=(x,y-.2*v,zg(x,y)+b-cr*.6)
            J['root'].rotation_euler=(0,0,pi/2)
        join(J,fn)
    return lambda t:aim(s.camera,V((-6.3,-5.6+.2*t,.35+.1*t))+shake(t,.05,9),V((-1.2-.7*t,.1,-1.5-.35*ease(t/1.2))),27,.03)
def s15b():  # one up on the branch stub letting out line, one below with his arms up
    s=place(NEAR,None,seed=3); dr=lambda t:1.2+2.35*ease(t/1.15); J,p=hanging(rot=pi+.3,swing=lambda t:(.02*math.sin(t*2),-.02,.05),drop=dr); join(J,lambda t:(hurt(J,t,(.35,0,.35)),reach(J,'L',(-.20,.08,.98),(-1,-.1,0))))
    x,y=-9.0,-.05; A=crewman(0,(x,y,zg(x,y)),.15); join(A,lambda t:(pose(A,body=.02,head=(.45-.25*ease(t),0,0),legL=.12,legR=-.15,shinL=-.05,shinR=-.10),reach(A,'L',(-.17,.28,.98-.42*ease(t/1.1)),(-1,-.2,-.3)),reach(A,'R',(.17,.28,.98-.42*ease(t/1.1)),(1,-.2,-.3))))
    B=crewman(1,(-9.9,-.6,zg(-9.9,-.6)),-.55); join(B,lambda t:(pose(B,body=-.05,head=(.35-.2*ease(t),0,0),legL=.25,legR=-.2,shinL=-.2,shinR=-.1),reach(B,'L',(-.10,.34,.80-.3*ease(t)),(-1,-.2,-.3)),reach(B,'R',(.22,.30,.84-.3*ease(t)),(1,-.2,-.3))))
    return lambda t:aim(s.camera,V((-6.9,-5.6+.2*t,.6-.1*t)),V((-9.3,.2,1.5-.35*t)),30,.02)
def carry(path,yaw,rate=2.2):
    """two crewmen, him between them: his good left arm over one man's shoulders, his legs not carrying him"""
    J=flyman(); A=crewman(0); B=crewman(1)
    def fn(t):
        x,y=path(t); f=V((-math.sin(yaw(t)),math.cos(yaw(t)),0)); sd=V((f.y,-f.x,0)); b1=running(A,t,0,rate,.6,-.18); b2=running(B,t,2.4,rate,.6,-.18)
        for K,q,b in ((A,-.50,b1),(B,.50,b2)): p=V((x,y,0))+sd*q; K['root'].location=(p.x,p.y,zg(p.x,p.y)+b); K['root'].rotation_euler=(0,0,yaw(t))
        reach(A,'R',(.42,.05,.20),(.5,-.8,-.3)); reach(A,'L',(-.02,.20,.52),(-.9,.1,-.5)); reach(B,'L',(-.42,.05,.12),(-.5,-.8,-.3)); reach(B,'R',(.0,.24,.36),(.9,.1,-.5))
        J['root'].location=(x,y,zg(x,y)+.02+.02*abs(math.sin(t*7))); J['root'].rotation_euler=(0,0,yaw(t)); pose(J,body=(-.22,0,0),head=(-.30+.08*math.sin(t*6),0,.1),legL=(.25+.35*math.sin(t*6.9),0,0),shinL=(-.6,0,0),legR=(-.35,0,0),shinR=(-.25,0,0),armR=(.35,.0,-.25),foreR=(.8,0,0)); reach(J,'L',(-.52,.02,.50),(-.4,-.8,.2))
    join(A,fn); [on(K[n],lambda t:None) for K in (B,J) for n in ('root','body','head','armL','armR','foreL','foreR','legL','legR','shinL','shinR')]; return J,A,B
def s16():
    s=place({**NEAR,'fogd':140},(-8,-26),seed=3,fl=FL,flon=lambda t:t>1.35); H=hu(); fly(H,lambda t:V((HX+.6,HY+.6,HZ+.1*math.sin(t*3))),lambda t:(0,.03*math.sin(t*2.3)+.03*(t>1.5)*math.sin(t*19),.02)); wash(-2,14)
    X=lambda t:(-8.4+1.35*t,-1.0-.25*t); carry(X,lambda t:-pi/2-.12); lib('nadal').tracers([(-12,21,1.6),(-6,22,2.4),(1,22.5,1.4)],(-3.5,-1.2,.0),9,.16,.13,3,'#c8ff9a',2.6,2.6,.03,1.4,9)
    for i,(x,y) in enumerate(((-4.6,-3.0),(-6.2,-2.6),(-2.6,-3.6),(-5.6,1.2))): lib('nadal').dirt((x,y,zg(x,y)),1.55+.2*i,i,9,1.2,('#8c5138','#b07a50'))
    return lambda t:aim(s.camera,V((-5.4+1.0*t,-6.0+.1*t,.45-.10*t))+shake(t,.05+.06*(t>1.4),8),V((-7.7+1.30*t,-.6,-1.75-.20*t)),29,.02)
def s17():   # the tail swings, the nose drops
    s=place({**PIT,'fogd':150},(20,-24),seed=3,fl=FL,grass=0); H=hu(); q=.25; fly(H,lambda t:V((HX-.4*t,HY+.3*t,HZ+.4+2.6*ease(t/.7)-1.6*max(0,t-.8)**2))+shake(t,.18*(t>q),6),lambda t:(.12*math.sin(t*4),-.10-.20*ease((t-q)/.6)+.10*math.sin(t*9)*(t>q),.15+1.25*max(0,t-q)**1.6)); spinner(H,lambda t:13.7*t-2.2*max(0,t-q)**2)
    lib('nadal').tracers([(-12,21,1.6),(6,21.5,2.8),(1,22.5,1.4),(12,20,1.7)],(HX,HY,2.4),12,.18,.10,3,'#c8ff9a',1.3,3.0,.04,-1,9)
    for i,(t0,pt) in enumerate(((.18,(.9,-1.8,2.3)),(.42,(1.1,.3,1.0)),(.66,(.5,-2.6,2.5)),(.95,(1.2,-1.0,1.3)))):
        o=ico(.38,mat('#ffd878',1.3),H,pt,1,.3,seed=i); on(o,lambda t,o=o,t0=t0:setattr(o,'scale',(1.1-(t-t0)*6,)*3 if t0<=t<t0+.14 else (.0001,)*3))
        for j in range(6): rd=random.Random(i*9+j); d=V((rd.uniform(.4,1.4),rd.uniform(-1,1),rd.uniform(-.3,1.1)))*7; o=box((.045,.30,.045),mat('#ffcf6a',1.25),H); o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Y','Z'); on(o,lambda t,o=o,d=d,t0=t0,pt=pt:(setattr(o,'location',V(pt)+d*max(0,t-t0)+V((0,0,-6))*max(0,t-t0)**2),setattr(o,'scale',(1,)*3 if t0<t<t0+.4 else (.0001,)*3)))
    Trail(H,(0,-2.6,2.5),0,26,.42,7,(0,-.4,1),4,lambda t:1 if t>q else 0)
    return lambda t:aim(s.camera,V((11.0-.4*t,-12.0,2.0+.4*t))+shake(t,.10,9),V((.9,-.4,1.6+.7*ease(t/.8))),30,-.05)
# the crash. Left skid side is toward the men (west). It lands, leans at them, then goes over to its own right
CX,CZ=.2,-3.12
MEN=(-3.6,-.6)
def wreckpose(u):   # u = seconds after it hits: (x, y, z, roll). roll + is to its right (east)
    r=-.26*ease(u/.55)*(1-ease((u-1.1)/.9))+1.34*ease((u-1.35)/1.0)**1.5; r+=.05*math.sin(max(0,u-2.35)*11)*math.exp(-max(0,u-2.35)*5)*(u>2.35); sg=1 if r>0 else -1; pv=V((sg*1.28,0,.06)); p=V((CX,.4,CZ))+pv-Euler((0,r,0)).to_matrix()@pv; return p.x,p.y,p.z+.22*max(0,r),r
def down(t,h):   # flat behind their arms
    J=flyman(); A=crewman(0); B=crewman(1); x,y=MEN
    for K,dx,dy,yaw in ((A,-.1,.95,-pi/2-.2),(J,-.55,.1,-pi/2),(B,-.05,-.8,-pi/2+.25)):
        K['root'].location=(x+dx-.9,y+dy,zg(x+dx,y+dy)); lib('nadal').prone(K,yaw+pi,.20); pose(K,head=.45); reach(K,'L',(-.10,.10,.86),(-1,-.2,.1)); reach(K,'R',(.10,.10,.86),(1,-.2,.1))
    return J,A,B
def bits(h,x=CX,seed=3,n=26):
    rd=random.Random(seed); R=[]
    for i in range(n):
        sz=rd.choice(((.5,1.7,.05),(.5,.9,.05),(.10,1.2,.10),(.35,.5,.06),(.22,.3,.22))); a=rd.uniform(0,6.28); q=rd.uniform(.4,3.0); o=box(sz,mat(('#22252a','#4e5a38','#434d30','#8d9189')[i%4]),None,(x+q*math.cos(a),q*math.sin(a),CZ+3.0+.42*(i%7)),(rd.uniform(-1,1),rd.uniform(-1,1),a)); v=rd.uniform(4,9)
        R.append(rigid(o,[k/2 for k in sz],(v*(abs(math.cos(a))*.9+.2),v*math.sin(a),rd.uniform(2,7)),(rd.uniform(-8,8),rd.uniform(-8,8),rd.uniform(-8,8)),hold=h)); on(o,lambda t,o=o:setattr(o,'scale',(1,1,1) if t>=h else (.0001,)*3))
    simulate(R,3.6,CZ+.1)
def s17b():  # from the ground beside them
    h=at('s17b',HIT2); s=place({**DUST,'fogd':95,'ao':.4},(-14,-20),seed=3); H=hu(gunner=False); 
    def path(t):
        if t<h: k=t/h; return V((CX+.9*(1-k),.4,CZ+6.8*(1-k*k)))
        x,y,z,r=wreckpose(t-h); return V((x,y,z))
    fly(H,path,lambda t:(.10*(1-t/h),-.22+.10*math.sin(t*7),.30*(1-t/h)) if t<h else (0,wreckpose(t-h)[3]+.0,0)); spinner(H,lambda t:9*t if t<h else 9*h+3.5*(1-math.exp(-(t-h)*2)),lambda t:t<h)
    for sg in H.children:
        if sg.name.startswith('rotor'): on(sg,lambda t,o=sg:setattr(o,'scale',(1,1,1) if t<h else (1,.42,1)))
    carry(lambda t:(MEN[0]-.9-.4*min(t,h),MEN[1]),lambda t:-pi/2-.3) if False else down(0,h); bits(h); dust((CX,.2,CZ+.3),h,120,6.0,1.5,('#c98f62',),4,(1.6,3.2),(.22,.62),.5)
    return lambda t:aim(s.camera,V((-8.6+.3*t,-4.9,.15))+shake(t,.04+(.55*math.exp(-(t-h)*3.2) if t>h else .10*t/h),13),V((-1.9,.3,-.5-1.4*ease((t-.3)/h))),23,.03)
def s18():   # it leans at them. Then it goes the other way
    h=at('s18',HIT2); s=place({**DUST,'fogd':120},(4,-26),seed=3); H=hu(gunner=False); U=lambda t:max(0,(t-h)*.80-.10); fly(H,lambda t:V(wreckpose(U(t))[:3]),lambda t:(0,wreckpose(U(t))[3],0)); spinner(H,lambda t:.35+.9*(1-math.exp(-t)),lambda t:0); [setattr(o,'scale',(1,.42,1)) for o in H.children if o.name.startswith('rotor')]
    down(0,0); dust((CX+3.4,.2,CZ+.4),1.75,80,5.0,1.0,('#c98f62',),7,(1.4,2.6),(.18,.48),.5); wash(-3,0); rd=random.Random(3)
    for i in range(26): o=ico(1,mat(('#dcb58c','#cfa078')[i%2]),None,sub=1,jit=.2,seed=i); o.visible_shadow=False; a,q,z,r=rd.uniform(0,6.28),rd.uniform(6.5,12),rd.uniform(-1.5,3),rd.uniform(.5,1.3); y=abs(q*math.sin(a)); on(o,lambda t,o=o,x=q*math.cos(a),y=y,z=z,r=r,i=i:(setattr(o,'location',(x+.35*t,y+3,z+.35*t)),setattr(o,'scale',(r*max(.0001,1-t/3.4),)*3)))
    return lambda t:aim(s.camera,V((-3.4+.75*t,-11.4+.10*t,4.2)),V((-1.4+2.7*ease((t-.5)/2),.2,-1.9)),26,0)
# ---------------------------------------------------------------- 5. they come
def s19():
    s=place({**PIT,'fogd':420,'sky_top':'#4f86b8'},(0,-30),seed=3,grass=500,hz=(8,12)); H=hu(gunner=False); x,y,z,r=wreckpose(9); H.location=(x,y,z); H.rotation_euler=(0,r,0); spinner(H,lambda t:.8,lambda t:0); [setattr(o,'scale',(1,.42,1)) for o in H.children if o.name.startswith('rotor')]
    J,A,B=down(0,0); A['root'].rotation_euler=(-.05,0,-.3); A['root'].location=(MEN[0]-1.0,MEN[1]+.5,zg(MEN[0]-1.0,MEN[1]+.5)); N=lib('nadal'); N.kneel(A,-.05); pose(A,head=.35); reach(A,'R',(.24,.22,1.02),(1,.1,-.2)); 
    for i,(x,y,z,t0) in enumerate(((-6,72,37,.0),(-22,60,43,.0),(-34,70,51,.0))): f=f4(burner=.8,seed=2+i); moves(f,lambda t,x=x,y=y,z=z,t0=t0:V((x-34+34*(t-t0)+0*x,y-10*(t-t0),z+2*t)),lambda t:(.03,.35,-pi/2-.28))
    for i,(x,y,z,v) in enumerate(((9,52,17.5,-7),(-8,64,21,-8),(20,72,24,-8))): h=hu(gunner=i==0); moves(h,lambda t,x=x,y=y,z=z,v=v:(x-1.2*t,y+v*t,z-.6*t),lambda t,i=i:(.12,.05*math.sin(t*2+i),pi+.12-.1*i))
    for i,(x,y,z) in enumerate(((26,62,30),(36,74,33))): a=a1e(seed=5+i); moves(a,lambda t,x=x,y=y,z=z:(x-22*t,y-5*t,z-1.0*t),lambda t:(0,-.38,pi/2+.2))
    for i,(x,y,t0) in enumerate(((-20,44,.25),(6,52,1.0),(24,46,1.6))): pixel_fx('explosions/big-explosion',(x,y,5),1.05,t0=t0,face=(0,-1),speed=.85,cell=12,heat=170)
    return lambda t:aim(s.camera,V((-6.6+.3*t,-7.0,.55+.15*t))+shake(t,.05,7),V((-2.2,20,3.4+1.6*ease(t/2))),22,.0)
LX,LY=-4.1,-2.9
def wreck():
    H=hu(gunner=False); x,y,z,r=wreckpose(9); H.location=(x+.9,y+1.6,z); H.rotation_euler=(0,r,-.10); spinner(H,lambda t:.8,lambda t:0); [setattr(o,'scale',(1,.42,1)) for o in H.children if o.name.startswith('rotor')]; return H
def s20():
    c2=(-17,-27); s=place(WIDE,c2,seed=3,grass=1100); wreck(); L=loh(); k=lambda t:ease(t/2.15); fly(L,lambda t:V((LX+1.5-1.5*k(t),LY-9+9*k(t),zg(LX,LY)+.05+17*(1-k(t))**1.35)),lambda t:(.10*(1-k(t)),.05*math.sin(t*2)*(1-k(t)),.35*(1-k(t))+.1)); wash(1.0,20,-3,(LX,LY)); silk()
    J,A,B=down(0,0); A['root'].rotation_euler=(-.05,0,-2.2); A['root'].location=(-6.4,-.2,zg(-6.4,-.2)); lib('nadal').kneel(A,-.05); pose(A,head=.5); reach(A,'R',(.42,.05,.95),(1,.1,-.2)); f=hu(); fly(f,lambda t:(22-3*t,26-2*t,17),lambda t:(.03,.06,.9))
    A0,B0=V((-15,-25,17)),V((-10.2,-13.8,6.0)); return lambda t:aim(s.camera,A0.lerp(B0,ease(t/2.6)),V((-2.6,-1.6,5.5-8.6*ease(t/2.0))),29,0)
def s21():   # up and out, he is in it
    s=place({**PIT,'fogd':260},(-20,-20),seed=3,grass=600); wreck(); L=loh(); J=flyman(L,(-.10,-.10,.16),pi/2+.45); pose(J,legL=1.25,shinL=-1.0,legR=1.15,shinR=-.55,body=(.10,0,0),head=(.08,0,.25),armR=(.25,0,-.1),foreR=.5); reach(J,'L',(-.36,.22,.62),(-1,-.2,-.4)); J['root'].scale=(.84,)*3
    C=crewman(1); C['root'].parent=L; C['root'].location=(-.22,-.42,.12); C['root'].rotation_euler=(0,0,pi/2-.5); pose(C,legL=1.3,legR=1.3,shinL=-1.3,shinR=-1.3,body=-.1); C['root'].scale=(.88,)*3; reach(C,'R',(.38,.26,.45),(1,-.2,-.5))
    P=lambda t:V((LX-.3*t,LY+.5*t,1.2+3.4*t+1.3*t*t)); fly(L,P,lambda t:(-.05-.05*t,-.04,.12)); return lambda t:aim(s.camera,P(t)+V((-4.7,-3.0+.2*t,1.65-.25*t))+shake(t,.04,6),P(t)+V((.0,-.35,.85)),31,.03)
def s21b():
    s=place(PIT,(6,-28),seed=3,grass=900); W_=wreck(); H=hu(); fly(H,lambda t:V((-1.0,14.8,2.1+.12*math.sin(t*3))),lambda t:(.02,.03*math.sin(t*2),-pi/2+.2)); wash(-2,14,-1,(-1,14.8)); f=hu(gunner=False); fly(f,lambda t:(16-4*t,36-5*t,17-1.2*t),lambda t:(.08,.04,2.6))
    for i,(x,y,t0) in enumerate(((-.6,7.0,0),(-1.7,5.6,.1),(.5,4.8,.3),(-2.6,4.0,.2))):
        J=crewman(i); join(J,lambda t,J=J,x=x,y=y,i=i:(lambda b,q:(setattr(J['root'],'location',(x-.1*t,q,zg(x-.1*t,q)+b)),setattr(J['root'],'rotation_euler',(0,0,.05))))(running(J,t,i*1.7),min(12.4,y+2.7*t)))
    return lambda t:aim(s.camera,V((6.2-.5*t,-7.4+.4*t,4.4+.2*t)),V((-.6,9.5,1.4)),27,0)
def ramp(look): return lib('hackford').ramp({**look},420)
def s22():   # the crew, that evening
    s=ramp({**EVE,'sun':(-.55,-.62,.36),'ao':0}); H=hu(text=True); spinner(H,lambda t:1.15,lambda t:0); H.location=(1.6,5.4,0); H.rotation_euler=(0,0,-pi/2-.12); lib('hackford').sun_disc if False else None
    for i,(x,y,r) in enumerate(((-1.35,2.1,.25),(-.48,2.5,.06),(.42,2.35,-.08),(1.28,2.0,-.28))):
        J=flyer('#5a6440',SKS[(i*2+1)%4],('#2b2018','#4a321f','#1c1512','#6a4a2c')[i],None,None,(x,y,0),pi+r,vest=i%2==0); J['root'].scale=((1.0,1.04,.98,1.02)[i],)*3; pose(J,armL=.05,armR=.06,foreL=.2,foreR=.2,legL=.04,legR=-.04,head=(0,0,(-.4,.35,-.3,.35)[i])); on(J['head'],lambda t,J=J,i=i:setattr(J['head'],'rotation_euler',(.0,0,(-.45,.40,-.35,.40)[i]*(1-ease((t-.3-.1*i)/.6)))))
        if i==1: reach(J,'R',(.60,.0,.46),(.5,-.6,-.6))
        if i==2: h=empty('hh',J['foreR'],(0,.05,-.36)); lib('hackford') and ico(.16,mat(ODH),h,(0,0,0),2)
    return lambda t:aim(s.camera,V((-.25+.15*t,-3.9+.15*t,1.35)),V((-.03,2.4,1.18)),32,0)
def s22b():
    s=ramp({**EVE,'sun':(.55,-.55,.40),'ao':0}); f=f4(burner=0,load=False); f.location=(-3.0,9.5,2.1); f.rotation_euler=(0,0,pi-.75); [tube((x,y,-.6),(x,y,-2.0),.09,.09,mat('#d8d6cc'),f,5) or tube((x-.12,y,-1.78),(x+.12,y,-1.78),.34,.34,mat('#23262a'),f,9) for x,y in ((-2.2,-1.6),(2.2,-1.6),(0,5.6))]
    e=empty('maj',None,(0,0,1.12)); b,h=lib('hackford').aviator(e,skin='#d8a079',hair='#5b4a3a',older=True,suit='#5f6a46'); e.rotation_euler=(0,0,pi); on(h,lambda t:setattr(h,'rotation_euler',(.02*math.sin(t*1.5),0,-.55+.62*ease((t-.15)/.7)))); return lambda t:aim(s.camera,V((-.30+.10*t,-2.55+.12*t,1.34)),V((0,0,1.36)),42,-.01)
def s23():   # back to the ladder
    s=ramp({**DAWN,'ao':0}); f=f4(burner=0,opened=True); f.location=(1.2,8.2,2.1); f.rotation_euler=(0,0,.95); [tube((x,y,-.6),(x,y,-2.0),.09,.09,mat('#d8d6cc'),f,5) or tube((x-.12,y,-1.78),(x+.12,y,-1.78),.34,.34,mat('#23262a'),f,9) for x,y in ((-2.2,-1.6),(2.2,-1.6),(0,5.6))]
    for y,a in ((5.6,.95),(3.6,.95)): c=empty('lid',f,(0,y-1.5,.95),(a,0,0)); loft([[(.46*math.cos(q),yy,.42*math.sin(q)) for q in [pi*i/7 for i in range(8)]] for yy in (0,1.5)],mat('#9cc6d2'),None,c)
    Y=mat('#e0b02c'); [tube((-.72+.0,y,.55),(-1.05,y,-2.05),.03,.03,Y,f,5) for y in (4.6,5.0)]; [tube((-.72-.33*k/7,4.6,.55-2.6*k/7),(-.72-.33*k/7,5.0,.55-2.6*k/7),.022,.022,Y,f,5) for k in range(1,8)]
    J=flyman(None,(-.6,0,0),0); h=empty('hel',J['foreR'],(0,.0,-.42)); fly_helmet(h,k=1.0,up=True); ico(.12,mat('#23262a'),h,(0,.05,-.02),1); v=1.25; g=lambda t:V((-1.2+.42*v*t,-1.4+v*t,0))
    def fn(t): a=2*pi*.95*t; q,c=math.sin(a),math.cos(a); pose(J,body=(-.05,0,.04*q),head=(-.10,0,0),legL=.42*q,legR=-.42*q,shinL=-.10-.7*max(0,c),shinR=-.10-.7*max(0,-c),armL=-.35*q,armR=.16*q,foreL=.2,foreR=.12); J['root'].location=g(t)+V((0,0,-.02*abs(q))); J['root'].rotation_euler=(0,0,-.40)
    join(J,fn); lib('hackford').sun_disc(46,900,.10,.30); return lambda t:aim(s.camera,V((-2.9+.2*t,-5.6+.55*t,1.25)),V((.1,5,1.95)),27,.0)
def s23b():  # the front seat
    s=world({**AIR,'fogd':1700,'ao':0,'sun':(.45,.62,.55),'sunc':'#ffe4b4'},7,v=-55); f=f4(burner=0,opened=True,load=False); tub(f,4.75,.78); tub(f,3.2,.98); e,b,h=pilot(f,4.75,z=.84); e2,b2,h2=pilot(f,3.2,True,True,'#c98f68','#2b2018',1.12); moves(f,lambda t:shake(t,.03,2),lambda t:(0,-.04+.05*math.sin(t*1.2),0))
    on(h,lambda t:setattr(h,'rotation_euler',(.02*math.sin(t*2)-.03,0,-.42+.52*ease((t-.25)/.7)))); on(h2,lambda t:setattr(h2,'rotation_euler',(0,0,.5-.3*ease(t)))); return lambda t:aim(s.camera,V((.80-.10*t,7.35-.12*t,1.55))+shake(t,.012,8),V((.06,4.75,1.25)),37,.03)
def s24():
    s=world({**DAWN,'fogd':2200,'ao':0,'sun':(-.55,.45,.40),'fog':'#f0d2ae'},9,v=60); lib('hackford').sun_disc(70,1700,.17,-.22); f=f4(burner=1.1,load=False); k=lambda t:ease(t/2.6); moves(f,lambda t:V((1.2-3.6*k(t),21+20*k(t),-2.0+7.0*k(t)))+shake(t,.12,1),lambda t:(.10+.42*k(t),-.35*k(t),.16*k(t)+.08))
    return lambda t:aim(s.camera,V((-2+.5*t,0,1.6))+shake(t,.05,4),V((1.0-2*k(t),30,2.6+4.0*k(t))),28,-.04)
def s24b():
    s=reset({**DAWN,'sun':(.55,-.60,.45),'fogd':0,'ao':0,'sky_top':'#27406a','sky_hor':'#5a6f93','sky_bot':'#33486e'}); e=empty('col'); b,h=bust(e,'#cfdbe6','#1f2b45','#8c857c','service','#2d3f66',chev=0,skin=SKC,older=True,coat='#33466e'); e.rotation_euler=(0,0,pi)
    [bpy.data.objects.remove(o) for o in list(b.children) if o.name.startswith('collar')]; [obj('col',[(sx*.02,.243,.135),(sx*.085,.20,.215),(sx*.10,.205,.13),(sx*.06,.243,.07)],[(0,1,2,3)],mat('#cfdbe6'),None,b) for sx in (1,-1)]; S=mat('#c9cfd2'); R=[mat(c) for c in ('#5a2a86','#b02a30','#d9b04a','#3a6a4a','#c9d3dc','#27408c','#b8722c','#e8e2d0','#6a88b0')]
    for r_ in range(3):
        for c in range(3): box((.062,.018,.030),R[r_*3+c],b,(-.19+.066*(c-1),.218,-.02-.036*r_))   # his left chest is -X: the figure faces the lens
    for sx in (1,-1): ico(.030,S,b,(sx*.27,.09,.145),1,scale=(1.5,.8,.5))
    for sx in (1,-1): box((.10,.02,.022),S,b,(sx*.0-.19,.224,.045)) if sx>0 else None
    fl=flag_us(None,(-1.5,1.6,-.7),2.6,1.7,wind=.35); on(h,lambda t:setattr(h,'rotation_euler',(.0,0,.42-.44*ease((t-.2)/.8)))); return lambda t:aim(s.camera,V((-.16+.07*t,-2.55+.12*t,.40)),V((0,0,.33)),41,0)
def s26():   # the first frame again, and nobody in it
    s=place({**EVE,'ao':0,'fogd':230},None,seed=3,grass=900); silk(); p=empty('piv',None,PIV); moves(p,None,lambda t:(.05*math.sin(t*1.5),.09*math.sin(t*1.15+.6),0)); W=mat('#d9d2be'); H=mat('#cfc6a4'); e=empty('hn',p,(0,0,-5.0))
    for sx in (1,-1):
        for i in range(4): tube((sx*.13,0,-5.0),((i-1.5)*.62,(.32 if i%2 else -.32),.55+.12*i),.012,.012,W,p,4)
        P=[(sx*.13,0,0),(sx*.17,.03,-.30),(sx*.13,.05,-.62),(sx*.16,.02,-.86),(sx*.05,.10,-.98)]; [tube(a,b,.028,.028,H,e,5) for a,b in zip(P,P[1:])]
    box((.30,.03,.05),H,e,(0,.05,-.42)); box((.30,.03,.05),H,e,(0,.05,-.66)); box((.09,.04,.08),mat('#b9bcbc'),e,(0,.07,-.42))
    leaves(((-12,-6),(-2,2),(2,10)),10,2,.5); return lambda t:aim(s.camera,V((-7.2+.20*t,-6.0+.10*t,3.5)),V((-9.15,.6,5.15)),40,.03)
def s27():
    s=world({**EVE,'fogd':1500,'ao':0,'sun':(-.10,.8,.24)},9,far=True); lib('hackford').sun_disc(80,1900,.155,-.04); g=empty('fl'); C=canopy(jungle_kit(top_only=True),(-110,110),(-20,300),12,(12,19),5,g,-46); q=lambda t:ease(t/2.4)
    L=loh(); moves(L,lambda t:V((0,16+9*t,0))+shake(t,.25,1),lambda t:(-.09,.03*math.sin(t),.05)); J=flyman(L,(.05,-.12,.24),pi/2+.35); pose(J,legL=1.25,shinL=-1.0,legR=1.15,shinR=-.7,body=.15); J['root'].scale=(.92,)*3
    for i,(x,y,z) in enumerate(((-13,34,4.5),(12.5,40,6),(-22,56,9),(22,62,10.5))): h=hu(gunner=i<2); moves(h,lambda t,x=x,y=y,z=z,i=i:V((x,y+9*t,z))+shake(t+i*4,.5,.7),lambda t,i=i:(-.10,.04*math.sin(t+i),.0))
    return lambda t:aim(s.camera,V((-1.8-1.0*q(t),6.0-7*q(t),2.4+2.2*q(t))),V((.2,30,.6+.2*q(t))),30,0)
COUNT_SHOTS=()
LABELS=[(0,2.55,['TRUE STORY'],285),(6.5,9.6,['SEPTEMBER 3, 1968','SOUTH VIETNAM'],285),(10.0,12.0,['1ST LT. CARL P. PARLATORE','F-4C PHANTOM, BACK SEAT'],1465),(38.65,40.25,['UH-1 HUEY','U.S. ARMY'],285),(54.4,56.6,['LOH-6 CAYUSE','U.S. ARMY'],285),(60.95,62.4,['MAJ. TOM ASSALONE','FRONT SEAT'],1465),(72.7,75.0,['COL. CARL P. PARLATORE','U.S. AIR FORCE, RETIRED 1992'],1465)]
SOURCE=(72.7,'SOURCE: NATIONAL PURPLE HEART HONOR MISSION')
HITS=[(HIT1,2),(HIT2,3)]
FLASHES=[(HIT1,.08)]
INSERTS=[(66.75,68.85,'number',dict(to=330,label='COMBAT MISSIONS, AND MORE'))]
from lp import _dense,_rg,_panel
def _lean(f):   # same picture, less render time
    def g(): c=f(); lean(); return c
    return g
for _n in T: globals()[_n]=_lean(globals()[_n])
