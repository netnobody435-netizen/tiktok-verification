"""Tyson Walsh: one man at one gate, looked at three times."""
import random
from lp import *
SLUG='walsh'; FPS=30; END=75.0; PCT=67; REAL=True
VOICE='am_michael'; SPEED=1.19
SAY={'2013':'twenty thirteen','Bagram':'Bah-grahm'}
L=[
("s01","He went out for a run. No weapon. Nobody with him.",0.4),
("s02","Now he's fighting a stranger, and there's a vest under the man's clothes.",0.6),
("s03","It started with a pair of shoes.",0.45),
("s04","December 2013. Bagram Airfield, Afghanistan.",0.35),
("s05","Captain Tyson Walsh is running inside the walls, before sunrise.",0.4),
("s06","Three years earlier, on foot patrol, a bomb wounded him.",0.6),
("s08","At the gate to his unit's trucks stands a man, dressed like a contractor.",0.35),
("s09","Walsh runs past.",0.5),
("s10","The man looks down. And he's wearing running shoes.",0.35),
("s11","Walsh has never seen that on a contractor here.",0.35),
("s12","The Army trained him to notice what doesn't fit.",0.4),
("s13","And there's been looting on base. So, a thief?",0.55),
("s14","He turns around.",0.8),
("s15","Second look. In the man's hand: the chain, and the lock, from the gate.",0.5),
("s16","Walsh charges.",0.8),
("s17","The man fights back, hard. Walsh feels the vest. He sees blasting caps.",0.45),
("s18","This is no thief. He believes it's a suicide bomber.",0.4),
("s19","Hand to hand, he kills him before anything can go off.",0.45),
("s20","Then a second man comes out of the dark, and wounds him badly.",1.6),
("s22","What he ran into was a plan to attack the whole base.",0.45),
("s23","Walsh receives his second Purple Heart.",0.4),
("s24","Later, he teaches mathematics at West Point.",0.6),
("s25","One wrong pair of shoes.",0.5),
("s26","Anyone could have run past. He turned around.",1.4),
]
T={'s01':(0,3.0),'s02':(3.0,5.1),'s02b':(5.1,7.2),'s03':(7.2,9.15),'s04':(9.15,12.85),'s05':(12.85,14.9),'s05b':(14.9,16.95),'s06':(16.95,18.95),'s06b':(18.95,20.6),'s08':(20.6,22.7),'s08b':(22.7,24.6),'s09':(24.6,26.1),'s10':(26.1,27.45),'s10b':(27.45,29.1),
   's11':(29.1,31.75),'s12':(31.75,34.5),'s13':(34.5,35.95),'s13b':(35.95,37.35),'s14':(37.35,39.1),'s15':(39.1,40.75),'s15b':(40.75,43.0),'s16':(43.0,44.9),'s17':(44.9,46.5),'s17b':(46.5,47.8),'s17c':(47.8,49.55),'s18':(49.55,51.3),'s18b':(51.3,52.95),
   's19':(52.95,56.4),'s20':(56.4,58.5),'s20b':(58.5,60.0),'s21':(60.0,61.2),'s22':(61.2,64.5),'s23':(64.5,66.8),'s24':(66.8,69.55),'s25':(69.55,71.35),'s26':(71.35,75.0)}
HIT1,HIT2,BLAST=44.37,59.78,20.1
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
def noshade(o): o.visible_shadow=False; return o
def soft(*a,**k):
    if 'cols' in k: k['cols']=(tuple(k['cols'])*4)[:4]
    lib('kaczmarek').soft(*a,**k)
def join(J,fn): lib('leavey').pjoin(J,fn)
def motes(n,b,seed=1,r=(.002,.006),drift=(.03,.01,.02),cols=('#ffe0b0','#ffd694')): lib('leavey').dust(n,b,seed,r,cols,drift)
# ---------------------------------------------------------------- looks: night under yellow lamps; first light; Afghan day; classroom
NIGHT=dict(sun=(-.45,.55,.60),sunc='#9db4ee',sunp=1.15,amb_up='#6272a4',amb_dn='#444c72',fog='#2b3a66',fogd=95,sky_top='#0c1734',sky_hor='#3a4c82',sky_bot='#2b3a66',ao=.4,beams=.45,mist=6)
CLOSE={**NIGHT,'amb_up':'#77809e','amb_dn':'#595a70','fogd':40}
FIRST=dict(sun=(-.62,.60,.16),sunc='#ffb98a',sunp=1.5,amb_up='#8f9cc8',amb_dn='#6a6688',fog='#8e88ae',fogd=130,sky_top='#33508e',sky_hor='#f2b890',sky_bot='#9a8cae',ao=.4,beams=.3)
DAY=dict(sun=(-.55,-.42,.56),sunc='#ffecc6',sunp=3.2,amb_up='#a4b8dc',amb_dn='#a08a68',fog='#ecd9b6',fogd=420,sky_top='#3f86cc',sky_hor='#f6e8cc',sky_bot='#e2cfa8',ao=.8,beams=.12)
ROOM=dict(sun=(.55,-.35,.62),sunc='#fff0d0',sunp=2.5,amb_up='#a8aebc',amb_dn='#8f8a84',fog='#d8d4c8',fogd=70,sky_top='#a8c4dc',sky_hor='#eef0e4',sky_bot='#c9c4b4',ao=.4,beams=.3,mist=20,plain=True)
LAMP='#ffb765'; ACU=('#9aa08f','#858c7c','#b0b3a2')
PT,PT2,SK,HR='#9aa0a6','#272a32','#dba07a','#4a3222'          # his running clothes, skin and hair are invented
JK,PN,DK='#6b6455','#857a62','#4a3b33'                        # the man at the gate: work clothes, face always in shadow
GRAV=('#8d8577','#7f776a','#9b9385')
# ---------------------------------------------------------------- shoes, the runner, the man
def sneaker(par=None,loc=(0,0,0),rot=(0,0,0),k=1.0,a='#3f8fd0',b='#f4f1e8',c='#ff7a2e'):   # toes to +Y, sole on z=0
    e=empty('sneak',par,loc,rot); e.scale=(k,)*3; A,B,C,K=mat(a),mat(b),mat(c),mat('#2a2c34'); R=lambda y,w,z0,z1:[(-w,y,z0),(w,y,z0),(w*1.03,y,z1),(-w*1.03,y,z1)]
    loft([R(-.135,.030,.012,.034),R(-.10,.040,.0,.036),R(0,.037,.0,.030),R(.08,.047,.0,.028),R(.135,.036,.010,.030),R(.155,.018,.018,.030)],B,None,e,'sole')
    up=lambda y,w,zt,t:[(-w,y,.028),(w,y,.028),(w*.96,y,.028+(zt-.028)*.55),(w*t,y,zt),(-w*t,y,zt),(-w*.96,y,.028+(zt-.028)*.55)]
    loft([up(-.128,.028,.094,.7),up(-.10,.037,.100,.72),up(-.045,.037,.092,.78),up(.0,.036,.088,.62),up(.05,.040,.070,.6),up(.10,.040,.052,.6),up(.145,.022,.040,.5)],[A,B],lambda p:1 if p.center.y>.095 and p.normal.z>.1 else 0,e,'upper')
    for sx in (1,-1): quads([((sx*.0400,-.01+.028*i,.052+.002*i),(0,.008,.0),(0,.012,.017)) for i in range(3)],C,e); box((.006,.045,.030),C,e,(sx*.036,-.105,.060))
    [box((.046,.007,.006),B,e,(0,.012+.019*i,.086-.0075*i),(-.35,0,.18*(-1)**i)) for i in range(4)]; [tube((0,.008,.09),(sx*.030,.022,.083),.004,.003,B,e,4) for sx in (1,-1)]; tube((0,-.055,.075),(0,-.06,.115),.034,.036,K,e,8); return e
def reshoe(J,**k):
    for s in 'LR':
        [bpy.data.objects.remove(o) for o in list(J['shin'+s].children) if o.name.startswith('box')]; sneaker(J['shin'+s],(0,.03,-.495),(0,0,0),1.08,**k)
def runner(loc=(0,0,0),rot=0):
    J=fig(PT,PT2,SK,HR,None,PT,loc=loc,rot=rot,h=1.80); reshoe(J,a='#5a606c',b='#d8d8d4',c='#aab0b8'); loft([ring_z(.02,.207,.156),ring_z(.085,.209,.158)],mat('#d9f24c',.72),None,J['body'],'belt'); return J
def runp(J,ph,k=1,head=(0,0,0)):   # k: 1 running, 0 standing
    s,c=math.sin(ph),math.cos(ph); w=k; pose(J,body=(-.20*w-.02,0,.06*s*w),legL=(.85*s+.15)*w,legR=(-.85*s+.15)*w,shinL=-.05-(.30+.75*max(0,c))*w,shinR=-.05-(.30+.75*max(0,-c))*w,armL=-.75*s*w+.06,armR=.75*s*w+.06,foreL=.22+1.23*w,foreR=.22+1.23*w,head=head); J['body'].location=(0,0,.95+.035*abs(c)*w)
def stranger(loc=(0,0,0),rot=pi,h=1.72):
    J=fig(JK,PN,DK,'#1d1a1c',None,JK,loc=loc,rot=rot,h=h); b=J['body']; loft([ring_z(-.20,.222,.172),ring_z(.10,.232,.172),ring_z(.42,.235,.150)],mat(JK),None,b,'coat'); loft([ring_z(.46,.140,.125),ring_z(.58,.128,.120),ring_z(.64,.105,.112)],mat('#544c42'),None,b,'scarf')
    cap(J['head'],.95); box((.07,.012,.10),mat('#dfe3e6'),b,(.07,.188,.10)); tube((.07,.185,.15),(.03,.12,.46),.006,.006,mat('#2f6fb0'),b,4); reshoe(J); return J
def cap(hd,k=1,z=.055,col='#3c3a3e'):
    r=lambda zz,w,d:[(x*k,y*k-.01,z+zz*k) for x,y,_ in ring_z(0,w,d,10)]; loft([r(-.01,.150,.165),r(.06,.146,.160),r(.11,.095,.11),r(.125,.03,.03)],mat(col),None,hd,'cap'); box((.19*k,.15*k,.014),mat(col),hd,(0,.205*k,z-.012),(-.32,0,0))
def to(J,side,p,bend=None):   # hand to a point in the world
    bpy.context.view_layer.update(); h=J['body'].matrix_world.inverted()@V(p); S=V((.27 if side=='R' else -.27,0,.43)); d=h-S; h=S+d*min(1,.585/max(d.length,.01)); reach(J,side,h,bend or ((.8 if side=='R' else -.8),-.3,-.5))
# ---------------------------------------------------------------- the chain and the lock
def links(par,pts,m,r=.0062,L=.034,w=.011):   # links along a line of points
    d=0; out_=[]
    for i in range(len(pts)-1): out_.append((V(pts[i]),V(pts[i+1])))
    for i,(a,b) in enumerate(out_):
        u=(b-a).normalized(); s_=u.cross(V((0,1,0)) if abs(u.y)<.9 else V((1,0,0))).normalized(); s_=s_ if i%2 else u.cross(s_); c=(a+b)/2; h=(b-a).length*.5+r*1.3; q=[c+u*h*math.cos(t)+s_*w*math.sin(t) for t in [2*pi*j/8 for j in range(8)]]
        for j in range(8): tube(tuple(q[j]),tuple(q[(j+1)%8]),r,r,m,par,5)
def padlock(par,loc=(0,0,0),rot=(0,0,0),k=1.0,open_=True):
    e=empty('lock',par,loc,rot); e.scale=(k,)*3; B,S=mat('#c9993f'),mat('#c4ccd4'); box((.056,.026,.048),B,e,(0,0,-.024)); box((.050,.030,.006),mat('#a87c30'),e,(0,0,-.006)); z=.018 if open_ else 0; P=[(-.018,0,-.006+z*.0),(-.018,0,.026+z),(-.010,0,.040+z),(.010,0,.040+z),(.018,0,.026+z),(.018,0,(.014+z) if open_ else -.006)]; [tube(a,b,.0052,.0052,S,e,6) for a,b in zip(P,P[1:])]; disc(e,(0,-.0135,-.028),(0,-1,0),.007,mat('#3a2c18'),8); return e
def dangle(par,n=9,m2=True,k=1.0):   # two ends of chain hanging from a fist, the lock on one of them
    e=empty('dangle',par); M=mat('#b4bcc6'); p=.030*k; links(e,[(-.016+.002*i,0,-p*i) for i in range(n+1)],M); links(e,[(.020+.003*i,.006,-p*i) for i in range(n-2)],M); padlock(e,(-.016+.002*n,0,-p*n-.040),(0,0,.5),1.05); return e
# ---------------------------------------------------------------- the base at night
def gravel(seed=1,size=260,stones=900,y=(-6,26),x=(-14,14)):
    terrain(size,46,.05,6,GRAV,(0,20,-.03),seed); litter('stones',stones,x,y,None,seed,None,.45,('#8d8577','#a39b8c','#746c60'))
def mesh_(x0,x1,y,z0,z1,par=None,step=.17,r=.0075,col='#a8b0ba'):   # chain link panel
    h=z1-z0; Q=[]
    for i in range(-int(h/step)-1,int((x1-x0)/step)+1):
        for sg in (1,-1):
            a=x0+i*step; lo=max(x0,a); hi=min(x1,a+h)
            if hi-lo<.04: continue
            f=(lambda x:z0+x-a) if sg>0 else (lambda x:z1-(x-a)); p,q=V((lo,y,f(lo))),V((hi,y,f(hi))); d=(q-p)/2; Q.append(((p+q)/2,d,V((d.z,0,-d.x)).normalized()*r))
    o=quads(Q,mat(col),par); o.visible_shadow=False; return o
def pole(x,y,h=5.2,d=(0,-1),power=9,r=14,lit=True,beam=1.0,shadow=True):
    K=mat('#565c68'); tube((x,y,0),(x,y,h),.06,.045,K,None,7); tube((x,y,h-.05),(x+d[0]*.9,y+d[1]*.9,h+.1),.03,.03,K,None,5); box((.34,.34,.10),K,None,(x+d[0]*.95,y+d[1]*.95,h+.12)); noshade(box((.26,.26,.05),mat('#ffdf9c',2),None,(x+d[0]*.95,y+d[1]*.95,h+.045)))
    if lit: lamp((x+d[0]*.95,y+d[1]*.95,h-.06),LAMP,power,r,beam=beam,shadow=shadow)
GY=6.0
def gate(look=NIGHT,trucks=True,ajar=0,power=10,walls=False,stones=900,locked=False,stars=True):
    s=reset(look); gravel(2,stones=stones); box((80,4.0,.06),mat('#5d5f68'),None,(0,0,.0)); quads([((-36+4*i,0,.036),(1,0,0),(0,.05,0)) for i in range(19)],mat('#b8b6a8')); K=mat('#8f97a3')
    for a,b in ((-16,-2.05),(2.05,16)):
        mesh_(a,b,GY,.05,2.5); tube((a,GY,2.5),(b,GY,2.5),.028,.028,K,None,5); [tube((a+(b-a)*i/6,GY,0),(a+(b-a)*i/6,GY,2.95),.04,.04,K,None,6) for i in range(7)]; lib('palmieri').wirey(a,b,GY,2.72,.24,3,.5)
    J=[]
    for sx in (-1,1):
        g=empty('leaf',None,(sx*2.0,GY,0),(0,0,-sx*ajar)); J.append(g); x0,x1=sorted((0,-sx*1.96)); mesh_(x0,x1,0,.15,2.35,g); [tube((x,0,.12),(x,0,2.38),.030,.030,K,g,6) for x in (x0,x1)]; [tube((x0,0,z),(x1,0,z),.026,.026,K,g,5) for z in (.14,1.25,2.36)]
    if locked: C=empty('c',None,(0,GY-.05,1.22)); links(C,[(.055*math.cos(a),-.02-.03*math.sin(a),.045*math.sin(a)) for a in [2*pi*i/12 for i in range(13)]],mat('#b4bcc6'),.0062); padlock(C,(.0,-.06,-.085),(0,0,.2),1.1,False)
    sg=empty('sign',None,(-3.5,GY-.06,1.62)); box((1.5,.03,.72),mat('#e6e2d2'),sg); letters('MOTOR POOL',.24,mat('#2c3036'),sg,(0,-.02,.13)); letters('AUTHORIZED PERSONNEL ONLY',.105,mat('#a83a2c'),sg,(0,-.02,-.16))
    pole(2.75,GY+.25,5.0,(-.55,-.85),power,15)
    if trucks:
        for i,(x,y,r) in enumerate(((-5.6,13.5,.15),(.4,14.2,0),(6.2,13.6,-.12))): C=lib('stasney').cougar(gunner=False); C['root'].location=(x,y,0); C['root'].rotation_euler=(0,0,r+(pi if i!=1 else 0))
        [lib('pixler').hesco(x,24,7,0,2.2) for x in (-13,0)]
    if stars: lib('pixler').heavens(170,4,False,1.1)
    ridge(700,95,'#1f2c54',6,2600,200,0,-5); return s
def twalls(x,y0,n,face=1,seed=1):   # a row of concrete barriers along Y
    P=[merge([box((.30,1.46,3.5),mat(c+'@block'),None,(0,0,1.75),taper=1),box((.9,1.46,.35),mat(c+'@block'),None,(0,0,.17))]) for c in ('#9a978f','#8c8a84','#a5a198')]; rd=random.Random(seed); scatter(kit(*P),[(rd.randrange(3),(x+rd.uniform(-.03,.03),y0+1.5*i,0),(0,rd.uniform(-.008,.008),0),1) for i in range(n)],'twalls')
def lane_(look=NIGHT,lamps=3,y0=-8,n=46,huts=True,stars=True,power=9,sp=13,first=8):   # the perimeter road, along Y
    s=reset(look); gravel(5,320,900,(-4,50),(-9,12)); box((4.6,150,.06),mat('#5d5f68'),None,(0,60,0)); quads([((0,-10+4*i,.036),(.05,0,0),(0,1,0)) for i in range(36)],mat('#b8b6a8')); twalls(-4.1,y0,n); twalls(-4.1,y0+1.5*n,30)
    for i in range(7): pole(3.3,first+sp*i,5.2,(-1,0),power,15,i<lamps)
    if huts:
        for i in range(5): F=lib('fike'); F.hut(9.5,12+14*i,pi/2,6,11,'#a8946c','#7f868c')
    if stars: lib('pixler').heavens(170,4,False,1.1)
    ridge(800,110,'#1f2c54' if look['sunp']<1.3 else '#6a6a98',6,2600,200,0,-5); return s
# ---------------------------------------------------------------- the grapple
def down(J,loc,yaw=0): J['root'].rotation_euler=(pi/2,0,yaw); J['root'].location=loc
def grapple(c=(0,0,0),yaw=0,still_=99,seed=0,amp=1.0,g='R'):
    """Walsh kneels over the man on his back; they fight for one hand. The man's head lies at c + 0.85 m in direction -Y turned by yaw. still_ = time when it ends"""
    M=stranger(); W=runner(); R=Matrix.Rotation(yaw,3,'Z'); c=V(c); w=lambda x,y,z:c+R@V((x,y,z))
    def f(t):
        u=min(t,still_)+seed; k=1-ease((t-still_)/.5); n=lambda a:noise.noise(V((u*2.6,a,seed)))*amp
        down(M,w(.03*n(1),.92,.17),yaw+.10*n(2)*k); pose(M,head=(.25*k+.15*n(3)*k,0,.3*n(4)*k),body=(.10*n(5)*k,0,0),legL=(.35*k+.5*n(6)*k,0,0),legR=(.55*k+.6*n(7)*k,0,0),shinL=-.7*k+.4*n(8)*k,shinR=-.95*k+.5*n(9)*k)
        W['root'].location=w(.05*n(11),.16+.04*n(12),-.45); W['root'].rotation_euler=(0,0,yaw+pi+.16*n(13)); pose(W,body=(-.62*k-.30*(1-k)+.10*n(14),.06*n(15),0),head=(-.05+.1*n(16)-.25*(1-k),0,.1*n(17)),legL=(.10,.42,0),legR=(.10,-.42,0),shinL=(-1.62,0,0),shinR=(-1.62,0,0))
        fist=w(-.42+.10*n(21),-.62+.10*n(22),.42+.16*n(23)); to(M,g,fist*k+w(-.55,-.35,.10)*(1-k)); to(W,'R' if g=='R' else 'L',(fist+V((0,0,-.02)))*k+w(-.30,.0,.45)*(1-k)); col=w(.08+.04*n(24),-.38,.36); to(W,'L' if g=='R' else 'R',col*k+w(.28,.05,.45)*(1-k)); to(M,'L' if g=='R' else 'R',w(.36+.06*n(26),-.10+.06*n(27),.60+.1*n(25))*k+w(.5,-.3,.10)*(1-k))
    join(W,f); [on(M[n],lambda t:None) for n in ('root','body','head','armL','armR','foreL','foreR','legL','legR','shinL','shinR')]; return W,M
def kick(c,seed=1,n=5,a=.16): [soft((c[0]+.3*math.sin(i*2.1),c[1]+.3*math.cos(i*3),.05),-.5+.45*i,9,.9,.8,seed=seed*10+i,life=(.8,1.6),size=(.07,.28),a=a,cols=('#a89a84','#8d8070','#bfb29a','#7c7264')) for i in range(n)]
# ---------------------------------------------------------------- close: his face; the man's coat with the vest under it; hands
def wface(loc=(0,0,0),rot=0,k=1.0):
    F=lib('fike'); b,h=F.fikebust((PT,),False); b.location=loc; b.rotation_euler=(0,0,rot); b.scale=(k,)*3; o=box((.085,.014,.95),mat('#d9f24c',.72),b,(.02,.262,-.32),(.05,.72,0)); P=dict(lids=[box((.058,.020,.040),mat(SK),h,(x*.058,.161,.194),(0,0,-x*.25)) for x in (-1,1)]); [setattr(q,'hide_render',True) for q in P['lids']]; [tube((sx*.153,.03,.10),(sx*.110,.128,.045),.010,.010,mat('#c98d68'),h,5) for sx in (1,-1)]; return b,h,P
def breath(src,t0,d=(0,1,0),n=1,rate=.62,seed=3): [soft(src,t0+rate*i,7,.16,.10,seed=seed+i,life=(.45,.8),size=(.018,.06),a=.13,cols=('#cfd6e8','#b8c2dc','#dfe4f0','#c4cce0')) for i in range(n)]
def chest(open_,loc=(0,0,0),rot=(0,0,0)):
    """the man's chest, face out of the picture. Front +Y, up +Z. open_(t) 0..1 pulls one side of the coat away from the vest"""
    e=empty('chest',None,loc,rot); O,O2,K,T=mat('#5d6347'),mat('#6f7552'),mat('#2a2b26'),mat('#b9b09a'); loft([ring_z(-.75,.33,.20),ring_z(-.3,.35,.215),ring_z(.02,.37,.20),ring_z(.13,.32,.17),ring_z(.20,.13,.12)],mat('#8a8472'),None,e,'shirt'); loft([ring_z(-.55,.352,.222),ring_z(-.25,.364,.230),ring_z(.02,.366,.212)],O,None,e,'vest')
    for i,x in enumerate((-.235,-.12,-.005,.11,.225)): box((.098,.065,.25),O2,e,(x,.245-abs(x)*.16,-.28),(0,0,-x*.9)); box((.100,.020,.05),O,e,(x,.283-abs(x)*.16,-.17),(0,0,-x*.9)); box((.012,.012,.10),K,e,(x,.285-abs(x)*.16,-.30),(0,0,-x*.9))
    pts=[(-.27,.235,-.13),(-.14,.285,-.10),(.0,.292,-.125),(.13,.285,-.095),(.26,.235,-.13)]; [tube(a,b,.007,.007,mat(c),e,5) for a,b,c in zip(pts,pts[1:],('#b8402e','#c9b23c','#b8402e','#c9b23c'))]; box((.5,.030,.045),K,e,(0,.235,-.44))
    def side(sx,f):
        g=empty('coat',e,(sx*.37,.02,0)); n=6; vs=[];fs=[]
        for j,z in enumerate((-.80,-.5,-.2,.04,.16)):
            for i in range(n): a=i/(n-1); x=-sx*(.39*a); y=.30*math.sin(min(1,a*1.25)*pi/2)*(1 if z<.1 else .8)+.012; vs.append((x,y,z-(.02*a if z>.1 else 0)))
        for j in range(4):
            for i in range(n-1): q=(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i); fs.append(q if sx<0 else q[::-1])
        m1,m2=mat(JK+'@cloth'),mat('#5c5648@cloth'); o=obj('panel',vs,fs,[m1,m2],lambda p:1 if (p.index%3)==0 else 0,g); box((.05,.022,.92),m2,g,(-sx*.37,.318,-.33)); [ico(.011,mat('#2c2a28'),g,(-sx*.37,.333,z),1) for z in (-.62,-.45,-.28,-.11)]; on(g,lambda t:setattr(g,'rotation_euler',(0,0,sx*f(t)))); return g
    return e,side(1,lambda t:-1.15*open_(t)),side(-1,lambda t:-.14*open_(t))
def cloth_(g): return g
def caps_hand(par=None,loc=(0,0,0),rot=(0,0,0),k=1.0,curl=.62):   # his fist with the two blasting caps and their wires
    H=lib('leavey'); e,fs=H.hand(par,loc,rot,DK,JK,k); H.grip(fs,curl); S,W1,W2=mat('#d3dae2'),mat('#d8432f'),mat('#e8c23a')
    for i,(x,a) in enumerate(((-.020,.10),(.018,-.06))):
        c=empty('cap_',e,(x,.050,-.034),(0,0,a)); tube((0,-.01,0),(0,.085,0),.0075,.0075,S,c,8); tube((0,.085,0),(0,.088,0),.0060,.0050,S,c,8); [tube((0,.018+.01*j,0),(0,.021+.01*j,0),.0084,.0084,S,c,8) for j in (0,)]
        for w,(m,dx) in enumerate(((W1,-.0035),(W2,.0035))):
            p=[V((dx,-.008,0)),V((dx*3,-.05,-.012)),V((dx*6+.01*w,-.11,-.034)),V((dx*9-.02,-.19,-.026+.02*w)),V((dx*12+.03,-.30,-.05)),V((dx*10-.01,-.44,-.045))]; [tube(tuple(a_),tuple(b_),.0026,.0026,m,c,4) for a_,b_ in zip(p,p[1:])]
    return e,fs
# ================================================================ the shots
def s01():   # from behind: one man, one road, pools of light
    s=lane_(first=5.5,sp=12); J=runner(); v=3.3; on(J['root'],lambda t:setattr(J['root'],'location',(.1,3.6+v*t,.03))); join(J,lambda t:(setattr(J['root'],'location',(.1,3.6+v*t,.03)),runp(J,8.4*t))); return lambda t:aim(s.camera,V((-.95+.10*t,-.35+(v-.15)*t,1.05+.1*t))+shake(t,.02,6),V((.35,8+v*t,1.18)),27,.01)
def s02():   # the same man, on the ground
    s=gate({**CLOSE,'fogd':60},True,.12); grapple((.1,3.4,0),pi/2+.35,seed=3); kick((.1,3.4),2); return lambda t:aim(s.camera,V((-1.7+.28*t,-.55+.12*t,.62))+shake(t,.05,7),V((.0,3.5,.60)),28,.03)
def closefight(s): 
    gravel(3,40,500,(-2,3),(-2,2)); lamp((.9,-1.1,1.5),LAMP,3.0,3.6,beam=.2,shadow=False)
def coat_shot(t0,d,cam):
    s=reset({**CLOSE,'fogd':12,'beams':.2}); closefight(s); o=lambda t:ease((t-t0)/d)+.03*math.sin(t*14)*(t>t0); e,R,Lf=chest(o,(0,0,.24),(-pi/2+.0,0,0)); e.rotation_euler=(pi/2,0,pi)
    on(e,lambda t:(setattr(e,'location',V((0,0,.24))+shake(t,.018,7)),setattr(e,'rotation_euler',(pi/2+.05*math.sin(t*6),.08*math.sin(t*5),pi)))); H=lib('leavey'); h,fs=H.hand(R,(-.37,.40,-.12),(0,0,0),SK,PT,1.12); H.grip(fs,.78); h.rotation_euler=(-.55,.25,-1.15); h.location=(-.325,.395,-.13)
    return s,e
def s02b():   # cloth, a hand, and something under it
    s,e=coat_shot(.55,.9,None); return lambda t:aim(s.camera,V((-.62+.10*t,.72-.10*t,1.12-.10*t)),V((-.02,.20,.42)),33,.10)
def shoes_(look=CLOSE,**k):
    s=gate({**look,'fogd':60},True,.05,9,stones=1500,**k); M=stranger((0,5.05,0),pi+.15); pose(M,legL=.05,legR=-.06,armL=.05,armR=.05,foreL=.25,foreR=.3); return s,M
def s03():   # the shoes
    s,M=shoes_(); lamp((-.9,3.6,1.1),'#ffd09a',2.2,3.2,beam=0,shadow=False); return lambda t:aim(s.camera,V((-.62+.10*t,3.62+.14*t,.26)),V((-.02,5.0,.20)),34,.0)
def bagram(look,seed=4,marks=None,glow=True):
    s=reset(look); rd=random.Random(seed); terrain(5200,60,8,500,('#7d7668','#8a8272','#716a5e'),(0,1500,-8.4),3); box((1500,1500,.5),mat('#857d6e'),None,(0,420,-.25)); A,P,W=mat('#55585f'),mat('#767a80'),mat('#dcdcd2'); box((46,1300,.1),A,None,(92,430,.06)); quads([((92,-190+44*i,.14),(.5,0,0),(0,13,0)) for i in range(29)],W); box((74,430,.1),P,None,(30,250,.05)); box((30,1300,.1),A,None,(-16,430,.05))
    F=lib('fike')
    for i,y in enumerate((120,185,250,320)): a=F.c17(); a.location=(32,y,4.6); a.rotation_euler=(0,0,pi/2+.03*i)
    hut=[merge([box((6,11,2.6),mat(c),None,(0,0,1.3)),obj('rf',[(-3.4,-5.9,2.6),(3.4,-5.9,2.6),(3.4,5.9,2.6),(-3.4,5.9,2.6),(0,-5.9,4.1),(0,5.9,4.1)],[(0,4,5,3),(4,1,2,5),(0,1,4),(3,5,2)],mat(r))]) for c,r in (('#a8946c','#8a9096'),('#b5a37c','#7c8288'),('#8f9a8c','#a09a88'))]; Q=[]
    for i in range(17):
        for j in range(38):
            if rd.random()<.90 and not(7<=i<=8): Q.append((rd.randrange(3),(-46-9.4*i,10+14.5*j+rd.uniform(-1,1),0),(0,0,rd.choice((0,pi))),1))
    scatter(kit(*hut),Q,'huts')
    for i,y in enumerate((70,140,390,455,520)): loft([[(4+(-22 if False else 0)+22*math.cos(a)-4,y+d,18*math.sin(a)) for a in [pi*k/8 for k in range(9)]] for d in (-24,24)],[mat('#9aa0a0'),mat('#868c90')],lambda p:p.index%2,None,'hangar',(58 if i<0 else -2,0,0)) if i>1 else None
    for i in range(5): box((18,.6,3.6),mat('#9a978f'),None,(0,0,-9))
    twq=[(0,(-206,-60+6*i,0),(0,0,0),1) for i in range(110)]+[(0,(140,-60+6*i,0),(0,0,0),1) for i in range(110)]; scatter(kit(box((.8,6,4.2),mat('#a5a198'),None,(0,0,2.1))),twq,'wall')
    for x in (-206,140): [(box((4,4,9),mat('#8f8a7c'),None,(x,y,4.5)),box((5.4,5.4,.6),mat('#6b6a66'),None,(x,y,11.6))) for y in (40,200,360)]
    if glow:
        O,Wt,B=mat('#ffc676',2,1,False),mat('#fff2d4',2,1,False),mat('#7fb0ff',1.6,1,False); D=[]
        for i in range(150): D.append(((-36-rd.uniform(0,168),rd.uniform(0,560),5.5),(.85,0,0),(0,0,.85)))
        noshade(quads(D,O)); noshade(quads([((sx*26+92,-180+30*i,1.0),(.8,0,0),(0,0,.8)) for sx in (1,-1) for i in range(42)],B)); noshade(quads([((66,60+52*i,15),(1.5,0,0),(0,0,1.1)) for i in range(8)]+[((-8,40+52*i,15),(1.5,0,0),(0,0,1.1)) for i in range(9)],Wt)); [tube((x,y,0),(x,y,15),.25,.2,mat('#6b707a'),None,5) for x in (66,-8) for y in range(60,420,52)]
        C=mat('#c9964e',.55,.10,False); [noshade(disc(None,(a,b,.25),(0,0,1),13,C,14)) for a,b in [(d[0][0],d[0][1]) for d in D[::2]]]
    R='#2f3f70' if look['sunp']<1.3 else '#7f7fae'; W_='#8fa2d4' if look['sunp']<1.3 else '#f0d2c4'
    for yy,h,sd,c in ((2300,420,3,R),(3000,760,8,R)): ridge(yy,h,c,sd,7600,600,0,-30)
    o=obj('snow',*peaks(W_),mat(W_)); return s
def peaks(c):   # a jagged white line on top of the far range
    rd=random.Random(5); vs=[];fs=[]
    for i in range(17):
        x=-3600+450*i+rd.uniform(-120,120); h=rd.uniform(560,980); w=rd.uniform(300,460); y=3250; k=len(vs); vs+=[(x-w,y,h-330),(x-w*.35,y-120,h-250),(x,y-60,h-360),(x+w*.4,y-120,h-230),(x+w,y,h-330),(x,y,h)]; fs+=[(k,k+1,k+5),(k+1,k+2,k+5),(k+2,k+3,k+5),(k+3,k+4,k+5)]
    return vs,fs
def s04():   # down over the biggest base in the country
    s=bagram({**NIGHT,'fogd':1500,'ao':3,'beams':0,'amb_up':'#5a6ba4','amb_dn':'#414a74'}); lib('pixler').heavens(260,4,False,1.0); k=lambda t:ease(t/3.9); return lambda t:aim(s.camera,V((-38+14*k(t),-95+26*k(t),92-34*k(t))),V((0,230+40*k(t),-6+4*k(t))),30,.03-.03*k(t))
def s05():   # beside him
    s=lane_(first=3,sp=11); J=runner(); v=3.5; join(J,lambda t:(setattr(J['root'],'location',(.2,1+v*t,.03)),runp(J,8.6*t+1))); return lambda t:aim(s.camera,V((3.1-.15*t,2.0+v*t-.5*t,1.15))+shake(t,.025,6),V((0,1.35+v*t,1.18)),30,-.01)
def s05b():   # his face, the lamps passing over it
    s=lane_({**NIGHT,'amb_up':'#727ca6','amb_dn':'#525880'},0); lamp((-.2,0,2.4),LAMP,5,4.2,on=lambda t:.35+.65*max(0,math.sin(t*3.0+.5)),beam=0,shadow=False); b,h,P=wface((0,.0,.72),0); v=3.4; lmp=None
    b.rotation_euler=(-.10,0,0); on(b,lambda t:(setattr(b,'location',(.0,0,.72+.035*abs(math.sin(t*8.4)))),setattr(b,'rotation_euler',(-.10,.03*math.sin(t*8.4),.05*math.sin(t*8.4))))); on(h,lambda t:setattr(h,'rotation_euler',(.06,0,.06*math.sin(t*2)))); breath((.0,.30,1.14),.15,n=4,rate=.5)
    for o in [o for o in bpy.data.objects if o.parent is None and o.name.split('.')[0] in('twalls','box','tube','quads','stones','hut','field')]: 
        l0=o.location.copy(); on(o,lambda t,o=o,l0=l0:setattr(o,'location',(l0.x,l0.y-v*t,l0.z)))
    return lambda t:aim(s.camera,V((.62-.10*t,1.62,1.16))+shake(t,.012,6),V((.03,0,1.13)),33,.02)
def patrol(look=DAY):
    s=reset(look); H=lib('leavey'); H.ground(('#cdb384','#bfa373','#d9c296'),700,40,.35); rd=random.Random(4); W2=mat('#b99c6e@earth')
    quads([((0,20,.03),(1.5,0,0),(0,60,0))],mat('#d8c198')); [H.house(x,y,w,d,h,i) for i,(x,y,w,d,h) in enumerate(((-13,34,9,8,3.4),(13,42,10,9,3.8),(-20,60,10,9,3.6),(22,70,11,9,4)))]; [box((.55,11,2.0+.2*(i%2)),W2,None,(sx*4.6,8+11.2*i,.9),(0,0,.01*i)) for sx in (1,-1) for i in range(5)]
    for i in range(18): sx=rd.choice((1,-1)); tree((sx*rd.uniform(8,40),rd.uniform(26,110),0),rd.uniform(4,8),i,('#7f9a54','#6f8a4a','#8fa85e'))
    litter('stones',500,(-4,4),(0,40),None,3,None,1,('#b8a27a','#a08a66','#cbb68e')); litter('tufts',260,(-4.2,4.2),(0,50),None,4,lambda x,y:abs(x)<1.5,1,('#9a9a5c','#848a52','#b0a868')); ridge(900,160,'#9a93b4',5,3000,260,0,-10); ridge(1500,330,'#b4aec8',9,4200,260,0,-10); return s
def squad(xs,v=1.25,rot=pi):
    R=[]
    for i,(x,y) in enumerate(xs): J=lib('stasney').gi(i,(x,y,0),rot); R.append(J); lib('kaczmarek'); sg=-1 if rot else 1; march(J,lambda t,x=x,y=y:(x,y+sg*v*t,0,rot+.04*math.sin(t+x)),.95,i*1.7,.34)
    return R
def s06():   # 2010, on foot
    s=patrol(); squad(((-.5,7.2),(.9,10.4),(-.8,13.8),(.7,17.5),(-.5,21.5))); return lambda t:aim(s.camera,V((1.5-.15*t,.9,1.02)),V((-.25,8.6-1.1*t,1.22)),30,.0)
def s06b():   # the ground ahead goes up
    b=at('s06b',BLAST); s=patrol({**DAY,'sun':(-.50,-.55,.50)}); squad(((-.7,5.0),(.8,8.6),(-.5,12.4)),rot=0); p=(.5,19.5,0); pixel_fx('explosions/dirt-explosion',p,.55,b,(0,-1)); lib('kaczmarek').flare((p[0],p[1],.3),b-.02,3.0,(0,-.1,1),26,2,.10); soft(p,b,34,5,4.5,seed=5,life=(1.2,2.6),size=(.4,1.5),a=.30,cols=('#b89a6c','#a88a5e','#cbb082','#94784f'))
    return lambda t:aim(s.camera,V((-1.9,1.2+.9*t,1.45))+shake(t,.28*math.exp(-max(0,t-b)*4)*(t>=b),15),V((.35,16,1.9)),30,.01)
def s08():   # the gate, and who stands there
    s=gate(power=11); M=stranger((.0,5.05,0),pi-.2); join(M,lambda t:pose(M,head=(-.35,0,.3*math.sin(t*1.3)),body=(-.04,0,.05*math.sin(t)),armL=.10,armR=.12,foreL=.55,foreR=.6,legL=.03,legR=-.04)); J=runner(rot=-pi/2); join(J,lambda t:(setattr(J['root'],'location',(-8.6+3.3*t,.3,.03)),runp(J,8.4*t))); return lambda t:aim(s.camera,V((-6.2+.5*t,-5.6+.25*t,2.5-.15*t)),V((-1.0,5.2,1.35)),27,.0)
def s08b():   # a contractor, a badge, a cap pulled low
    s=gate(power=11); M=stranger((.0,5.05,0),pi+.1); join(M,lambda t:pose(M,head=(-.30-.1*ease(t),0,-.35+.5*ease((t-.4)/.8)),body=(-.05,0,.04*math.sin(t*1.5)),armL=.15,armR=.18,foreL=.9,foreR=.8,legL=.03,legR=-.05)); return lambda t:aim(s.camera,V((-2.1+.55*t,1.0+.35*t,1.30)),V((-.05,5.05,1.18)),33,.0)
def s09():   # first look: at a run
    s=gate({**NIGHT,'fogd':80},power=12); M=stranger((.0,5.05,0),pi); join(M,lambda t:pose(M,head=(-.45-.25*ease((t-.3)/.5),0,.55-1.0*ease(t/1.5)),body=(-.06,0,0),armL=.12,armR=.15,foreL=.5,foreR=.7,legL=.03,legR=-.05)); x=lambda t:-3.7+4.6*t; return lambda t:aim(s.camera,V((x(t),.9,1.55+.05*abs(math.sin(t*8.4))))+shake(t,.03,7),V((x(t)*.35+.1,5.05,1.12)),27,.02*math.sin(t*8.4))
def s10():   # he looks down
    s=gate({**CLOSE,'fogd':70},power=12); M=stranger((.0,5.05,0),pi-.25,1.74); join(M,lambda t:pose(M,head=(-.10-.62*ease((t-.10)/.55),0,-.12-.12*ease(t/.9)),body=(-.05-.05*ease(t/.9),0,0),armL=.1,armR=.15,foreL=.4,foreR=.5)); return lambda t:aim(s.camera,V((-.62+.10*t,3.35+.10*t,1.50)),V((.0,5.05,1.50)),36,.0)
def s10b():   # and down there
    s,M=shoes_(); lamp((-.9,3.6,1.1),'#ffd09a',2.6,3.4,beam=0,shadow=False); join(M,lambda t:pose(M,legL=.05,legR=(-.06+.05*max(0,math.sin(t*5)),0,0),armL=.05,armR=.05,foreL=.3,foreR=.3)); k=lambda t:ease(t/.75); return lambda t:aim(s.camera,V((.55,3.35,1.0)).lerp(V((.52-.06*t,4.02,.24)),k(t)),V((0,5.05,.95)).lerp(V((.0,4.98,.11)),k(t)),34,.0)
def s11():   # what the others wear: sandals and boots, in the daylight
    s=reset({**DAY,'fogd':260,'ao':.5}); gravel(4,300,1700,(-1,14),(-5,6)); [lib('pixler').hesco(x,13,6) for x in (-12,-1,10)]; ridge(900,150,'#9a93b4',5,3000,260,0,-10); CL=(('#7d7f86','#8c8478'),('#8a6f52','#6f747c'),('#5d6b7c','#a3987e'),('#9a8f78','#5c6068'),('#6f7a62','#8f8468'),('#84786c','#6c7078'))
    for i,(c,p) in enumerate(CL):
        J=fig(c,p,'#b98258','#2a211c',None,c,loc=(-2.3+.85*i,4.4+.15*(i%2),0),rot=pi+(-.15,.1,-.05,.2,-.1,.05)[i],h=1.72+.02*(i%3)); pose(J,armL=.05,armR=.05,foreL=.2,foreR=.2,legL=.02,legR=-.03); loft([ring_z(-.32,.222,.172),ring_z(.02,.215,.160)],mat(c),None,J['body'])
        for sd in 'LR':
            q=J['shin'+sd]; [bpy.data.objects.remove(o) for o in list(q.children) if o.name.startswith('box')]
            if i%2==0: box((.094,.27,.022),mat('#5a4030'),q,(0,.045,-.484)); loft([ring(-.05,.042,.040,-.44,8),ring(.06,.046,.030,-.452,8),ring(.15,.040,.020,-.46,8)],mat('#b98258'),None,q); [box((.100,.030,.012),mat('#3a2a20'),q,(0,y,-.425-.0*y),(-.15,0,.35*z)) for y,z in ((.06,1),(.085,-1),(-.01,0))]
            else: box((.10,.28,.025),mat('#26221f'),q,(0,.045,-.483)); loft([ring(-.08,.048,.060,-.44,8),ring(.03,.048,.056,-.44,8),ring(.10,.050,.038,-.452,8),ring(.175,.036,.026,-.46,8)],mat('#7a5a3c'),None,q); tube((0,0,-.43),(0,-.01,-.30),.062,.066,mat('#7a5a3c'),q,8); [box((.06,.008,.008),mat('#d8cbb0'),q,(0,.052+.022*z,-.385-.014*z)) for z in range(3)]
    return lambda t:aim(s.camera,V((-1.9+1.15*t,2.25,.34)),V((-1.55+1.15*t,4.5,.27)),32,.0)
def s12():   # one that does not fit
    s=reset({**DAY,'fogd':90,'sun':(-.60,.35,.50),'sunc':'#ffdcb0','sunp':2.4,'amb_up':'#8f9ab8','amb_dn':'#7c7c90','fog':'#a9aec0','sky_top':'#8f9ab8','sky_hor':'#c8c8d0','sky_bot':'#a9aec0','plain':True}); box((200,200,.1),mat('#8e93a2'),None,(0,20,-.05)); P=[]
    for i,ph in enumerate((.5,-.5,.25)):
        J=fig('#7f8696','#6d7484','#8a90a0','#5f6676',None,'#7f8696',h=1.75); pose(J,legL=ph,legR=-ph,shinL=-.3*(ph<0)-.1,shinR=-.3*(ph>0)-.1,armL=-ph*.8,armR=ph*.8,foreL=.3,foreR=.3); bpy.context.view_layer.update(); P.append(merge([o for o in J['root'].children_recursive if o.type=='MESH']))
    Q=[]; rd=random.Random(2)
    for i in range(-6,7):
        for j in range(0,15):
            if (i,j)==(0,6): continue
            Q.append((rd.randrange(3),(1.25*i+rd.uniform(-.1,.1),2+1.7*j+rd.uniform(-.15,.15),0),(0,0,rd.uniform(-.05,.05)),1))
    F=scatter(kit(*P),Q,'crowd'); on(F,lambda t:setattr(F,'location',(0,-.8+.55*t,0))); M=fig('#e0762e','#3a3f4c','#dba07a','#3a2a20',None,'#e0762e',loc=(0,2+1.7*6-.1,0),rot=pi,h=1.75); join(M,lambda t:pose(M,head=(-.05,0,.1*math.sin(t*2)),armL=.05,armR=.05,foreL=.2,foreR=.2)); k=lambda t:ease((t-.2)/2.2); return lambda t:aim(s.camera,V((-3.2+2.3*k(t),-1.0+5.4*k(t),9.2-5.0*k(t))),V((0,11.0+.9*k(t),.2+.55*k(t))),30,.04-.04*k(t))
def s13():   # things have been going missing
    s=reset({**NIGHT,'fogd':60}); gravel(7,160,900,(-3,16),(-7,7)); C=lib('stasney').cougar(gunner=False); C['root'].location=(1.6,10.2,0); C['root'].rotation_euler=(0,0,.35); C['doorL'].rotation_euler=(0,0,-1.5); C['doorR'].rotation_euler=(0,0,1.7); e=empty('tb',None,(-.75,4.0,0),(0,0,.35)); R_,K=mat('#b23c2c'),mat('#3a1a18'); box((.72,.34,.05),R_,e,(0,0,.03)); [box(q,R_,e,p) for q,p in (((.72,.02,.26),(0,.17,.15)),((.72,.02,.26),(0,-.17,.15)),((.02,.34,.26),(.36,0,.15)),((.02,.34,.26),(-.36,0,.15)))]; box((.68,.31,.01),K,e,(0,0,.06)); box((.74,.02,.30),R_,e,(0,.28,.36),(-.55,0,0)); tube((-.2,.44,.47),(.2,.44,.47),.014,.014,mat('#c4ccd4'),e,5)
    for i,(x,y,r) in enumerate(((.25,3.4,.6),(-.1,3.15,-.9),(.62,3.9,2.2))): w=empty('sp',None,(x,y,.02),(0,0,r)); box((.030,.24,.012),mat('#c4ccd4'),w); box((.062,.05,.014),mat('#c4ccd4'),w,(0,.13,0))
    for i,(x,y) in enumerate(((-2.0,6.4),(-2.6,5.6))): box((.9,.6,.55),mat('#6f7552@wood'),None,(x,y,.28),(0,0,.3*i)); box((.9,.06,.6),mat('#616746@wood'),None,(x,y+.45,.50),(-.9,0,.3*i))
    pole(-3.6,8.6,5,(.8,-.5),11,15); [lib('pixler').hesco(x,19,6,0,2.2) for x in (-9,2)]; lib('pixler').heavens(120,4,False,1.1); return lambda t:aim(s.camera,V((-.25-.25*t,.95+.35*t,1.25)),V((.05,6.0,.72)),29,.02)
def s13b():   # he runs on, and his eyes go back
    s=lane_({**NIGHT,'amb_up':'#727ca6','amb_dn':'#525880'},0); lamp((.9,.6,2.0),LAMP,4.2,4.2,beam=0,shadow=False); b,h,P=wface((0,0,.72),0); on(b,lambda t:(setattr(b,'location',(0,0,.72+.03*abs(math.sin(t*7.6)))),setattr(b,'rotation_euler',(-.08,.02*math.sin(t*7.6),.04*math.sin(t*7.6))))); on(h,lambda t:setattr(h,'rotation_euler',(.03,0,.08+.62*ease((t-.35)/.6)))); breath((.0,.30,1.14),.1,n=3,rate=.5,seed=9); v=2.8
    for o in [o for o in bpy.data.objects if o.parent is None and o.name.split('.')[0] in('twalls','box','tube','quads','stones','hut','field')]: l0=o.location.copy(); on(o,lambda t,o=o,l0=l0:setattr(o,'location',(l0.x,l0.y-v*t,l0.z)))
    return lambda t:aim(s.camera,V((-.50+.06*t,1.55-.05*t,1.15))+shake(t,.01,6),V((-.02,0,1.13)),33,-.02)
def turnback(look,t1,t2,dist=3.6,lamps=3,**k):   # he comes toward us, slows, stops, and turns to where he came from
    s=lane_(look,lamps,first=9,sp=12,**k); J=runner(rot=pi); v=3.2; d=t1; ph=lambda t:8.2*(t if t<d else d+(1-math.exp(-(t-d)*3))/3); y=lambda t:dist+v*d+v/3-v*(t if t<d else d+(1-math.exp(-(t-d)*3))/3)
    def f(t): kk=1-ease((t-d)/.55); q=ease((t-t2)/.75); q0=ease((t-t2+.18)/.5); J['root'].location=(.05,y(t),.03); J['root'].rotation_euler=(0,0,pi+pi*q); runp(J,ph(t),max(.0,kk)+.12*math.sin(pi*q),(0,0,.75*(q0-q)))
    join(J,f); return s,J
def s14():
    s,J=turnback(NIGHT,.45,.85); return lambda t:aim(s.camera,V((-.75+.10*t,.35-.12*t,1.28)),V((.10,6.0,1.20)),29,.0)
def s15():   # second look: slow, and nearer
    s=gate({**NIGHT,'fogd':80},power=12,ajar=.10); M=stranger((.05,5.25,0),pi-.75); d=dangle(M['foreR'],8); d.location=(0,.02,-.31); on(d,lambda t:setattr(d,'rotation_euler',(-.6+.14*math.sin(t*5),.1*math.sin(t*4),0))); join(M,lambda t:(pose(M,head=(-.42,0,.25*ease(t/1.2)),body=(-.08,0,0),legL=.04,legR=-.06),reach(M,'L',(-.20,.42,.18),(-.8,-.4,-.5)),reach(M,'R',(.26,.34,.06),(.9,-.4,-.4)))); return lambda t:aim(s.camera,V((1.9-.95*t,1.7+.55*t,1.55+.02*math.sin(t*6)))+shake(t,.015,5),V((-.02,5.2,1.14)),31,.0)
def s15b():   # the chain; then the lock
    s=gate({**CLOSE,'fogd':30},False,.35,5,stones=300); lamp((.7,3.7,1.9),'#ffcf96',3.4,3.6,beam=.1,shadow=False); H=lib('leavey'); h,fs=H.hand(None,(0,4.6,1.42),(0,0,0),DK,JK,1.25); H.grip(fs,.92); h.rotation_euler=(.10,pi/2,1.35); d=dangle(None,9); dx=.02
    on(d,lambda t:(setattr(d,'location',V((-.045,4.585,1.37))+V((.01*math.sin(t*3),0,.008*math.sin(t*4)))),setattr(d,'rotation_euler',(.06*math.sin(t*5.2),.22*math.exp(-t*.5)*math.sin(t*5.0+.6),.25*math.sin(t*2))))); on(h,lambda t:setattr(h,'location',V((0,4.6,1.42))+V((.01*math.sin(t*3),0,.008*math.sin(t*4))))); k=lambda t:ease((t-.45)/1.1); return lambda t:aim(s.camera,V((.10-.10*t,3.72+.06*t,1.42-.13*k(t))),V((-.02,4.6,1.33-.145*k(t))),38,.0)
def s16():   # he goes
    h=at('s16',HIT1); s=gate({**NIGHT,'fogd':80},power=12,ajar=.10); M=stranger((.35,4.7,0),pi/2+.15); J=runner(rot=-pi/2); x0=-4.3; vx=(3.72)/(h-.12)
    def f(t):
        q=ease((t-h)/.38); x=min(-.16,x0+vx*max(0,t-.06)) if t<h else -.16+1.2*(1-math.exp(-(t-h)*3.2)); J['root'].location=(x,4.55,.03-.62*q); J['root'].rotation_euler=(-.95*q,0,-pi/2); runp(J,9.6*t,1.1 if t<h else .8*(1-q),(.15,0,0)); 
        g=ease((t-h+.28)/.25); reach(J,'R',V((.25,.30,.10)).lerp(V((.20,.56,.34)),g)); reach(J,'L',V((-.25,.10,.20)).lerp(V((-.20,.56,.34)),g))
        M['root'].location=(.35+1.55*(1-math.exp(-max(0,t-h)*3.0)),4.7,.16*q); M['root'].rotation_euler=(1.40*q,0,pi/2+.15+.0*q); M['root'].rotation_euler=(1.42*q,0,pi/2+.15); pose(M,head=(.3*q-.2,0,.5*ease((t-h+.45)/.3)*(1-q)),body=(.35*q*(1-q)*2,0,0),legL=.8*q,legR=.5*q,shinL=-.6*q,shinR=-.9*q,armL=(1.4*q,0,-.6*q),armR=(1.2*q,0,.7*q),foreL=.5,foreR=.5)
    join(J,f); [on(M[n],lambda t:None) for n in ('root','body','head','armL','armR','foreL','foreR','legL','legR','shinL','shinR')]; soft((1.6,4.6,.05),h+.22,18,1.6,1.3,seed=8,life=(.7,1.4),size=(.08,.34),a=.24,cols=('#a89a84','#8d8070','#bfb29a','#7c7264'))
    return lambda t:aim(s.camera,V((.15+.25*t,.05,1.05))+shake(t,.09*math.exp(-max(0,t-h)*6)*(t>=h),14),V((-1.0+.95*ease(t/h)+.9*ease((t-h)/.5),4.6,1.05-.35*ease((t-h)/.5))),25,.02)
def s17():
    s=gate({**CLOSE,'fogd':60},True,.12); grapple((.3,3.5,0),-pi/2-.3,seed=9,amp=1.35); kick((.3,3.5),4,5,.2); return lambda t:aim(s.camera,V((1.75-.35*t,.75+.15*t,.95))+shake(t,.07,8),V((.1,3.55,.52)),28,-.03)
def s17b():   # the vest
    s,e=coat_shot(.10,.45,None); return lambda t:aim(s.camera,V((.42-.10*t,.80-.06*t,.98-.05*t))+shake(t,.012,9),V((-.02,.26,.40)),34,-.12)
def wrist(t_=None,squeeze=.66):
    s=reset({**CLOSE,'fogd':14,'beams':.2}); closefight(s); e,fs=caps_hand(None,(0,0,.17),(0,0,0),1.25,squeeze); H=lib('leavey'); g,gs=H.hand(None,(0,0,0),(0,0,0),SK,PT,1.30); H.grip(gs,.74); return s,e,fs,g,gs
def s17c():   # blasting caps
    s,e,fs,g,gs=wrist(); on(e,lambda t:(setattr(e,'location',V((0,.02,.19))+shake(t,.022,7)),setattr(e,'rotation_euler',(pi+.35+.06*math.sin(t*7),.12*math.sin(t*6),.45)))); on(g,lambda t:(lambda k:(setattr(g,'location',V((.42,.05,.36)).lerp(V((.135,-.155,.235)),k)+shake(t,.018,7)),setattr(g,'rotation_euler',(-.15,-.3,1.25))))(ease((t-.75)/.3))); return lambda t:aim(s.camera,V((-.20+.06*t,-.34+.05*t,.72-.05*t)),V((.0,.04,.20)),38,.06)
def s18():   # he understands
    s=gate({**CLOSE,'fogd':50},True,.12,6); lamp((.55,1.7,.95),'#ffcc90',3.0,3.4,beam=0,shadow=False); b,h,P=wface((0,2.9,.42),pi); b.rotation_euler=(-.30,0,pi); on(b,lambda t:setattr(b,'location',V((0,2.9,.42))+shake(t,.022,6))); on(h,lambda t:setattr(h,'rotation_euler',(-.22+.16*ease((t-.5)/.35)+.02*math.sin(t*11),0,.18*math.sin(t*2.2)))); breath((.0,2.50,.78),.2,n=3,rate=.5,seed=4); return lambda t:aim(s.camera,V((-.34+.06*t,1.28+.06*t,.66)),V((0,2.85,.82)),33,.05)
def s18b():   # two hands on one wrist
    s,e,fs,g,gs=wrist(None,.55); H=lib('leavey'); g2,g2s=H.hand(None,(0,0,0),(0,0,0),SK,PT,1.30); H.grip(g2s,.74); on(e,lambda t:(setattr(e,'location',V((0,.05,.20))+shake(t,.016,10)),setattr(e,'rotation_euler',(pi+.30+.10*math.sin(t*9),.20*math.sin(t*5),.30)),H.grip(fs,.50+.12*math.sin(t*5)))); [on(q[0],lambda t:None) for q in fs]
    on(g,lambda t:(setattr(g,'location',V((.135,-.13,.245))+shake(t,.016,10)),setattr(g,'rotation_euler',(-.15,-.3,1.15)))); on(g2,lambda t:(lambda k:(setattr(g2,'location',V((-.5,-.1,.5)).lerp(V((-.085,-.225,.255)),k)+shake(t,.016,10)),setattr(g2,'rotation_euler',(-.2,.25,-.95))))(ease((t-.15)/.3))); return lambda t:aim(s.camera,V((.10-.05*t,-.46,.68-.06*t)),V((.0,-.03,.20)),36,-.05)
def s19():   # only their shadows, on concrete
    e_=at('s19',55.25); s=reset({**NIGHT,'amb_up':'#3c4570','amb_dn':'#2c3354','sunp':.35,'fogd':90,'beams':.25}); gravel(8,120,500,(-3,3.5),(-6,6)); P=[merge([box((1.46,.30,3.7),mat(c+'@block'),None,(0,0,1.85)),box((1.46,.9,.35),mat(c+'@block'),None,(0,0,.17))]) for c in ('#a8a49a','#9b988f','#b0aca0')]; scatter(kit(*P),[(i%3,(-9+1.5*i,3.6,0),(0,0,0),1) for i in range(13)],'twalls'); lamp((-.3,-5.2,.55),LAMP,16,13,beam=.15); grapple((.1,-1.6,0),pi/2,still_=e_,seed=5,amp=1.7); lib('pixler').heavens(120,4,False,1.1)
    return lambda t:aim(s.camera,V((-1.5+.25*t,-.55-.10*t,1.0)),V((.05,3.5,1.62)),22,.0)
def s20():   # out from between the trucks
    s=reset({**NIGHT,'fogd':48,'sun':(.25,.75,.45),'beams':.8}); gravel(9,160,900,(-2,24),(-7,7))
    for x,r in ((-2.9,0),(2.9,.04)): C=lib('stasney').cougar(gunner=False); C['root'].location=(x,11,0); C['root'].rotation_euler=(0,0,r)
    lamp((.3,20,3.6),LAMP,20,26,beam=1.3); noshade(box((.5,.1,.35),mat('#ffdf9c',2),None,(.3,20.2,3.6))); M=stranger(rot=pi); ph=lambda t:9.6*t; join(M,lambda t:(setattr(M['root'],'location',(.15-.10*t,15.5-4.6*max(0,t-.25),0)),runp(M,ph(t),ease((t-.05)/.3)))); return lambda t:aim(s.camera,V((-.35+.08*t,.7-.10*t,.82)),V((.05,11,1.28)),29,.02)
def s20b():   # over him
    h=at('s20b',HIT2); s=gate({**CLOSE,'fogd':60},True,.12,10); J=runner((.05,3.7,-.44),pi-.5); M=stranger(rot=0); w=lambda t:ease((t-.45)/.4)
    def f(t):
        q=ease((t-h)/.2); pose(J,body=(-.18-.35*q,.35*q,0),head=(-.1,0,-1.05*w(t)),legL=(.10,.25,0),legR=(.10,-.25,0),shinL=-1.62,shinR=-1.62); J['root'].location=(.05-.15*q,3.7-.45*q,-.44); reach(J,'R',(.26,.24+.2*w(t),-.02+.5*w(t))); reach(J,'L',(-.26,.24,-.02)); y=8.6-(8.6-4.35)*min(1,max(0,t-.25)/(h-.25)) if t<h else 4.35-.6*q; M['root'].location=(.35,y,0); M['root'].rotation_euler=(0,0,pi); runp(M,9.8*t,1 if t<h else 1-q); g=ease((t-h+.25)/.22); reach(M,'R',V((.25,.3,.2)).lerp(V((.15,.52,.30)),g)); reach(M,'L',V((-.25,.1,.2)).lerp(V((-.15,.52,.34)),g)); M['body'].rotation_euler.x-=.45*g
    join(J,f); [on(M[n],lambda t:None) for n in ('root','body','head','armL','armR','foreL','foreR','legL','legR','shinL','shinR')]; return lambda t:aim(s.camera,V((-1.15+.15*t,.55+.1*t,.98))+shake(t,.14*math.exp(-max(0,t-h)*5)*(t>=h),15),V((.10,3.9,.92)),30,.03)
def s21():   # what is left lying there; the sky has begun to change
    s=gate({**FIRST,'fogd':70},True,.4,3,stones=2400); p=(0,3.2,.035); C=empty('c',None,p); M=mat('#b4bcc6'); links(C,[(-.34+.045*i*.8+.02*math.sin(i*1.1),.10*math.sin(i*.62),.004*(i%2)) for i in range(17)],M,.0072,.034,.013); padlock(C,(.27,-.05,.008),(pi/2-.05,0,.7),1.35); o=loft([[(-.55+.22*i+.04*math.sin(i*2),.52+.10*math.sin(i*1.3)+dy,.02+.02*(i%2)) for dy in (-.03,.03)][::1]+[(-.55+.22*i+.04*math.sin(i*2),.52+.10*math.sin(i*1.3)+.03,.012),(-.55+.22*i+.04*math.sin(i*2),.52+.10*math.sin(i*1.3)-.03,.012)] for i in range(7)],mat('#d9f24c',.6),None,None,'belt'); o.location=(0,3.2,0)
    soft((.1,3.9,.05),-.9,10,1.6,.8,seed=3,life=(1.6,2.6),size=(.1,.4),a=.10,cols=('#b8a8a4','#a0949c','#d0beb0','#90869a')); return lambda t:aim(s.camera,V((-.25+.05*t,2.02+.04*t,.42)),V((.03,3.3,.12)),33,.0)
def s22():   # the whole base, and what was planned for it
    s=bagram({**FIRST,'fogd':2600,'ao':3,'beams':0,'fog':'#b6a4bc','sunp':1.9},glow=False); R=mat('#ff4a34',1.5,1,False); G=mat('#ff6a4c',.9,.22,False); B=mat('#ff5a40',1.1,.30,False); P=[(-60,150),(32,185),(-120,90),(92,300),(-16,60),(-150,260),(32,320),(-80,330),(92,120),(-190,170),(-16,420),(-110,440),(140,240)]
    for i,(x,y) in enumerate(P):
        t0=.35+.14*i; e=empty('mk',None,(x,y,6)); q=noshade(tube((0,0,0),(0,0,46),1.0,.3,B,e,8)); d=noshade(disc(e,(0,0,1),(0,0,1),4.2,R,16)); g=noshade(disc(e,(0,0,.5),(0,0,1),15,G,20)); on(e,lambda t,e=e,t0=t0:setattr(e,'scale',(max(.001,ease((t-t0)/.22)*(1+.35*math.exp(-max(0,t-t0)*5))),)*3))
    k=lambda t:ease(t/3.4); return lambda t:aim(s.camera,V((-30+10*k(t),-120+10*k(t),150+26*k(t))),V((-22,205,0)),30,.0)
def s23():   # the same medal, a second time: a small bronze cluster on the ribbon
    s=reset({**ROOM,'sun':(-.45,-.62,.55),'fogd':0,'beams':.15,'sky_top':'#3b3450','sky_hor':'#5a4c68','sky_bot':'#3b3450','fog':'#4a4058','ao':.3}); box((14,.2,12),mat('#443a5c@cloth'),None,(0,1.6,0)); e=empty('m'); lib('fike').medal(e,False,False); on(e,lambda t:setattr(e,'rotation_euler',(0,.02*math.sin(t*3),.40*math.exp(-t*1.5)*math.cos(t*4)))); o=lib('durante').oakleaf(e,(0,-.03,1.72),.36); u=lambda t:ease((t-.95)/.5); on(o,lambda t:(setattr(o,'location',(0,-.03-1.5*(1-u(t)),1.72+.5*(1-u(t)))),setattr(o,'scale',(.001 if t<.9 else .6+.4*u(t),)*3),setattr(o,'rotation_euler',(0,0,2.2*(1-u(t)))))); motes(26,((-2,2),(-3,0),(-1,3.4)),3,(.006,.014)); k=lambda t:ease((t-.7)/1.3); return lambda t:aim(s.camera,V((.5-.3*t,-6.9+1.9*k(t),1.25+.35*k(t))),V((0,0,.42+.75*k(t))),34,.0)
def s24():   # a full board
    s=reset(ROOM); box((9,12,.1),mat('#8c8478'),None,(0,2,-.05)); W=mat('#d8d2c2'); box((9,.1,3.6),W,None,(0,5.2,1.8)); box((.1,12,3.6),W,None,(-4.4,2,1.8)); BD=mat('#2f4a40'); F=mat('#9a7448@wood'); box((5.2,.06,1.75),BD,None,(0,5.12,1.72)); [box((5.4,.1,.08),F,None,(0,5.09,z)) for z in (.82,2.62)]; [box((.08,.1,1.85),F,None,(x,5.09,1.72)) for x in (-2.66,2.66)]; CH=mat('#eef2ea',.8); I='/usr/share/fonts/truetype/dejavu/DejaVuSerifCondensed-Italic.ttf'
    lt=lambda q,z,x,y:noshade(letters(q,z,CH,None,(x,5.07,y),font=I)); lt('P(A|B)  =',.24,-1.55,2.15); lt('P(B|A) P(A)',.23,.10,2.30); lt('P(B)',.23,.10,1.97); box((1.5,.01,.016),CH,None,(.10,5.07,2.15)); [lt(q,.13,-1.45,z) for q,z in (('P(A) : before you look',1.66),('P(A|B) : after you look',1.42))]; [tube((1.35,5.07,1.08+.0),(2.35,5.07,1.08),.006,.006,CH,None,4),tube((1.35,5.07,1.08),(1.35,5.07,1.75),.006,.006,CH,None,4)]; pts=[(1.38+.095*i,5.07,1.10+.52*math.exp(-((i-5)/2.2)**2)) for i in range(11)]; [tube(a,b,.008,.008,CH,None,4) for a,b in zip(pts,pts[1:])]
    J=lib('stasney').gi(0,(1.15,4.45,0),.25,None,False); join(J,lambda t:(pose(J,head=(.02,0,-.1+.95*ease((t-1.3)/.7)),body=(0,0,.35*ease((t-1.3)/.7))),reach(J,'R',(.16+.03*math.sin(t*9)*(t<1.3),.52,.50+.04*math.sin(t*6)*(t<1.3)),(1,-.2,-.5)),reach(J,'L',(-.26,.14,-.06),(-.8,-.5,-.3))))
    for i,(x,y) in enumerate(((-1.9,.9),(-.65,.8),(.75,.9),(2.0,.8),(-1.3,2.3),(.1,2.35),(1.6,2.3))): C=fig('#7c848c','#5a6068',('#dba07a','#8a5a3c','#c98f68','#e0ae88')[i%4],('#3a2a20','#1d1512','#6a4a2e')[i%3],None,'#7c848c',loc=(x,y,0),rot=.04*(i%3-1),h=1.74); seat(C,.06,-.06); on(C['head'],lambda t,C=C,i=i:setattr(C['head'],'rotation_euler',(-.05+.04*math.sin(t*1.3+i),0,.08*math.sin(t*.9+i*2)))); pose(C,armL=.7,armR=.7,foreL=.9,foreR=.9); box((1.1,.5,.04),mat('#a8814e@wood'),None,(x,y+.62,.74)); [tube((x+sx*.48,y+.62,0),(x+sx*.48,y+.62,.72),.018,.018,mat('#4a4f58'),None,5) for sx in (1,-1)]
    motes(40,((-2,2),(0,5),(.8,2.8)),4,(.003,.007)); return lambda t:aim(s.camera,V((-.75+.28*t,-1.55+.28*t,1.72)),V((.05,5.0,1.58)),30,.0)
def s25():   # the shoes again; behind them, someone runs by, and stops
    s=gate({**CLOSE,'fogd':70},False,.05,11,stones=1500); M=stranger((.35,4.6,0),pi+.2); pose(M,legL=.05,legR=-.06); J=runner(rot=-pi/2); twalls_=None; lamp((-.3,6.9,1.2),'#ffd09a',3.0,4.2,beam=0,shadow=False); P=[merge([box((1.46,.30,3.7),mat(c+'@block'),None,(0,0,1.85)),box((1.46,.9,.35),mat(c+'@block'),None,(0,0,.17))]) for c in ('#a8a49a','#9b988f','#b0aca0')]; scatter(kit(*P),[(i%3,(-9+1.5*i,-4.6,0),(0,0,0),1) for i in range(13)],'twalls')
    v=3.4; y=lambda t:-3.0+v*(t if t<.75 else .75+(1-math.exp(-(t-.75)*4))/4); join(J,lambda t:(setattr(J['root'],'location',(y(t),.6,.03)),runp(J,8.4*(t if t<.75 else .75+(1-math.exp(-(t-.75)*4))/4),1-ease((t-.75)/.5),(0,0,.9*ease((t-1.1)/.4))))); return lambda t:aim(s.camera,V((.62-.08*t,5.75,.30)),V((.10,1.9,.62+.10*t)),29,.0)
def s26():   # the last picture is the turn
    s,J=turnback({**FIRST,'fogd':150,'sun':(-.40,.80,.14),'sunp':1.8,'beams':.45},.75,1.55,3.4,2,stars=False); return lambda t:aim(s.camera,V((-.55+.08*t,.55-.38*t,1.10+.10*t)),V((.05,7.0,1.30)),29,.0)
COUNT_SHOTS=()
LABELS=[(0,2.9,['TRUE STORY'],285),(9.35,12.7,['DECEMBER 2013','BAGRAM AIRFIELD, AFGHANISTAN'],285),(13.0,14.8,['CAPT. TYSON WALSH','U.S. ARMY'],285),(17.1,18.9,['2010','AFGHANISTAN'],285),(66.95,69.45,['WEST POINT'],285)]
SOURCE=(71.6,'SOURCE: NATIONAL PURPLE HEART HONOR MISSION')
HITS=[(HIT1,2),(HIT2,2)]
FLASHES=[(BLAST,.08)]
INSERTS=[]
