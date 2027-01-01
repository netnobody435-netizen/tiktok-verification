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
surface('wood','#7a5638','#694930')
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
PAPER=dict(sun=(-.50,-.25,.72),sunc='#ffe0b0',sunp=2.5,amb_up='#a8a2aa',amb_dn='#7a6656',fog='#5a4a40',fogd=0,sky_top='#5a4a40',sky_hor='#5a4a40',sky_bot='#3a302a',ao=0,beams=0)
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
def ang(loc=(0,0,0),rot=0,gun=True,hat='m1',i=1):
    J=lib('davis').soldier(loc,rot,i,None if hat=='cap' else hat,gun)
    if hat=='cap': hat_on(J['head'],'garrison',.06,.94,'#6d6540')
    return J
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
def ink(par,s_,x,y,size=.10,z=.0045,rz=0,col='#4a3c34'): return noshade(letters(s_,size,mat(col),par,(x,y,z),(0,0,rz)))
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
    s=sicily(seed=5,stones=700,tufts=2600,skip=lambda x,y:False,casas=False); G=tiger(lambda t:3.4*t); roll(G,.60,13.2,pi,3.4,1); G['gun'].rotation_euler=(.02,0,0); dusty(.60,13.2,3.4,pi,2); G2=tiger(lambda t:3.2*t); roll(G2,-7.5,31,pi+.10,3.2,2); dusty(-7.5,31,3.2,pi,5,18)
    return lambda t:aim(s.camera,V((-1.55+.10*t,.6,.62))+shake(t,.035,8),V((.30,11-3*t,1.55)),27,-.03)
def s01b():   # what the men behind the wall see
    s=sicily(seed=5,stones=900,tufts=3000,skip=lambda x,y:y<4); wall(3.6,-7,7,.95,2,True)
    for i,(x,r) in enumerate(((-1.55,.10),(-.46,-.06),(.68,.05),(1.75,-.1))):
        J=gi(i,(x,2.75,0),r); kneel(J,0,-.30); reach(J,'R',(.15,.30,.42)); reach(J,'L',(-.02,.46,.46),wrist=.29); J['gun'].location=(.06,.44,.52); J['gun'].rotation_euler=(.26,0,0); on(J['head'],lambda t,J=J,i=i:setattr(J['head'],'rotation_euler',(.20-.22*ease((t-.9-.1*i)/.4),0,.12*math.sin(t*1.6+i))))
    for i,(x,y,w) in enumerate(((.5,27,pi),(-5.8,34,pi+.05),(7.0,38,pi-.06),(-1.5,50,pi),(-12,52,pi),(13,58,pi))): G=tiger(lambda t:3.6*t); roll(G,x,y,w,3.6,i); dusty(x,y,3.6,w,i*7+3,14)
    return lambda t:aim(s.camera,V((.18+.10*t,.10+.12*t,1.62)),V((.12,20,1.25)),36,0)
def s02():   # the cover opens
    s=reset(PAPER); box((16,10,.1),mat('#7a5638'),None,(0,2,-.16)); quads([((0,-2+.62*i,-.108),(8,0,0),(0,.008,0)) for i in range(16)],mat('#4f3626')); b=empty('album'); box((PGW+.06,PGH+.14,.03),mat('#5b2f2a'),b,(PGW/2,0,-.085)); box((PGW,PGH,.055),mat('#d3c4a2'),b,(PGW/2+.004,0,-.036)); quads([((PGW/2+.004,0,-.002),(PGW/2,0,0),(0,PGH/2,0))],mat(PC[0]),b)
    photo(b,.64,.16,-.04,'one',.52,.70); ink(b,'ANGELO',.64,-.48,.22); c=empty('cover',b,(0,0,.004)); box((PGW+.06,PGH+.14,.03),mat('#7a3d34'),c,(PGW/2,0,.018)); box((.30,PGH+.14,.006),mat('#5b2f2a'),c,(.13,0,.036)); letters('SCRAPBOOK',.19,mat('#e2b45c'),c,(.74,.18,.0375),(0,0,0)); quads([((.74,.02,.037),(.36,0,0),(0,.008,0))],mat('#e2b45c'),c); [tube((.05,y,-.01),(.05,y,.045),.035,.035,mat('#d9b46a'),c,8) for y in (-.5,.5)]
    extras(); h,f=handw((1.25,-.62,.10),(0,0,.5))
    def fn(t): k=ease((t-.45)/1.05); a=pi*.985*k; c.rotation_euler=(0,-a,0); ex=(PGW+.02)*math.cos(a); ez=(PGW+.02)*math.sin(a); u=ease((t-.05)/.35); q=ease((t-1.05)/.5); h.location=V((1.9,-1.5,.5)).lerp(V((ex+.02,-.66,ez+.05)),u)+V((1.3,-1.3,.25))*q; h.rotation_euler=(0,-.5*math.sin(a),.45+.5*k)
    on(c,fn); on(h,lambda t:None); return lambda t:aim(s.camera,V((.42+.10*t,-2.05+.16*t,2.35-.16*t)),V((.60,-.12,0)),33,.03-.015*t)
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
    s=reset({**ROOM,'beams':.25,'fogd':0,'sun':(-.62,-.50,.52)}); box((12,14,.1),mat('#8a6a4c@wood'),None,(0,4,-.05)); box((12,.2,8),mat('#c9c0a4'),None,(0,8.7,4)); box((12,.24,1.1),mat('#6f7f6a'),None,(0,8.55,.55)); flag_us(None,(-1.55,8.15,2.15),2.7,1.45,wind=.12); box((.2,14,4.6),mat('#b8ae92'),None,(5.6,4,2.3))
    [box((.2,1.5 if k%2 else 1.1,4.6),mat('#c9c0a4'),None,(-4.6,k*1.35-1,2.3)) for k in range(0,8,2)]; O=fig('#6d6540','#8a7c58','#d9a27c','#5a4028','garrison','#6d6540',loc=(.0,7.3,0),rot=pi,h=1.8); reach(O,'R',V((.34,.20,.62)),(1,-.2,-.6)); reach(O,'L',(-.10,.32,.20)); box((.20,.03,.26),mat('#efe6d0'),O['body'],(-.08,.34,.26),(-.4,0,0))
    P=[(-1.35,4.6),(-.45,4.5),(.45,4.6),(1.35,4.5),(-.9,5.6),(0,5.7),(.9,5.6)]
    for i,(x,y) in enumerate(P):
        J=civ(0 if i==1 else i+1,(x,y,0),0,False,1.70+.03*(i%3)); d=.25+.09*((i*3)%5)
        def fn(t,J=J,d=d): k=ease((t-d)/.55); reach(J,'R',V((.30,.04,-.14)).lerp(V((.47,.07,.62)),k),(.8,-.1,-1)); J['head'].rotation_euler=(-.05*k,0,0)
        join(J,fn)
    motes(40,((-3,3),(1,7),(.5,3.4)),3,(.004,.010)); return lambda t:aim(s.camera,V((-.85+.16*t,.75+.24*t,1.52)),V((-.28,6.0,1.50)),36,0)
def s04():   # the camp stands up out of the page
    s,b=album(PAPER,True,None); ink(b,'CAMP CROFT',.64,-.745,.15); extras(); campmini(b,.30); k=lambda t:ease(t/1.85)
    return lambda t:aim(s.camera,V((.30+.28*k(t),-2.05+.52*k(t),1.75-.56*k(t))),V((.60+.05*k(t),.02+.06*k(t),.05)),32,0)
def mg(par=None,hi=False):   # air-cooled .30 calibre on a tripod; points +Y. Returns root and the part that swings
    e=empty('mg',par); K,G=mat('#2c2d2f'),mat('#4f5138'); z=1.25 if hi else .62; a=empty('sw',e,(0,0,z)); box((.10,.42,.15),K,a,(0,-.10,.06)); tube((0,.10,.07),(0,.72,.07),.034,.034,K,a,8); tube((0,.72,.07),(0,.80,.07),.016,.016,K,a,6); box((.05,.05,.13),K,a,(0,-.34,.0),(.3,0,0)); box((.22,.13,.16),G,a,(-.19,-.02,.0))
    [box((.055,.018,.012),mat('#c89a4a'),a,(-.07-.0*i,.0,.085-.0*i)) for i in range(1)]; [tube((0,0,z-.03),p,.022,.018,G,e,5) for p in (((0,.62,0),(-.42,-.42,0),(.42,-.42,0)) if not hi else ((0,.55,0),(-.48,-.35,0),(.48,-.35,0)))]; return e,a
def pines(look=PINES,seed=4,cut=7):
    s=reset(look); terrain(300,70,.25,12,('#b58a5c','#a98050','#c09868'),(0,90,-.12),seed); litter('tufts',2600,(-16,16),(1,46),seed=seed,cols=('#8f9a52','#a3a860','#7f8a48')); [tree((sx*(cut+(i*5)%8),12+i*5.5,0),9+(i*3)%4,i*2+(sx>0),PIN,None,True) for i in range(10) for sx in (1,-1)]; [tree((-40+i*5.5,74+(i*7)%9,0),11+i%4,i+60,PIN,None,True) for i in range(15)]; return s
def s04b():   # the machine gun
    s=pines(); e,a=mg(); e.location=(.15,3.0,0); J=ang((.15,2.05,0),0,False); kneel(J,0,-.22); J['root'].location=(.15,2.30,J['root'].location.z); reach(J,'R',(.10,.50,.20),(1,-.2,-.6)); reach(J,'L',(-.12,.48,.22),(-1,-.2,-.6)); I=gi(3,(1.10,1.75,0),.15,False); reach(I,'R',(.26,.02,.03),(1,-.6,-.2)); reach(I,'L',(-.26,.02,.03),(-1,-.6,-.2))
    for i,x in enumerate((-3.2,-1.4,.5,2.3,4.1)): box((1.0,.06,1.0),mat('#efe6cc'),None,(x,31,1.5)); disc(None,(x,30.96,1.5),(0,-1,0),.26,mat('#2c2a2c')); tube((x,31.05,0),(x,31.05,1.1),.05,.05,mat('#8a6a48'),None,4); i%2==0 and soft((x,31.4,.4),.15+.2*i,10,1.2,1.2,seed=i,life=(.6,1.1),size=(.2,.5),cols=('#c9a070','#d4ae80','#bd9462','#c9a878'))
    on(a,lambda t:(setattr(a,'location',(0,-.018*(int(t*20)%2),.62)),setattr(a,'rotation_euler',(0,0,.03*math.sin(t*2))))); [flare((.15,3.86,.69),.08+i*.15,.20,(0,1,0),8,i,.045) for i in range(8)]; lib('nadal').tracers([(.15,4,.7)],(.4,31,1.3),4,.22,.15,2,'#ff9a5a',1.6,1.6,.022)
    return lambda t:aim(s.camera,V((-.75+.18*t,.05+.15*t,1.62)),V((.62,8,.55)),32,0)
def trainer(par=None):   # a yellow-winged training plane, nose +Y
    r=empty('trainer',par); B,Y,K,G=mat('#3f6a9a'),mat('#e0a83a'),mat('#26282c'),mat('#a9cfdd'); loft([ring(*q) for q in ((3.3,.5,.5),(3.0,.62,.62),(1.0,.55,.68),(-1.8,.38,.50,.05),(-4.4,.12,.18,.2))],[B,K],lambda p:1 if p.center.y>3.1 else 0,r); loft([ring(.9,.2,.05,.66,6),ring(.3,.32,.32,.76,6),ring(-1.5,.30,.28,.72,6),ring(-2.2,.1,.05,.55,6)],G,None,r)
    for sx in (1,-1): wing(sx,.2,6.0,2.1,1.2,.5,.35,-.35,.0,.3,.1,[Y,Y],r); wing(sx,0,1.9,1.1,.6,-4.0,-4.1,.2,.25,.12,.06,[Y,Y],r); tube((sx*1.3,.9,-.4),(sx*1.35,1.0,-1.25),.06,.05,K,r,5); tube((sx*1.28,1.0,-1.35),(sx*1.42,1.0,-1.35),.3,.3,K,r,9)
    obj('fin',[(0,-3.4,.35),(0,-4.8,.25),(0,-4.9,1.4),(0,-4.3,1.5)],[(0,1,2,3)],Y,None,r); prop(r,(0,3.4,0),1.4); return r
def s05():   # a plane pulls a cloth target; he learns to lead it
    s=pines({**PINES,'sun':(-.60,-.50,.55)},6,13); [noshade(o) for o in lib('nadal') and [cloud(16,i,None,(-90+i*55,260+20*(i%3),95+14*(i%2)),mat('#ffffff'),6,.4) for i in range(5)][0].children]; e,a=mg(None,True); e.location=(.25,3.1,0); J=ang((.25,2.55,0),0,False); P=trainer(); sl=tube((0,0,0),(0,-3.2,0),.42,.30,mat('#d8442e'),None,9); cb=tube((0,0,0),(0,1,0),.02,.02,mat('#3a3a3a'),None,3)
    pos=lambda t:V((-7.5+7.0*t,34,14.5+.3*math.sin(t*2)))
    def fn(t):
        p=pos(t); q=p-V((7.2,0,.4)); P.location=p; P.rotation_euler=(0,.04*math.sin(t*3),-pi/2); sl.location=q; sl.rotation_euler=(0,.05*math.sin(t*7),-pi/2); d=q+V((1.5,0,0))-V((.25,3.1,1.25)); a.rotation_mode='QUATERNION'; a.rotation_quaternion=d.to_track_quat('Y','Z'); y=math.atan2(-d.x,d.y); J['root'].rotation_euler=(0,0,y*.8); J['root'].location=V((.25,3.1,0))+V((math.sin(y),-math.cos(y),0))*.62; pose(J,body=(.10,0,0),head=(.42,0,0)); reach(J,'R',(.09,.44,.28),(1,-.3,-.5)); reach(J,'L',(-.09,.44,.28),(-1,-.3,-.5)); cb.location=q; cb.rotation_mode='QUATERNION'; w=p-V((4.4,0,0))-q; cb.rotation_quaternion=w.to_track_quat('Y','Z'); cb.scale=(1,w.length,1)
        bpy.context.view_layer.update()
    join(J,fn); [on(o,lambda t:None) for o in (P,sl,cb,a)]; S=[]
    for i in range(10):
        o=box((.05,1.5,.05),mat('#ff9a5a',1.3,1,False)); o.visible_shadow=False; o.rotation_mode='QUATERNION'; t0=.25+i*.16
        def tr(t,o=o,t0=t0,i=i): u=(t-t0)/.40; A=V((.25,3.9,1.6)); B=pos(t0+.40)-V((6.0+1.2*((i*7)%5-2)*.5,0,.5+.7*((i*3)%4-1.5)*.6)); d=B-A; ok=0<u<1.25; o.location=A+d*u if ok else (0,0,-99); o.rotation_quaternion=d.to_track_quat('Y','Z'); o.scale=(1,1,1) if ok else (.001,)*3
        on(o,tr)
    return lambda t:aim(s.camera,V((-.55+.10*t,-1.15+.1*t,.62)),V((-.35+.55*t,10,4.3)),25,0)
def s06():   # she puts a picture in its corners
    s,b=album(PAPER,True,None); ink(b,'ANGELO',.64,.62,.17); p=photo(b,.64,.08,-.05,'one',.62,.82,.012); extras(); h,f=handw((1.3,-1,.2),(0,0,.4),3.0)
    def fn(t): k=ease((t-.05)/.75); q=ease((t-1.05)/.6); z=.55*(1-k)+.02; p.location=V((1.15-.51*k,-.75+.83*k,z)); p.rotation_euler=(.25*(1-k),-.25*(1-k),.35*(1-k)-.05); h.location=V(p.location)+V((.30,-.72,.10))+V((1.0,-1.2,.35))*q; h.rotation_euler=(-.10,0,.28)
    on(p,fn); on(h,lambda t:None); return lambda t:aim(s.camera,V((.30+.08*t,-1.85+.10*t,1.85-.08*t)),V((.62,-.10,.05)),33,.02)
def s06b():   # page after page: stiff card, pictures on both sides
    s,b=album(PAPER,False,'photos'); extras(); K=(('pals','gun','hut'),('one','rank','pals'),('gun','hut','one'),('rank','one','gun')); q=['1942','RIFLE RANGE','MARCH','APRIL']
    def stick(e,sx,k,z,lab):
        a=empty('side',e,(0,0,z),(0,0 if sx>0 else pi,0)); [photo(a,sx*x,y,r,w,z=.006) for (x,y,r),w in zip(((.36,.42,-.05),(.86,.08,.07),(.40,-.34,.04)),K[k])]; ink(a,lab,sx*.80,-.64,.13,.004)
    photo(b,-.80,.42,.06,'rank'); photo(b,-.42,-.02,-.08,'one',.36,.48); photo(b,-.86,-.36,.05,'hut')
    for i in range(3):
        e=empty('leaf',b,(0,0,.035)); box((PGW,PGH,.007),mat(PC[i%2]),e,(PGW/2+.01,0,0)); stick(e,1,i,.0035,q[(i*2)%4]); stick(e,-1,(i+1)%4,-.0035,q[(i*2+1)%4]); on(e,lambda t,e=e,i=i:(setattr(e,'rotation_euler',(0,-pi*.998*ease((t-.06-.44*i)/.62),0)),setattr(e,'location',(0,0,.075-.02*i+.04*i*ease((t-.06-.44*i)/.62)))))
    k=lambda t:ease(t/1.7); return lambda t:aim(s.camera,V((-.05+.25*k(t),-2.1+.2*t,2.1-.1*t)),V((.20+.12*k(t),-.10,.08)),31,.04-.04*k(t))
def s07():   # the ship
    s=reset({**DAWN,'sun':(-.60,-.30,.42),'fogd':1300,'ao':0,'sunp':2.9,'amb_up':'#9fa6cc','sky_hor':'#ffd8a8','bloom':.5}); D=lib('davis'); D.sea(2600,46,.9,28,('#4d7394','#577fa0','#456a8a'),loc=(0,900,-3)); D.ship(-6,135,-.16,11,600); D.gulls((-10,60,22),6,3,(2,2,.3)); 
    B=Batch(); rd=random.Random(8)
    for i in range(34): x=-330+i*20+rd.uniform(-5,5); h=rd.uniform(26,90)*(1.5 if 11<i<22 else .8); w=rd.uniform(12,20); B.add([(x+a*w/2,1150+c*8,-3+z*h) for z in (0,1) for a,c in ((-1,-1),(1,-1),(1,1),(-1,1))],[(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],('#8f8fae','#9c98b2','#85869f')[i%3])
    B.done(name='city'); box((30,6,1.2),mat('#8a7862@wood'),None,(0,2.4,-.6)); [tube((x,5,-2),(x,5,1.1),.24,.2,mat('#5e4c3c'),None,8) for x in (-3.2,2.9)]
    W=person('#7a4a52','#5a3a40','#3a3040','#2c2230',1.62,'#5a4660',loc=(.38,3.6,0),rot=.05); arm(W,(.21,0,1.40),(.36,.05,1.62),(.34,.10,1.92),mat('#7a4a52'),mat('#d9a27c')); arm(W,(-.21,0,1.40),(-.28,.04,1.14),(-.22,.12,.95),mat('#7a4a52'),mat('#d9a27c'))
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
        on(b,fn); [ico(1,mat('#f4efe4'),b,(sx*(1.5+.25*k),3.6-k*2.1,-.05),1,.25,(.22+.05*k,1.1,.16),k+i) for k in range(6) for sx in (1,-1)]
def s09():   # the boats, and the swell
    s=reset(DAWN); C=lib('craig'); C.swell(('#3f6a88','#4b7896','#37607c'),a=.9,lam=3.2,S=1600,k=.10,n=110,loc=(0,40),chop=.3); C.sund((.25,1,.15),900,40); ridge(560,70,'#8c86a0',5,1900,110,0,-6); boats(s,((1.5,17),(-9,33),(13,40),(-22,56),(4,68),(28,80)),4.5,0,men=6); [lib('davis').gulls((0,50,14),3,2,(1,2,0))]
    return lambda t:aim(s.camera,V((-3.6+.4*t,1.5+.8*t,4.4+.35*math.sin(t*1.6))),V((1.0,30,.1)),33,.035*math.sin(t*1.5))
def s09b():   # inside one of them
    C=lib('craig'); s=reset({**DAWN,'sun':(.45,.62,.45)}); C.swell(('#3f6a88','#4b7896','#37607c'),a=.9,lam=3.2,S=1600,k=.10,n=100,loc=(0,40)); ridge(460,80,'#8c86a0',5,1900,110,0,-6); r=empty('boat'); b=C.lcvp(r); M=[]; LOOK['amb_up']='#aab6d8'
    for i in range(9): J=gi(i,((-.95,0,.95)[i%3]+.06*(i%2),3.3-1.25*(i//3),.05),.06*((i*5)%3-1)); J['root'].parent=r; M.append(J); on(J['head'],lambda t,J=J,i=i:setattr(J['head'],'rotation_euler',(.10+.10*math.sin(t*2+i),0,.16*math.sin(t*1.1+i*2)))); on(J['body'],lambda t,J=J,i=i:setattr(J['body'],'rotation_euler',(-.10+.06*math.sin(t*2.1+.3*i),.07*math.sin(t*1.7+.4*i),0)))
    on(r,lambda t:(setattr(r,'location',(0,0,.5*math.sin(t*1.9)+1.0)),setattr(r,'rotation_euler',(.11*math.sin(t*1.9+.8),.07*math.sin(t*1.5),0)))); [soft((sx*1.5,6.2,1.7),.2+.75*k,16,2.0,1.6,seed=k*5+sx,life=(.5,.9),size=(.06,.22),cols=('#f4f6f4','#e6eef0','#ffffff','#dbe6ea')) for k in range(2) for sx in (1,-1)]; cam=empty('eye',r,(.15,-1.9,2.15))
    def c(t): bpy.context.view_layer.update(); m=r.matrix_world; aim(s.camera,m@V((.30,-1.75,2.18)),m@V((.05,6,1.15))+V((0,0,.1)),30,.05*math.sin(t*1.5))
    return c
def s09c():   # thrown along the shore
    s=reset({**DAWN,'sun':(-.55,.45,.48),'sunp':3.0,'sunc':'#ffdcb0','fogd':330,'ao':.8,'beams':0}); vs=[];fs=[]; rd=random.Random(3); n=60
    for j in range(n+1):
        for i in range(41): x=-60+i*3+rd.uniform(-.6,.6); y=-6+j*5+rd.uniform(-1,1); vs.append((x,y,max(-1.4,(x-4-2.2*math.sin(y*.045))*.075)+(.5*noise.noise(V((x*.1,y*.1,1))) if x>26 else 0)))
    fs=[(j*41+i,j*41+i+1,j*41+i+42,j*41+i+41) for j in range(n) for i in range(40)]; obj('beach',vs,fs,[mat(c) for c in ('#dcc492','#d2b884','#e4cfa0')],lambda p:rd.randrange(3)); lib('craig').swell(('#3f7690','#4b849e','#376a84'),a=.28,lam=2.4,S=1500,k=.14,n=100,loc=(-20,60),z=-.25)
    sh=lambda y:3.6+2.2*math.sin(y*.045)
    for k in (0,1,2):
        V_=[];F_=[]
        for a in range(0,120): y=-6+a*2; c=sh(y)-.5-k*1.5+.4*math.sin(y*.33+k*2); w=(.38-.09*k)*(.7+.3*math.sin(y*.45+k)); V_+=[(c-w,y,.13-.02*k),(c+w*.6,y,.14-.02*k)]
        F_=[(2*a,2*a+1,2*a+3,2*a+2) for a in range(119)]; noshade(obj('foam',V_,F_,mat('#f6f2e6')))
    C=lib('craig')
    for i,(x,y,r,tl) in enumerate(((2.2,15,-1.15,.16),(1.2,33,-.5,-.22),(4.6,52,-1.9,.12),(0.6,78,-1.3,-.15),(5.5,104,-.9,.2),(1,140,-1.6,.1))): b=C.lcvp(); b.location=(x+2.2*math.sin(y*.045),y,.35); b.rotation_euler=(.05,tl,r)
    for i,(x,y,w) in enumerate(((7.5,10,-.9),(9.5,13,-.7),(11.5,24,-.3),(13,40,-1.2),(8.5,44,.2),(15,62,-.9),(12,86,-.5),(14,90,-.8),(10,120,0))): J=gi(i,(0,0,0),w); go(J,lambda t,x=x,y=y,w=w:(x-math.sin(w)*1.5*t,y+math.cos(w)*1.5*t,max(0,(x-math.sin(w)*1.5*t-4-2.2*math.sin(y*.045))*.075)),5.5,i*1.3)
    ridge(520,60,'#b5a58c',5,1900,130,200,-6); return lambda t:aim(s.camera,V((4.5+1.0*t,-7+1.3*t,7.6+.3*t)),V((6.5,40,-.6)),33,0)
def tigers17(s,P,v,yaw=pi):   # one tank as one mesh, many times over
    G=tiger(); bpy.context.view_layer.update(); ob=[o for o in G['root'].children_recursive if o.type=='MESH']
    for o in ob: m=o.matrix_world.copy(); o.parent=None; o.matrix_world=m
    global ANIM_; keep=[(o,f) for o,f in ANIM if o not in ob]; ANIM[:]=keep; src=merge(ob,'tigers'); src.location=(0,0,-500); d=V((-math.sin(yaw),math.cos(yaw),0))
    for i,(x,y) in enumerate(P): o=inst(src,(x,y,0),(0,0,yaw+.05*math.sin(i*2.3))); on(o,lambda t,o=o,x=x,y=y,i=i:(setattr(o,'location',V((x,y,.03*math.sin(t*9+i)))+d*v*t),setattr(o,'rotation_euler',(.012*math.sin(t*5+i),.01*math.sin(t*4+i*2),yaw+.05*math.sin(i*2.3)))))
P17=[(x,y) for x,y in ((0,30),(-6,35),(6,35.5),(-12,41),(0,42),(12,41.5),(-6,48),(6,48.5),(-18,50),(18,50.5),(0,55),(-12,56),(12,56.5),(-6,63),(6,63.5),(-18,65),(18,66))]
def s10():   # all seventeen
    s=sicily({**SICILY,'fogd':260},7,False,True,900,2400,lambda x,y:y<3,DRY,False); tigers17(s,P17,3.3); rd=random.Random(5)
    for i,(x,y) in enumerate(P17[:11]): soft((x+1.2,y+4,.3),-.3+.13*(i%5),9,2.2,1.6,seed=i,life=(2,3.4),size=(.35,1.0),cols=('#dcc48e','#d0b680','#e6d2a0','#c8ae78'))
    [tree((x,y,0),4,i,OLV) for i,(x,y) in enumerate(((-16,24),(15,20),(-25,42),(26,38),(-28,70),(29,74),(-10,82),(9,86),(0,90)))]; lib('loren-anderson').casa(-31,86,.3,'#e6d3ae',9,4)
    return lambda t:aim(s.camera,V((-1.6+.5*t,2.0+1.0*t,11.5-.3*t)),V((0,44-1.5*t,-.6)),32,0)
def s11():   # from the bottom of the trench, one goes over
    s=reset({**SICILY,'fogd':60,'ao':.5,'sun':(-.40,-.30,.80)}); E=('#8c6f48','#7c6140','#987a52'); B=Batch(); rd=random.Random(2)
    for sy,y in ((1,.62),(-1,-.95)):
        for i in range(14):
            for k in range(6): x=-3.5+i*.5; z=-1.75+k*.30; B.add([(x+a*.29,y+sy*(.25*q)+rd.uniform(-.03,.05)*(-sy),z+e*.16) for e in (-1,1) for a,q in ((-1,0),(1,0),(1,1),(-1,1))],[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],rd.choice(E))
    B.done(name='trench'); box((8,2,.1),mat(E[1]),None,(0,-.2,-1.9)); obj('terrain',[(-60,.75,.02),(60,.75,.02),(60,90,.02),(-60,90,.02)],[(0,1,2,3)],mat('#cdb173')); litter('tufts',260,(-4,4),(.9,8),seed=3,cols=('#c9b06a','#b89e58')); 
    for i,(x,r) in enumerate(((-.62,-.5),(.66,.45))):
        J=gi(i+1,(x*.74,.22,-2.04),(-.25,.25)[i]); kneel(J,-2.04,-.30); on(J['head'],lambda t,J=J,i=i:setattr(J['head'],'rotation_euler',(.25-.60*ease((t-.25)/.3),0,.05*math.sin(t*9+i)))); on(J['root'],lambda t,J=J,z=J['root'].location.z:setattr(J['root'].location,'z',z-.10*ease((t-.25)/.3)))
    y=lambda t:7.6-6.2*t; G=tiger(lambda t:6.2*t); [box((w,l,.03),mat(c),G['hull'],(x_,y_,.455)) for w,l,x_,y_,c in ((1.7,.9,0,2.1,'#a3925f'),(1.7,1.3,0,.8,'#96854f'),(1.7,1.3,0,-.7,'#a3925f'),(1.7,1.1,0,-2.1,'#96854f'))]; [tube((x_,y_,.44),(x_,y_,.42),.26,.26,mat('#6e6240'),G['hull'],12) for x_,y_ in ((-.4,1.2),(.42,-.5),(-.3,-1.9))]; [ico(.03,mat('#6e6240'),G['hull'],(sx*.78,-2.5+.5*k,.44),1) for sx in (1,-1) for k in range(11)]; on(G['root'],lambda t:setattr(G['root'],'location',(0,y(t),.05+.03*math.sin(t*14)))); G['root'].rotation_euler=(0,0,pi); G['gun'].rotation_euler=(.02,0,0)
    rd=random.Random(7)
    for i in range(70):
        o=ico(rd.uniform(.012,.045),mat(rd.choice(E)),None,(0,0,-9),1,.2); a,b,t0=rd.uniform(-1.5,1.5),rd.uniform(-.5,.6),rd.uniform(.35,1.5); on(o,lambda t,o=o,a=a,b=b,t0=t0:setattr(o,'location',(a,b,.1-4.9*(t-t0)**2) if 0<t-t0<.63 else (0,0,-9)))
    return lambda t:aim(s.camera,V((.02,-.62,-1.05))+shake(t,.03*ease((t-.2)/.4),12),V((.0,1.6,.62)),21,.03*math.sin(t*3))
def s11b():   # the 88 fires
    h=at('s11b',HIT1); s=sicily({**LOWSUN,'sun':(-.55,-.35,.42),'fogd':130},6,True,True,700,2000,lambda x,y:y<2,DRY,False); G=tiger(); G['root'].location=(1.9,13.2,0); G['root'].rotation_euler=(0,0,pi-.38); rc=lambda t:0 if t<h else .55*math.exp(-(t-h)*7); G['turret'].rotation_euler=(0,0,.10)
    on(G['gun'],lambda t:setattr(G['gun'],'location',(0,1.02-rc(t),.40))); on(G['hull'],lambda t:setattr(G['hull'],'rotation_euler',(.05*math.exp(-max(0,t-h)*6)*(t>=h),0,0))); bpy.context.view_layer.update(); m=G['gun'].matrix_world; p=m@V((0,4.95,0)); d=(m.to_3x3()@V((0,1,0))).normalized()
    flare(tuple(p),h-.03,3.0,tuple(d),30,3,.12); flare(tuple(p),h-.03,1.3,(d.y,-d.x,.1),12,4,.10); flare(tuple(p),h-.03,1.3,(-d.y,d.x,.1),12,5,.10); soft(tuple(p),h,26,2.6,1.4,seed=3,life=(.8,1.6),size=(.2,.7),cols=('#e8d8b8','#d8c8a8','#f0e2c4','#cbb998')); soft((p.x,p.y,.2),h,30,4.5,.8,seed=8,life=(.7,1.4),size=(.2,.6),cols=('#dcc48e','#d0b680','#e6d2a0','#c8ae78'))
    return lambda t:aim(s.camera,V((.35,1.2,1.15))+shake(t,.16*math.exp(-max(0,t-h)*6)*(t>=h),14),V((.75,10,1.70)),29,0)
def handsup(J,ph=0): reach(J,'R',(.17,.02,.72),(1,.2,-.2)); reach(J,'L',(-.17,.02,.72),(-1,.2,-.2))
def s12():   # a column with its hands up, walking into the evening
    s=sicily({**LOWSUN},8,True,True,700,2200,lambda x,y:abs(x)<2.2,DRY,True); quads([((0,y,.02+.002*(k%2)),(2.1+.2*math.sin(k),0,0),(0,3.1,0)) for k,y in enumerate(range(-4,80,6))],mat('#d9c293'))
    for i in range(14):
        x=(-.55,.55)[i%2]; y=5.6+1.25*i+.3*(i%3); J=gi(i,(x,y,0),0,False,None if i%3==0 else 'm1'); go(J,lambda t,x=x,y=y:(x,y+.85*t,0),4.4,i*1.1,True,.30); handsup(J)
    for x,y in ((-1.75,7.4),(1.8,11.5),(-1.8,17)): K=jerry((x,y,0),.0); go(K,lambda t,x=x,y=y:(x,y+.85*t,0),4.4,x,True,.30)
    soft((0,12,.1),-1,22,3,.8,seed=5,life=(3,5),size=(.15,.5),cols=('#e8c89a','#dcb98a','#f0d4a8','#d0ab7c')); return lambda t:aim(s.camera,V((-.15+.1*t,1.2+.55*t,1.75+.05*t)),V((.05,18,1.25)),34,0)
def whiteroad(look,seed=9,w=1.5,men=True,walls=True):
    s=sicily(look,seed,True,True,900,2600,lambda x,y:abs(x)<w+.2,DRY,True); quads([((0,y,.025+.002*(k%2)),(w+.12*math.sin(k*1.7),0,0),(0,3.1,0)) for k,y in enumerate(range(-4,120,6))],mat('#d3c096')); walls and wall(-w-.7,2,34,.95,4); return s
def s13():   # one week in
    s=whiteroad({**SICILY,'sun':(.50,-.45,.62)}); 
    for i,(x,y) in enumerate(((-.15,4.2),(.95,7.4),(-.85,9.6),(.7,13.0),(-.7,16))): J=ang((x,y,0)) if i==0 else gi(i+1,(x,y,0)); go(J,lambda t,x=x,y=y:(x,y+1.25*t,0),5.4,i*1.3,True,.42); i==0 and on(J['head'],lambda t,J=J:setattr(J['head'],'rotation_euler',(0,0,.45*math.sin(t*2.2+.4))))
    return lambda t:aim(s.camera,V((.75-.1*t,.7+1.2*t,1.35)),V((-.10,14+t,1.30)),33,0)
def boot(par=None):   # brown service shoe and canvas legging, toe +Y, ankle joint at the origin
    L,L2,S,C,C2=mat('#6b4428'),mat('#7d5232'),mat('#2e2018'),mat('#a39a72'),mat('#8f8762'); e=empty('boot',par); sec=lambda y,w,z0,z1:[(-w,y,z0),(w,y,z0),(w*1.05,y,z0+(z1-z0)*.5),(w*.55,y,z1),(-w*.55,y,z1),(-w*1.05,y,z0+(z1-z0)*.5)]
    loft([sec(-.085,.030,-.075,.02),sec(-.05,.040,-.085,.05),sec(.02,.042,-.085,.045),sec(.08,.047,-.085,.005),sec(.13,.048,-.085,-.018),sec(.175,.036,-.083,-.030),sec(.195,.018,-.078,-.045)],[L,L2],lambda p:1 if p.center.y>.12 else 0,e); loft([[(x*1.08,y*1.03-.001,z) for x,y in ((-.030,-.09),(.030,-.09),(.046,-.02),(.049,.11),(.036,.18),(.012,.202),(-.012,.202),(-.036,.18),(-.049,.11),(-.046,-.02))] for z in (-.105,-.083)],S,None,e)
    loft([[(w*math.cos(a),d*math.sin(a)+o,z) for a in [2*pi*(i+.5)/10 for i in range(10)]] for z,w,d,o in ((-.045,.056,.085,.01),(.03,.052,.060,-.01),(.14,.056,.060,-.015),(.30,.068,.072,-.02))],C,None,e); [box((.05-.0*i,.006,.012),S,e,(0,.052+.014*i,-.005-.016*i),(-.7,0,0)) for i in range(4)]
    [tube((.050+.004*i,.022,.00+.06*i),(.050+.004*i,-.022,.03+.06*i),.0035,.0035,C2,e,4) for i in range(5)]; tube((0,-.01,.28),(0,-.005,.62),.074,.095,mat('#6d6a45'),e,10); tube((0,-.005,.60),(0,.06,1.7),.094,.125,mat('#6d6a45'),e,10); return e
def s13b():   # the boots, and the shot
    h=at('s13b',SHOT); s=reset({**SICILY,'sun':(.55,-.40,.60),'ao':.25,'fogd':60}); terrain(60,120,.05,1.2,('#e0cfa4','#d6c496','#e8d8b0'),(0,24,-.02),4); litter('stones',700,(-2.4,2.4),(.4,9),seed=4,size=.35,cols=('#c9b891','#b8a67e','#d6c8a2')); wall(-1.55,1,14,.9,5); [tree((sx*(4+i%3),9+i*4,-.1),3.6,i+20,OLV) for i in range(5) for sx in (1,-1)]
    A,C=boot(),boot(); v=.95; T0=h
    def foot(t,ph):   # one stride of 1.05 s; planted half of it
        q=(t/1.05+ph); n=math.floor(q); u=q-n; st=1.0; base=(n-ph)*st
        if u<.55: return base,0,0
        k=(u-.55)/.45; return base+st*ease(k),.17*math.sin(pi*k),.55*math.sin(pi*min(1,k*1.3))*(1-k)-.35*math.sin(pi*k)*k
    def fn(t):
        a=min(t,T0+.02); yl,zl,rl=foot(a,.10); yr,zr,rr=foot(a,.60); d=max(0,t-T0-.02); j=ease(d/.16); g=ease((d-.30)/.5)
        A.location=(-.12,2.15+yl+.16*ease((d-.1)/.4),.105+zl*(1-j)); A.rotation_euler=(-rl*(1-j),0,.06); C.location=(.13+.10*j,2.15+yr-.22*j,.105+zr*(1-j)+.16*j*(1-.35*g)); C.rotation_euler=(-rr*(1-j)+.45*j*(1-.2*g),.20*j,-.10-.25*j)
    on(A,fn); on(C,lambda t:None); tyx=2.15+foot(T0,.60)[0]; lib('nadal').chunks((.14,tyx+.24,.03),h,5,16,1.6,.016,('#e0cfa4','#c9b488','#a89468')); soft((.14,tyx+.24,.03),h,22,.40,.38,seed=4,life=(.5,1.1),size=(.03,.11),cols=('#e8d8b0','#dcca9c','#f0e4c4','#d0bd8e')); flare((.14,tyx+.22,.05),h-.01,.22,(0,-.3,1),9,3,.05)
    return lambda t:aim(s.camera,V((.86,.45+.55*min(t,h+.1),.42))+shake(t,.02*math.exp(-max(0,t-h)*6)*(t>=h),14),V((.04,2.35+.72*min(t,h+.1),.24)),32,0)
def cot(loc,rot=0,man=False):
    e=empty('cot',None,loc,(0,0,rot)); box((.78,1.95,.05),mat('#8a8258'),e,(0,0,.44)); [tube((sx*.38,sy*.9,0),(-sx*.1+sx*.38,sy*.6,.44),.022,.022,mat('#9a7a52'),e,4) for sx in (1,-1) for sy in (1,-1)]; box((.72,1.3,.10),mat('#6f7046'),e,(0,-.25,.50)); box((.52,.34,.11),mat('#efe8d8'),e,(0,.72,.52),(.1,0,0)); return e
def s14():   # out of the tent, back into the light
    s=reset({**SICILY,'sun':(-.25,.60,.62),'ao':.4,'beams':.7,'fogd':95,'amb_up':'#a4a8b4','amb_dn':'#8f7d5c','mist':7}); terrain(260,60,.2,9,DRY,(0,120,-.12),4); box((7,11,.06),mat('#a8946a'),None,(0,3.0,-.02)); K=mat('#c2b98a'); K2=mat('#a8a076'); W=3.0
    for sx in (1,-1): obj('side',[(sx*W,-2,0),(sx*W,8,0),(sx*W,8,1.75),(sx*W,-2,1.75)],[(0,1,2,3)],K2); obj('roof',[(sx*(W+.1),-2,1.75),(sx*(W+.1),8,1.75),(0,8,3.3),(0,-2,3.3)],[(0,1,2,3)],K); obj('front',[(sx*W,8,0),(sx*.85,8,0),(sx*.60,8,2.35),(0,8,2.75),(0,8,3.3),(sx*W,8,1.75)],[(0,1,2,3,4,5)],K2); obj('flap',[(sx*.85,8,0),(sx*.60,8,2.35),(sx*1.45,9.0,2.2),(sx*1.6,9.0,.05)],[(0,1,2,3)],K)
    [tube((0,y,0),(0,y,3.25),.05,.045,mat('#8a6a48'),None,7) for y in (-.5,7.0)][:0]; [cot((sx*2.25,y,0),pi/2*sx) for sx in (1,-1) for y in (2.4,4.1,5.8)]; M=ang((0,0,0),0); go(M,lambda t:(.0,4.3+1.35*t,0),5.3,.4,True,.40); tube((-1.1,6.6,0),(-1.1,6.6,1.5),.02,.02,mat('#d8d4c4'),None,5); ico(.10,mat('#a8c4b8'),None,(-1.1,6.6,1.5),1)
    tree((-4.5,22,0),4.5,3,OLV); tree((5,27,0),5,4,OLV); ridge(430,75,'#c9ae84',4,1900,170,0,-8); T2=lib('loren-anderson').truck(3.4,17,.3); motes(50,((-2,2),(2,8),(.4,2.6)),4,(.004,.010)); return lambda t:aim(s.camera,V((.35-.05*t,-.3+.55*t,1.45)),V((-.05,8,1.20)),35,0)
def s15():   # one man, a long road, the mountains
    s=whiteroad({**LOWSUN,'sun':(.45,.72,.28),'fogd':210},11,1.35); ridge(300,105,'#9a7c86',9,1500,140,-40,-6); ridge(420,170,'#b89498',12,1900,160,80,-8); J=ang((0,0,0)); go(J,lambda t:(.05,5.6+1.15*t,0),5.0,0,True,.40)
    [soft((-60+i*38,290,40+8*(i%2)),.4+.55*i,7,5,3,seed=i,life=(.7,1.4),size=(2,5),cols=('#ffdca0','#f0c088','#ffe8b8','#e0a878')) for i in range(4)]; return lambda t:aim(s.camera,V((.35,1.1+.5*t,1.35+1.15*ease(t/2.5))),V((.03,24,2.35)),33,0)
def valley(look=RAIN,seed=4,skip=3.1,house=True):
    s=reset({**look}); terrain(360,110,.45,12,MUD,(0,120,-.25),seed); quads([((0,0,-9),(1,0,0),(0,1,0))],mat(MUD[0])); litter('stones',700,(-15,15),(1,40),seed=2,skip=lambda x,y:abs(x)<skip,cols=('#77716a','#68625c','#857f76')); litter('tufts',2600,(-18,18),(1,55),seed=3,skip=lambda x,y:abs(x)<skip,cols=('#7c8456','#6c744a','#8c8e62')); litter('branches',160,(-12,12),(2,30),seed=6)
    for i in range(9):
        for sx in (1,-1): fikeb=lib('fike').bare_tree(sx*(7.0+(i*5)%9),9+i*7,5+(i%3),i*2+(sx>0))
    ridge(260,80,'#76808c',5,1300,110,-30,-6); ridge(390,135,'#8a949e',9,1700,140,70,-8); house and (lib('loren-anderson').casa(-10.5,30,.35,'#a89a84',8,4.4)); return s
def rainy(s,n=520,c=(0,6.6,2.6),size=(9,8,8),col='#dfe8ee'): R_=rain(c,size,n,11,.10,col,.0045,.45,3,.85); return R_
def s16():   # trucks and mud
    s=valley(); k0=lib('loren-anderson').truck
    for i,y in enumerate((15,26,37,48)): k0(.55,y,pi+.03*math.sin(i*2),1.5,0,i)
    for i,(x,y) in enumerate(((-2.1,6.2),(-2.5,8.4),(-2.0,10.8),(-2.4,13.4),(2.9,7.5),(3.0,11.6))): J=gi(i+1,(x,y,0),pi if x<0 and 0 else 0); go(J,lambda t,x=x,y=y:(x,y+.8*t,-.03),4.2,i*1.2,True,.34)
    rainy(s); return lambda t:aim(s.camera,V((-.95+.1*t,.6+.35*t,1.75+.2*t)),V((.10,20,1.35)),33,0)
def s16b():   # the guns on the mountain
    s=valley(GLOOM,6); [tree((x,y,0),5,i,('#3f4a44','#4a554c','#353f3c')) for i,(x,y) in enumerate(((-14,44),(13,40),(-20,60),(19,58)))]
    for i,(x,z,t0) in enumerate(((22,30,.18),(46,25,.42),(12,36,.74),(34,33,1.02),(-62,30,1.28),(18,26,1.52))): flare((x,148,z),t0,9.5,None,18,i,.26); lamp((x,143,z),'#ffc070',900,60,on=lambda t,t0=t0:math.exp(-max(0,t-t0)*9)*(t>=t0),shadow=False,beam=0) if i<4 else None
    J=ang((0,0,0),0); go(J,lambda t:(-.15,4.4+.8*t,-.03),4.2,.3,True,.34); [go(gi(i+2,(x,y,0),0),lambda t,x=x,y=y:(x,y+.8*t,-.03),4.2,i,True,.34) for i,(x,y) in enumerate(((1.15,7.2),(-1.25,9.2),(.9,12.4)))]; rainy(s,460,col='#9fb0cc'); return lambda t:aim(s.camera,V((.45,1.0+.55*t,1.25)),V((.02,24,4.1)),31,0)
def s17():   # it comes down beside the road
    h=at('s17',HIT3); s=valley({**RAIN,'fogd':90},4); X,Y=(2.6,10.2); D=[]
    for i,(x,y) in enumerate(((-.55,8.3),(.45,10.9),(-1.1,13.2),(.7,15.8))):
        J=ang((0,0,0)) if i==0 else gi(i+1,(0,0,0)); w=pi
        def fn(t,J=J,x=x,y=y,i=i):
            a=math.sin(t*4.6+i*1.3); c=math.cos(t*4.6+i*1.3); d=ease((t-h-.03-.04*i)/.30); yy=y-1.05*min(t,h+.05)
            pose(J,legL=.36*a*(1-d)+.9*d,legR=-.36*a*(1-d)+.3*d,shinL=(-.12-.45*max(0,c))*(1-d)-1.3*d,shinR=(-.12-.45*max(0,-c))*(1-d)-1.5*d,body=(-.06-.85*d,0,(.5 if i%2 else -.4)*d),head=(-.02-.35*d,0,0)); J['root'].location=(x-.35*d*(1 if x<1 else -1),yy,-.03-.55*d); J['root'].rotation_euler=(0,0,w+.35*d)
        join(J,fn)
    lib('davis').dirt((X,Y,0),h,.40); flare((X,Y,.3),h-.03,3.4,None,34,5,.12); lamp((X,Y-.8,1.2),'#ffb060',60,18,on=lambda t:math.exp(-max(0,t-h)*8)*(t>=h-.03),shadow=False,beam=.6); lib('nadal').chunks((X,Y,.3),h,7,26,9,.16,('#54463a','#63533f','#463a30')); soft((X,Y,.4),h+.03,38,3.6,3.0,seed=6,life=(1.0,2.2),size=(.25,.8),cols=('#6a6058','#7a7068','#5a524c','#857b72'))
    rainy(s); return lambda t:aim(s.camera,V((-.55+.1*t,.9+.1*t,1.30))+shake(t,.28*math.exp(-max(0,t-h)*4.5)*(t>=h),15),V((.30,13,1.35)),32,0)
def s17b():   # after: a helmet rocking in a puddle
    s=reset({**RAIN,'wet':dict(amount=.85,size=1.6),'fogd':26,'ao':.3}); terrain(60,110,.07,1.6,MUD,(0,24,-.02),8); litter('stones',260,(-3,3),(.6,9),seed=4,size=.5,cols=('#77716a','#68625c','#857f76')); e=empty('lone',None,(.05,2.35,.03)); hd=empty('h',e,(0,0,.10)); helmet(hd,'m1',.0,1.0); on(e,lambda t:setattr(e,'rotation_euler',(pi+.16+.20*math.exp(-t*1.6)*math.sin(t*9),.18*math.exp(-t*1.6)*math.cos(t*9),.5)))
    e.location.z=.235; rd=random.Random(4)
    for i in range(46): o=ico(rd.uniform(.012,.04),mat(rd.choice(MUD)),None,(0,0,-9),1,.25); a,b,t0=rd.uniform(-1.1,1.1),rd.uniform(1.2,4.5),rd.uniform(-.5,.8); on(o,lambda t,o=o,a=a,b=b,t0=t0:setattr(o,'location',(a,b,max(.02,2.6-4.9*(t-t0)**2)) if t>t0 else (0,0,-9)))
    soft((0,5.5,.2),-.6,26,3.4,1.4,seed=6,life=(1.8,3),size=(.08,.28),cols=('#6a6058','#7a7068','#5a524c','#857b72')); rainy(s,300,(0,4.0,1.4),(4,4.4,4)); return lambda t:aim(s.camera,V((-.30+.06*t,.72+.04*t,.52)),V((.03,2.5,.19)),33,.04)
def s18():   # a medic, and the left leg
    s=valley({**RAIN,'fogd':60},9,2.0,False); wall(4.25,-5,5,1.15,7,True,('#8a857c','#7a756d','#969088')); J=ang((0,0,0),pi,False); seat(J,.0,.18,1.50); J['root'].location=(-.28,3.72,J['root'].location.z-.02); J['root'].rotation_euler=(0,0,pi+.12); pose(J,legL=1.50,shinL=-.10,legR=1.55,shinR=-.95,head=(.12,0,.25)); reach(J,'R',(.32,.10,-.02)); reach(J,'L',(-.30,.14,-.02)); [tube((0,0,-z),(0,0,-z-.055),.092-.0*k,.092,mat(('#f2ede0','#e4ddcc')[k%2]),J['shinL'],9) for k,z in enumerate((.10,.155,.21,.265))]
    M=gi(0,(.62,2.72,0),.72,False); kneel(M,0,-.50); M['root'].location=(.66,2.55,M['root'].location.z); hd=M['head']; [(disc(hd,(sx*.165,.0,.115),(sx,0,.25),.060,mat('#f4efe4'),12),quads([((sx*.172,0,.115),(0,.036,0),(-sx*.003,0,.012)),((sx*.172,0,.115),(0,.012,0),(-sx*.009,0,.036))],mat('#c8322c'),hd)) for sx in (1,-1)]; box((.075,.10,.09),mat('#f4efe4'),M['armL'],(-.03,0,-.16)); box((.09,.05,.02),mat('#c8322c'),M['armL'],(-.03,0,-.16)); box((.02,.05,.06),mat('#c8322c'),M['armL'],(-.072,0,-.16)); box((.30,.16,.24),mat('#8a8258'),None,(1.25,2.5,.10),(0,0,.4)); helmet(empty('hh',None,(-.95,3.35,.05)),'m1',.0,1.0)
    def fn(t): a=t*7.5; reach(M,'R',(.06+.07*math.cos(a),.50+.05*math.sin(a),.04+.09*math.sin(a)),(1,-.3,-.2)); reach(M,'L',(-.10,.48,-.02),(-1,-.3,-.2)); hd.rotation_euler=(-.35,0,0)
    on(M['armR'],fn); [on(M[k],lambda t:None) for k in ('foreR','armL','foreL','head')]; rainy(s,300,(0,4.2,2.2),(5,4.4,6)); return lambda t:aim(s.camera,V((-.62+.10*t,.35+.10*t,1.32)),V((.10,3.3,.50)),33,0)
def s19():   # a ward with tall windows
    s=lib('pirga').bay_room({**ROOM,'sun':(.25,-.72,.42),'beams':.45,'fogd':0}); J=fig('#7a86a8','#7a86a8','#d9a27c','#2a1e18',None,'#7a86a8',h=1.74); J['root'].location=(-.25,-2.9,0); cot((.1,-3.3,0),pi/2); seat(J,.10,.02,1.35); J['root'].location=(.0,-3.45,J['root'].location.z); J['root'].rotation_euler=(0,0,pi); pose(J,legL=1.05,shinL=-.35); [tube((0,0,-z),(0,0,-z-.06),.094,.094,mat('#f4efe2'),J['shinL'],9) for z in (.06,.12,.18,.24)]; reach(J,'L',(-.34,.06,.0)); reach(J,'R',(.34,.06,.0)); on(J['head'],lambda t:setattr(J['head'],'rotation_euler',(.02,0,-.35+.35*ease(t/1.2)))); on(J['shinL'],lambda t:setattr(J['shinL'],'rotation_euler',(-.60+.42*ease((t-.15)/.8),0,0)))
    for o,r in ((empty('crutch',None,(.85,-3.0,0),(-.16,.10,0)),0),): tube((0,0,0),(0,0,.75),.02,.02,mat('#b98a52'),o,6); [tube((0,0,.70),(sx*.07,0,1.25),.016,.016,mat('#b98a52'),o,5) for sx in (1,-1)]; box((.20,.05,.05),mat('#d8cdb8'),o,(0,0,1.27))
    motes(50,((-2,2),(-5,0),(.4,2.8)),4,(.004,.010)); return lambda t:aim(s.camera,V((.75-.15*t,.55-.25*t,1.45)),V((.02,-4.4,1.22)),33,0)
def typewriter(loc,rot=0):
    e=empty('tw',None,loc,(0,0,rot)); K,G=mat('#24262a'),mat('#3a3d42'); loft([[(-.17,-.17,0),(.17,-.17,0),(.17,.15,0),(-.17,.15,0)],[(-.17,-.16,.05),(.17,-.16,.05),(.16,.15,.16),(-.16,.15,.16)]],K,None,e); [tube((x*.030-.013*r,-.15+.032*r,.055+.011*r),(x*.030-.013*r,-.15+.032*r,.070+.011*r),.011,.011,mat('#e6e0d0'),e,7) for r in range(4) for x in range(-4,5)]; c=empty('car',e,(0,.09,.19)); tube((-.20,0,0),(.20,0,0),.024,.024,G,c,9); [tube((sx*.20,0,0),(sx*.23,0,0),.030,.030,K,c,9) for sx in (1,-1)]; obj('paper',[(-.10,.0,.0),(.10,.0,.0),(.10,.06,.24),(-.10,.06,.24)],[(0,1,2,3)],mat('#f8f2e2'),None,c); return e,c
def s19b():   # a desk of his own
    s=reset({**ROOM,'sun':(-.55,-.50,.60),'beams':.3,'fogd':0,'amb_up':'#a8a8a8','amb_dn':'#8c7a5c'}); box((9,9,.06),mat('#9a8258@earth'),None,(0,3,-.03)); box((9,.06,3.2),mat('#8f8a5e@cloth'),None,(0,5.4,1.6)); D=mat('#8a6440@wood'); box((1.7,.75,.05),D,None,(0,3.05,.76)); [box((.42,.62,.72),D,None,(sx*.60,3.05,.37)) for sx in (1,-1)]; box((1.6,.03,.40),D,None,(0,2.72,.52)); box((2.7,.05,.62),mat('#3f4a34'),None,(0,5.30,2.50)); [noshade(letters(x,z_,mat('#f4e6b8'),None,(0,5.265,h_))) for x,z_,h_ in (('3485TH ORDNANCE',.27,2.63),('MAINTENANCE COMPANY',.19,2.33))]
    J=ang((0,3.72,0),pi,False,None); seat(J,.06,-.06,1.45); J['root'].location=(0,3.78,J['root'].location.z); w,c=typewriter((0,3.02,.785),pi); [box((.24,.32,.012),mat(('#f4ecd8','#e6dcc2','#efe6d0')[i%3]),None,(-.60+.01*(i%3),3.05+.01*(i%2),.79+.013*i),(0,0,.06*math.sin(i*3))) for i in range(13)]; [box((.24,.32,.012),mat(('#f4ecd8','#d9c9a0')[i%2]),None,(.62,3.08,.79+.013*i),(0,0,.08*math.sin(i*2))) for i in range(6)]; tube((.38,2.90,.785),(.38,2.90,.88),.042,.045,mat('#8f958f'),None,9)
    def fn(t): a=t*15; reach(J,'R',(.13+.02*math.sin(t*5),.55,.02+.022*max(0,math.sin(a)))); reach(J,'L',(-.13+.02*math.sin(t*4),.55,.02+.022*max(0,math.sin(a+2.2)))); c.location=(.07-.13*((t*.62)%1),.09,.19); J['head'].rotation_euler=(-.30+.03*math.sin(t*3),0,.02)
    join(J,fn); on(c,lambda t:None); motes(36,((-2,2),(1,5),(.6,2.4)),5,(.003,.008)); hk=empty('hk',None,(1.55,5.2,1.55)); helmet(hk,'m1',0,1.0); return lambda t:aim(s.camera,V((-.75+.35*t,.35+.10*t,1.55)),V((.02,3.7,1.25)),33,0)
def s20():   # the yard: trucks, guns, and a man with a list
    s=reset(SHOP); surface('metal','#565a38'); terrain(260,80,.10,8,('#b39a72','#a88f68','#bea67e'),(0,90,-.06),5); litter('stones',900,(-14,14),(1,40),seed=3,size=.6); k0=lib('loren-anderson').truck; k0(-3.4,11,.5+pi); k0(3.9,15,pi-.45); k0(-4.2,20,pi+.35); k0(4.6,26,pi-.3); S=sherman(); S['root'].location=(.3,23,0); S['root'].rotation_euler=(0,0,pi-.5)
    for x,y,r in ((2.55,8.6,.5),(3.6,10.2,.4)): e=empty('atg',None,(x,y,0),(0,0,pi+r)); g=at_gun(e); 
    [tube((1.9+.0*i,5.9+.62*i,.42),(3.2,5.9+.62*i,.42),.42,.42,mat('#2a2826'),None,12) for i in range(0)]; [box((1.0,.5,.45),mat(('#6f7a4a','#5f6a40')[i%2]),None,(-2.6+.1*i,7.0+.1*i,.23+.46*i),(0,0,.1*i)) for i in range(3)]; [lib('craig') and tube((-2.2,8.9+.0*i,.11+.24*i),(-2.2,8.9,.34+.24*i),.46,.46,mat('#2a2826'),None,14) for i in range(3)]
    for i,(x,y,r,kk) in enumerate(((-1.75,10.6,1.2,1),(2.0,9.2,-1.0,1),(1.6,14.3,-1.2,0),(-1.9,18.6,1.1,0))):
        M=gi(i,(x,y,0),r,False,'overseas' if i%2 else None); kk and kneel(M,0,-.3); on(M['armR'],lambda t,M=M,i=i:reach(M,'R',(.14+.05*math.sin(t*6+i),.44,.25+.07*math.cos(t*6+i)))); on(M['foreR'],lambda t:None); reach(M,'L',(-.14,.42,.30))
    J=ang((0,0,0),pi,False,'cap'); go(J,lambda t:(-.25+.05*t,8.3-1.15*t,0),5.0,0,True,.38); b=box((.24,.012,.32),mat('#c9a26a'),J['body'],(-.06,.34,.20),(-.75,0,0)); box((.20,.008,.26),mat('#f8f2e2'),J['body'],(-.06,.33,.215),(-.75,0,0)); J['head'].rotation_euler=(-.22,0,0); reach(J,'L',(-.16,.30,.14)); on(J['armR'],lambda t:reach(J,'R',(.06+.03*math.sin(t*9),.34,.30+.015*math.cos(t*11)))); on(J['foreR'],lambda t:None)
    lib('loren-anderson').casa(-13,44,.3,'#dcc8a4',10,5); ridge(300,70,'#a8a48c',6,1400,120,0,-6); return lambda t:aim(s.camera,V((.75-.15*t,1.0,1.42)),V((-.05,9,1.25)),33,0)
def cloth(s,c='#27304a',y=.30): box((9,.1,9),mat(c+'@cloth'),None,(0,y,0)); 
MED=dict(sun=(-.50,-.62,.60),sunc='#ffe6bc',sunp=2.9,amb_up='#a4a8bc',amb_dn='#7a6e72',fog='#3a3a4a',fogd=0,sky_top='#3a3a4a',sky_hor='#3a3a4a',sky_bot='#2a2a38',ao=0,beams=0)
def bstar(e): lib('kaczmarek').bronze_star(e); q=[o for o in e.children if o.name.startswith('box')][-1]; bpy.data.objects.remove(q)   # without the V
def s21(): 
    s=reset(MED); cloth(s,'#4f5a3a'); e=empty('m',None,(0,0,0)); bstar(e); on(e,lambda t:setattr(e,'rotation_euler',(0,.02*math.sin(t*3),.55*math.exp(-t*2.2)*math.cos(t*5)))); return lambda t:aim(s.camera,V((.25-.1*t,-7.2+.5*t,.55)),V((0,0,.20)),37,0)
def oakleaf(par,loc,k=.16):   # the small bronze cluster
    e=empty('oak',par,loc); G,G2=mat('#c08a3c'),mat('#e0b060'); 
    for a,sx in ((1.05,1),(-1.05,-1),(0,0)):
        pts=[]; n=14
        for i in range(n): u=2*pi*i/n; r=1+.20*math.cos(u*5); x=.30*r*math.sin(u); z=.62*math.cos(u)*(1+.05*math.cos(u*5))+.62; pts.append((x,z))
        R_=Matrix.Rotation(a,2); q=[(R_@V(p).to_2d()) if 0 else (p[0]*math.cos(a)+p[1]*math.sin(a),-p[0]*math.sin(a)+p[1]*math.cos(a)) for p in pts]; loft([[(x*k,0,z*k) for x,z in q],[(x*k*.9,-.045,z*k*.9) for x,z in q]],[G,G2],lambda p:1 if p.normal.y<-.5 else 0,e)
    [ico(.16*k,G2,e,(x*k,-.06,z*k),1) for x,z in ((-.22,-.10),(.22,-.10),(0,.16))]; return e
def s21b():
    s=reset(MED); cloth(s); e=empty('m',None,(0,0,0)); lib('hackford').purple_heart(e); o=oakleaf(e,(0,-.03,1.66),.34); on(e,lambda t:setattr(e,'rotation_euler',(0,.02*math.sin(t*3),.35*math.exp(-t*1.6)*math.cos(t*4)))); k=lambda t:ease((t-.9)/1.3)
    def g(t): u=ease((t-1.15)/.5); o.location=(0,-.03-1.6*(1-u),1.66+.5*(1-u)); o.scale=(.001 if t<1.1 else .6+.4*u,)*3; o.rotation_euler=(0,0,2.2*(1-u))
    on(o,g); return lambda t:aim(s.camera,V((-.45+.25*t,-8.2+3.0*k(t),.9+.5*k(t))),V((0,0,.42+.80*k(t))),37,0)
def s22():   # the same street, the other way
    s=brooklyn({**BKLYN,'sun':(.45,.55,.50),'sunc':'#ffd89a','fogd':120},7); J=ang((0,0,0),pi,False,'cap'); go(J,lambda t:(-.10,9.4-1.25*t,0),5.3,0,True,.40); bag=tube((.40,.0,-.78),(.37,.0,-.16),.15,.13,mat('#8a8a62'),J['body'],9); tube((.37,0,-.18),(.35,0,-.10),.10,.03,mat('#7d7d58'),J['body'],7); reach(J,'R',(.34,.02,-.12),(.3,-1,0)); pose(J,armL=.1,foreL=.25); [box((.05,.02,.05),mat('#e8c34a'),J['body'],(-.13+.05*i,.155,.34)) for i in range(2)]
    for i,(x,y,w) in enumerate(((-4.4,10,-.9),(4.4,13.5,.9),(4.3,8.6,1.1))): K=person(('#8f5a5a','#5a7a6a','#7a6a9a')[i],'#4a4440','#e0ae88','#3b2a1c',1.62,('#4f5f7a','#8a6a50','#5a5a7a')[i],loc=(x,y,.12),rot=w*pi/2+(pi if 0 else 0))
    for i in range(7): z=5.2+.25*(i%2); yy=12+i*7; [obj('bunt',[(-5.8+1.16*j,yy,z-.9*(1-(j/5-1)**2)),(-5.8+1.16*j+.55,yy,z-.9*(1-((j+.5)/5-1)**2)),(-5.8+1.16*j+.28,yy,z-.55-.9*(1-((j+.25)/5-1)**2))],[(0,1,2)],mat(('#c43a3a','#f4efe4','#34508f')[(i+j)%3])) for j in range(10)]
    lib('davis').gulls((-6,50,18),4,3,(2,0,0)); return lambda t:aim(s.camera,V((.55-.12*t,1.3,1.30)),V((-.05,18,2.5)),31,0)
def s23():   # behind glass
    s=reset({**ROOM,'sun':(-.50,-.60,.55),'amb_up':'#b0aeb8','amb_dn':'#94866f','beams':0,'sunp':2.5}); box((9,.1,6),mat('#8f9a94'),None,(0,2.6,1.6)); W=mat('#5a3826@wood'); f=empty('sb',None,(0,2.48,1.66)); box((1.02,.03,1.22),mat('#26304c@cloth'),f,(0,.03,0)); [box(z,W,f,l) for z,l in (((.07,.12,1.32),(-.53,0,0)),((.07,.12,1.32),(.53,0,0)),((1.13,.12,.07),(0,0,.645)),((1.13,.12,.07),(0,0,-.645)))]
    a=empty('bs',f,(-.24,-.01,.17)); a.scale=(.125,)*3; bstar(a); b=empty('ph',f,(.22,-.01,.17)); b.scale=(.125,)*3; lib('hackford').purple_heart(b); oakleaf(b,(0,-.03,1.66),.34); G=mat('#5f6644'); 
    for k in range(2): obj('chev',[(-.10,-.0,-.36-.05*k),(0,-.0,-.29-.05*k),(.10,-.0,-.36-.05*k),(.10,-.0,-.385-.05*k),(0,-.0,-.315-.05*k),(-.10,-.0,-.385-.05*k)],[(0,1,4,5),(1,2,3,4)],mat('#d8cfa8'),None,f)
    for k in (-.018,): box((.055,.004,.014),mat('#d8cfa8'),f,(0,0,-.475)); box((.014,.004,.055),mat('#d8cfa8'),f,(0,0,-.49))
    gl=noshade(quads([((-.16,-.065,.06),(.055,0,.0),(.20,0,.52)),((.10,-.065,-.02),(.018,0,0),(.20,0,.52))],mat('#ffffff',1,.13,False),f)); on(gl,lambda t:setattr(gl,'location',(-.10+.09*t,0,0)))
    J=lib('patton').guest(1,(.56,1.55,-.06),.18,1.78); [on(J[k],lambda t:None) for k in ('head',)]; return lambda t:aim(s.camera,V((-.22+.10*t,-.55+.22*t,1.50)),V((.10,2.5,1.48)),29,0)
def s24():   # the last page she filled, and the one she did not
    s,b=album(PAPER,True,None); extras(); k=lambda t:ease(t/2.3); return lambda t:aim(s.camera,V((-.75+1.00*k(t),-2.05+.05*t,1.95-.05*t)),V((-.48+1.02*k(t),-.06,.03)),33,0)
def warmini(b,t0):   # the whole road, out of the empty page
    def R_(d): r=empty('pop',b,(0,0,.006)); pop(r,t0+d,.55); return r
    r=R_(0); E=('#cdb173','#c4a668','#d8bf84'); [loft([ring_z(0,w,d,9),ring_z(h*.6,w*.6,d*.6,9),ring_z(h,w*.15,d*.15,9)],mat(E[i%3]),None,r,loc=(x,y,0)) for i,(x,y,w,d,h) in enumerate(((.25,.70,.24,.11,.20),(.62,.74,.30,.10,.30),(1.02,.70,.24,.12,.22)))]
    r=R_(.12); [tree((x,y,0),.20,i,OLV,r) for i,(x,y) in enumerate(((.10,.48),(.44,.52),(1.16,.50),(.90,.44),(.12,.10)))]; e=lib('loren-anderson').casa(0,0,0,'#e6d3ae'); e.parent=r; e.scale=(.030,)*3; e.location=(1.05,.28,0)
    r=R_(.22); 
    for i,(x,y) in enumerate(((.30,.33),(.55,.40),(.78,.34))): G=tiger(); G['root'].parent=r; G['root'].scale=(.034,)*3; G['root'].location=(x,y,0); G['root'].rotation_euler=(0,0,pi+.15)
    quads([((.10+.12*i,-.02+.10*math.sin(i*.8),.0075),(.065,.0,0),(0,.045,0)) for i in range(10)],mat('#d8c08c'),b); r=R_(.34)
    for i in range(7): J=gi(i,(0,0,0),-pi/2); J['root'].parent=r; J['root'].scale=(.085,)*3; J['root'].location=(.16+.14*i,-.02+.10*math.sin((i*.14+.06)/.12*.8),0)
    r=R_(.46); e=lib('loren-anderson').truck(0,0,-pi/2); e.parent=r; e.scale=(.042,)*3; e.location=(.26,-.36,0); e=lib('loren-anderson').truck(0,0,-pi/2); e.parent=r; e.scale=(.042,)*3; e.location=(.98,-.36,0)
    r=R_(.58); J=ang((0,0,0),pi,False,'cap'); J['root'].parent=r; J['root'].scale=(.17,)*3; J['root'].location=(.62,-.46,0)
def s25():
    s,b=album(PAPER,True,None); extras(); warmini(b,.02); k=lambda t:ease(t/2.2); return lambda t:aim(s.camera,V((.25+.22*k(t),-2.0+.50*k(t),1.85-.66*k(t))),V((.54+.08*k(t),-.06+.0*k(t),.04)),32,0)
COUNT_SHOTS=()
LABELS=[(0,3.2,['TRUE STORY'],285),(5.7,7.6,['ANGELO DURANTE','BROOKLYN, NEW YORK'],285),(12.4,13.6,['CAMP CROFT, SOUTH CAROLINA'],285),(23.5,25.5,['JULY 10, 1943','SICILY'],285),(38.9,41.2,['JULY 17, 1943','ONE WEEK LATER'],285),(45.7,47.2,['OCTOBER 1943','ITALY'],285),(64.6,67.2,['SUMMER 1945','BROOKLYN, NEW YORK'],285),(72.9,75.0,['ANGELO DURANTE','180TH INFANTRY REGIMENT'],285)]
SOURCE=(72.9,'SOURCE: NATIONAL PURPLE HEART HONOR MISSION')
HITS=[(HIT1,2),(HIT3,3)]
FLASHES=[(HIT1,.08),(HIT3,.10)]
INSERTS=[(30.15,32.05,'number',dict(to=17,label='TIGER TANKS'))]
