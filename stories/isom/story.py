"""Luther Isom: one porch in Alabama, and what it was not told."""
import random
from lp import *
SLUG='isom'; FPS=30; END=73.4; PCT=67
VOICE='am_michael'; SPEED=1.12
SAY={'1940':'nineteen forty','December 7th, 1941':'December seventh, nineteen forty-one','1947':'nineteen forty-seven','1,177':'One thousand, one hundred and seventy-seven','300':'three hundred','Isom':'Eye-sum','December 23rd':'December twenty-third'}
L=[
("s01","Two days before Christmas, his family gets the news.",0.25),
("s01","He's missing.",0.45),
("s02","But he isn't missing.",0.2),
("s03","He's been dead for thirteen days.",0.6),
("s04","Luther Isom, from Huntsville, Alabama. They called him Luke.",0.3),
("s05","His father worked on road crews.",0.3),
("s06","In 1940, at nineteen, Luke joined the Navy.",0.3),
("s07","His ship was the USS Arizona.",0.5),
("s08","December 7th, 1941. Pearl Harbor.",0.35),
("s09","A bomb goes through her deck, and into the gunpowder.",1.75),
("s11","1,177 men are killed.",0.4),
("s12","Luke is still alive. Badly wounded.",0.4),
("s13","He lives three more days. He was twenty.",0.8),
("s14","But at home, nobody knows.",0.45),
("s15","December 23rd: missing.",0.4),
("s16","Christmas Eve: killed in action.",1.5),
("s18","He's buried in Hawaii. Four thousand miles away.",0.35),
("s18","So, is that where he stays?",0.5),
("s19","His brother joins the Navy.",0.4),
("s20","Then in 1947, families get a choice.",0.25),
("s21","Leave them there, or bring them home.",0.6),
("s22","Luke comes home.",0.9),
("s23","More than 300 people come to his funeral.",0.35),
("s24","The city opens new ground for its war dead.",0.25),
("s25","He is the first one laid there.",0.45),
("s26","Today, his brother lies beside him.",0.6),
("s27","The first news said he was missing.",0.35),
("s28","Now they know where he is.",1.3),
]
T={'s01':(0,3.3),'s01b':(3.3,4.5),'s02':(4.5,8.05),'s04':(8.05,11.85),'s05':(11.85,13.9),'s06':(13.9,17.3),'s07':(17.3,19.6),'s08':(19.6,22.95),'s09':(22.95,24.75),'s09b':(24.75,26.05),'s10':(26.05,27.95),'s11':(27.95,31.1),
   's12':(31.1,33.6),'s13':(33.6,36.6),'s14':(36.6,38.6),'s15':(38.6,40.7),'s16':(40.7,44.1),'s18':(44.1,47.35),'s18b':(47.35,49.15),'s19':(49.15,51.1),'s20':(51.1,54.55),'s21':(54.55,56.65),'s22':(56.65,58.65),'s23':(58.65,61.55),
   's24':(61.55,64.1),'s25':(64.1,66.0),'s26':(66.0,68.6),'s27':(68.6,70.65),'s28':(70.65,73.4)}
HIT1=24.55; BOOM=26.10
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
def at(n,x): return x-T[n][0]   # film time -> shot time
SKF,HRF='#dba07a','#5a3a22'; NAVY='#2b3658'; WHT='#f4f1e6'
# ---------------------------------------------------------------- the porch
PCAM=(V((-.55,-6.6,1.75)),V((.0,8,1.55)))
def porch(look,leaf='bare',lit=False,open_=False,wreath=False,grass=('#8f9455','#9b9f5e','#838a4e'),swing=True):
    """a small wooden house, always seen from the same spot. leaf: bare green gold all (all = sets for the time-lapse)"""
    s=reset(look); terrain(260,34,.12,14,grass,(0,60,-.14),3); H={}; e=H['e']=empty('house',None,(0,8,0)); W,W2,R,T_,D=mat('#e3dcc8'),mat('#c9c1aa'),mat('#7a5a52'),mat('#f4efe2'),mat('#8f7a62')
    box((8.4,7,3.0),W,e,(0,3.5,2.05)); quads([((0,-.02,.75+.24*i),(4.2,0,0),(0,0,.012)) for i in range(12)],W2,e); box((8.5,7.1,.6),mat('#9a6a58'),e,(0,3.5,.28))
    loft([[(-4.9,-.35,3.5),(4.9,-.35,3.5),(4.9,7.4,3.5),(-4.9,7.4,3.5)],[(-4.7,3.4,5.7),(4.7,3.4,5.7),(4.7,3.6,5.7),(-4.7,3.6,5.7)]],R,None,e); box((.8,.8,1.6),mat('#9a5f50'),e,(2.6,3.8,6.0))
    box((6.4,2.3,.14),D,e,(0,-1.15,.55)); quads([((0,-2.31,.24),(3.2,0,0),(0,0,.24))],mat('#6f6256'),e); loft([[(-3.5,-2.6,3.05),(3.5,-2.6,3.05),(3.5,0,3.45),(-3.5,0,3.45)],[(-3.5,-2.6,3.17),(3.5,-2.6,3.17),(3.5,0,3.62),(-3.5,0,3.62)]],R,None,e); box((6.7,.14,.22),T_,e,(0,-2.35,2.96))
    for x in (-3.0,-1.05,1.05,3.0): box((.15,.15,2.35),T_,e,(x,-2.2,1.78))
    for a,b in ((-3.0,-1.05),(1.05,3.0)):
        box((b-a,.07,.07),T_,e,((a+b)/2,-2.2,1.42)); [box((.05,.05,.75),T_,e,(a+.22+.245*i,-2.2,1.02)) for i in range(7)]
    for i in range(3): box((1.9,.34,.18),D,e,(0,-2.5-.32*i,.42-.17*i))
    G=mat('#ffc766',1.04) if lit else mat('#5d727c')
    for x in (-2.35,2.35):
        box((1.45,.10,1.55),T_,e,(x,-.03,1.95)); quads([((x,-.10,1.95),(.60,0,0),(0,0,.66))],G,e); box((.05,.06,1.4),T_,e,(x,-.11,1.95)); box((1.25,.06,.05),T_,e,(x,-.11,1.95))
        if lit: [quads([((x+sx*.48,-.105,1.95),(.13,0,0),(0,0,.66))],mat('#e8a24e',1),e) for sx in (1,-1)]
    box((1.25,.10,2.35),T_,e,(0,-.03,1.72))
    if open_: quads([((0,-.09,1.66),(.5,0,0),(0,0,1.05))],mat('#ffcd78',1.04),e); d=empty('door',e,(-.5,-.10,.62),(0,0,2.0*-1)); box((1.0,.06,2.1),mat('#7a3b34'),d,(.5,0,1.05))
    else: box((1.0,.10,2.1),mat('#7a3b34'),e,(0,-.07,1.67)); quads([((0,-.13,2.25),(.3,0,0),(0,0,.32))],G,e); ico(.04,mat('#d9b46a'),e,(.38,-.16,1.6),1)
    if wreath and not open_: [ico(.085,mat(('#3f6b48','#4a7852')[i%2]),e,(.24*math.cos(2*pi*i/11),-.19,2.18+.24*math.sin(2*pi*i/11)),1,.15) for i in range(11)]; ico(.07,mat('#b5342e'),e,(0,-.25,1.95),1)
    for x,rz in ((-2.0,.25),) if swing else ():   # rocking chair
        c=empty('chair',e,(x,-1.35,.62),(0,0,rz)); K=mat('#6a4a34'); box((.55,.5,.05),K,c,(0,0,.42)); box((.55,.05,.75),K,c,(0,.26,.82),(-.18,0,0)); [tube((sx*.25,sy*.22,.05),(sx*.25,sy*.22,.42),.02,.02,K,c,4) for sx in (1,-1) for sy in (1,-1)]; [box((.04,.95,.05),K,c,(sx*.25,0,.03)) for sx in (1,-1)]; H['chair']=c
    box((1.3,13,.05),mat('#c4b08c'),None,(0,-1.4,.0)); tube((1.35,-1.2,0),(1.35,-1.2,1.08),.05,.05,mat('#7d6a54'),None,5); m=empty('mail',None,(1.35,-1.2,1.18)); box((.24,.5,.2),mat('#8f979c'),m); tube((0,-.25,.10),(0,.25,.10),.12,.12,mat('#8f979c'),m,8); box((.02,.05,.2),mat('#b5342e'),m,(-.14,.0,.14))
    B=mat('#5f4c3f'); tr=empty('tree',None,(-4.6,7.2,0)); tube((0,0,-.2),(.15,0,3.4),.34,.24,B,tr,7); rd=random.Random(4); TP=[]
    for i in range(11):
        a=2*pi*i/11+rd.uniform(-.2,.2); q=V((math.cos(a)*rd.uniform(1.2,2.9),math.sin(a)*rd.uniform(.8,2.0),rd.uniform(5.4,8.6))); p=V((.15,0,rd.uniform(2.8,3.4))); m1=p.lerp(q,.5)+V((0,0,.35)); tube(p,m1,.13,.08,B,tr,5); tube(m1,q,.08,.03,B,tr,4); TP.append(q); [tube(m1.lerp(q,rd.uniform(.2,.7)),q+V((rd.uniform(-.9,.9),rd.uniform(-.6,.6),rd.uniform(.2,1.0))),.04,.015,B,tr,4) for _ in range(3)]
    C=dict(green=('#5f8a45','#6f9a4e','#527a3c'),gold=('#c98a3a','#b5602f','#d9a548'),spring=('#9ab85c','#aac468','#8aa850')); H['leaf']={}
    for k in (('green','gold','spring') if leaf=='all' else (leaf,) if leaf!='bare' else ()):
        g=H['leaf'][k]=[]
        for i,q in enumerate(TP): g+=[ico(rd.uniform(.75,1.15),mat(C[k][(i+j)%3]),tr,q+V((rd.uniform(-.7,.7),rd.uniform(-.5,.5),rd.uniform(-.3,.5))),1,.16,(1,1,.75),i*7+j) for j in range(2)]
    for i,(x,y,h) in enumerate(((7.5,22,9),(-9,26,10),(12,34,11),(-3,36,11),(4.5,31,9))): tree((x,y,0),h,i,('#4f6f4a','#5a7a50','#466444'),None,True)
    for i in range(9): box((.09,.05,.95),T_,None,(4.9+i*.32,4.4,.45)); 
    box((3,.05,.08),T_,None,(6.2,4.4,.68)); return s,H
XM=dict(sun=(-.62,-.45,.34),sunc='#ffb982',sunp=1.9,amb_up='#8791c4',amb_dn='#6b6078',fog='#b7a0b4',fogd=120,sky_top='#4b5590',sky_hor='#f2b493',sky_bot='#b7a0b4',ao=.6)
FALL=dict(sun=(-.5,-.55,.55),sunc='#ffe0ae',sunp=2.8,amb_up='#a3bbe4',amb_dn='#94836c',fog='#f0dcb8',fogd=220,sky_top='#5b96d4',sky_hor='#f7e6bf',sky_bot='#d9cba4',ao=.6)
NITE=dict(sun=(.45,-.5,.6),sunc='#9fb4e8',sunp=1.0,amb_up='#4c5a94',amb_dn='#3a3e62',fog='#2f3c6c',fogd=130,sky_top='#1b2550',sky_hor='#46568c',sky_bot='#2f3c6c',ao=.6)
def pcam(s,t,push=.10,k=0): a,b=PCAM; aim(s.camera,a+V((.02*t,push*t+k,0)),b,33,0)
def messenger(loc,rot):
    J=fig('#4a4f46','#4a4640',SKF,'#4a3222','service','#4a4f46',loc=loc,rot=rot,h=1.76); loft([ring_z(-.26,.225,.175),ring_z(.02,.205,.155)],mat('#4a4f46'),None,J['body']); box((.34,.10,.26),mat('#6d4a30'),J['body'],(-.20,-.10,-.10)); obj('strap',[(.18,.165,.44),(.13,.175,.48),(-.24,.185,.02),(-.18,.185,.0)],[(0,1,2,3)],mat('#6d4a30'),None,J['body']); return J
def envelope(par=None,loc=(0,0,0),rot=(0,0,0),k=1,col='#efe2c2'):
    e=empty('env',par,loc,rot); e.scale=(k,)*3; box((.24,.13,.006),mat(col),e); obj('flap',[(-.118,.063,.0042),(.118,.063,.0042),(0,-.018,.0046)],[(0,1,2)],mat('#dccba4'),None,e); [tube((sx*.118,.063,.0048),(0,-.018,.0052),.0012,.0012,mat('#b8a47c'),e,4) for sx in (1,-1)]; return e
def bicycle(loc,rot):
    e=empty('bike',None,loc,(.10,0,rot)); K=mat('#3a2f30'); F=mat('#7a2f2c')
    for y in (-.55,.55):
        for i in range(12): a,b=2*pi*i/12,2*pi*(i+1)/12; tube((0,y+.33*math.cos(a),.35+.33*math.sin(a)),(0,y+.33*math.cos(b),.35+.33*math.sin(b)),.02,.02,K,e,4)
        [tube((0,y,.35),(0,y+.32*math.cos(a),.35+.32*math.sin(a)),.004,.004,mat('#b9b4aa'),e,3) for a in [i*pi/3 for i in range(6)]]
    for a,b in (((0,-.55,.35),(0,-.05,.32)),((0,-.05,.32),(0,-.18,.85)),((0,-.55,.35),(0,-.17,.80)),((0,-.05,.32),(0,.38,.78)),((0,-.17,.80),(0,.37,.86)),((0,.55,.35),(0,.36,.98))): tube(a,b,.018,.018,F,e,5)
    tube((-.24,.32,1.0),(.24,.32,1.0),.014,.014,mat('#b9b4aa'),e,5); box((.13,.24,.05),K,e,(0,-.20,.90)); return e
def s01():   # someone is on his way to the door
    s,H=porch(XM,'bare',True,wreath=True,grass=('#a39a6c','#aca378','#978e62')); J=messenger((0,0,0),0); bicycle((2.0,-.3,0),.35)
    lib('davis').march(J,lambda t:(.05,.5+1.22*t,.03),4.9,amp=.36); env=envelope(J['foreR'],(.03,.05,-.36),(1.35,0,1.3),.95)
    return lambda t:pcam(s,t,.42)
def s01b():   # the door opens
    s,H=porch({**XM,'ao':.3},'bare',True,True); J=messenger((.42,6.45,.62),.28); reach(J,'L',(-.20,.44,.27),(-1,-.4,-.7)); reach(J,'R',(.27,.06,-.1),(1,-.3,-.5)); envelope(J['body'],(-.24,.56,.33),(1.15,0,-.30),1.15)
    W=person('#6f7f96','#6f7f96','#dfa886','#6a5a4e',1.62,'#6f7f96',loc=(-.16,7.75,.62),rot=pi); ico(.10,mat('#6a5a4e'),W,(0,-.13,1.74),1); a=[(sx*.21,0,1.38) for sx in (1,-1)]; [arm(W,(sx*.21,0,1.38),(sx*.27,.14,1.14),(sx*(.05 if sx<0 else .10),.36,1.22),mat('#6f7f96'),mat('#dfa886')) for sx in (1,-1)]
    return lambda t:aim(s.camera,V((-1.35+.10*t,4.05+.30*t,2.25)),V((.06+.17*t,7.4,1.85)),33,.0)
# ---------------------------------------------------------------- Hawaii, the first grave
ISLE=dict(sun=(-.5,.45,.55),sunc='#ffeec6',sunp=2.7,amb_up='#a6c6ea',amb_dn='#90967c',fog='#d9ecee',fogd=900,sky_top='#3f8fd4',sky_hor='#f4efd4',sky_bot='#bcd8de',ao=.6)
def isle(look=ISLE,rows=9,cols=5,front=True):
    s=reset(look); gz=lambda y:-.0022*max(0,y-14)**2-.055*y; vs=[];fs=[];rd=random.Random(2); n=34
    for j in range(n+1):
        for i in range(n+1): y=-14+j*2.6; vs.append((-44+i*88/n+rd.uniform(-.5,.5),y+rd.uniform(-.5,.5),gz(y)+rd.uniform(-.05,.05)))
    for j in range(n):
        for i in range(n): a=j*(n+1)+i; fs+=[(a,a+1,a+n+2),(a,a+n+2,a+n+1)]
    M=[mat(c) for c in ('#6f9a4c','#7ca756','#648e44')]; obj('hill',vs,fs,M,[rd.randrange(3) for _ in fs]); terrain(5000,70,1.6,30,('#2f86ae','#3b95ba','#2a7aa4'),(0,2500,-42),7); ridge(900,120,'#6f95a4',3,900,220,-560,-45); ridge(1200,170,'#86a8b6',5,1100,260,620,-45)
    def board(x,y,k=1): e=empty('b',None,(x,y,gz(y)-.02),(0,0,rd.uniform(-.04,.04))); e.scale=(k,)*3; P=[(-.15,0),(.15,0),(.15,.78),(0,.92),(-.15,.78)]; loft([[(a,-.025,b) for a,b in P],[(a,.025,b) for a,b in P]],mat('#f6f3ea'),None,e); quads([((0,-.03,.62-.09*i),(.09,0,0),(0,0,.012)) for i in range(3)],mat('#8d8a84'),e); m=ico(.5,mat('#a98a62'),e,(0,-.95,-.02),1,.08,(.62,1.35,.22),3); return e
    B=[]
    for j in range(rows):
        for i in range(cols): x=(i-(cols-1)/2)*1.7+(.2 if j%2 else 0); B.append(board(x,4+j*2.7))
    [palm((x,y,gz(y)),h,i,sway=.05) for i,(x,y,h) in enumerate(((-6.6,13,9),(7.0,17,10.5),(-8.5,27,10),(9.5,30,9)))]
    [cloud(60+i*16,i,None,(-600+i*330,2300,170+50*(i%3)),n=5) for i in range(5)]; return s,gz
def s02():   # ... no. He is already here
    s,gz=isle(cols=5); return lambda t:aim(s.camera,V((-.95+.12*t,.35+.32*t,1.50+.03*t)),V((.12,9,.30)),32,.0)
# ---------------------------------------------------------------- him
def gob(hd,z,k):   # white sailor hat
    r=lambda zz,w,d,n=12:[(x*k,y*k-.01,z+zz*k) for x,y,_ in ring_z(0,w,d,n)]; W=mat('#fbf8ef'); loft([r(-.005,.150,.170),r(.0,.172,.192),r(.085,.182,.200),r(.085,.160,.178),r(.05,.150,.168)],W,None,hd); loft([r(.04,.150,.168),r(.115,.128,.145),r(.13,.05,.06)],W,None,hd)
def luke():
    b,h=bust(None,shirt=NAVY,tie=None,hair=HRF,hat=None,chev=0,skin=SKF); [bpy.data.objects.remove(o) for o in list(b.children) if o.name.startswith(('collar','box'))]
    crop_hair(h,HRF); gob(h,.335,1.04); h.rotation_mode='XYZ'
    obj('vee',[(-.095,.150,.235),(.095,.150,.235),(0,.222,.03)],[(0,1,2)],mat('#f4f1e6'),None,b)
    for sx in (1,-1):   # square collar with white lines, black neckerchief
        q=[(sx*.10,.165,.245),(sx*.22,.10,.215),(sx*.24,.195,.10),(sx*.03,.236,.0),(sx*.0,.232,.03)]; obj('flap',q,[(0,1,2,3,4)],mat('#25304e'),None,b); [tube(V(q[1]).lerp(V(q[2]),0)+V((sx*d,0,0)),V(q[2])+V((sx*d,.004,-d)),.0035,.0035,mat(WHT),b,4) for d in (-.012,-.028)]; [tube(V(q[2])+V((sx*d,.006,-d*.2)),V(q[3])+V((sx*d*.2,.006,-d*.0+.018)),.0035,.0035,mat(WHT),b,4) for d in (-.012,-.028)]
        loft([[(sx*.012,.242,.035),(sx*.07,.232,.05),(sx*.05,.236,-.17),(sx*.03,.240,-.18)],[(sx*.012,.256,.03),(sx*.07,.246,.045),(sx*.05,.250,-.17),(sx*.03,.254,-.18)]],mat('#1c1a20'),None,b)
    ico(.034,mat('#1c1a20'),b,(0,.255,.035),1); return b,h
def s04():
    s=reset({**FALL,'sun':(.5,.75,.42),'ao':.4,'fogd':700,'sky_top':'#4f94d6','fog':'#dfe8e6','sunc':'#ffeccb'}); terrain(2600,60,1.2,24,('#3f86a8','#4a93b4','#387a9c'),(0,-1300,-7),7); ridge(-1400,90,'#8aa8b4',4,2200,200,0,-10); [cloud(50+i*14,i,None,(-420+i*210,-1500,150+40*(i%3)),n=5) for i in range(5)]
    [tube((-6,-1.6,z),(6,-1.6,z),.022,.022,mat('#d9dcd8'),None,5) for z in (.98,.60,.25)]; [tube((x,-1.6,-1),(x,-1.6,.98),.03,.03,mat('#d9dcd8'),None,5) for x in (-1.5,.9,3)]
    b,h=luke(); on(h,lambda t:setattr(h,'rotation_euler',(.015*math.sin(t*1.6),0,.44-.46*ease((t-.45)/.95)))); on(b,lambda t:setattr(b,'location',(0,0,.62+.005*math.sin(t*2)))); lib('davis').gulls((-3,-16,5.0),4,1,(1.2,0,.1))
    return lambda t:aim(s.camera,V((-.40+.10*t,2.78-.13*t,1.16)),V((.0,0,.97)),40,-.01)
def s05():   # red clay, shovels
    s=reset({**FALL,'sunc':'#ffdca0','fogd':150}); terrain(260,40,.5,16,('#8a9a52','#97a65c','#7d8c49'),(0,70,-.55),5); box((7.5,200,.12),mat('#b5714a'),None,(0,70,-.02)); quads([((sx*1.2,70,.045),(.35,0,0),(0,100,0)) for sx in (1,-1)],mat('#a5643f')); rd=random.Random(3)
    [tree((sx*(7+rd.uniform(0,9)),12+i*5,-.2),rd.uniform(8,13),i,('#4f6f4a','#5a7a50','#466444'),None,True) for i in range(9) for sx in (1,-1)]; ico(1.5,mat('#a5643f'),None,(2.7,6.2,0),1,.12,(1.2,1,.55),4); [ico(rd.uniform(.08,.2),mat('#b98a6c'),None,(rd.uniform(-3,3),rd.uniform(2.5,9),.05),1,.2) for _ in range(30)]
    def digman(x,y,rot,i):
        J=fig(('#7f93a8','#c9b48c','#8a8f78','#b9a98f')[i%4],('#4f5a74','#5a5148')[i%2],('#dba07a','#cf9269')[i%2],'#4a3222','fedora',('#8a7a5c','#6a5a48','#a8946c')[i%3],loc=(x,y,0),rot=rot,h=1.74); sh=empty('sh',J['body'],(.10,.36,.10),(-.62,0,.42)); tube((0,-.55,0),(0,.62,0),.018,.018,mat('#a98658'),sh,5); box((.24,.32,.02),mat('#7d8086'),sh,(0,.76,0)); lump=ico(.13,mat('#a5643f'),sh,(0,.76,.07),1,.2,(1,1.1,.6),i)
        bpy.context.view_layer.update(); M=sh.matrix_local; reach(J,'R',M@V((0,-.36,0)),(1,-.5,-.6)); reach(J,'L',M@V((0,.18,0)),(-1,-.2,-.8))
        def fn(t):
            k=((t*.62+i*.27)%1); d=ease(k/.35)*(1-ease((k-.42)/.25)); u=ease((k-.45)/.2)*(1-ease((k-.8)/.2)); pose(J,body=(-.30-.36*d+.14*u,0,(.10-.75*u)),legL=.34,shinL=-.30,legR=-.14,shinR=-.16,head=(.12*u,0,0)); lump.scale=(1,)*3 if .36<k<.62 else (.0001,)*3
        on(J['body'],fn); [on(q,lambda t:None) for q in (J['legL'],J['shinL'],J['legR'],J['shinR'],J['head'],lump)]
    digman(-.45,4.4,-.9,0); digman(1.0,6.6,.6,1); digman(-1.7,8.2,-.5,2); digman(.6,10.8,.9,3)
    r=empty('roller',None,(-.9,17,0)); K,G=mat('#3a3734'),mat('#5d6b58'); tube((-.95,-1.8,.75),(.95,-1.8,.75),.75,.75,K,r,14); [tube((sx*.85,1.5,.85),(sx*1.25,1.5,.85),.85,.85,K,r,14) for sx in (1,-1)]; tube((0,-1.6,1.55),(0,1.0,1.55),.55,.55,G,r,10); tube((0,-1.2,2.0),(0,-1.2,3.2),.16,.2,K,r,8); box((1.9,2.0,.12),G,r,(0,1.3,3.2)); [tube((sx*.85,y,1.2),(sx*.85,y,3.2),.04,.04,K,r,4) for sx in (1,-1) for y in (.5,2.1)]; on(r,lambda t:setattr(r,'location',(-.9,17-.7*t,0))); puffs((-.9,15.2,2.9),-1.2,16,.7,2.2,('#efe6d6','#d9cdb8'),4,(1.8,3.6),(.3,.7),0); [puffs((-.9,15.2-.7*q,2.9),q,9,.6,2.2,('#efe6d6','#d9cdb8'),11+int(q*10),(1.6,2.8),(.25,.6),0) for q in (-.4,.3,1.0)]
    return lambda t:aim(s.camera,V((-1.9+.55*t,-.9+.15*t,1.55)),V((.05,7.5,1.0)),33,.0)
def sailor(loc,rot,bag=True,h=1.8,hair=HRF):
    J=fig(NAVY,'#26304e',SKF,hair,None,NAVY,loc=loc,rot=rot,h=h); gob(J['head'],.055,.90); box((.40,.025,.26),mat('#25304e'),J['body'],(0,-.142,.38),(.10,0,0)); quads([((0,-.17,.262),(.19,0,0),(0,0,.006)),((0,-.172,.282),(.18,0,0),(0,0,.005))],mat(WHT),J['body'])
    if bag: g=empty('bag',J['body'],(.24,-.12,.40),(.25,.15,.0)); tube((0,.0,-.42),(0,.0,.42),.165,.17,mat('#d9cfb4'),g,9); tube((0,0,.42),(0,0,.52),.09,.12,mat('#c4b996'),g,8)
    return J
def leaving(look,leaf,grass,folks,bag=True,y0=4.4,v=1.25,h=1.8,hair=HRF):
    s,H=porch(look,leaf,grass=grass); J=sailor((0,0,0),pi,bag,h,hair); lib('davis').march(J,lambda t:(.12,y0-v*t,.03),4.9,arms=False,amp=.36); pose(J,armL=.05,foreL=.2); reach(J,'R',(.28,.10,.52),(1,-.1,-.8)) if bag else pose(J,armR=.05,foreR=.2)
    J['root'].rotation_euler=(0,0,pi)
    for i,(x,y,c,sk) in enumerate(folks):
        if sk: P=person(c,c,'#dfa886','#6a5a4e',1.62,c,loc=(x,y,.62),rot=pi+x*.1); ico(.10,mat('#6a5a4e'),P,(0,-.13,1.74),1); arm(P,(-.21,0,1.38),(-.26,.02,1.12),(-.20,.10,.92),mat(c),mat('#dfa886')); arm(P,(.21,0,1.38),(.36,.12,1.30),(.40,.18,1.56),mat(c),mat('#dfa886'))
        else: P=fig(c,'#4f5a74','#d79c74','#8a7a68',None,None,loc=(x,y,.62),rot=pi+x*.1,h=1.76); pose(P,armL=.03,armR=.03,foreL=.12,foreR=.12)
    return s,J
def s06():   # October 1940
    s,J=leaving(FALL,'gold',('#a09a58','#aca564','#928c50'),((-.62,6.75,'#8a8f78',False),(.60,6.7,'#6f7f96',True)))
    rd=random.Random(6); lib('anderson-james').falling(34,((-5,3),(0,8),(0,8)),5,('#c98a3a','#b5602f','#d9a548'),.8,.06); return lambda t:pcam(s,t,.10)
# ---------------------------------------------------------------- the ship
HARB=dict(sun=(-.55,-.35,.50),sunc='#ffe8c0',sunp=2.8,amb_up='#a6c0e8',amb_dn='#7f7f8e',fog='#f2dcc0',fogd=1700,sky_top='#3f86cf',sky_hor='#fbe2bc',sky_bot='#d9cbb8',ao=2)
FIRE=dict(sun=(-.6,-.35,.40),sunc='#ffc48c',sunp=2.5,amb_up='#8f8aa8',amb_dn='#7a565a',fog='#cf9478',fogd=900,sky_top='#5a5f88',sky_hor='#eda67a',sky_bot='#cf9478',ao=2)
def water(size=2600,loc=(0,500,-.4),n=90,amp=.9,sc=13,cols=('#3a7f9e','#458dab','#347492')): return terrain(size,n,amp,sc,cols,loc,9)
def arizona(loc=(0,0,0),rot=0,det=True,lean=0,sunk=False):
    """1941 battleship: 185 m, four triple turrets, one funnel, two tripod masts, bow toward +Y, water z=0. lean tips the foremast forward"""
    e=empty('az',None,loc,(0,0,rot)); G,D,L,K,W,TK=mat('#626f7b'),mat('#4b5661'),mat('#7b8893'),mat('#2b3037'),mat('#b4bcbf'),mat('#a58a66')
    P=[(93,.5,11.5,.3,88),(82,6.2,10.4,2.6,79),(62,12.4,9.2,8.5,60),(38,16,8.4,14.5,38),(0,16.3,7.8,15.8,0),(-34,16.1,7.6,15.2,-34),(-62,12.6,5.4,9.5,-60),(-84,6.5,5.2,3,-78),(-92,2.2,5.2,.6,-82)]
    loft([[(-w,y,z),(w,y,z),(wl,yb,-3),(-wl,yb,-3)] for y,w,z,wl,yb in P],[G,TK],lambda p:1 if p.normal.z>.6 else 0,e,'hull'); quads([((sx*16.45,y,4.9),(0,1.1,0),(0,0,.8)) for sx in (1,-1) for y in range(-24,34,8)],K,e) if det else None
    box((21,48,4.4),G,e,(0,4,9.6)); box((13,34,3.4),L,e,(0,6,13.2)); box((9,10,8),G,e,(0,18,18)); box((11,7,2.6),L,e,(0,20,21.5)); box((7,7,5),G,e,(0,-13,16.5)); tube((0,1,12),(0,0,27.5),3.6,3.3,D,e,10); tube((0,0,27.5),(0,0,28.6),3.5,3.4,K,e,10)
    F=empty('fore',e,(0,14,14),(lean*-1,0,lean*.25))
    for M,dy in ((F,0),(empty('main',e,(0,-14,12)),0)):
        fw=1 if M is F else -1; tube((0,0,-2),(0,0,27),.85,.7,L,M,7); [tube((sx*4.6,-6.0*fw,-2),(sx*.8,-.4*fw,25),.62,.5,L,M,6) for sx in (1,-1)]
        for i,(q,z) in enumerate(((7.4,24.5),(6.6,27.7),(5.8,30.7))): loft([ring_z(z,q/2,q/2,8),ring_z(z+2.4,q/2,q/2,8)],mat('#9aa5ab') if i<2 else W,None,M); loft([ring_z(z+2.4,q/2+.35,q/2+.35,8),ring_z(z+2.75,q/2+.35,q/2+.35,8)],G,None,M); quads([((q/2*.93*math.cos(a),q/2*.93*math.sin(a),z+1.4),(-math.sin(a)*q*.17,math.cos(a)*q*.17,0),(0,0,.5)) for a in [2*pi*k/8 for k in range(8)]],K,M)
        tube((0,0,33),(0,0,41),.18,.08,L,M,4); box((9,.22,.22),L,M,(0,0,36.5)) if det else None
    for y,z,sg,q in ((61,9.6,1,1),(45,13.2,1,2),(-44,11.0,-1,3),(-59,7.0,-1,4)):
        if q in (2,3): tube((0,y,7),(0,y,z),5.2,5.2,G,e,12)
        t=empty('tur',e,(0,y,z)); loft([[(-4.6,sg*5.8,0),(4.6,sg*5.8,0),(6.0,-sg*1,0),(4.4,-sg*7,0),(-4.4,-sg*7,0),(-6.0,-sg*1,0)],[(-4.2,sg*4.8,3.2),(4.2,sg*4.8,3.2),(5.4,-sg*1,3.6),(4.0,-sg*6.6,3.4),(-4.0,-sg*6.6,3.4),(-5.4,-sg*1,3.6)]],[G,D],lambda p:1 if p.normal.z>.7 else 0,t,'turret'); [tube((x,sg*5,1.8),(x,sg*18,2.5),.62,.42,L,t,7) for x in (-2.3,0,2.3)]
        if q==3: box((1.6,17,1.0),D,t,(0,2,4.6)); floatplane(t,(0,1,6.6))
    box((1.6,17,1.0),D,e,(-3.4,-80,6.6)); floatplane(e,(-3.4,-79,8.6)); tube((3.5,-87,5),(3.5,-89,14),.35,.25,L,e,5); tube((3.5,-88,7),(3.5,-97,13),.3,.2,L,e,5)
    for sx in (1,-1):
        for y in (-18,-10,-2,6): loft([[(sx*12.4+a,y-3.4,13.2) for a in (-.5,.5)]+[(sx*12.4,y-3,12.2)],[(sx*12.4+a,y,13.2) for a in (-1.2,1.2)]+[(sx*12.4,y,11.9)],[(sx*12.4+a,y+3.2,13.2) for a in (-.7,.7)]+[(sx*12.4,y+3,12.2)]],W,None,e,'boat')
        if det: [tube((sx*9.6,y,13.4),(sx*13.2,y+1,14.8),.22,.16,K,e,5) for y in (14,21,26)]; [tube((sx*9.6,y,12),(sx*9.6,y,13.5),.9,.8,L,e,7) for y in (14,21,26)]
    tube((0,-91,5),(0,-92.5,13),.12,.08,W,e,4); e['F']=1; return e,F
def floatplane(par,loc):
    r=empty('fp',par,loc); Y,S,K=mat('#8f9aa4'),mat('#b9c0c4'),mat('#2b3037'); loft([ring(*q,0,7) for q in ((3.6,.5,.5),(2,.7,.8),(-1,.5,.6),(-4.6,.12,.25))],S,None,r); [box((10.2,1.5,.16),Y,r,(0,1.2,z)) for z in (-.1,1.7)]; loft([ring(*q,-1.9,6) for q in ((4.6,.1,.1),(3,.5,.45),(-2.4,.3,.3))],S,None,r); box((3.2,.9,.1),Y,r,(0,-4.2,.3)); box((.1,1.2,1.4),Y,r,(0,-4.4,.8)); [tube((sx*3.6,1.2,-.1),(sx*3.6,1.2,1.7),.06,.06,K,r,3) for sx in (1,-1)]; return r
def launch(loc,rot,parent=None,men=0):
    e=empty('launch',parent,loc,(0,0,rot)); W,D,T_=mat('#d9d8cc'),mat('#6b7680'),mat('#a07c54'); st=[(5.6,.15,1.45,.05),(4.0,1.0,1.2,.5),(1,1.5,1.0,1.0),(-3,1.45,.95,1.05),(-5.2,1.15,.95,.9)]; loft([[(-w,y,z),(w,y,z),(b,y-.2,-.5),(-b,y-.2,-.5)] for y,w,z,b in st],[W,T_],lambda p:1 if p.normal.z>.6 else 0,e); [tube((sx*st[i][1],st[i][0],st[i][2]+.05),(sx*st[i+1][1],st[i+1][0],st[i+1][2]+.05),.09,.09,D,e,5) for i in range(4) for sx in (1,-1)]; return e
def row(s_=1,det=False):
    """Ford Island on the left, the other ships of the row behind and ahead"""
    P=lib('pirga'); terrain(900,24,1.2,60,('#8a9a5c','#97a666','#7f8e52'),(-515,120,1.2),4); box((140,560,.4),mat('#b0a694'),None,(-190,120,2.4)); [P.hangar((-120,-60+i*80,1.6),pi/2,None,1.3) for i in range(4)]; [palm((-70,-130+i*36,1.5),13+i%4,i) for i in range(9)]
    for x in (-46,): [box((9,9,5),mat('#dcd6c6'),None,(x,y,1.5)) for y in (-58,52)]
def s07():   # crane down the bow
    s=reset({**HARB,'fogd':1500}); water(); e,F=arizona((0,0,0)); ridge(1400,190,'#7f9a96',3); ridge(1900,300,'#8fa8ac',5); [cloud(70+i*16,i,None,(-600+i*280,1700,250+50*(i%3)),n=5) for i in range(5)]; lib('davis').gulls((14,118,20),5,1,(2.5,1,0))
    return lambda t:(lambda k:aim(s.camera,V((40-5*k,176-10*k,44-30*k)),V((2,42,17+3*k)),34,.0))(ease(t/2.5))
def bomber():
    z=zero(top='#50694e',bot='#a8ac9c'); z.scale=(1.25,1.5,1.25); G=mat('#a9cfdd'); return z
def s08():   # from above the planes: the row is a line of toys
    s=reset({**HARB,'fogd':5200,'ao':3,'sun':(-.5,-.45,.6)}); terrain(9000,60,2,120,('#2f7ea6','#3a8bb2','#28749a'),(0,1500,-1210),7); I=terrain(1500,34,8,150,('#7f9a58','#8ca564','#728c4e'),(0,0,-9000),4); vs=[];n=22
    ob=[(-520+330*math.cos(a)*(1+.12*math.sin(3*a)),1250+760*math.sin(a)*(1+.08*math.cos(2*a)),-1200) for a in [2*pi*i/n for i in range(n)]]; obj('island',ob+[(x*1.0+(x+520)*-.03,y,-1196) for x,y,_ in ob],[tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],[mat('#8fa564'),mat('#c9b88e')],lambda p:0 if p.normal.z>.8 else 1); box((70,900,2),mat('#c4bba8'),None,(-560,1250,-1195),(0,0,-.15))
    rd=random.Random(5); [box((rd.uniform(30,60),rd.uniform(20,40),16),mat(rd.choice(('#e3dac4','#a9b0a8','#c98f78'))),None,(-560+rd.choice((-1,1))*rd.uniform(70,190),760+i*62,-1188),(0,0,-.15)) for i in range(16)]
    q=[]
    for i,(x,y,k) in enumerate(((-150,820,1),(-128,1010,1),(-60,1012,.9),(-104,1210,1),(-88,1400,1),(-22,1402,.95),(-96,1600,1),(-120,1790,1))):
        e=empty('w'); 
        h=[(0,95),(8,80),(15,45),(16,0),(15.5,-50),(8,-85),(0,-93)]; P=h+[(-a,b) for a,b in h[1:-1][::-1]]; g=k*1.05; obj('hull',[(a*g,b*g,z) for z in (0,9) for a,b in P],[tuple(range(len(P),2*len(P)))]+[(j,(j+1)%len(P),len(P)+(j+1)%len(P),len(P)+j) for j in range(len(P))],[mat('#a08a6c'),mat('#66737e')],lambda p:0 if p.normal.z>.8 else 1,e); box((18*g,50*g,14),mat('#7b8893'),e,(0,2,14)); [box((10*g,12*g,7),mat('#5d6a76'),e,(0,y_*g,12)) for y_ in (60,42,-42,-60)]; tube((0,0,14),(0,0,40),4,4,mat('#4b5661'),e,7); [box((7,7,24),mat('#9aa5ab'),e,(0,y_,36)) for y_ in (16,-16)]; e.location=(x,y,-1208); e.rotation_euler=(0,0,.06)
    terrain(4000,30,200,500,('#6f8f5c','#7f9c68','#64844f'),(1500,3900,-1330),6); [cloud(90+i*20,i,None,((-380,420,-640,700)[i],900+i*420,-560-60*(i%2)),mat('#fff4e4'),n=6) for i in range(4)]
    for i,(x,y) in enumerate(((0,0),(-10,-9),(10,-9),(-20,-18),(20,-18))): z=bomber(); on(z,lambda t,z=z,x=x,y=y,i=i:(setattr(z,'location',V((x*.72,25+y+3.2*t,-9.0-.9*(i%2)))+shake(t+i*3,.35,1.2)),setattr(z,'rotation_euler',(0,.03*math.sin(t*1.3+i),0))))
    return lambda t:aim(s.camera,V((2.2-.5*t,-13+.8*t,14)),V((-1.5,43,-34-3*t)),33,.03)
def bomb(par=None):
    e=empty('bomb',par); K,Y=mat('#4a5058'),mat('#8a8f90'); loft([ring(*r_,0,9) for r_ in ((1.35,.02,.02),(1.0,.16,.16),(.55,.22,.22),(-.6,.21,.21),(-1.3,.08,.08))],[K,Y],lambda p:1 if p.center.y>1.05 else 0,e); [box((.62 if i else .02,.42,.02 if i else .62),K,e,(0,-1.25,0)) for i in (0,1)]; return e
def s09():   # with the bomb, straight down to the deck beside the second turret
    s=reset({**HARB,'sun':(-.5,-.3,.7)}); water(n=70,size=1600,loc=(0,40,-.4)); arizona(); row(); h=at('s09',HIT1); a,b=V((-34,-44,430)),V((-6.6,48,9.4)); r=bomb(); r.scale=(2.1,)*3; r.rotation_mode='QUATERNION'; d=(b-a).normalized(); r.rotation_quaternion=d.to_track_quat('Y','Z'); P=lambda t:a.lerp(b,min(1,(t/h))**1.18); on(r,lambda t:(setattr(r,'location',P(t)),setattr(r,'scale',(2.1,)*3 if t<h else (.0001,)*3)))
    side=d.cross(V((0,1,0))).normalized(); up=side.cross(d); pixel_fx('explosions/small-explosion',b+V((0,0,.6)),.9,t0=h,face=(0,-1),speed=1.3)
    c0=lambda t:P(min(t,h-.085))-d*12+up*3.2+side*1.4
    return lambda t:(lambda p:aim(s.camera,p+shake(t,.10 if t<h else .5,13),p+d*40-up*2.0,34,.25-.12*t))(c0(t))
BC=(V((150,205,13)),V((8,52,24)))
def s09b():   # one quiet second on the water
    s=reset(HARB); water(); arizona((0,40,0),-.55); ridge(-1400,150,'#7f9a96',3); row(); puffs((30,84,10),-.6,12,2.5,4,('#8f8a88','#a59f9a'),3,(1.8,3),(1.2,2.4)); return lambda t:aim(s.camera,BC[0]+V((-1.5*t,-2*t,0)),BC[1],42,.0)
def s10():   # the magazine
    h=at('s10',BOOM); s=reset({**HARB,'sunp':2.4,'fogd':1500}); water(); arizona((0,40,0),-.55); row(); ridge(-1400,150,'#7f9a96',3); P=lib('pirga'); c=V((27,84,8)); P.blast(c+V((8,10,0)),h,4.2,(.7,.7),.95); P.blast(c+V((6,2,24)),h+.16,3.6,(.7,.7),.85); puffs(c+V((0,0,10)),h+.05,46,46,70,('#5a4a48','#3f3738','#a8603a','#d98a3a'),5,(2.6,4.2),(7,15),.2); P.chunks(c+V((0,0,20)),h+.02,5,34,46,3.4,('#4b5661','#2b3037','#626f7b'))
    ringw=[]; rd=random.Random(3)
    for i in range(40): a=2*pi*i/40; o=ico(1,mat('#e6eef0'),None,sub=1,jit=.2,seed=i); on(o,lambda t,o=o,a=a:(setattr(o,'location',c*1+V((math.cos(a)*(20+95*max(0,t-h)),math.sin(a)*(20+95*max(0,t-h)),-8))),setattr(o,'scale',(5,5,3.2*max(.0001,1-(t-h)/1.6)) if t>h else (.0001,)*3)))
    return lambda t:aim(s.camera,BC[0]+V((-1.95+7*max(0,t),-2.6+8*max(0,t),1.2*t))+shake(t,2.6*math.exp(-(t-h)*1.8) if t>h else 0,11),BC[1]+V((0,0,14*ease((t-h)/1.4))),42-7*ease(t/1.9),.0)
def wreck(look,det=True,at_=(0,0),yaw=0):
    q=lambda x,y,z:tuple(Matrix.Rotation(yaw,3,'Z')@V((x,y,0))+V((at_[0],at_[1],z)))
    s=reset(look); water(cols=('#4a6470','#54707c','#3f5863')); e,F=arizona((at_[0],at_[1],-5.2),yaw,det,.42); e.rotation_euler=(-.028,0,yaw); fl=lib('davis').flames; fl(q(0,34,9),17,24,30,1); fl(q(-4,10,13),12,18,20,2); fl(q(3,56,5),13,15,18,3); column(q(0,34,16),190,24,34,3,('#26232a','#332e33','#443c3e'),(.38,.10),.07,fire=False); column(q(0,8,20),150,15,18,8,('#2a262c','#3a3438','#4b4346'),(.45,.1),.085,fire=False)
    rd=random.Random(2); [ico(1,mat(('#ff8a2a','#ffb52e')[i%2],1.05),None,q(rd.uniform(-34,34),rd.uniform(-10,80),-.1),1,.2,(rd.uniform(1.5,4),rd.uniform(1.5,4),.8),i) for i in range(16)]; return s,e
def s11():
    s,e=wreck({**FIRE,'fogd':1300}); row(); ridge(1400,150,'#7a6f82',3); return lambda t:aim(s.camera,V((92-2.0*t,150-2.0*t,17+1.3*t)),V((2,26,33+.8*t)),33,.0)
def s12():   # a launch full of hurt men
    s,e=wreck({**FIRE,'fogd':900},False,(-34,300),-.9); b=launch((0,0,0),0)
    q=empty('st',b,(-.55,2.3,1.10)); box((.62,1.95,.05),mat('#8a7a5c'),q); loft([[(-.27,-.55,.03),(.27,-.55,.03),(.18,-.55,.24),(-.18,-.55,.24)],[(-.29,.3,.03),(.29,.3,.03),(.2,.3,.22),(-.2,.3,.22)],[(-.22,.95,.03),(.22,.95,.03),(.14,.95,.17),(-.14,.95,.17)]],mat('#5f6f86'),None,q); ico(.125,mat('#dba07a'),q,(0,-.74,.15),1); ico(.135,mat('#f4f0e4'),q,(0,-.80,.18),1,.0,(1,.75,.95))
    def tar(x,y,rot,i,cap=True): J=fig(WHT,WHT,('#dba07a','#c98f68','#e0ae88')[i%3],(HRF,'#2e2018','#8a6a42')[i%3],None,WHT,parent=b,loc=(x,y,1.0),rot=rot,h=1.76); gob(J['head'],.055,.90) if cap else None; return J
    Bg=mat('#efe7d6'); band=lambda J:loft([[(x,y-.015,z) for x,y,z in ring_z(zz,.150,.163,9)] for zz in (.035,.095)],Bg,None,J['head'])
    for x in (-1,1): box((.42,6.2,.08),mat('#8a6a48'),b,(x*1.12,-.6,1.33))
    for i,(x,y,r_) in enumerate(((1.05,.9,1.35),(-1.05,-.3,-1.35),(1.05,-1.5,1.35))):   # hurt, sitting
        J=tar(x,y,r_,i,False); seat(J,1.02,-.22-.1*i); band(J) if i!=2 else gob(J['head'],.055,.90); pose(J,head=(-.28,0,.1*i)); reach(J,'R',(-.10,.24,.18),(1,-.4,-.7)); reach(J,'L',(-.05,.28,.02),(-1,-.3,-.7)); tube(V((-.14,.235,.16)),V((.12,.245,.18)),.075,.07,Bg,J['body'],7) if i else None
    J=tar(.12,2.0,1.0,1); kneel(J,1.0,-.35); reach(J,'R',(.14,.46,.06),(1,-.3,-.6)); reach(J,'L',(-.12,.44,.04),(-1,-.3,-.6))
    J=tar(.35,-3.3,.2,0); reach(J,'R',(.20,.40,-.02),(1,-.3,-.6)); pose(J,armL=.1,foreL=.3); J=tar(.2,4.2,.0,2); reach(J,'R',(.30,.42,.62),(1,-.3,-.4)); pose(J,armL=.1,foreL=.2)
    tube((.62,-2.9,1.0),(.62,-2.85,1.85),.03,.03,mat('#3a3f45'),b,5); wk=[ico(1,mat('#dfe6e6'),None,sub=1,jit=.2,seed=i) for i in range(22)]
    on(b,lambda t:(setattr(b,'location',(.3,9+1.6*t,.15+.12*math.sin(t*2.2))),setattr(b,'rotation_euler',(.03*math.sin(t*1.9),.045*math.sin(t*1.5),.18)))); [on(o,lambda t,o=o,i=i:(setattr(o,'location',V((.3+(1 if i%2 else -1)*(.8+.16*(i//2)),9+1.6*t-4.8-.55*(i//2)+.4*math.sin(t*5+i),-.05)) if 1 else 0),setattr(o,'scale',(.45,.6,.20+.06*math.sin(t*6+i))))) for i,o in enumerate(wk)]
    return lambda t:aim(s.camera,V((.75+.1*t,-.4+1.4*t,4.7)),V((-1.2,20+1.6*t,3.3)),33,.012*math.sin(t*1.8))
WARD=dict(sun=(.62,.20,.55),sunc='#ffe2ae',sunp=3.0,amb_up='#94a4bc',amb_dn='#7d7a78',fog='#c4ccc4',fogd=0,sky_top='#b8c4c4',sky_hor='#c4ccc4',sky_bot='#98988c',ao=.3)
def s13():   # three days: the light crosses the floor three times
    s=reset(WARD); W=mat('#d3d6c8'); box((8,12,.1),mat('#a5836a'),None,(0,3,-.05)); box((8,.1,4),W,None,(0,7.2,2)); box((.1,12,4),W,None,(-3.0,3,2)); box((8,12,.1),W,None,(0,3,4.0))
    Y=[-1.2,1.0,3.2,5.4]
    for y in (-2.4,-.1,2.1,4.3,6.6): box((.12,1.05,4),W,None,(3.0,y,2))
    for y in Y: box((.12,1.2,1.0),W,None,(3.0,y,.5)); box((.12,1.2,.9),W,None,(3.0,y,3.55)); [box((.10,1.2,.03),mat('#e8e6da'),None,(3.0,y,1.15+.22*i),(0,.5,0)) for i in range(9)]
    P=lib('pirga'); [P.bed((-1.75,y,0),-pi/2,'#dfe4e0',frame='#eceae0') for y in (.9,3.0,5.1)]; [P.bed((1.55,y,0),pi/2,'#dfe4e0',frame='#eceae0') for y in (3.0,5.1)]
    box((.46,.46,.05),mat('#8a6a48'),None,(-.10,1.55,.50)); [tube((-.10+sx*.2,1.55+sy*.2,0),(-.10+sx*.2,1.55+sy*.2,.5),.022,.022,mat('#7a5c3e'),None,5) for sx in (1,-1) for sy in (1,-1)]; box((.46,.04,.12),mat('#8a6a48'),None,(-.10,1.76,.95)); [tube((-.10+sx*.2,1.76,.5),(-.10+sx*.2,1.76,1.0),.02,.02,mat('#7a5c3e'),None,5) for sx in (1,-1)]
    box((.40,.34,.09),mat(NAVY),None,(-.10,1.54,.575)); quads([((-.10,1.54+d,.622),(.19,0,0),(0,.004,0)) for d in (-.13,-.115)],mat(WHT)); quads([((x,7.12,2.2),(.6,0,0),(0,0,.8)) for x in (-1.5,.2)],mat('#eaf2ea',1)); h=empty('hat',None,(-.10,1.54,.635),(.10,.0,.5)); gob(h,0,1)
    su=s.objects['sun']; on(su,lambda t:setattr(su,'rotation_quaternion',V((.62,1.15-2.3*((t/1.0)%1),.42)).to_track_quat('Z','Y'))); on(su.data.id_data if 0 else su,lambda t:setattr(su.data,'energy',3.2*math.sin(pi*((t/1.0)%1))**.6))
    return lambda t:aim(s.camera,V((.55-.06*t,-1.55+.20*t,1.75-.04*t)),V((-.12,2.1,.72)),34,.0)
def s14():   # the same house. The lamps are on
    s,H=porch(NITE,'bare',True,wreath=True,grass=('#6f7460','#787d68','#666b58')); e=H['e']; K=mat('#7a4a34',1)
    for x,k in ((2.18,1),(2.56,.9)): q=empty('sil',e,(x,-.145,1.29)); [obj('p',[(a*k,0,b*k) for a,b in P],[tuple(range(len(P)))],K,None,q) for P in ([(-.17,0),(.17,0),(.15,.30),(.06,.38),(-.06,.38),(-.15,.30)],[(.10*math.cos(2*pi*i/9),.48+.12*math.sin(2*pi*i/9)) for i in range(9)])]
    rd=random.Random(3); st=[ico(.55,mat('#dfe8ff',1.0,1,False),None,(rd.uniform(-90,90),240,rd.uniform(34,130)),1) for _ in range(44)]; return lambda t:pcam(s,t,.06)
# ---------------------------------------------------------------- the table
LAMP=dict(sun=(-.45,.35,.75),sunc='#ffdc9e',sunp=2.5,amb_up='#8088a6',amb_dn='#5f4e4a',fog='#2c3048',fogd=0,sky_top='#232a44',sky_hor='#2c3452',sky_bot='#232838',ao=.2)
def leafp(par,d,z=0):
    e=empty('leaf',par,(0,.0,z)); box((.50,.60,.004),mat('#f6efdc'),e,(0,-.30,0)); box((.50,.13,.005),mat('#a8332c'),e,(0,-.075,.0005)); letters('DECEMBER',.085,mat('#f6efdc'),e,(0,-.075,.0036),(0,0,0)); letters(d,.34,mat('#2a2628'),e,(0,-.37,.0026),(0,0,0)); return e
def table(second,look=LAMP):
    s=lib('leavey').desk(look); box((4,3,.1),mat('#7a5638'),None,(0,3,-.05)); c=empty('cal',None,(.30,.62,.012),(0,0,-.07)); box((.54,.64,.02),mat('#7a5a40'),c,(0,-.30,-.004)); leafp(c,'24',.010); top=leafp(c,'23',.016)
    e=envelope(None,(-.14,-.40,.012),(0,0,.13),2.7); return s,c,top,e
def s15():
    s,c,top,e=table(False); f,fs=lib('leavey').hand(None,(0,0,.1),(-.30,0,.5),SKF,'#6f7f96',2.0); lib('leavey').grip(fs,.22); p0=V((-.14,-.40,.012))
    def fn(t): k=ease((t-.05)/.6); q=ease((t-.95)/.7); e.location=p0+V((.45,-.95,.02))*(1-k); f.location=e.location+V((.30,-.24,.075))+V((.5,-1.1,.35))*q
    on(e,fn); on(f,lambda t:None); return lambda t:aim(s.camera,V((.02,-1.05+.05*t,2.05-.08*t)),V((.02,.02,.0)),36,.0)
def s16():   # the leaf goes, the second one lands on the first. Then nothing moves
    s,c,top,e=table(True); e2=envelope(None,(0,0,0),(0,0,-.16),2.7,'#f1dfb0'); p1=V((-.05,-.47,.030)); f,fs=lib('leavey').hand(None,(0,0,.1),(-.30,0,.3),SKF,'#6f7f96',2.0); lib('leavey').grip(fs,.22)
    def fl(t): k=ease((t-.05)/.40); top.rotation_euler=(1.9*k,0,.15*k); top.location=(0,.35*k*k,.016+.9*k*k); top.scale=(1,)*3 if k<.98 else (.0001,)*3
    def fn(t): k=ease((t-.55)/.55); q=ease((t-1.25)/.75); e2.location=p1+V((.45,-1.0,.02))*(1-k); f.location=e2.location+V((.30,-.24,.075))+V((.5,-1.1,.35))*q
    on(top,fl); on(e2,fn); on(f,lambda t:None); return lambda t:aim(s.camera,V((.02,-1.00,1.95-.07*t)),V((.02,-.02,.0)),36,.0)
def s18():
    s,gz=isle({**ISLE,'sun':(-.55,-.45,.45),'sunc':'#ffe0b2','sky_hor':'#ffe8c0'},14,7); return lambda t:(lambda k:aim(s.camera,V((1.2-.6*k,-.5-5.5*k,1.6+6.4*k)),V((0,16+6*k,-1.0-2.0*k)),32,.0))(ease(t/3.4))
def s18b():
    s,gz=isle({**ISLE,'sun':(-.30,.80,.20),'sunc':'#ffb878','sunp':2.6,'sky_top':'#4a62a8','sky_hor':'#ffcf98','sky_bot':'#e8b090','fog':'#f0c09a','amb_up':'#9a9ccc','amb_dn':'#8a7268'},4,3); return lambda t:aim(s.camera,V((.55-.05*t,1.55+.06*t,.66)),V((-.05,4.2,.42)),35,.0)
def s19():   # another sailor, the same steps
    s,J=leaving({**FALL,'sun':(.45,-.55,.55),'sunc':'#ffefd0'},'green',('#7f9a50','#8ca65a','#728c48'),((.60,6.7,'#6f7f96',True),),h=1.72,hair='#2e2018'); return lambda t:pcam(s,t,.08)
def s20():   # signature: nobody comes. Three turns of the year stand for six
    s,H=porch({**FALL,'ao':0},'all',grass=('#8f9455','#9b9f5e','#838a4e'),swing=True); su=s.objects['sun']; N=3; D_=T['s20'][1]-T['s20'][0]; y=lambda t:(t/D_*N)%1
    ph=dict(spring=(.0,.30),green=(.26,.62),gold=(.58,.90))
    for k,(a,b) in ph.items():
        for i,o in enumerate(H['leaf'][k]): b0=o.scale.copy(); j=.02*(i%5); on(o,lambda t,o=o,a=a,b=b,j=j:(lambda q:setattr(o,'scale',(max(.0001,q),)*3))(ease((y(t)-a-j)/.10)*(1-ease((y(t)-b+j)/.09))))
    on(su,lambda t:(setattr(su,'rotation_quaternion',V((-.75+1.5*((t*2.4)%1),-.5,.32+.38*math.sin(pi*((t*2.4)%1)))).to_track_quat('Z','Y')),setattr(su.data,'energy',1.2+2.0*math.sin(pi*((t*2.4)%1)))))
    c=H['chair']; on(c,lambda t:setattr(c,'rotation_euler',(.05*math.sin(t*5),0,.25))); return lambda t:pcam(s,t,.0)
def s21():
    s=lib('leavey').desk({**LAMP,'sun':(.45,.30,.8),'sunc':'#ffeccb','amb_up':'#a5abc0'}); box((4,3,.1),mat('#7a5638'),None,(0,3,-.05)); p=empty('form',None,(0,0,.004),(0,0,.05)); box((1.10,1.50,.006),mat('#f3ead2'),p); K=mat('#3a3a4a'); quads([((-.0,.62,.004),(.34,0,0),(0,.020,0))],K,p); quads([((0,.52-.055*i,.004),(.44-.06*(i%3),0,0),(0,.0045,0)) for i in range(4)],mat('#9a948a'),p)
    for y,t_ in ((.12,'LEAVE THERE'),(-.20,'BRING HOME')):
        [box((w,h_,.002),K,p,(-.40+x,y+z,.004)) for w,h_,x,z in ((.12,.01,0,.055),(.12,.01,0,-.055),(.01,.12,.055,0),(.01,.12,-.055,0))]; letters(t_,.115,K,p,(.05,y,.0045),(0,0,0))
    quads([((.10,-.52,.004),(.36,0,0),(0,.003,0))],K,p); f,fs=lib('leavey').hand(None,(0,0,.1),(-.35,0,.55),SKF,'#6f7f96',2.0); lib('leavey').grip(fs,.55); pn=empty('pen'); tube((0,0,0),(.17,-.27,.20),.012,.016,mat('#2a3a5a'),pn,6)
    A,B,C=V((-.455,-.20,.01)),V((-.415,-.245,.01)),V((-.33,-.125,.01)); M=mat('#27407c'); ln=[]
    for a,b in ((A,B),(B,C)): d=b-a; q=empty('ln',p,a,(0,0,math.atan2(d.y,d.x))); box((d.length,.016,.003),M,q,(d.length/2,0,0)); ln.append(q)
    h=1.15
    def fn(t):
        k1,k2=ease((t-h)/.10),ease((t-h-.12)/.18); ln[0].scale=(max(.0001,k1),1,1); ln[1].scale=(max(.0001,k2),1,1); q=ease((t-.15)/.85); w=A.lerp(B,k1) if t<h+.12 else B.lerp(C,k2); pt=p.matrix_world@w; pt=pt+V((.35,.18,.06))*(1-q); pn.location=pt; f.location=pt+V((.17,-.30,.12))
    on(ln[0],fn); on(ln[1],lambda t:None); on(pn,lambda t:None); on(f,lambda t:None); return lambda t:aim(s.camera,V((-.02,-1.05+.05*t,1.75-.10*t)),V((-.02,.02,.0)),37,.0)
# ---------------------------------------------------------------- home
def engine_(par=None):
    """a plain American steam locomotive and tender, facing -Y, rails z=0"""
    r=empty('loco',par); K,D,G,S=mat('#33363c'),mat('#24262b'),mat('#4a4f58'),mat('#9aa0a4'); tube((0,-4.6,2.5),(0,3.2,2.5),1.0,1.08,K,r,12); tube((0,-5.5,2.5),(0,-4.6,2.5),1.05,1.05,G,r,12); disc(r,(0,-5.52,2.5),(0,-1,0),.9,D,12); tube((0,-5.75,2.5),(0,-5.5,2.5),.16,.3,S,r,8); tube((0,-5.6,3.75),(0,-5.2,3.75),.28,.28,D,r,9); disc(r,(0,-5.62,3.75),(0,-1,0),.24,mat('#fff0b8',1.1),10); tube((0,-4.9,3.4),(0,-4.9,4.25),.32,.38,D,r,9)
    for y,h_ in ((-2.6,.6),(-.4,.55),(1.4,.45)): tube((0,y,3.35),(0,y,3.45+h_),.42,.34,K,r,9)
    [tube((0,-4.6+1.55*i,2.5),(0,-4.5+1.55*i,2.5),1.09,1.09,G,r,12) for i in range(5)]; box((2.8,2.4,2.5),K,r,(0,4.2,2.9)); box((3.1,2.9,.14),D,r,(0,4.2,4.2)); [quads([((sx*1.42,4.2,3.3),(0,.6,0),(0,0,.45))],mat('#e8b86a',1),r) for sx in (1,-1)]; box((2.6,9.8,.22),D,r,(0,-.2,1.35)); loft([[(-1.3,-6.0,1.2),(1.3,-6.0,1.2),(1.3,-5.8,1.2),(-1.3,-5.8,1.2)],[(-1.0,-7.0,.18),(1.0,-7.0,.18),(1.3,-6.0,.18),(-1.3,-6.0,.18)]],G,None,r); box((2.7,.3,.35),mat('#8a3a30'),r,(0,-5.95,1.35))
    WH=[]
    for sx in (1,-1):
        for y in (-2.0,-.1,1.8): w=empty('w',r,(sx*.95,y,.86)); tube((-.08*sx,0,0),(.08*sx,0,0),.86,.86,D,w,14); [box((.05,.10,1.5),S,w,(sx*.10,0,0),(a,0,0)) for a in (0,pi/3,2*pi/3)]; WH.append((w,.86))
        for y in (-4.8,-3.8,4.2): w=empty('w',r,(sx*.95,y,.45)); tube((-.07*sx,0,0),(.07*sx,0,0),.45,.45,D,w,10); WH.append((w,.45))
        box((.4,1.5,.75),K,r,(sx*1.3,-4.3,1.05)); box((.08,3.9,.16),S,r,(sx*1.13,-.1,.78))
    box((2.8,6.6,2.3),K,r,(0,9.4,2.3)); [tube((sx*.8,y,.45),(sx*1.0,y,.45),.45,.45,D,r,10) for sx in (1,-1) for y in (7.2,8.4,10.6,11.8)]; ico(1.6,mat('#1c1b1e'),r,(0,9,3.2),1,.1,(.75,1.5,.4)); return r,WH
def car(par,y,col,kind='coach'):
    e=empty('car',par,(0,y,0)); box((2.9,18,2.7),mat(col),e,(0,9,2.35)); loft([[(-1.5,-.1+0,3.7),(1.5,-.1,3.7),(1.5,18.1,3.7),(-1.5,18.1,3.7)],[(-.8,.2,4.3),(.8,.2,4.3),(.8,17.8,4.3),(-.8,17.8,4.3)]],mat('#4a4844'),None,e); [tube((sx*.8,q,.45),(sx*1.0,q,.45),.45,.45,mat('#24262b'),e,10) for sx in (1,-1) for q in (1.6,3.2,14.8,16.4)]
    if kind=='coach': quads([((sx*1.47,1.8+1.45*i,2.75),(0,.5,0),(0,0,.45)) for i in range(11) for sx in (1,-1)],mat('#e8c98a',1),e)
    else: [box((.08,2.6,2.2),mat('#3f4a40'),e,(sx*1.46,q,2.2)) for sx in (1,-1) for q in (5,13)]; box((2.94,17.9,.12),mat('#c9a85a'),e,(0,9,3.4))
    return e
def s22():
    s=reset(dict(sun=(.45,.75,.24),sunc='#ffbe80',sunp=2.7,amb_up='#9a9cc8',amb_dn='#8a7268',fog='#f3c8a0',fogd=230,sky_top='#5a6cb0',sky_hor='#ffd8a4',sky_bot='#f0c49c',ao=.8)); terrain(500,46,1.2,24,('#8f8a4c','#a0964f','#7f7c44'),(0,150,-1.3),6); box((5,400,.7),mat('#8f8478'),None,(0,150,-.37)); [box((2.7,.26,.14),mat('#5a463a'),None,(0,-12+i*.75,.0)) for i in range(90)]; [box((.09,400,.16),mat('#b9b0a4'),None,(sx*.75,150,.12)) for sx in (1,-1)]; lib('leavey').poles(-6.0,4,6,20,8)
    rd=random.Random(7); [tree((sx*rd.uniform(13,50),18+i*9,-.6),rd.uniform(7,12),i*2+(sx>0),('#c98a3a','#b5602f','#a8934a','#8f8a45')) for i in range(11) for sx in (1,-1)]; ridge(300,30,'#a58ca4',3,900,80,0,-6)
    g=empty('train',None,(0,0,.18)); r,WH=engine_(g); car(g,13.4,'#56604f','bag'); car(g,32,'#5d4640'); car(g,50.6,'#5d4640'); v=15.5; X=lambda t:39-v*t; on(g,lambda t:setattr(g,'location',(0,X(t),.18))); [on(w,lambda t,w=w,q=q:setattr(w,'rotation_euler',(v*t/q,0,0))) for w,q in WH]
    for i in range(34):
        o=ico(1,mat(('#f0e2d2','#d9c8bc','#c4b2ac')[i%3]),None,sub=1,jit=.18,seed=i); o.visible_shadow=False; o_x,o_z=rd.uniform(-1,1),rd.uniform(.7,1.3)
        def fn(t,o=o,i=i,a=o_x,b=o_z): k=((t/2.4+i/34)%1); y=X(t-k*2.4)-4.9; o.location=(a*1.6*k+1.2*k,y,4.6+7*b*k**.7); o.scale=(.35+2.3*k*(1 if k<.7 else (1-k)/.3+.0001),)*3
        on(o,fn)
    return lambda t:aim(s.camera,V((-4.4,-5.5,1.35))+shake(t,.03+.03*t,10),V((-.2,24-5*t,4.4)),32,.0)
NOV=dict(sun=(-.5,-.45,.50),sunc='#ffe0b0',sunp=2.6,amb_up='#a3b4da',amb_dn='#94826e',fog='#ecdcc0',fogd=190,sky_top='#6a98cc',sky_hor='#f7e8c8',sky_bot='#d9ccb0',ao=.6)
def mourner(i,x,y,rot=0):
    rd=random.Random(i*11+3); c=('#3f4454','#5a4a48','#4a5648','#6a5a4e','#39404f','#4f4458')[i%6]; sk=('#e0ab86','#d79c74','#c98f68')[i%3]
    if i%5 in (1,3): p=person(c,c,sk,('#6a5a4e','#8a8078','#4a3222')[i%3],rd.uniform(1.56,1.68),c,loc=(x,y,0),rot=rot); loft([ring_z(1.72,.17,.175),ring_z(1.80,.13,.14),ring_z(1.84,.05,.05)],mat(('#2f3444','#6a3f44','#4a4640')[i%3]),None,p); [arm(p,(sx*.21,0,1.4),(sx*.26,.03,1.14),(sx*.10,.16,1.0),mat(c),mat(sk)) for sx in (1,-1)]; return p
    J=fig(c,('#39404f','#4a4640')[i%2],sk,('#4a3222','#8a8078','#2e2420')[i%3],None,c,loc=(x,y,0),rot=rot,h=rd.uniform(1.68,1.82)); loft([ring_z(-.28,.222,.172),ring_z(.02,.205,.155)],mat(c),None,J['body']); reach(J,'L',(-.05,.22,-.02),(-1,-.3,-.6)); reach(J,'R',(.05,.22,-.02),(1,-.3,-.6)); pose(J,head=(-.16,0,0)); return J
def s23():
    s=reset(NOV); terrain(260,26,.1,14,('#8f8f52','#9b9a5c','#848549'),(0,60,-.12),3); e=empty('school',None,(0,30,0)); B,T_=mat('#a5614a'),mat('#efe6d2'); box((26,10,9),B,e,(0,5,4.5)); box((26.6,10.6,.6),T_,e,(0,5,9.2)); box((7.5,1.6,10.4),B,e,(0,-.4,5.2)); loft([[(-4.2,-1.4,10.4),(4.2,-1.4,10.4),(4.2,.6,10.4),(-4.2,.6,10.4)],[(-.1,-1.4,12.4),(.1,-1.4,12.4),(.1,.6,12.4),(-.1,.6,12.4)]],T_,None,e); quads([((x,-.03,z),(.85,0,0),(0,0,1.15)) for x in (-11,-8.4,-5.8,5.8,8.4,11) for z in (2.6,6.5)]+[((x,-1.23,7.2),(.6,0,0),(0,0,1.0)) for x in (-2,0,2)],mat('#5b7482'),e); quads([((x,-.06,z),(.05,0,0),(0,0,1.15)) for x in (-11,-8.4,-5.8,5.8,8.4,11) for z in (2.6,6.5)],T_,e); quads([((0,-1.25,1.7),(1.3,0,0),(0,0,1.5))],mat('#4f3a30'),e); [box((4.6-i*.8,.5,.18),T_,e,(0,-3.0+i*.5,.09+.18*i)) for i in range(3)]; letters('SCHOOL',.85,T_,e,(0,-1.27,9.2)); [box((.35,.35,3.6),T_,e,(sx*1.7,-1.5,1.8)) for sx in (1,-1)]
    tube((-5.4,21,0),(-5.4,21,10),.07,.05,mat('#e8e4da'),None,6); flag_us(None,(-5.4,21,4.9),2.9,1.6,wind=.7); [tree((x,y,0),h,i,('#c98a3a','#b5602f','#d9a548','#a8934a')) for i,(x,y,h) in enumerate(((-11,22,9),(11,21,10),(16,26,11),(-16,28,11)))]; A=lib('anderson-james'); [A.sedan((sx*(5.4+.4*i),16+i*0-i*5.5,0),.0,('#2f3038','#4a4640')[i%2]) for sx in (1,) for i in range(2)]
    box((2.4,34,.05),mat('#d0c3a8'),None,(0,10,.0)); rd=random.Random(9); n=0
    for j in range(8):
        for i in range(-4,5):
            if abs(i)<1 : continue
            x=i*.78+(.30 if i>0 else -.30)+rd.uniform(-.12,.12); y=4.6+j*1.45+rd.uniform(-.25,.25); mourner(n,x,y,-x*.05); n+=1
    A.falling(26,((-6,6),(2,16),(0,9)),5,('#c98a3a','#b5602f','#d9a548'),.7,.06)
    return lambda t:aim(s.camera,V((-.2+.1*t,-3.4+.25*t,2.6+.75*ease(t/2.9))),V((0,26,3.4)),31,.0)
def hill(look,stones,cols=('#7f9a50','#8ca65a','#728c48'),leaf=('#c98a3a','#b5602f','#d9a548'),old=True):
    s=reset(look); terrain(300,40,.08,20,cols,(0,80,-.075),5); rd=random.Random(12)
    if old:   # the older part of the cemetery, far back
        for i in range(34): x=rd.uniform(-20,20); y=rd.uniform(34,62); k=rd.uniform(.7,1.5); box((.7*k,.3,1.1*k),mat(rd.choice(('#b9b6ae','#a5a49e','#cfcbc0'))),None,(x,y,.5*k)); (tube((x,y,1.1*k),(x,y,2.4*k),.22,.05,mat('#b9b6ae'),None,4) if i%5==0 else None)
    [tree((x,y,-.1),h,i,leaf) for i,(x,y,h) in enumerate(((-8.5,25,13),(9.5,29,14),(-15,42,15),(2.5,52,16),(17,45,14),(-6,60,15)))]
    for x,y in stones: headstone(x,y,'ISOM')
    return s
def headstone(x,y,name=None,k=1.0):
    e=empty('hs',None,(x,y,-.03)); e.scale=(k,)*3; n=7; P=[(-.21,0),(.21,0)]+[(.21*math.cos(pi*i/n),.80+.09*math.sin(pi*i/n)) for i in range(n+1)]; loft([[(a,-.05,b) for a,b in P],[(a,.05,b) for a,b in P]],mat('#f4f2ea'),None,e)
    if name: letters(name,.115,mat('#5a5a62'),e,(0,-.053,.55)); quads([((0,-.053,z),(w,0,0),(0,0,.007)) for z,w in ((.43,.12),(.38,.09),(.33,.12))],mat('#8a8a90'),e)
    return e
def minif(x,y,seed=1): tube((x,y,0),(x,y,.62),.007,.006,mat('#c9a86a'),None,5); flag_us(None,(x,y,.42),.30,.19,nx=10,seed=seed)
def s24():   # open ground
    s=hill(NOV,()); K=mat('#efe9da')
    for x in (-3.4,3.4):
        for y in (6,11,16,21): tube((x,y,0),(x,y,.55),.035,.035,K,None,5)
        quads([((x,13.5,.50),(.012,0,0),(0,7.5,0))],K)
    quads([((0,y,.50),(3.4,0,0),(0,.012,0)) for y in (6,21)],K); lib('anderson-james').falling(30,((-5,5),(2,16),(0,9)),4,('#c98a3a','#b5602f','#d9a548'),.7,.06)
    return lambda t:(lambda k:aim(s.camera,V((-1.0+.5*k,-3.0-.6*k,1.0+4.2*k)),V((0,15,.9-.3*k)),32,.0))(ease(t/2.7))
def s25():
    s=hill({**NOV,'sun':(-.42,-.55,.36),'sunc':'#ffd29a'},((0,6.2),)); ico(1,mat('#9a7450'),None,(0,5.05,-.02),2,.05,(.46,1.0,.12),3); minif(.42,6.0); w=empty('wr',None,(0,5.35,.12)); [ico(.055,mat(('#3f6b48','#f1ead8','#4a7852','#c9584a')[i%4]),w,(.2*math.cos(2*pi*i/13),.2*math.sin(2*pi*i/13),0),1,.15) for i in range(13)]; lib('anderson-james').falling(16,((-2.5,2.5),(3,9),(0,4)),4,('#c98a3a','#b5602f','#d9a548'),.7,.04)
    return lambda t:aim(s.camera,V((-.85+.10*t,2.35+.28*t,.92)),V((.06,6.2,.60)),36,.0)
NOW=dict(sun=(-.45,-.50,.60),sunc='#fff0cc',sunp=2.8,amb_up='#a6c4ec',amb_dn='#90937a',fog='#e2ecdc',fogd=260,sky_top='#4f97dc',sky_hor='#f1f0d6',sky_bot='#cfdcc0',ao=.6)
SUM=('#5f8a45','#6f9a4e','#527a3c')
def section(look):
    s=hill(look,((-.45,6.2),(.45,6.2)),('#6f9f4c','#7dac57','#639143'),SUM); rd=random.Random(3); src=merge([o for o in headstone(0,-200).children_recursive],'hs'); src.location=(0,0,-500)
    for j in range(7):
        for i in range(-5,6):
            if j==0 and i in (-1,0): continue
            inst(src,(i*.9+(0 if j%2 else .45),6.2+j*2.9+200,0),(0,0,0))
    for x in (-1.0,.76): minif(x,6.0,int(x*10)+20)
    return s
def s26():   # one stone, then the other
    s=section(NOW); A=lib('anderson-james'); [A.bird(lambda t,i=i:(-3+2.6*t+i*.8,13+i*1.5,3.0+.5*t+.3*i),i,.35) for i in range(3)]
    return lambda t:(lambda k:aim(s.camera,V((-1.02+1.05*k,3.70-.75*k,.98+.05*k)),V((-.52+.55*k,6.2,.60)),36,.0))(ease((t-.1)/1.5))
def s27():
    s,H=porch({**XM,'sunp':2.1},'bare',True,wreath=True,grass=('#a39a6c','#aca378','#978e62')); envelope(H['e'],(.0,-.30,.80),(1.30,0,.06),2.1); return lambda t:(lambda k:aim(s.camera,PCAM[0].lerp(V((-.15,2.0,1.95)),k),PCAM[1].lerp(V((.0,7.2,1.05)),k),33,.0))(.25+.45*ease(t/2.2))
def s28():
    s=section(dict(sun=(.32,.75,.25),sunc='#ffc07e',sunp=2.8,amb_up='#9a9ccc',amb_dn='#8a7a68',fog='#f6c89a',fogd=170,sky_top='#5a6cb4',sky_hor='#ffd8a0',sky_bot='#f0c49a',ao=.6)); A=lib('anderson-james'); q=V((.34,1,.20)); disc(None,q*400,-q,24,mat('#ffd39c',1,1,False),32).visible_shadow=False; disc(None,q*395,-q,17,mat('#fff0c8',1.05,1,False),32).visible_shadow=False
    [A.bird(lambda t,i=i:(-5+2.0*t+i*1.0,26+i*2,8+.5*t+.5*i),i,.6,'#6a5a6a') for i in range(4)]; return lambda t:(lambda k:aim(s.camera,V((-.70+.35*k,2.7-2.6*k,1.0+1.0*k)),V((.05,6.6+3*k,.42+.05*k)),33,.0))(ease(t/3.1))
COUNT_SHOTS=()
LABELS=[(0,3.2,['TRUE STORY'],285),(4.7,7.95,['HAWAII','DECEMBER 1941'],285),(8.25,11.75,['LUTHER "LUKE" ISOM','U.S. NAVY'],1465),(14.05,17.2,['OCTOBER 1940'],285),(17.45,19.5,['USS ARIZONA'],285),(19.8,22.8,['PEARL HARBOR','DECEMBER 7, 1941'],285),(36.75,38.5,['HUNTSVILLE, ALABAMA'],285),(58.8,61.45,['NOVEMBER 2, 1947','WEST HUNTSVILLE SCHOOL'],285),(66.15,68.5,['MAPLE HILL CEMETERY','HUNTSVILLE, ALABAMA'],285),(70.8,73.4,['S1C LUTHER J. ISOM','1921 - 1941'],1465)]
SOURCE=(70.6,'SOURCE: NATIONAL PURPLE HEART HONOR MISSION')
HITS=[(HIT1,2)]
FLASHES=[(BOOM,.16)]
INSERTS=[(51.25,54.5,'years',dict(points=[(1941,'KILLED'),(1945,'WAR ENDS'),(1947,'THE CHOICE')],at=2))]
def _lean(f):   # same picture, less render time
    def g(): c=f(); lean(); return c
    return g
for _n in T:
    if _n not in ('s13','s20'): globals()[_n]=_lean(globals()[_n])
