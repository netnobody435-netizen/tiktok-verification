"""Angelo Durante: a scrapbook that stops, and the pages that were missing."""
import random
from lp import *
SLUG='durante'; FPS=30; END=75.0; PCT=67; REAL=True
VOICE='am_michael'; SPEED=1.19
SAY={'1942':'nineteen forty-two','1943':'nineteen forty-three','1945':'nineteen forty-five'}
L=[
("s01","Tiger tanks. On his battalion's first day in battle.",0.35),
("s02","You won't find it in his sister's scrapbook.",0.5),
("s03","Angelo Durante, from Brooklyn. In 1942, he joins the Army.",0.4),
("s04","At Camp Croft, he learns the rifle, and the machine gun.",0.3),
("s05","He even learns to shoot at planes.",0.4),
("s06","His sister Virginia saves it all, page by page.",0.4),
("s07","Then he ships out. And her pages stop.",0.55),
("s08","This is what comes next.",0.45),
("s09","July 10, 1943. Sicily. Rough seas scatter his regiment over ten miles.",0.4),
("s10","That same day, seventeen Tigers come.",0.55),
("s11","They run right over his battalion.",0.85),
("s12","Its commander is captured, with many of his men.",0.5),
("s13","Angelo fights on. One week later, he's shot. In the toe.",0.4),
("s14","He heals. And he goes back.",0.45),
("s15","But how long can one man's luck last?",0.6),
("s16","October. Italy. Rain, mud, and German guns.",0.6),
("s17","This time, it's a shell.",1.75),
("s18","The fragments hit his left leg.",0.6),
("s19","He heals again. And now, the Army gives him a desk.",0.35),
("s20","He's a clerk, for men who fix trucks and guns.",0.45),
("s21","A Bronze Star. And a Purple Heart, with an oak leaf for wound number two.",0.5),
("s22","Summer, 1945. He comes home.",0.45),
("s23","His grandson keeps his medals behind glass.",0.6),
("s24","Virginia's scrapbook stops before the war.",0.45),
("s25","His story doesn't.",1.75),
]
T={}
T={'s01':(0,1.25),'s01b':(1.25,3.25),'s02':(3.25,5.5),'s03':(5.5,7.65),'s03b':(7.65,10.45),'s04':(10.45,12.3),'s04b':(12.3,13.7),'s05':(13.7,15.75),'s06':(15.75,17.5),'s06b':(17.5,19.2),'s07':(19.2,20.45),'s07b':(20.45,21.75),'s08':(21.75,23.4),
   's09':(23.4,25.6),'s09b':(25.6,27.4),'s09c':(27.4,29.5),'s10':(29.5,32.1),'s11':(32.1,33.75),'s11b':(33.75,34.75),'s12':(34.75,37.65),'s13':(37.65,39.3),'s13b':(39.3,41.4),'s14':(41.4,43.05),'s15':(43.05,45.6),
   's16':(45.6,47.3),'s16b':(47.3,49.2),'s17':(49.2,51.45),'s17b':(51.45,52.7),'s18':(52.7,54.1),'s19':(54.1,55.5),'s19b':(55.5,57.3),'s20':(57.3,60.15),'s21':(60.15,61.35),'s21b':(61.35,64.5),'s22':(64.5,67.35),'s23':(67.35,70.35),'s24':(70.35,72.75),'s25':(72.75,75.0)}
HIT1=34.28; SHOT=39.95; HIT3=50.85
surface('metal','#a3925f','#8f8052','#b5a470'); surface('wood','#7a5638','#694930')
_reset=reset
def reset(look): s=_reset(look); c=s.cycles; c.use_adaptive_sampling=True; c.adaptive_min_samples=2; c.adaptive_threshold=.02; return s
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
def flare(*a,**k): lib('kaczmarek').flare(*a,**k)
def motes(*a,**k): lib('palmieri').motes(*a,**k)
# ---------------------------------------------------------------- looks: lamplit paper; old Brooklyn; Carolina pines; white-hot Sicily; drowned Italy; workshop; home
PAPER=dict(sun=(-.50,-.25,.72),sunc='#ffe0b0',sunp=2.5,amb_up='#a8a2aa',amb_dn='#7a6656',fog='#5a4a40',fogd=0,sky_top='#5a4a40',sky_hor='#5a4a40',sky_bot='#3a302a',ao=.25,beams=0)
BKLYN=dict(sun=(-.42,-.50,.62),sunc='#ffe4b4',sunp=3.0,amb_up='#a2b2d6',amb_dn='#8f7a68',fog='#dfd0bd',fogd=130,sky_top='#6aa0d8',sky_hor='#f6e6c8',sky_bot='#d5c5ac',ao=.8,beams=.3)
PINES=dict(sun=(-.55,-.45,.62),sunc='#ffedc4',sunp=3.0,amb_up='#a0b8e0',amb_dn='#8a7a5c',fog='#dfe0cf',fogd=230,sky_top='#4f97dc',sky_hor='#eef0dc',sky_bot='#cfcdb4',ao=.7,beams=.2)
SICILY=dict(sun=(-.50,-.42,.64),sunc='#fff0c8',sunp=3.3,amb_up='#a8b8dc',amb_dn='#a08a62',fog='#ecdcb4',fogd=210,sky_top='#4a94d8',sky_hor='#faeac4',sky_bot='#e0cda0',ao=.8,beams=.2)
LOWSUN={**SICILY,'sun':(.30,.82,.30),'sunc':'#ffbf74','sunp':3.1,'amb_up':'#98a0cc','amb_dn':'#8c6c58','fog':'#eebd88','fogd':95,'sky_top':'#6c84c4','sky_hor':'#ffd89c','sky_bot':'#eebd88','beams':.35}
DAWN=dict(sun=(.25,.85,.22),sunc='#ffc890',sunp=2.7,amb_up='#94a8d0',amb_dn='#5f7288',fog='#e8c8a8',fogd=420,sky_top='#5f86c4',sky_hor='#ffe0b0',sky_bot='#b8a8a4',ao=0,beams=0)
RAIN=dict(sun=(-.35,-.40,.80),sunc='#dbe4ee',sunp=1.5,amb_up='#9aa6b4',amb_dn='#66615a',fog='#98a2aa',fogd=75,sky_top='#6c7884',sky_hor='#b4bcc0',sky_bot='#98a2aa',ao=.8,wet=dict(amount=.6,size=4),beams=.15)
GLOOM={**RAIN,'sun':(-.5,.3,.6),'sunc':'#a8bce0','sunp':.9,'amb_up':'#5f6c88','amb_dn':'#3c3e4a','fog':'#4a566c','fogd':170,'sky_top':'#2c3650','sky_hor':'#6a7488','sky_bot':'#4a566c','beams':.3}
SHOP=dict(sun=(-.45,-.52,.58),sunc='#ffe6bc',sunp=2.9,amb_up='#a4b0cc',amb_dn='#8a7860',fog='#e0d4c0',fogd=170,sky_top='#6a9cd0',sky_hor='#f4e8d0',sky_bot='#cfc0a8',ao=.7,beams=.25)
ROOM=dict(sun=(.25,-.72,.50),sunc='#fff0d0',sunp=2.8,amb_up='#a8a8b8',amb_dn='#8c7c6c',fog='#d0c4b0',fogd=0,sky_top='#a8c4dc',sky_hor='#f0ead8',sky_bot='#b8b09c',ao=.3,beams=.5)
OLV=('#8a9868','#7c8b5c','#98a676'); PIN=('#3f6a48','#4a7852','#365e42'); DRY=('#cdb173','#c4a668','#d8bf84'); MUD=('#6e5d4a','#786652','#635340')
# ---------------------------------------------------------------- people
def ang(loc=(0,0,0),rot=0,gun=True,hat='m1',i=1): return lib('davis').soldier(loc,rot,i,hat,gun)
def gi(i,loc=(0,0,0),rot=0,gun=True,hat='m1'): return lib('davis').soldier(loc,rot,i,hat,gun)
def go(J,path,rate=5.2,ph=0,gun=True,amp=.42): lib('davis').march(J,path,rate,ph,not gun,amp)
def civ(i,loc,rot=0,cap=True,h=1.74):
    c=('#6b5a4a','#4a5266','#7a6a58','#55604e','#5e4a4a')[i%5]; J=fig(c,('#4a4440','#3f4450','#5a5044')[i%3],('#d9a27c','#c98f68','#e0ae88')[i%3],('#2a1e18','#3b2a1c','#5a4028')[i%3],None,c,loc=loc,rot=rot,h=h); loft([ring_z(-.16,.215,.165),ring_z(.02,.20,.15)],mat(c),None,J['body'])
    if cap: loft([ring_z(.055,.150,.165),ring_z(.10,.165,.180),ring_z(.135,.10,.11)],mat(('#5a5046','#454a58')[i%2]),None,J['head']); box((.17,.10,.016),mat('#3f3a36'),J['head'],(0,.17,.06),(-.15,0,0))
    return J
def jerry(loc,rot=0):
    J=fig('#6f7460','#676b58','#d9a98a','#8a6a42',None,'#6f7460',loc=loc,rot=rot,h=1.78); helmet(J['head'],'stahl'); J['gun']=rifle(J['body'],(.02,.24,.22),(.1,-.5,1.1)); reach(J,'R',(.16,.2,.14)); reach(J,'L',(-.12,.24,.30),wrist=.29); return J
# ---------------------------------------------------------------- German heavy tank, Sicily 1943: upright boxy hull, flat-faced, round-backed turret, long 88 with a muzzle brake, sand yellow
def tiger(dist=lambda t:0,parent=None):
    M,D,L,K=mat('#a3925f'),mat('#8f8052'),mat('#b5a470'),mat('#262424'); J={}; r=J['root']=empty('tiger',parent); h=J['hull']=empty('hull',r)
    box((1.95,6.0,.9),D,h,(0,-.1,.92)); loft([[(x,y,z) for y,z in ((3.05,.75),(3.10,1.28),(2.15,1.42),(2.05,1.98),(-3.1,1.98),(-3.25,.85))] for x in (-1.0,1.0)],[M,L],lambda p:1 if p.normal.z>.5 else 0,h); loft([[(x,y,z) for y,z in ((2.06,1.30),(2.02,1.98),(-3.05,1.98),(-3.05,1.30))] for x in (-1.72,1.72)],[M,L],lambda p:1 if p.normal.z>.5 else 0,h)
    for sx in (1,-1):
        _b=globals().get('_belt') or __import__('lp')._belt; _w=__import__('lp')._wheel
        _b([(-2.0,.05),(1.9,.05),(2.75,.50),(3.05,.85),(2.95,1.15),(2.6,1.24),(-2.7,1.16),(-3.0,.95),(-2.95,.55)],sx*1.38,.70,('#38332f','#4a433c'),r,dist,.2)
        for i in range(8): _w(r,sx*(1.40+(.13 if i%2 else .0)),-1.95+i*.53,.47,.41,.28,M,D,dist,12)
        _w(r,sx*1.38,2.62,.86,.36,.3,D,M,dist); box((.74,.9,.05),M,h,(sx*1.38,2.72,1.34),(-.35,0,0))
    box((.30,.06,.16),K,h,(-.52,2.08,1.72)); ico(.15,M,h,(.55,2.06,1.68),1); tube((.55,2.1,1.68),(.55,2.5,1.68),.035,.03,K,h,6)
    t=J['turret']=empty('turret',h,(0,.25,1.98)); pr=[(-.95,1.02),(.95,1.02),(1.12,.35),(1.08,-.55),(.70,-1.12),(0,-1.30),(-.70,-1.12),(-1.08,-.55),(-1.12,.35)]; loft([[(x,y,z) for x,y in pr] for z in (0,.80)],[M,L],lambda p:1 if p.normal.z>.6 else 0,t); tube((-.55,-.35,.80),(-.55,-.35,1.12),.33,.31,M,t,10); box((1.0,.45,.45),D,t,(0,-1.42,.42))
    g=J['gun']=empty('gun',t,(0,1.02,.40)); box((1.95,.20,.72),M,g,(0,.10,0),(0,0,0),.96); tube((0,.18,0),(0,1.0,0),.17,.15,M,g,9); tube((0,1.0,0),(0,4.35,0),.105,.080,M,g,8)
    for y in (4.35,4.60): tube((0,y,0),(0,y+.16,0),.15,.15,D,g,9)
    tube((0,4.3,0),(0,4.78,0),.085,.085,K,g,8); return J
def roll(T_,x,y,yaw,v,seed=0,z=0):   # drive it: rock the hull, move the whole
    d=V((-math.sin(yaw),math.cos(yaw),0)); T_['root'].rotation_euler=(0,0,yaw); on(T_['root'],lambda t:setattr(T_['root'],'location',V((x,y,z))+d*v*t)); on(T_['hull'],lambda t:setattr(T_['hull'],'rotation_euler',(.012*math.sin(t*5.1+seed),.010*math.sin(t*3.7+seed),0))); return T_
def dusty(x,y,v,yaw=pi,seed=1,n=26): d=V((-math.sin(yaw),math.cos(yaw),0)); [soft(tuple(V((x+sx*1.4,y,.3))+d*(v*k*.45-3.4)),k*.45-.5,n//2,1.3,1.1,seed=seed+k*3+(sx>0),life=(1.2,2.4),size=(.25,.7),cols=('#dcc48e','#d0b680','#e6d2a0','#c8ae78')) for k in range(4) for sx in (-1,1)]
def sicily(look=SICILY,seed=3,olives=True,far=True,stones=1400,tufts=3200,skip=None,cols=DRY,casas=True):
    s=reset(look); terrain(420,110,.5,16,cols,(0,120,-.28),seed); q=skip or (lambda x,y:abs(x)<1.5)
    litter('stones',stones,(-16,16),(1,50),seed=seed,skip=q,cols=('#c9b891','#b8a67e','#d6c8a2')); litter('tufts',tufts,(-18,18),(1,60),seed=seed+1,skip=q,cols=('#c9b06a','#b89e58','#a8a05c'))
    if olives: [tree((sx*(6.5+(i*7)%9),12+i*7,-.1),3.6+(i*3)%3*.5,i*3+(sx>0),OLV) for i in range(8) for sx in (-1,1)]
    if casas: lib('loren-anderson').casa(-15,48,.25,'#e6d3ae'); lib('loren-anderson').casa(19,62,-.3,'#dcc39a',9,4)
    if far: ridge(430,75,'#c9ae84',4,1900,170,-60,-8); ridge(620,130,'#b9a894',7,2300,180,160,-10)
    return s
def wall(x,y0,y1,h=.95,seed=1,rot=False,cols=('#b8a888','#a89878','#c6b898')):   # dry stone, one object
    rd=random.Random(seed); P=[ico(.20,mat(c),None,sub=1,jit=.25,scale=(1.25,1,.72),seed=i) for i,c in enumerate(cols*2)]; Q=[]; n=int((y1-y0)/.34)
    for k in range(int(h/.22)):
        for i in range(n):
            for o in (-.13,.13): a=y0+(i+.5*(k%2))*.34+rd.uniform(-.04,.04); b=x+o+rd.uniform(-.04,.04); Q.append((rd.randrange(6),((a,b) if rot else (b,a))+(.11+k*.22,),(rd.uniform(-.3,.3),rd.uniform(-.3,.3),rd.uniform(0,6.3)),rd.uniform(.85,1.2)))
    return scatter(kit(*P),Q,'wall')
# ---------------------------------------------------------------- the scrapbook. 1 unit = 25 cm. Open book: spine at x=0, pages 1.25 wide, 1.7 high, lying on a table; top edge at +Y
PGW,PGH=1.25,1.70
PC=('#e9dcc0','#e2d4b6')
def sheet(par=None,z=.0,cols=PC[0],n=12):
    """a page that can turn: turn(a) with a 0 = lies right, 1 = lies left"""
    vs=[(0,0,0)]*(2*(n+1)); fs=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)]; o=obj('page',[(i/n*PGW,sy*PGH/2,0) for i in range(n+1) for sy in (-1,1)],fs,mat(cols),None,par,(0,0,z)); me=o.data
    def turn(a):
        th=pi*a; cur=1.15*math.sin(pi*a); x=zz=0; X=[(0,0)]
        for i in range(n): u=(i+.5)/n; q=th-cur*(u-.25)*1.1; x+=PGW/n*math.cos(q); zz+=PGW/n*math.sin(q); X.append((x,max(0,zz)))
        for i,(px,pz) in enumerate(X):
            for j,sy in enumerate((-1,1)): me.vertices[2*i+j].co=(px,sy*PGH/2,pz+.004)
        me.update()
    return o,turn
def scene_(par,kind,w,h):   # tiny flat pictures in old-photo browns, z stacked by a hair
    Z=[.006]; C=dict(sky='#d8ccb0',gnd='#a8977a',dk='#4f4538',md='#7d6e5a',lt='#efe6d0')
    def p(c,*P): Z[0]+=.0012; obj('ph',[(a*w/2,b*h/2,Z[0]) for a,b in P],[tuple(range(len(P)))],mat(C[c]),None,par)
    def man(x,y,k,c='dk',gun=0): p(c,(x-.07*k,y),(x+.07*k,y),(x+.10*k,y+.55*k),(x+.07*k,y+.72*k),(x-.07*k,y+.72*k),(x-.10*k,y+.55*k)); p('md',(x-.055*k,y+.74*k),(x+.055*k,y+.74*k),(x+.06*k,y+.90*k),(x-.06*k,y+.90*k)); p(c,(x-.10*k,y+.88*k),(x+.10*k,y+.88*k),(x+.05*k,y+1.0*k),(x-.05*k,y+1.0*k)); gun and p('dk',(x+.12*k,y+.1*k),(x+.15*k,y+.1*k),(x+.19*k,y+.95*k),(x+.16*k,y+.95*k))
    p('sky',(-1,-1),(1,-1),(1,1),(-1,1)); p('gnd',(-1,-1),(1,-1),(1,-.25),(-1,-.15))
    if kind=='hut': p('lt',(-.8,-.25),(.5,-.3),(.5,.25),(-.8,.2)); p('md',(-.9,.2),(.6,.25),(.45,.6),(-.7,.5)); [p('dk',(x,-.1),(x+.14,-.1),(x+.14,.1),(x,.1)) for x in (-.65,-.35,-.05,.25)]; man(.72,-.7,.9)
    if kind=='rank': [man(-.75+.3*i,-.55,.95,gun=1) for i in range(6)]
    if kind=='one': man(0,-.8,1.5,gun=1); p('lt',(-.95,-.1),(-.4,-.1),(-.4,.35),(-.95,.35))
    if kind=='gun': man(-.45,-.5,.8); p('dk',(-.3,-.2),(.6,-.02),(.6,.05),(-.3,-.08)); p('dk',(-.1,-.15),(-.02,-.15),(-.2,-.65),(-.28,-.65)); p('dk',(.0,-.15),(.08,-.15),(.25,-.65),(.17,-.65)); man(.1,-.85,.9,'md')
    if kind=='pals': [man(x,-.75,1.2,c) for x,c in ((-.5,'dk'),(0,'md'),(.5,'dk'))]
def photo(par,x,y,rz,kind,w=.50,h=.36,z=.012):
    e=empty('photo',par,(x,y,z),(0,0,rz)); box((w+.05,h+.05,.005),mat('#f6efdc'),e); scene_(e,kind,w,h)
    [obj('cor',[(sx*(w/2+.035),sy*(h/2+.035),.016),(sx*(w/2-.05),sy*(h/2+.035),.016),(sx*(w/2+.035),sy*(h/2-.05),.016)],[(0,1,2)],mat('#3a322c'),None,e) for sx in (1,-1) for sy in (1,-1)]; return e
def ink(par,s_,x,y,size=.10,z=.014,rz=0,col='#4a3c34'): return letters(s_,size,mat(col),par,(x,y,z),(0,0,rz))
def album(look=PAPER,left=True,right='photos',turns=()):
    """table, open book. Returns scene and the book's empty"""
    s=reset(look); box((16,10,.1),mat('#7a5638'),None,(0,2,-.16)); quads([((0,-2+.62*i,-.108),(8,0,0),(0,.008,0)) for i in range(16)],mat('#4f3626')); b=empty('album')
    box((2*PGW+.16,PGH+.14,.03),mat('#5b2f2a'),b,(0,0,-.085)); [box((PGW,PGH,.055),mat('#d3c4a2'),b,(sx*(PGW/2+.004),0,-.036)) for sx in (1,-1)]; [quads([((sx*(PGW/2+.004),0,-.002),(PGW/2,0,0),(0,PGH/2,0))],mat(PC[sx>0]),b) for sx in (1,-1)]; quads([((0,0,.0005),(.012,0,0),(0,PGH/2,0))],mat('#a8977a'),b)
    if left: photo(b,-.80,.42,.06,'rank'); photo(b,-.42,-.02,-.08,'one',.36,.48); photo(b,-.86,-.36,.05,'hut'); ink(b,'1942',-.38,.60,.15)
    if right=='photos': photo(b,.38,.42,-.05,'hut'); photo(b,.86,.10,.07,'gun'); photo(b,.42,-.34,.04,'pals'); ink(b,'CAMP CROFT',.80,-.64,.13)
    return s,b
def extras(b=None):   # things a sister would have on the table: glue, scissors, a pencil, loose photos
    tube((-1.75,.75,-.10),(-1.75,.75,.16),.13,.13,mat('#d9cfb8'),None,10); tube((-1.75,.75,.16),(-1.75,.75,.24),.07,.05,mat('#b5452e'),None,8); tube((1.55,.30,-.07),(1.95,1.05,-.07),.028,.028,mat('#d8a23a'),None,6); tube((1.535,.272,-.07),(1.55,.30,-.07),.004,.028,mat('#e8d0a8'),None,6); e=photo(None,-1.85,-.25,.5,'pals',z=-.10)
def handw(loc,rot,k=3.2): h,f=lib('leavey').hand(None,loc,rot,'#e0ae88','#7f94b8',k); lib('leavey').grip(f,.35); return h,f
def pop(root,t0,d=.45,n=None):   # stands up out of the paper, no bounce
    on(root,lambda t:setattr(root,'scale',(1,1,max(.004,out((t-t0)/d)))))
def campmini(b,t0):   # Camp Croft, 1:200, on the right page
    A=[]
    for i,(x,y) in enumerate(((.30,.46),(.30,.12),(.94,.50))):
        r=empty('pop',b,(x,y,.006)); e=lib('davis').wood_barracks((0,0,0),0); e.parent=r; e.scale=(.020,)*3; pop(r,t0+.10*i)
    r=empty('pop',b,(0,0,.006)); [tree((x,y,0),.30,i,PIN,r,True) for i,(x,y) in enumerate(((.10,.66),(.62,.70),(1.15,.70),(.62,.32),(1.16,.26),(.08,-.20),(1.17,-.14)))]; pop(r,t0+.22,.5)
    r=empty('pop',b,(.66,.02,.006)); tube((0,0,0),(0,0,.52),.006,.004,mat('#efe8d8'),r,5); f=flag_us(r,(.005,0,.41),.20,.11); pop(r,t0+.30,.4)
    r=empty('pop',b,(0,0,.006))
    for i in range(12): J=gi(i,(.34+.10*(i%6),-.22-.13*(i//6),0),0); J['root'].parent=r; J['root'].scale=(.085,)*3
    pop(r,t0+.34,.4); return b
# ================================================================ the shots
def s01():   # under the gun of the first one
    s=sicily(seed=5,stones=700,tufts=2600,skip=lambda x,y:False,casas=False); G=tiger(lambda t:3.4*t); roll(G,.55,15.6,pi,3.4,1); G['gun'].rotation_euler=(-.03,0,0); dusty(.55,15.6,3.4,pi,2); G2=tiger(lambda t:3.2*t); roll(G2,-7.5,31,pi+.10,3.2,2); dusty(-7.5,31,3.2,pi,5,18)
    return lambda t:aim(s.camera,V((-1.55+.10*t,.6,.62))+shake(t,.035,8),V((.25,13-3*t,1.75)),27,-.03)
def s01b():   # what the men behind the wall see
    s=sicily(seed=5,stones=900,tufts=3000,skip=lambda x,y:y<4); wall(3.6,-7,7,.95,2,True)
    for i,(x,r) in enumerate(((-1.55,.10),(-.55,-.06),(.95,.05),(2.05,-.1))):
        J=gi(i,(x,2.75,0),r); kneel(J,0,-.30); reach(J,'R',(.15,.30,.42)); reach(J,'L',(-.02,.46,.46),wrist=.29); J['gun'].location=(.06,.44,.52); J['gun'].rotation_euler=(.26,0,0); on(J['head'],lambda t,J=J,i=i:setattr(J['head'],'rotation_euler',(.20-.22*ease((t-.9-.1*i)/.4),0,.12*math.sin(t*1.6+i))))
    for i,(x,y,w) in enumerate(((1.2,38,pi),(-7.5,46,pi+.05),(9.5,50,pi-.06),(-1.5,62,pi),(-15,64,pi),(16,70,pi))): G=tiger(lambda t:3.6*t); roll(G,x,y,w,3.6,i); dusty(x,y,3.6,w,i*7+3,14)
    return lambda t:aim(s.camera,V((.18+.10*t,.10+.12*t,1.62)),V((.35,20,1.15)),40,0)
def s02():   # the cover opens
    s=reset(PAPER); box((16,10,.1),mat('#7a5638'),None,(0,2,-.16)); quads([((0,-2+.62*i,-.108),(8,0,0),(0,.008,0)) for i in range(16)],mat('#4f3626')); b=empty('album'); box((PGW+.06,PGH+.14,.03),mat('#5b2f2a'),b,(PGW/2,0,-.085)); box((PGW,PGH,.055),mat('#d3c4a2'),b,(PGW/2+.004,0,-.036)); quads([((PGW/2+.004,0,-.002),(PGW/2,0,0),(0,PGH/2,0))],mat(PC[0]),b)
    photo(b,.64,.16,-.04,'one',.52,.70); ink(b,'ANGELO',.64,-.48,.22); c=empty('cover',b,(0,0,.004)); box((PGW+.06,PGH+.14,.03),mat('#7a3d34'),c,(PGW/2,0,.018)); box((.30,PGH+.14,.006),mat('#5b2f2a'),c,(.13,0,.036)); letters('SCRAPBOOK',.19,mat('#e2b45c'),c,(.74,.18,.0375),(0,0,0)); quads([((.74,.02,.037),(.36,0,0),(0,.008,0))],mat('#e2b45c'),c); [tube((.05,y,-.01),(.05,y,.045),.035,.035,mat('#d9b46a'),c,8) for y in (-.5,.5)]
    extras(); h,f=handw((1.25,-.62,.10),(0,0,.5))
    def fn(t): k=ease((t-.45)/1.05); a=pi*.985*k; c.rotation_euler=(0,-a,0); ex=(PGW+.02)*math.cos(a); ez=(PGW+.02)*math.sin(a); u=ease((t-.05)/.35); q=ease((t-1.05)/.5); h.location=V((1.9,-1.5,.5)).lerp(V((ex+.02,-.66,ez+.05)),u)+V((1.3,-1.3,.25))*q; h.rotation_euler=(0,-.5*math.sin(a),.45+.5*k)
    on(c,fn); on(h,lambda t:None); return lambda t:aim(s.camera,V((.30+.22*t,-2.05+.16*t,2.35-.16*t)),V((.42,-.16,0)),34,.03-.015*t)
def brooklyn(look=BKLYN,seed=7):
    s=reset(look); surface('metal','#4d5560'); terrain(200,40,.02,6,('#8f8a86','#99948f','#87827e'),(0,70,-.05),3); [box((2.6,90,.16),mat('#b9b2a8'),None,(sx*5.1,40,.06)) for sx in (1,-1)]
    street((0,66),6.6,(3,4),0,.0,seed,('#8a4f40@brick','#9a5a46@brick','#7a4a42@brick','#a8765a@brick'),0,True); B=Batch()
    def bx(cx,cy,cz,sx,sy,sz,c): v=[(cx+a*sx/2,cy+b*sy/2,cz+e*sz/2) for e in (-1,1) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]; B.add(v,[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],c)
    for sx in (1,-1):
        for k in range(5):
            y=5.2+k*10.5+(4 if sx<0 else 0); [bx(sx*(6.1-.28*i),y,.16+.5-.17*i,.30,1.5,1.0-.33*i if i<3 else .2,'#b09a86') for i in range(3)]
            for z in (4.0,7.3): bx(sx*5.95,y+3.4,z,.95,2.3,.06,'#3a3f46'); [bx(sx*5.5,y+2.3+.23*j,z+.45,.025,.025,.9,'#3a3f46') for j in range(11)]; bx(sx*5.5,y+3.4,z+.9,.03,2.4,.04,'#3a3f46')
            B.tube((sx*5.9,y+2.5,4.0),(sx*5.6,y+4.3,7.3),.03,.03,'#3a3f46',4); B.tube((sx*5.7,y+2.5,4.0),(sx*5.4,y+4.3,7.3),.03,.03,'#3a3f46',4)
    T_='#a89a8c'; y=170   # the bridge at the end of the street: two towers' worth of stone, pointed arches, cables
    for sx in (-1,0,1): bx(sx*11,y,28,5,9,56,T_)
    bx(0,y,53,28,9.5,8,T_); bx(0,y,58,30,10.5,2,'#b5a898'); bx(0,y,20,70,14,1.6,'#6a625c'); [bx(sx*(8.4-i*1.6),y,46+i*1.3,3.2,8.8,2.6,T_) for sx in (1,-1) for i in range(3)]; [bx(sx*(2.6+i*1.2),y,46+i*1.3,2.6,8.8,2.6,T_) for sx in (1,-1) for i in range(2)]
    for sx in (-1,1): [B.tube((sx*q*12,y-4,58-36*(1-(1-q/5)**2)) if q else (0,y-4,58),(sx*(q+1)*12,y-4,58-36*(1-(1-(q+1)/5)**2)),.5,.5,'#5a5450',4) for q in range(4)]; [B.tube((sx*q*4,y-4,21),(sx*q*4,y-4,58-36*(1-(1-q*4/60)**2)),.12,.12,'#5a5450',3) for q in range(1,13)]
    B.done(name='bklyn'); A=lib('craig').auto; A((3.0,13,0),0,'#3f4a44'); A((-2.95,24,0),pi,'#5a3a38'); A((3.0,33,0),0,'#4a4a58'); return s
def s03():   # a young man on his own street
    s=brooklyn(); J=civ(0,(0,0,0),0,True); go(J,lambda t:(-.25+.05*t,5.0+1.35*t,0),5.6,0,False); K=civ(3,(0,0,0),pi); go(K,lambda t:(4.5,17-1.2*t,.12),5.2,1,False); W=person('#8f5a5a','#6a4a4a','#e0ae88','#3b2a1c',1.62,'#4f5f7a',loc=(-4.6,11,.12),rot=.4); lib('davis').gulls((8,60,20),4,2,(-2,1,0))
    return lambda t:aim(s.camera,V((.55-.05*t,.9+.85*t,1.15)),V((-.05,20,3.3)),30,0)
def s03b():   # right hands up
    s=reset({**ROOM,'beams':.6,'fogd':26,'fog':'#c9b99c','sun':(-.62,-.50,.52)}); box((12,14,.1),mat('#8a6a4c@wood'),None,(0,4,-.05)); box((12,.2,4.6),mat('#c9c0a4@plaster'),None,(0,8.6,2.3)); box((12,.24,1.1),mat('#6f7f6a'),None,(0,8.55,.55)); flag_us(None,(-1.35,8.40,1.95),2.7,1.45,wind=.12); box((.2,14,4.6),mat('#c9c0a4@plaster'),None,(5.6,4,2.3))
    [box((.2,1.5 if k%2 else 1.1,4.6),mat('#c9c0a4'),None,(-4.6,k*1.35-1,2.3)) for k in range(0,8,2)]; O=fig('#6d6540','#8a7c58','#d9a27c','#5a4028','garrison','#6d6540',loc=(.0,7.3,0),rot=pi,h=1.8); reach(O,'R',V((.34,.20,.62)),(1,-.2,-.6)); reach(O,'L',(-.10,.32,.20)); box((.20,.03,.26),mat('#efe6d0'),O['body'],(-.08,.34,.26),(-.4,0,0))
    P=[(-1.35,4.6),(-.45,4.5),(.45,4.6),(1.35,4.5),(-.9,5.6),(0,5.7),(.9,5.6)]
    for i,(x,y) in enumerate(P):
        J=civ(0 if i==1 else i+1,(x,y,0),0,False,1.70+.03*(i%3)); d=.25+.09*((i*3)%5)
        def fn(t,J=J,d=d): k=ease((t-d)/.55); reach(J,'R',V((.30,.04,-.14)).lerp(V((.36,.20,.66)),k),(1,-.2,-.7)); J['head'].rotation_euler=(-.05*k,0,0)
        join(J,fn)
    motes(40,((-3,3),(1,7),(.5,3.4)),3,(.004,.010)); return lambda t:aim(s.camera,V((-.95+.20*t,.75+.24*t,1.52)),V((-.10,6.0,1.48)),36,0)
def s04():   # the camp stands up out of the page
    s,b=album(PAPER,True,None); ink(b,'CAMP CROFT',.64,-.60,.17); extras(); campmini(b,.30); k=lambda t:ease(t/1.85)
    return lambda t:aim(s.camera,V((-.10+.42*k(t),-2.05+.62*k(t),1.75-.62*k(t))),V((.55+.07*k(t),.02+.10*k(t),.05)),33,0)
def mg(par=None,hi=False):   # air-cooled .30 calibre on a tripod; points +Y. Returns root and the part that swings
    e=empty('mg',par); K,G=mat('#2c2d2f'),mat('#4f5138'); z=1.25 if hi else .42; a=empty('sw',e,(0,0,z)); box((.10,.42,.15),K,a,(0,-.10,.06)); tube((0,.10,.07),(0,.72,.07),.034,.034,K,a,8); tube((0,.72,.07),(0,.80,.07),.016,.016,K,a,6); box((.05,.05,.13),K,a,(0,-.34,.0),(.3,0,0)); box((.22,.13,.16),G,a,(-.19,-.02,.0))
    [box((.055,.018,.012),mat('#c89a4a'),a,(-.07-.0*i,.0,.085-.0*i)) for i in range(1)]; [tube((0,0,z-.03),p,.022,.018,G,e,5) for p in (((0,.62,0),(-.42,-.42,0),(.42,-.42,0)) if not hi else ((0,.55,0),(-.48,-.35,0),(.48,-.35,0)))]; return e,a
def pines(look=PINES,seed=4,cut=7):
    s=reset(look); terrain(300,70,.25,12,('#b58a5c','#a98050','#c09868'),(0,90,-.12),seed); litter('tufts',2600,(-16,16),(1,46),seed=seed,cols=('#8f9a52','#a3a860','#7f8a48')); [tree((sx*(cut+(i*5)%8),12+i*5.5,0),9+(i*3)%4,i*2+(sx>0),PIN,None,True) for i in range(10) for sx in (1,-1)]; [tree((-40+i*5.5,74+(i*7)%9,0),11+i%4,i+60,PIN,None,True) for i in range(15)]; return s
def s04b():   # the machine gun
    s=pines(); e,a=mg(); e.location=(.15,3.0,0); J=ang((.15,2.05,0),0,False); seat(J,.0,-.30,1.35); J['root'].location=(.15,2.18,J['root'].location.z-.02); reach(J,'R',(.10,.50,.20),(1,-.2,-.6)); reach(J,'L',(-.12,.48,.22),(-1,-.2,-.6)); K=gi(2,(-.85,2.55,0),-.25,False); kneel(K,0,-.3); reach(K,'R',(.44,.44,.02)); reach(K,'L',(.20,.46,.02)); I=gi(3,(1.55,1.6,0),.15,False); reach(I,'R',(.26,.02,.03),(1,-.6,-.2)); reach(I,'L',(-.26,.02,.03),(-1,-.6,-.2))
    for i,x in enumerate((-3.2,-1.4,.5,2.3,4.1)): box((1.0,.06,1.0),mat('#efe6cc'),None,(x,31,1.5)); disc(None,(x,30.96,1.5),(0,-1,0),.26,mat('#2c2a2c')); tube((x,31.05,0),(x,31.05,1.1),.05,.05,mat('#8a6a48'),None,4); i%2==0 and soft((x,31.4,.4),.15+.2*i,10,1.2,1.2,seed=i,life=(.6,1.1),size=(.2,.5),cols=('#c9a070','#d4ae80','#bd9462','#c9a878'))
    on(a,lambda t:(setattr(a,'location',(0,-.018*(int(t*20)%2),.42)),setattr(a,'rotation_euler',(0,0,.03*math.sin(t*2))))); [flare((.15,3.86,.49),.08+i*.15,.20,(0,1,0),8,i,.045) for i in range(8)]; lib('nadal').tracers([(.15,4,.5)],(.4,31,1.3),4,.22,.15,2,'#ff9a5a',1.6,1.6,.022)
    return lambda t:aim(s.camera,V((-1.25+.18*t,.15+.15*t,1.42)),V((.30,8,.62)),33,0)
def trainer(par=None):   # a yellow-winged training plane, nose +Y
    r=empty('trainer',par); B,Y,K,G=mat('#3f6a9a'),mat('#e0a83a'),mat('#26282c'),mat('#a9cfdd'); loft([ring(*q) for q in ((3.3,.5,.5),(3.0,.62,.62),(1.0,.55,.68),(-1.8,.38,.50,.05),(-4.4,.12,.18,.2))],[B,K],lambda p:1 if p.center.y>3.1 else 0,r); loft([ring(.9,.2,.05,.66,6),ring(.3,.32,.32,.76,6),ring(-1.5,.30,.28,.72,6),ring(-2.2,.1,.05,.55,6)],G,None,r)
    for sx in (1,-1): wing(sx,.2,6.0,2.1,1.2,.5,.35,-.35,.0,.3,.1,[Y,Y],r); wing(sx,0,1.9,1.1,.6,-4.0,-4.1,.2,.25,.12,.06,[Y,Y],r); tube((sx*1.3,.9,-.4),(sx*1.35,1.0,-1.25),.06,.05,K,r,5); tube((sx*1.28,1.0,-1.35),(sx*1.42,1.0,-1.35),.3,.3,K,r,9)
    obj('fin',[(0,-3.4,.35),(0,-4.8,.25),(0,-4.9,1.4),(0,-4.3,1.5)],[(0,1,2,3)],Y,None,r); prop(r,(0,3.4,0),1.4); return r
def s05():   # a plane pulls a cloth target; he learns to lead it
    s=pines({**PINES,'sun':(-.60,-.50,.55)},6,13); [noshade(o) for o in lib('nadal') and [cloud(16,i,None,(-90+i*55,260+20*(i%3),95+14*(i%2)),mat('#ffffff'),6,.4) for i in range(5)][0].children]; e,a=mg(None,True); e.location=(.25,3.1,0); J=ang((.25,2.55,0),0,False); P=trainer(); sl=tube((0,0,0),(0,-3.2,0),.42,.30,mat('#d8442e'),None,9); cb=tube((0,0,0),(0,1,0),.02,.02,mat('#3a3a3a'),None,3)
    pos=lambda t:V((-13.5+12.5*t,34,14.5+.3*math.sin(t*2)))
    def fn(t):
        p=pos(t); q=p-V((11,0,.5)); P.location=p; P.rotation_euler=(0,.04*math.sin(t*3),-pi/2); sl.location=q; sl.rotation_euler=(0,.05*math.sin(t*7),-pi/2); d=q+V((1.5,0,0))-V((.25,3.1,1.25)); a.rotation_mode='QUATERNION'; a.rotation_quaternion=d.to_track_quat('Y','Z'); y=math.atan2(-d.x,d.y); J['root'].rotation_euler=(0,0,y*.8); J['root'].location=V((.25,3.1,0))+V((math.sin(y),-math.cos(y),0))*.62; pose(J,body=(.10,0,0),head=(.42,0,0)); reach(J,'R',(.09,.44,.28),(1,-.3,-.5)); reach(J,'L',(-.09,.44,.28),(-1,-.3,-.5)); cb.location=q; cb.rotation_mode='QUATERNION'; w=p-V((4.4,0,0))-q; cb.rotation_quaternion=w.to_track_quat('Y','Z'); cb.scale=(1,w.length,1)
        bpy.context.view_layer.update()
    join(J,fn); [on(o,lambda t:None) for o in (P,sl,cb,a)]; S=[]
    for i in range(10):
        o=box((.05,1.5,.05),mat('#ff9a5a',1.3,1,False)); o.visible_shadow=False; o.rotation_mode='QUATERNION'; t0=.25+i*.16
        def tr(t,o=o,t0=t0,i=i): u=(t-t0)/.40; A=V((.25,3.9,1.6)); B=pos(t0+.40)-V((9.5+1.4*((i*7)%5-2)*.5,0,.5+.7*((i*3)%4-1.5)*.6)); d=B-A; ok=0<u<1.25; o.location=A+d*u if ok else (0,0,-99); o.rotation_quaternion=d.to_track_quat('Y','Z'); o.scale=(1,1,1) if ok else (.001,)*3
        on(o,tr)
    return lambda t:aim(s.camera,V((-1.05+.14*t,-.95+.1*t,.62)),V((.2-1.3+1.5*t,10,4.55)),29,0)
def s06():   # she puts a picture in its corners
    s,b=album(PAPER,True,None); ink(b,'ANGELO',.64,.62,.17); p=photo(b,.64,.08,-.05,'one',.62,.82,.012); extras(); h,f=handw((1.3,-1,.2),(0,0,.4),3.0)
    def fn(t): k=ease((t-.05)/.75); q=ease((t-1.05)/.6); z=.55*(1-k)+.02; p.location=V((1.15-.51*k,-.75+.83*k,z)); p.rotation_euler=(.25*(1-k),-.25*(1-k),.35*(1-k)-.05); h.location=V(p.location)+V((.30,-.72,.10))+V((1.0,-1.2,.35))*q; h.rotation_euler=(-.10,0,.28)
    on(p,fn); on(h,lambda t:None); return lambda t:aim(s.camera,V((.05+.10*t,-1.85+.10*t,1.85-.08*t)),V((.42,-.10,.05)),34,.02)
def s06b():   # page after page
    s,b=album(PAPER,True,'photos'); extras(); P=[]
    for i in range(3):
        o,turn=sheet(b,.016-.004*i); g=empty('front',o)
        on(o,lambda t,turn=turn,i=i:turn(ease((t-.10-.42*i)/.62))); P.append(o)
    k=lambda t:ease(t/1.7); return lambda t:aim(s.camera,V((-.25+.30*k(t),-2.0+.2*t,2.05-.1*t)),V((.05,-.12,.08)),33,.05-.05*k(t))
def s07():   # the ship
    s=reset({**DAWN,'sun':(-.65,.35,.40),'fogd':1300,'ao':0,'sunp':2.9,'amb_up':'#9fa6cc','sky_hor':'#ffd8a8','bloom':.5}); D=lib('davis'); D.sea(2600,46,.9,28,('#4d7394','#577fa0','#456a8a'),loc=(0,900,-3)); D.ship(-6,135,-.16,11,600); D.gulls((-10,60,22),6,3,(2,2,.3)); 
    B=Batch(); rd=random.Random(8)
    for i in range(34): x=-330+i*20+rd.uniform(-5,5); h=rd.uniform(26,90)*(1.5 if 11<i<22 else .8); w=rd.uniform(12,20); B.add([(x+a*w/2,1150+c*8,-3+z*h) for z in (0,1) for a,c in ((-1,-1),(1,-1),(1,1),(-1,1))],[(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],('#8f8fae','#9c98b2','#85869f')[i%3])
    B.done(name='city'); box((30,6,1.2),mat('#8a7862@wood'),None,(0,2.4,-.6)); [tube((x,5,-2),(x,5,1.1),.24,.2,mat('#5e4c3c'),None,8) for x in (-3.2,2.9)]
    W=person('#7a4a52','#5a3a40','#3a3040','#2c2230',1.62,'#5a4660',loc=(.55,3.6,0),rot=0); arm(W,(.21,0,1.40),(.36,.05,1.62),(.34,.10,1.92),mat('#7a4a52'),mat('#d9a27c')); arm(W,(-.21,0,1.40),(-.28,.04,1.14),(-.22,.12,.95),mat('#7a4a52'),mat('#d9a27c'))
    return lambda t:aim(s.camera,V((-.25,.2,1.55+.12*t)),V((-1.5,60,7.0)),33,0)
def s07b():   # the next page is empty
    s,b=album(PAPER,True,None); extras(); o,turn=sheet(b,.008,PC[0]); g=[]
    on(o,lambda t:turn(ease((t-.02)/.85))); return lambda t:aim(s.camera,V((.05+.10*t,-1.75+.08*t,1.9-.06*t)),V((.30,-.10,.04)),34,0)
def s08():   # into the empty page
    s,b=album(PAPER,True,None); extras(); k=lambda t:min(1,t/1.65)**2.4; return lambda t:aim(s.camera,V((.18,-1.64,1.82)).lerp(V((.64,-.02,.13)),k(t)),V((.43,-.09,.03)).lerp(V((.64,.06,0)),k(t)),34,0)
def boats(s,P,v,yaw=pi/2*0,a=.9,lam=3.2,men=0):
    C=lib('craig'); d=V((-math.sin(yaw),math.cos(yaw),0))
    for i,(x,y) in enumerate(P):
        b=C.lcvp(); [gi(j,((-.8,0,.8)[j%3],2.6-1.1*(j//3),.05),0,False)['root'].__setattr__('parent',b) for j in range(men)]
        def fn(t,b=b,x=x,y=y,i=i): p=V((x,y,0))+d*v*t; z=lambda dx,dy:float(C.H(p.x+dx,p.y+dy,t,a,lam)); b.location=(p.x,p.y,z(0,0)+.15); b.rotation_euler=(math.atan2(z(0,4)-z(0,-4),8)*1.3,-math.atan2(z(1.5,0)-z(-1.5,0),3)*.8,yaw+.05*math.sin(t+i))
        on(b,fn); [ico(1,mat('#f4efe4'),b,(sx*(1.5+.25*k),3.6-k*2.1,-.05),1,.25,(.45+.10*k,1.1,.30),k+i) for k in range(6) for sx in (1,-1)]
def s09():   # the boats, and the swell
    s=reset(DAWN); C=lib('craig'); C.swell(('#3f6a88','#4b7896','#37607c'),a=.9,lam=3.2,S=1600,k=.10,n=110,loc=(0,40),chop=.3); C.sund((.25,1,.15),900,40); ridge(560,70,'#8c86a0',5,1900,110,0,-6); boats(s,((1.5,17),(-9,33),(13,40),(-22,56),(4,68),(28,80)),4.5,0,men=6); [lib('davis').gulls((0,50,14),3,2,(1,2,0))]
    return lambda t:aim(s.camera,V((-3.6+.4*t,1.5+.8*t,4.4+.35*math.sin(t*1.6))),V((1.0,30,.1)),33,.035*math.sin(t*1.5))
def s09b():   # inside one of them
    C=lib('craig'); s=reset({**DAWN,'sun':(.45,.62,.45)}); C.swell(('#3f6a88','#4b7896','#37607c'),a=.9,lam=3.2,S=1600,k=.10,n=100,loc=(0,40)); ridge(460,80,'#8c86a0',5,1900,110,0,-6); r=empty('boat'); b=C.lcvp(r); M=[]
    for i in range(9): J=gi(i,((-.95,0,.95)[i%3]+.06*(i%2),3.3-1.25*(i//3),.05),.06*((i*5)%3-1)); J['root'].parent=r; M.append(J); on(J['head'],lambda t,J=J,i=i:setattr(J['head'],'rotation_euler',(.10+.10*math.sin(t*2+i),0,.16*math.sin(t*1.1+i*2)))); on(J['body'],lambda t,J=J,i=i:setattr(J['body'],'rotation_euler',(-.10+.06*math.sin(t*2.1+.3*i),.07*math.sin(t*1.7+.4*i),0)))
    on(r,lambda t:(setattr(r,'location',(0,0,.5*math.sin(t*1.9)+.3)),setattr(r,'rotation_euler',(.11*math.sin(t*1.9+.8),.07*math.sin(t*1.5),0)))); [lib('craig').spout((sx*2.3,6.2+k,-.4),.25+.5*k,3.4,1.0,k+5,'#dfe8ea') for k in range(3) for sx in (1,-1)]; cam=empty('eye',r,(.15,-1.9,2.15))
    def c(t): bpy.context.view_layer.update(); m=r.matrix_world; aim(s.camera,m@V((.30,-1.75,2.18)),m@V((.05,6,1.15))+V((0,0,.1)),30,.05*math.sin(t*1.5))
    return c
def s09c():   # thrown along the shore
    s=reset({**DAWN,'sun':(-.55,.45,.48),'sunp':3.0,'sunc':'#ffdcb0','fogd':330,'ao':.8,'beams':0}); vs=[];fs=[]; rd=random.Random(3); n=60
    for j in range(n+1):
        for i in range(41): x=-60+i*3+rd.uniform(-.6,.6); y=-6+j*5+rd.uniform(-1,1); vs.append((x,y,max(-1.4,(x-4-2.2*math.sin(y*.045))*.075)+(.5*noise.noise(V((x*.1,y*.1,1))) if x>26 else 0)))
    fs=[(j*41+i,j*41+i+1,j*41+i+42,j*41+i+41) for j in range(n) for i in range(40)]; obj('beach',vs,fs,[mat(c) for c in ('#dcc492','#d2b884','#e4cfa0')],lambda p:rd.randrange(3)); lib('craig').swell(('#3f7690','#4b849e','#376a84'),a=.28,lam=2.4,S=1500,k=.14,n=100,loc=(-20,60),z=-.25)
    [quads([((3.6+2.2*math.sin(y*.045)+rd.uniform(-1,.6)-k*2.6,y,.10-.02*k),(rd.uniform(.3,.9),0,0),(0,2.6,0))],mat('#f6f2e6')) for y in range(-4,230,5) for k in (0,1)]; C=lib('craig')
    for i,(x,y,r,tl) in enumerate(((2.2,15,-1.15,.16),(1.2,33,-.5,-.22),(4.6,52,-1.9,.12),(0.6,78,-1.3,-.15),(5.5,104,-.9,.2),(1,140,-1.6,.1))): b=C.lcvp(); b.location=(x+2.2*math.sin(y*.045),y,.35); b.rotation_euler=(.05,tl,r)
    for i,(x,y,w) in enumerate(((7.5,10,-.9),(9.5,13,-.7),(11.5,24,-.3),(13,40,-1.2),(8.5,44,.2),(15,62,-.9),(12,86,-.5),(14,90,-.8),(10,120,0))): J=gi(i,(0,0,0),w); go(J,lambda t,x=x,y=y,w=w:(x-math.sin(w)*1.5*t,y+math.cos(w)*1.5*t,max(0,(x-math.sin(w)*1.5*t-4-2.2*math.sin(y*.045))*.075)),5.5,i*1.3)
    ridge(520,60,'#b5a58c',5,1900,130,200,-6); return lambda t:aim(s.camera,V((4.5+1.0*t,-7+1.3*t,7.6+.3*t)),V((6.5,40,-.6)),33,0)
