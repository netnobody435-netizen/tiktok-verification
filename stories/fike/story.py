"""Zachariah Fike and the medal that was not his: a trail of clues."""
import random
from lp import *
SLUG='fike'; FPS=30; END=73.8; PCT=67
VOICE='am_michael'; SPEED=1.1
SAY={'Fike':'Fyke','2009':'two thousand nine','2010':'twenty ten','2011':'twenty eleven','1944':'nineteen forty-four','September 11th':'September eleventh','August 7th':'August seventh','83':'eighty-three','Piccoli':'Pickolee','Bagram':'Bahgrum'}
L=[
("s01","A rocket hits the building where he's asleep.",0.25),
("s02","At home, he already has a Purple Heart.",0.3),
("s02","It isn't his.",0.55),
("s03","Captain Zachariah Fike, Vermont National Guard.",0.291),
("s04","Christmas, 2009. His mother hands him a gift.",0.25),
("s05","A hundred dollars, in an antique shop.",0.35),
("s06","On the back, there's a name.",0.3),
("s07","Corrado Piccoli.",0.468),
("s08","Born in Italy. Raised in Watertown, New York.",0.3),
("s09","Killed in France in 1944. He was twenty.",0.7),
("s10","His medal got lost.",0.25),
("s10","So where is his family?",0.45),
("s11","Fike starts to search. Then he's sent to Afghanistan.",0.35),
("s12","September 11th, 2010. Bagram Airfield.",1.05),
("s13","Shrapnel hits his back and his legs.",0.6),
("s14","He lives. And now he has a Purple Heart of his own.",0.35),
("s15","So he goes back to the other one.",0.35),
("s16","An old yearbook gives him a face.",0.3),
("s17","The phone numbers are dead.",0.35),
("s18","But a cemetery keeps records.",0.25),
("s18b","They lead to a church.",0.35),
("s19","And there, a nun. She is 83.",0.55),
("s20","She knows Corrado's sister.",0.424),
("s20","So she picks up the phone.",1.3),
("s21","August 7th, 2011. Purple Heart Day.",0.35),
("s22","In Watertown, his family fills the room.",0.3),
("s23","And Corrado's medal is back with them.",0.629),
("s24","Since then, he has helped send hundreds more home.",0.5),
("s25","He had a Purple Heart that wasn't his.",0.4),
("s25","So he took it home.",1.4),
]
T={'s01':(0,1.2),'s01b':(1.2,2.35),'s02':(2.35,5.9),'s03':(5.9,9.2),'s04':(9.2,12.6),'s05':(12.6,14.9),'s06':(14.9,18.0),'s08':(18.0,19.4),'s08b':(19.4,21.2),'s09':(21.2,25.2),
   's10':(25.2,28.25),'s11':(28.25,29.7),'s11b':(29.7,31.65),'s12':(31.65,35.7),'s13':(35.7,38.3),'s14':(38.3,39.6),'s15':(39.6,43.35),'s16':(43.35,45.5),'s17':(45.5,47.1),'s18':(47.1,49.1),'s18b':(49.1,50.6),
   's19':(50.6,54.85),'s20':(54.85,57.4),'s21':(57.4,60.5),'s22':(60.5,63.1),'s23':(63.1,65.65),'s24':(65.65,68.6),'s25':(68.6,71.0),'s25b':(71.0,73.8)}
HIT1=35.03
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
ACU=('#9aa08f','#858c7c','#b0b3a2'); SKF,HRF='#dba07a','#4a3222'; WOOD,WOOD2='#7a5638','#694930'
# ---------------------------------------------------------------- the medal
def medal(par,old=False,name=True):
    """front faces -Y, back faces +Y with the engraving. Heart about 2 high, ribbon to z 2.6"""
    G,P,G2=mat('#bd934c' if old else '#e6b550'),mat('#4b2a63' if old else '#5f2b90'),mat('#c09a58' if old else '#f8d886'); n=28; hp=lambda k:[(k*.92*16*math.sin(a)**3/17,k*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))/16) for a in [2*pi*i/n for i in range(n)]]
    loft([[(x,.06,z) for x,z in hp(.95)],[(x,.02,z) for x,z in hp(1.0)],[(x,-.06,z) for x,z in hp(1.0)],[(x,-.11,z) for x,z in hp(.93)]],G,None,par); loft([[(x,-.10,z) for x,z in hp(.84)],[(x,-.135,z) for x,z in hp(.80)]],P,None,par)
    pr=[(-.22,-.52),(.20,-.52),(.24,-.36),(.10,-.26),(.09,-.17),(.18,-.14),(.20,-.06),(.18,-.02),(.21,.02),(.19,.06),(.27,.12),(.19,.21),(.19,.31),(.12,.42),(-.04,.47),(-.18,.40),(-.25,.26),(-.24,.10),(-.30,-.02),(-.33,-.16),(-.24,-.22),(-.16,-.28)]; pr=[(-x*.86,z*.86+.02) for x,z in pr]; loft([[(x,-.12,z) for x,z in pr],[(x*.97,-.19,z*.97) for x,z in pr]],G2,None,par)
    loft([[(-.20,.03,.82),(.20,.03,.82),(.20,-.05,.82),(-.20,-.05,.82)],[(-.27,.03,1.12),(.27,.03,1.12),(.27,-.05,1.12),(-.27,-.05,1.12)]],G,None,par)
    loft([[(-.17,-.10,.98),(.17,-.10,.98),(.17,-.10,.80),(0,-.10,.62),(-.17,-.10,.80)],[(-.16,-.15,.97),(.16,-.15,.97),(.16,-.15,.80),(0,-.15,.64),(-.16,-.15,.80)]],mat('#f4efe6'),None,par); [box((.30,.02,.028),mat('#b02a30'),par,(0,-.155,z)) for z in (.80,.87)]
    x=-.62
    for f,c in ((.08,'#d9cfd8' if old else '#efe6f4'),(.84,'#54306e' if old else '#5a2a86'),(.08,'#d9cfd8' if old else '#efe6f4')): d=1.24*f; box((d,.05,1.5),mat(c),par,(x+d/2,0,1.87)); x+=d
    if name:
        D=mat('#4a3216'); L_=mat('#d9b56c' if old else '#fff0b8')
        for s_,z,q in (('FOR',.42,.09),('MILITARY',.31,.11),('MERIT',.19,.11)): letters(s_,q,L_,par,(0,.068,z),(pi/2,0,pi))
        letters('CORRADO A.G.',.27,D,par,(0,.068,-.06),(pi/2,0,pi)); letters('PICCOLI',.27,D,par,(0,.068,-.36),(pi/2,0,pi))
def case(par=None,old=False,full=True,name=False):
    """open presentation case with the medal in it, front to -Y, upright. 2.5 x 4.4 units"""
    e=empty('case',par); K,V_=mat('#2c2430'),mat('#c9a860' if old else '#e3cf9a'); box((2.7,.42,4.6),K,e,(0,.42,.8)); box((2.45,.04,4.35),V_,e,(0,.20,.8))
    for x in (-1.29,1.29): box((.13,.5,4.6),K,e,(x,.10,.8))
    for z in (-1.44,3.04): box((2.7,.5,.13),K,e,(0,.10,z))
    m=empty('medal',e,(0,.04,0))
    if full: medal(m,old,name)
    return e,m
def fikebust(shirt=ACU,cap=True,par=None,arms=(1,-1)):
    b,h=bust(par,arms=arms,shirt=shirt[0],tie=None,hair=HRF,hat=None,chev=0,skin=SKF); rd=random.Random(6); base=mat(shirt[0])
    if len(shirt)>1:
        import bmesh
        for o in b.children_recursive:
            if o.type=='MESH' and o.data.materials[0]==base and len(o.data.polygons)>5:
                [o.data.materials.append(mat(c)) for c in shirt[1:]]; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=2,use_grid_fill=True); bm.to_mesh(o.data); bm.free()
                for p in o.data.polygons:
                    if rd.random()<.45: p.material_index=rd.choice((1,2))
    else:   # plain T-shirt: no collar, no pockets
        for o in list(b.children):
            if o.name.startswith(('collar','box')): bpy.data.objects.remove(o)
        loft([ring_z(.17,.155,.135),ring_z(.225,.115,.108)],mat('#ab9568'),None,b); crop_hair(h,HRF)
    if cap: lib('leavey').cover8(h,shirt); loft([ring_z(.395,.180,.200,8),ring_z(.436,.165,.185,8)],mat(shirt[0]),None,h)
    return b,h
def folk(i,loc,rot=0,h=None,coat=None):
    """ordinary people, 2010 and 2011"""
    rd=random.Random(i*7+1); sk=('#e0ab86','#d79c74','#e8b892')[i%3]; hr=('#b9b2a8','#4a3222','#8a8078','#6b4a30','#d6d0c6')[i%5]; c=coat or ('#7f96ac','#b5665a','#c9b27c','#6f8f78','#8a6f96','#d8cdb8','#5b6f8f')[i%7]; h=h or rd.uniform(1.58,1.82)
    if i%2: p=person(c,('#4a4f5c','#6b5a4a')[i%4//2],sk,hr,h,('#5a5468','#7a6a86','#8f5a50')[i%3],loc=loc,rot=rot); [arm(p,(sx*.21,0,1.4),(sx*.29,.02,1.14),(sx*.27,.12,.92),mat(c),mat(sk)) for sx in (1,-1)]; return p
    J=fig(c,('#4a4f5c','#6b5a4a','#39404f')[i%3],sk,hr,loc=loc,rot=rot,h=h); pose(J,armL=.1,armR=.1,foreL=.25,foreR=.25); return J
def motes(n,b,seed=1,r=(.002,.006)): lib('leavey').dust(n,b,seed,r,('#ffe6b0','#ffd694'),(.03,.01,.02))
# ---------------------------------------------------------------- the base
DAWN=dict(sun=(-.62,.25,.32),sunc='#ffc48a',sunp=2.7,amb_up='#8d9ac4',amb_dn='#7a6a78',fog='#dcb49a',fogd=520,sky_top='#5b74b0',sky_hor='#ffd2a0',sky_bot='#dcb49a',ao=1.0)
def hut(x,y,rot=0,w=6,L=11,col='#b59a70',roof='#8f938c',parent=None):
    e=empty('hut',parent,(x,y,0),(0,0,rot)); box((w,L,2.9),mat(col),e,(0,0,1.45)); loft([[(-w/2-.4,-L/2-.4,2.9),(w/2+.4,-L/2-.4,2.9),(w/2+.4,L/2+.4,2.9),(-w/2-.4,L/2+.4,2.9)],[(-.05,-L/2-.4,4.4),(.05,-L/2-.4,4.4),(.05,L/2+.4,4.4),(-.05,L/2+.4,4.4)]],mat(roof),None,e)
    quads([((0,-L/2-.02,1.1),(.5,0,0),(0,0,1.1))],mat('#6d5a42'),e); quads([((x_,-L/2-.02,1.8),(.45,0,0),(0,0,.4)) for x_ in (-1.8,1.8)]+[((sx*(w/2+.02),y_,1.8),(0,.5,0),(0,0,.4)) for sx in (-1,1) for y_ in (-3.5,0,3.5)],mat('#4b5560'),e); return e
def base(look,skip=()):
    s=reset(look); terrain(1500,46,.5,26,('#b59c78','#aa9170','#c0a884'),(0,300,-.4),3); ridge(620,150,'#8c7f9c',3,2200,240,0,-10); ridge(900,260,'#a394ac',7,2600,300,0,-10); ridge(420,60,'#7d6f82',5,1700,150,60,-8)
    for i in range(5):
        for j in range(6):
            if (i,j) not in skip: hut(-34+i*15+(j%2)*1.5,20+j*17,0,6,11,('#b59a70','#a98f68','#c0a67c')[(i+j)%3],('#8f938c','#9a8f7c')[(i*j)%2])
    H=mat('#a08a66')
    for i in range(34): box((2.3,2.3,1.9),H,None,(-42+i*2.45,8,.95),taper=.94)
    for x in (-44,46): [box((2.3,2.3,1.9),H,None,(x,9+i*2.45,.95),taper=.94) for i in range(44)]
    [tube((x,y,0),(x,y,9),.12,.08,mat('#6f6a62'),None,5) for x in (-20,10,40) for y in (14,65,116)]
    f=tube((-5.5,12,0),(-5.5,12,9),.08,.05,mat('#d8d6cc'),None,6); flag_us(None,(-5.5,12,7.0),3.2,1.7); return s
def rocket(par=None):
    e=empty('rocket',par); loft([ring(*r_,0,8) for r_ in ((.75,.01,.01),(.5,.06,.06),(.3,.075,.075),(-.55,.075,.075),(-.62,.05,.05))],[mat('#5a6048'),mat('#8a3b2a')],lambda p:1 if p.center.y>.3 else 0,e); [box((.30 if i else .012,.18,.012 if i else .30),mat('#3f4438'),e,(0,-.52,0)) for i in (0,1)]; return e
def along(o,a,b): o.rotation_mode='QUATERNION'; o.rotation_quaternion=(V(b)-V(a)).to_track_quat('Y','Z')
def s01():   # behind the rocket, going down on the sleeping base
    s=base(DAWN); a,b=V((-60,-150,132)),V((-4,28,4)); r=rocket(); r.scale=(3.2,)*3; along(r,a,b); d=(b-a).normalized(); P=lambda t:a.lerp(b,.10+.62*(t/1.2)**1.25); moves(r,P)
    Trail(r,(0,-.7,0),12,16,.075,7,(0,-1,.0),4,smoke='#d8cfc4',seglen=.35); side=d.cross(V((0,0,1))).normalized()
    return lambda t:aim(s.camera,P(t)-d*7.6+V((0,0,2.6))+side*1.0+shake(t,.10,11),P(t)+d*24+V((0,0,.6)),35,.10-.10*t)
def bunkroom(look):
    s=reset(look); W=mat('#a98c62'); W2=mat('#977c56'); box((7,9,.1),mat('#7d6a50'),None,(0,1,-.05)); box((7,.1,3),W,None,(0,5.0,1.5)); box((.1,9,3),W2,None,(-3.2,1,1.5)); box((.1,9,3),W2,None,(3.2,1,1.5)); quads([((-3+i*.6,4.94,1.5),(.012,0,0),(0,0,1.5)) for i in range(11)]+[((-3.14,-3+i*.6,1.5),(0,.012,0),(0,0,1.5)) for i in range(14)]+[((3.14,-3+i*.6,1.5),(0,.012,0),(0,0,1.5)) for i in range(14)],mat('#7f6646')); return s
def s01b():   # he sleeps
    s=bunkroom(dict(sun=(-.55,-.35,.62),sunc='#ffc894',sunp=1.7,amb_up='#6d7aa6',amb_dn='#4a4660',fog='#2a3050',fogd=0,sky_top='#4a5a8a',sky_hor='#6d7aa6',sky_bot='#2a3050',ao=.3)); P=lib('pirga'); P.bed((0,1.6,0),pi/2,'#5f6a52'); b,h=fikebust(('#c2ab82',),False,None,()); b.location=(-.20,1.60,.80); b.rotation_euler=Matrix(((0,0,-1),(-1,0,0),(0,1,0))).to_euler(); 
    for o in h.children:   # eyes shut
        if o.type=='MESH' and o.data.materials[0] in (mat('#f4efe6'),mat('#2b2018')): o.hide_render=True
    [box((.05,.012,.007),mat('#6b4632'),h,(x*.058,.163,.19)) for x in (-1,1)]
    bl=loft([[(x,1.6+y*w,.70+z) for y,z in ((-.44,-.12),(-.42,.12),(-.24,.32),(.0,.37),(.24,.32),(.42,.12),(.44,-.12))] for x,w in ((-.30,1.0),(-.27,1.06),(-.1,1.06),(.35,1.0),(.80,.9),(1.0,.8))],mat('#5f6a52'),None); on(bl,lambda t:setattr(bl,'scale',(1,1,1+.012*math.sin(t*2.4))))
    B=empty('gear'); hk=box((.5,.08,.10),mat('#6f5a40'),B,(1.2,4.88,1.9)); box((.42,.22,.62),mat(ACU[0]),B,(1.2,4.75,1.5)); lib('leavey').helmet(B,ACU); B.children[-1].location=(1.2,4.7,2.05); B.children[-2].location=(1.2,4.7,2.05)
    return lambda t:aim(s.camera,V((-.15+.05*t,-.20+.10*t,1.75-.05*t)),V((-.52,1.66,.98)),38,.03)
# ---------------------------------------------------------------- his room at home
def bedroom(look,new=False,old=True):
    s=reset(look); box((8,.1,6),mat('#8fa0a8'),None,(0,2.0,2)); box((8,.05,.10),mat('#e6e0d2'),None,(0,1.93,.62)); W=mat('#8a5f3c'); box((2.6,.75,.05),W,None,(0,.35,1.0)); box((2.5,.7,.95),mat('#7a5232'),None,(0,.36,.50)); quads([((x,-.0,z),(.56,0,0),(0,0,.17)) for x in (-.62,.62) for z in (.78,.38)],mat('#8f6440')); [ico(.03,mat('#d9b46a'),None,(x,-.03,z),1) for x in (-.62,.62) for z in (.78,.38)]
    L=empty('lamp',None,(.78,.42,1.03)); tube((0,0,0),(0,0,.05),.10,.09,mat('#b08a4a'),L,10); tube((0,0,.05),(0,0,.30),.025,.02,mat('#b08a4a'),L,6); loft([ring_z(.28,.19,.19,12),ring_z(.52,.11,.11,12)],mat('#ffe2a0',1.02),None,L)
    f=empty('frame',None,(-.80,.52,1.03),(-.18,0,.25)); box((.34,.03,.44),mat('#c9a35a'),f,(0,0,.22)); box((.28,.034,.38),mat('#e9e2d2'),f,(0,-.002,.22)); q=empty('q',f,(0,-.022,.20)); 
    for sx,c,hh in ((-.055,'#6a7f94',.16),(.055,'#a8605a',.14)): quads([((sx,0,-.05),(.045,0,0),(0,0,.075))],mat(c),q); disc(q,(sx,-.002,.065),(0,-1,0),.032,mat('#dba07a'),9)
    if old: c,m=case(None,True); c.scale=(.082,)*3; c.location=(-.02,.33,1.155); c.rotation_euler=(-.22,0,0); s['c']=1
    else: c=None
    box((1.1,.03,1.5),mat('#efe8d8'),None,(-.95,1.95,2.45)); quads([((-.95,1.93,2.45),(.48,0,0),(0,0,.68))],mat('#cfe0ee',1)); box((.04,.03,1.4),mat('#efe8d8'),None,(-.95,1.92,2.45)); box((1.0,.03,.04),mat('#efe8d8'),None,(-.95,1.92,2.45)); return s,c
ROOM=dict(sun=(-.55,-.55,.62),sunc='#ffe3b6',sunp=2.5,amb_up='#a3aecb',amb_dn='#8a7468',fog='#8fa0a8',fogd=0,sky_top='#8fa0a8',sky_hor='#a7b4b8',sky_bot='#6a6058',ao=.3)
def s02():
    s,c=bedroom(ROOM); motes(26,((-.9,.9),(-.8,.6),(.9,2.0)))
    return lambda t:aim(s.camera,V((.40-.11*t,-2.0+.95*ease(t/3.3),1.55-.03*t)),V((.06-.02*t,.35,1.27-.02*t)),36,.0)
GREEN=dict(sun=(.5,.75,.28),sunc='#ffeccb',sunp=2.8,amb_up='#a9c2e6',amb_dn='#94907a',fog='#dfe8e4',fogd=420,sky_top='#5b98d6',sky_hor='#eef0dc',sky_bot='#cfd8c0',ao=.8)
def s03():
    s=reset({**GREEN,'ao':.4}); terrain(420,34,2.2,40,('#6f9a54','#7da55d','#648c4b'),(0,-150,-2.0),3); ridge(-300,46,'#7f9f95',4,1200,120,0,-8); ridge(-420,82,'#95afb0',8,1500,140,0,-8); [tree((-16+i*4.4,-26-(i%3)*7,-1),9+(i%3)*2,i,('#557f45','#668f50','#487039')) for i in range(9)]
    tube((-1.15,-3.2,-1),(-1.15,-3.2,6),.045,.035,mat('#dcdcd4'),None,6); flag_us(None,(-1.15,-3.2,1.75),1.9,1.0,rot=pi); b,h=fikebust()
    box((.17,.012,.035),mat('#6b705e'),b,(-.17,.214,-.045)); [box((.034,.012,.045),mat('#2f3228'),b,(x,.236,-.09)) for x in (-.022,.022)]
    on(h,lambda t:setattr(h,'rotation_euler',(.02*math.sin(t*1.6),0,-.42+.42*ease((t-.25)/.9)))); on(b,lambda t:setattr(b,'location',(.10,0,.62+.005*math.sin(t*2))))
    return lambda t:aim(s.camera,V((.34-.10*t,2.65-.13*t,1.12)),V((.06,0,.97)),40,.01)
XMAS=dict(sun=(-.35,-.6,.6),sunc='#ffd59a',sunp=2.3,amb_up='#9a86a0',amb_dn='#8a6450',fog='#6b4a3c',fogd=0,sky_top='#5a4038',sky_hor='#6b4a3c',sky_bot='#4a342c',ao=.4)
def s04():
    s=reset(XMAS); box((9,8,.1),mat('#8a5f3e'),None,(0,1,-.05)); box((9,.1,5),mat('#a8654e'),None,(0,3.2,2.5)); box((3.4,2.4,.03),mat('#b89a6a'),None,(0,.2,.015)); box((1.7,.05,1.5),mat('#efe8d8'),None,(-1.25,3.12,1.9)); quads([((-1.25,3.08,1.9),(.76,0,0),(0,0,.66))],mat('#2f3f68',1)); [box((1.6,.03,.05),mat('#efe8d8'),None,(-1.25,3.06,1.9)),box((.05,.03,1.4),mat('#efe8d8'),None,(-1.25,3.06,1.9))]
    lib('leavey').dust(24,((-1.95,-.55),(3.02,3.05),(1.3,2.5)),2,(.012,.02),('#ffffff','#e6eeff'),(0,0,0),.35)
    tr=empty('tree',None,(1.35,2.2,0)); tube((0,0,0),(0,0,.5),.07,.07,mat('#5a3d28'),tr,6); [loft([ring_z(z,w,w,10),ring_z(z+.85,.03,.03,10)],mat(('#3f6b48','#4a7852')[i%2]),None,tr) for i,(z,w) in enumerate(((.35,.95),(.85,.78),(1.35,.58),(1.8,.38)))]; rd=random.Random(4)
    for i in range(40): a=rd.uniform(pi,2*pi); z=rd.uniform(.45,2.2); w=max(.1,.98-.40*z); o=ico(.035,mat(('#ffd76a','#ff8a5a','#ffe9b0','#8ad0ff')[i%4],1.1),tr,(w*math.cos(a),w*math.sin(a),z),1); o.visible_shadow=False; on(o,lambda t,o=o,i=i:setattr(o,'scale',(.75+.35*math.sin(t*4+i*2),)*3))
    ico(.10,mat('#ffe08a',1.1),tr,(0,0,2.72),1); [(box((.42,.34,.26),mat(c),None,(x,y,.13),(0,0,r_)),box((.43,.05,.27),mat('#f0e2b8'),None,(x,y,.13),(0,0,r_))) for x,y,c,r_ in ((.75,1.6,'#b5463f',.2),(1.9,1.4,'#4a7a86',-.3),(1.3,1.2,'#c9a04a',.1))]
    J=fig('#4f6a86','#4a4f5c',SKF,HRF,loc=(.52,.35,0),rot=pi/2,h=1.80); M=fig('#8f5a6e','#4a4656','#dfa886','#a49a90',loc=(-.42,.35,0),rot=-pi/2,h=1.62); ico(.15,mat('#a49a90'),M['head'],(0,-.06,-.02),2,scale=(1.1,.95,1.15))
    g=empty('gift'); c_,m=case(g,True); g.scale=(.050,)*3
    def f(t):
        k=ease((t-.35)/1.0); M['root'].rotation_euler=(0,0,-pi/2); pose(M,body=-.04-.05*k,head=.02); pose(J,body=-.02,head=-.18*ease((t-1.2)/.6)); y=.24+.17*k
        for S in 'LR': sx=1 if S=='R' else -1; reach(M,S,(sx*.10,y,.24),(sx,-.4,-.8)); q=ease((t-.75)/.7); reach(J,S,V((sx*.30,.08,-.10)).lerp(V((sx*.12,.40,.10)),q),(sx,-.5,-.8))
        g.location=(-.42+ (y+.06)*.93,.33,1.17); g.rotation_euler=(-.75,0,.10)
    on(g,f); [on(X[n],lambda t:None) for X in (J,M) for n in ('root','body','head','armL','armR','foreL','foreR')]
    return lambda t:aim(s.camera,V((.25-.10*t,-3.35+.30*t,1.55)),V((.08,.6,1.28)),36,.0)
def s05():
    s=reset(dict(sun=(.55,-.6,.6),sunc='#ffd9a0',sunp=2.4,amb_up='#8f8698',amb_dn='#6f5646',fog='#4a382e',fogd=9,sky_top='#4a382e',sky_hor='#5a4436',sky_bot='#3a2c24',ao=.3)); W,W2=mat('#6d4a30'),mat('#573a26'); box((9,.1,4),W2,None,(0,1.0,1.5)); rd=random.Random(5)
    for z in (.55,1.10,1.75): box((8,.55,.05),W,None,(0,.70,z))
    for x in (-3.2,-1.05,1.1,3.2): box((.07,.55,3),W,None,(x,.72,1.3))
    def pot(x,z,c,k=1): e=empty('pot',None,(x,.62,z)); e.scale=(k,)*3; loft([ring_z(0,.09,.09,10),ring_z(.10,.14,.14,10),ring_z(.2,.09,.09,10),ring_z(.23,.03,.03,10)],mat(c),None,e); tube((.12,0,.10),(.22,0,.18),.025,.015,mat(c),e,6)
    def clock(x,z): e=empty('clock',None,(x,.62,z)); loft([[(-.17,-.07,0),(.17,-.07,0),(.17,.07,0),(-.17,.07,0)],[(-.17,-.07,.3),(.17,-.07,.3),(.17,.07,.3),(-.17,.07,.3)],[(-.05,-.07,.42),(.05,-.07,.42),(.05,.07,.42),(-.05,.07,.42)]],mat('#8a5a34'),None,e); disc(e,(0,-.075,.2),(0,-1,0),.105,mat('#efe6cc'),16); quads([((0,-.08,.235),(.006,0,0),(0,0,.04)),((.025,-.08,.2),(.03,0,0),(0,0,.006))],mat('#2a2220'),e)
    def books(x,z,n=6):
        for i in range(n): hh=rd.uniform(.22,.33); box((.05,.2,hh),mat(rd.choice(('#7a3b34','#3f5a5a','#8a7444','#4a4660','#5f6a44'))),None,(x+i*.056,.62,z+hh/2),(0,rd.uniform(-.04,.04),0))
    def pic(x,z,c): e=empty('pic',None,(x,.72,z),(-.15,0,0)); box((.36,.03,.44),mat('#b08a4a'),e,(0,0,.22)); quads([((0,-.02,.22),(.14,0,0),(0,0,.18))],mat(c),e)
    clock(-1.55,1.125); pot(-.80,1.125,'#8aa6b0',1.1); books(-.62,1.775); pic(-1.9,1.775,'#7f9aa0'); pot(-1.35,1.775,'#c98a5a',1.2); pot(.55,1.775,'#d9cdb0',1.2); clock(.85,1.775); books(.52,1.125,8); pic(-.10,1.775,'#a88a6a'); pot(-1.7,.575,'#6f7f5a',1.3); books(-.9,.575,9); pot(.2,.575,'#a85a4a',1.3); pic(.75,.575,'#8a96a8')
    c,m=case(None,True); c.scale=(.075,)*3; c.location=(.12,.52,1.24); c.rotation_euler=(-.20,0,.0); tg=empty('tag',None,(.33,.41,1.235),(0,.12,-.05)); box((.17,.008,.10),mat('#f4e9cc'),tg); letters('$100',.075,mat('#8a2f28'),tg,(.005,-.006,-.002)); motes(30,((-1.2,.9),(-.6,.5),(.9,1.9)),3)
    return lambda t:(lambda k:aim(s.camera,V((-1.05+1.10*k,-1.75+1.0*k,1.50-.10*k)),V((-.80+.96*k,.6,1.42-.12*k)),34,.01))(ease(t/1.75))
STUD=dict(sun=(-.40,.75,.55),sunc='#ffe2b0',sunp=2.9,amb_up='#77708e',amb_dn='#4a3f4c',fog='#2a2430',fogd=0,sky_top='#2c2638',sky_hor='#54404a',sky_bot='#2a2430',ao=.3)
def s06():   # the medal turns over and the name comes into the light
    s=reset({**STUD,'sun':(-.45,-.8,.5),'sunp':3.1}); e=empty('m',None,(0,0,0)); medal(e,True); motes(30,((-2,2),(-1,3),(-2,3)),4,(.008,.022)); K=lambda t:ease((t-.15)/1.25)
    moves(e,None,lambda t:(.03*math.sin(t*1.7),0,pi*K(t)*-1+.16-.16*K(t)+.05*math.sin(t*1.1)))
    return lambda t:(lambda k:aim(s.camera,V((.25-.2*k,-7.6+3.0*k,.75-.45*k)),V((0,0,.55-.52*k)),44,.02*(1-k)))(ease((t-.6)/2.0))
def s08():
    s=reset({**GREEN,'sun':(-.6,-.35,.5),'sunc':'#ffe0ae','sky_top':'#6a9fd0','sky_hor':'#ffe6b8','fog':'#f3dcb4','fogd':300,'amb_dn':'#a8906a'}); terrain(500,40,9,60,('#a8a860','#98a058','#b8b068'),(0,120,-9),5); ridge(300,60,'#a8a48a',3,1300,150,0,-8); ridge(480,120,'#b8b4a8',6,1600,180,0,-8); rd=random.Random(2); h=empty('town',None,(6,62,-3)); loft([ring_z(-6,40,26,12),ring_z(3,24,15,12),ring_z(7,14,9,12)],mat('#9aa05a'),None,h)
    for i in range(26):
        a,r_=rd.uniform(0,2*pi),rd.uniform(2,19); x,y=r_*math.cos(a)*1.1,r_*math.sin(a)*.65; z=7-.26*r_; w,d,q=rd.uniform(3.4,5.5),rd.uniform(3.4,5),rd.uniform(4,7.5); box((w,d,q+3),mat(rd.choice(('#e9d2a6','#dcc094','#f0dcb8','#d9b48c'))),h,(x,y,z+q/2-1.5)); loft([[(x-w/2-.3,y-d/2-.3,z+q),(x+w/2+.3,y-d/2-.3,z+q),(x+w/2+.3,y+d/2+.3,z+q),(x-w/2-.3,y+d/2+.3,z+q)],[(x-w/2,y-.05,z+q+1.3),(x+w/2,y-.05,z+q+1.3),(x+w/2,y+.05,z+q+1.3),(x-w/2,y+.05,z+q+1.3)]],mat('#b5623f'),None,h); quads([((x+q_,y-d/2-.03,z+q*.55),(.28,0,0),(0,0,.5)) for q_ in (-w/4,w/4)],mat('#5a4a44'),h)
    box((3.4,3.4,21),mat('#e3c79a'),h,(1,-1,13)); loft([ring_z(23.5,2.5,2.5,4),ring_z(27.5,.05,.05,4)],mat('#b5623f'),None,h); quads([((1,-2.75,20.5),(.7,0,0),(0,0,1.4))],mat('#5a4a44'),h)
    for x,y,q in ((-9,24,8),(-11.5,29,9.5),(-7.6,33,9),(13,26,9),(16,31,10)): tube((x,y,-3),(x,y,0),.2,.2,mat('#5a4636'),None,5); loft([ring_z(-1.5,.7,.7,7),ring_z(q*.35,1.0,1.0,7),ring_z(q,.05,.05,7)],mat('#4f6f44'),None,None,'cyp',(x,y,-1))
    lib('anderson-james').bird(lambda t:(-9+5*t,30,12+.8*t),1,1.0); lib('anderson-james').bird(lambda t:(-12+5*t,33,10.6+.9*t),2,1.0)
    return lambda t:aim(s.camera,V((-7+1.6*t,-6+1.5*t,4.5+.4*t)),V((3.6,62,8.5)),40,.0)
def brick(x,y,w,d,h,c,rot=0,rows=3,parent=None,shop=True):
    e=empty('brick',parent,(x,y,0),(0,0,rot)); box((w,d,h),mat(c),e,(0,0,h/2)); box((w+.4,d+.4,.45),mat('#d8cbb0'),e,(0,0,h)); n=max(2,int(w/2)); Q=[((-w/2+(i+.5)*w/n,-d/2-.03,2.0+(k+1)*(h-2.6)/(rows)-.2),(.42,0,0),(0,0,.72)) for i in range(n) for k in range(0 if not shop else 0,rows-0) if (k+1)*(h-2.6)/rows+2.2<h]; quads(Q,mat('#4a5a68'),e); quads([(c_+V((0,-.02,-.8)) if 0 else V(c_)+V((0,-.02,-.80)),(.55,0,0),(0,0,.07)) for c_,_,_ in Q],mat('#e6dcc4'),e)
    if shop: quads([((-w/2+(i+.5)*w/max(2,n//2),-d/2-.05,1.25),(w/max(2,n//2)*.36,0,0),(0,0,.85)) for i in range(max(2,n//2))],mat('#6f8a94'),e); box((w,1.0,.12),mat(('#a8483c','#4a7a68','#b58a3c')[int(abs(x)+y)%3]),e,(0,-d/2-.5,2.55),(.25,0,0))
    return e
def s08b():   # Watertown, before the war
    s=reset({**GREEN,'sun':(.5,-.5,.55),'sunc':'#ffe2b4','fog':'#ecdcc0','fogd':190,'sky_top':'#7aa4cc','sky_hor':'#ffe8c4'}); box((60,300,.1),mat('#a99c8a'),None,(0,100,-.05)); [box((3.4,300,.18),mat('#cfc4ae'),None,(x,100,.0)) for x in (-6.2,6.2)]
    for i in range(7): brick(-12.4,8+i*12,11,9,(9,11.5,8,12,10,9,11)[i],('#a8604a','#8f5446','#b57a54','#96584a')[i%4],pi/2); brick(12.4,3+i*12,11,9,(11,8.5,12,9,11.5,10,9)[i],('#96584a','#b57a54','#a8604a','#8a5a50')[i%4],-pi/2)
    t_=empty('hall',None,(0,96,0)); box((14,9,12),mat('#d9c8a4'),t_,(0,0,6)); box((4.4,4.4,24),mat('#d9c8a4'),t_,(0,-2,12)); loft([ring_z(24,3.2,3.2,8),ring_z(27,2.2,2.2,8),ring_z(31,.1,.1,8)],mat('#7f9a8a'),None,t_); disc(t_,(0,-4.25,20.5),(0,-1,0),1.3,mat('#f7f0dc'),18)
    [tree((x,y,0),6.5+(i%3),i,('#7f9a4a','#8fa854','#a8a850')) for i,(x,y) in enumerate(((-6.3,14),(6.3,20),(-6.3,33),(6.3,40),(-6.3,52)))]
    A=lib('anderson-james'); J=fig('#d8cdb0','#5a4f46','#dba27a','#2a1e18',loc=(-.2,3.4,0),h=1.45); lib('davis').march(J,lambda t:(-.35+.1*t,3.3+1.5*t,0),5.4); cp=J['head']; loft([ring_z(.055,.165,.18),ring_z(.10,.175,.19),ring_z(.135,.08,.09)],mat('#6b6258'),None,cp); box((.18,.12,.016),mat('#4f4840'),cp,(0,.17,.06),(-.15,0,0))
    pose(J,foreR=.9); b=box((.05,.22,.28),mat('#8a3f34'),J['foreR'],(.02,.05,-.30)); [on(J[n],lambda t:None) for n in ()]
    M=fig('#5f5a66','#4a444c','#dba27a','#2a1e18','fedora','#4a4038',loc=(.75,3.6,0),h=1.72); lib('davis').march(M,lambda t:(.70+.1*t,3.5+1.5*t,0),5.0,1.5,amp=.32); 
    return lambda t:aim(s.camera,V((-1.2+.2*t,-1.6+1.0*t,1.25)),V((.35,12,2.9)),32,.01)
def s09():   # France, October 1944: a file of men goes into the mist and is gone
    s=reset(dict(sun=(.45,.55,.6),sunc='#ffd6a0',sunp=2.1,amb_up='#9aa6bc',amb_dn='#7a6c5c',fog='#cdbfa8',fogd=36,sky_top='#a8acb4',sky_hor='#d3cabb',sky_bot='#b3a896',ao=.6)); terrain(120,60,.28,7,('#8f6f42','#a37d46','#7d6340','#b08a4c'),(0,34,-.22),4); D=lib('davis'); rd=random.Random(8)
    for i in range(46):
        x=rd.uniform(1.9,13)*rd.choice((-1,1)); y=rd.uniform(3,40); h_=rd.uniform(12,17); r_=rd.uniform(.14,.26); tube((x,y,-.5),(x+rd.uniform(-.3,.3),y,h_),r_,r_*.55,mat(('#5a4a40','#66564a','#4f443e')[i%3]),None,6)
        if i%2: [ico(rd.uniform(.9,1.7),mat(rd.choice(('#c98a3a','#b56a34','#d9a94a','#8f7a3a'))),None,(x+rd.uniform(-1.6,1.6),y+rd.uniform(-1,1),h_*rd.uniform(.42,.8)),1,.15,(1,1,.7),i*5+k) for k in range(4)]
    for i in range(6): J=D.soldier((0,0,0),0,i); box((.30,.13,.34),mat('#6f6a48'),J['body'],(0,-.20,.24)); D.march(J,lambda t,i=i:((-.55 if i%2 else .55)+.12*math.sin(i*2.1),3.2+i*1.9+1.15*t,0),4.3,i*1.9,False,.36)
    lib('anderson-james').falling(46,((-4,4),(.8,13),(0,7)),3,('#d9a94a','#c98a3a','#b56a34'),.75,.055)
    return lambda t:aim(s.camera,V((-.25+.05*t,-1.7+.30*t,1.30+.04*t)),V((.12,12,1.95)),33,.0)
DESKL=dict(sun=(.45,-.25,.8),sunc='#ffdf9e',sunp=2.4,amb_up='#6f7694',amb_dn='#5a4a48',fog='#2c3048',fogd=0,sky_top='#232a44',sky_hor='#2c3452',sky_bot='#232838',ao=.2)
def s10():   # an empty case; the light moves over it and goes
    s=reset({**STUD,'sun':(-.4,-.7,.55)}); e,m=case(None,True,False); disc(e,(0,.17,0),(0,-1,0),.01,mat('#8f7440'),8); n=28
    for k,c,y in ((1.0,'#93763e',.172),(.93,'#a88a50',.166)): obj('dent',[(k*.92*16*math.sin(a)**3/17,y,k*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))/16) for a in [2*pi*i/n for i in range(n)]],[tuple(range(n))],mat(c),None,e)
    for k,c,y in ((.64,'#93763e',.172),(.57,'#a88a50',.166)): quads([((0,y,1.87),(k,0,0),(0,0,.74+k*.05))],mat(c),e)
    su=s.objects['sun']; on(su,lambda t:setattr(su,'rotation_quaternion',V((-.75+.42*t,-.62,.45)).to_track_quat('Z','Y'))); motes(34,((-2,2),(-2,0),(-1.5,3.5)),4,(.008,.024)); moves(e,None,lambda t:(0,0,.22-.10*t))
    return lambda t:aim(s.camera,V((-.6+.25*t,-10.2+.75*t,1.5)),V((0,0,.35)),41,.0)
def table(look,y=0): return lib('leavey').desk(look)
def laptop(par,loc,rot=0):
    e=empty('laptop',par,loc,(0,0,rot)); D=mat('#3a3d44'); box((.36,.25,.018),D,e,(0,0,.009)); l=empty('lid',e,(0,.125,.018),(-.30,0,0)); box((.36,.012,.24),D,l,(0,0,.12)); quads([((0,-.008,.12),(.165,0,0),(0,0,.105))],mat('#bcd8f0',1.02),l); quads([((-.03,-.010,.19-.022*i),(.11-.03*(i%3),0,0),(0,0,.004)) for i in range(7)],mat('#4a6a8a',1),l); return e
def s11():
    s=reset({**DESKL,'sun':(.5,-.2,.7),'amb_up':'#7f86a8'}); box((8,8,.1),mat('#6a5040'),None,(0,0,-.05)); box((8,.1,5),mat('#5f6c8a'),None,(0,1.9,2)); box((1.5,.05,1.5),mat('#d8d2c4'),None,(-.55,1.84,1.95)); quads([((-.55,1.81,1.95),(.66,0,0),(0,0,.66))],mat('#1c2748',1)); quads([((-.55,1.80,1.95),(.02,0,0),(0,0,.66)),((-.55,1.80,1.95),(.66,0,0),(0,0,.02))],mat('#d8d2c4'))
    box((2.4,.9,.05),mat(WOOD),None,(0,1.0,.76)); [box((.07,.8,.74),mat(WOOD2),None,(x,1.0,.37)) for x in (-1.1,1.1)]; laptop(None,(-.12,1.0,.785)); c,m=case(None,True); c.scale=(.055,)*3; c.location=(.36,1.05,.87); c.rotation_euler=(-.2,0,-.35)
    J=fig('#4f6a86','#4a4f5c',SKF,HRF,loc=(-.12,.32,0),h=1.8); seat(J,.02,-.10); reach(J,'L',(-.10,.42,.16)); reach(J,'R',(.10,.42,.16)); box((.46,.44,.06),mat('#3a3034'),None,(-.12,.26,.42)); box((.42,.05,.40),mat('#3a3034'),None,(-.12,.02,.72)); L=empty('lamp',None,(.72,1.15,.785)); tube((0,0,0),(0,0,.36),.02,.016,mat('#b08a4a'),L,6); loft([ring_z(.32,.17,.17,12),ring_z(.50,.09,.09,12)],mat('#ffdf98',1.03),None,L)
    on(J['head'],lambda t:setattr(J['head'],'rotation_euler',(-.12,0,-.45*ease((t-.4)/.6))))
    return lambda t:aim(s.camera,V((1.05-.12*t,-1.55+.15*t,1.75)),V((.08,1.05,1.10)),33,.0)
def c17(par=None):
    r=empty('c17',par); G,L_,D=mat('#8b949a'),mat('#a2aab0'),mat('#33383e'); loft([ring(q[0],q[1],q[2],q[3] if len(q)>3 else 0,10) for q in ((26,.3,.3,-.4),(25,1.6,1.5,-.2),(22,2.9,2.9),(16,3.4,3.4),(-6,3.4,3.4),(-14,2.6,2.6,.8),(-23,.8,1.0,2.2))],[G,L_],lambda p:0 if p.normal.z>-.2 else 1,r); quads([((sx*1.25,24.2,1.0),(.0,1.0,-.3),(sx*.35,0,.35)) for sx in (1,-1)],D,r)
    for sx in (1,-1):
        wing(sx,1.0,25,8.5,2.6,4.0,-6.0,3.2,1.6,1.1,.25,[G,L_],r); wing(sx,0,9,4.6,2.2,-26,-29,11.4,11.2,.35,.15,[G,L_],r)
        for x,y in ((8,5.0),(15,1.4)): loft([ring(yy,q,q,1.0-.05*x,8) for yy,q in ((y+3,1.25),(y,1.35),(y-2.5,.8))],[L_,D],lambda p:1 if p.normal.y>.9 else 0,r,'engine',(sx*x,0,0))
    obj('fin',[(0,-17,3),(0,-26,2.6),(0,-28.5,11.6),(0,-23,11.8),(.35,-21,3)],[(0,1,2,3),(0,4,2,3)],G,None,r); return r
def s11b():
    s=reset(dict(sun=(-.6,.5,.30),sunc='#ffbf84',sunp=2.8,amb_up='#8f92c0',amb_dn='#8a6470',fog='#e8b295',fogd=1500,sky_top='#4a5a9a',sky_hor='#ffcf9a',sky_bot='#e0a890',ao=2)); terrain(6000,70,620,900,('#8f7a86','#9c8590','#83707e','#e8e0e6'),(0,2200,-900),6); ridge(4600,900,'#a08aa4',4,9000,900,0,-500); ridge(5600,1300,'#b89cac',9,11000,900,0,-500)
    a=c17(); moves(a,lambda t:V((-10+13*t,96+46*t,20+1.5*t)),lambda t:(.03,-.10-.03*t,-.22)); [cloud(26,i,None,(-150+i*75,420+(i%2)*160,-46+(i%3)*8),mat('#ffe0c4')) for i in range(6)]
    return lambda t:aim(s.camera,V((22-4*t,20+10*t,3)),V((-3+11*t,100+46*t,17)),32,.03)
def s12():   # the same minute as the opening, from the ground side
    h=at('s12',HIT1); s=base({**DAWN,'fogd':700},skip=((2,0),(2,1))); X,Y=-4,21; P=lib('pirga')
    e=empty('tgt'); hut(X,Y,0,7.5,11,'#c0a67c','#a39a86',e); B=[]; rd=random.Random(3)
    a,b=V((46,52,60)),V((X+1.2,Y-1,3.8)); r=rocket(); r.scale=(2.4,)*3; along(r,a,b); moves(r,lambda t:a.lerp(b,min(1,max(0,(t-h+.75)/.75)))); on(r,lambda t:setattr(r,'scale',(2.4,)*3 if h-.75<t<h else (.0001,)*3)); Trail(r,(0,-.7,0),10,20,.16,16,(0,-1,.0),4,smoke='#d8cfc4',seglen=.5,on=lambda t:1 if h-.75<t<h else 0)
    M=[mat(c) for c in ('#a39a86','#c0a67c','#8f7a58')]
    for i in range(6):
        for j in range(5): o=box((.95,.62,.12),M[(i+j)%3],None,(X-2.2+i*.98,Y-3.2+j*.66,4.55+.02*(i%2))); on(o,lambda t,o=o:setattr(o,'hide_render',t<h)); B.append(rigid(o,(.47,.30,.05),hold=h-.02,density=.7))
    simulate(B,5,0,[dict(t=h,pos=(X+1.0,Y-2.0,3.2),radius=6,speed=12)])
    P.blast((X+1.0,Y-3.4,3.0),h,.62,(0,-1),1.2); puffs((X+.5,Y-5,1.0),h+.05,44,10,3.2,seed=5,size=(.5,1.3),life=(1.6,3.0))
    return lambda t:aim(s.camera,V((-15+1.0*t,-17+.9*t,4.6+.12*t))+shake(t,(.8*math.exp(-(t-h)*2.8)) if t>h else .02,13),V((-2.6,22,5.6)),43,.0)
def s13():
    s=bunkroom(dict(sun=(-.18,.10,.95),sunc='#ffe0ae',sunp=3.0,amb_up='#7c83a4',amb_dn='#5a5058',fog='#b08c64',fogd=38,sky_top='#d8b88c',sky_hor='#c9a67c',sky_bot='#6a5646',ao=.3)); P=lib('pirga'); rd=random.Random(9); C=mat('#b9a684')
    for i in range(13): a=2*pi*i/13; box((rd.uniform(1.2,2.2),rd.uniform(.9,1.8),.10),C,None,(.0+2.95*math.cos(a),2.0+2.95*math.sin(a),3.0),(rd.uniform(-.12,.12),rd.uniform(-.12,.12),a))
    box((7,2.6,.1),C,None,(0,-2.2,3.05)); P.bed((1.55,2.7,.30),1.15,'#5f6a52').rotation_euler=(.0,.55,1.2)
    for i in range(44): box([rd.uniform(.08,.5),rd.uniform(.06,.3),rd.uniform(.03,.09)],mat(rd.choice(('#a98c62','#8a6f48','#c9b48c'))),None,(rd.uniform(-2.4,2.6),rd.uniform(.5,4.4),.05),(rd.uniform(-.3,.3),rd.uniform(-.3,.3),rd.random()*3))
    bm=mat('#ffe9bf',.9,.07,False); loft([ring_z(0,1.35,1.25,14),ring_z(3.0,1.1,1.0,14)],bm,None,None,'beam',(-.1,2.1,.02)).visible_shadow=False
    J=fig('#c2ab82','#3f4448',SKF,HRF,None,'#c2ab82',loc=(-.25,2.0,0),rot=2.2,h=1.8)
    def f(t):
        k=ease((t-.5)/1.6); pose(J,legL=1.45*k+.05,shinL=-1.50,legR=-.05,shinR=-1.50,body=-1.18+.78*k,head=.25-.25*k); J['root'].location=(-.25,2.0,-.42); q=1-k; reach(J,'L',V((-.24,.10+.02*k,-.02)).lerp(V((-.26,.62,.40)),q) if 0 else V((-.26,.60*q+.22*k,.42*q-.02*k)),(-1,-.3,-.3)); reach(J,'R',V((.26,.60*q+.36*k,.42*q+.02*k)),(1,-.3,-.3))
    on(J['root'],f); [on(J[n],lambda t:None) for n in ('body','head','armL','armR','foreL','foreR','legL','legR','shinL','shinR')]
    lib('leavey').dust(90,((-1.4,1.3),(.8,3.4),(0,3)),3,(.006,.02),('#ffe6b0','#e8c890'),(.05,.02,-.06),.1)
    return lambda t:aim(s.camera,V((-1.25+.12*t,-1.55+.14*t,1.15))+shake(t,.05*math.exp(-t*1.4),9),V((-.12,2.1,1.12)),31,.05*math.exp(-t))
HOSP=dict(sun=(.55,.55,.55),sunc='#fff0d0',sunp=2.5,amb_up='#aebccc',amb_dn='#98907f',fog='#d8dcd4',fogd=0,sky_top='#c8d0cc',sky_hor='#d8dcd4',sky_bot='#b0aea0',ao=.3)
def s14():
    s=reset(HOSP); W=mat('#c9c4ae'); box((9,.1,6),W,None,(0,-2.2,2)); quads([((-4+i*.8,-2.13,2),(.012,0,0),(0,0,3)) for i in range(11)],mat('#b0aa92')); box((1.5,.04,.9),mat('#f4f1e2',1),None,(-1.0,-2.12,1.95)); tube((.75,-1.2,0),(.75,-1.2,2.2),.02,.02,mat('#8a9296'),None,6); box((.17,.07,.26),mat('#dcebf0'),None,(.75,-1.2,2.0)); lib('pirga').bed((0,-.2,.1),pi,'#8fa8b4',frame='#9aa2a6'); box((.74,.22,.5),mat('#f4f0e4'),None,(0,-.75,1.12),(.35,0,0)); b,h=fikebust(('#c2ab82',),False); b.location=(0,-.42,1.02); b.rotation_euler=(.18,0,0)
    on(h,lambda t:setattr(h,'rotation_euler',(-.05,0,.42-.55*ease((t-.15)/.8)))); return lambda t:aim(s.camera,V((-.30+.12*t,2.05-.10*t,1.66)),V((.02,-.4,1.40)),42,.0)
def laid(old,loc,rz=0,k=.10,name=False):
    c,m=case(None,old,True,name); c.scale=(k,)*3; c.rotation_mode='XYZ'; c.rotation_euler=Matrix.Rotation(rz,3,'Z').to_4x4().to_3x3().to_euler(); c.rotation_euler=(Matrix.Rotation(rz,3,'Z')@Matrix.Rotation(-pi/2,3,'X')).to_euler(); c.location=loc; return c,m
def s15():   # his own, new; then the other one
    s=table({**DESKL,'sun':(-.45,.25,.8),'sunp':2.7,'amb_up':'#9a94ac'}); laid(False,(-.22,-.10,.06),.06); laid(True,(.52,.02,.06),-.10); K=lambda t:ease((t-1.75)/1.1); box((.62,.80,.004),mat('#efe8d6'),None,(.95,-.45,.004),(0,0,.3)); motes(20,((-.7,1.0),(-.5,.5),(.05,.7)),2)
    return lambda t:aim(s.camera,V((-.30+.78*K(t),-.80+.04*t+.04*K(t),.86-.03*t)),V((-.21+.72*K(t),-.05+.12*K(t),.03)),36,-.05+.10*K(t))
def face(par,loc,k,skin,hair,coat,seed=0,suit=True):
    """a small flat yearbook portrait, faces +Z. Not a likeness"""
    e=empty('face',par,loc); e.scale=(k,)*3; f=lambda ps,c,z:obj('f',[(x,y,z) for x,y in ps],[tuple(range(len(ps)))],mat(c),None,e); f([(-.42,-.5),(.42,-.5),(.42,.5),(-.42,.5)],('#b9b3a4','#a8a294','#c4beb0')[seed%3],.001); f([(-.36,-.5),(.36,-.5),(.30,-.24),(.10,-.14),(-.10,-.14),(-.30,-.24)],coat,.002); f([(-.09,-.15),(.09,-.15),(0,-.42)],'#eeeae0',.003); f([(-.025,-.19),(.025,-.19),(.03,-.42),(-.03,-.42)],'#4a4644',.004); f([(-.07,-.16),(.07,-.16),(.07,.0),(-.07,.0)],skin,.0045)
    f([(-.15,.10),(-.13,-.02),(-.06,-.10),(.06,-.10),(.13,-.02),(.15,.10),(.14,.26),(-.14,.26)],skin,.005); f([(-.165,.14),(-.15,.29),(-.06,.36),(.09,.35),(.165,.27),(.16,.14),(.125,.22),(.03,.25),(-.12,.23)],hair,.006); [f([(sx*.06-.022,.105),(sx*.06+.022,.105),(sx*.06+.02,.125),(sx*.06-.02,.125)],'#2c2826',.007) for sx in (1,-1)]; [f([(sx*.06-.034,.150),(sx*.06+.034,.150),(sx*.06+.034,.163),(sx*.06-.034,.163)],hair,.007) for sx in (1,-1)]; f([(-.014,.03),(.02,.03),(.006,.10)],'#8f8880',.007); f([(-.045,-.025),(.045,-.025),(.03,-.038),(-.03,-.038)],'#7a706a',.007); return e
def s16():
    s=table({**DESKL,'sun':(-.4,.3,.85),'amb_up':'#a09aae'}); B=empty('book'); box((1.86,1.30,.05),mat('#6a2f34'),B,(0,0,.025)); PG='#eee6d0'
    for sx in (-1,1): box((.88,1.22,.035),mat(PG),B,(sx*.445,0,.065))
    letters('WATERTOWN HIGH SCHOOL',.070,mat('#3a3430'),B,(-.445,.50,.0835),(0,0,0)); letters('1942',.20,mat('#6a2f34'),B,(-.445,.30,.0835),(0,0,0)); face(B,(-.445,-.17,.083),.0001,'#c4bdb0','#3a3634','#55504c'); quads([((-.445,-.02-.075*i,.0835),(.30-.05*(i%3),0,0),(0,.006,0)) for i in range(7)],mat('#a39a8a'))
    for i in range(3):
        for j in range(3): 
            n=i*3+j; me_=(i==1 and j==1); face(B,(.17+j*.275,.40-i*.37,.083),.26,('#cdc6b8','#c2bbad','#d4cdc0')[n%3],('#3a3634','#5a544e','#2e2a28','#77706a')[(n*3+1)%4] if not me_ else '#2a2624',('#55504c','#3f3c3c','#6a645e')[n%3] if not me_ else '#3a3838',n); 
            if not me_: quads([((.17+j*.275,.243-i*.37,.0835),(.075,0,0),(0,.007,0))],mat('#8a8274'))
    letters('CORRADO PICCOLI',.033,mat('#2e2826'),B,(.445,-.128,.0845),(0,0,0)); fr=mat('#d9a02c'); g=empty('mark',B,(.445,.03,.086)); [box((w,h_,.002),fr,g,(x,y,0)) for w,h_,x,y in ((.25,.008,0,.140),(.25,.008,0,-.140),(.008,.288,.121,0),(.008,.288,-.121,0))]; on(g,lambda t:setattr(g,'scale',(1+.5*(1-ease((t-1.1)/.3)),)*3 if t>1.1 else (.0001,)*3))
    pg=empty('turn',B,(0,0,.088)); box((.87,1.21,.003),mat('#e9e0c8'),pg,(.438,0,0)); letters('CLASS OF 1942',.11,mat('#6a2f34'),pg,(.438,.40,-.003),(0,pi,0)); quads([((.438,.24-.075*i,-.003),(.30-.05*(i%3),0,0),(0,.006,0)) for i in range(9)],mat('#a39a8a'),pg); on(pg,lambda t:setattr(pg,'rotation_euler',(0,-pi*.995*ease((t-.38)/.55),0)))
    return lambda t:(lambda k:aim(s.camera,V((.10+.33*k,-1.20+.50*k,1.75-.86*k)),V((.05+.39*k,-.02+.02*k,.05)),36,.03*(1-k)))(ease((t-.55)/1.45))
def s17():
    s=table({**DESKL,'sun':(.45,.3,.8),'amb_up':'#8a86a0'}); p=empty('list',None,(0,0,.004),(0,0,.07)); box((.98,1.36,.006),mat('#f2ead2'),p); quads([((0,.50-.17*i,.004),(.45,0,0),(0,.0025,0)) for i in range(7)],mat('#9ab0c4')); quads([((-.36,0,.0042),(.002,0,0),(0,.67,0))],mat('#d08a84')); letters('PICCOLI',.13,mat('#2f3a5a'),p,(-.02,.575,.0045),(0,0,0))
    for i in range(5):
        letters('315 555-01%02d'%(37+i*13),.115,mat('#2f3a5a'),p,(.05,.40-.17*i,.0045),(0,0,.01*(-1)**i)); t0=.06+.24*i; q=empty('x',p,(-.29,.395-.17*i,.007),(0,0,.03*(-1)**i)); box((1,.017,.002),mat('#c0332a'),q,(.5,0,0)); on(q,lambda t,q=q,t0=t0:setattr(q,'scale',(max(.0001,.70*ease((t-t0)/.16)),1,1)))
    f,fs=lib('leavey').hand(None,(0,0,.1),(-.35,0,.55),SKF,'#4f6a86',2.0); lib('leavey').grip(fs,.55); pn=empty('pen'); tube((0,0,0),(.10,-.16,.30),.012,.016,mat('#b0322a'),pn,6); tube((0,0,-.0),(-.006,.01,-.02),.012,.002,mat('#2a2220'),pn,6)
    def fn(t): i=max(0,min(4,int((t-.0)/.24))); u=ease((t-.06-.24*i)/.16); w=p.matrix_world@V((-.29+.70*u,.395-.17*i,.02)); pn.location=w; f.location=w+V((.17,-.30,.12))
    on(pn,fn); on(f,lambda t:None); return lambda t:aim(s.camera,V((.05,-1.12+.03*t,1.72-.08*t)),V((.02,.10,.0)),37,.02)
SNOWD=dict(sun=(-.55,-.35,.42),sunc='#ffe2c0',sunp=2.1,amb_up='#a3b8e0',amb_dn='#8f9cc0',fog='#d3dcec',fogd=80,sky_top='#8aa4d0',sky_hor='#f6e4da',sky_bot='#d3dcec',ao=.4)
def coatman(loc,rot,coat='#3f4c66',pants='#3f4450',skin=SKF,hair=HRF,h=1.8,hat='#6b3f3a'):
    J=fig(coat,pants,skin,hair,None,coat,loc=loc,rot=rot,h=h); loft([ring_z(-.30,.225,.175),ring_z(.02,.205,.155)],mat(coat),None,J['body']); loft([ring_z(.47,.125,.115),ring_z(.60,.105,.105)],mat('#a8605a'),None,J['body'])
    if hat: loft([ring_z(.03,.142,.155),ring_z(.11,.140,.152),ring_z(.17,.08,.09)],mat(hat),None,J['head'])
    pose(J,armL=.05,armR=.05,foreL=.15,foreR=.15); return J
def bare_tree(x,y,h,seed):
    rd=random.Random(seed); M=mat('#5b4c4a'); tube((x,y,-.3),(x,y,h*.55),h*.028,h*.018,M,None,6)
    for i in range(7): a=rd.uniform(0,2*pi); z=h*rd.uniform(.3,.55); q=V((x+math.cos(a)*h*.24,y+math.sin(a)*h*.24,z+h*rd.uniform(.18,.36))); tube((x,y,z),q,h*.012,h*.006,M,None,4); [tube(q.lerp(V((x,y,z)),.45),q+V((rd.uniform(-1,1),rd.uniform(-1,1),rd.uniform(.4,1)))*h*.11,h*.006,h*.003,M,None,4) for _ in range(2)]
def snowfall(n,bx,seed=1): lib('leavey').dust(n,bx,seed,(.010,.026),('#ffffff','#f1f6ff'),(-.25,.05,0),1.0)
def stone(x,y,w=.7,h=1.0,col='#9a9ca4',rot=0,name=None,seed=0):
    e=empty('stone',None,(x,y,0),(0,0,rot)); P=[(-w/2,0),(w/2,0),(w/2,h*.78),(w*.36,h*.94),(0,h),(-w*.36,h*.94),(-w/2,h*.78)]; loft([[(a,-.11,b) for a,b in P],[(a,.11,b) for a,b in P]],mat(col),None,e); box((w+.22,.42,.16),mat(col),e,(0,0,.06)); c=[(a*1.03,b) for a,b in P[2:]]; loft([[(a,-.13,b+.005) for a,b in c]+[(a,-.13,b+.055) for a,b in reversed(c)],[(a,.13,b+.005) for a,b in c]+[(a,.13,b+.055) for a,b in reversed(c)]],mat('#f4f8fd'),None,e)
    if name: letters(name,.21,mat('#4a4c56'),e,(0,-.118,h*.52)); quads([((0,-.118,h*.36),(.30,0,0),(0,0,.007))],mat('#4a4c56'),e); quads([((0,-.118,h*.74),(.014,0,0),(0,0,.075)),((0,-.118,h*.76),(.045,0,0),(0,0,.013))],mat('#4a4c56'),e)
    return e
def snowland(look,s0=None): s=reset(look); terrain(300,44,.30,13,('#eef3fb','#e3ebf7','#f7fafe'),(0,60,-.24),3); return s
def s18():
    s=snowland(SNOWD); rd=random.Random(5); stone(-.05,4.0,1.25,1.15,'#a5a0a0',.05,'PICCOLI')
    for i in range(26): x,y=(i%6-2.6)*2.5+rd.uniform(-.3,.3),6.6+(i//6)*2.9+rd.uniform(-.2,.2); stone(x,y,rd.uniform(.55,.95),rd.uniform(.65,1.25),rd.choice(('#9a9ca4','#a8a29c','#8c909c')),rd.uniform(-.06,.06))
    [bare_tree(x,y,h,i) for i,(x,y,h) in enumerate(((-5,12,8),(5.5,10,9),(-2,21,9),(8,20,10),(-9,20,10)))]; ridge(120,14,'#9fb0cc',3,500,40,0,-4)
    A=coatman((1.15,5.0,0),2.75); B=coatman((1.85,5.15,0),2.45,'#6b6048','#4a463e','#d79c74','#b9b2a8',1.72,'#4f5a48'); reach(B,'R',(-.05,.52,.12),(1,-.3,-.6)); on(A['head'],lambda t:setattr(A['head'],'rotation_euler',(-.22,0,.18))); pose(B,head=(-.12,0,.2)); snowfall(80,((-3.5,3.5),(1,10),(0,5)),2)
    return lambda t:aim(s.camera,V((-.95+.12*t,-.6+.45*ease(t/2),2.9-.75*ease(t/1.9))),V((.42,4.6,.98)),34,.0)
def church(par=None):
    e=empty('church',par); W,R_,T_=mat('#a8604e'),mat('#f1f5fb'),mat('#d9cdb8'); box((9,18,6),W,e,(0,9,3)); loft([[(-5,-.3,6),(5,-.3,6),(5,18.3,6),(-5,18.3,6)],[(-.05,-.3,10.4),(.05,-.3,10.4),(.05,18.3,10.4),(-.05,18.3,10.4)]],[R_,W],lambda p:1 if p.normal.y<-.5 else 0,e); box((3.4,3.4,13),W,e,(0,-.8,6.5)); box((3.8,3.8,.4),T_,e,(0,-.8,13)); loft([ring_z(13.2,2.3,2.3,4),ring_z(19.5,.06,.06,4)],mat('#6a7488'),None,e,'spire',(0,-.8,0)); quads([((0,-.8,20.2),(.05,0,0),(0,0,.8)),((0,-.81,20.4),(.4,0,0),(0,0,.05))],mat('#d9b45a'),e)
    GL=mat('#ffc868',1.05); disc(e,(0,-2.53,8.2),(0,-1,0),1.05,T_,18); disc(e,(0,-2.56,8.2),(0,-1,0),.86,GL,18); quads([((0,-2.58,8.2),(math.cos(a)*.86,0,math.sin(a)*.86),(-math.sin(a)*.03,0,math.cos(a)*.03)) for a in (0,pi/3,2*pi/3)],T_,e)
    ar=lambda x,y,z,w,h,m:obj('arch',[(x+a*w,y,z+b*h) for a,b in ((-1,0),(1,0),(1,.68),(.62,.90),(0,1.0),(-.62,.90),(-1,.68))],[tuple(range(7))],m,None,e); ar(0,-2.54,.3,1.12,3.5,T_); ar(0,-2.57,.3,.92,3.2,mat('#5d3a2a')); quads([((0,-2.60,1.8),(.02,0,0),(0,0,1.45))],mat('#3a241a'),e); [ar(sx*3.2,-.03,1.9,.5,2.7,GL) for sx in (1,-1)]
    for i in range(3): box((4.4-i*.7,.45,.15),mat('#e9eef6'),e,(0,-3.55+i*.42,.07+i*.13))
    return e
def s18b():
    s=snowland({**SNOWD,'sun':(-.5,-.55,.30),'sunc':'#ffc896','sky_top':'#5f74ac','sky_hor':'#ffd2b0','fog':'#e0cbd0','amb_up':'#8f9fd0','fogd':110}); c=church(); c.location=(.5,15,0); [bare_tree(x,y,h,i) for i,(x,y,h) in enumerate(((-6.5,15,9),(8,14,9),(-9,24,11),(11,24,11)))]; box((1.9,16,.05),mat('#c9d2e2'),None,(.5,3.5,.03)); ridge(120,16,'#a99fc0',3,500,40,0,-4)
    J=coatman((0,0,0),0); lib('davis').march(J,lambda t:(.42,4.0+1.35*t,.04),5.0,0,amp=.34); snowfall(90,((-4,4),(0,12),(0,8)),2); return lambda t:aim(s.camera,V((-.35+.1*t,-2.6+.9*t,1.35)),V((.45,15,6.6)),30,.0)
def nun():
    b,h=bust(None,shirt='#2b2d38',tie=None,hair='#e9e6de',hat=None,chev=0,skin='#e6b795'); [bpy.data.objects.remove(o) for o in list(b.children) if o.name.startswith(('collar','box'))]; b.scale=(.86,.9,.9); W,K=mat('#f4f1e8'),mat('#23252f')
    loft([[(x,y*.95-.0,z) for x,y,z in ring_z(zz,w,d,12)] for zz,w,d in ((.06,.345,.215),(.16,.27,.20),(.24,.17,.165))],W,None,b)
    vs=[]; A=[(-1.0+2.0*i/12) for i in range(13)]; prof=((.36,.172,.182,.02),(.44,.150,.165,.0),(.485,.06,.08,-.03))
    # veil: a hood round the back of the head that falls to the shoulders
    rows=[(-.30,.30,.25,-.06),(-.06,.245,.225,-.04),(.10,.195,.205,-.02),(.24,.182,.198,-.012),(.35,.172,.188,-.008),(.42,.135,.150,-.01),(.455,.05,.06,-.02)]
    for zz,w,d,oy in rows:
        for a in A: th=-pi/2+a*(2.15 if zz<.34 else 2.25); vs.append((w*math.cos(th),d*math.sin(th)+oy,zz))
    n=13; o=obj('veil',vs,[(k*n+i,k*n+i+1,(k+1)*n+i+1,(k+1)*n+i) for k in range(len(rows)-1) for i in range(n-1)]+[tuple((len(rows)-1)*n+i for i in range(n))],K,None,h)
    bd=[]; 
    for zz,w,d in ((.285,.158,.176),(.335,.150,.168)):
        for i in range(13): th=pi*(-.06+1.12*i/12); bd.append((w*math.cos(th),d*math.sin(th),zz))
    obj('band',bd,[(i,i+1,13+i+1,13+i) for i in range(12)],W,None,h)
    loft([ring_z(.300,.156,.172,14),ring_z(.365,.152,.168,14),ring_z(.41,.125,.142,14),ring_z(.437,.05,.06,14)],W,None,h)
    G=mat('#8a8f98')
    for sx in (1,-1): [tube((sx*.060+.040*math.cos(a),.196,.190+.032*math.sin(a)),(sx*.060+.040*math.cos(a+pi/4),.196,.190+.032*math.sin(a+pi/4)),.0035,.0035,G,h,4) for a in [i*pi/4 for i in range(8)]]; tube((sx*.10,.196,.195),(sx*.168,.03,.20),.0035,.0035,G,h,4)
    tube((-.022,.196,.20),(.022,.196,.20),.0035,.0035,G,h,4); quads([((0,.215,-.10),(.012,0,0),(0,0,.075)),((0,.216,-.075),(.042,0,0),(0,0,.012))],mat('#d9c27a'),b); return b,h
def deskphone(par=None,loc=(0,0,0),rot=0,k=1):
    e=empty('phone',par,loc,(0,0,rot)); e.scale=(k,)*3; D,D2=mat('#d8d0bc'),mat('#c4bba4'); loft([[(-.11,-.12,0),(.11,-.12,0),(.11,.12,0),(-.11,.12,0)],[(-.105,-.115,.03),(.105,-.115,.03),(.105,.115,.075),(-.105,.115,.075)]],D,None,e); pd=empty('pad',e,(.035,-.03,.052),(.19,0,0)); [box((.024,.018,.008),mat('#f7f3e6'),pd,(-.034+.034*c,.045-.027*r_,.003)) for c in range(3) for r_ in range(4)]
    [box((.05,.035,.022),D2,e,(-.072,y,z)) for y,z in ((.078,.080),(-.078,.048))]; hs=empty('hs',e,(-.072,0,.085),(.19,0,0)); loft([[(x,-.115,z) for x,z in ((-.024,-.01),(.024,-.01),(.022,.018),(-.022,.018))],[(x,-.065,z) for x,z in ((-.024,-.008),(.024,-.008),(.020,.024),(-.020,.024))],[(x,0,z) for x,z in ((-.017,.012),(.017,.012),(.015,.034),(-.015,.034))],[(x,.065,z) for x,z in ((-.024,-.008),(.024,-.008),(.020,.024),(-.020,.024))],[(x,.115,z) for x,z in ((-.024,-.01),(.024,-.01),(.022,.018),(-.022,.018))]],D,None,hs); return e,hs
def s19():
    s=reset(dict(sun=(.55,.60,.50),sunc='#ffe0ae',sunp=2.5,amb_up='#9a94b4',amb_dn='#7a665c',fog='#6a5a5c',fogd=0,sky_top='#4a4458',sky_hor='#6a5a5c',sky_bot='#4a3e40',ao=.3)); box((9,.1,6),mat('#8f7a6a'),None,(0,-2.4,2)); C=('#c9503f','#e0a43a','#4a7fb5','#5a9a6a','#8a5aa0','#e8d9a0'); rd=random.Random(3)
    for cx in (-1.15,.95):
        box((1.02,.06,2.5),mat('#4a3e3a'),None,(cx,-2.36,1.75)); fr=empty('win',None,(cx,-2.31,.62))
        for j in range(9):
            for i in range(4): x0,z0=-.46+.23*i,.02+.25*j; quads([((x0+.115,0,z0+.115),(.104,0,0),(0,0,.112))],mat(C[(i*3+j*2+(j==4)*1+rd.randrange(2))%6],1.0),fr)
    b,h=nun(); K=lambda t:ease((t-1.9)/1.0); on(h,lambda t:setattr(h,'rotation_euler',(-.02+.05*ease((t-3.0)/.3)*(1-ease((t-3.35)/.4)),0,.40-.42*ease((t-1.95)/.7)))); on(b,lambda t:setattr(b,'location',(0,0,.62+.005*math.sin(t*1.8)))); motes(40,((-1.2,1.2),(-1.5,.8),(.6,1.9)),5)
    return lambda t:aim(s.camera,V((-.42+.10*t-.06*K(t),2.95-.12*t-.80*K(t),1.20-.02*K(t))),V((.02,0,.98+.06*K(t))),40,.0)
def s20():   # the phone. Nothing else moves
    s=table({**DESKL,'sun':(-.45,.25,.8),'sunc':'#ffe2b4','amb_up':'#948eac'}); e,hs=deskphone(None,(.02,.02,.0),.22,3.0); f,fs=lib('leavey').hand(None,(0,0,1),(0,0,0),'#e6b795','#2b2d38',2.0); lib('leavey').grip(fs,.55); [disc(None,(-.95+.02*i,.42,.012+.012*i),(0,0,1),.10,mat('#d9c27a'),4) for i in range(0)]
    box((.62,.44,.03),mat('#4a2f34'),None,(.78,-.42,.015),(0,0,-.35)); box((.58,.40,.034),mat('#efe6d0'),None,(.78,-.42,.016),(0,0,-.35)); q=empty('x',None,(.78,-.42,.04),(0,0,-.35)); quads([((0,.12-.06*i,0),(.2-.03*(i%2),0,0),(0,.004,0)) for i in range(5)],mat('#8a8076'),q); M0=None
    cord=lib('leavey').leash(lambda t:e.matrix_world@V((-.10,-.10,.02)),lambda t:hs.matrix_world@V((0,-.118,0)),1.25,.012,'#c4bba4',60,.0,.5)
    z0=hs.location.copy()
    def fn(t):
        a=ease((t-.15)/.45); u=ease((t-.72)/.85); hs.location=z0+V((-.03*u,-.04*u,.36*u)); hs.rotation_euler=(.19-.35*u,-.25*u,0); bpy.context.view_layer.update(); p=hs.matrix_world@V((.0,-.005,.045)); f.location=p+V((.30,-.42,.35))*(1-a)+V((.10,-.02,.03)); f.rotation_euler=(-.30-.25*u,0,1.15)
    on(hs,fn); on(f,lambda t:None); return lambda t:aim(s.camera,V((.25-.03*t,-1.25+.04*t,1.12)),V((-.0,.02,.24)),36,.0)
AUG=dict(sun=(-.5,-.55,.6),sunc='#fff0cc',sunp=2.9,amb_up='#a4c0ea',amb_dn='#a08e78',fog='#e6ead8',fogd=380,sky_top='#4f97dc',sky_hor='#f3eed2',sky_bot='#dfe0c8',ao=.8)
def s21():
    s=reset(AUG); terrain(300,30,.1,14,('#7fa858','#8ab262','#75a050'),(0,60,-.12),3); box((60,5,.06),mat('#8f8c8a'),None,(0,2.2,.0)); box((60,1.6,.12),mat('#d8cfbc'),None,(0,6.0,.03)); box((2.2,5,.10),mat('#d8cfbc'),None,(0,8.2,.03)); b=empty('club',None,(0,11,0)); box((13,9,4.4),mat('#c98a68'),b,(0,4.5,2.2)); box((13.5,9.5,.4),mat('#efe6d2'),b,(0,4.5,4.5)); box((2.6,1.6,.2),mat('#efe6d2'),b,(0,-.7,2.95)); [tube((x,-1.35,0),(x,-1.35,2.9),.09,.09,mat('#efe6d2'),b,8) for x in (-1.15,1.15)]; quads([((0,-.03,1.2),(.85,0,0),(0,0,1.2))],mat('#4a3a34'),b); quads([((x,-.03,1.9),(1.1,0,0),(0,0,.75)) for x in (-4.0,4.0)],mat('#5a7484'),b); quads([((x,-.05,1.9),(.03,0,0),(0,0,.75)) for x in (-4.0,4.0)],mat('#efe6d2'),b)
    box((6.4,.1,.62),mat('#2f4a72'),b,(0,-.10,3.72)); letters('CIVIC ASSOCIATION',.42,mat('#f7f0dc'),b,(0,-.17,3.72)); [flag_us(None,(x,9.4,2.5),1.35,.8,seed=i) for i,x in enumerate((-2.9,2.0))]; [tube((x,9.4,0),(x,9.4,3.4),.03,.025,mat('#e9e6da'),None,6) for x in (-2.9,2.0)]
    [tree((x,y,0),h_,i,('#4f8a3f','#5f9a48','#457a38')) for i,(x,y,h_) in enumerate(((-9,13,8),(9.5,14,9),(-12,24,11),(12,25,12),(-4,27,11),(5,28,12)))]; A=lib('anderson-james')
    for i,(x,y,k) in enumerate(((-.55,3.6,0),(.25,3.1,1),(-3.6,5.6,2),(-4.4,5.9,3),(3.4,5.8,4),(.75,6.6,6),(-.35,7.1,8),(4.2,6.1,10))):
        side=1 if x<-2 else -1 if x>2 else 0; J=fig(('#7f96ac','#b5665a','#d8cdb8','#6f8f78','#c9b27c','#8a6f96','#5b6f8f','#d8a08a')[i],('#4a4f5c','#6b5a4a','#39404f')[i%3],('#e0ab86','#d79c74','#e8b892')[i%3],('#b9b2a8','#4a3222','#d6d0c6','#6b4a30')[i%4],h=(1.75,1.62,1.7,1.78,1.6,1.2,1.74,1.66)[i]); J['root'].rotation_euler=(0,0,-side*pi/2); lib('davis').march(J,(lambda t,x=x,y=y,sd=side:(x+sd*.95*t,y+(0 if sd else .95*t),.06)),4.4,i*1.3,amp=.30)
    return lambda t:aim(s.camera,V((-2.6+.45*t,-3.6+.35*t,1.75+.10*t)),V((.1,11,3.05)),30,.0)
HALL=dict(sun=(-.45,-.55,.7),sunc='#ffe6b8',sunp=2.4,amb_up='#b4aebc',amb_dn='#94785f',fog='#b09478',fogd=0,sky_top='#c4a888',sky_hor='#b09478',sky_bot='#8a7058',ao=.3)
def hall(look=HALL):
    s=reset(look); box((14,14,.1),mat('#a5764c'),None,(0,3,-.05)); box((14,.1,5),mat('#d9c39c'),None,(0,8,2.5)); box((14,.12,1.1),mat('#94663f'),None,(0,7.95,.55)); quads([((x,7.92,2.5),(.8,0,0),(0,0,.9)) for x in (-3.6,3.6)],mat('#dcecf4',1)); [quads([((x,7.90,2.5),(.03,0,0),(0,0,.9)),((x,7.90,2.5),(.8,0,0),(0,0,.03))],mat('#efe6d2')) for x in (-3.6,3.6)]
    cs=('#b02a30','#f4ecdc','#2f4a86'); Q=[[],[],[]]
    for i in range(33): x=-5.6+i*.35; z=3.72-.32*math.sin(pi*((i%8.25)/8.25)); obj('pen',[(x-.13,7.7,z),(x+.13,7.7,z),(x,7.7,z-.34)],[(0,1,2)],mat(cs[i%3]))
    return s
def showcase(loc,k=1,par=None):
    """a small glass display case with the medal in the middle, open to the front of the room"""
    e=empty('show',par,loc); e.scale=(k,)*3; W=mat('#6b4028'); box((1.10,.40,.07),W,e,(0,0,.035)); box((1.02,.03,.80),mat('#2f3a5a'),e,(0,.15,.46)); 
    for x in (-.53,.53): box((.045,.36,.84),W,e,(x,0,.47))
    box((1.10,.40,.05),W,e,(0,0,.90)); m=empty('m',e,(0,.05,.36)); m.scale=(.165,)*3; medal(m,False,False); 
    bs=empty('bs',e,(-.32,.08,.36)); lib('hackford').star_(bs,.10,.042,-.0,-.03,mat('#b5763c')); lib('hackford').ribbon(bs,((.42,'#b02a30'),(.05,'#f4efe6'),(.06,'#27408c'),(.05,'#f4efe6'),(.42,'#b02a30')),.11,.055,.17)
    for o in bs.children:
        if o.name.startswith('box'): o.scale=(1,.3,1)
    cb=empty('cib',e,(.32,.10,.45)); box((.26,.02,.075),mat('#c9ccd0'),cb); box((.24,.024,.058),mat('#3a5f9a'),cb); box((.17,.028,.010),mat('#e9ebee'),cb,(-.0,0,0)); box((.05,.028,.018),mat('#e9ebee'),cb,(-.07,0,-.004)); [tube((.135*math.cos(a),0,.075*math.sin(a)),(.135*math.cos(a+.35),0,.075*math.sin(a+.35)),.010,.010,mat('#c9ccd0'),cb,5) for a in [pi*1.02+.32*i for i in range(9)]]
    box((.42,.02,.075),mat('#d9b45a'),e,(0,-.12,.115),(-.5,0,0)); letters('PVT. CORRADO A.G. PICCOLI',.032,mat('#2a2220'),e,(0,-.134,.118),(pi/2-.5,0,0)); return e
def s22():
    s=hall(); box((2.4,.9,.06),mat('#efe8d8'),None,(0,1.25,.80)); box((2.36,.86,.78),mat('#efe8d8'),None,(0,1.25,.39)); sh=showcase((.30,1.2,.83),.78); rd=random.Random(4); P=[]
    for r_ in range(4):
        for i in range(8+r_): P.append(((i-(7+r_)/2)*.62+rd.uniform(-.08,.08),2.9+r_*.85+rd.uniform(-.12,.12)))
    for i,(x,y) in enumerate(P):
        if x<-.35 and y<3.5: continue
        kid=i in (3,12); J=fig(('#7f96ac','#b5665a','#d8cdb8','#6f8f78','#c9b27c','#8a6f96','#5b6f8f','#d8a08a','#e6ddc8')[(i*5)%9],('#4a4f5c','#6b5a4a','#39404f')[i%3],('#e0ab86','#d79c74','#e8b892')[i%3],('#b9b2a8','#4a3222','#d6d0c6','#6b4a30','#2e2420')[(i*3)%5],loc=(x,y,0),rot=pi+x*.10,h=1.18 if kid else rd.uniform(1.58,1.84)); 
        if (i*3)%4==1: ico(.155,mat(('#b9b2a8','#4a3222','#d6d0c6','#6b4a30','#2e2420')[(i*3)%5]),J['head'],(0,-.05,-.03),2,scale=(1.08,.95,1.2))
        if y<3.9:
            def cl(t,J=J,i=i): q=.5+.5*math.sin(t*(15+i%4)+i*2); [reach(J,S,((1 if S=='R' else -1)*(.03+.09*q),.32,.34),((1 if S=='R' else -1),-.3,-.8)) for S in 'LR']; J['body'].location=(0,0,.95+.006*math.sin(t*5+i))
            on(J['body'],cl); [on(J[n],lambda t:None) for n in ('armL','armR','foreL','foreR')]
    F=lib('leavey').trooper(ACU,'#7f8577',SKF,HRF,1.80,(-.98,1.75,0),-pi/2-.45,3,gear=False,arms=None); on(F['head'],lambda t:setattr(F['head'],'rotation_euler',(-.10,0,.0)))
    return lambda t:aim(s.camera,V((.75-.22*t,-2.9+.22*t,1.80+.05*t)),V((-.12,2.6,1.40)),33,.0)
def s23():
    s=hall({**HALL,'sun':(-.40,-.75,.55)}); box((2.8,1.2,.06),mat('#efe8d8'),None,(0,.1,.80)); showcase((0,0,.83)); rd=random.Random(2)
    for i in range(9): folk(i+20,((i-4)*.62,2.6+(i%2)*.6,0),pi)
    motes(24,((-.8,.8),(-.8,.3),(.9,1.8)),6); return lambda t:aim(s.camera,V((-.38+.16*t,-2.35+.34*t,1.52-.04*t)),V((0,0,1.30)),36,.0)
def s24():
    s=reset({**STUD,'sun':(-.45,-.6,.6),'fog':'#2a2430','fogd':46}); a,m=case(None,False); ks=[o for o in a.children_recursive if o.type=='MESH']; bpy.context.view_layer.update(); src=merge(ks,'medalcase'); src.location=(0,-300,0); rd=random.Random(3)
    for j in range(13):
        for i in range(-4,5):
            x,y=i*3.5+(j%2)*1.75,j*5.0; o=inst(src,(x,y,0),(-.10,0,0)); t0=.05+.10*j+.03*abs(i); on(o,lambda t,o=o,x=x,y=y,t0=t0:(setattr(o,'location',(x,y,-2.2*(1-ease((t-t0+.35)/.4)))),setattr(o,'scale',(max(.001,ease((t-t0+.35)/.35)),)*3)))
    box((200,300,.1),mat('#3a3042'),None,(0,80,-1.7)); return lambda t:aim(s.camera,V((-1.2+.5*t,-14.5+2.3*t,6.2+.5*t)),V((.4,14+2*t,1.6)),33,.0)
def s25():   # the dresser from the opening. This time someone picks the medal up
    s,c=bedroom({**ROOM,'sunc':'#ffd7a0','sun':(-.6,-.5,.5)}); motes(26,((-.9,.9),(-.8,.6),(.9,2.0))); d,_=case(None,False); d.scale=(.082,)*3; d.location=(.36,.36,1.155); d.rotation_euler=(-.22,0,-.12); f,fs=lib('leavey').hand(None,(0,0,0),(0,0,0),SKF,'#4f6a86',1.5); lib('leavey').grip(fs,.55); p0=c.location.copy()
    def fn(t): a=ease((t-.15)/.65); u=ease((t-.95)/1.0); c.location=p0+V((-.16*u,-.32*u,.30*u)); c.rotation_euler=(-.22-.25*u,-.1*u,.12*u); f.location=c.location+V((-.17,-.10,.0))+V((-.55,-.55,-.10))*(1-a); f.rotation_euler=(.1,.9,-.55)
    on(c,fn); on(f,lambda t:None); return lambda t:aim(s.camera,V((.30-.05*t,-1.62+.05*t,1.52)),V((.05,.35,1.24)),36,.0)
def s25b():
    s=reset(dict(sun=(.30,.80,.26),sunc='#ffbc7c',sunp=2.8,amb_up='#9a90c4',amb_dn='#8a6a68',fog='#f4b98c',fogd=230,sky_top='#5561a6',sky_hor='#ffd09a',sky_bot='#f4b98c',ao=.4)); A=lib('anderson-james'); terrain(400,40,.5,18,('#7f8f56','#8c9a5e','#74834e'),(0,120,-.5),4); ridge(210,26,'#8a78a0',3,900,80,0,-6); ridge(330,50,'#a48cac',6,1300,100,0,-6)
    q=V((.10,1,.16)); disc(None,q*400,-q,30,mat('#ffd39c',1,1,False),32).visible_shadow=False; disc(None,q*395,-q,22,mat('#fff0c8',1.05,1,False),32).visible_shadow=False
    h=lib('anderson-james').house((-3.4,17,0),.12,'#e6dcc8','#7a5a5a'); quads([((x,-3.62,1.75),(.70,0,0),(0,0,.5)) for x in (-2.9,2.9)],mat('#ffd070',1.08),h); quads([((0,-3.62,1.5),(.5,0,0),(0,0,1.05))],mat('#ffd98a',1.08),h); strip(lambda y:-.15-.012*max(0,y-4)**2 if y<12 else -.92-.2*(y-12),-6,12.6,.7,.75,.03,mat('#cdb492')); [tree((x,y,-.2),z,i,('#5f7a46','#6d8850','#53703e')) for i,(x,y,z) in enumerate(((7,17,8),(10,26,11),(-13,22,10),(4,34,10),(-16,34,12)))]; [box((.09,.06,1.0),mat('#efe6d6'),None,(1.6+i*.5,11.5,.45)) for i in range(16)]; box((8,.05,.08),mat('#efe6d6'),None,(5.4,11.5,.7))
    J=lib('leavey').trooper(ACU,'#7f8577',SKF,HRF,1.8,(0,0,0),0,3,gear=False,arms=None); lib('leavey').cover8(J['head'],ACU,.055,.92); c,m=case(None,True); c.scale=(.075,)*3
    path=lambda t:V((-.12-.012*max(0,(3.2+1.05*t)-4)**2,3.2+1.05*t,.04)); L=lib('leavey')
    def fn(t): J['root'].location=path(t); J['root'].rotation_euler=(0,0,.05+.03*t); L.pwalk(J,t,1.05,0,arms=False); pose(J,armL=.32*math.sin(2*pi*1.05/1.42*t),foreL=.25); reach(J,'R',(.30,.10,.02),(1,-.8,-.4)); bpy.context.view_layer.update(); w=J['foreR'].matrix_world@V((0,0,-.33)); c.location=w+V((.03,.02,-.10)); c.rotation_euler=(0,0,.05)
    L.pjoin(J,fn); on(c,lambda t:None); return lambda t:aim(s.camera,V((.75-.05*t,-1.6+.55*t,1.45+.10*t)),V((-.75,10,2.05)),32,.0)
COUNT_SHOTS=()
LABELS=[(0,2.3,['TRUE STORY'],285),(6.1,9.1,['CAPT. ZACHARIAH FIKE','VERMONT NATIONAL GUARD'],1465),(19.5,21.1,['WATERTOWN, NEW YORK'],285),(21.4,25.1,['VOSGES, FRANCE','OCTOBER 1944'],285),(31.8,34.9,['SEPTEMBER 11, 2010','BAGRAM AIRFIELD, AFGHANISTAN'],285),(57.55,60.4,['AUGUST 7, 2011','WATERTOWN, NEW YORK'],285),(71.1,73.8,['PVT. CORRADO PICCOLI, 1944','CAPT. ZACHARIAH FIKE, 2010'],1465)]
SOURCE=(70.9,'SOURCE: NATIONAL PURPLE HEART HONOR MISSION')
HITS=[(HIT1,3)]
FLASHES=[(HIT1,.12)]
INSERTS=[(25.35,28.1,'years',dict(points=[(1944,'KILLED'),(2009,'FOUND 65 YEARS LATER')],at=1)),(65.95,68.5,'number',dict(to=400,label='AND MORE BY 2018'))]
def _lean(f):   # same picture, less render time
    def g(): c=f(); lean(); return c
    return g
for _n in T:
    if _n!='s10': globals()[_n]=_lean(globals()[_n])
