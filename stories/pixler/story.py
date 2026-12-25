"""Ross Pixler: two nights lost, one sky."""
import random
from lp import *
SLUG='pixler'; FPS=30; END=75.0; PCT=67
VOICE='am_michael'; SPEED=1.14
SAY={'October 30th, 2007':'October thirtieth, two thousand seven','25.':'twenty-five.','Pixler':'Pixler'}
L=[
("s01","Iraq. Two in the morning. He has no weapon.",0.25),
("s02","No armor. No compass. And he's lost.",0.35),
("s03","Lieutenant Ross Pixler, from Phoenix. He's 25.",0.35),
("s04","He's been lost before.",0.35),
("s05","At eighteen, he and a friend lose the way on a Mexican volcano.",0.35),
("s06","Three days. Two nights. His friend can't walk anymore.",0.35),
("s07","So Ross finds a way out and brings back help. In time.",0.4),
("s08","October 30th, 2007. South of Baghdad.",0.3),
("s09","His Bradley leads the patrol.",0.3),
("s10","Under the dust, there's a bomb.",1.35),
("s11","Three of his soldiers are killed.",0.8),
("s12","Hurt and dazed, he gets to a radio and calls in air support.",0.4),
("s13","Hours later, another Bradley takes him out.",0.3),
("s13","It hits a second bomb.",1.0),
("s14","Four days in a hospital.",0.4),
("s15","So how did he end up out there?",0.35),
("s16","He walked out. Without orders.",0.3),
("s17","A helicopter drops him near his base. But he can't see it.",0.65),
("s18","So he looks up.",0.5),
("s19","The Big Dipper points to the North Star.",0.35),
("s19b","He turns his back on it, and walks south.",0.4),
("s20","Miles. Then, lights.",0.5),
("s21","It's the wrong base.",0.35),
("s22","Iraqi guards hold him at gunpoint. Hours of questions. Then, a call.",0.4),
("s23","And a truck takes him back to his platoon.",0.4),
("s24","He receives the Silver Star. Later, he teaches at West Point.",0.35),
("s25","Lost on a mountain, he went back for a friend.",0.35),
("s26","Lost in the dark, he went back to his men.",0.95),
]
T={}   # filled in after tts
HIT1=0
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
ACU=('#9aa08f','#858c7c','#b0b3a2'); VEST='#7f8577'; SK_,HR_='#dfa27c','#3f2b1d'; SKS=('#c98f68','#e0ae88','#8a5a3c','#d9a27c')
# ---------------------------------------------------------------- looks
NIGHT=dict(sun=(-.55,-.55,.62),sunc='#a9c0ff',sunp=1.9,amb_up='#5f76be',amb_dn='#36426e',fog='#2a3768',fogd=300,sky_top='#0a1132',sky_hor='#2f4078',sky_bot='#1d2850',ao=1.0)
IRAQ=dict(sun=(-.55,-.35,.62),sunc='#ffe7bd',sunp=2.9,amb_up='#b9c0cf',amb_dn='#a88c6c',fog='#ecd3a6',fogd=230,sky_top='#8fb0c4',sky_hor='#f3ddb2',sky_bot='#e6cb9c',ao=.45)
SNOW=dict(sun=(-.6,.25,.5),sunc='#ffe9c6',sunp=2.7,amb_up='#a9c0ea',amb_dn='#8f9cc4',fog='#d5e0f0',fogd=520,sky_top='#2f6fc0',sky_hor='#cfe2f2',sky_bot='#d5e0f0',ao=1.0)
SNITE=dict(sun=(-.5,-.5,.6),sunc='#b4c8ff',sunp=1.8,amb_up='#6880c6',amb_dn='#44528a',fog='#33437a',fogd=700,sky_top='#0b1438',sky_hor='#3a4f8c',sky_bot='#33437a',ao=1.0)
DAWNL=dict(sun=(.7,.35,.24),sunc='#ffc08a',sunp=2.7,amb_up='#8f9ac8',amb_dn='#7a6470',fog='#e0b79c',fogd=260,sky_top='#5670b4',sky_hor='#ffd0a0',sky_bot='#dcb49a',ao=1.0)
EVE=dict(sun=(-.62,.45,.26),sunc='#ffb473',sunp=2.7,amb_up='#8e86ba',amb_dn='#8a5a5c',fog='#f0a878',fogd=190,sky_top='#434a86',sky_hor='#ffc088',sky_bot='#f0a878',ao=.8)
# ---------------------------------------------------------------- the real sky: 33 N, 2 a.m., early November. North is +Y, east is +X
LAT,LST=math.radians(33.1),4.83
DIP=dict(alkaid=(13.792,49.31),mizar=(13.399,54.93),alioth=(12.900,55.96),megrez=(12.257,57.03),phecda=(11.897,53.69),merak=(11.031,56.38),dubhe=(11.062,61.75)); POL=(2.53,89.26)
def sky_dir(ra,dec):
    h=(LST-ra)*pi/12; d=math.radians(dec); return V((-math.cos(d)*math.sin(h),math.sin(d)*math.cos(LAT)-math.cos(d)*math.cos(h)*math.sin(LAT),math.sin(d)*math.sin(LAT)+math.cos(d)*math.cos(h)*math.cos(LAT)))
def star(d,r,m,par,R=1500):
    q=d.to_track_quat('Z','Y'); c=d*R; return obj('star',[c+q@V((r*R*math.cos(2*pi*i/6),r*R*math.sin(2*pi*i/6),0)) for i in range(6)],[tuple(range(6))],m,None,par)
def heavens(n=420,seed=5,real=True,k=1.0,az=None):
    """star field on a dome; the root can be turned for a time lapse"""
    e=empty('sky',None); rd=random.Random(seed); B={'#dfe8ff':[],'#ffe9c8':[],'#a9bdf0':[]}
    for i in range(n):
        a=rd.uniform(0,2*pi); z=rd.uniform(.03,.97); d=V((math.cos(a)*math.sqrt(1-z*z),math.sin(a)*math.sqrt(1-z*z),z)); B[rd.choice(tuple(B))].append((d,rd.uniform(.0009,.0021)*k))
    for c,L_ in B.items():
        Q=[]
        for d,r in L_: q=d.to_track_quat('Z','Y'); Q.append((d*1500,q@V((r*1500,0,0)),q@V((0,r*1500,0))))
        o=quads(Q,mat(c,1,1,False),e); o.visible_shadow=False
    if real:
        for n_,(ra,dec) in {**DIP,'polaris':POL}.items(): star(sky_dir(ra,dec),.0052 if n_=='polaris' else .0044,mat('#ffffff',1.05,1,False),e)
    return e
def seg(a,b,t0,dur,w=.0011,col='#ffd257',R=1480):
    """a line between two sky directions that draws itself"""
    A,B_=a*R,b*R; d=B_-A; e=empty('seg',None,A); e.rotation_mode='QUATERNION'; e.rotation_quaternion=d.to_track_quat('Y','Z'); o=box((w*R*2,1,w*R*2),mat(col,1.05,1,False),e,(0,.5,0)); o.visible_shadow=False
    on(e,lambda t:setattr(e,'scale',(1,max(.0001,d.length*ease((t-t0)/dur)),1) if t>t0 else (.0001,)*3)); return e
# ---------------------------------------------------------------- people
def L_(): return lib('leavey')
def pix(loc=(0,0,0),rot=0,gear=False,arms=None,wrap=True,h=1.8):
    """Pixler. After the hospital: plain uniform, no badges, a bandaged left forearm"""
    J=L_().trooper(ACU,VEST,SK_,HR_,h,loc,rot,3,False,gear,arms)
    if wrap: tube((0,0,-.05),(0,0,-.20),.066,.060,mat('#f1ead8'),J['foreL'],7)
    return J
def troop(i,loc=(0,0,0),rot=0,arms='rifle',gear=True): return L_().trooper(ACU,VEST,SKS[i%4],'#2b2018',(1.8,1.74,1.84,1.77)[i%4],loc,rot,i+3,False,gear,arms)
def join(J,fn): L_().pjoin(J,fn)
def walk(J,path,v,ph=0,yaw=0,extra=None,arms=True,lean=-.05):
    join(J,lambda t:(setattr(J['root'],'location',path(t)),setattr(J['root'],'rotation_euler',(0,0,yaw)),L_().pwalk(J,t,v,ph,arms=arms,lean=lean),extra and extra(t)))
def pbust(helm=True):
    b,h=lib('fike').fikebust(ACU,False,None,(1,-1)); lib('fike').crop_hair(h,HR_) if not helm else None
    if helm:
        L_().helmet(h,ACU,1.12,.30); loft([ring_z(-.9,.37,.26),ring_z(-.2,.392,.262),ring_z(.03,.33,.232),ring_z(.10,.26,.20)],mat(VEST),None,b,'vest'); [box((.17,.05,.20),mat('#747a6c'),b,(x,.255,-.42)) for x in (-.2,0,.2)]; box((.20,.03,.05),mat('#6b705e'),b,(.0,.262,-.13))
        for sx in (1,-1): tube((sx*.150,.05,.20),(sx*.06,.12,-.0),.010,.010,mat('#6b705e'),h,4)
    return b,h
def climber(col,pants='#3a4156',loc=(0,0,0),rot=0,pack='#d9a03c',h=1.78,cap='#2f3a5c',hair=HR_):
    J=fig(col,pants,SK_,hair,None,None,None,loc,rot,h); hd=J['head']; loft([ring_z(.025,.150,.166),ring_z(.09,.150,.166),ring_z(.165,.07,.08)],mat(cap),None,hd); box((.34,.20,.52),mat(pack),J['body'],(0,-.23,.26),(0,0,0),.86); tube((-.18,-.24,.56),(.18,-.24,.56),.07,.07,mat('#5a6a7a'),J['body'],6)
    for sx in (1,-1): box((.05,.02,.44),mat('#2b2f3a'),J['body'],(sx*.11,.143,.26)); ico(.062,mat('#2b2f3a'),J['fore'+('R' if sx>0 else 'L')],(0,0,-.29),1,scale=(.9,1,1.3))
    return J
# ---------------------------------------------------------------- vehicles
TAN,TAN2,TAN3='#b9a27a','#9c8863','#cdb78e'
def bradley(dist=lambda t:0,col=(TAN,TAN2,TAN3),plates=True,ramp=0,parent=None):
    """US M2 Bradley, facing +Y, tracks on z=0, 6.4 m long. dist(t)=metres rolled. Returns root hull turret gun plates(list) ramp"""
    J={}; r=J['root']=empty('bradley',parent); h=J['hull']=empty('hull',r); M,D,L,K=mat(col[0]),mat(col[1]),mat(col[2]),mat('#2a2826')
    box((1.9,5.7,.75),D,h,(0,-.1,.85)); pr=[(3.15,1.05),(2.0,1.98),(-2.95,2.05),(-3.1,1.0)]; loft([[(x,y,z) for y,z in pr] for x in (-1.42,1.42)],[M,L],lambda p:1 if p.normal.z>.3 and p.normal.y>.3 else 0,h)
    loft([[(x,y,z) for y,z in ((3.15,1.05),(2.95,.55),(2.4,.48),(2.4,1.05))] for x in (-.95,.95)],D,None,h)
    for sx in (1,-1):
        g=empty('trk',r); lib_path=[(-2.35,.05),(2.0,.05),(2.62,.48),(2.86,.74),(2.80,.98),(2.52,1.10),(-2.62,1.02),(-2.88,.80),(-2.78,.45)]; _b=__import__('lp')._belt(lib_path,sx*1.20,.50,('#38332f','#4a433c'),g,dist,.19)
        for i in range(6): __import__('lp')._wheel(g,sx*1.22,-2.05+i*.80,.36,.31,.30,M,D,dist)
        __import__('lp')._wheel(g,sx*1.22,2.42,.80,.30,.28,M,D,dist,9)
        J.setdefault('plates',[])
        for i in range(6 if plates else 0):   # armour plates down the side
            for k in range(2): J['plates'].append(box((.10,.86,.42),mat(col[(i+k)%2]),h,(sx*1.50,-2.35+i*.92,1.00+k*.46)))
        box((.34,.10,.16),K,h,(sx*1.12,2.42,1.66)); disc(h,(sx*1.12,2.48,1.66),(0,1,.2),.09,mat('#fff1c8',.95),8)
        [box((.5,.8,.36),mat(c),h,(sx*1.0,y,2.22)) for y,c in ((-2.3,'#8d8a68'),(-1.4,'#a08f6a'))]
    box((.9,.8,.05),D,h,(-.75,1.55,2.02)); quads([((-.75,1.98,2.03),(.32,0,0),(0,.02,.06))],K,h)
    t=J['turret']=empty('turret',h,(.18,-.10,2.05)); R=lambda z,w,f,b:[(-w*.7,f,z),(w*.7,f,z),(w,f*.35,z),(w,-b*.7,z),(w*.75,-b,z),(-w*.75,-b,z),(-w,-b*.7,z),(-w,f*.35,z)]; loft([R(0,1.05,1.15,1.15),R(.62,.88,.80,1.05)],[M,L],lambda p:1 if p.normal.z>.6 else 0,t)
    g=J['gun']=empty('gun',t,(0,1.0,.34)); box((.55,.35,.34),D,g,(0,.05,0)); tube((0,.2,0),(0,2.15,0),.052,.040,K,g,7); tube((0,2.05,0),(0,2.25,0),.06,.06,K,g,7)
    box((.42,1.5,.46),M,t,(-1.18,-.10,.50)); [disc(t,(x,.66,.50),(0,1,0),.13,K,8) for x in (-1.29,-1.08)]; box((.42,.50,.36),D,t,(.42,.10,.80)); quads([((.42,.36,.82),(.15,0,0),(0,0,.10))],mat('#4b6a78'),t); tube((-.35,-.35,.62),(-.35,-.35,.72),.30,.28,D,t,9)
    for x in (.7,-.6): tube((x,-1.0,.6),(x*1.05,-1.25,2.7),.012,.006,K,t,4)
    q=J['ramp']=empty('ramp',h,(0,-3.08,.72),(ramp,0,0)); box((1.9,.09,1.25),D,q,(0,0,.62)); return J
def apache(parent=None):
    """AH-64 gunship, nose +Y"""
    r=empty('apache',parent); C,G,D=mat('#565d46'),mat('#5f7a86'),mat('#23241f')
    loft([ring(*q,8) for q in ((4.6,.16,.20,-.45),(4.1,.42,.42,-.35),(3.0,.55,.62,-.15),(.6,.58,.80,.05),(-1.6,.55,.75,.15),(-3.0,.34,.42,.35),(-8.2,.16,.22,.55))],C,None,r)
    loft([ring(*q,6) for q in ((3.7,.10,.05,.18),(3.1,.38,.34,.30),(2.2,.40,.42,.55),(1.1,.42,.48,.82),(.4,.36,.30,.95))],G,None,r)
    for sx in (1,-1):
        tube((sx*.75,.9,.45),(sx*.75,-2.4,.45),.40,.30,C,r,8); box((1.9,.9,.14),C,r,(sx*1.5,-.3,-.05)); tube((sx*1.45,.7,-.42),(sx*1.45,-1.0,-.42),.26,.26,D,r,9); [tube((sx*2.2+a,.6,-.38+b),(sx*2.2+a,-.9,-.38+b),.09,.09,D,r,5) for a in (-.1,.1) for b in (-.1,.1)]
        tube((sx*.4,1.7,-.6),(sx*1.05,1.5,-1.5),.07,.07,D,r,5); tube((sx*.95,1.5,-1.55),(sx*1.2,1.5,-1.55),.33,.33,D,r,9)
    tube((0,2.6,-.85),(0,4.1,-.95),.06,.05,D,r,5); box((.35,.6,.3),D,r,(0,2.5,-.8)); obj('fin',[(0,-7.5,.7),(0,-8.8,.6),(0,-9.6,2.9),(0,-8.9,2.9),(.12,-8.2,1.0)],[(0,1,2,3),(0,4,3)],C,None,r); box((2.8,.7,.08),C,r,(0,-8.4,.6))
    m=empty('rotor',r,(0,-.2,1.95)); tube((0,0,-.8),(0,0,.1),.13,.13,D,m,6)
    for i in range(4): q=empty('bl',m,(0,0,0),(0,0,i*pi/2)); box((7.0,.45,.05),D,q,(3.6,0,.05))
    on(m,lambda t:setattr(m,'rotation_euler',(0,.02,t*23))); return r
def hawk(parent=None):
    r=L_().blackhawk(parent); W=(mat('#f1ead8'),mat('#b8322c'))
    for o in list(r.children):   # no medical markings on this one
        if o.type=='MESH' and o.data.materials[0] in W: bpy.data.objects.remove(o)
    return r
def hulk(loc,rot,seed=1,k=1.0):
    """an old target tank, stripped and rusted"""
    e=empty('hulk',None,loc,(0,.03*(-1)**seed,rot)); e.scale=(k,)*3; M,D=mat('#7a5a44'),mat('#5a4436'); loft([[(x,y,z) for y,z in ((3.0,.75),(1.9,1.35),(-2.9,1.35),(-3.1,.6))] for x in (-1.5,1.5)],M,None,e); [box((.5,5.6,.6),D,e,(sx*1.35,-.1,.45)) for sx in (1,-1)]; [tube((sx*1.35,-2+i*1.0,.36),(sx*1.68,-2+i*1.0,.36),.38,.38,D,e,9) for sx in (1,-1) for i in range(5)]
    t=empty('tur',e,(.1,.35,1.35),(-.05,0,.5)); loft([ring_z(0,1.12,1.15,10),ring_z(.38,1.0,1.02,10),ring_z(.66,.5,.5,10)],M,None,t); tube((0,.9,.3),(0,4.3,.05),.09,.07,D,t,7); return e
# ---------------------------------------------------------------- places
def plain(look=NIGHT,seed=4,hulks=True,sky_=True,berms=True,stones=60,clear=2.2):
    """the old tank range at night"""
    s=reset(look); terrain(1400,64,.5,20,('#8d7f6c','#83765f','#978974'),(0,300,-.36),seed); rd=random.Random(seed); C=[mat(c) for c in ('#6f6456','#7d715f','#94866f')]
    ridge(520,16,'#3a4470',3,1500,120,0,-4)
    for i in range(stones):
        x,y=rd.uniform(-9,9),rd.uniform(-6,34)
        if abs(x)<clear and -3<y<8: continue
        ico(rd.uniform(.06,.26),rd.choice(C),None,(x,y,.02),1,.2,(1.2,1,.7),i)
    if berms:
        for i,(x,y,w) in enumerate(((-16,34,13),(19,46,15),(-30,70,18),(8,88,20))): loft([[(x-w,y-3,-.3),(x+w,y-3,-.3),(x+w,y+3,-.3),(x-w,y+3,-.3)],[(x-w*.8,y-.5,1.9),(x+w*.8,y-.5,1.9),(x+w*.8,y+.5,1.9),(x-w*.8,y+.5,1.9)]],C[i%3],None)
    if hulks: hulk((-9.5,21,-.1),.7,1); hulk((14,33,-.1),-1.1,2); hulk((-24,52,-.1),2.2,3)
    if sky_: heavens()
    return s
def volcano(x,y,r,h,z=0,seed=2,snowline=.52,rock=('#6b6470','#5c5664','#7c7480'),ice=('#eef4fb','#dbe6f5')):
    """a high dormant cone with an ice cap"""
    n=26; rd=random.Random(seed); P=((1,0),(.80,.10),(.62,.24),(.47,.40),(.34,.57),(.23,.74),(.135,.90),(.085,.985),(.05,.95)); rings=[]
    for k,q in P: rings.append([(x+r*k*math.cos(2*pi*i/n)*(1+.10*noise.noise(V((i*.9,k*3,seed)))),y+r*k*math.sin(2*pi*i/n)*(1+.10*noise.noise(V((i*.9,k*3,seed)))),z+h*q*(1+.05*noise.noise(V((i*.7,k*5,seed+3)))) ) for i in range(n)])
    M=[mat(c) for c in rock+ice]; return loft(rings,M,lambda p:(3+rd.randrange(2)) if (p.center.z-z)/h>snowline+.10*noise.noise(p.center/(r*.10)) else rd.randrange(3),None,'volcano')
def slope(look,seed=2,peak=True,rocks=26,clouds=True,pitch=.30):
    """high on the mountain: a snow slope that rises to +X, cloud sea below on the left"""
    s=reset(look); o=terrain(420,60,1.0,9,('#eaf1fa','#dde7f5','#f3f7fc'),(0,120,-.6),seed)
    me=o.data
    for v in me.vertices:
        x=v.co.x; v.co.z+= (x*pitch if x>0 else x*pitch*1.5)
    rd=random.Random(seed); C=[mat(c) for c in ('#6b6470','#5c5664','#7c7480')]
    for i in range(rocks):
        x,y=rd.choice((-1,1))*rd.uniform(3.2,22),rd.uniform(4,70); ico(rd.uniform(.4,1.7),rd.choice(C),None,(x,y,(x*pitch if x>0 else x*pitch*1.5)-.4),1,.25,(1,1.2,.9),i)
    if peak: volcano(150,520,330,250,-70,seed)
    if clouds:
        W=mat('#ffffff' if look is not SNITE else '#8fa2d6')
        for i in range(16): cloud(rd.uniform(26,48),i,None,(-60-rd.uniform(0,260),60+i*32,-62+rd.uniform(-6,6)),W,5,.35)
    return s
def hesco(x,y,n,rot=0,h=1.9):
    e=empty('hesco',None,(x,y,0),(0,0,rot)); [box((1.55,1.4,h),mat(('#b39c74','#a68f69')[i%2]),e,(i*1.6,0,h/2),(0,0,0),.96) for i in range(n)]; return e
def lamp(x,y,h=7,face=(0,-1),size=.34):
    tube((x,y,0),(x,y,h),.09,.06,mat('#4a4a50'),None,6); d=V((face[0],face[1],-.45)); q=box((1.1,.18,size*1.5),mat('#4a4a50'),None,(x,y,h)); [disc(None,(x+a,y+face[1]*.12,h),d,size*.55,mat('#fff3c4',1.25,1,False),9) for a in (-.32,.32)]
def iraqi(i,loc=(0,0,0),rot=0,arms='rifle'):
    J=L_().trooper(('#b49a70','#8f7350','#c9b48c'),'#6f6a4c',('#b98258','#a8734c','#c48f64')[i%3],'#1d1612',(1.74,1.78,1.70)[i%3],loc,rot,i+9,False,True,arms); box((.07,.018,.018),mat('#1d1612'),J['head'],(0,.137,-.042)); return J
def point(J,rot=0):   # rifle levelled
    for o in list(J['body'].children):
        if o.name.startswith('rifle'): o.location=(.08,.36,.40); o.rotation_euler=(0,0,.02)
    reach(J,'R',(.12,.26,.32),(1,-.3,-.7)); reach(J,'L',(.05,.56,.36),(-1,-.3,-.8)); pose(J,head=(-.05,0,-.12),legL=.22,legR=-.22,shinL=-.18,shinR=-.12)
