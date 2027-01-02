"""Robert Cloninger: ninety-two men, one gets Hawaii. He is one of the other ninety-one."""
import random
from lp import *
SLUG='cloninger'; FPS=30; END=75.0; PCT=67; REAL=True
VOICE='am_michael'; SPEED=1.17
SAY={'1967':'nineteen sixty-seven','1968':'nineteen sixty-eight','2026':'twenty twenty-six','Cloninger':'Cloninger','Khe Sanh':'Kay Sahn','Tet':'Tett'}
L=[
("s01","Ninety-two Marines in one training platoon. One of them gets Hawaii.",0.45),
("s02","The other ninety-one get Vietnam.",0.6),
("s03","Robert Cloninger is one of the ninety-one.",0.4),
("s04","He's twenty. He signed up in August 1967.",0.35),
("s05","Like a blank check, he says, with your life on the line.",0.5),
("s06","1968. The Tet Offensive. Khe Sanh.",0.45),
("s07","Six thousand Americans, surrounded. The siege lasts seventy-seven days.",0.5),
("s08","Then comes the jungle. Thirty, forty days at a time.",0.35),
("s09","Heat. Then monsoon rain. He never takes his boots off.",0.45),
("s10","And he's always waiting for something to happen.",0.45),
("s11","Normally, he says, it did.",0.6),
("s12","An ambush. A grenade, right beside him.",1.6),
("s13","He doesn't even know he's hit.",0.5),
("s14","Then he sees the blood running down his arm.",0.45),
("s15","The metal went down to the bone, close to the nerves.",0.4),
("s16","A field dressing. A helicopter. Thirty days in hospital.",0.7),
("s17","And then? They send him back to the war.",1.3),
("s18","When he does get home, there's no welcome. Kicked to the curb, he says.",0.45),
("s19","He works in insurance. He builds things out of wood.",0.4),
("s20","But he's still on guard. You can ask his wife.",0.5),
("s21","She's the one who sends in his name. She doesn't tell him.",0.45),
("s22","2026. One wounded veteran is picked for North Carolina.",0.5),
("s23","This time, the one is him.",1.6),
]
T={'s01':(0,2.55),'s01b':(2.55,4.25),'s02':(4.25,6.55),'s03':(6.55,9.25),'s04':(9.25,10.90),'s04b':(10.90,12.85),'s05':(12.85,15.80),'s06':(15.80,17.95),'s06b':(17.95,21.05),'s07':(21.05,23.50),
   's08':(23.50,25.0),'s08b':(25.0,26.80),'s09':(26.80,27.60),'s09b':(27.60,28.70),'s09c':(28.70,30.25),'s10':(30.25,32.80),'s11':(32.80,34.70),'s12':(34.70,35.60),'s12b':(35.60,37.70),'s12c':(37.70,38.60),'s13':(38.60,40.40),
   's14':(40.40,43.10),'s15':(43.10,46.15),'s16':(46.15,47.40),'s16b':(47.40,48.40),'s16c':(48.40,49.60),'s17':(49.60,51.20),'s17b':(51.20,53.45),'s18':(53.45,55.60),'s18b':(55.60,57.35),'s19':(57.35,58.85),'s19b':(58.85,60.45),
   's20':(60.45,63.30),'s21':(63.30,66.45),'s22':(66.45,69.0),'s22b':(69.0,70.95),'s23':(70.95,72.75),'s23b':(72.75,75.0)}
HIT1,HIT2=21.12,37.30
_reset=reset
def reset(look): s=_reset(look); c=s.cycles; c.use_adaptive_sampling=True; c.adaptive_min_samples=2; c.adaptive_threshold=.02; c.samples=3; LOOK["beam_rays"]=6; return s
import importlib.util as _iu
def lib(n):   # models already built for earlier films
    k='_lib_'+n.replace('-','_')
    if k not in globals():
        sp=_iu.spec_from_file_location(k,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..',n,'story.py')); m=_iu.module_from_spec(sp); sp.loader.exec_module(m); globals()[k]=m
    return globals()[k]
def on(o,f): ANIM.append((o,f))
def at(n,x): return x-T[n][0]
JN=('root','head','armL','armR','foreL','foreR','legL','legR','shinL','shinR')
def join(J,fn): on(J['body'],fn); [on(J[k],lambda t:None) for k in JN]
def noshade(o): o.visible_shadow=False; return o
def soft(*a,**k): lib('kaczmarek').soft(*a,**k)
def flare(*a,**k): lib('volock').flare(*a,**k)
def motes(*a,**k): lib('palmieri').motes(*a,**k)
def jolt(t,hs,a=.16,k=4): return sum(a*math.exp(-k*(t-h)) for h in hs if t>=h)
def mar(*a,**k): return lib('palmieri').mar(*a,**k)
def walk(*a,**k): lib('palmieri').walk(*a,**k)
def ports(J,*a): lib('nadal').ports(J,*a)
def dn(cam,loc,tgt,lens=34,up=(0,1,0)): lib('stasney').look_at(cam,V(loc),V(tgt),up,lens)
# ---------------------------------------------------------------- looks
DECK=dict(sun=(-.62,.34,.40),sunc='#ffdc9c',sunp=3.5,amb_up='#8ea6d8',amb_dn='#80807c',fog='#e6dcc8',fogd=300,sky_top='#5f94d4',sky_hor='#f6e8cc',sky_bot='#cfcab8',ao=.5,beams=.15,plain=True)
BEACH=dict(sun=(-.45,.52,.42),sunc='#ffe6ac',sunp=3.3,amb_up='#a8c4e8',amb_dn='#a09880',fog='#e8ecdc',fogd=700,sky_top='#3f90e0',sky_hor='#fbeecb',sky_bot='#bfe0e0',ao=.5,beams=.15,plain=True)
DAWN=dict(sun=(.30,.80,.16),sunc='#ffb070',sunp=2.7,amb_up='#8c94c4',amb_dn='#6a6474',fog='#eeb48c',fogd=150,sky_top='#5470b8',sky_hor='#ffd29a',sky_bot='#d8a080',ao=.6,beams=.4,plain=True)
RANK=dict(sun=(-.62,-.50,.42),sunc='#ffe6b8',sunp=2.7,amb_up='#a4b4d4',amb_dn='#84807c',fog='#e0dccc',fogd=90,sky_top='#6c9cd8',sky_hor='#f4e8d0',sky_bot='#cfcab8',ao=.3,beams=.15,plain=True)
BUSN=dict(sun=(.45,-.40,.60),sunc='#a8bcf0',sunp=.9,amb_up='#6878ac',amb_dn='#444e76',fog='#39466e',fogd=70,sky_top='#16224a',sky_hor='#4a5a88',sky_bot='#39466e',ao=.4,beams=.5,plain=True)
DESK=dict(sun=(-.60,-.28,.62),sunc='#ffe2ac',sunp=2.5,amb_up='#a8a4ac',amb_dn='#8a7864',fog='#6a5e58',fogd=0,sky_top='#b8cce0',sky_hor='#f2e8d0',sky_bot='#c8c0a8',ao=.3,beams=.3,plain=True)
TETN=dict(sun=(.30,.62,.55),sunc='#dfe6c8',sunp=1.5,amb_up='#7c88b4',amb_dn='#5c5878',fog='#5c6288',fogd=70,sky_top='#1f2b56',sky_hor='#7a7f9c',sky_bot='#5c6288',ao=.5,beams=.35)
SANH=dict(sun=(-.60,.38,.30),sunc='#ffc890',sunp=2.9,amb_up='#98a8d0',amb_dn='#7c6c68',fog='#d8b8a0',fogd=1500,sky_top='#5f88c4',sky_hor='#fbdab0',sky_bot='#d0b49c',ao=0,beams=.1,beam_far=300)
TREN=dict(sun=(-.55,.45,.48),sunc='#ffd2a0',sunp=2.7,amb_up='#a4a8c0',amb_dn='#84685c',fog='#dcb898',fogd=90,sky_top='#7f92b8',sky_hor='#f4d4ac',sky_bot='#d4b094',ao=.6,beams=.4)
JUNG=dict(sun=(.34,.55,.60),sunc='#fff0b8',sunp=3.0,amb_up='#94b4b0',amb_dn='#5c6c4c',fog='#c8dcae',fogd=75,sky_top='#9cc4d8',sky_hor='#eef4d4',sky_bot='#b8cc9c',ao=.6,beams=.55)
TOPJ=dict(sun=(-.50,.30,.66),sunc='#fff2c8',sunp=3.0,amb_up='#94b8c0',amb_dn='#54684c',fog='#cfe0c8',fogd=260,sky_top='#9cc4d8',sky_hor='#eef4d4',sky_bot='#b8cc9c',ao=.8,beams=0)
HEAT=dict(sun=(.28,.70,.42),sunc='#ffdc90',sunp=3.5,amb_up='#a8b09c',amb_dn='#7c7050',fog='#f2dc9c',fogd=55,sky_top='#dce0b8',sky_hor='#fff0bc',sky_bot='#e0cc90',ao=.3,beams=.5)
RAINY=dict(sun=(.20,.50,.75),sunc='#c4d4dc',sunp=1.1,amb_up='#8ca4b0',amb_dn='#566860',fog='#8fa6a4',fogd=42,sky_top='#9cb0b4',sky_hor='#b4c4c0',sky_bot='#8fa6a4',ao=.5,beams=0,wet=dict(amount=.5,size=2.2))
DUSKG=dict(sun=(-.60,.62,.42),sunc='#f0e6b8',sunp=2.3,amb_up='#94b0ac',amb_dn='#64745a',fog='#8fa890',fogd=26,sky_top='#9cb8b4',sky_hor='#c4d4b0',sky_bot='#8fa890',ao=.3,beams=.2)
AFTER=dict(sun=(.34,.50,.66),sunc='#fff0c0',sunp=2.7,amb_up='#a0b0ac',amb_dn='#6c705c',fog='#d4d8bc',fogd=38,sky_top='#a8c4cc',sky_hor='#eef0d4',sky_bot='#c0c8a4',ao=.4,beams=.5)
COLD=dict(sun=(-.5,-.5,.6),sunc='#dfeaf4',sunp=.9,amb_up='#8fa8b8',amb_dn='#64757f',fog='#3c4c58',fogd=0,sky_top='#3c4c58',sky_hor='#4c5c68',sky_bot='#3c4c58',ao=0,beams=0,plain=True)
WARDL=dict(sun=(-.55,-.10,.52),sunc='#fff0d0',sunp=2.5,amb_up='#b4c0d0',amb_dn='#98a09c',fog='#d4dcd8',fogd=0,sky_top='#a8c8e4',sky_hor='#f6f0dc',sky_bot='#d0d8d0',ao=.4,beams=.4,plain=True)
BACK=dict(sun=(-.45,.66,.20),sunc='#ffb47c',sunp=2.7,amb_up='#8c98c0',amb_dn='#6c6060',fog='#dca888',fogd=190,sky_top='#5a74b0',sky_hor='#ffd0a0',sky_bot='#c89c84',ao=.6,beams=.35)
CITYN=dict(sun=(-.40,-.45,.60),sunc='#9fb4ec',sunp=.8,amb_up='#6474a8',amb_dn='#464e74',fog='#3c4870',fogd=60,sky_top='#18234a',sky_hor='#4c5a86',sky_bot='#3c4870',ao=.4,beams=.4,plain=True,wet=dict(amount=.55,size=3,cols=('#4a4f5c','#555a68')))
OFF=dict(sun=(-.58,.30,.50),sunc='#ffe8c0',sunp=2.5,amb_up='#b0b0bc',amb_dn='#8a8074',fog='#8a8480',fogd=0,sky_top='#a8c8ec',sky_hor='#eef0e4',sky_bot='#c0c8bc',ao=.4,beams=.3,plain=True)
WOODW=dict(sun=(-.62,.42,.46),sunc='#ffd89c',sunp=3.1,amb_up='#a49c98',amb_dn='#86705a',fog='#5c4c40',fogd=0,sky_top='#c0d8ec',sky_hor='#f8ecd0',sky_bot='#c8c0a0',ao=.4,beams=.7,plain=True)
NIGHTR=dict(sun=(.35,.72,.52),sunc='#a8bcf4',sunp=1.3,amb_up='#6e7cae',amb_dn='#565a80',fog='#2c3658',fogd=0,sky_top='#1c2a58',sky_hor='#5a6c9c',sky_bot='#2c3658',ao=.4,beams=.35,plain=True)
EVEN=dict(sun=(.40,.70,.20),sunc='#ffa878',sunp=1.2,amb_up='#747cac',amb_dn='#605c78',fog='#6c6890',fogd=0,sky_top='#34447c',sky_hor='#e8a890',sky_bot='#7c7498',ao=.4,beams=.15,plain=True)
MAPL=dict(sun=(-.55,-.35,.55),sunc='#ffe8c0',sunp=2.8,amb_up='#a4b0cc',amb_dn='#7c7c90',fog='#3a4460',fogd=0,sky_top='#3a4460',sky_hor='#4a5674',sky_bot='#3a4460',ao=.3,beams=0,plain=True)
SKN='#dba27a'; HR='#4a3420'; UT='#68704c'; UT2='#5f6746'; FL='#6b7350'; SKR=('#dba27a','#8a5a3c','#e0ae88','#b87f5a','#c98f68'); CLAYC=('#a8664a','#b4745a','#98583e')
# ---------------------------------------------------------------- Robert. No picture of him could be read: face and hair are invented
def rob(kind='war',shirt=None,lids=False,**k):
    sh=shirt or {'recruit':UT,'war':UT2,'ward':'#cfdcd8','old':'#50688c'}[kind]; hr={'old':'#e4e0d8'}.get(kind,HR)
    b,h=bust(None,sh,None,hr,None,chev=0,skin=SKN,older=kind=='old',**k); q=set(h.children); crop_hair(h,hr); [setattr(o,'scale',(.66,.7,.6)) for o in h.children if o not in q and o.name.startswith('box')]
    if kind=='war': lib('palmieri').vest(b); lib('nadal').m1(h,.27,1.14)
    if kind=='old': [bpy.data.objects.remove(o) for o in list(h.children) if o not in q and o.name.startswith('box')]
    if kind=='recruit': cover(h,.285,1.12)
    return b,h
def cover(hd,z=.055,k=1.0,col='#6a7250'):   # the eight-pointed utility cap
    r=lambda zz,w,d:[(x*k,y*k,z+zz*k) for x,y,_ in ring_z(0,w,d,8)]; c=mat(col); loft([r(-.022,.150,.166),r(.034,.153,.169)],c,None,hd); loft([r(.030,.152,.168),r(.105,.178,.194),r(.118,.170,.186),r(.121,.03,.03)],c,None,hd); box((.20*k,.115*k,.012),mat('#5c6444'),hd,(0,.205*k,z-.004),(-.16,0,0))
def recruit(i=0,loc=(0,0,0),rot=0,h=1.76):
    J=fig(UT if i%2 else UT2,UT2 if i%2 else UT,SKR[i%5],'#2b2018',None,UT if i%2 else UT2,loc=loc,rot=rot,h=h); cover(J['head'],.05,.94); pose(J,armL=.03,armR=.03,foreL=.10,foreR=.10); return J
def solid(J,name='man'):   # one mesh out of a jointed figure, for scatter()
    bpy.context.view_layer.update(); ob=[o for o in J['root'].children_recursive if o.type=='MESH']
    for o in ob: m=o.matrix_world.copy(); o.parent=None; o.matrix_world=m
    return merge(ob,name)
def block(skip=None,cols=7,rows=13,dx=1.02,dy=1.22,y0=0):   # seven files of thirteen: the ninety-one
    K=kit(*[solid(recruit(i)) for i in range(5)]); P=[((c*3+r*2+r*c)%5,((c-(cols-1)/2)*dx,y0+r*dy,0),(0,0,.03*math.sin(c*5+r*3)),1+.025*math.sin(c*3+r*7)) for r in range(rows) for c in range(cols) if not(skip and skip==(c,r))]; return scatter(K,P,'platoon')
def deck(look=DECK):
    s=reset(look); lib('nadal').ground(70,lambda x,y:0,('#c2a67c','#ccb188','#b89b72'),46,3,(0,8),.3); [quads([((0,y,.012),(30,0,0),(0,.05,0))],mat('#dcd8c4')) for y in (-2.2,17.6)]; terrain(900,24,.3,40,('#8fa260','#9aac68','#849858'),(0,8,-.5),3); return s
def woods(look=JUNG,seed=2,trail=1.0,grass=1300,trees=44,wide=0):
    s=lib('kaczmarek').green(look,seed,trail,grass,(-10,10),(1.5,30),trees,True); rd=random.Random(seed+5); B=Batch()
    for i in range(70): sx=rd.choice((-1,1)); leafy(B,(sx*rd.uniform(trail+.5+wide,7),rd.uniform(3+2*wide,26),.2),rd.uniform(.9,2.3),rd,JG,7)
    B.done(name='plants'); litter('leaves',500,(-1.3,1.3),(0,18),lambda a,b:.10,seed); return s
def leaves_near(P,seed=3,cols=('#35582f','#3f6738','#2f4f2b')):   # dark leaves that frame the lens
    rd=random.Random(seed); B=Batch(); [leafy(B,p,h,rd,cols,8) for p,h in P]; return B.done(name='frame')
def falling(n,b,seed=3,t0=-9): lib('anderson-james').falling(n,b,seed,t0=t0)
# ================================================================ the shots
def s01():   # ninety-two from straight above; one walks out
    s=deck(); block(); J=recruit(0,(0,16.1,0),0); t0=.85; go=lambda t:max(0,t-t0)
    march(J,lambda t:(1.35*max(0,go(t)-.25)*1.5,16.1,0,-pi/2*ease(go(t)/.3)),1.05,0,.44) ; f=ANIM[-7:] ; J0=dict(J)
    on(J['body'],lambda t:pose(J,legL=0,legR=0,shinL=0,shinR=0,body=0) if t<t0+.15 else None)
    return lambda t:dn(s.camera,(.5*ease(t/2.5),6.3,23.0+1.0*t),(.5*ease(t/2.5),6.3,0),33)
def s01b():   # Hawaii
    s=reset(BEACH); C=lib('craig'); C.swell(('#2f9ab4','#3fb0c0','#278aa8'),.22,1.1,1600,110,.02,2,(0,70),z=-.55); lib('nadal').ground(60,lambda x,y:-.10*max(0,y-7.5)+.05*noise.noise(V((x*.5,y*.5,1))),('#ecd6a4','#f2deb0','#e4cc98'),60,3,(0,2),.3)
    quads([((3*math.sin(i*.9)+(-16+i*2.2),12.6+.5*math.sin(i*1.7),-.32),(1.3,.1*math.cos(i),0),(0,.22,0)) for i in range(15)],mat('#f8fbf4')); [palm((x,y,0),h,i+2) for i,(x,y,h) in enumerate(((-3.2,8.2,7.5),(3.6,9.5,8.6),(5.0,7.4,6.4)))]
    lib('nadal').ground(900,lambda x,y:max(-9,120*math.exp(-(((x-90)/120)**2+((y-760)/90)**2)**2)*(.75+.25*math.sin(x*.05))+70*math.exp(-(((x+230)/210)**2+((y-800)/80)**2))-9),('#7f9a6c','#8fa878','#6f8c64'),46,5,(0,800),.3)
    J=recruit(0,(-.35,4.9,0),.12); bag_=tube((.42,0,.0),(.42,0,.86),.17,.165,mat('#5c6444'),J['root'],9); tube((.42,0,.86),(.42,0,.95),.165,.05,mat('#535b3e'),J['root'],9); on(J['head'],lambda t:setattr(J['head'],'rotation_euler',(.06,0,-.25+.35*ease(t/1.3)))); return lambda t:aim(s.camera,V((.75-.10*t,.3+.25*t,1.55)),V((.0,8,1.70)),27,.0)
def seabag(J): tube((.16,-.30,.50),(.34,.42,.60),.145,.135,mat('#56603f'),J['body'],8); reach(J,'R',(.30,.30,.52),(1,-.1,-.6))
def s02():   # the others, toward the aeroplane
    s=reset(DAWN); lib('nadal').ground(260,lambda x,y:0,('#8c8c92','#96969a','#838389'),50,3,(0,60),.3); quads([((0,40,.02),(.10,0,0),(0,60,0))],mat('#d8d0b4')); A=airlifter(); A.location=(3.5,52,3.6); A.rotation_euler=(0,0,pi/2+.18); [tube((3.5+dx,52+dy,0),(3.5+dx,52+dy,3),.22,.22,mat('#3a4046'),None,7) for dx,dy in ((-9,0),(2,2.6),(2,-2.6))]
    for o in [q for q in bpy.data.objects if q.name.startswith('prop')]: ANIM[:]=[(a,f) for a,f in ANIM if a!=o]
    n=0
    for r in range(8):
        for c in range(4): J=recruit(n,(0,0,0),0,1.74+.03*((n*7)%4)); x=(c-1.5)*1.05; y=4.2+r*1.5; march(J,lambda t,x=x,y=y:(x,y+1.3*t,0,0),.95,0 if n%3 else .12,.46); seabag(J); n+=1
    ridge(420,26,'#8a86a8',3,1500,140,0,-4); return lambda t:aim(s.camera,V((-2.3+.25*t,-.9+.55*t,1.25+.35*t)),V((.7,14+.6*t,1.65)),29,.0)
def s03():   # one of them
    s=reset(RANK); lib('nadal').ground(60,lambda x,y:-2.15,('#9a9c9a','#a2a4a0','#939694'),20,3,(0,0),.3); box((26,7,5),mat('#e4dcc8'),None,(3,-40,1.6)); box((27,8,.6),mat('#96584a'),None,(3,-40,4.3)); P=[]
    b,h=rob('recruit'); P.append((b,h)); b.rotation_euler=(0,0,.0)
    for i,(x,y) in enumerate(((-1.02,-.06),(1.02,.03),(-2.04,.0),(2.04,-.04),(-.52,-1.3),(.55,-1.32),(-1.6,-1.28),(1.62,-1.3),(-1.05,-2.6),(.0,-2.62),(1.08,-2.6))):
        c,d=bust(None,UT if i%2 else UT2,None,'#2b2018',None,chev=0,skin=SKR[(i+1)%5]); c.location=(x,y,.03*math.sin(i*4)); cover(d,.285,1.12)
    for o in [b]+[o for o in bpy.data.objects if o.name.startswith('bust') and o!=b]: loft([ring_z(-2.15,.26,.16),ring_z(-1.4,.29,.18),ring_z(-.86,.318,.205)],mat(UT),None,o); loft([ring_z(-.93,.325,.212),ring_z(-.86,.325,.212)],mat('#2f2a22'),None,o)
    on(h,lambda t:setattr(h,'rotation_euler',(-.02,0,.012*math.sin(t*2)))); k=lambda t:ease((t-.1)/2.1); return lambda t:aim(s.camera,V((-1.75,2.9,.62)).lerp(V((-.14,1.62,.46)),k(t)),V((.35,-.4,.34)).lerp(V((.0,0,.345)),k(t)),34,.0)
def s04():   # a bus at night, boys getting off
    s=reset(BUSN); lib('nadal').ground(80,lambda x,y:0,('#5c6070','#646878','#545868'),30,3,(0,20),.3); e=empty('bus',None,(.9,8.4,0)); G,K,W=mat('#8c9478'),mat('#23262c'),mat('#ffd89a',1.1); D=mat('#6c7460')
    box((9.5,2.4,1.25),G,e,(1.6,0,1.05)); box((9.5,2.4,.55),G,e,(1.6,0,2.75)); box((9.3,2.2,.14),D,e,(1.6,0,3.08)); noshade(box((9.3,2.1,.92),W,e,(1.6,0,2.1))); [box((.10,2.44,.95),G,e,(x,0,2.1)) for x in (-3.1,-1.7,-.5,.7,1.9,3.1,4.3,5.5)]; box((9.6,2.46,.07),mat('#d8d0b0'),e,(1.6,0,1.72)); noshade(box((1.05,.05,2.05),mat('#ffe2ac',1.0),e,(-2.4,-1.21,1.36))); [tube((x,-1.24,.45),(x,-1.0,.45),.45,.45,K,e,12) for x in (-.6,4.4)]; box((1.0,.5,.22),K,e,(-2.4,-1.35,.22)); box((.9,.06,.20),mat('#2c3040'),e,(3.2,-1.23,1.38))
    lamp((-1.5,6.2,2.6),'#ffd08c',7,9,beam=.6,shadow=False); tube((-3.6,7.6,0),(-3.6,7.6,5.2),.06,.05,mat('#3c4254'),None,6); ico(.16,mat('#fff0c8',1.6),None,(-3.6,7.3,5.1),1); lamp((-3.6,7.2,5.0),'#ffe0a8',10,12,((0,-.1,-1),50),beam=.7,shadow=False)
    for i,(x0,y0,d) in enumerate(((-1.5,6.5,0),(-1.45,6.9,.62),(-2.6,5.0,-.9))):
        J=fig(('#c8c0a4','#9c4f40','#5c7ca0')[i],('#4c5470','#5a5650','#3f4458')[i],SKR[(i*2)%5],('#3a2618','#1d1512','#6a4a2c')[i],None,None,h=1.76); J['root'].location=(0,0,0); march(J,lambda t,d=d,i=i:(-1.5-.75*max(0,t-d)*.45-(.7 if i==2 else 0),6.55-1.35*max(-.1,t-d),.42*(1-ease((t-d+.1)/.35)),pi-.28),1.05,i*1.7,.40)
    I=recruit(2,(-.15,4.7,0),1.15,1.84); [bpy.data.objects.remove(o) for o in list(I['head'].children)[-3:]]; hat_on(I['head'],'campaign',.06,.94); reach(I,'R',(.34,.10,.05),(1,-.5,-.2)); reach(I,'L',(-.34,.10,.05),(-1,-.5,-.2)); return lambda t:aim(s.camera,V((-1.05+.10*t,-.2+.2*t,1.55)),V((-1.45,8,1.40)),29,.0)
def shoe(par=None,col='#4a3226',k=1.0):   # plain low shoe, toe +Y, sole z 0
    e=empty('shoe',par); e.scale=(k,)*3; C,K=mat(col),mat('#1f1a18'); R=lambda y,w,z0,z1,t=1:[(-w,y,z0),(w,y,z0),(w*t,y,z1),(-w*t,y,z1)]; loft([R(-.135,.034,.0,.022),R(-.05,.036,.0,.022),R(.06,.049,.0,.022),R(.13,.040,.004,.024),R(.158,.018,.01,.026)],K,None,e); loft([R(-.130,.032,.022,.090,.8),R(-.06,.036,.022,.098,.75),R(.01,.038,.022,.084,.6),R(.07,.045,.022,.058,.65),R(.13,.036,.022,.044,.7),R(.152,.016,.024,.034,.7)],C,None,e); return e
def s04b():   # the yellow footprints
    s=reset({**BUSN,'sunp':1.5}); lib('nadal').ground(24,lambda x,y:0,('#62667a','#6a6e82','#5a5e72'),40,3,(0,4),.3); Y=mat('#f0c43c'); rd=random.Random(1)
    def sole(x,y,a):
        q=empty('fp',None,(x,y,.008),(0,0,a)); pts=[(-.030,-.135),(.030,-.135),(.036,-.07),(.028,.0),(.050,.07),(.046,.12),(.020,.158),(-.016,.158),(-.042,.12),(-.046,.06),(-.028,.0),(-.036,-.07)]; obj('print',[(a_*1.12,b_*1.1,0) for a_,b_ in pts],[tuple(range(12))],Y,None,q)
    for r in range(5):
        for c in (-2,-1,0,1,2): [sole(c*.78+sx*.085,1.1+r*.92,-sx*.39) for sx in (1,-1)]
    def legs(x,y,t1,t2,cl,sc):
        for sx,t0 in ((1,t1),(-1,t2)):
            e=empty('lg',None,(x+sx*.085,y,0),(0,0,-sx*.39)); shoe(e,sc); tube((0,-.055,.085),(0,-.07,.62),.072,.085,mat(cl),e,8); tube((0,-.07,.60),(0,-.05,2.2),.085,.13,mat(cl),e,8)
            on(e,lambda t,e=e,sx=sx,t0=t0:(lambda u:(setattr(e,'location',(x+sx*.085,y-.62*(1-u),.16*math.sin(pi*u))),setattr(e,'rotation_euler',(-.25*math.sin(pi*u),0,-sx*.39*u))))(ease((t-t0)/.34)))
    legs(0,2.02,.28,.66,'#4c5878','#54382a'); legs(-.78,2.94,-1,-1,'#6a5c4a','#2c2420'); legs(.78,2.94,-1,-.1,'#454a58','#6a4a34'); legs(-.78,2.02,1.0,1.35,'#3f4664','#3a2c26')
    lamp((-1.3,3.6,3.0),'#ffdca0',9,7,beam=.3,shadow=True); return lambda t:aim(s.camera,V((.42-.06*t,3.62-.10*t,1.16-.04*t)),V((-.02,2.02,.13)),31,.0)
def s05():   # a check with nothing filled in, and a name on it
    s=reset(DESK); box((4,3,.06),mat('#7a5030@wood'),None,(0,0,-.03)); B=(.0,.10); p=empty('ck',None,(B[0],B[1],.004),(0,0,.10)); box((1.12,.50,.004),mat('#d8e6d4'),p); K=mat('#5c7468'); K2=mat('#7c9488'); [box((a,b,.001),K,p,(x,y,.003)) for a,b,x,y in ((1.06,.006,0,.225),(1.06,.006,0,-.225),(.006,.45,-.53,0),(.006,.45,.53,0),(.62,.004,-.10,.055),(.90,.004,-.06,-.04),(.44,.004,.27,-.165))]; box((.22,.072,.001),mat('#f2f6ec'),p,(.39,.078,.003)); letters('PAY TO',.034,K,p,(-.455,.066,.004),(0,0,0)); letters('$',.05,K,p,(.255,.078,.004),(0,0,0)); letters('AMOUNT',.026,K2,p,(.44,-.058,.004),(0,0,0)); letters('SIGNED',.026,K2,p,(.0,-.150,.004),(0,0,0)); letters('0001',.030,K,p,(.45,.185,.004),(0,0,0))
    NS=150; sg=[(.075+.34*i/NS+.012*math.sin(i*.30),-.138+(.034-.018*i/NS)*math.sin(i*.30+1.2)*(1+.5*math.sin(i*.11))+.010*math.sin(i*.047),.0052) for i in range(NS+1)]; I=mat('#22346c'); S_=[tube(a,b,.0026,.0026,I,p,4) for a,b in zip(sg,sg[1:])]
    w=lambda t:max(0,min(1,(t-.55)/1.55)); [on(o,lambda t,o=o,i=i:setattr(o,'hide_render',w(t)*NS<i)) for i,o in enumerate(S_)]; H=lib('leavey'); R,fr=H.hand(None,(0,0,0),(0,0,0),SKN,'#8a5a4a',1.55); H.grip(fr,.62); pen=empty('pen'); tube((0,0,0),(0,0,.03),.002,.009,mat('#c8a850'),pen,7); tube((0,0,.03),(0,0,.27),.010,.011,mat('#26334c'),pen,8)
    def fn(t): u=w(t); i=min(NS,int(u*NS)); q=p.matrix_basis@V(sg[i]) ; lift=.05*(1-ease((t-.2)/.35))+.05*ease((t-2.15)/.4); q=q+V((0,0,lift)); pen.location=q; pen.rotation_euler=(.50,.52,0); R.location=q+V((.115,-.165,.055)); R.rotation_euler=(.10,-.35,.42)
    on(R,fn); on(pen,lambda t:None); [on(x,lambda t:None) for q in fr for x in q if x]; return lambda t:dn(s.camera,(.15+.01*t,-.66+.03*t,1.98-.07*t),(.15,-.09,0),40)
def trench(look,men=5,duck=None,seed=4):
    s=lib('palmieri').trench(look); M=[]
    for i,(sx,y) in enumerate(((1,2.9),(-1,4.2),(1,5.9),(-1,7.6),(1,9.6),(-1,11.6))[:men]):
        J=mar(i,(sx*.48,y,-1.24),-sx*pi/2+.12*math.sin(i*3)); q=empty('r'); lib('nadal').aimed(J,(.06,.40,.42),(.04,0,0)); M.append((J,sx))
        def fn(t,J=J,sx=sx,i=i): u=ease((t-duck-.02*i)/.16)*(1-.55*ease((t-duck-.9)/.8)) if duck is not None else 0; pose(J,body=(-.16-.45*u,0,0),legL=.45+.75*u,shinL=-.5-1.1*u,legR=.05+.5*u,shinR=-.25-1.2*u,head=(.10-.45*u+.02*math.sin(t*2+i),0,.10*math.sin(t*1.1+i*2))); J['root'].location=(sx*.48,y_[i],-1.24-.05-.34*u)
        y_=[2.9,4.2,5.9,7.6,9.6,11.6]; join(J,fn)
    return s,M
def s06():   # night, a light hanging over the line
    s,M=trench(TETN,6); F=ico(.55,mat('#fff8d8',2.6),None,(0,0,0),1); noshade(F); cz=lambda t:V((3.2-.5*t,58,23-1.1*t)); on(F,lambda t:setattr(F,'location',cz(t))); [tube((-.0,58.5,0),(0,58.5,.01),.01,.01,mat('#000000'))]
    for k in range(7): o=ico(.5+.16*k,mat('#aeb4c8',.55,.16,False),None,(3.2+.35*k,58.3,24+1.5*k),1,.2); noshade(o)
    lamp((2.4,16,9),'#f4f0c8',60,34,beam=.25,shadow=True)
    for i,(x,t0) in enumerate(((-9,.15),(13,.55),(-3,.95),(19,1.35),(-15,1.7))): flare((x,150,-2),t0,7,(0,0,1),14,i,.13); soft((x,149,0),t0+.05,10,7,5,seed=i,life=(1,2),size=(1,2.4),a=.25,cols=('#8a88a4','#74748f','#a09ab0','#666888'))
    lib('nadal').tracers([(-16,120,0)],(20,150,26),8,.5,.22,3,'#ff9a6a',1.0,5,.10); return lambda t:aim(s.camera,V((.05,-.2+.35*t,.42+.02*t)),V((.10,12,.55)),29,.0)
def khe(look=SANH,seed=3):
    s=reset(look); rd=random.Random(seed); pl=lambda x,y:max(abs(x)/150,abs(y)/330)
    def zf(x,y):
        r=pl(x,y); n_=noise.fractal(V((x/260,y/260,seed)),1,2,4); return -46*ease((r-1)/.5)+(60+190*ease((math.hypot(x,y)-620)/900))*max(0,n_+.55)*ease((r-1.7)/1.4)
    n=150; S_=3600; vs=[];fs=[]; q=[S_*(.25*u+.75*u**3) for u in [(-1+2*i/n)*.5 for i in range(n+1)]]
    q=[v*2 for v in q]; [vs.append((x+rd.uniform(-3,3),y+300+rd.uniform(-3,3),0)) for y in q for x in q]; vs=[(x,y,zf(x,y)) for x,y,_ in vs]
    for j in range(n):
        for i in range(n): a=j*(n+1)+i; fs+=[(a,a+1,a+n+2),(a,a+n+2,a+n+1)] if (i+j)%2 else [(a,a+1,a+n+1),(a+1,a+n+2,a+n+1)]
    R=[mat(c) for c in CLAYC]; G=[mat(c) for c in ('#5f8050','#6c8c58','#527348')]; obj('ground',vs,fs,R+G,lambda p:rd.randrange(3)+(3 if pl(p.center.x,p.center.y)+.08*noise.noise(p.center/40)>1.05 else 0))
    quads([((0,0,.6),(15,0,0),(0,255,0))],mat('#b8b2a8')); quads([((52,-60,.55),(24,0,0),(0,70,0)),((26,-60,.5),(14,0,0),(0,9,0))],mat('#aea69a')); quads([((0,-235+i*22,.8),(.9,0,0),(0,6,0)) for i in range(22)],mat('#e0dccc')); quads([((s_*26,0,.5),(3,0,0),(0,300,0)) for s_ in (-1,1)],mat('#8c5038'))
    b1=box((7,5,2.2),mat('#b89c78'),None,(0,0,1.0),taper=.72); b2=box((9,5.5,2.6),mat('#7c7a5a'),None,(0,0,1.3),taper=.6); b3=box((5,4,1.7),mat('#a88a68'),None,(0,0,.8),taper=.7); P=[]
    while len(P)<330:
        x,y=rd.uniform(-138,138),rd.uniform(-310,310)
        if abs(x)<34 or (20<x<82 and -138<y<18): continue
        P.append((rd.randrange(3),(x,y,0),(0,0,rd.choice((0,pi/2))+rd.uniform(-.2,.2)),rd.uniform(.7,1.3)))
    scatter(kit(b1,b2,b3),P,'bunkers'); Q=[]; Q2=[]
    for (ax,ay),(bx,by) in (((-142,-318),(-142,318)),((142,-318),(142,318)),((-142,318),(142,318)),((-142,-318),(142,-318))):
        a,b=V((ax,ay,0)),V((bx,by,0)); d=(b-a).normalized(); w=V((-d.y,d.x,0)); m=int((b-a).length/11)
        for i in range(m): o=3.0*(1 if i%2 else -1); c=a+d*(i+.5)*11+w*o; Q.append((tuple(c+V((0,0,.9))),tuple(d*5.8+w*(.6 if i%2 else -.6)),tuple(w*1.5))); Q2.append((tuple(c+w*2.6+V((0,0,1.2))),tuple(d*5.8),tuple(w*.9)))
    quads(Q,mat('#4c2c24')); quads(Q2,mat('#c89878')); [tube((x,y,0),(x,y,26),.35,.15,mat('#4a4440'),None,4) for x,y in ((-60,40),(-72,60),(88,90))]
    return s,zf
def s06b():   # the base, and the hills round it lighting up
    s,zf=khe(); rd=random.Random(5)
    for i,(x,y,h,w) in enumerate(((-90,120,120,16),(70,190,95,13),(-40,-120,80,11),(100,-10,70,10))): lib('stasney').burning((x,y,0),i,h,w,False)
    for i in range(26):
        a=i*2.4; r=rd.uniform(470,900); x,y=r*math.sin(a)*.85,220+r*math.cos(a)*1.0; z=zf(x,y); t0=.12+2.7*i/26+rd.uniform(-.05,.05); flare((x,y,z+4),t0,95,(0,0,1),14,i,.20); soft((x,y,z+14),t0+.05,11,44,46,seed=i,life=(1.2,2.4),size=(9,24),a=.42,cols=('#d8ccc0','#c4b4a8','#e4d8cc','#b0a098'))
    A=airlifter(); A.scale=(1.3,)*3; on(A,lambda t:(setattr(A,'location',(0,-150+52*t,70-9*t)),setattr(A,'rotation_euler',(-.10,.02*math.sin(t*2),0)))); k=lambda t:ease((t+.3)/3.6); return lambda t:aim(s.camera,V((-250+70*k(t),-470+40*t,205+60*k(t))),V((10,110,-10)),29,.0)
def s07():   # the first shell lands behind the bags
    h=at('s07',HIT1); s,M=trench(TREN,6,duck=h); P=lib('volock'); P.burst(3.6,8.5,h,1.25,.1,3); P.burst(-4.4,15,h+.85,1.1,.1,4); P.burst(3.9,22,h+1.5,1.2,.1,6); flare((3.3,8.3,.5),h-.03,2.6,(0,0,1),20,5,.10); motes(50,((-1,1),(1,8),(-.8,1.8)),4,(.003,.009))
    return lambda t:aim(s.camera,V((-.12,-.35+.22*t,.38))+shake(t,.012+jolt(t,(h,h+.85,h+1.5),.10,5),13),V((.18,12,.62)),29,.02)
def s08():   # single file under the trees
    s=woods(JUNG,3); [walk(mar(i,pack=False) if 0 else mar(i),lambda t,i=i:(.10*math.sin(i*2),5.0+2.5*i-1.05*t,.10,pi),i*1.9,.95,.40,lambda t,i=i:(.02,0,.35*math.sin(t*1.3+i*2))) for i in range(6)]; return lambda t:aim(s.camera,V((.35-.12*t,.1+.12*t,1.30)),V((-.05,8,1.28)),31,.0)
def s08b():   # from above: six men, one brown stream, green to the edge
    s=reset(TOPJ); lib('nadal').ground(120,lambda x,y:-.9*math.exp(-((y-2.5*math.sin(x*.12))/3.4)**4)+.2*noise.noise(V((x*.2,y*.2,1))),('#6c7c48','#78884f','#617040'),70,3,(0,0),.3); quads([((0,0,-.45),(70,0,0),(0,9,0))],mat('#8c8258')); sy=lambda x:2.5*math.sin(x*.12); rd=random.Random(4); P=[]
    while len(P)<210:
        x,y=rd.uniform(-24,24),rd.uniform(-34,34); d=abs(y-sy(x))
        if d<5.0 or (abs(x)<1.6 and d<8.5): continue
        P.append((x,y,0,rd.uniform(4,7)))
    jungle(P,4,under=0); B=Batch(); [leafy(B,(x,sy(x)+sx*rd.uniform(3.6,5.2),0),rd.uniform(1,2),rd) for x in [rd.uniform(-20,20) for _ in range(60)] for sx in (-1,1) if abs(x)>1.1]; B.done(name='bank')
    for i in range(6):
        J=mar(i); walk(J,lambda t,i=i:(.15*math.sin(i*2.2),5.6-2.35*i+1.0*t,-.75*math.exp(-((5.6-2.35*i+1.0*t)/3.2)**4),0),i*1.7,.85,.36)
        for k in range(2): o=obj('ring',[(q*math.cos(2*pi*a/18),q*math.sin(2*pi*a/18),0) for q in (1,.88) for a in range(18)],[(a,(a+1)%18,18+(a+1)%18,18+a) for a in range(18)],mat('#d4cca0',.8,.5)); noshade(o); on(o,lambda t,o=o,i=i,k=k:(lambda y,u:(setattr(o,'location',(.15*math.sin(i*2.2),y,-.43)),setattr(o,'scale',(.3+1.0*u,)*3),setattr(o,'hide_render',abs(y)>3.4)))(5.6-2.35*i+1.0*t,(t*.9+k*.5)%1))
    return lambda t:dn(s.camera,(.4*t-.3,-.3+.5*t,16.5+1.0*t),(.4*t-.3,-.3+.5*t,0),33)
def s09():   # heat
    s=woods(HEAT,6,trees=30); J=mar(0,(.05,2.75,.10),pi-.55,rifle=False); C=lib('kaczmarek').canteen(None,1.0); C.parent=J['foreR']; C.location=(0,.05,-.33); C.rotation_euler=(1.5,0,0); u=lambda t:ease((t+.1)/.45)
    def fn(t): pose(J,body=(.06*u(t),0,0),head=(.42*u(t),0,0)); reach(J,'R',V((.20,.30,.30)).lerp(V((.06,.235,.66)),u(t)),(1,.1,-.5)); reach(J,'L',(-.20,.20,.02))
    join(J,fn); motes(50,((-1.4,1.4),(1,5),(.6,2.6)),5,(.003,.008)); return lambda t:aim(s.camera,V((-.42+.1*t,.95+.08*t,1.42)),V((.04,2.8,1.42)),36,.0)
def s09b():   # rain
    s=woods(RAINY,5,trees=34); [walk(mar(i),lambda t,i=i:(.12*math.sin(i*2+1),3.9+2.1*i-.75*t,.06,pi),i*2.1,.75,.34,lambda t,i=i:(-.30,0,.1*math.sin(t+i))) for i in range(5)]; rain((0,6.4,2.6),(8,7,7),620,12,.10,'#e0ecf0',.0045,.5,3,.9); return lambda t:aim(s.camera,V((-.45+.1*t,.0,1.12)),V((.02,7,1.20)),31,.0)
def jboot(par,cl=UT2):   # black leather foot, green canvas leg
    e=empty('jb',par); K,C,S_=mat('#2b2826'),mat('#5c6444'),mat('#1c1a1a'); R=lambda y,w,z0,z1,t=1:[(-w,y,z0),(w,y,z0),(w*t,y,z1),(-w*t,y,z1)]; loft([R(-.145,.038,.0,.032),R(-.05,.040,.0,.030),R(.06,.052,.0,.030),R(.135,.044,.004,.032),R(.165,.02,.012,.032)],S_,None,e); loft([R(-.140,.036,.03,.115,.85),R(-.06,.042,.03,.125,.8),R(.01,.043,.03,.110,.65),R(.07,.050,.03,.080,.65),R(.13,.042,.03,.062,.7),R(.158,.018,.032,.046,.7)],K,None,e); tube((0,-.065,.105),(0,-.07,.27),.052,.060,C,e,9); [box((.062,.012,.010),mat('#23201f'),e,(0,-.008-.012*i,.125+.028*i),(-.5,0,.25*(-1)**i)) for i in range(5)]; tube((0,-.07,.255),(0,-.07,.33),.082,.080,mat(cl),e,9); tube((0,-.07,.32),(0,-.03,1.9),.080,.12,mat(cl),e,9); rd=random.Random(2); [ico(rd.uniform(.008,.018),mat(('#7a5a40','#8a6a4c')[i%2]),e,(rd.choice((-1,1))*rd.uniform(.03,.05),rd.uniform(-.12,.13),rd.uniform(.02,.09)),1,.3) for i in range(16)]; return e
def s09c():   # boots that never come off
    s=reset({**RAINY,'fogd':16,'wet':dict(amount=.34,size=1.1)}); z=lambda x,y:.035*noise.noise(V((x*2.2,y*2.2,2)))+.02*noise.noise(V((x*6,y*6,1))); lib('nadal').ground(20,z,('#7c5c42','#8a684c','#6e5038'),110,3,(0,6),.3); rd=random.Random(3); B=Batch(); [leafy(B,(rd.choice((-1,1))*rd.uniform(.75,3.2),rd.uniform(1.2,9),0),rd.uniform(.4,1.1),rd) for _ in range(60)]; B.done(name='plants'); v=.62; P=1.05
    def foot(e,sx,ph,y0):
        def fn(t):
            a=(t/P+ph)%1; c=math.floor(t/P+ph); st=v*P; b=y0-st*(c-ph); k=ease((a-.5)/.5); y=b-st*k; L=.13*math.sin(pi*max(0,min(1,(a-.5)/.5))); e.location=(sx*.115,y,-.015+L); e.rotation_euler=(.55*math.sin(pi*max(0,min(1,(a-.42)/.4))),0,pi+sx*.08)
        on(e,fn)
    for j,y0 in enumerate((2.35,4.0)): [foot(jboot(None),sx,ph+.13*j,y0) for sx,ph in ((1,.15),(-1,.65))]
    [lib('nadal').chunks((x,y,.03),t0,i,9,1.5,.018,('#a08468','#8a6c50','#b8a088')) for i,(x,y,t0) in enumerate(((-.115,1.9,.36),(.115,1.6,.88),(-.115,1.25,1.40)))]; rain((0,3.4,1.2),(3.4,4.2,3.4),300,9,.08,'#e0ecf0',.0022,.22,3,.9)
    for i in range(14):
        o=obj('ring',[(q*math.cos(2*pi*a/14),q*math.sin(2*pi*a/14),0) for q in (1,.86) for a in range(14)],[(a,(a+1)%14,14+(a+1)%14,14+a) for a in range(14)],mat('#d8e4e4',.8,.45)); noshade(o); x,y=rd.uniform(-.7,.7),rd.uniform(1.0,3.6); ph=rd.random(); on(o,lambda t,o=o,x=x,y=y,ph=ph:(lambda u:(setattr(o,'location',(x,y,.035)),setattr(o,'scale',(.01+.07*u,)*3)))((t*2.1+ph)%1))
    return lambda t:aim(s.camera,V((.36-.06*t,.42,.36)),V((-.0,2.0-.15*t,.20)),37,.0)
def s10():   # listening
    s=reset(DUSKG); rd=random.Random(4); B=Batch(); [leafy(B,(rd.uniform(-4,4),rd.uniform(-7,-2.6),-1.3),rd.uniform(1.4,2.5),rd,('#47703c','#557f46','#3b6034'),8) for _ in range(44)]; B.done(name='plants'); jungle([(x,y,-1.5,9) for x,y in ((-3,-7),(2.5,-8),(-.4,-11),(5,-6),(-6,-9))],3,under=0); b,h=rob('war'); b.rotation_euler=(-.05,0,0); g=lib('nadal').m16(None,False,(.16,.28,-.42),(.45,.10,.72)); leaves_near([((-.85,.85,-1.05),1.15),((.95,.80,-1.1),1.05)],6)
    q=lambda t:-.05+.50*ease((t-.35)/.45)-.85*ease((t-1.25)/.35); on(h,lambda t:setattr(h,'rotation_euler',(.02-.05*ease((t-1.25)/.3),.03*math.sin(t),q(t)))); [ (lambda o,x,y,ph:on(o,lambda t:setattr(o,'location',(x,y,.60-1.6*((t*1.1+ph)%1)))))(ico(.007,mat('#dcecea',.9),None,(0,0,0),1,scale=(1,1,2.2)),x,y,ph) for x,y,ph in ((-.19,.16,.1),(.15,.19,.55),(.02,.22,.8),(-.34,.4,.3),(.36,.35,.0))]
    return lambda t:aim(s.camera,V((.10-.05*t,1.78-.10*t,.46)),V((.0,0,.36)),35,.0)
def s11():   # the man ahead stops
    s=woods({**JUNG,'fogd':48,'sunp':2.5},8,trees=50); J=mar(2,(-.10,6.2,.10),0); y=lambda t:6.2+.9*min(t,.35)*1.0; u=lambda t:ease((t-.35)/.22)
    def fn(t): a=math.sin(t*6)*(1-u(t)); pose(J,legL=.28*a+.05,legR=-.28*a-.05,shinL=-.15,shinR=-.15,body=(-.14,0,0),head=(.10,0,.30*ease((t-.8)/.3)-.5*ease((t-1.35)/.25))); J['root'].location=(-.10,y(t),.10); ports(J); reach(J,'L',V((-.20,.30,.20)).lerp(V((-.42,.02,.74)),u(t)),(-1,-.1,-.5))
    join(J,fn); K=mar(3,(.55,3.9,.10),.1); kneel(K,.10,-.16); ports(K); leaves_near([((-1.3,1.7,.3),1.5),((1.45,2.0,.3),1.6)],4); falling(6,((-2,2),(3,9),(0,4)),3); return lambda t:aim(s.camera,V((.15,.1+.25*min(t,.5),1.45))+shake(t,.008,2),V((-.05,8,1.18)),31,.0)
def s12():   # the green wall opens up
    s=woods({**JUNG,'fogd':60},8,trees=54); 
    for i,(x,y,t0) in enumerate(((-.3,3.6,.12),(.45,5.6,.05),(-.5,7.4,.0))):
        J=mar(i+1,(x,y,.10),.1*(i-1)); 
        def fn(t,J=J,x=x,y=y,t0=t0,i=i): u=ease((t-t0)/.30); pose(J,body=(-.12-.35*u,0,0),legL=1.45*u,shinL=-1.45*u-.1,legR=-.05*u,shinR=-1.5*u,head=(.2*u,0,0)); J['root'].location=(x+(.35 if i%2 else -.35)*u,y,.10-.42*u); lib('nadal').aimed(J,(.10,.34-.02*(int(t*22)%2)*(t>.45),.42),(.02,0,0))
        join(J,fn)
    for i,(x,y,z) in enumerate(((-3.2,13,1.2),(2.6,14,1.0),(-.9,17,1.3),(4.2,12,1.5),(-4.6,16,1.1))): [flare((x,y,z),.06+.05*i+.17*k+.03*((i*k)%3),.62,(0,-1,0),10,i*9+k,.045) for k in range(5)]; lib('nadal').tracers([(x,y,z)],(x*.25+.3*i-.6,8.5,1.5+.25*i),4,.14,.15,i,'#b8ff9a',.5,1.6,.016,.05)
    falling(26,((-3,3),(3,11),(.3,3.6)),5); return lambda t:aim(s.camera,V((.10,.0,1.15))+shake(t,.05*(t>.05),13),V((.0,10,1.18)),30,.03)
def s12b():   # it lands beside him
    h=at('s12b',HIT2); s=woods({**JUNG,'fogd':45},8,trees=40,grass=900); J=mar(0,(-.50,3.35,.10),-.35); kneel(J,.10,-.22); lib('nadal').aimed(J,(.10,.34,.42),(.02,0,0)); k_=lambda t:max(0,t-h); zr=J['root'].location.z
    def fn(t): lib('nadal').aimed(J,(.10,.34-.018*(int(t*20)%2)*(.0<t<.9),.42),(.02,0,0)); J['head'].rotation_euler=(.10,0,-.95*ease((t-.95)/.22)); J['body'].rotation_euler=(-.22+.1*ease((t-1.1)/.3),.35*ease((t-1.25)/.4),0); J['root'].location=(-.50-1.1*ease(k_(t)/.35),3.35,zr+.0); J['root'].rotation_euler=(0,-.7*ease(k_(t)/.35),-.35)
    join(J,fn); G=lib('anderson-james').grenade(None,1.15); pts=((.12,1.9,5.6,1.9),(.58,.62,2.9,.14),(.88,.42,2.55,.13),(1.10,.34,2.42,.125)); Bn=lib('kaczmarek').bounce
    on(G,lambda t:(setattr(G,'location',Bn(t,pts) if t>.12 else V((1.9,5.6,1.9))),setattr(G,'rotation_euler',(1.5+9*min(t,1.12),.4,1.1+5*min(t,1.12))),setattr(G,'hide_render',t>h))); [on(o,lambda t,o=o:setattr(o,'hide_render',t>h)) for o in G.children]
    flare((.34,2.42,.16),h-.03,1.5,(0,0,1),26,4,.10); lib('nadal').chunks((.34,2.42,.2),h,3,60,7,.045,('#6c5a3c','#7f6a46','#58492f')); soft((.3,2.5,.25),h+.01,150,1.5,1.5,seed=4,life=(.5,1.2),size=(.03,.12),a=.26,cols=('#b8ac8c','#a8997a','#cabd9c','#94866a')); falling(20,((-2,2),(2,8),(.2,3)),5)
    return lambda t:aim(s.camera,V((.42,.55+.10*t,.50))+shake(t,.006+.20*math.exp(-5*k_(t))*(t>=h),14),V((-.02,3.0,.55)),30,.0)
def s12c():   # quiet: leaves coming down through the smoke
    s=reset({**AFTER,'fogd':16}); rd=random.Random(6); jungle([(5.2*math.cos(a)*rd.uniform(.9,1.9),5.2*math.sin(a)*rd.uniform(.9,1.9),-.5,rd.uniform(9,14)) for a in [i*.49 for i in range(13)]],7,under=0); B=Batch(); [leafy(B,(2.0*math.cos(a)*rd.uniform(.9,1.2),2.0*math.sin(a)*rd.uniform(.9,1.2),-.3),rd.uniform(1.3,2.0),rd) for a in [i*.7 for i in range(9)]]; B.done(name='plants'); motes(90,((-1.2,1.2),(-1.2,1.2),(.6,3.5)),4,(.002,.007)); falling(46,((-1.8,1.8),(-1.8,1.8),(.8,5.5)),4); return lambda t:dn(s.camera,(.05,0,.15),(.25+.1*t,.35,6),24,(math.sin(.25*t+.2),math.cos(.25*t+.2),0))
def s13():   # he goes on
    s=woods({**AFTER,'sun':(-.60,-.30,.50),'fogd':30},8,trees=44,trail=1.5,wide=1.2); J=mar(0,(.18,3.0,.10),.62); kneel(J,.10,-.16); w=lambda t:ease((t-.75)/.25)*(1-ease((t-1.5)/.25))
    def fn(t): lib('nadal').aimed(J,(.12,.34-.018*(int(t*18)%2)*(t<.6),.40-.10*w(t)),(.02-.25*w(t),0,.15*w(t))); J['head'].rotation_euler=(.08,0,.0+.95*w(t)); J['body'].rotation_euler=(-.16,0,.12*w(t)); reach(J,'L',V((-.10,.58,.42)).lerp(V((-.46,.40,.52)),w(t)),(-1,-.1,-.6)); 
    join(J,fn); [flare((.18-math.sin(.62)*1.05,3.0+math.cos(.62)*1.05,1.03),.05+.17*i,.20,(-.58,.81,0),8,i,.045) for i in range(3)]; K=mar(3,(1.5,5.6,.10),.2); kneel(K,.10,-.2); lib('nadal').aimed(K); K2=mar(4,(-1.3,7.2,.10),-.1); kneel(K2,.10,-.2); lib('nadal').aimed(K2)
    soft((1.6,3.9,.3),-1.2,14,2.0,1.2,seed=7,life=(2.5,4),size=(.2,.5),a=.12,cols=('#d8d4bc','#c8c4a8','#e4e0cc','#b8b498')); falling(14,((-2,2),(2,6),(.2,3)),6); return lambda t:aim(s.camera,V((-1.35+.10*t,1.15+.10*t,1.18)),V((.06,3.2,.90)),33,.0)
def s14():   # down the sleeve
    s=reset({**AFTER,'fogd':9,'ao':.2,'sun':(-.50,-.62,.50)}); rd=random.Random(4); B=Batch(); [leafy(B,(rd.uniform(-2.2,2.2),rd.uniform(1.4,3.6),-.2),rd.uniform(1.4,2.6),rd,JG,8) for _ in range(36)]; B.done(name='plants'); S=mat(UT2); V_=mat(FL); SKm=mat(SKN); loft([[(-.24+.30*math.cos(a)*w,.10+.19*math.sin(a)*w,z) for a in [2*pi*(i+.5)/12 for i in range(12)]] for z,w in ((.70,.92),(1.05,1.0),(1.35,1.02),(1.50,.86),(1.57,.5))],V_,None,None); [box((.028,.016,.055),mat('#59613f'),None,(-.02-.13*i,-.10,1.30-.14*(i%2)),(.1,0,.2)) for i in range(3)]; loft([[(-.24+.305*math.cos(a),.10+.195*math.sin(a),z) for a in [2*pi*(i+.5)/12 for i in range(12)]] for z in (.80,.86)],mat('#6c7048'),None,None)
    A=[V((.115,.06,1.50)),V((.150,.04,1.36)),V((.165,.02,1.235))]; loft([[(p.x+r*math.cos(a),p.y+r*math.sin(a),p.z) for a in [2*pi*(i+.5)/11 for i in range(11)]] for p,r in zip([A[0]+V((-.03,.02,.07))]+A,(.05,.088,.084,.080))],S,None,None); loft([[(.165+r*math.cos(a),.02+r*math.sin(a),z) for a in [2*pi*(i+.5)/11 for i in range(11)]] for z,r in ((1.262,.086),(1.205,.087))],mat('#727a55'),None,None)
    F=[(V((.165,.02,1.24)),.056),(V((.168,.005,1.14)),.057),(V((.165,-.03,1.02)),.050),(V((.158,-.065,.90)),.038),(V((.155,-.08,.855)),.037)]; loft([[(p.x+r*math.cos(a),p.y+r*math.sin(a),p.z) for a in [2*pi*(i+.5)/10 for i in range(10)]] for p,r in F],SKm,None,None); H=lib('leavey'); R,fr=H.hand(None,(.153,-.095,.80),(-pi/2-.25,0,0),SKN,SKN,1.05); H.grip(fr,.28); [setattr(o,'hide_render',True) for o in R.children if o.name.startswith('sleeve') or o.name.startswith('tube')]; [on(x,lambda t:None) for q in fr for x in q if x]
    BL=mat('#8c1f22'); BL2=mat('#6c1a1e'); q=lambda a,z,r,cx,cy:(cx+r*math.sin(a),cy-r*math.cos(a),z)
    for m,da,dz,w,h_,rr in ((BL2,.0,1.375,.24,.026,.0875),(BL,.03,1.345,.17,.025,.0885),(BL2,-.06,1.318,.12,.016,.0885)): n=12; P=[(w*math.cos(2*pi*i/n)*(1+.18*math.sin(i*2.3)),h_*math.sin(2*pi*i/n)*(1+.2*math.cos(i*3.1))) for i in range(n)]; obj('stain',[q(da,dz,rr,.149,.04)]+[q(da+a,dz+b,rr,.149,.04) for a,b in P],[(0,i+1,(i+1)%n+1) for i in range(n)],m)
    TR=[]; N_=60
    for i in range(N_+1): z=1.335-(1.335-.845)*i/N_; c=V((.149,.04,0)).lerp(V((.165,.02,0)),min(1,(1.335-z)/.12)) if z>1.215 else None; r=.0895 if z>1.205 else None
    for i in range(N_+1):
        z=1.325-(1.325-.845)*i/N_; a=.05+.16*math.sin(i*.16)+.05*math.sin(i*.5)
        if z>1.203: c=V((.149,.04,0)).lerp(V((.165,.02,0)),max(0,min(1,(1.325-z)/.10))); r=.0892
        else:
            for (p0,r0),(p1,r1) in zip(F,F[1:]):
                if p1.z<=z<=p0.z: k=(p0.z-z)/(p0.z-p1.z); c=p0.lerp(p1,k); r=r0+(r1-r0)*k+.0015; break
        TR.append(V(q(a,z,r,c.x,c.y)))
    S_=[tube(a,b,.0033+.0008*math.sin(i*.7),.0033,BL,None,5) for i,(a,b) in enumerate(zip(TR,TR[1:]))]; w=lambda t:ease((t-.30)/2.0); [on(o,lambda t,o=o,i=i:setattr(o,'hide_render',w(t)*N_<i)) for i,o in enumerate(S_)]; d=ico(.0068,BL,None,TR[0],1,scale=(1,1,1.3)); on(d,lambda t:setattr(d,'location',TR[min(N_,int(w(t)*N_))]))
    k=lambda t:ease((t-.35)/2.1); return lambda t:aim(s.camera,V((.52,-.92,1.44-.30*k(t))),V((.10,.0,1.305-.34*k(t))),41,.0)
def s15():   # the film on the light box
    s=reset(COLD); box((6,.2,5),mat('#7d929c'),None,(0,2.6,1.5)); box((1.62,.10,2.02),mat('#d5dcdc'),None,(0,2.44,1.50)); gq=lambda Q,c,e=1.0:noshade(quads(Q,mat(c,e,1,False))); gq([((0,2.38,1.50),(.74,0,0),(0,0,.94))],'#1d3a54'); B=Batch(); y=2.36; cb='#ffffff'; c2='#a8d4ea'; c3='#4a7c9c'
    def poly(pts,c,yy=y): B.add([(a,yy,b) for a,b in pts],[tuple(range(len(pts)))],c)
    def strip_(pts,ws,c,yy=y):
        L_=[];R_=[]
        for i,(a,b) in enumerate(pts): p,n_=pts[max(0,i-1)],pts[min(len(pts)-1,i+1)]; n=V((-(n_[1]-p[1]),n_[0]-p[0])).normalized()*ws[i]/2; L_.append((a+n.x,b+n.y)); R_.append((a-n.x,b-n.y))
        for i in range(len(pts)-1): poly([L_[i],L_[i+1],R_[i+1],R_[i]],c,yy)
    strip_([(.10,2.44),(.12,2.0),(.10,1.5),(.02,1.0),(-.03,.56)],(.66,.58,.50,.44,.40),'#2c5674',y+.008)   # the arm itself, a pale shadow
    [strip_([(-.74,2.16-i*.20),(-.56,2.17-i*.20),(-.40,2.06-i*.20),(-.33,1.86-i*.20)],(.05,.055,.055,.05),c3,y-.001*i) for i in range(6)]; strip_([(-.74,2.36),(-.40,2.40),(-.02,2.34)],(.07,.06,.07),c2,y-.008); poly([(-.10,2.36),(.02,2.30),(-.02,2.08),(-.14,2.02),(-.28,2.16)],c2,y-.009)
    n=14; poly([(.12+.105*math.cos(2*pi*i/n),2.20+.105*math.sin(2*pi*i/n)) for i in range(n)],cb,y-.012); strip_([(.15,2.20),(.15,2.02),(.125,1.80),(.105,1.50),(.075,1.15),(.05,.92),(.04,.80)],(.19,.135,.098,.088,.094,.13,.21),cb,y-.013); strip_([(.118,1.82),(.10,1.5),(.07,1.16)],(.030,.028,.030),c2,y-.016); strip_([(.09,.77),(.07,.56)],(.11,.085),cb,y-.014); strip_([(-.03,.75),(-.055,.56)],(.08,.075),cb,y-.014); B.done(name='xray').visible_shadow=False
    Np=[(.00+.030*math.sin(u*5)+.20*ease((u-.25)/.35),2.10-1.45*u) for u in [i/30 for i in range(31)]]; NV=[gq([((( a[0]+b[0])/2,y-.022,(a[1]+b[1])/2),((a[0]-b[0])/2*1.1,0,(a[1]-b[1])/2*1.1),(.0085,0,.001))],'#ffd060',1.15) for a,b in zip(Np,Np[1:])]; t1=at('s15',45.0); [on(o,lambda t,o=o,i=i:setattr(o,'hide_render',t<t1+.018*i)) for i,o in enumerate(NV)]
    sh=[(-.050,.014),(-.012,.046),(.030,.030),(.052,-.012),(.014,-.040),(-.034,-.030)]; M=noshade(obj('metal',[(a*1.15+.178,y-.026,b*1.15+1.52) for a,b in sh],[tuple(range(6))],mat('#fff6e0',1.5,1,False))); t2=at('s15',43.55); rg=noshade(obj('ring',[(q*math.cos(2*pi*k/24),0,q*math.sin(2*pi*k/24)) for q in (.135,.120) for k in range(24)],[(k,(k+1)%24,24+(k+1)%24,24+k) for k in range(24)],mat('#ffc94a',1.2,1,False),None,None,(.178,y-.03,1.52))); on(rg,lambda t:setattr(rg,'scale',(max(.0001,(1+.6*(1-ease((t-t2)/.2)))*(t>t2)),)*3))
    motes(24,((-.8,.8),(.8,2.2),(.7,2.4)),3,(.001,.003)); k=lambda t:ease((t-.2)/2.7); return lambda t:aim(s.camera,V((.0,-.75,1.40)).lerp(V((.10,.35,1.42)),k(t)),V((.0,2.4,1.28)).lerp(V((.12,2.4,1.36)),k(t)),34,.0)
def s16():   # a field dressing
    s=woods({**AFTER,'fogd':34,'sun':(-.45,-.55,.55)},9,trees=40,trail=1.5,wide=1.0); A=mar(0,(-.28,3.2,.10),pi+.55,rifle=False); P=lib('palmieri'); P.sitting(A,-.28,3.2,pi+.35,-.10); A['root'].location.z-=.26; C=mar(3,(-.98,2.72,.10),-1.15,rifle=False); kneel(C,.10,-.30); b=[tube((0,0,-.07),(0,0,-.23),.082,.078,mat('#f4efe2'),A['armR'],9),tube((0,0,-.12),(0,0,-.19),.088,.086,mat('#fffaf0'),A['armR'],9)]
    join(A,lambda t:(pose(A,head=(.34,0,-.50+.1*math.sin(t*2))),reach(A,'R',(.42,.22,.06),(1,-.2,-.3)),reach(A,'L',(-.14,.36,.04)))); bpy.context.view_layer.update(); w=lambda t:t*7.5
    def fn(t): m=C['body'].matrix_world.inverted()@(A['armR'].matrix_world@V((0,0,-.15))); reach(C,'R',m+V((.07*math.cos(w(t)),-.03,.07*math.sin(w(t)))),(1,-.3,-.6),.30); reach(C,'L',m+V((-.06*math.cos(w(t)),-.03,-.06*math.sin(w(t)))),(-1,-.3,-.6),.30); C['head'].rotation_euler=(-.35,0,.05)
    join(C,fn); [on(o,lambda t,o=o,i=i:setattr(o,'scale',(1,1,max(.05,ease((t-.25*i+.35)/.6))))) for i,o in enumerate(b)]; q=box((.24,.16,.14),mat('#5c6444'),None,(-.35,2.35,.22),(0,0,.3)); K=mar(4,(1.4,5.8,.10),-.4); kneel(K,.10,-.15); lib('nadal').aimed(K); return lambda t:aim(s.camera,V((-.05+.10*t,.70+.1*t,1.02)),V((-.50,3.0,.72)),33,.0)
def s16b():   # up and out
    s=woods({**JUNG,'fogd':140,'sky_top':'#6fa4d8','sun':(-.45,-.40,.62)},5,trees=0,trail=4.6,grass=1100,wide=1.5); jungle([(sx*(9.5+(i*5)%7),12+4.5*i,.2,8+(i*3)%4) for i in range(8) for sx in (-1,1)]+[(-9+3.2*i,46+(i*3)%7,.2,9+(i*4)%5) for i in range(7)],5); H=h34(); on(H,lambda t:(setattr(H,'location',(.3+1.2*t,21+3.0*t,2.2+5.2*t+1.5*t*t)),setattr(H,'rotation_euler',(-.10-.06*t,.06,-1.15-.2*t)))); soft((-2.2,12,.3),-1.4,34,2.4,3.2,seed=5,life=(1.8,3),size=(.3,.9),a=.34,cols=('#b47cc0','#c894d0','#a068b0','#d4a8d8')); M=mar(2,(-1.5,8.2,.25),-.1); reach(M,'L',(-.10,.14,.84),(-1,-.1,-.3)); ports_=0; K=mar(4,(1.9,9.6,.25),.3); kneel(K,.25,-.2); return lambda t:aim(s.camera,V((-.3,.0,1.35)),V((.3+.4*t,16,3.6+2.4*t)),27,.0)
def s16c():   # clean sheets
    V2=lib('volock'); s=V2.hospital(WARDL); [noshade(o) for o in bpy.data.objects if o.type=='MESH' and o.name.startswith('box') and o.location.x<-3.3 and o.dimensions.z>.8]; b,h=rob('ward',arms=(-1,)); b.location=(1.62,3.22,.72); b.rotation_euler=(.50,0,pi/2+.30 if 0 else pi-.25); W=mat('#f4f0e4'); loft([[(x*w,y,z) for x,z in ((-1,-.16),(1,-.16),(1.08,0),(1,.16),(-1,.16),(-1.08,0))] for w,y in ((.44,-.34),(.50,-.24),(.44,-.14))],mat('#f4f2ea'),None,b,loc=(0,-.02,.42)); loft([ring_z(-.80,.50,.28),ring_z(-.62,.50,.29),ring_z(-.42,.47,.26)],mat('#8fa4b0'),None,b)
    tube((.36,.02,.12),(.46,.10,-.26),.120,.108,W,b,9); tube((.46,.10,-.24),(.05,.34,-.20),.100,.082,W,b,9); obj('sling',[(.50,.20,-.30),(.02,.40,-.28),(.02,.36,-.08),(-.20,.19,.20),(-.14,.17,.22),(.38,.22,-.06)],[(0,1,2,5),(2,3,4,5)],W,None,b); on(h,lambda t:setattr(h,'rotation_euler',(-.22,0,.45-.30*ease((t-.1)/.8)))); motes(30,((0,2.6),(1,3),(.8,2.2)),3,(.002,.005)); return lambda t:aim(s.camera,V((.82+.06*t,1.20+.06*t,1.62)),V((1.58,3.25,.99)),42,.0)
def s17():   # thirty squares
    s=reset({**WARDL,'sun':(-.55,-.50,.55)}); box((5,.1,5),mat('#d4dcd2'),None,(0,1.05,1.5)); p=empty('cal',None,(0,.985,1.58)); box((1.10,.012,1.22),mat('#f6f0e0'),p); box((1.10,.016,.20),mat('#5c7c8c'),p,(0,-.002,.51)); [tube((x,-.01,.60),(x,-.01,.66),.008,.008,mat('#8a8c90'),p,5) for x in [-.45+.1*i for i in range(10)]]; letters('DAYS',.13,mat('#f6f0e0'),p,(0,-.013,.51)); g=mat('#a8a898'); cx=lambda i:-.4575+.1525*(i%7); cz=lambda i:.325-.178*(i//7); [box((1.07,.004,.005),g,p,(0,-.009,.414-.178*i)) for i in range(6)]; [box((.005,.004,.89),g,p,(-.534+.1525*i,-.009,-.031)) for i in range(8)]
    for i in range(30):
        letters(str(i+1),.058,mat('#4a4c50'),p,(cx(i)-.035,-.010,cz(i)+.045)); t0=.02+.96*(i/29)
        for a in (.80,-.80): o=box((.150,.005,.016),mat('#b8342c'),p,(cx(i),-.014-.001*(a>0),cz(i)-.010),(0,a,0)); on(o,lambda t,o=o,t0=t0:setattr(o,'hide_render',t<t0))
    sh=box((3.2,.02,.9),mat('#000000')); bpy.data.objects.remove(sh); return lambda t:aim(s.camera,V((-.16+.10*t,-1.15+.10*t,1.52)),V((.0,1.0,1.46)),33,.0)
def s17b():   # back down the same red road
    s=lib('palmieri').track(BACK,1100,3); J=mar(0); walk(J,lambda t:(.15,5.0+1.15*t,.05,0),0,.95,.42); box((.34,.20,.44),mat('#5c6444'),J['body'],(0,-.27,.24)); tube((-.19,-.28,.50),(.19,-.28,.50),.075,.075,mat('#6c7450'),J['body'],7); ridge(300,62,'#7c8c84',5,1300,120,0,-6); return lambda t:aim(s.camera,V((-.42,.9+.18*t,1.22+.10*t)),V((.10,11,1.28)),31,.0)
def s18():   # a lit hall, and nobody turning round
    s=reset(CITYN); lib('nadal').ground(50,lambda x,y:0,('#4a4f5c','#555a68'),30,3,(0,12),.3); D=mat('#3c4664'); W=mat('#ffdca4',1.05); box((26,.3,1.3),D,None,(0,15,5.0)); noshade(box((26,.1,4.2),W,None,(0,15.2,2.3))); [box((.16,.3,4.4),D,None,(-9+2.25*i,14.9,2.2)) for i in range(9)]; box((26,.3,.12),D,None,(0,14.9,2.6)); box((26,4.5,.3),mat('#56618a'),None,(0,13,4.6)); letters('ARRIVALS',.62,mat('#fff0c8',1.2),None,(0,14.7,5.05)); lamp((0,13.0,3.2),'#ffd49a',18,16,beam=.3,shadow=False); lamp((-.9,3.4,3.0),'#ffe2b4',10,7.5,beam=0,shadow=False)
    J=fig('#4f5a3c','#4f5a3c',SKN,HR,None,'#4f5a3c',h=1.78); loft([ring_z(-.20,.218,.168),ring_z(.02,.205,.155)],mat('#4f5a3c'),None,J['body']); helmet(J['head'],'overseas',.055,.98,'#4f5a3c'); march(J,lambda t:(.05,8.4-1.05*t,0,pi),.9,0,.40,head=lambda t:(-.14,0,.25*math.sin(t*1.6+.5))); tube((.34,.02,-.24),(.36,.05,-.92) ,.15,.145,mat('#56603f'),J['body'],9) if 0 else None; bg=tube((0,0,-.02),(0,0,-.66),.14,.15,mat('#5c6646'),J['foreL'],9); bg.location=(-.10,0,-.30); pose(J,armL=.05,armR=.1)
    G=lib('patton').guest
    for i,(x,y,r,v) in enumerate(((-1.35,6.2,.5,0),(1.35,7.0,-.5,0),(-2.3,8.6,.9,.5),(2.2,9.4,-.8,.5),(-1.5,10.6,.2,0),(1.5,11.2,-.2,.0))): q=G(i,(x,y,0),r,1.70+.04*(i%3),i%3==1); q=q if not isinstance(q,dict) else q['root']; on(q,lambda t,q=q,x=x,y=y,r=r,v=v:(setattr(q,'location',(x+(.35*t*v)*(1 if x>0 else -1),y,0)),setattr(q,'rotation_euler',(0,0,r+(.5*ease((t-.5)/.9))*(1 if x<0 else -1)))))
    return lambda t:aim(s.camera,V((.25-.05*t,.6,1.32)),V((.0,9,1.38)),33,.0)
def s18b():   # the curb
    s=reset(CITYN); lib('nadal').ground(50,lambda x,y:-.16 if y>3.9 else 0,('#4a4f5c','#555a68'),100,3,(0,12),.2); box((30,.34,.20),mat('#9a9ca8'),None,(0,3.85,-.06)); J=fig('#4f5a3c','#4f5a3c',SKN,HR,None,'#4f5a3c',h=1.78); loft([ring_z(-.20,.218,.168),ring_z(.02,.205,.155)],mat('#4f5a3c'),None,J['body']); helmet(J['head'],'overseas',.055,.98,'#4f5a3c'); pose(J,legL=1.95,legR=1.85,shinL=-1.75,shinR=-1.65,body=(-.34,0,0),head=(-.20,0,0)); J['root'].location=(-.22,3.74,.14-.93); reach(J,'R',(.18,.42,.16)); reach(J,'L',(-.18,.42,.16))
    tube((.42,3.55,.0),(.44,3.55,.82),.17,.165,mat('#5c6646'),None,10); tube((.44,3.55,.82),(.44,3.55,.92),.165,.05,mat('#515a3c'),None,10); c=lib('anderson-james').sedan((0,0,0),-pi/2,'#8c4a44'); [noshade(ico(.11,mat('#fff2c8',2.4),c,(x,2.44,.66),1)) for x in (-.6,.6)]; [noshade(box((.3,.05,.12),mat('#ff5a40',1.6),c,(x,-2.45,.68))) for x in (-.6,.6)]; on(c,lambda t:setattr(c,'location',(-7.5+9.5*t,6.9,-.14))); [box((3.6,.3,5.5),mat(q),None,(-7+4.2*i,17,2.6)) for i,q in enumerate(('#4a5680','#545f88','#424e78','#5a6490','#4a5680'))]; [noshade(box((.55,.06,.8),mat('#ffd48c',1.0),None,(-7.8+1.4*i,16.8,2.2+1.5*((i*5)%3-.3)))) for i in range(11) if i%3]
    tube((2.3,4.6-.9,0),(2.3,3.7,4.6),.06,.05,mat('#2c3450'),None,6); ico(.17,mat('#fff0c8',1.8),None,(2.0,3.8,4.6),1); lamp((1.9,3.8,4.5),'#ffe0a8',13,10,((-.25,0,-1),52),beam=.5); return lambda t:aim(s.camera,V((-1.05+.10*t,.75,1.22)),V((.02,4.6,.52)),30,.0)
def s19():   # an office
    s=reset(OFF); box((7,9,.1),mat('#8a7a68'),None,(0,3,-.05)); W=mat('#d4ccb4'); box((7,.1,1.0),W,None,(0,6.2,.5)); box((7,.1,2.4),W,None,(0,6.2,3.5)); [box((.9,.1,3.2),W,None,(x,6.2,1.6)) for x in (-3.0,2.9)]; [box((.07,.12,1.4),mat('#efe8d8'),None,(x,6.15,1.65)) for x in (-1.3,.4,2.1)]; [box((1.3+.5*(i%3),.2,2+1.3*((i*3)%4)),mat(('#a8b4c8','#98a4bc','#b4bccc')[i%3]),None,(-9+2.6*i,24,0)) for i in range(8)]; box((7,.1,.06),mat('#efe8d8'),None,(0,6.14,1.02)); box((.1,9,3.2),W,None,(3.2,3,1.6))
    box((1.9,.85,.06),mat('#8a6238@wood'),None,(.0,3.55,.76)); box((1.8,.05,.66),mat('#7a5430@wood'),None,(.0,3.2,.42)); lib('durante').typewriter((.52,3.5,.79),pi-.25 if 0 else pi+.25); lib('fike').deskphone(None,(-.66,3.5,.79),pi,1.2); [box((.30,.22,.02),mat(('#e8dcc0','#d8c8a0','#c8b890')[i%3]),None,(-.18,3.42,.80+.021*i),(0,0,.07*math.sin(i*3))) for i in range(5)]
    J=fig('#e8e4d8','#4a4c5c',SKN,HR,None,'#e8e4d8',loc=(0,4.3,0),rot=pi,h=1.78); box((.045,.02,.34),mat('#7c3c38'),J['body'],(0,.150,.30),(-.05,0,0)); seat(J,.10,-.10); J['root'].location=(0,4.32,J['root'].location.z); join(J,lambda t:(reach(J,'L',(-.30+.05*math.sin(t*5),.46,.10)),reach(J,'R',(.12,.44,.10)),setattr(J['head'],'rotation_euler',(-.30+.28*ease((t-.7)/.4),0,-.15)))); motes(26,((-2,2),(2,5),(.9,2.4)),3,(.002,.006)); return lambda t:aim(s.camera,V((-.75+.12*t,.95+.1*t,1.52)),V((.02,4.2,1.10)),36,.0)
def shop(look=WOODW):
    s=reset(look); box((8,9,.1),mat('#8c7860'),None,(0,3,-.05)); W=mat('#a88660@wood'); box((8,.1,1.15),W,None,(.0,6.0,.55)); box((8,.1,.9),W,None,(0,6.0,2.9)); [box((1.6,.1,3.3),W,None,(x,6.0,1.6)) for x in (-3.1,2.5)]; [box((.06,.12,1.35),mat('#efe4cc'),None,(x,5.97,1.8)) for x in (-2.3,-.3,1.7)]; box((4,.12,.06),mat('#efe4cc'),None,(-.3,5.97,1.8)); [tree((x,16,-.4),6,i+2,('#7f9a54','#8fa85e','#6f8a4a')) for i,x in enumerate((-6,-2,3))]; box((60,50,.1),mat('#9aac68'),None,(0,32,-.5)); [box((.1,9,3.3),W,None,(sx*3.9,3,1.6)) for sx in (1,)]
    box((2.6,.80,.09),mat('#b88c58@wood'),None,(0,3.1,.88)); [box((.11,.11,.84),mat('#8a6440'),None,(x,3.1+y,.42)) for x in (-1.15,1.15) for y in (-.3,.3)]; [box((.03,.03,.34),mat('#c8a468'),None,(2.0+.14*i,5.90,2.5+.02*(i%2))) for i in range(5)]; [box((.10,.02,.16),mat('#8a9098'),None,(2.0+.14*i,5.90,2.26)) for i in range(5)]; lib('durante') ; return s
def s19b():   # shavings
    s=shop(); brd=box((1.7,.26,.06),mat('#d8ac70@wood'),None,(.0,2.98,.955)); J=fig('#7c8c64','#4f5a74',SKN,'#8c8880',None,None,loc=(-.05,3.86,0),rot=pi,h=1.78); loft([ring_z(-.10,.215,.165),ring_z(.06,.215,.16),ring_z(.30,.225,.155)],mat('#7c8c64'),None,J['body']); pl=empty('pl'); box((.34,.085,.05),mat('#7a4e2c'),pl,(0,0,.028)); box((.05,.07,.10),mat('#9aa0a8'),pl,(.02,0,.085),(0,.5,0)); ico(.032,mat('#5c3a22'),pl,(-.13,0,.085),1); box((.03,.05,.09),mat('#5c3a22'),pl,(.14,0,.09),(0,.2,0)); x=lambda t:.10+.42*math.cos(t*4.6)
    def fn(t): X=x(t); pl.location=(X,2.98,.987); pose(J,body=(-.48,.10*math.cos(t*4.6),0),head=(-.05,0,0)); J['body'].matrix_world if 0 else None; M=Matrix.LocRotScale(V((-.05,3.86,0)),Euler((0,0,pi)),V((1,1,1))*(1.78/1.75))@Matrix.LocRotScale(V((0,0,.95)),J['body'].rotation_euler,None); I=M.inverted(); reach(J,'R',I@V((X-.13,3.0,1.10)),(1,-.2,-.1)); reach(J,'L',I@V((X+.14,3.0,1.11)),(-1,-.2,-.1))
    join(J,fn); on(pl,lambda t:None); rd=random.Random(2)
    for i in range(20): o=loft([[(r*math.cos(a),yy,r*math.sin(a)) for yy in (-.02,.02)]+[(r*.9*math.cos(a),yy,r*.9*math.sin(a)) for yy in (.02,-.02)] for a,r in [(k*.9,.030-.0025*k) for k in range(8)]],mat(('#f0d09a','#e4bc80')[i%2]),None,None,'curl',(rd.uniform(-.9,.9),rd.uniform(2.72,3.3),.955+.03*(rd.random()))); o.rotation_euler=(rd.uniform(-.4,.4),0,rd.uniform(0,6))
    motes(70,((-1.6,1.6),(1.6,5),(.9,2.6)),3,(.002,.006)); return lambda t:aim(s.camera,V((-.85+.10*t,.95+.08*t,1.55)),V((.02,3.5,1.10)),32,.0)
def s20():   # the window, at night
    s=reset(NIGHTR); box((8,9,.1),mat('#6a5040@wood'),None,(0,2,-.05)); W=mat('#a8a4a8'); [box((3.0,.1,3),W,None,(x,5,1.5)) for x in (-2.95,2.75)]; box((3,.1,.7),W,None,(0,5,.35)); box((3,.1,.6),W,None,(0,5,2.7)); F=mat('#d8d4d0'); [box((.07,.12,1.72),F,None,(x,4.98,1.55)) for x in (-1.42,-.1,1.22)]; [box((2.8,.14,.07),F,None,(-.1,4.97,z)) for z in (.70,1.55,2.40)]; noshade(box((8.2,9.2,.1),mat('#8c8890'),None,(0,2,3.05))); [box((.1,9,3),W,None,(sx*3.6,2,1.5)) for sx in (1,-1)]; box((60,60,.1),mat('#3c4a5c'),None,(0,38,-.8)); ridge(300,40,'#34426c',4,1200,120,0,-10); [tree((x,16+abs(x),-.8),6,i+3,('#3a5260','#42596a','#324858')) for i,x in enumerate((-7,-3.4,4.2,8))]; quads([((.4,24,-.72),(1.2,0,0),(0,20,0))],mat('#5c6884')); tube((-1.6,19,-.8),(-1.6,19,3.2),.05,.05,mat('#2c3650'),None,5); ico(.16,mat('#ffe6b0',2.0),None,(-1.6,19,3.2),1)
    J=fig('#50688c','#4a4e60',SKN,'#e0dcd4',None,'#50688c',loc=(.52,4.15,0),rot=-.10,h=1.76); join(J,lambda t:(pose(J,head=(.02,0,-.35+.75*ease((t-.25)/.6)-1.0*ease((t-1.35)/.5)),body=(-.05,0,0)),reach(J,'R',(.30,.50,.36),(1,-.2,-.5)),reach(J,'L',(-.22,.08,-.08)))); cu=mat('#5c5878@cloth'); [box((.62,.05,2.3),cu,None,(x,4.84,1.55)) for x in (-1.72,1.56)]
    C=lib('patton').guest(1,(-1.05,2.55,0),-.35,1.62,False); seat(C,.06,-.02); hr=C['head']; ico(.155,mat('#39425e'),hr,(0,-.06,-.03),2,scale=(1,1,1.15)); box((.72,.70,.36),mat('#6c5468@cloth'),None,(-1.05,2.5,.22),(0,0,-.35)); q=empty('ch',None,(-1.05,2.5,0),(0,0,-.35)); box((.74,.14,.72),mat('#6c5468@cloth'),q,(0,-.34,.62)); [box((.14,.66,.24),mat('#604a5c@cloth'),q,(sx*.38,0,.52)) for sx in (1,-1)]
    tube((-2.25,3.5,.6),(-2.25,3.5,1.05),.03,.03,mat('#8a6a44'),None,6); box((.5,.5,.06),mat('#7a5a3c'),None,(-2.25,3.5,.58)); loft([ring_z(1.02,.20,.20,10),ring_z(1.30,.12,.12,10)],mat('#ffd48c',1.25),None,None,loc=(-2.25,3.5,0)); lamp((-2.1,3.3,1.25),'#ffc880',5.5,5.5,beam=.3,shadow=False); on(hr,lambda t:setattr(hr,'rotation_euler',(.0,0,-.15-.30*ease((t-1.55)/.5)))); return lambda t:aim(s.camera,V((-.55+.10*t,-1.05+.16*t,1.56)),V((-.28,4.4,1.14)),31,.0)
def s21():   # she writes; the shed light is on
    s=reset(EVEN); box((8,9,.1),mat('#6a5040@wood'),None,(0,2,-.05)); W=mat('#b8a898'); [box((2.9,.1,3.2),W,None,(x,4.2,1.6)) for x in (-2.75,2.85)]; box((3,.1,.9),W,None,(0,4.2,.45)); box((3,.1,.5),W,None,(0,4.2,2.95)); F=mat('#e4dcd0'); [box((.07,.12,1.9),F,None,(x,4.18,1.80)) for x in (-1.28,.05,1.38)]; [box((2.8,.14,.07),F,None,(.05,4.17,z)) for z in (.90,1.85,2.70)]; box((90,80,.1),mat('#566858'),None,(0,48,-.35)); ridge(300,36,'#54588c',4,1200,120,0,-10); [tree((x,24,-.3),8,i+3,('#4a6058','#54695e','#40564e')) for i,x in enumerate((-9,7.5,11))]
    e=empty('shed',None,(.55,12.5,-.3)); SD=mat('#7c6a5c'); [box((1.3,3,2.7),SD,e,(x,0,1.35)) for x in (-2.05,2.05)]; box((3,3,.75),SD,e,(0,0,.38)); box((3,3,.5),SD,e,(0,0,2.45)); loft([[(-3.0,-1.9,2.65),(3.0,-1.9,2.65),(0,-1.9,4.0)],[(-3.0,1.9,2.65),(3.0,1.9,2.65),(0,1.9,4.0)]],mat('#4c4858'),None,e); noshade(box((2.9,.06,1.6),mat('#ffcf88',1.15),e,(0,1.2,1.5))); [box((.07,.08,1.5),mat('#54483e'),e,(x,-1.5,1.48)) for x in (-1.38,0,1.38)]; J=fig('#5a4c48','#4a4048','#6a4c40','#8a7c70',None,'#5a4c48',h=1.78); J['root'].parent=e; join(J,lambda t:(setattr(J['root'],'location',(-.35,-.2,0)),setattr(J['root'],'rotation_euler',(0,0,-pi/2)),pose(J,body=(-.35-.10*math.cos(t*4.6),0,0)),reach(J,'R',(.10,.42+.16*math.cos(t*4.6),.18)),reach(J,'L',(-.10,.46+.16*math.cos(t*4.6),.18))))
    box((2.3,.9,.06),mat('#8a6444@wood'),None,(0,3.15,.76)); [box((.08,.08,.74),mat('#6a4c34'),None,(sx*1.05,3.15+sy*.36,.37)) for sx in (1,-1) for sy in (1,-1)]; C=lib('patton').guest(1,(-.28,2.30,0),-.05,1.64,False); seat(C,.08,-.16); C['root'].location=(-.28,2.34,C['root'].location.z); ico(.155,mat('#39425e'),C['head'],(0,-.06,-.03),2,scale=(1,1,1.15)); box((.50,.46,.06),mat('#6a4c34@wood'),None,(-.28,2.30,.46)); [tube((-.28+sx*.22,2.10,0),(-.28+sx*.22,2.08,.95),.022,.022,mat('#6a4c34'),None,5) for sx in (1,-1)]; box((.44,.03,.16),mat('#6a4c34'),None,(-.28,2.08,.86))
    pp=empty('pp',None,(.16,2.98,.793),(0,0,-.12)); box((.24,.32,.004),mat('#f8f2e2'),pp); LN=[box((.17-.03*(i%3),.006,.002),mat('#4a5478'),pp,(-.01,.11-.030*i,.004)) for i in range(7)]; [on(o,lambda t,o=o,i=i:setattr(o,'hide_render',t<.25+.34*i)) for i,o in enumerate(LN)]; box((.26,.13,.004),mat('#e8dcc0'),None,(.55,2.98,.793),(0,0,.25)); box((.034,.034,.002),mat('#8a4a9c'),None,(.64,3.05,.797),(0,0,.25)); join(C,lambda t:(reach(C,'R',(.36+.03*math.sin(t*8),.53-.015*t,.37),(1,-.2,-.5)),reach(C,'L',(-.16,.44,.12),(-1,-.2,-.5)),pose(C,head=(-.35+.30*ease((t-1.9)/.45),0,-.12-.2*ease((t-1.9)/.45)))))
    tube((-.95,3.3,.79),(-.95,3.3,1.12),.02,.02,mat('#b08a4a'),None,6); loft([ring_z(1.10,.17,.17,10),ring_z(1.34,.10,.10,10)],mat('#ffd890',1.25),None,None,loc=(-.95,3.3,0)); lamp((-.80,3.1,1.25),'#ffcc88',5,4.5,beam=.2,shadow=False); return lambda t:aim(s.camera,V((.30-.06*t,.15+.14*t,1.66)),V((.10,4.6,1.22)),31,.0)
US=dict(NC='-84.3,35 -83.1,35 -82.3,35.2 -81,35.15 -80.8,34.8 -79.7,34.8 -78.55,33.87 -77.9,33.9 -77.4,34.45 -76.5,34.65 -76,35.1 -75.5,35.25 -75.7,35.9 -75.9,36.55 -78,36.55 -80,36.54 -81.68,36.59 -81.9,36.3 -82.6,36.05 -83.1,35.75 -84,35.4',VA='-75.9,36.55 -76,36.95 -76.3,37.5 -76.3,37.95 -77,38.4 -77.1,38.95 -77.7,39.3 -78.35,39.4 -78.9,38.8 -79.7,38.5 -80.3,37.5 -81.3,37.3 -81.95,37.5 -83.6,36.6 -81.68,36.59 -80,36.54 -78,36.55',
 SC='-83.1,35 -82.3,35.2 -81,35.15 -80.8,34.8 -79.7,34.8 -78.55,33.87 -79.2,33.2 -79.9,32.7 -80.9,32.05 -81.5,33 -82.5,33.9 -83.35,34.7',GA='-85.6,35 -84.3,35 -83.1,35 -83.35,34.7 -82.5,33.9 -81.5,33 -80.9,32.05 -81.4,31.2 -81.5,30.7 -82.1,30.4 -82.2,30.57 -84.86,30.7 -85.05,31.5 -85,32.3 -85.2,32.9',TN='-90.1,35 -88.2,35 -85.6,35 -84.3,35 -84,35.4 -83.1,35.75 -82.6,36.05 -81.9,36.3 -81.68,36.59 -83.6,36.6 -89.4,36.5 -89.7,36',
 WV='-77.7,39.3 -78.35,39.4 -78.9,38.8 -79.7,38.5 -80.3,37.5 -81.3,37.3 -81.95,37.5 -82.6,38.2 -82.2,38.6 -81.7,39 -80.8,39.7 -80.5,40.6 -80.5,39.72 -79.5,39.72 -79.5,39.2 -78.4,39.6',KY='-83.6,36.6 -81.95,37.5 -82.6,38.2 -83,38.7 -84.2,38.8 -84.8,39.1 -85.7,38.3 -87,37.9 -88.1,37.8 -89.1,37.1 -89.4,36.5',AL='-85.6,35 -85.2,32.9 -85,32.3 -85.05,31.5 -85,31 -87.6,31 -88.4,30.4 -88.2,35',FL='-85,31 -84.86,30.7 -82.2,30.57 -82.1,30.4 -81.5,30.7 -81.2,29.5 -80.5,28.3 -82.7,28.3 -82.8,29.2 -84,30.1 -85.3,29.7 -87.5,30.3 -87.6,31',
 MD='-77.7,39.3 -77.1,38.95 -77,38.4 -76.4,38.3 -76.2,39.2 -75.8,39.72 -79.5,39.72 -79.5,39.2 -78.4,39.6 -78.35,39.4',OH='-84.8,39.1 -84.2,38.8 -83,38.7 -82.6,38.2 -82.2,38.6 -81.7,39 -80.8,39.7 -80.5,40.6 -80.5,42 -84.8,41.7',PA='-80.5,39.72 -79.5,39.72 -75.8,39.72 -74.8,40.1 -75.1,41 -75.1,42 -80.5,42 -80.5,40.6')
def s22():   # one state comes up
    s=reset(MAPL); box((60,60,.1),mat('#3f5878'),None,(0,0,-.05)); X=lambda a:(a+80)*.82; Y=lambda b:b-35.3; C=('#8c94a8','#9aa2b4','#7f889e','#a4acbc'); P_={}
    for i,(k,q) in enumerate(US.items()):
        pts=[tuple(map(float,p.split(','))) for p in q.split()]; cx=sum(p[0] for p in pts)/len(pts); cy=sum(p[1] for p in pts)/len(pts); g=[(X(cx+(a-cx)*.985),Y(cy+(b-cy)*.985)) for a,b in pts]; z=.16; P_[k]=loft([[(a,b,0) for a,b in g],[(a,b,z) for a,b in g]],mat('#e0b04a' if k=='NC' else C[i%4]),None,None,'state')
    o=P_['NC']; u=lambda t:out((t-.95)/.45); on(o,lambda t:setattr(o,'location',(0,0,.55*u(t)))); M=empty('pin',None,(X(-79.0),Y(35.55),0)); M.scale=(.44,)*3; lib('fike').medal(M,name=False); on(M,lambda t:(setattr(M,'location',(X(-79.0),Y(35.55),.62+.55*u(t)+.45-3.2*0+2.6*(1-out((t-1.25)/.35)))),setattr(M,'hide_render',t<1.25),setattr(M,'rotation_euler',(-.10,0,.9*(1-ease((t-1.25)/.8)))))); [on(q,lambda t,q=q:setattr(q,'hide_render',t<1.25)) for q in M.children]
    return lambda t:aim(s.camera,V((.35,-9.2+.55*t,10.6-.7*t)),V((.45,-.15,.25)),38,.0)
def s22b():   # the telephone in the workshop
    s=shop(); e,hs=lib('fike').deskphone(None,(.10,2.95,.925),pi+.20,1.55); H=lib('leavey'); R,fr=H.hand(None,(0,0,0),(0,0,0),SKN,'#50688c',1.35); rd=random.Random(3); [box((rd.uniform(.3,.6),.09,.025),mat('#d8ac70@wood'),None,(-.72+.02*i,3.05,.94+.026*i),(0,0,.12*i)) for i in range(4)]; tk=at('s22b',69.85); z0=hs.location.copy(); u=lambda t:ease((t-tk)/.55); M=Matrix.LocRotScale(V((.10,2.95,.925)),Euler((0,0,pi+.20)),V((1.55,)*3))
    def fn(t):
        r=.006*math.sin(t*90)*(t<tk)*(1 if (t%.9)<.62 else 0); hs.location=z0+V((r,0,abs(r)*.6+.065*u(t))); hs.rotation_euler=(.19-.25*u(t),.35*u(t),0); p=M@(hs.location+V((0,.0,.02))); a=1-ease((t-tk+.42)/.40); R.location=p+V((.06,-.03,.045))+V((.45,-.40,.34))*a; R.rotation_euler=(-.25,-.1,1.15); H.grip(fr,.15+.55*ease((t-tk+.10)/.15))
    on(hs,fn); on(R,lambda t:None); [on(x,lambda t:None) for q in fr for x in q if x]; motes(50,((-1,1),(1.6,4.4),(.95,2.2)),3,(.0015,.0045)); return lambda t:aim(s.camera,V((-.16+.06*t,1.90+.06*t,1.48)),V((.10,2.98,.93)),34,.0)
def veteran(loc=(0,0,0),rot=0):
    J=fig('#2f3c5c','#77715f',SKN,'#e4e0d8',None,'#2f3c5c',loc=loc,rot=rot,h=1.76); loft([ring_z(-.20,.218,.168),ring_z(.02,.212,.16),ring_z(.30,.225,.155)],mat('#2f3c5c'),None,J['body']); box((.05,.02,.30),mat('#e8e4dc'),J['body'],(0,.145,.34),(-.05,0,0)); lib('walsh').cap(J['head'],1.0,.050,'#24262e'); return J
def s23():   # the same square, and the one who walks out
    s=deck({**DECK,'sun':(-.50,.52,.36),'sunc':'#ffd69c'}); block(skip=(3,12)); J=veteran(); t0=.20; march(J,lambda t:(0,14.64+1.25*max(0,t-t0),0,0),.9,0,.40); return lambda t:dn(s.camera,(0,7.6+1.2*t,21.5-2.6*t),(0,7.8+2.2*t,0),33)
def s23b():   # him
    s=reset({**RANK,'sun':(-.55,-.52,.34),'sunc':'#ffd8a0','fog':'#f0dcb8','sky_hor':'#ffe8c0','fogd':60}); lib('nadal').ground(60,lambda x,y:-.9,('#8fa260','#9aac68','#849858'),30,3,(0,0),.3); [tree((x,y,-.9),h,i+2,('#8fa85e','#a0b468','#7c9652')) for i,(x,y,h) in enumerate(((-11,-30,10),(9,-27,11),(-3,-38,12),(17,-36,12)))]; tube((-.95,-3.2,-.9),(-.95,-3.2,4.5),.03,.025,mat('#e8e4da'),None,7); flag_us(None,(-.92,-3.2,.62),1.9,1.1); b,h=rob('old','#e8e4dc',coat='#2f3c5c'); lib('walsh').cap(h,1.14,.285,'#24262e'); pn=empty('pn',b,(-.19,.205,-.06)); pn.scale=(.040,)*3; pn.rotation_euler=(0,0,pi); lib('fike').medal(pn,name=False)
    on(h,lambda t:setattr(h,'rotation_euler',(.0+.03*ease(t/1.2),0,.38-.36*ease((t-.15)/.9)))); motes(30,((-.9,.9),(-.5,1.0),(-.3,1.0)),3,(.0015,.004)); return lambda t:aim(s.camera,V((.20-.08*t,1.95-.10*t,.50)),V((.0,0,.36)),35,.0)
COUNT_SHOTS=()
LABELS=[(0,2.45,['TRUE STORY'],285),(6.9,9.1,['ROBERT CLONINGER','U.S. MARINE CORPS'],285),(9.35,10.85,['PARRIS ISLAND, S.C.'],285),(15.95,17.9,['1968','1ST BN, 26TH MARINES'],285),(18.05,20.9,['KHE SANH, VIETNAM'],285),(66.65,68.9,['2026'],285),(73.0,75.0,['ROBERT CLONINGER'],285)]
SOURCE=(72.9,'SOURCE: NATIONAL PURPLE HEART HONOR MISSION')
HITS=[(HIT1,2),(HIT2,3)]
FLASHES=[(HIT2,.10)]
INSERTS=[(21.45,23.45,'number',dict(to=77,label='DAYS'))]
