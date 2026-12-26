"""Vincent Palmieri Jr.: a tank, a bunker, a bank, and then no shelter at all."""
import random
from lp import *
SLUG='palmieri'; FPS=30; END=75.0; PCT=67
VOICE='am_michael'; SPEED=1.17
SAY={'Palmieri':'Palmyairy','700':'seven hundred','84':'eighty-four','July 2nd':'July second','1966':'nineteen sixty-six','1967':'nineteen sixty-seven','Quang Tri':'Kwang Tree','Con Thien':'Con Tee-en'}
L=[
("s01","This bunker is about to take a direct hit.",0.35),
("s02","Vincent is inside.",0.35),
("s03","And he's already been wounded once.",0.6),
("s04","Vincent Palmieri. His brother and two cousins fought in Korea.",0.3),
("s05","In January 1966, he joins the Marines, to follow them.",0.4),
("s06","His battalion has a nickname. The Walking Dead.",0.55),
("s07","March 1967. Quang Tri, Vietnam.",0.3),
("s08","He's walking point, just behind a tank.",0.35),
("s09","It looks like good cover.",0.7),
("s10","Shrapnel hits him in the neck.",1.0),
("s11","He lives. And by July, he's on a hill called Con Thien.",0.35),
("s12","In English, the Hill of Angels.",0.45),
("s13","On July 2nd alone, more than 700 shells hit his battalion.",0.4),
("s14","84 Marines are dead.",0.8),
("s15","They live under timber, earth and sandbags.",0.4),
("s16","But how much can a bunker take?",0.6),
("s17","Early that month, the enemy is trying to break through.",0.4),
("s18","Then it comes. Straight into the bunker.",1.7),
("s19","He's hit in the arm, the back and the hip.",0.45),
("s20","But he's alive.",0.6),
("s21","His wounds end his time as a Marine.",0.4),
("s22","So he starts again, in the mailroom of a bank.",0.35),
("s23","And he works his way up, to vice president.",0.5),
("s24","Today, he leads a group of wounded veterans in Las Vegas.",0.35),
("s25","He's helped put up signs, so people remember.",0.6),
("s26","Twice, his cover didn't hold.",0.45),
("s27","Now, he stands out in the open.",1.2),
]

T={'s01':(0,2.5),'s02':(2.5,4.05),'s03':(4.05,6.35),'s04':(6.35,7.95),'s04b':(7.95,10.25),'s05':(10.25,12.5),'s05b':(12.5,14.85),'s06':(14.85,17.85),'s07':(17.85,21.3),'s08':(21.3,23.6),'s09':(23.6,25.05),'s10':(25.05,27.0),'s10b':(27.0,28.75),
   's11':(28.75,31.3),'s12':(31.3,33.5),'s13':(33.5,35.6),'s13b':(35.6,37.8),'s14':(37.8,40.0),'s15':(40.0,42.6),'s16':(42.6,44.7),'s17':(44.7,46.2),'s17b':(46.2,47.7),'s18':(47.7,48.95),'s18b':(48.95,51.25),'s19':(51.25,53.6),'s20':(53.6,55.05),
   's21':(55.05,57.35),'s22':(57.35,60.1),'s23':(60.1,62.75),'s24':(62.75,64.4),'s24b':(64.4,66.35),'s25':(66.35,69.2),'s26':(69.2,71.1),'s27':(71.1,75.0)}
HIT1=25.38; HIT2=49.8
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
ALLJ=('root','head','armL','armR','foreL','foreR','legL','legR','shinL','shinR')
def join(J,fn): on(J['body'],fn); [on(J[k],lambda t:None) for k in ALLJ]
def still_(*O): [on(o,lambda t:None) for o in O]
# ---------------------------------------------------------------- looks: smoky red hill; green March; one low red sun; cool city; a clean desert evening
SIEGE=dict(sun=(-.50,-.55,.55),sunc='#ffd9a8',sunp=2.6,amb_up='#a9a3ae',amb_dn='#8a6656',fog='#d3a886',fogd=120,sky_top='#8d8796',sky_hor='#e6bd98',sky_bot='#d3a886',ao=.8)
CLAY=dict(sun=(-.55,-.40,.62),sunc='#ffecc8',sunp=2.9,amb_up='#a4b8dc',amb_dn='#96705a',fog='#e2d3bd',fogd=420,sky_top='#5b98d2',sky_hor='#f3e4c8',sky_bot='#d9c5a6',ao=.9)
EVE=dict(sun=(-.70,.40,.30),sunc='#ffb27a',sunp=2.4,amb_up='#9a94b4',amb_dn='#8a6660',fog='#d9a78e',fogd=160,sky_top='#6d6f9c',sky_hor='#f0b893',sky_bot='#d9a78e',ao=.4)
INB=dict(sun=(-.45,-.62,.55),sunc='#ffd29a',sunp=2.1,amb_up='#8f8790',amb_dn='#7a6254',fog='#4a3a34',fogd=0,sky_top='#f0d2ac',sky_hor='#f0d2ac',sky_bot='#e0b890',ao=.4)
GREEN=dict(sun=(-.50,-.45,.68),sunc='#f8efd6',sunp=2.1,amb_up='#a9bac0',amb_dn='#7c8462',fog='#c9d5c4',fogd=190,sky_top='#94a9b6',sky_hor='#dfe5d4',sky_bot='#c9d5c4',ao=.8,r14=True)
WALK=dict(r14=True,sun=(.12,.90,.16),sunc='#ff9a5a',sunp=2.6,amb_up='#6a5a7c',amb_dn='#4a3444',fog='#e58a5e',fogd=70,sky_top='#5d4a78',sky_hor='#ffb070',sky_bot='#e58a5e',ao=.4)
KOREA=dict(sun=(.55,.55,.40),sunc='#dfe8ff',sunp=1.8,amb_up='#93a3c4',amb_dn='#7c88a6',fog='#c3cede',fogd=120,sky_top='#7f91ae',sky_hor='#dbe3ee',sky_bot='#c3cede',ao=.4)
WINTER=dict(sun=(-.45,-.45,.42),sunc='#ffe6c4',sunp=2.3,amb_up='#a6b6d2',amb_dn='#928c96',fog='#d3d9e4',fogd=150,sky_top='#86a2c8',sky_hor='#efe9e2',sky_bot='#d3d9e4',ao=.8)
PARADE=dict(sun=(-.50,-.50,.60),sunc='#fff2d2',sunp=2.9,amb_up='#a6c4ec',amb_dn='#9a8f76',fog='#e3e8de',fogd=380,sky_top='#4f97dc',sky_hor='#f1f0d6',sky_bot='#d5d0b8',ao=.8)
MAIL=dict(sun=(.40,-.55,.66),sunc='#ffe0a8',sunp=2.5,amb_up='#a6a2b4',amb_dn='#8a7868',fog='#6a5e58',fogd=0,sky_top='#6a5e58',sky_hor='#6a5e58',sky_bot='#5a4e48',ao=.4)
CITY=dict(sun=(-.62,-.50,.42),sunc='#ffd6a4',sunp=2.7,amb_up='#9db4dc',amb_dn='#8a86a0',fog='#cfd6e6',fogd=420,sky_top='#5d8fd0',sky_hor='#f6e3cc',sky_bot='#cfd6e6',ao=.4)
VEGAS=dict(sun=(-.75,.50,.20),sunc='#ff9f78',sunp=2.0,amb_up='#8c80bc',amb_dn='#7a5c7e',fog='#d58f9c',fogd=900,sky_top='#4a4c94',sky_hor='#ffb08c',sky_bot='#d58f9c',ao=.4)
DESERT=dict(sun=(-.60,-.35,.36),sunc='#ffd49a',sunp=3.0,amb_up='#a4b2e0',amb_dn='#9a7a68',fog='#eac8a8',fogd=900,sky_top='#4f86cc',sky_hor='#ffdcae',sky_bot='#eac8a8',ao=.4)
RED=('#a85a3e','#b56647','#994f36'); BAG=('#b8925f','#a98454','#c4a06c','#9c784c'); TIM=('#7d5a3c','#6d4d33','#8a6645'); FLAK='#69714c'
# ---------------------------------------------------------------- Marines
def mar(i,loc=(0,0,0),rot=0,rifle=True,radio=False,flak=True,**k):
    J=lib('nadal').gi(loc,rot,i,radio,rifle and not LOOK.get('r14'),**k)
    if rifle and LOOK.get('r14'): J['rifle']=m14(J['body'])
    if flak: loft([ring_z(.0,.215,.163),ring_z(.25,.236,.176),ring_z(.44,.262,.166),ring_z(.545,.165,.128)],mat((FLAK,'#5f6845')[i%2]),None,J['body']); loft([ring_z(.52,.125,.115),ring_z(.60,.115,.105)],mat('#59613f'),None,J['body'])
    return J
def m14(parent=None,loc=(0,0,0),rot=(0,0,0),mag=True):   # wood and steel: the Marines still carried it in March 1967. mag=False: the M1 of Korea
    e=empty('m14',parent,loc,rot); W,K=mat('#6d4a2c'),mat('#2b2b2c'); loft([[(-.022,-.06,.075),(.022,-.06,.075),(.018,-.06,.015),(-.018,-.06,.015)],[(-.022,-.36,.055),(.022,-.36,.055),(.022,-.36,-.075),(-.022,-.36,-.075)]],W,None,e); box((.046,.62,.055),W,e,(0,.22,.035),(0,0,0)); box((.034,.26,.03),K,e,(0,.08,.075)); tube((0,.50,.045),(0,.74,.045),.012,.010,K,e,5); box((.012,.03,.05),K,e,(0,.66,.07))
    if mag: box((.028,.07,.12),K,e,(0,.13,-.05))
    return e
def ports(J,*a): lib('nadal').ports(J,*a)
def walk(J,path,ph=0,rate=.95,stride=.42,head=None): march(J,path,rate,ph,stride,head=head); ports(J,(.10,.24,.10),(-.1,.35,.85))
def soft(*a,**k): lib('parlatore').dust(*a,**k)   # soft red dust
def motes(n,b,seed=1,r=(.003,.009),drift=(.03,.01,-.03)): lib('leavey').dust(n,b,seed,r,('#ffe0b0','#d9a880'),drift)
# ---------------------------------------------------------------- sandbags, timber, clay
def bag(B,p,rot=0,c=0,L=.54,w=.34,h=.20,rd=random):
    q=Matrix.Rotation(rot,3,'Z'); vs=[]; j=lambda:rd.uniform(-.012,.012)
    for x,k in ((-L/2,.72),(-L*.30,1),(L*.30,1),(L/2,.72)):
        for y,z in ((-w/2,-h/2),(w/2,-h/2),(w/2,h*.36),(w*.30,h/2),(-w*.30,h/2),(-w/2,h*.36)): vs.append(V(p)+q@V((x+j(),y*k+j(),z*k)))
    n=6; B.add(vs,[(r*n+i,r*n+(i+1)%n,(r+1)*n+(i+1)%n,(r+1)*n+i) for r in range(3) for i in range(n)]+[tuple(range(n)),tuple(range(3*n,4*n))],BAG[c%4])
def bagrow(B,a,b,z,rd,off=0,gap=None,rows=1):
    a,b=V((*a,0)),V((*b,0)); d=b-a; L=d.length; r=math.atan2(d.y,d.x); n=max(1,round(L/.55))
    for k in range(rows):
        for i in range(n+(1 if (k+off)%2 else 0)):
            u=(i+(0 if (k+off)%2 else .5))/n; p=a+d*min(1,max(0,u))
            if gap and gap(p.x,p.y,z+k*.19): continue
            bag(B,(p.x,p.y,z+k*.19+.10),r+rd.uniform(-.05,.05),rd.randrange(4),rd=rd)
def bunk(loc=(0,0,0),rot=0,W=4.2,D=3.4,seed=1,loose=False,ruin=False,det=True):
    """a sandbag bunker, door and firing slit on its -Y side. loose: the pieces over the door are separate objects for simulate()"""
    rd=random.Random(seed); B=Batch(); x,y=W/2,D/2; F=[]
    door=lambda a,b,z:b<-y+.1 and (.25<a<1.35 and z<1.40 or (-1.55<a<-.55 and .72<z<1.05)); hole=lambda a,b,z:ruin and b<.3 and z>1.02+.35*abs(a+.2)+.1*rd.random()
    if not det: bagrow(B,(-x,-y),(x,-y),0,rd,rows=8,gap=door); [bagrow(B,(s*x,-y),(s*x,y),0,rd,rows=8) for s in (-1,1)]
    else: bagrow(B,(-x,-y),(x,-y),0,rd,rows=8,gap=lambda a,b,z:door(a,b,z) or hole(a,b,z)); [bagrow(B,(s*x,-y),(s*x,y),0,rd,rows=8,gap=hole) for s in (-1,1)]
    if not ruin:
        for i in range(9): u=-x+.1+i*(W-.2)/8; B.tube((u,-y-.45,1.62),(u,y+.2,1.62),.11,.11,TIM[i%3],6); B.add([(u+.11*math.cos(pi*m/3),-y-.452,1.62+.11*math.sin(pi*m/3)) for m in range(6)],[tuple(range(6))],'#a57f56')
        for k in range(3):
            q=.12+.26*k
            for j in range(5):
                yy=-y-.12+q+j*(D-2*q+.1)/4
                if loose and j<2: continue
                bagrow(B,(-x-.10+q,yy),(x+.10-q,yy),1.72+.19*k,rd,k)
        if loose:
            for k in range(3):
                q=.12+.26*k; n=7-k
                for j in range(2):
                    for i in range(n): b=Batch(); bag(b,(0,0,0),0,rd.randrange(4),.52,.33,.18,rd); o=b.done(name='lb'); o.location=(-x+.2+q+(i+.5)*(W-.4-2*q)/n,-y-.12+q+j*.36,1.85+.20*k); F.append(rigid(o,(.25,.155,.085),density=1.4,hold=HIT2-T['s18b'][0]))
    else:
        for i,(a,b,c) in enumerate(((-1.2,1.5,.5),(.1,1.35,-.35),(1.0,1.6,.25))): B.tube((a,-y+.2,.15),(a+c,y,b),.11,.11,TIM[i],6)
        for i in range(34): bag(B,(rd.gauss(0,1.2),-y-.2+rd.gauss(0,.6),.10+.16*rd.random()),rd.uniform(0,3),i,rd=rd)
    for a in (.25,1.35): B.tube((a,-y-.05,0),(a,-y-.05,1.52),.09,.09,TIM[0],6)
    B.tube((.05,-y-.06,1.50),(1.55,-y-.06,1.50),.10,.10,TIM[1],6); B.add([(-x+.25,-y+.2,0),(x-.25,-y+.2,0),(x-.25,-y+.2,1.5 if not ruin else .9),(-x+.25,-y+.2,1.5 if not ruin else .9)],[(0,1,2,3)],'#2a1d1a')
    e=empty('bunk',None,loc,(0,0,rot)); B.done(e,'bags')
    if not ruin: loft([[(-x+.5,-y+.6,2.2),(x-.5,-y+.6,2.2),(x-.5,y-.4,2.2),(-x+.5,y-.4,2.2)],[(-x+1.2,-y+1.1,2.5),(x-1.2,-y+1.1,2.5),(x-1.2,y-1,2.5),(-x+1.2,y-1,2.5)]],mat(RED[0]),None,e); e.children[-1].name='mound'
    for b in F: b['o'].parent=None; b['o'].location=V(loc)+Matrix.Rotation(rot,3,'Z')@b['o'].location; b['o'].rotation_euler=(0,0,rot)
    e['n']=0; return (e,F) if loose else e
def wirey(x0,x1,y,z=0,r=.42,seed=1,step=.34):   # coiled wire
    B=Batch(); P=[]; n=int((x1-x0)/step)*7
    for i in range(n+1): a=2*pi*i/7; P.append(V((x0+(x1-x0)*i/n,y+r*math.cos(a),z+r+r*math.sin(a))))
    [B.tube(a,b,.011,.011,'#6a6460',3) for a,b in zip(P,P[1:])]; [B.tube((x,y,z),(x,y,z+1.0),.03,.03,'#5a4a40',4) for x in [x0+i*2.4 for i in range(int((x1-x0)/2.4)+1)]]; return B.done(name='wire')
def clay(look,seed=3,size=150,n=60,z=lambda x,y:0,far=True,craters=(),cols=RED):
    s=reset(look); f=lambda x,y:z(x,y)+.10*noise.noise(V((x*.28,y*.28,seed)))+sum(-d*math.exp(-(((x-a)**2+(y-b)**2)/r**2)**2)+.35*d*math.exp(-((math.hypot(x-a,y-b)-1.25*r)/(.3*r))**2) for a,b,r,d in craters); lib('nadal').ground(size,f,cols,n,seed,(0,size*.32),.25)
    if far: terrain(1400,30,3,60,('#6d8350','#788d58','#627849'),(0,560,-9),4); ridge(700,90,'#8297a0',3,2600,200,0,-10)
    return s,f
def smokes(P,seed=1,cols=('#8a6a5a','#9c7a66','#745a50')): [column((x,y,0),h,w,18,seed+i,cols,(.3,.05),.10,fire=False) for i,(x,y,h,w) in enumerate(P)]
def burst(x,y,t0,k=1,z=0,seed=1): lib('davis').dirt((x,y,z),t0,.34*k); lib('nadal').chunks((x,y,z+.2),t0,seed,int(10*k),8*k**.5,.16*k,RED); soft((x,y,z+.2),t0+.04,int(22*k),2.4*k,1.8*k,seed=seed,life=(.9,1.9),size=(.14*k,.42*k))
PCAM=(V((-.75,1.4,1.75)),V((.02,10.2,.62)))   # the bunker's own camera place, used at the start, at the hit and at the end
def pcam(s,t,push=.12,sh=0): aim(s.camera,PCAM[0]+V((.02*t,push*t,0))+shake(t,sh,12),PCAM[1],31,.0)
def hillside(look,ruin=False,loose=False,seed=2,sm=True):
    s,f=clay(look,seed,craters=((-3.4,6.6,1.0,.4),(3.6,5.6,.8,.35),(5,15,1.6,.6),(-6,17,1.8,.7))); r=bunk((0,10.4,0),.06,loose=loose,ruin=ruin,seed=5); bunk((-9.5,21,0),.3,seed=6,det=False); bunk((8.8,24,0),-.25,seed=7,det=False); wirey(-24,24,31)
    if sm: smokes([(-13,40,22,3.2),(9,52,26,4),(24,46,20,3)],3)
    [box((.9,.42,.36),mat(('#6f7a4a','#7d7348')[i%2]),None,(-2.75+.2*i,8.0+.3*i,.19+.0*i),(0,0,.3*i-.2)) for i in range(2)]; return s,r
# ---------------------------------------------------------------- the hook
def s01():   # a small thing made of bags, in a field of smoke
    s,_=hillside(SIEGE); burst(7.5,27,.55,1.5,seed=3); burst(-6.5,24,1.5,1.4,seed=5); burst(3.6,33,2.1,1.5,seed=7); lib('nadal').flashes([(-15,60,2),(4,62,2.5),(17,58,2)],3,size=1.0)
    k=lambda t:sum(.10*math.exp(-4*(t-h)) for h in (.55,1.5,2.1) if t>h); return lambda t:pcam(s,t,.55,.012+k(t))
def room(look,door=True,roof=True,hole=False,W=1.9,D=4.6,H=2.05):
    """inside a bunker: clay, a lining of sandbags, posts and beams; doorway to the right at the back"""
    s=reset(look); rd=random.Random(3); B=Batch(); box((2*W+1,D+3,.1),mat(RED[2]),None,(0,D/2,-.05)); O=[box((.2,D+2,H),mat(RED[0]),None,(sx*(W+.22),D/2,H/2)) for sx in (-1,1)]+[box((2*W+.6,.2,.6),mat(TIM[1]),None,(0,D+.24,H+.28))]
    dx0,dx1=.62,1.42; O+=[box((W+.22+dx0,.2,H),mat(RED[0]),None,((dx0-W-.22)/2,D+.22,H/2)),box((W+.22-dx1,.2,H),mat(RED[0]),None,((dx1+W+.22)/2,D+.22,H/2)),box((dx1-dx0,.2,H-1.62),mat(TIM[1]),None,((dx0+dx1)/2,D+.22,H-(H-1.62)/2))] if door else [box((2*W+.4,.2,H),mat(RED[0]),None,(0,D+.22,H/2))]
    [bagrow(B,(sx*(W-.02),.2),(sx*(W-.02),D),0,rd,rows=6) for sx in (-1,1)]; bagrow(B,(-W,D-.02),(dx0-.1 if door else W,D-.02),0,rd,rows=6)
    if door: bagrow(B,(dx1+.1,D-.02),(W,D-.02),0,rd,rows=6)
    for y in (.9,2.7,D-.25):
        for sx in (-1,1): B.tube((sx*(W-.32),y,0),(sx*(W-.32),y,H),.085,.085,TIM[1],7)
    b=B.done(name='lining'); b.visible_shadow=False; [setattr(o,'visible_shadow',False) for o in O]
    if roof:
        C=Batch(); n=int((D+.6)/.29)
        for i in range(n):
            y=.0+i*.29
            if hole and 2.0<y<3.4: C.tube((-W,y,H+.12),(-.75+.25*math.sin(i*3),y,H+.10),.135,.135,TIM[i%3],6); C.tube((.65+.2*math.sin(i*5),y,H+.10),(W,y,H+.12),.135,.135,TIM[(i+1)%3],6); continue
            C.tube((-W-.1,y,H+.13),(W+.1,y,H+.13),.135,.135,TIM[i%3],6)
        [C.tube((sx*(W-.32),.0,H-.06),(sx*(W-.32),D,H-.06),.10,.10,TIM[0],6) for sx in (-1,1)]; c=C.done(name='roof'); c.visible_shadow=False
    if door: q=quads([((.8,D+3.2,1.2),(3.5,0,0),(0,0,2.6))],mat('#ffe2b8',1.05,1,False)); q.visible_shadow=False; bk=box((3,2,.1),mat('#c98d62'),None,(1,D+1.2,-.04)); 
    return s
def lantern(x,y,z): tube((x,y,z+.12),(x,y,z+.5),.008,.008,mat('#2c2420'),None,4); box((.14,.14,.03),mat('#4a4238'),None,(x,y,z+.12)); box((.14,.14,.03),mat('#4a4238'),None,(x,y,z-.10)); q=ico(.065,mat('#ffd98a',1.5,1,False),None,(x,y,z),1); q.visible_shadow=False; h=ico(.20,mat('#ffc070',1.0,.14,False),None,(x,y,z),2); h.visible_shadow=False; return q
def fallers(ts,n=26,seed=1,x=(-1.5,1.5),y=(1.2,4.3),z=2.0):   # earth trickling from the roof
    rd=random.Random(seed)
    for i in range(n):
        o=ico(rd.uniform(.008,.024),mat(rd.choice(('#c07a56','#d9a880','#a86246'))),None,(0,0,-9),1); a,b,t0=rd.uniform(*x),rd.uniform(*y),rd.choice(ts)+rd.uniform(0,.5)
        on(o,lambda t,o=o,a=a,b=b,t0=t0:setattr(o,'location',(a,b,z-4.9*(t-t0)**2) if 0<t-t0<.62 else (0,0,-9)))
def sitting(J,x,y,rot,lean=-.35): J['root'].rotation_euler=(0,0,rot); seat(J,.02,lean,1.45); J['root'].location=(x,y,J['root'].location.z)
def crate_(x,y,rot=0,c='#6f7a4a',sz=(.95,.42,.38)): box(sz,mat(c),None,(x,y,sz[2]/2),(0,0,rot)); box((sz[0]+.02,.05,.06),mat('#4e5636'),None,(x,y,sz[2]*.7),(0,0,rot))
def s02():   # one man under the beams
    s=room(INB); lantern(-.55,3.6,1.55); crate_(-.35,2.95); crate_(1.25,2.0,1.4,'#7d7348'); J=mar(1); sitting(J,-.35,2.95,pi-.55,-.42); J['root'].location.z+=.02; ports(J,(.08,.30,.0),(.9,.25,.55)); on(J['head'],lambda t:setattr(J['head'],'rotation_euler',(-.30+.42*ease((t-.35)/.25),0,.35*ease((t-.4)/.3)))); fallers((.30,.9),30); motes(50,((-1.4,1.4),(1,4.5),(.2,1.9)),3)
    return lambda t:aim(s.camera,V((.30-.05*t,-.10+.22*t,1.28))+shake(t,.012+(.05*math.exp(-6*(t-.3)) if t>.3 else 0),12),V((-.50,3.3,.90)),30,.0)
def s03():   # the back of his neck
    s=room({**INB,'sunp':2.3,'sun':(-.65,-.45,.50)}); b,h=bust(None,OD,None,'#241b14',None,chev=0,skin=SKV); b.location=(.02,1.55,.88); b.rotation_euler=(0,0,-.35); vest(b); helm(h); W=mat('#e2ac86'); [box((.006,.005,.030),W,h,(.036+.015*i,-.1085,.004+.014*i+.004*(i%2)),(.2,.75+.25*(-1)**i,0)) for i in range(3)]
    lantern(-.62,2.6,1.72); on(h,lambda t:setattr(h,'rotation_euler',(-.16-.05*math.sin(t*1.4),0,.10+.12*ease(t/2.2)))); motes(40,((-1,1),(.8,3),(.6,1.9)),4); fallers((1.2,),16,2,(-.8,.8),(1.8,3.4))
    return lambda t:aim(s.camera,V((.30-.06*t,.40+.10*t,1.42)),V((.02,1.6,1.24)),37,.0)
OD='#5a6440'; SKV='#d3a07a'
def vest(b): F=mat(FLAK); loft([ring_z(-.92,.35,.235,10),ring_z(-.35,.375,.245,10),ring_z(-.02,.395,.235,10),ring_z(.13,.33,.20,10),ring_z(.20,.20,.165,10)],F,None,b); loft([ring_z(.15,.19,.165,10),ring_z(.265,.165,.150,10)],mat('#5b6340'),None,b); [box((.012,.012,.5),mat('#59613f'),b,(x,-.246,-.35)) for x in (-.2,0,.2)]
def helm(h): lib('nadal').m1(h,.27,1.14); loft([ring_z(.10,.157,.172,12),ring_z(.22,.166,.182,12),ring_z(.31,.160,.176,12)],mat('#2b2018'),None,h,loc=(0,-.012,0))
def s04():   # who he was, seen from behind: no picture of him could be read
    s=reset({**GREEN,'sun':(-.70,.10,.55),'sunp':2.6,'ao':.4}); lib('nadal').ground(260,lambda x,y:-3+.8*noise.noise(V((x*.03,y*.03,1))),('#7f9a56','#8ca55f','#728c4a'),40,3,(0,120)); jungle([(-40+i*5.5,60+(i*7)%22,-3,8+i%4) for i in range(16)],3,under=0); ridge(420,90,'#8ba0a0',3,1700,150,0,-6); ridge(300,40,'#7b9480',6,1500,120,0,-6); [cloud(26,i,None,(-140+i*95,520,120+20*(i%2)),mat('#eef0e8'),5,.35) for i in range(4)]
    b,h=bust(None,OD,None,'#241b14',None,chev=0,skin=SKV); b.location=(.05,2.0,.72); b.rotation_euler=(0,0,.42); vest(b); helm(h); on(h,lambda t:setattr(h,'rotation_euler',(.02,0,.34-.30*ease((t-.2)/1.1)))); m14(b,(-.30,-.23,-.05),(1.35,0,.25)).scale=(1.15,)*3
    return lambda t:aim(s.camera,V((-.35+.12*t,.35+.05*t,1.20)),V((.06,2.1,.98)),33,.0)
def s04b():   # three men on a white ridge
    s=reset(KOREA); z=lambda x,y:2.4*math.exp(-((y-15)/9)**2)+.25*noise.noise(V((x*.2,y*.2,1)))+.04*x; lib('nadal').ground(160,z,('#e6edf8','#d8e2f0','#f0f4fb'),64,3,(0,40),.3); ridge(260,70,'#93a4c0',5,1200,110,0,-6); ridge(170,30,'#aebcd4',2,900,80,0,-6)
    for i in range(3):
        J=lib('nadal').gi((0,0,0),0,i+1,rifle=False,h=1.76-.03*i); J['rifle']=m14(J['body'],mag=False); C=mat(('#6d6850','#5f5d4a','#777058')[i]); loft([ring_z(-.34,.27,.21),ring_z(.0,.25,.19),ring_z(.44,.28,.185),ring_z(.56,.14,.12)],C,None,J['body']); walk(J,lambda t,i=i:(-1.9+i*1.55+.55*t,13.6+.35*i,z(-1.9+i*1.55+.55*t,13.6+.35*i)-.05,-pi/2+.25),i*1.8,.8,.36)
    lib('fike').snowfall(150,((-5,5),(2,15),(0,8)),3); return lambda t:aim(s.camera,V((-.5+.18*t,3.2,1.9)),V((.05,14,2.85)),42,.0)
def s05():   # a winter street, one bag
    s=reset(WINTER); box((70,320,.1),mat('#c9ced8'),None,(0,100,-.05)); [box((3.2,320,.18),mat('#e9eef6'),None,(x,100,.0)) for x in (-5.4,5.4)]; K=lib('fike')
    for i in range(7): K.brick(-11.3,6+i*11,10.4,9,(9.5,11,9,12,10,9.5,11)[i],('#96584a','#a86a54','#80483e','#b07a5c')[i%4],pi/2,shop=False); K.brick(11.3,2+i*11,10.4,9,(11,9.5,12,9,11,10,9)[i],('#a86a54','#80483e','#b07a5c','#96584a')[i%4],-pi/2,shop=False)
    [K.bare_tree(x,y,5.5,i) for i,(x,y) in enumerate(((-5.2,13),(5.2,19),(-5.2,31),(5.2,38)))]; J=fig('#4f5a6c','#4a4550',SKV,'#241b14',h=1.76); g=box((.20,.52,.34),mat('#7a5138'),J['foreR'],(.02,.02,-.46)); box((.05,.16,.05),mat('#4a3226'),J['foreR'],(.02,.02,-.29))
    march(J,lambda t:(.05,4.4+1.35*t,0,0),1.0,.4,.44); on(J['armL'],lambda t:setattr(J['armL'],'rotation_euler',(-.4*math.sin(2*pi*t+.4),0,0))); loft([ring_z(.50,.15,.13),ring_z(.62,.10,.10)],mat('#8a3f3a'),None,J['body']); K.snowfall(120,((-5,5),(1,16),(0,8)),2)
    return lambda t:aim(s.camera,V((-.85+.1*t,.3+.75*t,1.35)),V((.35,14,1.85)),31,.0)
def s05b():   # one of many
    s=reset(PARADE); terrain(500,20,.02,30,('#c9bda0','#d2c6aa'),(0,150,-.02),2); [barracks(26,9,2,None,(-26+i*30,64,0),pi/2,wall='#efe8d6',eave='#7a8a6a') for i in range(3)]; [lib('leavey').boulder(-60,60)]; tube((9.6,44,0),(9.6,44,14),.12,.07,mat('#f0ede4'),None,6); flag_us(None,(9.6,44,11.4),4.4,2.4)
    for r_ in range(6):
        for c in range(4): J=fig('#7f8a5a','#6f7a4e',lib('nadal').SK[(r_*3+c)%5],'#2b2018',None,h=1.72+.02*((r_+c)%4)); march(J,lambda t,r_=r_,c=c:(-1.65+c*1.1,5.4+r_*1.7+1.15*t,0,0),.95,0,.46); on(J['armL'],lambda t,J=J:(setattr(J['armL'],'rotation_euler',(-.42*math.sin(2*pi*.95*t),0,0)),setattr(J['armR'],'rotation_euler',(.42*math.sin(2*pi*.95*t),0,0)))); on(J['armR'],lambda t:None); lib('nadal').m1(J['head'],band=False,col='#5f6a44')
    return lambda t:aim(s.camera,V((-3.3+.5*t,.4+.6*t,1.9+.5*t)),V((.35,14,1.05)),31,.0)
def s06():   # a file against the sun
    s=reset(WALK); terrain(160,40,.2,9,('#5a3a3c','#643f3e','#4f3338'),(0,50,-.15),3); q=V((.16,.955,.215)); [setattr(disc(None,q*k,-q,r,mat(c,1.05,1,False),32),'visible_shadow',False) for k,r,c in ((3000,330,'#ffbe80'),(2950,240,'#ffe2ae'))]; N=lib('nadal'); N.blades(N.scatter(420,-9,9,2.0,26,3,lambda x,y:7.6<y<9.4 or y<4 and abs(x)<1.6),('#6b4238','#7a4b3a','#5a3734'),1.0,.045,3,per=6)
    for i in range(8): J=mar(i,radio=i==3); walk(J,lambda t,i=i:(-6.6+i*1.75+.75*t,8.5+.15*math.sin(i*2),-.05,-pi/2),i*1.9,.8,.38); on(J['head'],lambda t,J=J,i=i:setattr(J['head'],'rotation_euler',(-.22,0,.08*math.sin(t+i))))
    jungle([(-26+i*4.4,44+(i*5)%9,0,7+i%3) for i in range(13)],4,('#5a3a48','#643f4a','#4f3442'),'#3f2c34',0); motes(70,((-4,4),(3,8),(.1,2.8)),3,(.006,.016),(.12,.02,.03)); return lambda t:aim(s.camera,V((-.6+.3*t,.6,1.05)),V((.25+.15*t,9,1.18)),32,.0)
# ---------------------------------------------------------------- the first shelter: a tank
def m48(dist=lambda t:0,parent=None):
    """US medium tank of the Vietnam years, 90 mm gun, facing +Y. root, hull, turret, gun"""
    c1,c2,c3='#6a7046','#565c39','#7b8153'; M,D,L,K=mat(c1),mat(c2),mat(c3),mat('#23211f'); J={}; r=J['root']=empty('m48',parent); h=J['hull']=empty('hull',r)
    R8=lambda y,w,z0,z1:[(-w*.55,y,z0),(w*.55,y,z0),(w,y,z0+(z1-z0)*.45),(w*.96,y,z1-.08),(w*.80,y,z1),(-w*.80,y,z1),(-w*.96,y,z1-.08),(-w,y,z0+(z1-z0)*.45)]
    loft([R8(-3.05,.95,.75,1.52),R8(-2.75,1.05,.50,1.62),R8(.2,1.08,.42,1.55),R8(1.9,1.05,.42,1.50),R8(2.9,.90,.62,1.18),R8(3.2,.55,.82,1.0)],[M,L],lambda p:1 if p.normal.z>.5 else 0,h); box((3.55,6.1,.06),M,h,(0,-.05,1.24)); [box((.66,.7,.05),M,h,(s*1.44,3.18,1.12),(-.42,0,0)) for s in (-1,1)]
    for sx in (-1,1):
        path=[(-2.15,.05),(2.05,.05),(2.70,.42),(2.95,.82),(2.72,1.12),(-2.72,1.10),(-3.02,.82),(-2.75,.44)]; _bt(path,sx*1.44,.66,('#3a342f','#4d453d'),r,dist)
        for y in (-2.0,-1.2,-.4,.4,1.2,2.0): _wl(r,sx*1.46,y,.38,.33,.42,M,D,dist)
        _wl(r,sx*1.46,2.56,.80,.30,.40,M,D,dist,9); _wl(r,sx*1.46,-2.62,.80,.32,.40,M,D,dist,10); [box((.60,1.25,.36),M,h,(sx*1.43,y,1.44),(0,0,0),.92) for y in (-1.75,-.35,1.05)]; tube((sx*.72,3.02,1.22),(sx*.72,3.14,1.20),.10,.10,mat('#efe6c8'),h,8)
    # the back: two louvred doors, a towing eye, lamps
    [box((.78,.05,.62),D,h,(sx*.42,-3.07,1.16)) for sx in (-1,1)]; quads([((sx*.42,-3.10,.92+.09*i),(.35,0,0),(0,0,.022)) for sx in (-1,1) for i in range(6)],K,h); [tube((sx*.62,-3.05,.72),(sx*.62,-3.22,.72),.07,.07,K,h,7) for sx in (-1,1)]; [box((.12,.05,.08),mat('#b0402e',.8),h,(sx*1.0,-3.08,1.50)) for sx in (-1,1)]; box((.26,.14,.34),L,h,(1.32,-3.02,1.42))
    quads([((x,-1.9+.17*i,1.612),(.38,0,0),(0,.025,0)) for x in (-.45,.45) for i in range(-4,4)],K,h)
    t=J['turret']=empty('turret',h,(0,.35,1.56)); Rg=lambda z,w,f,b,n=14:[(w*math.cos(a),(f if math.sin(a)>0 else b)*math.sin(a),z) for a in [2*pi*(i+.5)/n for i in range(n)]]
    loft([Rg(0,1.0,1.25,1.30),Rg(.22,1.22,1.45,1.85),Rg(.52,1.08,1.18,1.72),Rg(.78,.72,.70,1.15),Rg(.86,.42,.40,.7)],[M,L],lambda p:1 if p.normal.z>.55 else 0,t); g=J['gun']=empty('gun',t,(0,1.28,.36)); box((.95,.34,.46),M,g,(0,.05,0),(0,0,0),.85); tube((0,.2,0),(0,1.0,0),.14,.11,M,g,8); tube((0,1.0,0),(0,3.7,0),.085,.070,M,g,8); box((.40,.20,.15),D,g,(0,3.78,0)); tube((0,2.2,0),(0,2.6,0),.12,.12,D,g,8)
    tube((.38,-.25,.76),(.38,-.25,1.06),.36,.33,M,t,10); disc(t,(.38,-.25,1.065),(0,0,1),.30,D,10); tube((.38,.0,1.02),(.38,.85,1.04),.025,.02,K,t,5); tube((-.55,-1.2,.6),(-.62,-1.35,2.9),.013,.006,K,t,4)
    for i,(x,z,sz,c) in enumerate(((-.62,.38,(.5,.36,.34),'#7d7a52'),(.0,.36,(.62,.36,.30),'#8c8459'),(.62,.38,(.46,.34,.36),'#5c6440'),(.2,.62,(.7,.30,.22),'#a09770'))): box(sz,mat(c),t,(x,-1.92,z),(0,0,.08*(-1)**i))
    tube((-.85,-2.0,.16),(.85,-2.0,.16),.02,.02,K,t,4); return J
import lp as _lp; _bt,_wl=_lp._belt,_lp._wheel
def drive(J,x,y,v,yaw=0,seed=1):
    r,h=J['root'],J['hull']; r.rotation_euler=(0,0,yaw); on(r,lambda t:setattr(r,'location',(x-math.sin(yaw)*v(t),y+math.cos(yaw)*v(t),0))); on(h,lambda t:(setattr(h,'rotation_euler',(.022*noise.noise(V((t*2.2,seed,1))),.012*noise.noise(V((t*1.8,seed,5))),0)),setattr(h,'location',(0,0,.022*noise.noise(V((t*5,seed,9)))))))
def track(look,grass=900,seed=3,y=(0,40),far=True):   # a red track through green country
    s=reset(look); lib('nadal').ground(170,lambda x,y:.07*noise.noise(V((x*.3,y*.3,seed)))+.35*ease((abs(x)-3.0)/2.5),('#7f8c50','#8b9759','#728045'),64,seed,(0,55),.3); quads([((0,y0,.045+.002*(i%2)),(2.6+.25*math.sin(i*1.7),0,0),(0,3.2,0)) for i,y0 in enumerate(range(-8,130,6))],mat('#a87550')); [quads([((sx*1.45,60,.075),(.34,0,0),(0,75,0))],mat('#8f5e40')) for sx in (-1,1)]
    N=lib('nadal'); N.blades(N.scatter(grass,-15,15,y[0],y[1],seed,lambda a,b:abs(a)<3.0),('#8fa254','#7f9449','#a2b064'),1.0,.05,seed,z=lambda a,b:.35*ease((abs(a)-3)/2.5),per=7)
    if far: jungle([(sx*(17+(i*7)%13),16+i*6.5,.2,7+(i*5)%5) for i in range(13) for sx in (-1,1)],seed); ridge(420,80,'#8fa39c',3,1700,150,0,-6)
    return s
def s07():   # from above: a tank, and men strung out behind it
    s=track(GREEN,900,3,(4,44)); v=lambda t:1.5*t; J=m48(v); drive(J,0,21,v); [walk(mar(i,radio=i==4),lambda t,i=i:((-.5,.7,-.9,.8,-.6,.7,-.8)[i],16.2-i*2.1+1.5*t,.05,0),i*1.7,1.05,.46) for i in range(7)]; [soft((sx*1.45,17.6+.4*i,.1),-.6+.55*i,8,.8,.4,seed=2+i,life=(1.2,2),size=(.07,.20)) for i in range(6) for sx in (-1,1)]; on(J['turret'],lambda t:setattr(J['turret'],'rotation_euler',(0,0,.22*math.sin(t*.8))))
    return lambda t:aim(s.camera,V((-5.2+.5*t,3.5+1.5*t,9.2-.9*t)),V((.2,19+1.5*t,.0)),31,.0)
def point(J,y0,v,x=-.25): walk(J,lambda t:(x,y0+v*t,.05,0),.3,1.05,.44,head=lambda t:(-.02,0,.35*math.sin(t*1.1)))
def s08():   # low, beside him, keeping step
    s=track(GREEN,800,5,(3,30)); v=lambda t:1.25*t; J=m48(v); drive(J,.25,11.4,v); K=mar(1); point(K,5.7,1.25); [walk(mar(i+2),lambda t,i=i:((.9,-.8)[i],2.6-i*2+1.25*t,.05,0),i*2,1.05,.44) for i in range(2)]; [soft((.25+sx*1.45,8.2+.7*i,.08),-.5+.5*i,7,.5,.3,seed=3+i,life=(1,1.7),size=(.05,.14)) for i in range(5) for sx in (-1,1)]
    return lambda t:aim(s.camera,V((-2.7+.1*t,1.6+1.25*t,1.0)),V((.35,9.6+1.25*t,1.12)),29,.0)
def s09():   # steel, as wide as a wall
    s=track(GREEN,500,6,(3,30)); v=lambda t:1.2*t; J=m48(v); drive(J,.0,8.3,v); K=mar(1); point(K,3.6,1.2,-.05); [soft((sx*1.45,5.2+.6*i,.08),-.5+.5*i,7,.45,.3,seed=4+i,life=(1,1.7),size=(.05,.13)) for i in range(4) for sx in (-1,1)]; return lambda t:aim(s.camera,V((.42,.2+1.28*t,1.62)),V((.0,7,1.20)),33,.0)
def s10():   # the shell lands on the wrong side of the steel
    H=at('s10',HIT1); s=track(GREEN,600,5,(3,30)); v=lambda t:1.2*min(t,H+.25)+(.25*(1-math.exp(-3*max(0,t-H-.25)))); J=m48(v); drive(J,.25,11.2,v); K=mar(1); ports(K,(.10,.24,.10),(-.1,.35,.85)); y=lambda t:5.8+1.2*min(t,H)
    def fn(t):
        a=2*pi*1.05*min(t,H)+.3; k=ease((t-H-.02)/.38); q,c=math.sin(a),math.cos(a); pose(K,legL=(.44*q)*(1-k)+1.40*k,legR=-.44*q*(1-k)-.05*k,shinL=-.15-1.3*k,shinR=-.15-1.35*k,body=(-.07-.40*k,.10*k,-.30*k),head=(-.35*k,0,0)); K['root'].location=(-.25,y(t),.05-.44*k)
        if k>.3: reach(K,'R',(.10,.13,.56),(1,.1,-.6))
    join(K,fn); lib('pirga').blast((2.9,8.6,.3),H,.30); lib('nadal').chunks((2.7,8.5,.4),H,3,18,8,.12,('#a87550','#6f7a4a','#8f5e40')); soft((2.6,8.5,.3),H+.06,34,2.6,1.7,seed=5,life=(.9,1.8),size=(.12,.38)); L=mar(3); walk(L,lambda t:(1.0,2.6+1.2*min(t,H),.05-.0,0),2,1.05,.44)
    return lambda t:aim(s.camera,V((-2.7,1.7+1.0*min(t,H),1.05))+shake(t,.012+(.35*math.exp(-3.4*(t-H)) if t>H else 0),13),V((.35,9.0+1.0*min(t,H),1.10)),29,.02)
def s10b():   # a hand on his shoulder
    s=track({**GREEN,'fogd':60},500,7,(6,30)); J=m48(); J['root'].location=(1.2,13.5,0); K=mar(1,(-.10,5.2,.05),pi*.80,rifle=False); kneel(K,.05,-.50); reach(K,'R',(.09,.13,.57),(1,.1,-.6)); reach(K,'L',(-.16,.34,.02)); C=mar(2,(.62,5.0,.05),pi*.42,rifle=False); kneel(C,.05,-.30); reach(C,'L',(-.05,.55,.42)); on(C['foreR'],lambda t:reach(C,'R',(.16,.50+.02*math.sin(t*6),.34+.03*math.sin(t*7)))); still_(C['armR']); box((.34,.20,.26),mat('#5c6440'),None,(.95,4.35,.19),(0,0,.4)); on(K['head'],lambda t:setattr(K['head'],'rotation_euler',(-.42+.30*ease((t-.75)/.7),0,.1)))
    column((4.0,13,.1),7,.8,20,3,('#8f7f6c','#a08e78','#7d6f60'),(.35,.05),.12,fire=False); m14(None,(-.9,4.5,.10),(0,pi/2,.7)); return lambda t:aim(s.camera,V((-.35+.08*t,1.7+.12*t,1.25)),V((.18,5.5,.62)),31,.0)
# ---------------------------------------------------------------- the hill
def hz(x,y): return 9*math.exp(-(((x-1)/24)**2+((y-46)/22)**2)**1.4)
def hill(look,seed=4,b=9,men=6):
    s,f=clay(look,seed,190,80,hz,craters=((-9,30,1.8,.7),(8,26,1.5,.6),(13,38,2,.8),(-14,42,2,.8),(3,20,1.2,.5),(-4,56,2,.8))); rd=random.Random(seed)
    P=((-1.5,30,.1),(6.5,33.5,-.2),(-8.5,36,.35),(.8,38.5,0),(11,43,-.4),(-4.2,45,.2),(4.8,47,-.1),(-12,50,.5),(-1,24,.0))[:b]
    for i,(x,y,r_) in enumerate(P): bunk((x,y,hz(x,y)-.25),r_,seed=i+3,det=False)
    [wirey(-34,34,y,hz(0,y)-9+.0 if 0 else 0,.5,seed=i,step=.5) for i,y in enumerate((8,10.5))]
    for i in range(men): J=mar(i,(P[i%len(P)][0]+1.8+rd.uniform(-.4,.6),P[i%len(P)][1]-2.6,0),rd.uniform(-2,2)); J['root'].location.z=hz(*J['root'].location[:2])+.05; ports(J)
    J=m48(); J['root'].location=(-7.6,26.5,hz(-7.6,26.5)+.1); J['root'].rotation_euler=(0,0,.5); tube((2.5,46,hz(2.5,46)),(2.5,46,hz(2.5,46)+6),.07,.05,mat('#8a7a68'),None,5); tube((2.5,46,hz(2.5,46)+6),(2.5,46,hz(2.5,46)+9),.02,.01,mat('#3a3430'),None,4); return s
def s11():   # up over the wire
    s=hill(CLAY); lib('nadal').fly(lib('nadal').huey(text=False),lambda t:V((13-3.2*t,52+2*t,17+.5*t)),lambda t:(-.08,.05,.95)); return lambda t:aim(s.camera,V((-3.6+.6*t,2.6+1.4*t,1.5+2.6*ease(t/2.5))),V((.4,40,5.6)),30,.0)
def s12():   # from high up, light on it, and the north beyond
    s=hill({**CLAY,'fogd':900},men=0); quads([((-60,250,-2.4),(26,0,0),(8,120,0)),((60,430,-2.3),(150,0,0),(-10,9,0))],mat('#8fb6d0')); jungle([(random.Random(i).uniform(-90,90),random.Random(i+99).uniform(95,240),-3,random.Random(i+7).uniform(7,11)) for i in range(70)],3,('#5f7a4a','#6d8853','#547044'),under=0); C=[cloud(20,i,None,(0,0,0),mat('#ffffff'),5,.32) for i in range(4)]; [on(c,lambda t,c=c,i=i:setattr(c,'location',(-120+i*85+3*t,330+30*(i%2),52+9*(i%3)))) for i,c in enumerate(C)]
    return lambda t:aim(s.camera,V((-18+3*t,-16+1.5*t,31-.8*t)),V((.5,58,3)),31,-.02)
def s13():   # they walk across the hill
    s=hill(SIEGE,men=0); B=((-7,27,.25,1.7),(6,29,.55,1.6),(-2,35,.85,1.9),(9,37,1.15,1.7),(-10,41,1.40,1.9),(1.5,26,1.70,1.6)); [burst(x,y,t0,k,hz(x,y),i) for i,(x,y,t0,k) in enumerate(B)]; smokes([(-16,58,26,4),(12,64,30,5),(0,70,24,4)],2)
    return lambda t:aim(s.camera,V((-2.6+.5*t,4+.8*t,4.4))+shake(t,.03+sum(.16*math.exp(-4*(t-b[2])) for b in B if t>b[2]),12),V((.3,36,6.6)),30,.0)
def trench(look):
    s=reset(look); z=lambda x,y:(-1.25 if abs(x)<.95 else -1.25+1.45*ease((abs(x)-.95)/.40))+.07*noise.noise(V((x,y*.6,2))); lib('nadal').ground(46,z,RED,120,4,(0,18),.2); rd=random.Random(4); B=Batch(); [bagrow(B,(sx*1.62,.6),(sx*1.62,22),.18,rd,i,rows=3) for i,sx in enumerate((-1,1))]; B.done(name='rim'); ridge(300,40,'#a08478',3,1300,120,0,-8); return s
def s13b():   # and all you can do is get low
    s=trench(SIEGE); hs=(.35,.95,1.5)
    for i,(x,y,r_) in enumerate(((-.42,4.4,-.5),(.45,5.4,.6),(-.45,6.9,-.4),(.42,8.4,.5),(-.4,10,-.5))):
        J=mar(i,(x,y,-1.2),r_+pi,rifle=i%2==1); kneel(J,-1.2,-.62); reach(J,'R',(.13,.16,.88),(1,.3,.1)); reach(J,'L',(-.13,.16,.88),(-1,.3,.1)); 
        if i%2: J['rifle'].location=(.32,.25,-.2); J['rifle'].rotation_euler=(1.3,0,0)
        on(J['body'],lambda t,J=J,i=i:setattr(J['body'],'rotation_euler',(-.62-.14*sum(math.exp(-5*(t-h-.03*i)) for h in hs if t>h+.03*i),0,0)))
    for i,(x,y,k) in enumerate(((3.6,10,1.0),(-3.9,13,1.2),(3.4,15,1.2))): burst(x,y,hs[i],k,.2,i+2)
    return lambda t:aim(s.camera,V((-.12+.05*t,1.0+.10*t,.62))+shake(t,.015+sum(.16*math.exp(-4*(t-h)) for h in hs if t>h),13),V((.05,7.4,-.42)),31,.0)
def s14():   # one nail, too many names
    s=reset({**EVE,'sun':(-.60,-.52,.42),'fogd':60}); [tube((x,1.6,-1),(x,1.6,3),.21,.21,mat(TIM[i%3]),None,9) for i,x in enumerate((-.86,-.43,.0,.43,.86))]; box((3,.1,5),mat('#3a2620'),None,(0,1.75,1)); tube((.0,1.42,1.92),(.0,1.24,1.96),.014,.014,mat('#3a3432'),None,6)
    for i in range(9):
        L=.34+.055*((i*4)%7); e=empty('tag',None,(.0,1.27+.008*i-.03,1.94)); a=(i-4)*.115; M=mat(('#b9bec4','#a7adb5','#c8ccd0')[i%3]); [tube((sx*.004,0,0),(sx*.030,0,-L),.0035,.0035,mat('#8a8f96'),e,4) for sx in (-1,1)]
        for j in (0,1): loft([[(x*.050,-.004-.008*j,-L-.02+z*.13) for x,z in ((-1,-.15),(-.7,0),(.7,0),(1,-.15),(1,-.95),(.7,-1.1),(-.7,-1.1),(-1,-.95))],[(x*.050,.002-.008*j,-L-.02+z*.13) for x,z in ((-1,-.15),(-.7,0),(.7,0),(1,-.15),(1,-.95),(.7,-1.1),(-.7,-1.1),(-1,-.95))]],M,None,e); quads([((0,-.0055-.008*j,-L-.055-.022*k),(.034,0,0),(0,0,.0028)) for k in range(4)],mat('#6d747c'),e)
        on(e,lambda t,e=e,a=a,i=i:setattr(e,'rotation_euler',(0,-a+.030*math.sin(t*1.9+i*.8),.12*math.sin(t*1.3+i))))
    motes(30,((-.5,.5),(.6,1.4),(1.0,2.2)),3,(.002,.005)); return lambda t:aim(s.camera,V((-.10+.03*t,-.05+.05*t,1.60)),V((.0,1.4,1.50)),37,.0)
def s15():   # hands, bags, more bags
    s,f=clay(CLAY,5,craters=((4,17,1.4,.5),)); bunk((0,9.6,0),.0,seed=8,det=False); bunk((-9,20,0),.3,seed=6,det=False); 
    A=mar(1,(-1.75,6.6,0),-pi/2+.2,rifle=False,flak=False); C=mar(2,(-.35,6.6,0),pi/2-.1,rifle=False,flak=False); U=mar(3,(.55,8.9,2.1),pi+.15,rifle=False,flak=False); kneel(U,2.12,-.45); b=Batch(); bag(b,(0,0,0),0,0); q=b.done(name='mv'); b=Batch(); bag(b,(0,0,0),0,2); q2=b.done(name='mv2'); W=1.3
    def fn(t):
        u=(t%W)/W; k=ease(u/.55); h=V((-1.30+.52*k,6.6,1.02+.10*math.sin(pi*k))); q.location=h; q.rotation_euler=(.1,0,pi/2)
        ka=1-ease((u-.55)/.2) if u>.55 else 1; reach(A,'R',(.14,.40+.12*k*ka,.10)); reach(A,'L',(-.14,.40+.12*k*ka,.10)); kc=min(1,k*1.2); reach(C,'R',(.14,.52-.10*kc,.10)); reach(C,'L',(-.14,.52-.10*kc,.10)); pose(A,body=(-.10,0,-.12*k)); pose(C,body=(-.10,0,.10*(1-k)))
        v=((t+.5)%W)/W; g=ease(v/.6); q2.location=(.55,7.95,2.62-.24*g); reach(U,'R',(.16,.55,.36-.20*g)); reach(U,'L',(-.16,.55,.36-.20*g)); pose(U,body=-.42-.18*g)
    join(A,fn); still_(q,q2,C['body'],U['body'],*[X[k] for X in (C,U) for k in ('armL','armR','foreL','foreR')]); B=Batch(); rd=random.Random(3); [bag(B,(-2.6+rd.uniform(-.5,.5),7.4+rd.uniform(-.5,.5),.1+.19*(i//6)),rd.uniform(0,3),i,rd=rd) for i in range(16)]; B.done()
    N=mar(4,(1.9,6.9,0),.5,rifle=False,flak=False); sp_=lib('patton').spade(N['body']); 
    def fd(t): c=math.sin(t*4.2); pose(N,body=-.60-.12*c,legL=.35,shinL=-.35,legR=-.15,shinR=-.2,head=.1); sp_.location=(.02,.42,.02+.07*c); sp_.rotation_euler=(.55+.25*c,0,.1); reach(N,'R',(.05,.46,.30+.07*c),(1,-.4,-.4)); reach(N,'L',(-.02,.36,-.06+.07*c),(-1,-.4,-.4))
    join(N,fd); still_(sp_); return lambda t:aim(s.camera,V((-1.5+.25*t,.7+.2*t,1.8)),V((.0,8.8,1.12)),30,.0)
def s16():   # signature: down through bags, earth and timber, to the men
    s=reset({**INB,'sun':(-.45,-.70,.50),'sunp':2.3,'amb_up':'#a29aa6','amb_dn':'#86705f','sky_top':'#7f9cc4','sky_hor':'#f0d2ac'}); B=Batch(); rd=random.Random(6); W=1.75; H=2.0
    for k in range(4): bagrow(B,(-3.4+.12*k,-.02),(3.4-.12*k,-.02),2.98+.19*k,rd,k); bagrow(B,(-3.4+.12*k,.45),(3.4-.12*k,.45),2.98+.19*k,rd,k)
    Q=lambda x0,x1,z0,z1,c,y=.16:box((x1-x0,.5,z1-z0),mat(c),None,((x0+x1)/2,y+.25,(z0+z1)/2)); Q(-4,4,2.66,2.98,RED[0]); Q(-4,4,2.34,2.66,RED[2]); [B.blob((rd.uniform(-2.6,2.6),.15,rd.uniform(2.42,2.92)),rd.uniform(.03,.09),rd.choice(('#c98a64','#7d4530','#d9a880')),rd) for _ in range(46)]
    for i in range(14): x=-2.05+i*.315; box((.314,.7,.30),mat(TIM[i%3]),None,(x,.30,2.17)); [B.add([(x+r*math.cos(a),-.055-.002*j,2.17+r*math.sin(a)) for a in [2*pi*m/10 for m in range(10)]],[tuple(range(10))],c) for j,(r,c) in enumerate(((.105,'#b58a5e'),(.070,'#94693f'),(.035,'#b58a5e')))]
    [Q(sx*2.9-1.12,sx*2.9+1.12,-1.6,2.34,RED[i]) for i,sx in enumerate((-1,1))]; Q(-1.9,1.9,-1.6,-.04,RED[2]); box((4,.1,2.3),mat('#7d4733'),None,(0,3.0,1.0)).visible_shadow=False; box((4,3,.1),mat('#8f5540'),None,(0,1.6,-.04)); [setattr(box((.2,3,2.4),mat('#8a4c36'),None,(sx*1.88,1.7,1.0)),'visible_shadow',False) for sx in (-1,1)]; box((4,2.9,.1),mat(TIM[1]),None,(0,1.85,2.10)).visible_shadow=False; Q(-6,6,-6,-1.55,RED[1]); [Q(sx*5-1.0,sx*5+1.0,-6,2.34,RED[1]) for sx in (-1,1)]; [bagrow(B,(-1.8,2.8),(1.8,2.8),0,rd,rows=6)]
    for sx in (-1,1): B.tube((sx*1.55,.35,0),(sx*1.55,.35,2.02),.10,.10,TIM[1],7); B.tube((sx*1.55,2.4,0),(sx*1.55,2.4,2.02),.10,.10,TIM[1],7)
    [B.blob((sx*rd.uniform(1.95,3.6),.14,rd.uniform(-1.2,2.2)),rd.uniform(.04,.12),rd.choice(('#c98a64','#7d4530')),rd) for sx in (-1,1) for _ in range(20)]; o=B.done(); lantern(.0,1.5,1.52); crate_(-.78,1.6,.1); crate_(.80,1.7,-.1,'#7d7348')
    J=mar(1); sitting(J,-.72,1.5,-pi/2+.55,-.40); ports(J,(.05,.30,.0),(.9,.2,.6)); K=mar(2,rifle=False); sitting(K,.78,1.6,pi/2-.45,-.42); reach(K,'R',(.10,.42,.16)); reach(K,'L',(-.10,.42,.16)); box((.09,.09,.11),mat('#8f9488'),K['body'],(0,.45,.20)); on(J['head'],lambda t:setattr(J['head'],'rotation_euler',(-.12+.50*ease((t-1.25)/.4),0,.1))); fallers((1.2,1.7),24,3,(-1.3,1.3),(.7,2.2)); d=ease
    return lambda t:aim(s.camera,V((.0,-4.9+1.35*d(t/1.9),4.75-3.45*d((t-.05)/1.65))),V((.0,.6,4.45-3.60*d((t-.05)/1.65))),31,.0)
# ---------------------------------------------------------------- the direct hit
def s17():   # flashes beyond the wire
    s,f=clay({**SIEGE,'fogd':75},6,craters=((2.6,9,1.2,.5),(-4,14,1.5,.6))); wirey(-16,16,11,0,.5,step=.4); wirey(-16,16,13.2,0,.5,seed=2,step=.4); B=Batch(); rd=random.Random(2); bagrow(B,(-4,4.6),(4,4.6),0,rd,rows=4); B.done(); jungle([(-30+i*4.6,44+(i*5)%8,0,7+i%3) for i in range(14)],4,('#6d6a4e','#7a7356','#5f5e48'),under=1); N=lib('nadal'); N.flashes([(-13,41,1.4),(-6,42,1.2),(1,41,1.6),(8,42,1.3),(14,41,1.4),(-2,43,2)],3,size=.75); N.tracers([(-6,41,1.4),(1,41,1.5),(8,41,1.4),(-13,41,1.4)],(0,1,1.6),12,.28,.09,3,spread=5); burst(-3.4,19,.25,1.1,0,4); burst(4.6,24,.85,1.3,0,6); smokes([(-10,52,18,3),(12,56,20,3.4)],4)
    return lambda t:aim(s.camera,V((-.4+.2*t,1.6+.2*t,1.35))+shake(t,.03+sum(.12*math.exp(-4*(t-h)) for h in (.25,.85) if t>h),12),V((.2,20,1.55)),31,.0)
def slit(look):
    s=reset(look); B=Batch(); rd=random.Random(3); g=lambda a,b,z:-1.0<a<1.0 and .95<z<1.62; bagrow(B,(-3,3.4),(3,3.4),-.2,rd,rows=12,gap=g); bagrow(B,(-3,3.75),(3,3.75),-.2,rd,1,rows=12,gap=g); [B.tube((-1.5,y,1.74),(1.5,y,1.74),.10,.10,TIM[0],6) for y in (3.35,3.7)]; [B.tube((-2,.3+i*.29,2.05),(2,.3+i*.29,2.05),.135,.135,TIM[i%3],6) for i in range(11)]; [B.tube((sx*1.5,3.0,-.2),(sx*1.5,3.0,2.0),.09,.09,TIM[1],7) for sx in (-1,1)]; o=B.done(); o.visible_shadow=False; box((6,4,.1),mat(RED[2]),None,(0,2,-.1)); return s
def s17b():   # behind the slit
    s=slit({**INB,'fog':'#e0b48e','fogd':0}); q=quads([((0,30,0),(40,0,0),(0,0,12))],mat('#f0cfa6',1.0,1,False)); q.visible_shadow=False; g=quads([((0,24,-6.4),(40,0,0),(0,0,7))],mat('#b9785a',1.0,1,False)); g.visible_shadow=False; N=lib('nadal'); N.flashes([(-3.0,20,1.5),(-.6,21,1.4),(1.7,20,1.6),(3.4,21,1.5)],5,size=.30)
    K=mar(1,(.15,2.35,-.06),0); N.aimed(K,(.12,.36,.40),(.0,0,0)); pose(K,legL=.18,legR=-.12,shinL=-.1); ks=(.15,.42,.69,.96,1.23); on(K['body'],lambda t:setattr(K['body'],'rotation_euler',(-.16+.05*sum(math.exp(-16*(t-h)) for h in ks if t>h),0,0))); lib('craig').flash((.27,3.65,1.36),ks,.11,d=.05); fallers((.3,.9),24,5,(-1.2,1.2),(1.6,3.1)); motes(36,((-1,1),(1,3.1),(.5,1.9)),4)
    return lambda t:aim(s.camera,V((-.62+.05*t,-.1,1.42))+shake(t,.02,14),V((.08,3.2,1.12)),31,.0)
def s18():   # inside, everyone looks up
    s=room(INB); q=lantern(.0,3.3,1.55); crate_(-.75,2.7,.1); crate_(.95,2.9,-.1,'#7d7348'); J=mar(1); sitting(J,-.72,2.6,pi+.9,-.30); ports(J,(.08,.30,.0),(.9,.25,.55)); K=mar(2); sitting(K,.85,2.9,pi-.9,-.35); ports(K,(.08,.30,.0),(.9,.25,.55)); [on(X['head'],lambda t,X=X,i=i:setattr(X['head'],'rotation_euler',(-.20+.75*ease((t-.40-.08*i)/.22),0,0))) for i,X in enumerate((J,K))]; fallers((.3,.55,.8),40,7)
    return lambda t:aim(s.camera,V((.04,-.55+.30*t,1.22))+shake(t,.02+.05*ease(t/1.2),13),V((.02,3.2,.98+.10*ease((t-.4)/.4))),30,.0)
def s18b():   # the first frame again, and then not
    H=at('s18b',HIT2); s,(e,F)=hillside(SIEGE,loose=True); simulate(F,2.4,0,[dict(t=H,pos=(.1,9.1,1.35),radius=3.0,speed=10)]); lib('pirga').blast((.05,8.7,1.0),H,.40); lib('nadal').chunks((0,8.7,1.4),H,4,26,9,.17,RED+(TIM[0],)); soft((0,9.3,.6),H+.05,110,3.6,3.4,seed=6,life=(1.3,2.5),size=(.14,.46)); [box((.14,1.6,.14),mat(TIM[i%3]),None,(0,0,-9)) for i in range(0)]
    mo=[c for c in e.children if c.name.startswith('mound')]; [on(c,lambda t,c=c:setattr(c,'scale',(1,1,1) if t<H else (.0001,)*3)) for c in mo]
    P=[tube((0,-.8,0),(0,.8,0),.09,.08,mat(TIM[i%3]),None,6) for i in range(5)]
    for i,o in enumerate(P):
        d=V(((-2.6,2.2,-1,3.2,.6)[i],(-1.6,-2.2,-3,.6,-1.2)[i],(6.5,7.2,5.4,6,8.4)[i])); on(o,lambda t,o=o,d=d,i=i:(setattr(o,'location',V((-.8+.4*i,8.9,1.6))+d*max(0,t-H)+V((0,0,-4.9))*max(0,t-H)**2 if t>H else (0,0,-9)),setattr(o,'rotation_euler',(3*t+i,2*t,i+2*t))))
    return lambda t:pcam(s,t,.12,.012+(.42*math.exp(-3*(t-H)) if t>H else 0))
def ruinroom(look):
    s=room(look,hole=True); [tube(a,b,.13,.12,mat(TIM[i%3]),None,6) for i,(a,b) in enumerate((((-1.5,2.2,2.0),(-.05,3.5,.12)),((1.6,2.6,1.9),(.50,3.9,.10)),((-1.0,3.6,1.9),(1.0,3.1,.42))))]; B=Batch(); rd=random.Random(5); [bag(B,(rd.gauss(.1,.65),3.3+rd.gauss(0,.45),.10+.18*rd.random()*max(0,1.4-abs(i%7-3)*.4)),rd.uniform(0,3),i,rd=rd) for i in range(26)]; B.done()
    for q,al in ((1.0,.05),(.72,.05),(.46,.05),(.24,.05)): o=obj('beam',[(-.55*q-.25,2.2,2.6),(.55*q-.25,2.2,2.6),(.55*q-.25,3.2,2.6),(-.55*q-.25,3.2,2.6),(-.75*q+.10,2.5,.02),(.75*q+.10,2.5,.02),(.75*q+.10,3.6,.02),(-.75*q+.10,3.6,.02)],[(0,1,5,4)],mat('#ffe6b8',1.0,al,False)); o.visible_shadow=False
    q=quads([((-.1,2.7,3.4),(1.6,0,0),(0,1.4,0))],mat('#ffe9c2',1.05,1,False)); q.visible_shadow=False; return s
QUIET={**INB,'sun':(-.10,-.35,.92),'sunp':2.2,'amb_up':'#837c8c','amb_dn':'#6c584e'}
def s19():   # near silence. Light where there was a roof
    s=ruinroom(QUIET); motes(130,((-1.2,1.2),(1.0,3.8),(.05,2.4)),4,(.004,.012),(.02,.01,-.06)); h=empty('h',None,(-.55,2.35,.07),(.2,.15,.8)); lib('nadal').m1(h,-.02,1.05); return lambda t:aim(s.camera,V((-.05+.04*t,-.35+.13*t,1.18)),V((.05,3.2,.80)),30,.01)
def s20():   # a hand, and it closes
    s=reset({**QUIET,'sun':(-.45,-.45,.75),'sunp':2.8,'amb_up':'#928a98'}); box((4,4,.1),mat(RED[0]),None,(0,1,-.05)); B=Batch(); rd=random.Random(7); [bag(B,(rd.uniform(-.9,.9),1.05+rd.uniform(0,.8),.10+.17*(i%3)),rd.uniform(-.6,.6),i,rd=rd) for i in range(15)]; [B.blob((rd.uniform(-.7,.7),rd.uniform(.15,1.0),.01),rd.uniform(.01,.045),rd.choice(RED),rd) for _ in range(46)]; B.done(); tube((-1.3,1.15,.62),(.9,1.0,.10),.10,.10,mat(TIM[0]),None,7)
    f,fs=lib('leavey').hand(None,(.08,.62,.075),(.10,.12,2.75),lib('leavey').SKN,'#5d6644',1.75); on(f,lambda t:lib('leavey').grip(fs,.12+.75*ease((t-.25)/.6))); [still_(*[x for x in q if x]) for q in fs]; motes(50,((-.7,.7),(.1,1.3),(.05,.9)),5,(.0015,.005),(.01,.01,-.03)); return lambda t:aim(s.camera,V((-.10+.03*t,-.30+.05*t,.88)),V((.03,.62,.13)),36,.0)
# ---------------------------------------------------------------- afterwards
def s21():   # out of uniform, out of the gate
    s=reset({**PARADE,'sun':(.35,.70,.40),'sunc':'#ffe2b0','sunp':2.6,'amb_up':'#a6b4d8','fog':'#f0dcbc','sky_hor':'#ffe8c0','fogd':260}); terrain(400,24,.05,20,('#8ea862','#9ab36c','#829c58'),(0,120,-.08),3); quads([((0,90,.0),(2.4,0,0),(0,110,0))],mat('#b9b0a2')); [box((1.0,1.0,3.4),mat('#d9cdb4'),None,(sx*3.0,13,1.7)) for sx in (-1,1)]; [box((1.25,1.25,.25),mat('#b8ab90'),None,(sx*3.0,13,3.45)) for sx in (-1,1)]; box((6,.35,.45),mat('#5f6a48'),None,(0,13,3.9)); [barracks(20,9,2,None,(sx*20,34,0),0,wall='#efe8d6',eave='#7a8a6a') for sx in (-1,1)]; [tree((x,y,0),h,i,('#7f9a4a','#8fa854','#6f8a44')) for i,(x,y,h) in enumerate(((-7,24,8),(7.4,28,9),(-9,44,10),(10,52,10)))]
    J=fig('#a89468','#8f7d56',SKV,'#241b14','garrison','#8f7d56',h=1.76); march(J,lambda t:(.0,6.6+.95*t,0,0),.82,.2,.34,limp=.55); W=mat('#f2ece0'); reach(J,'R',(.02,.27,.16),(1,-.3,-1)); loft([[(-.02,.16,.20),(.34,.10,.20),(.34,.10,.03),(-.02,.16,.03)],[(-.04,.32,.20),(.34,.24,.20),(.34,.24,.03),(-.04,.32,.03)]],W,None,J['body']); tube((-.12,-.14,.50),(.26,-.12,.22),.02,.02,W,J['body'],4); g=tube((0,-.30,-.42),(0,.30,-.42),.13,.13,mat('#6d7448'),J['foreL'],9); pose(J,armL=.05)
    return lambda t:aim(s.camera,V((-.75+.1*t,1.5+.2*t,1.45)),V((.3,13,1.55)),32,.0)
def s22():   # below the street, a wall of names
    s=reset(MAIL); box((7,8,.1),mat('#7d6656'),None,(0,2,-.05)); box((7,.2,3.4),mat('#8f8478'),None,(0,4.6,1.7)); box((3.5,.10,2.0),mat('#6b4a32'),None,(0,4.25,1.78)); rd=random.Random(3); L=Batch(); cw,ch=.35,.27
    for i in range(10):
        for j in range(7):
            x,z=-1.575+i*cw,.98+j*ch
            for k in range(rd.choice((0,1,2,3))): L.add([(x-.13,3.80+.02*k,z-.10+.018*k),(x+.12,3.80+.02*k,z-.10+.018*k),(x+.12,4.05,z-.10+.018*k),(x-.13,4.05,z-.10+.018*k),(x-.13,3.80+.02*k,z-.088+.018*k),(x+.12,3.80+.02*k,z-.088+.018*k),(x+.12,4.05,z-.088+.018*k),(x-.13,4.05,z-.088+.018*k)],[(0,1,5,4),(4,5,6,7)],rd.choice(('#f2ead6','#e6dcc2','#d9e0e6','#f0dcc0')))
    [box((.022,.42,1.92),mat('#8a6242'),None,(-1.75+i*cw,3.98,1.79)) for i in range(11)]; [box((3.5,.42,.022),mat('#96704c'),None,(0,3.98,.845+j*ch)) for j in range(8)]; L.done(); box((3.8,.50,.07),mat('#a07a54'),None,(0,3.52,.78)); [box((.08,.45,.78),mat('#7d5a3c'),None,(sx*1.75,3.52,.39)) for sx in (-1,1)]; box((.42,.30,.20),mat('#efe6d2'),None,(-.66,3.46,.92),(0,0,.1)); box((.40,.28,.14),mat('#d9e0e6'),None,(.98,3.46,.89),(0,0,-.1))
    tube((.0,3.0,3.4),(.0,3.0,2.92),.012,.012,mat('#2c2420'),None,4); loft([ring_z(2.72,.26,.26,10),ring_z(2.92,.06,.06,10)],mat('#4f6a5a'),None,loc=(0,3.0,0)); q=ico(.07,mat('#fff0c0',1.5,1,False),None,(0,3,2.70),1); q.visible_shadow=False
    J=fig('#e6dfd0','#4a4550',SKV,'#241b14',h=1.76); J['root'].location=(.12,3.02,0); lib('leavey'); loft([ring_z(.0,.206,.150),ring_z(.25,.224,.160),ring_z(.44,.250,.150)],mat('#6d5f56'),None,J['body']); e=box((.23,.012,.13),mat('#f6efdc'),None); X=((.66,1.60),(.74,1.90),(.62,1.38)); W=.9
    def fn(t):
        i=int(t/W)%3; u=(t%W)/W; k=ease(u/.45); b=ease((u-.62)/.38); g=k*(1-b); x,z=X[i]; p=V((.16,.40,.05)).lerp(V((x-.10,.62,(z-.98))),g); p.y=min(p.y,.60); reach(J,'R',p,(1,-.3,-.7)); reach(J,'L',(-.16,.36,.0),(-1,-.3,-.7)); pose(J,body=(-.05-.05*g,0,-.14*g),head=(-.22+.20*g,0,-.25*x*g)); bpy.context.view_layer.update(); w=J['foreR'].matrix_world@V((0,0,-.36)); e.location=w+V((0,.08,.02)) if u<.55 else (0,0,-9); e.rotation_euler=(1.2,0,0)
    join(J,fn); still_(e); motes(40,((-1.5,1.5),(1,3.6),(.4,2.6)),4,(.002,.006),(.02,.01,-.01)); return lambda t:aim(s.camera,V((-.72+.12*t,-.35+.14*t,1.62)),V((.0,3.6,1.36)),31,.0)
def s23():   # up the outside, floor by floor
    s=reset(CITY); quads([((0,60,-.05),(300,0,0),(0,200,0))],mat('#a9a8b0')); B=Batch(); rd=random.Random(3); F=16; fh=3.6; T_=7.2
    box((2*T_,14,F*fh+4),mat('#d9cbb4'),None,(0,30,(F*fh+4)/2)); box((2*T_+.8,14.8,.8),mat('#c4b498'),None,(0,30,F*fh+4)); [box((.55,.5,F*fh+3),mat('#e8dcc6'),None,(-T_+i*2*T_/6,22.9,(F*fh+3)/2)) for i in range(7)]; W1,W2=[],[]
    for f in range(F):
        for i in range(6): (W2 if rd.random()<.22 else W1).append(((-T_+(i+.5)*2*T_/6,22.95,2.2+f*fh),(.80,0,0),(0,0,1.15)))
    k=(F-1)*6+3; tgt=(-T_+3.5*2*T_/6,22.90,2.2+(F-1)*fh); quads(W1,mat('#6f8fb4')); quads(W2,mat('#a9c4dc')); quads([(tgt,(.84,0,0),(0,0,1.2))],mat('#ffdc98',1.15,1,False))
    q=V(tgt); loft([[(q.x+x,22.86,q.z-1.15+z) for x,z in ((-.36,0),(.36,0),(.38,.95),(.15,1.12),(-.15,1.12),(-.38,.95))],[(q.x+x,22.82,q.z-1.15+z) for x,z in ((-.36,0),(.36,0),(.38,.95),(.15,1.12),(-.15,1.12),(-.38,.95))]],mat('#3a4260',0,1,False),None); disc(None,(q.x,22.80,q.z+.18),(0,-1,0),.17,mat('#3a4260',0,1,False),12)
    for i,(x,y,w,h,c) in enumerate(((-24,44,14,38,'#b9c0d0'),(23,48,15,50,'#a4aec4'),(-42,70,18,60,'#aab4ca'),(44,80,20,44,'#b4bccd'),(-20,95,16,72,'#b0bad0'),(24,100,18,66,'#bcc4d4'))): box((w,12,h),mat(c),None,(x,y,h/2)); quads([((x-w/2+(a+.5)*w/5,y-6.05,3+b_*4),(w/14,0,0),(0,0,1.2)) for a in range(5) for b_ in range(int(h/4)-1)],mat('#7f95b8'))
    [lib('fike').bare_tree(x,17,5,i) for i,x in enumerate((-6,6.4))]; u=lambda t:ease((t-.02)/2.35); return lambda t:aim(s.camera,V((-2.8+3.6*u(t),1.0+6*u(t),2.6+(q.z-2.2)*u(t))),V((.6+.7*u(t),23,6.8+(q.z-6.6)*u(t))),30,.0)
def valley(look=VEGAS):
    s=reset(look); terrain(5200,40,3,120,('#b98a76','#c49680','#ab7d6c'),(0,1500,-4),3); ridge(1500,230,'#8a6a92',4,4600,380,0,-10); ridge(1050,120,'#a87a90',7,3800,260,0,-10); return s
def s24():   # a city in the desert at dusk
    s=valley(); rd=random.Random(5); W1,W2=[],[]
    for i in range(34):
        x=(i-17)*23+rd.uniform(-8,8); c=math.exp(-((x-20)/170)**2); h=14+92*c*rd.uniform(.35,1); w=rd.uniform(15,30); y=560+rd.uniform(-60,60); box((w,18,h),mat(rd.choice(('#7d6a98','#8c76a0','#6f6290','#987f9e'))),None,(x,y,h/2))
        for a in range(int(w/4)):
            for b in range(int(h/6)):
                if rd.random()<.62: (W1 if rd.random()<.7 else W2).append(((x-w/2+2+a*4,y-9.2,4+b*6),(1.0,0,0),(0,0,1.4)))
    quads(W1,mat('#ffd890',1.25,1,False)); quads(W2,mat('#ff9fb4',1.15,1,False)); quads([((rd.uniform(-420,420),rd.uniform(120,540),.8),(rd.uniform(1,2.6),0,0),(0,0,.8)) for _ in range(420)],mat('#ffcf8a',1.2,1,False)); [palm((x,y,-2),9+i%3,i) for i,(x,y) in enumerate(((-13,58),(15,64),(-20,80),(22,90)))]
    return lambda t:aim(s.camera,V((-14+7*t,-20+10*t,34)),V((10,560,40)),36,.0)
def vet(i,loc,rot=0,h=1.72,cane=False):   # older people seen from behind: shapes, nobody's likeness
    J=fig(('#3f4668','#5a4a66','#44566a','#6a4f5c')[i%4],('#3a3d50','#4a4452')[i%2],SKV,('#c9c4bc','#a8a29c','#d9d5cc')[i%3],loc=loc,rot=rot,h=h); hd=J['head']; C=mat('#5b3a8c'); loft([ring_z(.055,.158,.168,10),ring_z(.12,.150,.160,10),ring_z(.168,.07,.08,10)],C,None,hd); box((.17,.11,.014),C,hd,(0,.18,.066),(-.12,0,0)); pose(J,armL=.05,armR=.06,foreL=.18,foreR=.18)
    if cane: tube((0,.0,-.27),(0,.04,-.98),.014,.012,mat('#5a4030'),J['foreR'],5); pose(J,armR=.22,foreR=.10)
    return J
def s24b():   # shoulder to shoulder
    s=reset({**VEGAS,'sun':(-.60,-.45,.35),'sunp':2.4,'fogd':700}); terrain(900,30,.8,60,('#b98a76','#c49680','#ab7d6c'),(0,300,-.7),3); ridge(620,110,'#8a6a92',4,2400,200,0,-10); box((40,16,.1),mat('#c9b0a4'),None,(0,4,-.05)); [vet(i,(-1.75+i*.70,6.6+.25*abs(i-2.5),0),.10*(2.5-i),(1.68,1.80,1.74,1.62,1.78,1.70)[i],i in(1,4)) for i in range(6)]; tube((1.05,10.5,0),(1.05,10.5,6.2),.05,.035,mat('#efece4'),None,6); flag_us(None,(1.05,10.5,4.5),2.5,1.45); [palm((x,y,0),7,i) for i,(x,y) in enumerate(((-7,22),(8,26)))]
    return lambda t:aim(s.camera,V((-.9+.35*t,1.2+.2*t,1.75)),V((.05,8,1.62)),31,.0)
def heart(par,loc,k,m,y=0): n=24; return obj('heart',[(loc[0]+k*.92*16*math.sin(a)**3/17,loc[1]+y,loc[2]+k*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))/16) for a in [2*pi*i/n for i in range(n)]],[tuple(range(n))],m,None,par)
def sign(loc,rot=0,k=1):   # a plain road sign of our own drawing
    e=empty('sign',None,loc,(0,0,rot)); e.scale=(k,)*3; P,W,G=mat('#5a3590'),mat('#f4efe6'),mat('#8f8a86'); [box((.10,.08,2.9),G,e,(sx*.95,.08,1.45)) for sx in (-1,1)]; box((3.0,.05,1.30),W,e,(0,0,2.45)); box((2.90,.05,1.20),P,e,(0,-.012,2.45)); heart(e,(-1.03,-.045,2.45),.30,mat('#e6b550')); heart(e,(-1.03,-.052,2.45),.24,mat('#7a4fc0')); L=mat('#fbf7ee'); letters('PURPLE HEART',.46,L,e,(.34,-.05,2.70)); letters('COUNTY',.46,L,e,(.34,-.05,2.20)); return e
def desert(look=DESERT,seed=3,road=True):
    s=reset(look); terrain(1600,60,1.2,70,('#cf9f78','#d9ab84','#c2916c'),(0,560,-1.0),seed); ridge(900,150,'#a87a72',5,3200,260,0,-10); ridge(620,60,'#bd8c7c',8,2600,170,0,-8); rd=random.Random(seed); B=Batch()
    if road: quads([((3.8,250,.04),(2.6,0,0),(0,260,0))],mat('#8f8480')); quads([((3.8,4+i*9,.055),(.07,0,0),(0,1.6,0)) for i in range(40)],mat('#f0d27a'))
    for i in range(90):
        x,y=rd.uniform(-34,34),rd.uniform(4,110)
        if road and 0.6<x<7 or abs(x)<2.4 and y<14: continue
        [B.blob((x+rd.uniform(-.3,.3),y+rd.uniform(-.3,.3),.18),rd.uniform(.18,.42),rd.choice(('#8f9468','#a3a474','#7d8560')),rd) for _ in range(3)]
    B.done(); return s
def s25():   # two of them put it up
    s=desert(); sign((-.35,8.4,0),.0); J=vet(1,(-1.65,7.65,0),-.10,1.78); K=vet(2,(1.05,7.65,0),.20,1.70); 
    for i,X in enumerate((J,K)): sd='R' if i==0 else 'L'; sg=1 if i==0 else -1; on(X['arm'+sd],lambda t,X=X,sd=sd,sg=sg,i=i:reach(X,sd,(sg*(.22+.015*math.sin(t*7+i)),.42,.86+.02*math.sin(t*7+i)),(sg,-.2,-.5))); still_(X['fore'+sd]); pose(X,head=.22)
    return lambda t:aim(s.camera,V((-1.25+.30*t,1.7+.1*t,1.45)),V((-.10,8.4,1.75)),31,.0)
def s26():   # the bunker's frame a last time
    s,_=hillside({**EVE,'sun':(-.65,-.25,.36),'sunp':2.6},ruin=True); smokes([(-.5,11.2,8,.42)],7,('#7a6470','#8c7480','#6a5866')); return lambda t:pcam(s,t,.10)
def s27():   # nothing over him but sky
    s=desert({**DESERT,'fogd':1300},road=True); sign((-3.4,17,0),.25,.95); J=vet(0,(.05,8.2,0),.05,1.78); A=lib('anderson-james'); [A.bird(lambda t,i=i:(-9+2.4*t+i*1.5,46+i*3,17+.5*i+.4*t),i,.7) for i in range(3)]; [cloud(34,i,None,(-190+i*120,760,170+36*(i%2)),mat('#ffeedd'),5,.30) for i in range(4)]; [setattr(o,'visible_shadow',False) for o in bpy.data.objects if o.type=='MESH' and o.location.y>700]; on(J['head'],lambda t:setattr(J['head'],'rotation_euler',(.10*ease(t/2.5),0,.10*math.sin(t*.6))))
    return lambda t:aim(s.camera,V((-.45-.05*t,3.9-1.5*ease(t/3.9)-.35*t,1.45+1.0*ease(t/3.9))),V((.05,9.2,1.35+.55*ease(t/3.9))),31,.0)
COUNT_SHOTS=()
LABELS=[(0,3.0,['TRUE STORY'],285),(6.45,7.9,['CPL. VINCENT PALMIERI JR.','1ST BATTALION, 9TH MARINES'],1465),(8.05,10.2,['KOREA'],285),(10.4,12.4,['JANUARY 1966'],285),(18.0,21.2,['MARCH 1967','QUANG TRI PROVINCE, VIETNAM'],285),(28.95,33.3,['JULY 1967','CON THIEN, VIETNAM'],285),(62.9,66.2,['LAS VEGAS, NEVADA','MILITARY ORDER OF THE PURPLE HEART'],285),(71.5,75.0,['CPL. VINCENT PALMIERI JR.','UNITED STATES MARINE CORPS'],1465)]
SOURCE=(71.5,'SOURCE: NATIONAL PURPLE HEART HONOR MISSION')
HITS=[(HIT1,2),(HIT2,3)]
FLASHES=[(HIT1,.08),(HIT2,.10)]
INSERTS=[(34.75,37.7,'number',dict(to=700,label='SHELLS IN ONE DAY',prefix=''))]
def _lean(f):   # same picture, less render time
    def g(): c=f(); lean(); return c
    return g
for _n in T: globals()[_n]=_lean(globals()[_n])
