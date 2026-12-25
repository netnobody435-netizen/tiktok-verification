"""Ross Pixler: two nights lost, one sky."""
import random
from lp import *
SLUG='pixler'; FPS=30; END=75.3; PCT=67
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
T={'s01':(0,2.4),'s02':(2.4,5.0),'s03':(5.0,8.35),'s04':(8.35,9.95),'s05':(9.95,12.0),'s05b':(12.0,13.95),'s06':(13.95,15.75),'s06b':(15.75,17.3),'s07':(17.3,19.1),'s07b':(19.1,20.85),'s08':(20.85,23.1),'s09':(23.1,24.6),'s09b':(24.6,26.2),'s10':(26.2,27.95),'s10b':(27.95,29.15),'s11':(29.15,31.25),'s12':(31.25,33.2),'s12b':(33.2,35.3),'s13':(35.3,37.9),'s13b':(37.9,40.15),'s14':(40.15,41.95),'s15':(41.95,43.8),'s16':(43.8,45.75),'s17':(45.75,47.75),'s17b':(47.75,49.65),'s18':(49.65,51.0),'s19':(51.0,53.1),'s19b':(53.1,55.2),'s20':(55.2,57.0),'s21':(57.0,58.45),'s22':(58.45,60.6),'s22b':(60.6,61.9),'s22c':(61.9,63.1),'s23':(63.1,65.45),'s24':(65.45,67.2),'s24b':(67.2,69.35),'s25':(69.35,72.0),'s26':(72.0,75.3)}
HIT1=39.35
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
NIGHT=dict(sun=(-.5,-.68,.52),sunc='#b4c8ff',sunp=2.6,amb_up='#6b82ca',amb_dn='#424f82',fog='#2a3768',fogd=300,sky_top='#0a1132',sky_hor='#2f4078',sky_bot='#1d2850',ao=.4)
IRAQ=dict(sun=(-.55,-.35,.62),sunc='#ffe7bd',sunp=2.9,amb_up='#b9c0cf',amb_dn='#a88c6c',fog='#ecd3a6',fogd=230,sky_top='#8fb0c4',sky_hor='#f3ddb2',sky_bot='#e6cb9c',ao=.45)
SNOW=dict(sun=(-.6,.25,.5),sunc='#ffe4bc',sunp=2.0,amb_up='#92aade',amb_dn='#8693bd',fog='#d5e0f0',fogd=520,sky_top='#2f6fc0',sky_hor='#cfe2f2',sky_bot='#d5e0f0',ao=.4)
SNITE=dict(sun=(-.5,-.5,.6),sunc='#b4c8ff',sunp=1.8,amb_up='#6880c6',amb_dn='#44528a',fog='#33437a',fogd=700,sky_top='#0b1438',sky_hor='#3a4f8c',sky_bot='#33437a',ao=.4)
DAWNL=dict(sun=(.62,-.38,.30),sunc='#ffc08a',sunp=2.7,amb_up='#8f9ac8',amb_dn='#7a6470',fog='#e0b79c',fogd=260,sky_top='#5670b4',sky_hor='#ffd0a0',sky_bot='#dcb49a',ao=.4)
EVE=dict(sun=(-.62,.45,.26),sunc='#ffb473',sunp=2.7,amb_up='#8e86ba',amb_dn='#8a5a5c',fog='#f0a878',fogd=190,sky_top='#434a86',sky_hor='#ffc088',sky_bot='#f0a878',ao=.4)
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
    J=fig(col,pants,SK_,hair,None,None,None,loc,rot,h); hd=J['head']; loft([[(x,y-.028,z) for x,y,z in ring_z(.035,.158,.172,10)],[(x,y-.028,z) for x,y,z in ring_z(.115,.150,.164,10)],[(x,y-.028,z) for x,y,z in ring_z(.205,.075,.085,10)]],mat(cap),None,hd); box((.34,.20,.52),mat(pack),J['body'],(0,-.23,.26),(0,0,0),.86); tube((-.18,-.24,.56),(.18,-.24,.56),.07,.07,mat('#5a6a7a'),J['body'],6)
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
    J=L_().trooper(('#b49a70','#8f7350','#c9b48c'),'#6f6a4c',('#b98258','#a8734c','#c48f64')[i%3],'#1d1612',(1.74,1.78,1.70)[i%3],loc,rot,i+9,False,True,arms); box((.05,.012,.011),mat('#1d1612'),J['head'],(0,.136,-.043)); return J
def point(J,rot=0):   # rifle levelled
    for o in list(J['body'].children):
        if o.name.startswith('rifle'): o.location=(.08,.36,.40); o.rotation_euler=(0,0,.02)
    reach(J,'R',(.12,.26,.32),(1,-.3,-.7)); reach(J,'L',(.05,.56,.36),(-1,-.3,-.8)); pose(J,head=(-.05,0,-.12),legL=.22,legR=-.22,shinL=-.18,shinR=-.12)

# ---------------------------------------------------------------- shots
def lone(s,x=0,y=3.2): J=pix((x,y,0),pi); return J
def s01():   # one man in the middle of nothing, turning to look
    s=plain(); J=lone(s)
    def f(t):
        k=ease((t-.2)/.9)-1.6*ease((t-1.35)/.9); J['root'].rotation_euler=(0,0,pi+.55*k); pose(J,head=(.06,0,.55*k),body=(-.03,0,.10*k),legL=.10,legR=-.10,shinL=-.10,shinR=-.06); reach(J,'R',(.33,.12+.05*k,-.10),(.7,-.8,-.3)); reach(J,'L',(-.31,.16-.05*k,-.08),(-.7,-.8,-.3))
    join(J,f); return lambda t:aim(s.camera,V((.35-.12*t,.35+.10*t,1.28)),V((.02,3.2,1.52)),31,.01)
def s02():   # up and back, until he is a dot under the whole sky
    s=plain(clear=1.5); J=lone(s); join(J,lambda t:(setattr(J['root'],'rotation_euler',(0,0,pi-.5+.35*t)),pose(J,head=(.10,0,-.3+.25*t)),reach(J,'R',(.33,.10,-.12),(.7,-.8,-.3)),reach(J,'L',(-.32,.10,-.12),(-.7,-.8,-.3))))
    k=lambda t:ease(t/2.75); return lambda t:aim(s.camera,V((.2+2.5*k(t),-1.4-22*k(t)**1.4,1.5+6.0*k(t))),V((0,3.2+22*k(t),1.3+6.5*k(t))),30,.0)
def s03():
    s=reset({**IRAQ,'sun':(.5,.6,.5),'fogd':150}); L=L_(); L.ground(); hesco(-9.5,-9,12); [box((3.2,5,2.6),mat('#a9946f'),None,(x,-14,1.3)) for x in (-6,-1.5,3.5)]; J=bradley(); J['root'].location=(3.1,-8.5,0); J['root'].rotation_euler=(0,0,.75); [palm((x,-26-(i%3)*5,0),7+i%3,i) for i,x in enumerate((-9,-5,1,6,10))]
    b,h=pbust(); on(h,lambda t:setattr(h,'rotation_euler',(.02*math.sin(t*1.6),0,.45-.45*ease((t-.25)/.9)))); on(b,lambda t:setattr(b,'location',(.05,0,.62+.005*math.sin(t*2))))
    return lambda t:aim(s.camera,V((-.30+.10*t,2.75-.13*t,1.10)),V((.02,0,.96)),40,-.01)
def s04():   # the same stars; the camera comes down on a mountain
    s=reset({**SNITE,'fogd':1500}); heavens(380,5,True); volcano(20,620,430,300,-60,2); ridge(330,52,'#46568f',4,1500,140,0,-30); terrain(500,40,3,24,('#c9d6f2','#b9c8ea','#d6e0f6'),(0,120,-9),3)
    for i in range(12): cloud(40,i,None,(-240+i*45,430-(i%3)*40,-22),mat('#5a6cae'),5,.3)
    return lambda t:(lambda k:aim(s.camera,V((0,0,14)),V((8,300,250-205*k)),30,0))(ease(t/1.5))
def rope(a,b,sag=.35,col='#d9483a'):
    n=8; o=[tube((0,0,0),(0,0,1),.016,.016,mat(col),None,4) for _ in range(n)]
    def fn(t):
        A,B=a(t),b(t); P=[A.lerp(B,i/n)-V((0,0,sag*4*(i/n)*(1-i/n))) for i in range(n+1)]
        for q,u,v in zip(o,P,P[1:]): q.rotation_mode='QUATERNION'; q.location=u; q.rotation_quaternion=(v-u).to_track_quat('Z','Y'); q.scale=(1,1,(v-u).length)
    on(o[0],fn); [on(q,lambda t:None) for q in o[1:]]
RED,BLU='#d2553a','#3f86bd'
SZ=lambda x,y:(x*.30 if x>0 else x*.45)-.42
def s05():   # two of them on the side of the mountain
    s=slope(SNOW); A=climber(RED); B=climber(BLU,'#4a4038',cap='#d9a03c',pack='#5a7a4a',h=1.74); v=.75
    walk(A,lambda t:(.7+.05*t,9+v*t,SZ(.7,0)),v,0); walk(B,lambda t:(.35+.05*t,5.6+v*t,SZ(.35,0)),v,1.6); wp=L_().wp; rope(lambda t:wp(A['body'],(0,-.1,.02)),lambda t:wp(B['body'],(0,.15,.02)))
    return lambda t:aim(s.camera,V((-1.7,-.6+.5*t,2.2)),V((3.2,24,5.8)),31,.0)
def s05b():   # white-out: no path in any direction
    s=reset({**SNOW,'fogd':17,'fog':'#dfe7f1','sky_top':'#cfdbea','sky_hor':'#e6edf5','sky_bot':'#dfe7f1','sunp':1.5,'sun':(-.4,-.4,.7)}); terrain(200,60,.5,8,('#eaf1fa','#dde7f5','#f3f7fc'),(0,40,-.3),4)
    for i,(x,y,r) in enumerate(((-3.6,9,1.1),(4.2,13,1.5),(-6,19,2.2),(1.2,24,1.6))): ico(r,mat('#6b6470'),None,(x,y,0),1,.25,(1,1,1.2),i)
    A=climber(RED); B=climber(BLU,'#4a4038',cap='#d9a03c',pack='#5a7a4a',h=1.74)
    join(A,lambda t:(setattr(A['root'],'location',(-.42,5.0,0)),setattr(A['root'],'rotation_euler',(0,0,.7-1.5*ease((t-.1)/1.5))),pose(A,head=(.05,0,.6-1.2*ease((t-.3)/1.1)),legL=.1,legR=-.1),reach(A,'R',V((.32,.10,-.10)).lerp(V((.10,.26,.72)),ease((t-.2)/.5)),(1,-.2,-.5)),reach(A,'L',(-.32,.12,-.1),(-.8,-.6,-.3))))
    join(B,lambda t:(setattr(B['root'],'location',(.62,5.6,0)),setattr(B['root'],'rotation_euler',(0,0,-1.2+.5*t)),pose(B,body=-.16,head=(-.15,0,.3)),reach(B,'R',(.22,.22,.0),(.8,-.6,-.3)),reach(B,'L',(-.24,.20,.0),(-.8,-.6,-.3))))
    L_().dust(130,((-4,4),(.6,12),(.1,5)),3,(.015,.045),('#ffffff','#eef3fb'),(3.4,.2,-.4),.6)
    return lambda t:aim(s.camera,V((-.5+.45*t,-.4,1.5)),V((.05,5.2,1.35)),33,.02-.02*t)
def huddle(s,A,B,up=0):   # the friend sits against a rock
    ico(1.5,mat('#6b6470'),None,(.75,6.9,.3),1,.18,(1.5,1,1.05),3); ico(.8,mat('#5c5664'),None,(-1.6,7.3,.1),1,.2,(1.2,1,.9),5)
def sitting(J,loc,yaw,head=-.25):
    J['root'].location=(loc[0],loc[1],loc[2]-.78*J['root'].scale[0]); J['root'].rotation_euler=(0,0,yaw); pose(J,legL=2.2,legR=2.1,shinL=-2.15,shinR=-1.95,body=.04,head=(head,0,.10)); reach(J,'R',(.10,.36,.20),(.9,-.3,-.7)); reach(J,'L',(-.08,.37,.22),(-.9,-.3,-.7))
def s06():   # locked frame, the stars wheel over them
    s=reset({**SNITE,'fogd':900}); e=heavens(420,5,True,1.25); terrain(300,60,.7,9,('#c9d6f2','#b9c8ea','#d6e0f6'),(0,110,-.45),6); volcano(-90,560,300,210,-60,4); ridge(420,40,'#46568f',6,1500,140,60,-20); ax=V((0,math.cos(LAT),math.sin(LAT)))
    A=climber(RED); B=climber(BLU,'#4a4038',cap='#d9a03c',pack='#5a7a4a',h=1.74); huddle(s,A,B); join(B,lambda t:sitting(B,(.62,5.25,.0),pi+.55,-.30+.02*math.sin(t*3))); join(A,lambda t:sitting(A,(-.15,5.20,.0),pi-.45,-.05+.25*ease((t-.3)/.8)))
    e.rotation_mode='QUATERNION'; from mathutils import Quaternion as Q; on(e,lambda t:setattr(e,'rotation_quaternion',Q(ax,-.75+.62*t)))
    return lambda t:aim(s.camera,V((.15,-1.0,1.25)),V((.12,6,2.45)),27,.0)
def s06b():   # he tries to lift him. It does not work
    s=reset({**SNOW,'fogd':300,'sun':(-.55,-.45,.42),'sunc':'#ffdcae'}); terrain(300,60,.7,9,('#eaf1fa','#dde7f5','#f3f7fc'),(0,110,-.45),6); volcano(-90,560,300,210,-60,4); ridge(420,40,'#8fa6cf',6,1500,140,60,-20)
    A=climber(RED); B=climber(BLU,'#4a4038',cap='#d9a03c',pack='#5a7a4a',h=1.74); huddle(s,A,B)
    def fb(t): k=ease((t-.15)/.55)*(1-ease((t-.85)/.4)); sitting(B,(.16+.05*k,4.95,.0+.26*k),-pi/2-.55,-.40+.15*k); pose(B,legL=2.2-.6*k,legR=2.1-.7*k,shinL=-2.15+.6*k,shinR=-1.95+.6*k)
    def fa(t): k=ease((t-.15)/.55)*(1-ease((t-.85)/.4)); A['root'].location=(-.62,5.02,0); A['root'].rotation_euler=(0,0,-pi/2-.12); pose(A,body=-.75+.22*k,head=(.35,0,-.1),legL=.55,shinL=-.75,legR=-.05,shinR=-.55); reach(A,'R',(.12,.44,.02+.1*k),(1,-.3,-.6)); reach(A,'L',(-.10,.48,.06+.1*k),(-1,-.3,-.6)); A['body'].location=(0,0,.86)
    join(B,fb); join(A,fa); return lambda t:aim(s.camera,V((-.15+.06*t,1.2+.08*t,1.10)),V((-.05,5.2,.80)),36,.01)
def s07():   # one line of footprints
    s=slope({**SNOW,'sun':(.55,.35,.42)},5); A=climber(RED); v=1.25; P=lambda t:(-.4+.10*math.sin(t),7+v*t,SZ(-.4,0)); walk(A,P,v,0,0)
    quads([((-.4+(-.11 if i%2 else .11),6.8+v*2-i*.62-1.2,SZ(-.4,0)+.13),(.07,0,0),(0,.16,0)) for i in range(18)],mat('#a9bcdd'))
    return lambda t:aim(s.camera,V((1.0,1.0+.5*t,3.9-.2*t)),V((-2.0,24,-1.0)),32,-.02)
def s07b():   # over the friend's shoulder: a line of people is coming, he is in front
    s=reset({**SNOW,'sun':(-.45,-.5,.45),'fogd':260}); terrain(300,60,.6,9,('#eaf1fa','#dde7f5','#f3f7fc'),(0,110,-.40),8); volcano(130,560,300,230,-60,3); ridge(420,46,'#8fa6cf',8,1500,140,-60,-20)
    B=climber(BLU,'#4a4038',cap='#d9a03c',pack='#5a7a4a',h=1.74); join(B,lambda t:(sitting(B,(.70,2.9,.12),.10,-.35+.55*ease((t-.35)/.5)),reach(B,'L',V((-.10,.30,.08)).lerp(V((-.36,.30,.92)),ease((t-.65)/.5)),(-1,-.2,-.4))))
    v=1.5
    for i,(x,y,c) in enumerate(((-.35,10.5,RED),(-1.15,12.6,'#e0a63a'),(.25,13.8,'#5f9a6a'),(-.55,15.8,'#e0a63a'))):
        J=climber(c,cap=('#2f3a5c','#8a3b34','#f0e6d0','#3a5a48')[i],pack=('#d9a03c','#a8483c','#4a6a8a','#a8483c')[i],h=(1.78,1.7,1.8,1.74)[i]); walk(J,lambda t,x=x,y=y:(x,y-v*t,0),v,i*1.8,pi,(lambda t,J=J:reach(J,'R',(.30,.12,.92),(1,-.1,-.2))) if i==0 else None)
    return lambda t:aim(s.camera,V((1.15-.1*t,.35,1.45)),V((-.10,10,1.15)),33,.01)
def convoy(v,y0=0,n=4,dust_=True,parent=None):
    """Bradley, two trucks, Bradley"""
    L=L_(); R=[]
    for i in range(n):
        if i in (0,3): J=bradley(lambda t:v*t,parent=parent); r=J['root']
        else: r=L.humvee(parent=parent)
        moves(r,lambda t,i=i:(0,y0-i*13+v*t,.01*math.sin(t*15+i))); R.append(r)
        if dust_:
            for k in range(7):
                o=ico(1,mat(('#e2c99c','#d6ba8a')[k%2]),parent,sub=1,jit=.2,seed=k+i*9); ph=k/7; on(o,lambda t,o=o,i=i,ph=ph:(lambda a:(setattr(o,'location',(math.sin(ph*30)*1.3,y0-i*13-3.4+v*t-a*7,.4+1.0*a)),setattr(o,'scale',((.25+1.3*a)*(1-a)**.6,)*3)))((t*.8+ph)%1))
    return R
def s08():
    L=L_(); s=L.farm({**IRAQ,'ao':1.0,'fogd':330},62); L.poles(7.5,-30,8); convoy(6.5,8); box((900,46,.3),mat('#8fb0ac'),None,(0,210,.1)); [palm((x*9-60,182+(x%3)*4,0),8+x%3,x,sway=.03) for x in range(14)]
    return lambda t:aim(s.camera,V((-15+1.2*t,-34+5.0*t,19-1.0*t)),V((1.5,16+6.0*t,1.0)),33,-.02)
def s09():   # beside the tracks
    L=L_(); s=L.farm({**IRAQ,'sun':(.6,-.35,.5)},46,dense=.8); R=convoy(5.5,6); return lambda t:aim(s.camera,V((5.6,.3+5.5*t,1.0))+shake(t,.02,8),V((-.1,7.4+5.5*t,2.0)),31,.02)
def s09b():   # head on
    L=L_(); s=L.farm({**IRAQ,'sun':(-.55,-.5,.5),'fogd':120},70,dense=.8); R=convoy(4.6,0,3,True,empty('go',None,(.2,21,0),(0,0,pi))); return lambda t:aim(s.camera,V((-1.7,.2,1.25)),V((.10,17,2.1)),36,-.01)
def s10():   # a patch of road that is not like the rest
    s=reset({**IRAQ,'sun':(-.6,.35,.34),'sunc':'#ffdba6','fogd':60}); terrain(120,150,.10,1.2,('#dcc296','#d2b688','#e4cca2'),(0,50,-.05),4); L=L_(); quads([((s_*1.2,30,.075),(.25,0,0),(0,29.2,0)) for s_ in (-1,1)],mat('#c4a676')); J=bradley(lambda t:3.4*t); moves(J['root'],lambda t:(-1.2+1.2,9.6-3.4*t+0,0),lambda t:(0,0,pi)); 
    loft([[(.98+a*.62*math.cos(q),1.15+a*.5*math.sin(q),z) for q in [2*pi*i/11 for i in range(11)]] for a,z in ((1.0,.02),(.8,.085),(.35,.11))],[mat('#b8986a'),mat('#ab8b5f')],lambda p:p.index%2,None); [ico(.025+.02*(i%3),mat('#a88a60'),None,(.98+.75*math.cos(i*2.4),1.15+.6*math.sin(i*2.4),.06),1,.2,(1,1,1),i) for i in range(12)]
    L.dust(50,((-2,2),(.3,7),(.05,2)),5,(.004,.014),('#f0d8a8','#c9a878'),(.35,-.2,.05))
    return lambda t:aim(s.camera,V((.55+.10*t,-.55+.10*t,.36)),V((.62,3.2,.62)),30,.02)
def s10b():   # from the far side of the palms
    L=L_(); s=L.farm({**IRAQ,'ao':1.0,'fogd':420},95,dense=1.2); p=(2,150,0); pixel_fx('explosions/big-explosion',(2,150,1),1.5,.02,(0,-1),speed=.8); puffs((2,150,0),.05,34,16,6,('#d8bf94','#c2a578','#a98d64'),3,(3.2,5.5),(2.4,5.0),.6)
    return lambda t:aim(s.camera,V((-9,30,5.2))+shake(t,.10*math.exp(-max(0,t-.25)*4)*(t>.25),13),V((0,150,14)),40,.0)
def crossed(x,y,rot=0):
    """rifle, helmet, boots: the soldiers' own memorial"""
    e=empty('cross',None,(x,y,0),(0,0,rot)); L=L_(); r=L.rifle(e,(0,0,.60),(-pi/2,0,0)); h=empty('hh',e,(0,.0,.99)); L.helmet(h,ACU,.95,.0); [box((.10,.27,.10),mat('#b59a70'),e,(sx*.075,-.16,.07)) and box((.09,.12,.20),mat('#a88c62'),e,(sx*.075,-.09,.16)) for sx in (1,-1)]; box((.5,.5,.06),mat('#8d7650'),e,(0,-.05,.0)); return e
def s11():
    s=reset({**EVE,'sun':(-.55,.55,.26),'fogd':70}); L_().ground(('#a8845f','#9c7a57','#b48f68'),300,40,.10); disc(None,(-30,260,34),(0,-1,0),13,mat('#fff0c4',1.05,1,False),28).visible_shadow=False; [crossed(x,y,pi) for x,y in ((-.72,5.2),(0,5.0),(.72,5.2))]; hesco(-14,24,18); L_().dust(30,((-2,2),(1.5,6),(.1,2)),3,(.004,.012),('#ffd9a0','#ffc58a'),(.10,.02,.02))
    return lambda t:aim(s.camera,V((-.22+.12*t,1.35+.16*t,.92)),V((0,5.1,.86)),35,.0)
def smoke_(x,y,h=26,w=3.4,seed=4): column((x,y,.5),h,w,18,seed,('#3f3833','#54493f','#6b5c4c'),(.30,.05),.10,fire=False)
def s12():   # behind the second vehicle, the handset in his good hand
    L=L_(); s=L.farm({**IRAQ,'sun':(-.5,-.55,.5),'fogd':120,'sky_top':'#8c9aa0','sunc':'#ffdca8'},40,dense=.8); smoke_(-7,34); B=bradley(); B['root'].location=(1.9,6.6,0); B['root'].rotation_euler=(0,0,-.25)
    J=pix((.0,3.55,0),pi+.35,True); N=lib('nadal'); q=N.handset(J['foreR'],(0,.02,-.33),(1.45,0,0)); 
    def f(t):
        J['root'].location=(-.02,3.6,-.40); J['root'].rotation_euler=(0,0,pi+.25); pose(J,legL=1.45,shinL=-1.45,legR=-.05,shinR=-1.5,body=(-.16+.02*math.sin(t*4),0,0),head=(.12,0,.50-.75*ease((t-.5)/.6))); reach(J,'R',(.215,.03,.67),(1,.1,-.5)); reach(J,'L',(-.10,.24,.02),(-1,-.4,-.4))
    join(J,f); T_=troop(1,(-1.55,5.2,0),.4); join(T_,lambda t:(kneel(T_),setattr(T_['root'],'location',(-1.55,5.4,-.42)))); L.dust(40,((-2,2),(1,7),(.1,2.6)),5,(.006,.02),('#e8cda0','#a88a60'),(.5,.05,.04))
    return lambda t:aim(s.camera,V((-.55+.12*t,.75+.12*t,1.0))+shake(t,.025,5),V((.05,3.8,.86)),36,.02)
def s12b():   # the gunship comes in low over him
    L=L_(); s=L.farm({**IRAQ,'sun':(-.5,-.55,.5),'fogd':300,'sky_top':'#8c9aa0'},120,dense=1); smoke_(-16,70,34,5); B=bradley(); B['root'].location=(3.6,17,0); B['root'].rotation_euler=(0,0,.2); [join(J,lambda t,J=J:(kneel(J),setattr(J['root'],'location',(J['x'],14.2,-.42)))) for J in [dict(troop(i,(x,14.2,0),0),x=x) for i,x in ((0,1.2),(2,-.6))]]
    A=apache(); moves(A,lambda t:V((-3.2+2.2*t,-6+17*t,10.5-.25*t))+shake(t,.12,3),lambda t:(-.16,.10,-.10)); lib('nadal').tracers([(-1.5,10,9.6)],(9,160,2),10,.35,.09,3,'#ffd98a',4,3.0,.07,.95,1.7)
    return lambda t:aim(s.camera,V((0,1.0,1.5))+shake(t,.03,6),V((-.2+1.6*ease(t/2),30,9.5-3.2*ease(t/2.1))),27,.0)
def s13():   # loaded into another one
    L=L_(); s=L.farm({**EVE,'fogd':170},50,dense=.8); v=4.4; B=bradley(lambda t:v*t); moves(B['root'],lambda t:(0,5+v*t,.012*math.sin(t*16)))
    for k in range(12): o=ico(1,mat(('#c9a692','#b8937f')[k%2]),None,sub=1,jit=.2,seed=k); ph=k/12; on(o,lambda t,o=o,ph=ph:(lambda a:(setattr(o,'location',(math.sin(ph*40)*1.4,1.6+v*t-a*4.2,.25+.5*a)),setattr(o,'scale',((.08+.26*a)*(1-a)**.6,)*3)))((t*.7+ph)%1))
    disc(None,(-60,420,45),(0,-1,0),22,mat('#fff0c4',1.05,1,False),28).visible_shadow=False; smoke_(-34,150,60,8)
    return lambda t:aim(s.camera,V((-3.4+.35*t,-4.2+v*t*.92,1.7))+shake(t,.02,6),V((.2,8+v*t,1.75)),32,.0)
def s13b():   # the ground opens under its side
    L=L_(); s=L.farm({**EVE,'fogd':170},40,dense=.8); v=4.4; h0=at('s13b',HIT1); y=lambda t:3.5+v*min(t,h0)+1.1*out((t-h0)/.7)*(t>h0); B=bradley(lambda t:y(t)-3.5,plates=False); k=lambda t:(lambda u:0 if u<0 else math.exp(-2.6*u)*math.sin(min(u*9,pi*1.0)) if u<pi/9 else 0)(t-h0)
    def f(t): u=t-h0; a=0 if u<0 else .26*math.sin(min(pi/2,u*9))*(1 if u<.18 else math.exp(-(u-.18)*4))-.05*(u>.0)*min(1,u*3); B['root'].location=(0,y(t),0 if u<0 else .30*max(0,math.sin(min(pi,u*7)))); B['root'].rotation_euler=(0,-a,.0 if u<0 else -.10*out(u/.6))
    on(B['root'],f); P=[]; Y0=3.5+v*h0; bpy.context.view_layer.update()
    for i in range(6):
        for j in range(2):
            for side in (-1,1):
                w=mat((TAN,TAN2)[(i+j)%2]); q=box((.10,.86,.42),w,B['hull'],(side*1.50,-2.35+i*.92,1.00+j*.46))
                if side<0: on(q,lambda t,q=q:setattr(q,'scale',(1,1,1) if t<h0 else (.0001,)*3)); g=box((.10,.86,.42),w,None,(side*1.56,Y0-2.35+i*.92,1.02+j*.47)); P.append(g)
    rd=random.Random(4)
    for i in range(26): P.append(box((rd.uniform(.12,.4),)*3,mat(rd.choice(('#a8845f','#7f6246','#c29a70'))),None,(-1.9-rd.uniform(0,1.4),Y0+rd.uniform(-2,2),.3+(i%3)*.45),(rd.random(),0,0)))
    n0=len(ANIM); simulate([rigid(o,(.05,.42,.20) if i<12 else (o.dimensions.x/2,)*3,hold=99) for i,o in enumerate(P)],T['s13b'][1]-T['s13b'][0]+.2,0,[dict(t=h0,pos=(-1.2,Y0,-.4),radius=5,speed=11)])
    for o in P: on(o,lambda t,o=o:setattr(o,'scale',(1,1,1) if t>=h0 else (.0001,)*3))
    pixel_fx('explosions/big-explosion',(-2.6,Y0+.6,.2),.40,h0,(-.5,-1),speed=1.1); puffs((-2.4,Y0+.3,0),h0+.03,16,3.4,1.6,('#d9a884','#b98c68','#a3785a'),3,(.7,1.3),(.35,.85),.5); disc(None,(-60,420,45),(0,-1,0),22,mat('#fff0c4',1.05,1,False),28).visible_shadow=False
    return lambda t:aim(s.camera,V((-5.6,-3.6+.6*t,1.5))+shake(t,.22*math.exp(-(t-h0)*3) if t>h0 else .02,13),V((.0,Y0-.2,1.75)),31,.0)
WARD=dict(sun=(-.62,.30,.55),sunc='#ffe6bd',sunp=2.4,amb_up='#a9b8c8',amb_dn='#8a8a90',fog='#9fb0b4',fogd=0,sky_top='#9fb0b4',sky_hor='#b7c4c4',sky_bot='#7a8486',ao=.4)
def ward(look=WARD):
    s=reset(look); box((7,9,.1),mat('#a8aca4'),None,(0,1,-.05)); box((7,.1,3.4),mat('#b9c6c2'),None,(0,3.0,1.7)); box((7,.06,1.0),mat('#93a8a6'),None,(0,2.95,.5)); quads([((-3.2+i*1.0,1,.004),(.008,0,0),(0,4,0)) for i in range(7)],mat('#969a92'))
    P=lib('pirga'); b=P.bed((.15,1.55,0),pi/2,'#8fb0b8',None,'#c9ccc8'); tube((.62,2.35,0),(.62,2.35,1.95),.018,.018,mat('#c9ccc8'),None,6); box((.36,.02,.02),mat('#c9ccc8'),None,(.62,2.35,1.95)); bag=empty('iv',None,(.48,2.33,1.93)); box((.15,.05,.26),mat('#dfeef2'),bag,(0,0,-.17)); tube((0,0,-.30),(-.02,0,-.50),.006,.006,mat('#dfeef2'),bag,4)
    box((1.5,.05,1.3),mat('#efeee6'),None,(-1.35,2.92,1.95)); quads([((-1.35,2.88,1.95),(.68,0,0),(0,0,.58))],mat('#fff2cf',1.02)); [box((.04,.03,1.2),mat('#efeee6'),None,(-1.35,2.86,1.95)),box((1.4,.03,.04),mat('#efeee6'),None,(-1.35,2.86,1.95))]; box((.5,.45,.6),mat('#d8d6c8'),None,(-1.35,2.5,.3)); tube((-1.35,2.5,.6),(-1.35,2.5,.72),.035,.04,mat('#bfe0e6'),None,7); return s,b,bag
def s14():
    s,b,bag=ward(); B,h=lib('fike').fikebust(('#cfe0de',),False,None,()); lib('fike').crop_hair(h,HR_); B.location=(-.05,1.55,.80); B.rotation_euler=Matrix(((0,0,-1),(-1,0,0),(0,1,0))).to_euler()
    bl=loft([[(x,1.55+y*w,.70+z) for y,z in ((-.44,-.12),(-.42,.12),(-.24,.32),(.0,.37),(.24,.32),(.42,.12),(.44,-.12))] for x,w in ((-.18,1.0),(-.14,1.06),(0,1.06),(.45,1.0),(.95,.9),(1.12,.8))],mat('#8fb0b8'),None); on(bl,lambda t:setattr(bl,'scale',(1,1,1+.012*math.sin(t*2.4))))
    tube((-.10,1.10,1.02),(.28,1.16,1.10),.070,.062,mat('#f4efe2'),None,8); ico(.055,mat(SK_),None,(.36,1.17,1.10),1,scale=(1.3,1,.8)); loft([[(x_,y_-.02,z) for x_,y_,z in ring_z(zz,w_,d_,12)] for zz,w_,d_ in ((.30,.166,.184),(.36,.162,.182))],mat('#f4efe2'),None,h)
    on(h,lambda t:setattr(h,'rotation_euler',(0,0,.30-.42*ease((t-.5)/.8)))); L_().dust(20,((-1.6,1),(.2,2.4),(.8,2.2)),2,(.003,.007),('#ffe6b0','#ffd694'),(.03,.01,.02))
    return lambda t:aim(s.camera,V((-.30+.07*t,-1.35+.10*t,1.75)),V((-.18,1.62,1.02)),34,.02)
def s15():   # the same room. Only the drip still moves
    s,b,bag=ward(); bl=obj('sheet',[(x,1.55+y,.64+.05*math.sin(x*9+y*5)+z) for x,y,z in ((-.1,-.40,.02),(.4,-.52,-.12),(1.0,-.42,.02),(1.05,.05,.10),(.95,.42,.03),(.35,.40,.06),(.10,.1,.16),(.45,-.05,.20))],[(0,1,7,6),(1,2,3,7),(3,4,5,7),(5,6,7)],mat('#8fb0b8')); on(bag,lambda t:setattr(bag,'rotation_euler',(0,.16*math.sin(t*3.2)*math.exp(-t*.35),0))); q=obj('gown',[(-.55,1.0,.66),(-.25,1.05,.68),(-.2,1.4,.70),(-.5,1.45,.67)],[(0,1,2,3)],mat('#cfe0de'))
    L_().dust(24,((-1.6,1),(.2,2.4),(.8,2.2)),2,(.003,.007),('#ffe6b0','#ffd694'),(.03,.01,.02)); return lambda t:aim(s.camera,V((-.18+.03*t,-1.25-.16*t,1.75)),V((-.15,1.62,1.02)),34,.02)
def s16():   # down the passage and out into the evening
    s=reset(dict(sun=(.12,.86,.34),sunc='#ffbf80',sunp=3.0,amb_up='#9aa6cc',amb_dn='#77708a',fog='#ffc790',fogd=130,sky_top='#5a6aa8',sky_hor='#ffcf98',sky_bot='#e8a878',ao=.4)); W=mat('#8f9ca0'); box((3.0,14,.1),mat('#8a8c88'),None,(0,4,-.05)); [box((.1,14,2.9),W,None,(sx*1.5,4,1.45)) for sx in (1,-1)]; box((3.1,14,.1),mat('#7f8a90'),None,(0,4,2.9)); [box((1.0,.1,2.9),W,None,(sx*1.1,11,1.45)) for sx in (1,-1)]; box((1.3,.1,.7),W,None,(0,11,2.6)); L_().ground(('#c49468','#b5865e','#cfa074'),300,30,.1,loc=(0,160,-.06)); ridge(260,16,'#a87f86',3,900,60,0,-3)
    [box((.10,.95,2.1),mat('#6f7f84'),None,(sx*1.46,y,1.05)) for sx,y in ((-1,5),(1,7.5),(-1,8.6))]; d=empty('door',None,(.62,11.02,0)); box((1.2,.06,2.2),mat('#6a7478'),d,(-.6,0,1.1)); on(d,lambda t:setattr(d,'rotation_euler',(0,0,-1.75)))
    J=pix(); v=1.35; march(J,lambda t:(.02,5.6+v*t,0,0),.92,0,.40,.35); join(J,lambda t:(reach(J,'R',(.31,.10+.14*math.sin(5.8*t),-.10),(.7,-.8,-.2)),reach(J,'L',(-.24,.20,.02),(-.8,-.6,-.4))))
    return lambda t:aim(s.camera,V((-.45,1.6+.7*t,1.40)),V((.05,9,1.36)),32,.0)
def s17():   # it lifts, and takes the only light with it
    s=plain(sky_=True,clear=4); H=hawk(); moves(H,lambda t:V((-1.0-1.5*t*t*.5,12+1.5*t*t,3.6+2.6*t+.6*t*t))+shake(t,.05,4),lambda t:(-.05-.05*t,.05*math.sin(t*1.5),.75+.10*t)); [disc(H,(sx*1.3,-1.4,.6),(sx,0,0),.10,mat(c,1.3,1,False),8) for sx,c in ((1,'#6dff9a'),(-1,'#ff6a5a'))]; disc(H,(0,3.2,-.75),(0,.5,-1),.22,mat('#fff3c4',1.3,1,False),9)
    J=pix((.75,5.2,0),.35); join(J,lambda t:(setattr(J['root'],'location',(.75,5.2,-.10+.10*ease(t))),pose(J,body=(-.45+.35*ease((t-.5)/1.2),0,0),legL=.6-.5*ease((t-.5)/1.2),shinL=-.9+.7*ease((t-.5)/1.2),legR=.1,shinR=-.4+.3*ease((t-.5)/1.2),head=(.10+.35*ease(t/1.8),0,.1)),reach(J,'L',(-.10,.32,.72),(-1,-.2,-.4)),reach(J,'R',(.32,.06,-.08),(.8,-.8,-.2)))); puffs((-1,14,0),-.5,20,7,.9,('#5f6794','#6b7099','#535c88'),4,(1.4,2.4),(.2,.55),.35); L_().dust(60,((-5,5),(2,14),(.05,2.6)),7,(.012,.05),('#7f86b4','#6a719c'),(-2.6,-3.0,.1))
    return lambda t:aim(s.camera,V((.10,.4,1.25))+shake(t,.03*(1-t/2.4),6),V((.05,12,3.4+1.4*t)),29,.0)
def s17b():   # a speck in the sky, then nothing. He turns round: nothing there either
    s=plain(clear=3); l=empty('l',None); disc(l,(0,0,0),(0,-1,0),.8,mat('#ff6a5a',1.3,1,False),7); disc(l,(3,0,0),(0,-1,0),.8,mat('#fff3c4',1.3,1,False),7); moves(l,lambda t:(-34-8*t,300+60*t,78+5*t)); on(l,lambda t:setattr(l,'scale',(max(.001,1-t/1.05),)*3))
    J=pix((0,4.4,0),0); join(J,lambda t:(setattr(J['root'],'rotation_euler',(0,0,.15-2.3*ease((t-.75)/1.0))),pose(J,body=-.03,head=(.25*(1-ease((t-.6)/.4)),0,.2-.55*math.sin(pi*ease((t-.6)/1.2))),legL=.08,legR=-.08),reach(J,'R',(.33,.10,-.10),(.7,-.8,-.3)),reach(J,'L',(-.32,.12,-.10),(-.7,-.8,-.3)))); return lambda t:aim(s.camera,V((-.25,-.2-.25*t,1.35)),V((-.1,6,2.0)),27,.0)
def s18():
    s=plain(hulks=False,stones=20); b,h=pbust(False); b.location=(.02,3.2,.62); b.rotation_euler=(0,0,pi); on(h,lambda t:setattr(h,'rotation_euler',(-.10+.50*ease((t-.15)/.6),0,.20-.20*ease(t/.7))))
    return lambda t:aim(s.camera,V((.40-.05*t,.55+.05*t,1.02)),V((0,3.2,1.10)),40,-.01)
def s19():   # signature: seven stars, two of them point
    s=plain(clear=2.6); D={k:sky_dir(*q) for k,q in DIP.items()}; p=sky_dir(*POL); c=['alkaid','mizar','alioth','megrez','phecda','merak','dubhe','megrez']; t0=.10
    for a,b in zip(c,c[1:]): seg(D[a],D[b],t0,.13); t0+=.10
    seg(D['dubhe'],p,.95,.55,.0014); st=star(p,.011,mat('#fff3c4',1.15,1,False),None,1470); on(st,lambda t:setattr(st,'scale',(1,1,1) if t>1.45 else (.0001,)*3))
    J=pix((-.34,2.1,0),-.12); join(J,lambda t:(pose(J,head=(.42,0,-.45+.65*ease((t-.95)/.6)),body=(.03,0,0)),reach(J,'L',(-.30,.10,-.10),(-.7,-.8,-.3)),reach(J,'R',(.31,.12,-.10),(.7,-.8,-.3))))
    return lambda t:(lambda k:aim(s.camera,V((-.15,-.9,1.15)),V((-.15,-.9,1.15))+sky_look(24-9*k,17+2*k),21,0))(ease((t-.5)/1.3))
def sky_look(az,alt): a,z=math.radians(az),math.radians(alt); return V((math.sin(a)*math.cos(z),math.cos(a)*math.cos(z),math.sin(z)))*100
def s19b():   # south: the star is behind him now
    s=plain(clear=2.6); v=1.3; J=pix(rot=pi); march(J,lambda t:(.30-.06*t,5.3-v*t,0,pi),.92,0,.40,.30); join(J,lambda t:(reach(J,'R',(.31,.10+.14*math.sin(5.8*t),-.10),(.7,-.8,-.2)),reach(J,'L',(-.24,.20,.02),(-.8,-.6,-.4)))); st=star(sky_dir(*POL),.0085,mat('#fff3c4',1.15,1,False),None,1470)
    return lambda t:aim(s.camera,V((.35,-.4-.75*t,.80)),V((.35,-.4-.75*t,.80))+sky_look(1.5,17),25,.0)
def s20():   # over a rise, and there it is
    s=plain(sky_=True,clear=2.6,berms=False,hulks=False); hulk((-4.6,9,-.1),.5,2); loft([[(x,30+a,z) for x in (-200,-90,-30,0,30,90,200)]+[(x,30+a+1,-9) for x in (200,90,30,0,-30,-90,-200)] for a,z in ((-26,-.6),(0,1.0),(26,-.6))],mat('#8d7f6c'),None); L=[]
    for i,x in enumerate((-26,-17,-9,0,8,18,27,33)): o=disc(None,(x*1.25+4,240,5.6+.9*math.sin(i*2)),(0,-1,0),(1.7,1.2,2.0,1.4,2.2,1.3,1.7,1.2)[i],mat('#ffe6a0',1.3,1,False),8); o.visible_shadow=False; on(o,lambda t,o=o,i=i:setattr(o,'location',(0,0,-9+9*ease((t-.72-.04*i)/.35))))
    v=1.35; J=pix(); march(J,lambda t:(.45,9.5+v*t,lambda_z(9.5+v*t),0),.92,0,.40,.30); join(J,lambda t:(reach(J,'R',(.31,.10+.14*math.sin(5.8*t),-.10),(.7,-.8,-.2)),reach(J,'L',(-.24,.20,.02),(-.8,-.6,-.4)))); q=lambda t:ease((t-.35)/1.0)
    return lambda t:aim(s.camera,V((-.2,3.6+1.1*t,1.05+1.9*q(t))),V((.6,40,-1.2-4.0*q(t))),31,.0)
def lambda_z(y): return -.6+1.6*max(0,min(1,(y-4)/26))
IQ=dict(sun=(.25,.62,.55),sunc='#ffe2a0',sunp=2.8,amb_up='#7384c0',amb_dn='#4a5480',fog='#2a3560',fogd=130,sky_top='#0a1132',sky_hor='#2a386c',sky_bot='#1d2850',ao=.6)
def fort(look=IQ,flag=True):
    s=plain(look,hulks=False,berms=False,stones=24,clear=3,sky_=True); hesco(-17,15,10); hesco(2.6,15,10); hesco(-17,16.6,10,0,3.4); hesco(2.6,16.6,10,0,3.4); G=mat('#8a6f4c')
    for x in (-3.6,4.6): t_=empty('tw',None,(x,17.5,0)); [tube((a,b,0),(a,b,5.2),.10,.09,G,t_,5) for a in (-1,1) for b in (-1,1)]; box((2.5,2.5,.15),G,t_,(0,0,4.2)); [box(sz,mat('#b39c74'),t_,lc) for sz,lc in (((2.5,.2,1.0),(0,-1.2,4.75)),((.2,2.5,1.0),(1.2,0,4.75)),((.2,2.5,1.0),(-1.2,0,4.75)))]; box((3.0,3.0,.12),mat('#6d5a42'),t_,(0,0,6.4)); [tube((a,b,5.2),(a,b,6.4),.06,.06,G,t_,5) for a in (-1,1) for b in (-1,1)]
    bar=tube((-1.6,13.6,1.05),(2.6,13.6,1.05),.07,.06,mat('#d9d2c0'),None,6); [box((.55,.16,.16),mat('#b8322c'),None,(-1.0+i*1.1,13.6,1.05)) for i in range(4)]; [box((2.0,.6,.8),mat('#a08a66'),None,(x,13.2,.4)) for x in (-2.9,3.7)]; lamp(-5.4,15.5,7.4); lamp(6.6,15.5,7.4); return s
def s21():   # the light finds him
    s=fort(); g=[iraqi(i,(x,12.0+.4*i,0),pi+a) for i,(x,a) in enumerate(((-1.0,-.06),(1.25,.08)))]; [join(J,lambda t,J=J:point(J)) for J in g]; J=pix((.10,4.6,0),0); k=lambda t:ease((t-.22)/.4)
    join(J,lambda t:(pose(J,body=(-.02+.06*k(t),0,0),head=(.02,0,0),legL=.08,legR=-.12),reach(J,'R',V((.32,.10,-.10)).lerp(V((.42,.16,.90)),k(t)),(1,-.2,-.2)),reach(J,'L',V((-.32,.10,-.10)).lerp(V((-.40,.16,.88)),k(t)),(-1,-.2,-.2)))); sp=empty('sp',None,(1.55,15.9,5.6)); [disc(sp,(a,0,b),(-.05,-1,-.35),.21,mat('#fffbe0',1.5,1,False),10) for a in (-.29,.29) for b in (-.27,.27)]; box((1.3,.10,1.2),mat('#3a3c44'),None,(1.55,16.05,5.6)); tube((1.55,16.1,0),(1.55,16.1,5.2),.09,.07,mat('#3a3c44'),None,6); on(sp,lambda t:setattr(sp,'scale',(1,1,1) if t>.12 else (.02,)*3))
    return lambda t:aim(s.camera,V((-.55,1.2-.15*t,1.35)),V((.15,12,2.6)),29,.01)
def s22():   # from between the rifles
    s=plain({**IQ,'sun':(.25,-.62,.55),'sunp':2.7},hulks=False,berms=False,stones=24); J=pix((0,5.2,0),pi); join(J,lambda t:(pose(J,head=(.03,0,.18*math.sin(t*1.6)),body=(.02,0,0),legL=.05,legR=-.05),reach(J,'R',(.40,.16,.90+.01*math.sin(t*5)),(1,-.2,-.2)),reach(J,'L',(-.40,.16,.88),(-1,-.2,-.2)))); G=[iraqi(i,(x,y,0),r) for i,(x,y,r) in enumerate(((-.86,3.0,-.20),(.88,2.75,.22)))]; [join(q,lambda t,q=q,i=i:(point(q),setattr(q['body'],'location',(0,0,.95+.006*math.sin(t*2.4+i))))) for i,q in enumerate(G)]
    return lambda t:aim(s.camera,V((-.12+.08*t,-.05+.12*t,1.50)),V((.0,5.2,.80)),32,.0)
ROOMN=dict(sun=(.12,-.72,.62),sunc='#ffd898',sunp=2.7,amb_up='#6f7898',amb_dn='#6a5a5c',fog='#2c2f48',fogd=0,sky_top='#232842',sky_hor='#2c3452',sky_bot='#1c2036',ao=.3)
def guardroom():
    s=reset(ROOMN); box((6,8,.1),mat('#7d6a50'),None,(0,2,-.05)); box((6,.1,5),mat('#a08a66'),None,(0,4.0,2.5)); [box((.1,8,5),mat('#927d5c'),None,(sx*2.6,2,2.5)) for sx in (1,-1)]; box((1.5,.8,.05),mat('#6d4f34'),None,(0,2.2,.76)); [box((.06,.06,.74),mat('#5a402a'),None,(x,y,.37)) for x in (-.68,.68) for y in (1.86,2.54)]; tube((0,2.2,2.9),(0,2.2,2.25),.012,.012,mat('#2a2826'),None,4); loft([ring_z(2.10,.24,.24,10),ring_z(2.28,.05,.05,10)],mat('#4f5a4a'),None); ico(.075,mat('#fff0b0',1.4),None,(0,2.2,2.08),1); box((1.0,.02,.7),mat('#d8cfb4'),None,(1.3,3.94,1.75)); quads([((1.3,3.92,1.75),(.42,0,0),(0,0,.27))],mat('#a9b08a')); quads([((1.2+.1*i,3.91,1.7+.05*i),(.18,0,.02*i),(0,0,.008)) for i in range(4)],mat('#7a5a44')); return s
def stool(x,y): box((.42,.42,.05),mat('#6d4f34'),None,(x,y,.44)); [tube((x+a,y+b,0),(x+a,y+b,.43),.022,.022,mat('#5a402a'),None,4) for a in (-.17,.17) for b in (-.17,.17)]
def s22b():
    s=guardroom(); stool(-.85,2.75); J=pix((-.85,2.72,0),-pi/2-.9); join(J,lambda t:(seat(J,.06,-.06),pose(J,head=(.02,0,-.12+.12*math.sin(t*3)),legL=1.35,legR=1.35,shinL=-1.3,shinR=-1.3,body=-.06),reach(J,'R',(.18,.36,.12+.05*math.sin(t*5)),(.8,-.5,-.6)),reach(J,'L',(-.14,.34,.08),(-.8,-.5,-.6))))
    A=iraqi(0,(.82,2.05,0),pi/2+.15,None); join(A,lambda t:(pose(A,body=(-.30,0,0),head=(.12,0,.05*math.sin(t*4))),reach(A,'R',(.20,.42,.06),(.8,-.4,-.4)),reach(A,'L',(-.16,.44+.10*math.sin(t*4),.28),(-.8,-.4,-.4)))); B=iraqi(2,(1.55,3.3,0),pi-.6); join(B,lambda t:pose(B,head=(0,0,.2)))
    return lambda t:aim(s.camera,V((-.25+.10*t,-1.35+.08*t,1.55)),V((-.02,2.5,1.10)),34,.0)
def s22c():   # a field telephone, one hand
    s=guardroom(); e=empty('tel',None,(-.05,2.1,.785)); box((.30,.22,.14),mat('#4c5636'),e,(0,0,.07)); box((.24,.16,.03),mat('#3e472d'),e,(0,0,.155)); cr=empty('crank',e,(.16,0,.09)); tube((0,0,0),(.05,0,0),.012,.012,mat('#2a2826'),cr,5); tube((.05,0,0),(.05,.0,.07),.010,.010,mat('#2a2826'),cr,5); tube((.05,0,.07),(.10,0,.07),.014,.014,mat('#2a2826'),cr,5); on(cr,lambda t:setattr(cr,'rotation_euler',(t*13,0,0))); hs=lib('nadal').handset(None,(0,0,0),(0,pi/2,0),1.35)
    A=iraqi(0,(.10,2.95,0),pi,None); k=lambda t:ease((t-.15)/.5); wp=L_().wp; join(A,lambda t:(pose(A,body=(-.34,0,0),head=(-.10,0,-.10)),reach(A,'L',(-.30,.40,.02),(-.8,-.4,-.4)),reach(A,'R',V((.12,.55,-.02)).lerp(V((.17,.13,.70)),k(t)),(1,-.1,-.5))))
    def g(t): bpy.context.view_layer.update(); p=wp(A['foreR'],(0,0,-.31)); hs.location=p; hs.rotation_euler=(0,pi/2*(1-k(t)),0)
    on(hs,g); return lambda t:aim(s.camera,V((-.35+.10*t,.55+.05*t,1.45)),V((.02,2.7,1.17)),35,.02)
def s23():   # first light; four men look up
    s=reset(DAWNL); L=L_(); L.ground(('#b59468','#a8875e','#c0a076'),600,40,.10); hesco(-20,26,28,0,2.6); B=bradley(); B['root'].location=(3.0,14.5,0); B['root'].rotation_euler=(0,0,.55); h=L.humvee((-3.3,9.6,0),-.35); ridge(300,20,'#a88aa0',3,1100,80,0,-3); [palm((-14+i*7,40+(i%3)*6,0),8,i) for i in range(5)]
    J=pix(); v=1.25; walk(J,lambda t:(-.55+.30*t,4.6+v*t,0),v,0,-.18)
    for i,(x,y,r) in enumerate(((.55,10.6,pi-.2),(1.55,11.0,pi+.1),(2.45,10.6,pi+.35),(-.35,11.2,pi-.35))):
        K=troop(i,(x,y,0),r,'rifle' if i in (1,3) else None); join(K,lambda t,K=K,i=i,r=r:(setattr(K['root'],'rotation_euler',(0,0,r+(.9-.9*ease((t-.2-i*.12)/.5))*(-1)**i)),pose(K,head=(0,0,.0)),i==0 and reach(K,'R',V((.32,.10,-.1)).lerp(V((.34,.22,.86)),ease((t-.75)/.4)),(1,-.2,-.3)),i in (0,2) and reach(K,'L',(-.31,.10,-.10),(-.8,-.8,-.2)),i==2 and reach(K,'R',(.31,.10,-.10),(.8,-.8,-.2))))
    return lambda t:aim(s.camera,V((-1.35,.2+.8*t,1.5)),V((.75,11,1.65)),33,.0)
def s24():
    H=lib('hackford'); s=reset({**H.STUDIO,'fog':'#1c2440','sky_top':'#141c3c','sky_hor':'#34406e','sky_bot':'#1c2440','amb_up':'#6b78a4'}); H.on=on; e=empty('ss',None,(0,0,.05)); H.silver_star(e); moves(e,None,lambda t:(0,.03*math.sin(t*2),-.55+.42*t)); L_().dust(30,((-2,2),(-1.5,2),(-2,3)),4,(.008,.022),('#ffe6b0','#ffd694'),(.05,.01,.10))
    return lambda t:aim(s.camera,V((-.35+.15*t,-8.6+.7*t,.7)),V((0,0,.50)),42)
def s24b():   # West Point: grey stone, grey coats
    s=reset({**IRAQ,'sun':(-.5,-.55,.5),'fog':'#dfe6e4','fogd':380,'sky_top':'#5b98d6','sky_hor':'#eef0e0','sky_bot':'#cfd8c0','amb_up':'#a9c2e6','amb_dn':'#8f927a','ao':1.0}); terrain(500,40,.12,20,('#7da55d','#729a54','#88b066'),(0,120,-.1),2); G,G2=mat('#9a9a94'),mat('#86867f'); K=mat('#4a545c')
    for x,w,h in ((-22,20,11),(0,16,15),(22,20,11)):
        box((w,9,h),G if x else G2,None,(x,62,h/2)); [box((1.3,1.0,1.3),G2,None,(x-w/2+.9+i*2.4,57.6,h+.5)) for i in range(int(w/2.4)+1)]; quads([((x-w/2+1.8+i*2.8,57.45,z),(.5,0,0),(0,0,1.1)) for i in range(int((w-2)/2.8)+1) for z in (3,6.8)],K)
    for x in (-6.5,6.5): box((3.4,3.4,20),G,None,(x,58,10)); [box((.9,.9,1.2),G2,None,(x+a,58+b,20.5)) for a in (-1.2,1.2) for b in (-1.2,1.2)]
    ridge(260,55,'#6f9a68',4,1100,120,60,-8); [tree((x,48,0),8,i,('#5f8f4a','#6d9a54','#557f42')) for i,x in enumerate((-33,-14,14,33))]
    for r in range(4):
        for c in range(6):
            x,y=(c-2.5)*1.15,8.2+r*1.5; J=fig('#7c8288','#ece8dc',SKS[(r*5+c)%4],'#2b2018',None,'#7c8288',loc=(x,y,0),rot=pi,h=1.72+.02*((r+c*3)%4)); loft([ring_z(.045,.150,.166),ring_z(.10,.185,.205),ring_z(.125,.10,.12)],mat('#f4f1e6'),None,J['head']); box((.18,.12,.015),mat('#15131a'),J['head'],(0,.18,.045),(-.3,0,0)); quads([((sx*.05,.137,.25),(.012,0,0),(0,0,.16)) for sx in (1,-1)],mat('#e0c060'),J['body']); [J['arm'+q].__setattr__('rotation_euler',(.03,0,0)) for q in 'LR']
    J=pix(None or (0,0,0),0,False,None,False); lib('leavey').cover8(J['head'],ACU,.045,.9); v=1.0; walk(J,lambda t:(-1.55+v*t,5.6,0),v,0,-pi/2,lambda t:pose(J,head=(0,0,.55)))
    return lambda t:aim(s.camera,V((-.5+.30*t,.5,1.55)),V((0,12,2.7)),31,.0)
def s25():   # down together, into the sun
    s=slope({**SNOW,'sun':(-.55,.55,.30),'sunc':'#ffcf96','sky_hor':'#ffe2bc','sky_top':'#4f7fc4','fog':'#f0d8c4','fogd':420},7); disc(None,(-190,760,96),(.2,-1,0),34,mat('#fff4d0',1.05,1,False),28).visible_shadow=False; A=climber(RED); B=climber(BLU,'#4a4038',cap='#d9a03c',pack='#5a7a4a',h=1.74); v=.62; z=SZ(-.2,0)
    walk(A,lambda t:(-.42,6.4+v*t,z),v,0,0,lambda t:(reach(A,'R',(.34,.02,.30),(.6,-.8,-.3)),reach(A,'L',(-.31,.12,-.05),(-.8,-.6,-.3))),False); walk(B,lambda t:(.12,6.4+v*t,z),v,.5,0,lambda t:(reach(B,'L',(-.40,-.02,.44),(-.5,-.8,-.4)),reach(B,'R',(.26,.18,-.04),(.8,-.6,-.3)),pose(B,head=(-.25,0,.12))),False)
    for i,(x,y,c) in enumerate(((1.5,9.5,'#e0a63a'),(-1.7,10.4,'#5f9a6a'))): J=climber(c,cap='#8a3b34',pack='#a8483c'); walk(J,lambda t,x=x,y=y:(x*.9,y+v*t,SZ(x*.9,0)),v,i*2)
    return lambda t:aim(s.camera,V((-.35,1.6+.35*t,1.55)),V((-1.6,22,2.6)),32,.0)
def s26():   # the first frame again. He is not alone in it
    s=plain(clear=6,stones=50); J=pix((0,4.2,0),pi); Bd=bradley(); Bd['root'].location=(4.6,13,0); Bd['root'].rotation_euler=(0,0,pi+.35); M=[]
    join(J,lambda t:(setattr(J['root'],'rotation_euler',(0,0,pi+.10)),pose(J,head=(.02+.28*ease((t-1.2)/.9),0,.45-.45*ease((t-.2)/.8)),legL=.05,legR=-.05),reach(J,'R',(.31,.10,-.10),(.7,-.8,-.3)),reach(J,'L',(-.31,.10,-.10),(-.7,-.8,-.3))))
    for i,(x,y,r) in enumerate(((-.95,4.7,pi-.25),(1.0,4.6,pi+.25),(-1.85,5.6,pi-.3),(1.95,5.5,pi+.3),(-.55,6.3,pi),(.75,6.4,pi))): K=troop(i,(x,y,0),r,'rifle' if i%2==0 else None); join(K,lambda t,K=K,i=i:(pose(K,head=(0,0,(.35 if i%2 else -.35)*(1-ease((t-.9)/.8)))),i%2 and (reach(K,'R',(.31,.10,-.10),(.7,-.8,-.3)),reach(K,'L',(-.31,.10,-.10),(-.7,-.8,-.3)))))
    k=lambda t:ease((t-.35)/3.0); return lambda t:aim(s.camera,V((.35-.35*k(t),-.4-9.5*k(t),1.25+1.4*k(t))),V((.02,4.2+5*k(t),1.40+1.1*k(t))),30,.0)
COUNT_SHOTS=()
LABELS=[(0,2.3,['TRUE STORY'],285),(5.3,8.2,['1LT. ROSS PIXLER','3RD INFANTRY DIVISION'],1465),(10.3,13.7,['PICO DE ORIZABA','MEXICO, 18,490 FEET'],285),(21.0,24.5,['OCTOBER 30, 2007','SALMAN PAK, IRAQ'],285),(51.95,53.0,['THE NORTH STAR'],285),(72.6,75.3,['CAPT. ROSS PIXLER','U.S. ARMY'],1465)]
SOURCE=(72.4,'SOURCE: NATIONAL PURPLE HEART HONOR MISSION')
HITS=[(HIT1,3)]
FLASHES=[(HIT1,.10)]
INSERTS=[(14.1,15.7,'number',dict(to=3,label='DAYS LOST ON THE MOUNTAIN',run=.7))]
def _lean(f):   # same picture, less render time
    def g(): c=f(); lean(); return c
    return g
for _n in T: globals()[_n]=_lean(globals()[_n])
