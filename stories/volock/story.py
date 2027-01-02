"""Frank Volock: the dirt he ran from, the dirt he lived in, the dirt that held him up."""
import random
from lp import *
SLUG='volock'; FPS=30; END=75.0; PCT=67; REAL=True
VOICE='am_michael'; SPEED=1.17
SAY={'1951':'nineteen fifty-one','2025':'twenty twenty-five','Volock':'Vollock','Inchon':'Inchon'}
L=[
("s01","A shell throws him into the air.",0.9),
("s02","He wakes up in a field, half a mile away.",0.35),
("s03","Somebody dragged him here.",0.7),
("s04","Frank Volock. A farm boy from Orange County, New York.",0.35),
("s05","Black dirt. He works it on his hands and knees.",0.35),
("s06","And he hates it.",0.45),
("s07","At fifteen, he tells the army he's eighteen.",0.3),
("s08","His father finds out. Back to the farm.",0.45),
("s09","December 1951. He joins up. This time, he gets away.",0.45),
("s10","Korea. He's a machine gunner. And home is a hole in the dirt.",0.45),
("s11","And something in here keeps stealing his candy.",0.5),
("s12","Rats. So he rigs up a grenade.",0.95),
("s13","He gets the rat.",0.5),
("s14","Cans of pebbles hang on the wire. If they rattle, someone's out there.",0.45),
("s15","But nothing rattles before a shell.",0.5),
("s16","One day, a man is bringing them food. He's hit.",0.4),
("s17","Frank goes to run. Somebody grabs him, and pulls him back.",0.95),
("s18","The next shell was meant for him.",0.7),
("s19","Then comes the day it finds him.",2.0),
("s20","Half a mile. His story never says who dragged him.",0.5),
("s21","He wakes again in Japan. Four months in hospital.",0.4),
("s23","He hitchhikes home. He tells no one he's coming.",0.45),
("s22","His Purple Heart comes fifteen years late.",0.45),
("s24","The war itself keeps coming back. For years.",0.55),
("s25","But there's one place he feels safe.",0.5),
("s26","On the farm. In the black dirt.",1.6),
]
T={'s01':(0,1.60),'s01b':(1.60,2.45),'s02':(2.45,4.70),'s03':(4.70,6.70),'s04':(6.70,8.60),'s04b':(8.60,10.25),'s05':(10.25,13.15),'s06':(13.15,14.35),'s07':(14.35,16.75),'s08':(16.75,19.25),'s09':(19.25,21.40),'s09b':(21.40,23.75),
   's10':(23.75,25.55),'s10b':(25.55,27.50),'s11':(27.50,29.95),'s12':(29.95,31.90),'s12b':(31.90,33.80),'s14':(33.80,35.95),'s14b':(35.95,38.05),'s15':(38.05,40.20),'s16':(40.20,43.05),'s17':(43.05,44.50),'s17b':(44.50,46.50),'s18':(46.50,49.15),
   's19':(49.15,51.00),'s19b':(51.00,52.70),'s20':(52.70,54.55),'s20b':(54.55,55.85),'s21':(55.85,57.55),'s21b':(57.55,59.15),'s23':(59.15,60.75),'s23b':(60.75,62.10),'s22':(62.10,64.55),'s24':(64.55,67.55),'s25':(67.55,69.60),'s26':(69.60,71.50),'s26b':(71.50,75.0)}
HIT1,HIT2,HIT3=1.64,46.80,51.04
surface('wood','#7a5638','#8a6a48')
_reset=reset
def reset(look): s=_reset(look); c=s.cycles; c.use_adaptive_sampling=True; c.adaptive_min_samples=2; c.adaptive_threshold=.02; c.samples=3; LOOK["beam_rays"]=6; return s
import importlib.util as _iu
def lib(n):   # models already built for earlier films
    k='_lib_'+n.replace('-','_')
    if k not in globals():
        sp=_iu.spec_from_file_location(k,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..',n,'story.py')); m=_iu.module_from_spec(sp); sp.loader.exec_module(m); globals()[k]=m
    return globals()[k]
def on(o,f): ANIM.append((o,f))
_lib0=lib
def lib(n):
    m=_lib0(n)
    if n=='palmieri': m.RED=('#8f6f50','#9c7a58','#80624a')   # brown Korean earth
    return m
def at(n,x): return x-T[n][0]
JN=('root','head','armL','armR','foreL','foreR','legL','legR','shinL','shinR')
def join(J,fn): on(J['body'],fn); [on(J[k],lambda t:None) for k in JN]
def noshade(o): o.visible_shadow=False; return o
def soft(*a,**k): lib('kaczmarek').soft(*a,**k)
def flare(*a,**k):   # with a small core: on a frozen frame a big one is a white block
    q=set(bpy.data.objects); lib('kaczmarek').flare(*a,**k); [setattr(o,'scale',(.3,.3,.3)) for o in bpy.data.objects if o not in q and o.name.startswith('ico')]
def motes(*a,**k): lib('palmieri').motes(*a,**k)
# ---------------------------------------------------------------- looks: smoky ridge; trampled field; black dirt in summer, winter, last light; office; harbour; bunker; night; dusk drag; hospital; evening road; storm
FIGHT=dict(sun=(-.45,.60,.34),sunc='#ffc98c',sunp=2.7,amb_up='#9a98b0',amb_dn='#7a6658',fog='#d2ab86',fogd=95,sky_top='#7d8098',sky_hor='#edc79a',sky_bot='#d2ab86',ao=.7,beams=.4)
FIELD_=dict(sun=(-.50,.35,.62),sunc='#fff0d0',sunp=2.7,amb_up='#a6b6cc',amb_dn='#7f8060',fog='#d8d6bc',fogd=300,sky_top='#7ba0c8',sky_hor='#efe6cc',sky_bot='#c8c8a4',ao=.5,beams=.2)
BLACK=dict(sun=(-.52,-.44,.58),sunc='#fff0c4',sunp=3.1,amb_up='#a4bce4',amb_dn='#6a6450',fog='#dfe6d8',fogd=420,sky_top='#4590dc',sky_hor='#f2efd2',sky_bot='#c4ccaa',ao=.7,beams=.15)
CLOSEB={**BLACK,'fogd':0,'ao':.25,'beams':0}
SNOWB=dict(sun=(-.55,.45,.28),sunc='#ffdcae',sunp=2.5,amb_up='#a4b4d8',amb_dn='#8c8a98',fog='#dcdce4',fogd=230,sky_top='#7c9cc8',sky_hor='#f6e4cc',sky_bot='#d4d8e0',ao=.7,beams=.25)
OFFICE=dict(sun=(-.60,-.30,.60),sunc='#ffe6b4',sunp=2.6,amb_up='#a8a4ac',amb_dn='#8a7864',fog='#6a5e58',fogd=0,sky_top='#b8cce0',sky_hor='#f2e8d0',sky_bot='#c8c0a8',ao=.4,beams=.5)
PORT=dict(sun=(-.50,-.50,.48),sunc='#ffe8cc',sunp=2.6,amb_up='#a4b2cc',amb_dn='#7c8088',fog='#c8d0d4',fogd=480,sky_top='#7c9cc0',sky_hor='#ecdfd0',sky_bot='#b0b8bc',ao=.8,beams=.15)
KOREA=dict(sun=(-.55,-.35,.50),sunc='#ffe2b0',sunp=2.9,amb_up='#a4b4d4',amb_dn='#8a7460',fog='#d8ccb8',fogd=330,sky_top='#6c98cc',sky_hor='#f2e2c4',sky_bot='#cfc0a4',ao=.8,beams=.2)
HOLE=dict(sun=(-.45,-.62,.55),sunc='#ffd29a',sunp=1.6,amb_up='#9a92a4',amb_dn='#7c6656',fog='#4a3a34',fogd=0,sky_top='#f0d2ac',sky_hor='#f0d2ac',sky_bot='#e0b890',ao=.3,beams=0)
NIGHT=dict(sun=(.40,.55,.50),sunc='#b4c8f4',sunp=1.7,amb_up='#7c8ec0',amb_dn='#545f88',fog='#4c5c88',fogd=70,sky_top='#1c2b58',sky_hor='#64749f',sky_bot='#4c5c88',ao=0,beams=.2)
DRAG=dict(sun=(.25,.86,.20),sunc='#ffb070',sunp=2.7,amb_up='#8a86ac',amb_dn='#6a5a66',fog='#e6a67c',fogd=90,sky_top='#5f6a98',sky_hor='#ffce98',sky_bot='#e0a07c',ao=.5,beams=.45)
WARDL=dict(sun=(-.45,.45,.55),sunc='#fff0d0',sunp=2.6,amb_up='#b4c0d0',amb_dn='#98a09c',fog='#d4dcd8',fogd=0,sky_top='#a8c8e4',sky_hor='#f6f0dc',sky_bot='#d0d8d0',ao=.4,beams=.5)
ROAD=dict(sun=(-.50,.60,.26),sunc='#ffc888',sunp=3.0,amb_up='#a4acd0',amb_dn='#80786c',fog='#f0d0a4',fogd=300,sky_top='#6a98d4',sky_hor='#ffe2b4',sky_bot='#d8c49c',ao=.7,beams=.3)
EVEH=dict(sun=(.30,.75,.16),sunc='#ff9f6a',sunp=1.9,amb_up='#7c82b4',amb_dn='#5c5870',fog='#b08a9c',fogd=170,sky_top='#3f4c88',sky_hor='#f6b088',sky_bot='#a8849c',ao=.6,beams=.3)
STORM=dict(sun=(.30,.60,.55),sunc='#a8bce8',sunp=.9,amb_up='#6a78a8',amb_dn='#4c5272',fog='#2c3554',fogd=0,sky_top='#2c3554',sky_hor='#3c4868',sky_bot='#2c3554',ao=.3,beams=0)
GOLD_=dict(sun=(.34,.66,.30),sunc='#ffd08c',sunp=3.2,amb_up='#a4acd4',amb_dn='#6f6658',fog='#f4d8a8',fogd=300,sky_top='#6c9cdc',sky_hor='#ffe6b8',sky_bot='#d8c89c',ao=.7,beams=.35)
SOIL=('#3b302b','#463932','#322824'); MUD=('#9a7654','#8a6848','#a88460'); ON_=('#6fa050','#82b25c','#5f8f46')
SK='#dba27a'; HR='#4a2f1e'; OD='#6e6c48'; OD2='#605e40'
# ---------------------------------------------------------------- Frank. No picture of him could be read: face and hair are invented
def frank(kind='war',loc=(0,0,0),rot=0,hat=None,h=None):
    """kind: boy (12), teen (15), young (home clothes, 23), war, tan (going home in uniform), man"""
    c,p,hh={'boy':('#c8b48c','#4f6284',1.40),'teen':('#b8c0c4','#5a5f70',1.60),'young':('#6a5a4c','#4c5060',1.76),'war':(OD,OD2,1.76),'tan':('#7a704c','#7a704c',1.76),'man':('#a8604a','#4f6284',1.76)}[kind]
    J=fig(c,p,SK,HR,None,c if kind!='boy' else None,loc=loc,rot=rot,h=h or hh); b=J['body']
    if kind in('boy','man'):
        D=mat('#4f6284'); box((.24,.03,.26),D,b,(0,.140,.22),(.03,0,0)); loft([ring_z(-.06,.192,.142),ring_z(.06,.196,.146)],D,None,b); [box((.035,.02,.24),D,b,(sx*.095,.128,.43),(-.18,0,0)) for sx in (1,-1)]; [box((.035,.02,.52),D,b,(sx*.085,-.145,.28),(.0,0,sx*.0)) for sx in (1,-1)]
    if kind=='young': loft([ring_z(-.20,.228,.178),ring_z(.10,.226,.168),ring_z(.44,.248,.146)],mat(c),None,b); loft([ring_z(.47,.13,.12),ring_z(.60,.10,.105)],mat('#a8503e'),None,b); cap_(J['head'])
    if kind=='war': webbing(J)
    if kind=='tan': loft([ring_z(-.10,.212,.162),ring_z(-.04,.214,.164)],mat('#5c5438'),None,b); box((.03,.02,.28),mat('#4a4030'),b,(0,.150,.34),(-.05,0,0)); helmet(J['head'],'overseas',.055,.98,'#6e6442')
    if hat: helmet(J['head'],'m1',col='#5b5f3b')
    return J
def cap_(hd,col='#5a5448'): r=lambda zz,w,d,oy=0:[(x,y+oy,zz) for x,y,_ in ring_z(0,w,d,10)]; loft([r(.045,.145,.165),r(.085,.172,.198,.01),r(.125,.150,.175,.01),r(.14,.05,.06)],mat(col),None,hd); box((.17,.10,.014),mat('#4a443a'),hd,(0,.185,.050),(-.22,0,0))
def webbing(J):
    W=mat('#9a9468'); b=J['body']; loft([ring_z(-.06,.205,.158),ring_z(.01,.205,.158)],W,None,b)
    for sx in (1,-1): box((.045,.02,.50),W,b,(sx*.10,.146,.24),(.06,0,0)); box((.045,.02,.52),W,b,(sx*.07,-.148,.24),(-.02,0,sx*.10)); box((.09,.06,.10),mat('#8a8458'),b,(sx*.12,.16,-.03))
def gi(i,loc=(0,0,0),rot=0,gun=True): 
    J=lib('davis').soldier(loc,rot,i,'m1',False); webbing(J)
    if gun: J['gun']=m1(J['body'],(.02,.24,.22),(.1,-.5,1.1)); reach(J,'R',(.16,.2,.14)); reach(J,'L',(-.12,.24,.30),wrist=.29)
    return J
def m1(par=None,loc=(0,0,0),rot=(0,0,0)): return lib('palmieri').m14(par,loc,rot,mag=False)
def face_(hat=False,shirt=OD,older=False,lids=True,arms=(1,-1),hair=HR,tie=None,coat=None):
    b,h=bust(None,shirt,tie,hair,None,chev=0,skin=SK,older=older,arms=arms,coat=coat)
    if hat: helmet(h,'m1',.285,1.12,'#5b5f3b')
    else: crop_hair(h,hair); [setattr(q,'scale',(.66,.7,.6)) for q in h.children if q.name.startswith('box') and abs(q.location.z-.318)<.004]
    L_=[box((.058,.020,.040),mat(SK),h,(x*.058,.161,.194),(0,0,-x*.25)) for x in (-1,1)] if lids else []
    return b,h,L_
def lidf(L_,f): [on(q,lambda t,q=q:setattr(q,'scale',(1,1,max(.02,1-f(t))))) or on(q,lambda t,q=q:setattr(q,'location',(q.location.x,.161,.194+.020*f(t)))) for q in L_]
# ---------------------------------------------------------------- the farm: flat black earth, rows of onions to the edge of the world
def onionkit():
    K=[]
    for q in range(3):
        rd=random.Random(q+3); vs=[];fs=[]
        for i in range(6): a=i*1.05+rd.uniform(-.2,.2); w=.016; h=rd.uniform(.28,.44); k=len(vs); d=rd.uniform(.06,.17); vs+=[(-w*math.sin(a),w*math.cos(a),.02),(w*math.sin(a),-w*math.cos(a),.02),(d*.6*math.cos(a),d*.6*math.sin(a),h*.75),(d*1.3*math.cos(a),d*1.3*math.sin(a),h)]; fs+=[(k,k+1,k+2),(k,k+2,k+3)]
        K.append(obj('onion',vs,fs,mat(ON_[q])))
    return K
def rows(x0,x1,y0,y1,dx=.55,dy=.22,skip=None,seed=1,sc=1.0,z=.03):
    rd=random.Random(seed); P=[]; x=x0
    while x<=x1:
        y=y0
        while y<y1:
            if not(skip and skip(x,y)) and rd.random()<.94: P.append((rd.randrange(3),(x+rd.uniform(-.03,.03),y,z),(0,0,rd.uniform(0,6.3)),sc*rd.uniform(.75,1.2)))
            y+=dy*(1+max(0,y-12)*.06)
        x+=dx
    return scatter(kit(*onionkit()),P,'onions')
def soil(x,y): return .045*math.cos(2*pi*(x)/.55)*(1 if abs(x)<16 and y<40 else 0)
def farmhouse(x,y,rot=0,lit=False,snow=False):
    e=empty('fh',None,(x,y,0),(0,0,rot)); W,R=mat('#efe8d8'),mat('#dfe4ee' if snow else '#6f6a6e'); box((9,6.5,5.4),W,e,(0,0,2.7)); loft([[(-5,-3.8,5.3),(-5,3.8,5.3),(-5,0,8.4)],[(5,-3.8,5.3),(5,3.8,5.3),(5,0,8.4)]],[R,W],lambda p:1 if abs(p.normal.x)>.8 else 0,e); box((.9,.9,2.4),mat('#96584a@brick'),e,(2.6,.4,8.2)); box((7.0,2.0,.16),R,e,(0,-4.2,2.75)); box((7.0,2.0,.3),mat('#b8b0a0'),e,(0,-4.2,.15)); [tube((u,-5.05,.3),(u,-5.05,2.7),.07,.07,W,e,6) for u in (-3.3,-1.1,1.1,3.3)]
    G=mat('#ffc673',1.2) if lit else mat('#4c5c6c'); T_=mat('#dcd2bc')
    for u,z in ((-2.9,1.6),(2.9,1.6),(-2.9,4.1),(0,4.1),(2.9,4.1)): box((1.16,.10,1.56),T_,e,(u,-3.27,z)); noshade(box((.94,.06,1.34),G if (z<2 or u>1) else mat('#4c5c6c'),e,(u,-3.32,z))); box((.05,.05,1.34),T_,e,(u,-3.36,z)); box((.94,.05,.05),T_,e,(u,-3.36,z))
    box((1.0,.10,2.1),mat('#6a4a34'),e,(0,-3.28,1.35)); return e
def farm(look=BLACK,seed=3,crop=True,near=None,snow=False,lit=False,xs=8.25,hy=46,sc=1.0,house=True):
    s=reset(look); C=('#e4eaf4','#d6dfec','#eef2f8') if snow else SOIL
    lib('nadal').ground(120,lambda x,y:soil(x,y)+.02*noise.noise(V((x*2,y*2,1))),C if not snow else C,110,seed,(0,50),.2); terrain(1600,24,.6,60,('#d6dfec','#c8d4e6') if snow else ('#4a3e34','#5a6a44','#43382f'),(0,820,-1.3),seed)
    if crop: rows(-xs,xs,1.0,44,.55,.20,near,seed,sc)
    if not snow and not crop: litter('stones',1500,(-9,9),(.5,26),None,seed,None,.5,('#574840','#2c2320','#62524a'))
    if house: farmhouse(-7.5,hy,.10,lit,snow); lib('loren-anderson').barn(7.5,hy+7,-.18)
    for i,(x,y,h) in enumerate(((-14,hy-3,10),(-1.5,hy+8,11),(-19,hy+6,12),(17,hy+10,11),(22,hy+2,9),(-27,hy+20,12))):
        lib('fike').bare_tree(x,y,h*.8,i) if snow else tree((x,y,0),h,i,('#6f9a4a','#7fa856','#5f8a42'))
    ridge(820,70,'#a4b0c8' if snow else '#8fa6b0',3,2600,220,0,-6); ridge(560,26,'#b8c0d0' if snow else '#86a080',7,2200,160,0,-5); return s
def hands(look,soilc,sleeve,skin=SK,k=1.0,seed=1,clods=170):
    """straight down: two hands in the earth. Right hand, left hand with their finger joints"""
    s=reset(look); lib('nadal').ground(5,lambda x,y:.035*noise.noise(V((x*4,y*4,seed)))+.028*noise.noise(V((x*11,y*11,seed))),soilc,70,seed,(0,0),.3); rd=random.Random(seed); B=Batch()
    for i in range(clods): x,y=rd.uniform(-.62,.62),rd.uniform(-.95,.95); B.blob((x,y,.012+.02*rd.random()),rd.uniform(.008,.034),rd.choice(soilc),rd)
    B.done(name='clods'); H=lib('leavey'); R,fr=H.hand(None,(.11,-.06,.065),(-.15,0,.18),skin,sleeve,1.25*k); Q,fl=H.hand(None,(-.11,-.06,.065),(-.15,0,-.18),skin,sleeve,1.25*k); Q.scale=(-1.25*k,1.25*k,1.25*k)
    for o in list(R.children)+list(Q.children):
        if o.name.startswith('sleeve'): pass
    return s,(R,fr),(Q,fl)
def topcam(s,t,z=1.35,dx=0,dy=0,lens=34): lib('stasney').look_at(s.camera,V((dx,-.05+dy,z)),V((dx*.6,.02+dy,0)),(0,1,0),lens)
# ---------------------------------------------------------------- the ridge in Korea
def kz(x,y): return -1.2*ease((y-7.5)/7)-.30*max(0,y-12)*.9+.16*noise.noise(V((x*.25,y*.25,2)))
def stumps(P,seed=1):
    B=Batch(); rd=random.Random(seed)
    for x,y,z,h in P:
        lx=rd.uniform(-.5,.5); B.tube((x,y,z-.3),(x+lx,y,z+h),.16,.09,'#4c3f38',6); B.tube((x+lx,y,z+h),(x+lx*1.3+.1,y,z+h+rd.uniform(.3,.9)),.08,.005,'#7a6450',4)
        for i in range(2): a=rd.uniform(0,6.3); q=z+h*rd.uniform(.5,.9); B.tube((x+lx*.7,y,q),(x+lx*.7+.8*math.cos(a),y+.8*math.sin(a),q+.4),.05,.01,'#4c3f38',4)
    B.done(name='stumps')
def korea(look=FIGHT,seed=4,far=True,z=kz,stones=900,wire=True,craters=((-4,12,1.5,.5),(4.5,15,1.9,.6),(.5,21,1.8,.6),(-7,24,2,.6))):
    s=reset(look); f=lambda x,y:z(x,y)+sum(-d*math.exp(-(((x-a)**2+(y-b)**2)/r**2)**2)+.3*d*math.exp(-((math.hypot(x-a,y-b)-1.25*r)/(.3*r))**2) for a,b,r,d in craters)
    lib('nadal').ground(150,f,MUD,84,seed,(0,50),.25); litter('stones',stones,(-12,12),(1,34),f,seed,None,1,('#a88c6c','#8a7054','#b89c7c')); litter('tufts',500,(-14,14),(4,40),f,seed+1,None,1,('#a39a58','#8f8a4c','#b0a468')); litter('branches',90,(-10,10),(3,26),f,seed+2)
    stumps([(x,y,f(x,y),h) for x,y,h in ((-5.5,14,2.6),(6.2,13,3.4),(-9,20,3.8),(3.2,25,2.8),(10,24,4.2),(-2.8,30,3.4),(-13,31,4))],seed)
    if far: terrain(1500,30,5,70,('#8f8a5c','#a09768','#7f7d52'),(0,800,-46),6); ridge(260,74,'#8a8468',5,1000,150,0,-44); ridge(520,160,'#9a98a0',8,2200,220,0,-46); ridge(1000,260,'#b0b0c0',3,3800,260,0,-46)
    return s,f
def post(f,sand=True,y=4.0):   # the gun pit: sandbags, the .30 calibre, ammunition
    P=lib('palmieri'); rd=random.Random(5); B=Batch()
    for k in range(4): P.bagrow(B,(-2.3,y+1.25),(-.45,y+1.25),.0+.19*k,rd,k); P.bagrow(B,(.45,y+1.25),(2.3,y+1.25),.19*k,rd,k); [P.bagrow(B,(sx*2.45,y-1.6),(sx*2.45,y+1.1),.19*k,rd,k) for sx in (1,-1)]
    for k in range(2): P.bagrow(B,(-.45,y+1.25),(.45,y+1.25),.19*k,rd,k)
    B.done(name='pit'); e,a=lib('durante').mg(); e.location=(0,y+.25,0); [box((.34,.16,.22),mat('#6a6a42'),None,(-.75-.05*i,y-.1-.5*i,.11),(0,0,.2*i)) for i in range(3)]; return e,a
def gunner(J,y=4.0): kneel(J,0,-.24); J['root'].location=(0,y-.72,J['root'].location.z); reach(J,'R',(.10,.50,.20),(1,-.2,-.6)); reach(J,'L',(-.12,.48,.22),(-1,-.2,-.6))
def burst(x,y,t0,k=1,z=0,seed=1):
    lib('davis').dirt((x,y,z),t0,.34*k); lib('nadal').chunks((x,y,z+.2),t0,seed,int(12*k),8*k**.5,.13*k,MUD); flare((x,y,z+.3),t0-.02,2.2*k,(0,0,1),18,seed,.09); soft((x,y,z+.2),t0+.03,int(30*k),2.0*k,2.4*k,seed=seed,life=(.9,1.9),size=(.10*k,.36*k),a=.30,cols=('#8a6c54','#9c7e62','#755a46','#aa8c70'))
def jolt(t,hs,a=.16,k=4): return sum(a*math.exp(-k*(t-h)) for h in hs if t>=h)
def thrown(P,rot,slow=1.0,hat=True,i=0):
    """a man in the air: P(t) place of his middle, rot(t) turning"""
    e=empty('air'); J=frank('war'); J['root'].parent=e; J['root'].location=(0,0,-1.0)
    pose(J,armL=(.9,0,-1.5),armR=(-.5,0,1.7),foreL=.5,foreR=.4,legL=.75,shinL=-.9,legR=-.35,shinR=-.5,body=(.18,0,.1),head=(.30,0,.2)); J['armL'].rotation_euler=(.4,-1.5,0); J['armR'].rotation_euler=(-.3,1.7,0)
    def fn(t): e.location=P(t); e.rotation_euler=rot(t); w=.25*math.sin(t*4*slow); pose(J,legL=.75+w,legR=-.35-w)
    on(e,fn); [on(J[n],lambda t:None) for n in ('legL','legR')]; return e,J
def helm_(loc=(0,0,0),rot=(0,0,0)): h=empty('h',None,loc,rot); helmet(h,'m1',0,1.05,'#5b5f3b'); return h
# ================================================================ the shots
def s01():   # shells walking up the slope, one man at his gun
    s,f=korea(FIGHT); e,a=post(f); J=frank('war',hat=True); gunner(J); B=((-3.8,19,.22,1.3),(3.9,15,.72,1.3),(-2.9,11,1.22,1.3)); [burst(x,y,t0,k,f(x,y),i+2) for i,(x,y,t0,k) in enumerate(B)]
    on(a,lambda t:setattr(a,'location',(0,-.018*(int(t*20)%2),.62))); [flare((0,5.08,.69),.06+i*.15,.24,(0,1,0),8,i,.045) for i in range(10)]
    on(J['head'],lambda t:setattr(J['head'],'rotation_euler',(.05+.5*ease((t-1.2)/.2),0,.25*ease((t-1.15)/.2)))); hs=[b[2] for b in B]
    return lambda t:aim(s.camera,V((-1.35+.20*t,.55+.30*t,1.62))+shake(t,.02+jolt(t,hs),13),V((.55,7.5,.62)),29,.01)
def s01b():   # up
    h=at('s01b',HIT1); s,f=korea({**FIGHT,'fogd':60}); post(f); burst(.5,10.5,h,2.3,-.8,3); flare((.1,5.6,.3),h-.02,3.2,(0,0,1),26,5,.11); soft((.3,8.6,.4),h+.02,30,2.6,5.0,seed=8,life=(1.0,2.2),size=(.15,.5),a=.24,cols=('#7a5c48','#8c6c54','#6a4e3e','#b08c68'))
    k=lambda t:max(0,t-h); thrown(lambda t:V((-.35-1.1*k(t),4.3-.5*k(t),1.0+5.4*k(t)-3.9*k(t)**2)),lambda t:(-.5-2.2*k(t),.5*k(t),.6)); H=helm_(); on(H,lambda t:(setattr(H,'location',V((.2+1.6*k(t),4.3,1.7+5.6*k(t)-3*k(t)**2))),setattr(H,'rotation_euler',(5*k(t),3*k(t),0))))
    return lambda t:aim(s.camera,V((-.9,-.9,.75))+shake(t,.02+.40*math.exp(-4*k(t))*(t>=h),14),V((-.1,4.6,2.15)),26,-.05)
def grassy(look=FIELD_,seed=5,r=1.0,n=5200):
    s=reset(look); z=lambda x,y:.10*noise.noise(V((x*.3,y*.3,seed))); lib('nadal').ground(160,z,('#8f8450','#a09458','#7f7846'),70,seed,(0,50),.3); cl=lambda x,y:abs(x+.12*math.sin(y*1.3))<.42 and y>.2 or math.hypot(x,y)<r
    litter('tufts',n,(-9,9),(-4,26),z,seed,cl,1.15,('#a8a058','#94904c','#b8ac68','#7f8a46')); litter('stones',200,(-7,7),(-3,20),z,seed,cl,.8,('#a89478','#8a7860','#988468')); return s,z
def s02():   # his eyes open
    s,z=grassy(r=.95); b,h,L_=face_(False); P2=mat(OD2); loft([ring_z(-1.15,.33,.20),ring_z(-.84,.322,.210)],P2,None,b); loft([ring_z(-.95,.338,.222),ring_z(-.86,.338,.222)],mat('#9a9468'),None,b); [tube((sx*.17,0,-1.08),(sx*.21,0,-2.1),.155,.12,P2,b,7) for sx in (1,-1)]; b.rotation_euler=(pi/2,0,0); b.location=(0,0,.24); k=lambda t:ease((t-.45)/.22)-.9*ease((t-.80)/.10)+.9*ease((t-.92)/.16); lidf(L_,k); on(h,lambda t:setattr(h,'rotation_euler',(-.05,0,-.22+.38*ease((t-1.05)/.7)))); rd=random.Random(3); B=Batch(); [B.blob((rd.uniform(-.55,.55),rd.uniform(-.75,.8),.03),rd.uniform(.015,.05),rd.choice(MUD),rd) for _ in range(70)]; B.done()
    [box((.05,.02,.62),mat('#9a9468'),b,(sx*.17,.222,-.28)) for sx in (1,-1)]; [ico(r,mat('#8a6a4c'),h,p,1,.3,(1,.35,1)) for r,p in ((.022,(.10,.150,.14)),(.016,(-.095,.160,.27)),(.014,(.03,.172,.31)))]; motes(40,((-.5,.5),(-.8,.5),(.3,1.4)),3,(.002,.006))
    return lambda t:lib('stasney').look_at(s.camera,V((.10-.05*t,-.02-.10*t,1.45+.42*t)),V((0,-.18+.06*t,.3)),(.10,-1,0),32)
def s03():   # two furrows, all the way back to the hill
    s,z=grassy({**FIELD_,'fogd':420},r=.8); D=mat('#6a5238'); [quads([((sx*.13+.10*math.sin(y*.45)+.0,y,z(0,y)+.045),(.055+.01*math.sin(y*3+sx),0,0),(.02,.30,0)) for y in [1.0+.5*i for i in range(60)]],D) for sx in (1,-1)]; quads([((.10*math.sin(y*.45),y,z(0,y)+.03),(.30,0,0),(.02,.30,0)) for y in [1.0+.5*i for i in range(60)]],mat('#a08a5c'))
    for sx in (1,-1):
        q=empty('leg',None,(sx*.15,.35,.15),(0,0,-sx*.16)); tube((0,-1.5,.02),(0,-.35,.06),.10,.075,mat(OD2),q,7); tube((0,-.45,.05),(0,.02,.03),.072,.066,mat('#5a4030'),q,8); loft([[(x,y,zz) for x,y,zz in ((-.05,.0,.0),(.05,.0,.0),(.05,.0,.0+.0),(-.05,0,0))]]+[[(x*.052,.02+yy,zz) for x,zz in ((-1,-.05),(1,-.05),(1,.05),(-1,.05))] for yy in (0,.0)] ,mat('#4a3226'),None,q) if 0 else None; box((.105,.10,.30),mat('#5f4230'),q,(0,.05,.10),(-.12,0,0),.8); box((.11,.035,.31),mat('#2c221c'),q,(0,.108,.10),(-.12,0,0)); on(q,lambda t,q=q,sx=sx:setattr(q,'rotation_euler',(0,.10*math.sin(t*2+sx)*(sx>0),-sx*.16)))
    lib('nadal').ground(900,lambda x,y:86*math.exp(-(((x-20)/190)**2+((y-620)/120)**2))-3,('#9a8a5e','#a8986a','#8a7c54'),44,7,(0,640),.3); ridge(1100,150,'#a0a4b4',3,3400,260,0,-10); [lib('kaczmarek').soft((x,560,y),-9,1) if 0 else column((x,540,h_),70,11,16,i,('#8f8478','#a09486','#7f756a'),(.35,.0),.05,fire=False) for i,(x,h_) in enumerate(((-38,52),(30,66),(78,44)))]
    return lambda t:aim(s.camera,V((-.22+.06*t,-1.75-.05*t,.95+.22*t)),V((.02,6,.10)),27,.0)
def s04():   # black earth, green rows, a white house
    s=farm(near=lambda x,y:abs(x-.275)<.3 and abs(y-9.2)<.6); J=frank('boy',(.275,9.2,.04),.15); crawl_(J); k=lambda t:ease(t/2.2); return lambda t:aim(s.camera,V((-3.4+1.0*t,-1.5+.5*t,5.0-1.9*k(t))),V((.2,17,-.3)),29,.0)
def crawl_(J,ph=0,z=.04):   # on hands and knees, working along a row
    def fn(t):
        a=math.sin(t*3.0+ph); kneel(J,z,-.95); pose(J,legL=.95+.0*a,shinL=-1.95,legR=.55,shinR=-1.95,body=(-1.05-.04*a,0,.06*a),head=(.55+.1*a,0,0)); J['root'].location.z=z-.50*J['root'].scale[0]/1.0+.0; reach(J,'R',(.16,.40+.06*a,.66-.05*max(0,a)),(1,.1,.3)); reach(J,'L',(-.16,.40-.06*a,.66-.05*max(0,-a)),(-1,.1,.3))
    join(J,fn)
def s04b():   # the boy in the row
    s=farm(near=lambda x,y:abs(x)<.45 and 1<y<7.5,xs=7.7); J=frank('boy',(0,5.2,.03),pi-.35); crawl_(J); [ico(.045,mat('#e0b060'),None,(.50+.11*((i*5)%7)-.2,4.30+.11*((i*4)%9),.06),1,scale=(1,1,.85)) for i in range(9)]; bk=basket(.75,5.6); return lambda t:aim(s.camera,V((-1.35+.20*t,2.2+.05*t,1.05)),V((.05,5.4,.30)),31,.0)
def basket(x,y,full=True):
    e=empty('bk',None,(x,y,.02)); W=mat('#b08a54@wood'); loft([ring_z(0,.17,.17,12),ring_z(.28,.24,.24,12)],W,None,e); [loft([ring_z(z,.18+.25*z,.18+.25*z,12),ring_z(z+.03,.188+.25*z,.188+.25*z,12)],mat('#7a5a34'),None,e) for z in (.04,.15,.25)]; rd=random.Random(2); [ico(.048,mat(('#e0b060','#d8a050','#ecc47a')[i%3]),e,(rd.uniform(-.15,.15),rd.uniform(-.15,.15),.29+.03*rd.random()),1,scale=(1,1,.85)) for i in range(16)]; return e
def onion(loc=(0,0,0),k=1.0,leaves=True):
    e=empty('on',None,loc); e.scale=(k,)*3; ico(.042,mat('#e4b25e'),e,(0,0,0),2,scale=(1,1,.86)); tube((0,0,.03),(0,0,.07),.012,.007,mat('#d8d0a0'),e,6); [tube((0,0,-.034),(.014*math.cos(a),.014*math.sin(a),-.062),.0018,.0008,mat('#e8dcc0'),e,3) for a in range(6)]
    if leaves: [tube((0,0,.06),(.05*math.cos(a),.05*math.sin(a),.25+.03*(i%3)),.0075,.002,mat(ON_[i%3]),e,4) for i,a in enumerate((0,1.3,2.5,3.8,5.0))]
    return e
def s05():   # the first time: a boy's hands
    s,(R,fr),(Q,fl)=hands(CLOSEB,SOIL,'#c8b48c',k=.92,seed=2); H=lib('leavey'); [onion((x,y,.02)).__setattr__('rotation_euler',(r1,r2,i)) for i,(x,y,r1,r2) in enumerate(((.02,.34,.15,.1),(-.02,-.42,.2,-.1),(.0,.60,-.1,.2),(.02,.02,.0,.0)))]
    M=bpy.data.objects['on.003']; M.rotation_mode='XYZ'
    def fn(t):
        d=.05*math.sin(t*4.6)*(t<1.2); H.grip(fr,.45+.35*ease(t/1.0)); H.grip(fl,.45+.25*math.sin(t*4.6)*(t<1.2)); u=ease((t-1.25)/.9); R.location=(.085+.06*u,-.085+d-.05*u,.06+.14*u); Q.location=(-.10,-.07-d,.06); Q.rotation_euler=(-.15,0,-.22+.1*math.sin(t*4.6)); M.location=(.03+.06*u,.02-.05*u,.02+.15*u); M.rotation_euler=(.9*u,.2*u,0)
    on(R,fn); on(Q,lambda t:None); on(M,lambda t:None); [on(x,lambda t:None) for q in (*fr,*fl) for x in q if x]; return lambda t:topcam(s,t,1.30-.05*t,.0,.03)
def s06():   # he looks up, at the road out
    s=farm({**BLACK,'sun':(.50,-.50,.52)},near=lambda x,y:abs(x)<.8 and y<6,xs=7.7,hy=60); J=frank('boy',(-.25,3.4,.03),-.30); kneel(J,.03,-.10); J['root'].location.z=.03-.42*.8; on(J['body'],lambda t:setattr(J['body'],'rotation_euler',(-.55+.50*ease(t/.45),0,0))); on(J['head'],lambda t:setattr(J['head'],'rotation_euler',(-.3+.45*ease(t/.45),0,-.25))); reach(J,'R',(.20,.22,.02)); reach(J,'L',(-.20,.22,.02))
    quads([((0,26,.06),(60,0,0),(0,1.9,0))],mat('#c2b08c')); q=lib('loren-anderson').truck(0,0,-pi/2); C=q if not isinstance(q,dict) else q['root']; on(C,lambda t:setattr(C,'location',(-1.2+5.2*t,26,.06))); return lambda t:aim(s.camera,V((-1.0+.1*t,.75,1.28)),V((.55,8,.55)),30,.0)
def s07():   # a boy on his toes in front of a desk
    s=reset(OFFICE); box((7,8,.1),mat('#a07a54@wood'),None,(0,3,-.05)); W=mat('#b8c4b0'); box((7,.1,5.4),W,None,(0,6.2,2.7)); box((7,.06,1.0),mat('#7f8f78'),None,(0,6.14,.5)); [noshade(box((.1,8,5.4),W,None,(sx*3.0,3,2.7))) for sx in (1,-1)]
    flag_us(None,(-1.55,5.9,1.95),1.0,.62,rot=0); tube((-1.6,5.9,0),(-1.6,5.9,2.6),.025,.025,mat('#b08a4a'),None,6); [box((.72,.03,1.0),mat(c),None,(x,6.10,2.15)) for x,c in ((.45,'#d8c89c'),(1.45,'#b8d0dc'))]; letters('ENLIST',.20,mat('#a83a2c'),None,(.45,6.07,2.35)); letters('NOW',.20,mat('#2f4068'),None,(.45,6.07,2.09)); [box((.44,.02,.035),mat('#5c6068'),None,(1.45,6.07,1.93+.12*i)) for i in range(5)]
    box((1.7,.8,.06),mat('#8a6238@wood'),None,(.65,4.0,.78)); box((1.5,.05,.66),mat('#7a5430@wood'),None,(.65,3.68,.42)); [box((.07,.07,.76),mat('#6a4828'),None,(.65+sx*.78,4.0+sy*.34,.38)) for sx in (1,-1) for sy in (1,-1)]; box((.26,.34,.012),mat('#f2ead6'),None,(.50,3.86,.82),(0,0,.1)); box((.34,.26,.05),mat('#7a8a98'),None,(1.15,4.05,.84),(0,0,-.1))
    R=fig('#a8966a','#8f7f58','#e0ac88','#3a2a20',None,'#a8966a',loc=(.70,4.72,0),rot=pi-.25,h=1.84); loft([ring_z(.44,.13,.12),ring_z(.57,.085,.085)],mat('#9c8a60'),None,R['body']); box((.035,.02,.26),mat('#4a4030'),R['body'],(0,.150,.34),(-.05,0,0)); seat(R,.14,-.06); R['root'].location=(.70,4.80,R['root'].location.z); reach(R,'R',(.10,.48,.12)); reach(R,'L',(-.18,.42,.10)); on(R['head'],lambda t:setattr(R['head'],'rotation_euler',(-.38+.62*ease((t-.9)/.5),0,-.34)))
    J=frank('teen',(-.52,3.05,0),-.80); q=lambda t:ease((t-.35)/.35); S_=[o for n in 'LR' for o in J['shin'+n].children if o.name.startswith('box')]
    def fn(t): z=.075*q(t); J['root'].location=(-.52,3.05,z); pose(J,body=(.04*q(t),0,0),head=(.16*q(t),0,0),armL=-.05,armR=-.05,foreL=.15,foreR=.15); [(setattr(o,'rotation_euler',(-.46*q(t),0,0)),setattr(o,'location',(0,.05-.01*q(t),-.45+.005*q(t)))) for o in S_]
    join(J,fn); [on(o,lambda t:None) for o in S_]; motes(40,((-1.8,1.8),(1.5,5.5),(.4,2.6)),3,(.002,.006)); return lambda t:aim(s.camera,V((-.10-.10*t,.05+.10*t,1.62)),V((.12,4.4,1.02)),31,.0)
def s08():   # behind his father, all the way home
    s=farm({**ROAD,'sunp':2.7},near=lambda x,y:abs(x)<1.9,xs=8.8,hy=40); quads([((0,20,.055),(1.5,0,0),(0,32,0))],mat('#b09a78')); [quads([((sx*.72,20,.075),(.24,0,0),(0,32,0))],mat('#8f7a5c')) for sx in (1,-1)]
    F=fig('#7c8c9c','#4c5264',SK,'#4a3a30',None,'#7c8c9c',h=1.80); lib('palmieri'); bush_hat(F['head'],col='#d8b872',brim=.25); D=mat('#4c5264'); [box((.035,.02,.52),D,F['body'],(sx*.08,-.146,.28),(0,0,sx*.12)) for sx in (1,-1)]; march(F,lambda t:(.35,8.6+1.05*t,.06,0),.92,0,.46); J=frank('teen'); march(J,lambda t:(-.72,6.4+.92*t,.06,0),.95,1.7,.38,head=lambda t:(-.42,0,.05*math.sin(t*2)))
    return lambda t:aim(s.camera,V((-1.25+.1*t,2.6+.75*t,1.55)),V((.15,13,1.05)),31,.0)
def s09():   # December: out of the gate with one bag
    s=farm(SNOWB,snow=True,crop=False,hy=26,lit=True); quads([((.6,10,.06),(1.3,0,0),(0,17,0))],mat('#b8bccc')); rd=random.Random(4); B=Batch(); [B.tube((-8.0+.55*i,2+j*.9,.0),(-8.0+.55*i+rd.uniform(-.06,.06),2+j*.9,rd.uniform(.10,.22)),.012,.004,'#8a7a58',3) for i in range(30) for j in range(24) if abs(-8.0+.55*i-.6)>1.5]; B.done(name='stubble')
    J=frank('young'); g=box((.17,.50,.32),mat('#7a5138'),J['foreR'],(.02,.02,-.47)); march(J,lambda t:(.55,7.9-1.25*t,.06,pi),.95,.4,.44,head=lambda t:(.10,0,0)); lib('fike').snowfall(120,((-4,4),(1,14),(0,6)),2); return lambda t:aim(s.camera,V((-.45+.08*t,1.15-.25*t,1.20)),V((.35,10,1.52)),31,.0)
def s09b():   # a grey ship, and the city going small behind it
    s=reset(PORT); D=lib('davis'); D.sea(2600,70,.5,15,('#5b8096','#678da2','#4f7488'),(0,900,-1.6)); D.skyline(900,5,44,('#98a4b8','#8a96ac','#a8b2c2'),-560,1120,1.15,1); x=D.ship(-16,190,-.62,9,1100,True); D.gulls((4,40,13),6,3,(2.2,.4,.1)); J=frank('young',(-.42,3.1,0),-.10); J['armR'].rotation_euler=(.1,0,0); box((9,1.0,.14),mat('#8a7a64@wood'),None,(0,3.2,-.05)); [tube((-4,4.1,z),(4,4.1,z),.035,.035,mat('#6a7078'),None,6) for z in (.55,1.0)]; [tube((x_,4.1,0),(x_,4.1,1.02),.04,.04,mat('#6a7078'),None,6) for x_ in (-3,-1.5,0,1.5,3)]
    bpy.data.objects.remove(J['root']) if 0 else None; on(J['head'],lambda t:setattr(J['head'],'rotation_euler',(.06,0,-.10+.2*ease(t/2)))); reach(J,'L',(-.18,.42,.10)); reach(J,'R',(.18,.42,.10)); return lambda t:aim(s.camera,V((.30+.05*t,.20+.04*t,1.62)),V((-.55+.1*t,12,1.75)),31,.0)
def line_(look=KOREA,men=5,seed=4,smoke=True):   # the line: bunkers dug into the back of a hill
    z=lambda x,y:5.4*ease((y-7)/20)+.15*noise.noise(V((x*.3,y*.3,3))); s,f=korea(look,seed,True,z,900,craters=((-6,10,1.2,.35),(5,9,1.0,.3))); P=lib('palmieri'); 
    for i,(x,y,r) in enumerate(((.9,9.6,-.05),(-5.4,13.2,.16),(6.8,14,-.2),(-.6,18.5,.05),(-9.6,20,.2),(9,21.5,-.2))): P.bunk((x,y,f(x,y)-.28),r,seed=i+3,det=i<1)
    return s,f
def s10():   # Korea: holes with roofs
    s,f=line_(); [lib('davis').march(gi(i+1),lambda t,i=i,x=x,y=y,v=v:(x+v*t,y,f(x+v*t,y)+.02),4.6,i*2,False,.34) for i,(x,y,v) in enumerate(((-3.6,11.4,.8),(3.2,16.4,-.7)))]; 
    for J,r in zip([o for o in bpy.data.objects if o.name.startswith('fig')],(-pi/2,pi/2)): J.rotation_euler=(0,0,r)
    return lambda t:aim(s.camera,V((-3.0+.55*t,1.2+.3*t,1.2+1.0*ease(t/2))),V((.1,13,2.6)),29,.0)
def s10b():   # the second time: a soldier's hands
    s,(R,fr),(Q,fl)=hands({**CLOSEB,'sunc':'#ffe0b0','amb_dn':'#8a7460'},MUD,OD,k=1.0,seed=5); H=lib('leavey'); sb=lib('patton'); B=Batch(); P=lib('palmieri'); rd=random.Random(2); [P.bag(B,(x,y,.05),a,c,.46,.27,.13,rd) for x,y,a,c in ((-.30,.62,.08,0),(.20,.66,-.05,1))]; B.done(name='bags')
    def fn(t): d=math.sin(t*5.2); H.grip(fr,.62+.28*d); H.grip(fl,.62-.28*d); R.location=(.10,-.06+.055*d,.055+.02*max(0,-d)); Q.location=(-.10,-.06-.055*d,.055+.02*max(0,d)); R.rotation_euler=(-.25-.12*d,0,.20); Q.rotation_euler=(-.25+.12*d,0,-.20)
    on(R,fn); on(Q,lambda t:None); [on(x,lambda t:None) for q in (*fr,*fl) for x in q if x]; return lambda t:topcam(s,t,1.30-.05*t,.0,.03)
def den(look=HOLE,door=True):
    s=lib('palmieri').room(look,door=door); return s
def choc(par=None,loc=(0,0,0),rot=0,eaten=0,k=1):   # a bar in plain brown army paper
    e=empty('bar',par,loc,(0,0,rot)); e.scale=(k,)*3; C,P_=mat('#5a3422'),mat('#c8a878'); L=.15; box((.052,L*(1-.45*eaten),.016),C,e,(0,-L*.225*eaten,.008)); [box((.046,.004,.003),mat('#7a4a30'),e,(0,-.06+.03*i,.0172)) for i in range(4) if -.06+.03*i<L*(.5-.45*eaten)-.01]; box((.058,.075,.021),P_,e,(0,-.045,.009)); box((.040,.022,.002),mat('#3a3430'),e,(0,-.045,.0205)); return e
def rat(loc=(0,0,0),rot=0,k=1.0):
    e=empty('rat',None,loc,(0,0,rot)); e.scale=(k,)*3; C,D,S_=mat('#7a6658'),mat('#5e4c42'),mat('#d8a090'); loft([ring_(y,w,h,z) for y,w,h,z in ((-.11,.012,.014,.030),(-.085,.038,.036,.040),(-.03,.044,.044,.046),(.03,.036,.036,.042),(.065,.027,.027,.042),(.10,.016,.015,.036),(.122,.005,.005,.032))],[C,D],lambda p:1 if p.normal.z>.55 else 0,e); [ico(.013,S_,e,(sx*.021,.060,.066),1,scale=(.9,.4,1)) for sx in (1,-1)]; [ico(.0045,mat('#120d0a'),e,(sx*.015,.092,.047),1) for sx in (1,-1)]; ico(.005,S_,e,(0,.124,.032),1); [box((.009,.022,.010),S_,e,(sx*.024,y,.005)) for sx in (1,-1) for y in (.045,-.065)]
    T_=[V((0,-.105,.026)),V((.012,-.15,.012)),V((.034,-.19,.008)),V((.040,-.235,.008)),V((.022,-.275,.008))]; [tube(a,b,.0052-.0009*i,.0043-.0009*i,S_,e,5) for i,(a,b) in enumerate(zip(T_,T_[1:]))]; return e
def ring_(y,w,h,z,n=8): return [(w*math.cos(2*pi*(i+.5)/n),y,z+h*math.sin(2*pi*(i+.5)/n)) for i in range(n)]
def s11():   # candlelight, and a thief
    s=reset(HOLE); box((4,4,.1),mat(MUD[1]),None,(0,1,-.62)); B=Batch(); rd=random.Random(3); P=lib('palmieri'); P.bagrow(B,(-1.6,1.85),(1.6,1.85),-.5,rd,rows=13); B.done(name='wall_'); box((4,.1,4),mat('#4a3626'),None,(0,2.08,.6)); box((1.15,.62,.05),mat('#8a6a48@wood'),None,(0,1.0,-.025)); [box((1.15,.05,.16),mat('#7a5638@wood'),None,(0,1.0+sy*.29,-.13)) for sy in (-1,1)]; can_=tube((-.34,1.14,0),(-.34,1.14,.085),.042,.042,mat('#9aa0a0'),None,10); tube((-.34,1.14,.085),(-.34,1.14,.15),.017,.016,mat('#efe6cc'),None,7); fl=noshade(ico(.014,mat('#ffd98a',2,1,False),None,(-.34,1.14,.178),1,scale=(.8,.8,1.9))); lamp((-.34,1.06,.24),'#ffb060',.50,2.4,flick=.25,beam=0,shadow=False); lamp((.55,.2,.9),'#8a9ad0',.35,2.4,beam=0,shadow=False)
    e=choc(None,(.06,.98,0),-.5,0,1.35); e2=choc(None,(.06,.98,0),-.5,0,1.35); bpy.data.objects.remove(e2) if 0 else None; [setattr(o,'hide_render',True) for o in e2.children]; tin=box((.14,.10,.07),mat('#7f8450'),None,(.36,1.18,.035),(0,0,.2)); r=rat(k=1.45)
    path=lambda t:V((.86,1.10,0)).lerp(V((.20,1.02,0)),ease((t-.35)/.55)).lerp(V((.95,1.12,0)),ease((t-1.45)/.55))
    def fn(t): p=path(t); u=ease((t-1.35)/.2); r.location=p+V((0,0,.006*abs(math.sin(t*26))*(.35<t<.9 or t>1.45))); r.rotation_euler=(0,0,pi/2+.2-(pi)*u); e.location=V((.06,.98,0)) if t<1.45 else path(t)+V((.20,0,.01)); e.rotation_euler=(0,0,-.5 if t<1.45 else 0)
    on(r,fn); on(e,lambda t:None); return lambda t:aim(s.camera,V((-.16+.05*t,-.02+.04*t,.50)),V((.08,1.05,-.06)),33,.0)
def s12():   # bait, a string, a pin
    s,(R,fr),(Q,fl)=hands({**CLOSEB,'sunc':'#ffd8a0','sunp':2.4,'amb_up':'#9aa0b8','amb_dn':'#8a7460'},MUD,OD,k=1.0,seed=7,clods=120); H=lib('leavey'); disc(None,(.0,.20,.052),(0,0,1),.155,mat('#4a3628'),14); disc(None,(.0,.20,.056),(0,0,1),.120,mat('#33251c'),14); B=Batch(); rd=random.Random(4); [B.blob((.0+.175*math.cos(a)+rd.uniform(-.015,.015),.20+.175*math.sin(a),.055),rd.uniform(.014,.034),rd.choice(MUD),rd) for a in [i*.27 for i in range(24)]]; B.done(); choc(None,(-.055,.22,.062),.3,0,1.0); g=lib('kaczmarek').m26(None,1.15); g.location=(.055,.19,.095); g.rotation_euler=(pi/2,0,.35); W=mat('#e8e0c8')
    def fn(t):
        u=ease((t-.15)/.6); w=ease((t-1.15)/.5); H.grip(fr,.55+.2*u); H.grip(fl,.50+.15*u); R.location=V((.17,-.10,.10)).lerp(V((.090,.045,.105)),u)+V((.05*w,-.07*w,0)); R.rotation_euler=(-.25,0,.32); Q.location=V((-.17,-.10,.10)).lerp(V((-.095,.06,.10)),u)+V((-.05*w,-.07*w,0)); Q.rotation_euler=(-.25,0,-.32)
    st=tube((0,0,0),(0,1,0),.0024,.0024,W,None,4); on(st,lambda t:(lambda a,b:(setattr(st,'location',a),setattr(st,'rotation_mode','QUATERNION'),setattr(st,'rotation_quaternion',(b-a).to_track_quat('Y','Z')),setattr(st,'scale',(1,(b-a).length,1))))(V((-.045,.215,.085)),V((.055,.235,.100))))
    on(R,fn); on(Q,lambda t:None); [on(x,lambda t:None) for q in (*fr,*fl) for x in q if x]; return lambda t:topcam(s,t,1.02-.05*t,.0,.08)
POP=32.02
def s12b():   # a small, dirty bang
    h=at('s12b',POP); s=den({**HOLE,'amb_up':'#a49cae','dull':('#ffe2b8',)}); P=lib('palmieri'); P.lantern(-.55,3.9,1.60); lamp((-.55,3.6,1.5),'#ffc078',2.2,4.5,beam=0,shadow=False); J=frank('war',hat=True); P.sitting(J,-.55,2.95,pi-.35,-.62); P.crate_(-.55,2.95)
    def fn(t): k=ease((t-h-.50)/.5); reach(J,'R',V((.20,.02,.70)).lerp(V((.22,.30,.10)),k),(1,.2,-.1)); reach(J,'L',V((-.20,.02,.70)).lerp(V((-.22,.30,.10)),k),(-1,.2,-.1)); J['body'].rotation_euler=(-.62-.16*jolt(t,(h,),1,6)+.34*k,0,0); J['head'].rotation_euler=(-.25+.35*k,0,-.75*k)
    join(J,fn); x,y=1.05,3.55; flare((x,y,.15),h-.02,.75,(0,0,1),16,3,.08); soft((x,y,.1),h,40,.9,1.5,seed=4,life=(.9,1.8),size=(.06,.22),a=.28,cols=('#a88664','#98785a','#b8977a','#8a6a50')); lib('nadal').chunks((x,y,.1),h,5,14,3.6,.035,MUD); P.fallers((h,h+.2),30,4)
    pp=[box((.05,.06,.003),mat('#c8a878'),None,(0,0,-9)) for _ in range(5)]; [on(o,lambda t,o=o,i=i:(setattr(o,'location',(x-.15*i+.25*math.sin(t*5+i),y-.3*(t-h)-.1*i,max(.02,.2+2.9*(t-h)-1.35*(t-h)**2*(1+.15*i))) if t>h else (0,0,-9)),setattr(o,'rotation_euler',(6*t+i,4*t,i)))) for i,o in enumerate(pp)]
    return lambda t:aim(s.camera,V((.05-.03*t,-.30+.10*t,1.25))+shake(t,.008+jolt(t,(h,),.07,6),13),V((-.02,3.2,.66)),29,.0)
def cans(x0,x1,y,z,f,n=9,sway=lambda t,i:0,seed=1):   # ration tins on a wire, pebbles inside
    K=mat('#6a5c50'); [tube((x,y,f(x,y)-.1),(x+.03,y,f(x,y)+z+.25),.035,.03,mat('#5a4636'),None,6) for x in (x0,x1)]; zz=lambda x:f(0,y)+z-.10*math.sin(pi*(x-x0)/(x1-x0)); xs=[x0+(x1-x0)*i/24 for i in range(25)]; [tube((a,y,zz(a)),(b,y,zz(b)),.006,.006,K,None,4) for a,b in zip(xs,xs[1:])]
    for i in range(n):
        x=x0+(x1-x0)*(i+.5)/n; e=empty('can',None,(x,y,zz(x))); M=mat(('#b4b8b4','#a4a8a0','#c0beb0')[i%3]); tube((0,0,0),(0,0,-.055),.003,.003,K,e,4); tube((0,0,-.055),(0,0,-.175),.042,.042,M,e,12); [loft([ring_z(q,.0445,.0445,12),ring_z(q-.006,.0445,.0445,12)],mat('#8a8e88'),None,e) for q in (-.056,-.112,-.170)]; loft([ring_z(-.080,.0428,.0428,12),ring_z(-.150,.0428,.0428,12)],mat(('#7a7f52','#8a6a48','#7a7f52')[i%3]),None,e); on(e,lambda t,e=e,i=i:setattr(e,'rotation_euler',(.6*sway(t+.05,i),sway(t,i),0)))
def s14():   # tins on a wire, in the moonlight
    z=lambda x,y:-.10*max(0,y-3)+.05*noise.noise(V((x*.4,y*.4,2))); s,f=korea(NIGHT,6,True,z,700,craters=((-4,12,1.5,.5),(4.5,15,1.9,.6))); cans(-1.25,1.25,2.2,1.0,z,8,lambda t,i:.10*math.sin(t*2.2+i*.9)+.30*math.exp(-3*max(0,t-.95))*math.sin(26*t+i)*(t>.95)); P=lib('palmieri'); P.wirey(-9,9,5.6,z(0,5.6),.42,2,.34); return lambda t:aim(s.camera,V((-.62+.28*t,.62,.98)),V((.02+.1*t,3.2,.42)),31,.0)
def s14b():   # listening
    s=reset(NIGHT); z=lambda x,y:0; lib('nadal').ground(60,lambda x,y:.05*noise.noise(V((x,y,1)))-.9,MUD,40,3,(0,-10),.3); stumps([(-3.5,-9,-.9,3),(3.2,-13,-.9,4),(1.0,-20,-.9,4)],3); ridge(-160,-1,'#3a4870',3,10,1) if 0 else None; B=Batch(); P=lib('palmieri'); rd=random.Random(3); P.bagrow(B,(-1.5,.62),(1.5,.62),.02,rd,0,rows=3); B.done(name='lip'); lamp((-.9,1.3,1.9),'#a8bcf0',1.6,4,beam=0,shadow=False)
    b,h,L_=face_(True); b.location=(0,0,.40); b.scale=(1,)*3; lidf(L_,lambda t:1-.9*(.95<t<1.05)); on(h,lambda t:setattr(h,'rotation_euler',(-.10,0,.32-.60*ease((t-.35)/.25)+.25*ease((t-1.45)/.2)))); return lambda t:aim(s.camera,V((-.34+.05*t,2.1-.08*t,1.0)),V((.02,.1,.74)),34,.0)
def s15():   # the tins hang still; the sky does not
    z=lambda x,y:-.10*max(0,y-3)+.05*noise.noise(V((x*.4,y*.4,2))); s,f=korea({**NIGHT,'fogd':110},6,True,z,600,craters=((-4,12,1.5,.5),)); h=(1.28,1.72); cans(-1.25,1.25,2.2,1.0,z,8,lambda t,i:.02*math.sin(t*1.2+i)+sum(.5*math.exp(-3*(t-q))*math.sin(24*t+i) for q in h if t>q)); lib('nadal').flashes([(-60,225,24),(-10,235,30),(48,225,22)],3,size=3.4); burst(-3.6,14,h[0],1.7,z(0,14),4); burst(3.0,10.5,h[1],1.7,z(0,10),6); lamp((-3.6,13.6,1.8),'#ff9a50',26,24,on=lambda t:math.exp(-5*(t-h[0])) if t>h[0]-.03 else 0,beam=.5,shadow=False); lamp((3.0,10,1.8),'#ff9a50',22,20,on=lambda t:math.exp(-5*(t-h[1])) if t>h[1]-.03 else 0,beam=.5,shadow=False)
    return lambda t:aim(s.camera,V((.15-.05*t,.55,1.02))+shake(t,.004+jolt(t,h,.13,5),13),V((-.05,4.4,.72)),30,.0)
def path_(look,seed=8):   # the way up to the line, looking down from the trench
    z=lambda x,y:-.045*max(0,y-4)+.14*noise.noise(V((x*.25,y*.25,4))); s,f=korea(look,seed,True,z,1000,craters=((-5,16,1.7,.5),(5.5,22,1.9,.6),(-6,30,2,.6))); px=lambda y:.5+1.5*math.sin(y*.14); quads([((px(y),y,f(px(y),y)+.05),(.55,0,0),(px(y+1)-px(y),.62,0)) for y in [3.5+i for i in range(50)]],mat('#c0a078')); return s,f,px
def lipbags(x=(-2.6,2.6),y=2.6,rows=3,gap=None,z=0,seed=4): P=lib('palmieri'); B=Batch(); rd=random.Random(seed); P.bagrow(B,(x[0],y),(x[1],y),z,rd,rows=rows,gap=gap); P.bagrow(B,(x[0],y+.36),(x[1],y+.36),z,rd,1,rows=max(1,rows-1),gap=gap); B.done(name='lip')
H16=42.35
def s16():   # a man with two cans of hot food, and then a cloud where the path was
    h=at('s16',H16); s,f,px=path_({**KOREA,'fogd':200}); lipbags(rows=2); J=gi(2,gun=False); v=1.15; Y=lambda t:14.5-v*min(t,h); lib('davis').march(J,lambda t:(px(Y(t)),Y(t),f(px(Y(t)),Y(t))+.05),4.8,0,False,.42); J['root'].rotation_euler=(0,0,pi+.12)
    for n in 'LR': c=empty('fc',J['fore'+n],(0,0,-.30)); tube((0,0,-.10),(0,0,-.48),.13,.13,mat('#7a7f54'),c,10); tube((0,0,-.48),(0,0,-.50),.14,.14,mat('#5f6442'),c,10); tube((0,0,-.08),(0,0,-.10),.138,.138,mat('#5f6442'),c,10); tube((-.11,0,-.10),(0,0,0),.008,.008,mat('#3a3a34'),c,4); tube((.11,0,-.10),(0,0,0),.008,.008,mat('#3a3a34'),c,4)
    [pose(J,**{'arm'+n:(0,(.22 if n=='R' else -.22)*-1,0),'fore'+n:0}) for n in 'LR']; y=Y(h); burst(px(y)+.5,y-.9,h,1.9,f(px(y),y),5); soft((px(y),y-1.0,.3),h+.02,70,1.7,2.6,seed=9,life=(1.2,2.6),size=(.22,.55),a=.5,cols=('#8a6c54','#9c7e62','#755a46','#aa8c70'))
    hid=[o for o in bpy.data.objects if _under(o,J['root'])]; on(J['root'],lambda t:[setattr(o,'hide_render',t>h+.07) for o in hid]); return lambda t:aim(s.camera,V((-.75+.10*t,.35+.10*t,1.55))+shake(t,.006+jolt(t,(h,),.20,4),13),V((.9,14,.10)),33,.0)
def _under(o,r):
    while o:
        if o==r: return True
        o=o.parent
    return False
def s17():   # up and over
    s,f,px=path_({**KOREA,'fogd':150}); lipbags(rows=3,y=3.2); [soft((px(11),11,.4),-1.0+.5*i,26,1.9,2.4,seed=5+i,life=(1.8,3.2),size=(.25,.6),a=.34,cols=('#8a6c54','#9c7e62','#755a46','#aa8c70')) for i in range(4)]; J=frank('war',hat=True)
    def fn(t):
        k=ease((t-.15)/.75); pose(J,legL=.9*k,shinL=-.9*k-.2,legR=-.45*k,shinR=-.35*k-.2,body=(-.35-.15*k,0,0),head=.35); J['root'].location=(.35+.1*k,1.35+1.25*k,-.55+.50*k); reach(J,'R',(.34,.46,.30-.06*k),(1,-.2,-.3)); reach(J,'L',(-.34,.46,.26),(-1,-.2,-.3))
    join(J,fn); G=gi(1,(-.95,1.25,-.50),-.7,True); on(G['head'],lambda t:setattr(G['head'],'rotation_euler',(0,0,-.5*ease(t/.5)))); return lambda t:aim(s.camera,V((-1.15+.12*t,-1.35+.35*t,1.35))+shake(t,.03,8),V((.45,7,.72)),30,.02)
def s17b():   # a hand, out of nowhere
    s=reset({**KOREA,'fogd':60,'sun':(-.55,.42,.52),'ao':.35}); lib('nadal').ground(60,lambda x,y:.06*noise.noise(V((x,y,1)))-.95,MUD,40,3,(0,20),.3); stumps([(-4,13,-.9,3),(3.5,17,-.9,4)],3); [soft((.6,9,-.4),-1+.5*i,16,2,2.4,seed=3+i,life=(1.8,3),size=(.3,.7),a=.3,cols=('#8a6c54','#9c7e62','#755a46','#aa8c70')) for i in range(4)]; t0=.42
    b,h=bust(None,OD,None,HR,None,chev=0,skin=SK); helmet(h,'m1',.285,1.12,'#5b5f3b'); P2=mat(OD2); loft([ring_z(-1.12,.33,.22),ring_z(-.84,.318,.212)],P2,None,b); loft([ring_z(-.93,.335,.228),ring_z(-.85,.335,.228)],mat('#a8a272'),None,b); [tube((sx*.16,0,-1.05),(sx*.17,0,-1.9),.16,.12,P2,b,7) for sx in (1,-1)]; W=mat('#a8a272'); [box((.055,.03,.80),W,b,(sx*.12,-.212,-.25),(0,0,sx*.06)) for sx in (1,-1)]; box((.40,.03,.055),W,b,(0,-.222,-.40)); H=lib('leavey'); q,fs=H.hand(None,(0,0,0),(0,0,0),'#b88462','#5f6044',1.5)
    X=lambda t:(lambda u,w:V((.02,.55+.50*min(t,t0)/t0*1.0+.04*w-.95*ease((t-t0-.10)/.55),.60-.10*ease((t-t0-.1)/.6))))(0,math.sin(t*40)*math.exp(-9*max(0,t-t0))*(t>t0))
    def fn(t):
        p=X(t); b.location=p; u=ease((t-t0)/.14); b.rotation_euler=(-.30+.62*ease((t-t0)/.35),0,.06); h.rotation_euler=(.10-.45*math.exp(-5*max(0,t-t0))*(t>t0),0,.2*ease((t-t0)/.3)); g=p+V((-.17,-.265,.02)); far=V((-.75,-.45,.55)); q.location=far.lerp(g,ease((t-t0+.22)/.20)); q.rotation_euler=(0,pi/2-.15,-pi/2+.10); H.grip(fs,.15+.80*u)
    join_(b,fn); on(h,lambda t:None); on(q,lambda t:None); [on(x,lambda t:None) for r in fs for x in r if x]; return lambda t:aim(s.camera,V((.30-.03*t,-1.45,1.02))+shake(t,.012+.06*math.exp(-6*max(0,t-t0))*(t>t0),12),V((-.03,.60,.58)),31,-.03)
def join_(o,fn): on(o,fn)
def s18():   # exactly there
    h=at('s18',HIT2); s,f,px=path_({**KOREA,'fogd':200}); lipbags(rows=3,y=3.0); x=px(7.5); burst(x,7.8,h,2.0,f(x,7.8),7); soft((x,8,.3),h+.03,80,2.4,3.6,seed=4,life=(1.4,3.0),size=(.2,.65),a=.36,cols=('#8a6c54','#9c7e62','#755a46','#aa8c70'))
    J=frank('war',(-.38,1.95,-.62),-.12,True); G=gi(1,(.42,1.85,-.62),.25,False)
    for K,sx in ((J,1),(G,-1)): on(K['body'],lambda t,K=K:(setattr(K['body'],'rotation_euler',(-.30-.50*jolt(t,(h,),1,2.2)*ease((t-h)/.1),0,0)),setattr(K['head'],'rotation_euler',(.20-.45*jolt(t,(h,),1,2.2),0,0)))); on(K['head'],lambda t:None); pose(K,legL=.3,shinL=-.5,legR=-.1,shinR=-.3)
    reach(J,'R',(.22,.44,.36)); reach(J,'L',(-.22,.44,.36)); reach(G,'L',(-.46,.16,.40),(-.3,-.6,-.4)); reach(G,'R',(.22,.44,.36)); return lambda t:aim(s.camera,V((.10-.02*t,-.75-.08*t,1.42))+shake(t,.008+.32*math.exp(-3.6*max(0,t-h))*(t>=h),14),V((.15,6.5,.62)),29,.0)
def s19():   # his turn
    s,f=korea({**FIGHT,'sun':(-.60,-.40,.42),'fogd':80}); B=((-4,16,.25,1.5),(3.8,13,.85,1.5),(-3.2,10.5,1.35,1.5)); [burst(x,y,t0,k,f(x,y),i+5) for i,(x,y,t0,k) in enumerate(B)]; post(f); J=frank('war',hat=True); gunner(J); hs=[b[2] for b in B]; on(J['head'],lambda t:setattr(J['head'],'rotation_euler',(.05+.45*ease((t-1.1)/.35),0,.10*math.sin(t*3)))); on(J['body'],lambda t:setattr(J['body'],'rotation_euler',(-.24-.12*jolt(t,hs,1,5),0,0))); k=lambda t:ease(t/1.85)
    return lambda t:aim(s.camera,V((1.25-.45*k(t),.45+.9*k(t),1.55))+shake(t,.012+jolt(t,hs,.14),13),V((-.95+.1*k(t),7.2-1.0*k(t),.72)),30,-.01)
def s19b():   # no sound: a man and a helmet, hanging in the light
    h=at('s19b',HIT3); s=reset({**DRAG,'fogd':34,'sun':(.10,.90,.28),'sunp':2.9,'beams':.5}); lib('nadal').ground(120,lambda x,y:.2*noise.noise(V((x*.2,y*.2,1)))-.2,MUD,50,3,(0,40),.3); k=lambda t:max(0,t-h); flare((.3,7.4,.4),h-.02,5,(0,0,1),34,4,.10); soft((.2,9.0,.3),h,60,3.4,5.0,seed=5,life=(1.6,3.4),size=(.2,.7),a=.20,cols=('#b0805c','#c8946a','#8f6448','#e0b080'))
    th,J=thrown(lambda t:V((-.35-.30*k(t),4.9,1.7+2.0*(1-math.exp(-2.6*k(t)))-.18*k(t)**2)),lambda t:(-1.15-.75*k(t),.35+.1*k(t),.5),.4); H=helm_(); on(H,lambda t:(setattr(H,'location',V((.75+.45*k(t),5.9,3.1+1.1*(1-math.exp(-2.6*k(t)))-.15*k(t)**2))),setattr(H,'rotation_euler',(1.4*k(t)+.4,.9*k(t),0)))); rd=random.Random(6)
    for i in range(46):
        o=ico(rd.uniform(.02,.085),mat(rd.choice(('#5f4636','#7a5c46','#4c382c'))),None,sub=1,jit=.3,seed=i); a=V((rd.uniform(-2.2,2.2),rd.uniform(4.2,7.5),rd.uniform(.2,2.6))); d=V((a.x*.5,rd.uniform(-.4,.3),rd.uniform(.8,2.4))); w=rd.uniform(.5,2.5); on(o,lambda t,o=o,a=a,d=d,w=w:(setattr(o,'location',a+d*(1-math.exp(-2.4*k(t)))-V((0,0,.25*k(t)**2))),setattr(o,'rotation_euler',(w*t,w*.7*t,0))))
    return lambda t:aim(s.camera,V((.05,.4+.10*t,.95))+shake(t,.25*math.exp(-5*k(t))*(t>=h),14),V((.0,6.2,2.55)),28,.03*t)
def puller(loc,rot):   # never a face: he stands against the light, bent, looking back over his shoulder
    J=gi(3,loc,rot,False); return J
def s20():   # two shapes going along the skyline
    s=reset(DRAG); z=lambda x,y:.10*noise.noise(V((x*.4,y*.4,3)))-.16*max(0,y-10); lib('nadal').ground(130,z,('#8a6850','#7a5a46','#9a765c'),70,4,(0,40),.3); litter('tufts',1300,(-9,9),(2.5,16),z,4,lambda x,y:y<8.5,1.0,('#8a7448','#7a6840','#9c8450')); ridge(300,40,'#a87c7c',5,1100,120,0,-22); ridge(600,90,'#c08f84',8,2200,160,0,-26); q=V((.20,.955,.17)); [noshade(disc(None,q*k,-q,r,mat(c,1.05,1,False),32)) for k,r,c in ((3000,250,'#ffc890'),(2950,170,'#ffe8b8'))]; stumps([(-4.2,12.5,-.2,2.8),(4.6,13.2,-.2,3.4)],5)
    J=gi(3,gun=False); F=frank('war'); v=.62; X=lambda t:.45-v*t-.09*math.sin(t*5.0)
    def fn(t):
        x=X(t); a=math.sin(t*5.0); J['root'].location=(x-.15,7.7,z(0,7.7)-.03); J['root'].rotation_euler=(0,0,-pi/2); pose(J,body=(-.72-.06*a,0,0),head=(.35,0,.5),legL=.45*a-.15,legR=-.45*a-.15,shinL=-.35-.3*max(0,a),shinR=-.35-.3*max(0,-a)); reach(J,'R',(.10,.46,.06),(1,-.4,-.2)); reach(J,'L',(-.10,.46,.06),(-1,-.4,-.2))
        F['root'].location=(x+2.12,7.7,z(0,7.7)+.10); F['root'].rotation_euler=(1.27,0,-pi/2); pose(F,body=(-.10,0,0),head=(-.35,0,.3),legL=-.30,legR=-.24,shinL=-.05,shinR=-.1,armL=(.1,-.5,0),armR=(.1,.5,0),foreL=.1,foreR=.1)
    join(J,fn); [on(F[n],lambda t:None) for n in JN+('body',)]; motes(50,((-3,3),(3,8),(.1,2.4)),3,(.004,.012)); return lambda t:aim(s.camera,V((1.15-.55*t,2.3,.80)),V((1.20-.60*t,7.7,.50)),30,.0)
def s20b():   # the grip, and the ground going by
    s=reset({**DRAG,'fogd':0,'sun':(.45,-.50,.55),'sunp':2.5,'amb_up':'#9a94b0','ao':.3,'beams':0}); G=empty('gr'); rd=random.Random(5); o=lib('nadal').ground(16,lambda x,y:.03*noise.noise(V((x*3,y*3,1))),MUD,90,3,(0,0),.3); o=o or bpy.data.objects['ground']; B=Batch(); [B.blob((rd.uniform(-1,1),rd.uniform(-5,5),.02),rd.uniform(.01,.05),rd.choice(MUD),rd) for _ in range(420)]; c=B.done(name='cl'); [on(q,lambda t,q=q:setattr(q,'location',(0,.95*t+.05*math.sin(t*10),0))) for q in (o,c)]
    b,h,L_=face_(False,arms=(1,-1)); b.rotation_euler=(pi/2,0,pi); b.location=(0,-.30,.24); W=mat('#a8a272'); [box((.055,.03,.80),W,b,(sx*.16,.222,-.20)) for sx in (1,-1)]; on(h,lambda t:setattr(h,'rotation_euler',(-.10,.0,.28+.10*math.sin(t*9)))); [ico(r,mat('#8a6a4c'),h,p,1,.3,(1,.35,1)) for r,p in ((.022,(.10,.150,.14)),(.016,(-.095,.160,.27)))]
    H=lib('leavey'); q,fs=H.hand(None,(.16,.0,.56),(0,0,0),'#b88462','#5f6044',1.35); H.grip(fs,.92); on(q,lambda t:(setattr(q,'location',(-.165+.008*math.sin(t*10),-.10,.53)),setattr(q,'rotation_euler',(-.10,0,pi+.32)))); on(b,lambda t:setattr(b,'location',(0,-.30+.03*math.sin(t*10),.24)))
    return lambda t:lib('stasney').look_at(s.camera,V((-.05,-.10,1.75)),V((-.03,.02,.3)),(0,1,0),32)
def hospital(look=WARDL):
    s=reset(look); box((16,26,.1),mat('#b4b8ac'),None,(0,9,-.05)); W=mat('#dfe4dc'); D=mat('#9fb4b0'); [box((.1,26,3.6),W,None,(sx*3.4,9,1.8)) for sx in (1,)]; box((7,.1,3.6),W,None,(0,16,1.8)); [box((.06,26,1.0),D,None,(sx*3.33,9,.5)) for sx in (1,)]; P=lib('pirga')
    for i in range(6): y=.2+2.9*i; box((.14,1.3,3.6),W,None,(-3.4,y+2.1,1.8)); box((.14,1.7,1.0),W,None,(-3.4,y+.6,.5)); box((.14,1.7,.7),W,None,(-3.4,y+.6,3.25)); [box((.06,.05,1.9),mat('#f4f0e4'),None,(-3.4,y+.6+q,1.95)) for q in (-.42,0,.42)]; box((.06,1.7,.05),mat('#f4f0e4'),None,(-3.4,y+.6,1.95))
    noshade(box((7,26,.1),mat('#e8ebe4'),None,(0,9,3.62))); [noshade(box((1.1,.5,.06),mat('#f6f4ea'),None,(0,2+4*i,3.5))) for i in range(4)]
    terrain(300,10,.2,20,('#9ab08a','#a8bc94'),(-155,10,-3.0),2); 
    for i in range(7): e=empty('jp',None,(-16-(i%3)*7,-2+i*5,-3)); box((5,4.4,2.8),mat('#c8b898'),e,(0,0,1.4)); loft([[(-3.4,-3.0,2.8),(3.4,-3.0,2.8),(3.4,3.0,2.8),(-3.4,3.0,2.8)],[(-1.6,-.5,4.4),(1.6,-.5,4.4),(1.6,.5,4.4),(-1.6,.5,4.4)]],mat(('#5f6878','#6c7484','#566070')[i%3]),None,e); box((3.4,.3,.25),mat('#4c5464'),e,(0,0,4.45))
    for i in range(4):
        for sx in ((-1,1)): b=P.bed((sx*2.1,3.2+2.9*i,0),sx*pi/2+pi,'#8fa4b0',None,'#d4d6d0'); 
    return s
def s21():   # the long room by the window
    s=hospital(); N=fig('#eef0ec','#eef0ec','#e6b898','#4a3022',None,'#eef0ec',h=1.66); loft([ring_z(-.45,.28,.24),ring_z(-.03,.19,.145)],mat('#eef0ec'),None,N['body']); box((.20,.10,.07),mat('#ffffff'),N['head'],(0,-.01,.155)); march(N,lambda t:(.10,7.2-1.0*t,0,pi),.9,0,.30); [lump(sx*2.1,3.2+2.9*i,sx,i) for i in range(4) for sx in (-1,1)]; motes(60,((-2.6,2.6),(1,9),(.5,2.8)),3,(.003,.008)); return lambda t:aim(s.camera,V((.95-.15*t,-.55+.35*t,1.72)),V((-.35,7.5,.90)),29,.0)
def lump(x,y,sx,i):   # a man under a blanket, head on the pillow near the wall
    g=sx; loft([[(x+g*u,y+v*w,.66+z) for v,z in ((-.40,-.06),(-.34,.10),(-.12,.24),(.12,.24),(.34,.10),(.40,-.06))] for u,w in ((.45,1.0),(.20,1.05),(-.3,.95),(-.85,.7))],mat(('#8fa4b0','#a0b0b8','#8a9ca4')[i%3]),None); box((.34,.55,.12),mat('#f4f2ea'),None,(x+g*.78,y,.70)); ico(.115,mat(('#dca57e','#c98f68','#e0b08c')[i%3]),None,(x+g*.70,y,.82),2); ico(.118,mat(('#3a2a20','#5a3a24','#2a1e18')[i%3]),None,(x+g*.735,y,.835),2)
def s21b():   # bandaged, awake
    s=hospital({**WARDL,'sun':(-.62,-.45,.50)}); [noshade(o) for o in bpy.data.objects if o.type=='MESH' and o.name.startswith('box') and o.location.x<-3.3 and o.dimensions.z>.8]; b,h,L_=face_(False,'#cfdcd8',arms=()); b.location=(-1.55,2.62,.74); b.rotation_euler=(.50,0,pi-.12); lidf(L_,lambda t:.05+.95*ease((t-.25)/.35)-.9*(1.0<t<1.08)); loft([[(x,y-.02,z) for x,y,z in ring_z(zz,w,d,12)] for zz,w,d in ((.285,.170,.190),(.365,.166,.186))],mat('#f6f2e6'),None,h); [setattr(q,'hide_render',True) for q in h.children if q.name.startswith('box') and abs(q.location.z-.318)<.004]
    loft([[(x*w,y,z) for x,z in ((-1,-.16),(1,-.16),(1.08,0),(1,.16),(-1,.16),(-1.08,0))] for w,y in ((.44,-.34),(.50,-.24),(.44,-.14))],mat('#f4f2ea'),None,b,loc=(0,-.02,.42)); loft([ring_z(-1.2,.56,.36),ring_z(-.50,.54,.36),ring_z(-.20,.50,.31),ring_z(-.12,.47,.29)],mat('#8fa4b0'),None,b); on(h,lambda t:setattr(h,'rotation_euler',(-.30,0,-.30+.42*ease((t-.5)/.7)))); motes(30,((-2.6,0),(1,3),(.8,2.2)),3,(.002,.005)); return lambda t:aim(s.camera,V((-1.20-.05*t,.95+.05*t,1.62)),V((-1.52,2.65,.96)),33,.0)
def s23():   # a thumb out, a duffel bag
    s=reset(ROAD); terrain(700,40,.5,30,('#8f9a58','#a3a862','#7f8c4c'),(0,300,-.5),3); box((6.4,400,.08),mat('#77757a'),None,(1.6,160,0)); quads([((1.6,2+5*i,.045),(.07,0,0),(0,1.2,0)) for i in range(40)],mat('#e8d8a0')); litter('tufts',1500,(-9,-1.9),(1,30),None,3,None,1.2,('#a8a458','#8f9a4c')); [tube((-4.6,6+15*i,0),(-4.6,6+15*i,7),.10,.08,mat('#6a5444'),None,6) for i in range(6)]; [box((1.6,.10,.12),mat('#6a5444'),None,(-4.6,6+15*i,6.5)) for i in range(6)]; [tree((x,y,0),h,i,('#7f9a4a','#8fa854','#6f8a44')) for i,(x,y,h) in enumerate(((9,26,8),(-11,34,9),(11,48,9),(-9,60,10)))]; ridge(600,60,'#a09cae',4,2200,200,0,-6)
    J=frank('tan',(-1.05,4.9,.0),pi*.93); pose(J,body=(0,0,-.1),armL=(.1,0,0),foreL=.2); on(J['armL'],lambda t:reach(J,'L',(-.52,.28+.01*math.sin(t*3),.36),(-.2,-.5,-.8))); on(J['foreL'],lambda t:None); on(J['head'],lambda t:setattr(J['head'],'rotation_euler',(.03,0,-.35+.35*ease((t-.8)/.5)))); tube((-1.55,5.25,.17),(-1.50,4.55,.17),.17,.17,mat('#6a6a46@cloth'),None,9); tube((0,.03,-.29),(0,.115,-.285),.013,.011,mat(SK),J['foreL'],6)
    A=lib('craig').auto((0,0,0),0,'#4f6f86'); on(A,lambda t:(setattr(A,'location',(.35,30-9.0*t+2.2*t*t,.03)),setattr(A,'rotation_euler',(0,0,pi)))); return lambda t:aim(s.camera,V((-.62+.05*t,1.45+.08*t,1.42)),V((-.50,7,1.05)),30,.0)
def s23b():   # the lit window at the end of the lane
    s=farm({**EVEH},near=lambda x,y:abs(x)<1.9,xs=8.8,hy=21,lit=True); quads([((0,10,.055),(1.5,0,0),(0,20,0))],mat('#9a8468')); J=frank('tan'); g=tube((0,0,-.36),(0,.0,-.86),.13,.15,mat('#7a7a52'),J['foreR'],9); march(J,lambda t:(-.25,4.6+1.0*t,.06,0),.92,0,.44); lamp((-7.0,15.4,1.8),'#ffb868',10,11,beam=.5,shadow=False); return lambda t:aim(s.camera,V((.60-.05*t,1.3+.45*t,1.35)),V((-1.9,12,1.60)),30,.0)
def s22():   # a plain parcel on a kitchen table
    s=reset({**OFFICE,'sun':(-.55,-.35,.58),'beams':.3}); box((3.4,1.5,.07),mat('#b08a5c@wood'),None,(0,1.3,.72)); box((9,.1,4),mat('#c8d0bc'),None,(0,3.2,1.6)); box((1.6,.06,1.3),mat('#efe8d8'),None,(-.9,3.13,1.75)); noshade(box((1.4,.05,1.1),mat('#cfe4f0',1.0),None,(-.9,3.11,1.75))); box((.05,.05,1.1),mat('#efe8d8'),None,(-.9,3.08,1.75)); box((.62,.44,.012),mat('#c8a070'),None,(-.10,1.30,.763),(0,0,.18)); box((.34,.24,.006),mat('#f2ead6'),None,(.42,1.52,.762),(0,0,-.25)); [box((.24-.05*(i%2),.008,.002),mat('#6c6860'),None,(.42+.012*i,1.58-.03*i,.767),(0,0,-.25)) for i in range(5)]
    c=lib('fike').case(None,False,True); c=c[0] if isinstance(c,tuple) else c; c.scale=(.076,)*3; c.location=(-.05,1.24,.815); c.rotation_euler=(-1.0,0,.08); H=lib('leavey'); h,fs=H.hand(None,(.34,.98,.80),(0,0,.5),SK,'#a8604a',1.0); q=lambda t:ease((t-.3)/.8); on(h,lambda t:(H.grip(fs,.35),setattr(h,'location',V((.52,.66,.84)).lerp(V((.20,1.02,.83)),q(t))),setattr(h,'rotation_euler',(-.12,.0,.62)))); [on(x,lambda t:None) for r in fs for x in r if x]; motes(24,((-.8,.8),(.6,2),(.8,1.6)),3,(.0015,.004)); return lambda t:aim(s.camera,V((-.10+.04*t,.20+.06*t,1.62)),V((.0,1.43,.74)),35,.0)
def s24():   # no shells here, only weather
    s=reset(STORM); fl=((.50,.9),(.66,.7),(1.55,1.0),(1.70,.8),(2.45,.9)); L_=lambda t:sum(a*math.exp(-9*(t-h)) for h,a in fl if t>=h); box((7,7,.1),mat('#7a6454@wood'),None,(0,3,-.05)); W=mat('#7c86a0'); box((2.3,.1,3.2),W,None,(-2.05,4.6,1.6)); box((2.3,.1,3.2),W,None,(1.95,4.6,1.6)); box((1.8,.1,.9),W,None,(-.05,4.6,.45)); box((1.8,.1,.75),W,None,(-.05,4.6,2.83)); [noshade(box((.1,8,3.2),W,None,(sx*2.9,2,1.6))) for sx in (1,-1)]; F=mat('#aab2c4'); [box((.06,.12,1.56),F,None,(x,4.56,1.68)) for x in (-.9,-.05,.8)]; [box((1.76,.12,.06),F,None,(-.05,4.56,z)) for z in (.92,1.68,2.44)]
    noshade(box((7,9,.1),mat('#6a7490'),None,(0,2,3.22)))
    sky_=quads([((0,30,6),(30,0,0),(0,0,12))],mat('#3a4668',1,1,False)); noshade(sky_); fq=noshade(quads([((0,29,6),(30,0,0),(0,0,12))],mat('#cfdcff',1.0,1,False))); on(fq,lambda t:setattr(fq,'location',(0,0,0) if L_(t)>.35 else (0,0,-90))); [tree((x,13,-.5),5.5,i+2,('#2c3a44','#34444c','#26323c')) for i,x in enumerate((-3.0,2.6))]; rain((0,7.0,1.6),(5,2.0,5),160,9,.10,'#b8c8e0',.006,.45)
    lamp((-.1,6.4,2.9),'#c8d8ff',30,14,on=lambda t:min(1,L_(t)),beam=0,shadow=True); lamp((1.4,1.2,2.2),'#8094cc',1.8,5,beam=0,shadow=False)
    lib('pirga').bed((1.05,3.1,0),0,'#5c6c84',None,'#6a5040'); J=fig('#d8dce0','#8a98b0',SK,HR,None,'#d8dce0',h=1.76); seat(J,.20,-.50); J['root'].location=(.42,2.85,J['root'].location.z); J['root'].rotation_euler=(0,0,.95); 
    def fn(t): k=min(1,L_(t)*1.2); J['body'].rotation_euler=(-.42-.30*ease(k),0,0); J['head'].rotation_euler=(-.25-.25*ease(k),0,0); reach(J,'R',V((.16,.40,.12)).lerp(V((.13,.20,.62)),ease((t-.55)/.25)),(1,.2,-.5)); reach(J,'L',V((-.16,.40,.12)).lerp(V((-.13,.20,.62)),ease((t-.60)/.25)),(-1,.2,-.5))
    join(J,fn); return lambda t:aim(s.camera,V((-1.35+.12*t,-.15+.10*t,1.55)),V((.15,3.5,1.02)),29,.0)
def s25():   # first light, and he walks out into it
    s=farm(GOLD_,near=lambda x,y:abs(x+.0)<.85 and y<30,xs=8.25,hy=54); J=frank('man'); march(J,lambda t:(.0,5.0+.95*t,.03,0),.88,0,.42,head=lambda t:(-.06,0,.25*math.sin(t*1.2))); on(J['armL'],lambda t:setattr(J['armL'],'rotation_euler',(.18*math.sin(t*5.5),-.10,0))); on(J['armR'],lambda t:setattr(J['armR'],'rotation_euler',(-.18*math.sin(t*5.5),.10,0))); motes(60,((-3,3),(2,10),(.3,3)),3,(.004,.010)); return lambda t:aim(s.camera,V((-.85+.10*t,1.6+.55*t,1.15+.10*t)),V((.15,12,1.25)),30,.0)
def s26():   # the third time: a man's hands, and he lets the earth run through them
    s,(R,fr),(Q,fl)=hands({**CLOSEB,'sunc':'#ffd69a','sun':(-.48,.40,.50),'amb_dn':'#6f6050'},SOIL,'#a8604a',k=1.06,seed=2); H=lib('leavey'); [onion((x,y,.02)).__setattr__('rotation_euler',(r1,r2,i)) for i,(x,y,r1,r2) in enumerate(((.02,.36,.15,.1),(-.02,-.44,.2,-.1),(.0,.62,-.1,.2)))]; rd=random.Random(3); C=[ico(rd.uniform(.007,.017),mat(SOIL[i%3]),None,(0,0,-9),1,.3) for i in range(46)]
    def fn(t):
        u=ease((t-.25)/.75); H.grip(fr,.30+.55*u-.25*ease((t-1.2)/.5)); H.grip(fl,.30+.50*u); R.location=(.085,-.045+.02*u,.06+.10*ease((t-.8)/.6)); Q.location=(-.085,-.045+.02*u,.06+.06*ease((t-.8)/.6)); R.rotation_euler=(-.15+.1*u,0,.28); Q.rotation_euler=(-.15+.1*u,0,-.28)
        for i,o in enumerate(C): a=.95+i*.02; x,y=.03*math.cos(i*2.4)+.03,.07+.045*math.sin(i*1.7); o.location=(x,y,max(.03,.16-3.0*(t-a)**2)) if t>a else (0,0,-9)
    on(R,fn); on(Q,lambda t:None); [on(x,lambda t:None) for q in (*fr,*fl) for x in q if x]; [on(o,lambda t:None) for o in C]; return lambda t:topcam(s,t,1.30-.05*t,.0,.03)
def s26b():   # and the whole field
    s=farm({**GOLD_,'fogd':620,'sun':(.45,.55,.40)},near=lambda x,y:abs(x)<.75 and 5.0<y<7.2,xs=13.75,hy=58); J=frank('man',(0,6,.03),0); crawl_(J,0,.03); K=dict(J); pose(J,legL=.95,shinL=-1.95); k=lambda t:ease((t+.25)/3.7)
    return lambda t:aim(s.camera,V((-.9,3.0,1.35)).lerp(V((-1.6,-3.5,7.4)),k(t)),V((.05,8.5,.35)).lerp(V((.1,17.5,.0)),k(t)),30,.0)
COUNT_SHOTS=()
LABELS=[(0,2.35,['TRUE STORY'],285),(6.85,10.1,['FRANK VOLOCK','ORANGE COUNTY, NEW YORK'],285),(19.4,21.35,['DECEMBER 1951'],285),(23.85,25.5,['KOREA','2ND INFANTRY DIVISION'],285),(56.0,57.5,['OSAKA, JAPAN'],285),(72.6,75.0,['FRANK VOLOCK','1928 - 2025'],285)]
SOURCE=(71.6,'SOURCE: NATIONAL PURPLE HEART HONOR MISSION')
HITS=[(HIT1,3),(HIT2,2),(HIT3,3)]
FLASHES=[(HIT1,.08),(HIT3,.12)]
INSERTS=[(62.5,64.5,'number',dict(to=15,label='YEARS LATE'))]
