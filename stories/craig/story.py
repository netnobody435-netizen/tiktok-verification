"""Warren Craig: the waterline. Fourteen hours in the sea."""
import random
from lp import *
SLUG='craig'; FPS=30; END=75.0; PCT=67
VOICE='am_michael'; SPEED=1.13
SAY={'October 11th, 1942':'October eleventh, nineteen forty-two','1943':'nineteen forty-three','Guadalcanal':'Gwahdle-canal'}
L=[
("s01","He's alone in the ocean. And two sharks are close.",0.3),
("s02","His ship is gone. All he has is a life jacket.",0.5),
("s03","Warren Craig, from New Windsor, New York.",0.3),
("s04","As a boy, he fixes clocks, bikes, and buys one dead car.",0.35),
("s05","After Pearl Harbor, he wants the Navy. He's seventeen.",0.3),
("s06","His parents say no. Then they sign.",0.5),
("s07","October 11th, 1942. Near midnight, off Guadalcanal.",0.3),
("s08","His destroyer, the USS Duncan, charges the enemy. Alone.",0.6),
("s09","Shells hit her from the Japanese side.",0.7),
("s09b","And from her own.",0.8),
("s10","She's burning. Two sailors are trapped below.",0.3),
("s11","Craig takes the gear apart, piece by piece, and gets them out.",0.45),
("s12","Then he jumps.",1.6),
("s13","How long can one man swim?",0.6),
("s14","The night ends. The sun comes up, and burns his skin.",0.4),
("s15","The sharks come near. They pass him by.",0.5),
("s16","Five hours. Ten. Fourteen.",0.6),
("s17","Then, a landing craft. Two Marines pull him out.",1.1),
("s19","Would you ever go back to sea?",0.6),
("s20","He does. On another destroyer.",0.35),
("s21","Off Sicily, a bomb hits her too.",0.9),
("s21b","He holds a dying shipmate.",0.7),
("s22","On D-Day, she fires on Normandy.",0.4),
("s23","At twenty-one, he comes home.",0.3),
("s24","The boy with the dead car now buys and sells them.",0.5),
("s25","The ocean had him for fourteen hours.",0.35),
("s26","Then it had to give him back.",1.3),
]
T={'s01':(0,3.1),'s02':(3.1,6.35),'s03':(6.35,8.8),'s04':(8.8,11.0),'s04b':(11.0,12.75),'s05':(12.75,16.15),'s06':(16.15,18.65),'s07':(18.65,21.2),'s07b':(21.2,23.2),'s08':(23.2,25.4),'s08b':(25.4,27.4),'s09':(27.4,29.9),'s09b':(29.9,31.65),
   's10':(31.65,33.2),'s10b':(33.2,34.45),'s11':(34.45,38.1),'s12':(38.1,39.5),'s13':(39.5,42.3),'s14':(42.3,44.0),'s14b':(44.0,45.75),'s15':(45.75,48.3),'s16':(48.3,50.75),'s17':(50.75,52.3),'s17b':(52.3,54.2),'s18':(54.2,56.4),
   's20':(56.4,58.55),'s21':(58.55,61.1),'s21b':(61.1,63.1),'s22':(63.1,65.5),'s23':(65.5,67.3),'s24':(67.3,70.4),'s25':(70.4,72.85),'s26':(72.85,75.0)}
HIT1=29.47; HIT2=31.07; HIT3=60.47
import numpy as np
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
SK_,HR_='#dca57e','#4a3222'; CHAM='#86a3c4'; DUNG='#33456b'; WHT='#f4f1e6'; KAP='#a3a689'
# ---------------------------------------------------------------- the sea
def H(x,y,t,a=.2,lam=1.0): return a*(.5*np.sin(x*.55/lam+t*1.3)+.7*np.sin(y*.42/lam+x*.23/lam-t*1.1)+.3*np.sin(x*.9/lam-y*.7/lam+t*1.9))
def swell(cols=('#2f86a8','#3a95b6','#277796'),a=.2,lam=1.0,S=900,n=110,k=.02,seed=1,loc=(0,0),chop=.4,emit=0,z=0,special=None):
    """a living sea: fine facets near loc, wide ones far out. H() with the same a and lam is the height anything floats at"""
    r=np.random.default_rng(seed); u=np.linspace(-1,1,n+1); q=S*(k*u+(1-k)*u**3); X,Y=np.meshgrid(q,q); d=np.gradient(q); J=np.minimum.outer(d,d)*0+d[None,:]; X=X+r.uniform(-.32,.32,X.shape)*J+loc[0]; Y=Y+r.uniform(-.32,.32,X.shape)*J.T+loc[1]; ph=r.uniform(0,6.3,X.shape); fs=[]
    for j in range(n):
        for i in range(n): b=j*(n+1)+i; fs+=[(b,b+1,b+n+2),(b,b+n+2,b+n+1)] if (i+j)%2 else [(b,b+1,b+n+1),(b+1,b+n+2,b+n+1)]
    hz=lambda t:H(X,Y,t,a,lam)+a*chop*np.sin(t*2.1+ph)+z; rd=random.Random(seed); m=[mat(c,emit) for c in cols]; mi=[rd.randrange(len(cols)) for _ in fs]
    if special: c,f=special; m.append(mat(c,emit or 0)); fx_=X.ravel();fy_=Y.ravel(); mi=[len(cols) if f(fx_[p[0]],fy_[p[0]],rd) else w for p,w in zip(fs,mi)]
    o=obj('swell',np.stack([X,Y,hz(0)],-1).reshape(-1,3).tolist(),fs,m,mi); me=o.data; co=np.stack([X,Y,hz(0)],-1).astype('f4')
    def fn(t): co[...,2]=hz(t); me.vertices.foreach_set('co',co.ravel()); me.update()
    on(o,fn); return o
def sund(dirv,dist,r,col='#fff0c8',halo='#ffd39c'):
    d=V(dirv).normalized(); a=disc(None,d*dist*1.01,-d,r*1.4,mat(halo,1,1,False),32); b=disc(None,d*dist,-d,r,mat(col,1.05,1,False),32); a.visible_shadow=b.visible_shadow=False; return a,b
def glints(x,y,n,seed=1,col='#fff2cf',s=.22,a=.2,lam=1.0):
    """sparks of sun on the water, blinking"""
    rd=random.Random(seed)
    for i in range(n):
        px,py=rd.uniform(*x),rd.uniform(*y); g=obj('gl',[(-1,0,0),(0,-.28,0),(1,0,0),(0,.28,0)],[(0,1,2,3)],mat(col,1.05,1,False)); g.visible_shadow=False; ph=rd.uniform(0,6.3); w=rd.uniform(2,5); q=s*(1+abs(py)*.035)
        on(g,lambda t,g=g,px=px,py=py,ph=ph,w=w,q=q:(setattr(g,'location',(px,py,float(H(px,py,t,a,lam))+a*.55+.02)),setattr(g,'scale',(max(.0001,q*math.sin(t*w+ph)),)*3)))
def foam(x,y,r,n=14,seed=1,a=.2,lam=1.0,follow=None,col='#e4f0ee'):
    rd=random.Random(seed)
    for i in range(n):
        g=2*pi*i/n+rd.uniform(-.2,.2); q=r*rd.uniform(.85,1.2); o=ico(1,mat(col),None,sub=1,jit=.2,seed=seed*40+i); s=rd.uniform(.025,.075)*max(1,r); ph=rd.uniform(0,6)
        def fn(t,o=o,g=g,q=q,s=s,ph=ph): cx,cy=follow(t) if follow else (x,y); p=q*(1+.10*math.sin(t*2.2+ph)); px,py=cx+p*math.cos(g),cy+p*math.sin(g); o.location=(px,py,float(H(px,py,t,a,lam))+.03); o.scale=(s*2.0,s*1.3,s*.28)
        on(o,fn)
def bubbles(c,n,seed=1,r=(.02,.07),up=1.1,box_=(1,1,2.4),col='#bfe0e6',emit=.6,top=0,t0=-99):
    rd=random.Random(seed)
    for i in range(n):
        o=ico(rd.uniform(*r),mat(col,emit),None,sub=1); a,b,h=rd.uniform(-1,1)*box_[0],rd.uniform(-1,1)*box_[1],rd.uniform(0,box_[2]); v=up*rd.uniform(.6,1.3)
        def fn(t,o=o,a=a,b=b,h=h,v=v): q=c[2]-box_[2]+h+v*max(0,t-max(0,t0)); o.location=(c[0]+a+.06*math.sin(t*5+h*9),c[1]+b,q); o.scale=(1,)*3 if q<top and t>t0 else (.0001,)*3
        on(o,fn)
# ---------------------------------------------------------------- him
def kapok(b,col=KAP):
    """1940s Navy life jacket: thick padded panels, collar, three tapes. b = body empty of fig()"""
    M,D=mat(col),mat('#6f735c'); loft([ring_z(.06,.245,.205,10),ring_z(.12,.275,.235,10),ring_z(.36,.285,.24,10),ring_z(.50,.235,.19,10)],M,None,b); loft([ring_z(.47,.20,.18,10),ring_z(.56,.215,.205,10),ring_z(.63,.17,.17,10),ring_z(.60,.10,.10,10)],M,None,b)
    for z in (.14,.25,.36): box((.42,.02,.03),D,b,(0,.238,z)); box((.07,.03,.05),mat('#e6dfc6'),b,(0,.246,z))
    quads([((0,.245,.27),(.008,0,0),(0,0,.20))],D,b)
def swimmer(loc=(0,0),rot=0,a=.2,lam=1.0,burn=False,path=None,kick=1.0,deep=1.30,under=False,look=None,seed=0):
    sk='#d9805f' if burn else SK_; J=fig(CHAM,DUNG,sk,HR_,None,loc=(*loc,0),rot=rot,h=1.78); kapok(J['body']); b=J['body']
    def fn(t):
        x,y=path(t) if path else loc; z=float(H(x,y,t,a,lam)); J['root'].location=(x,y,z-deep); J['root'].rotation_euler=(.10+.06*math.sin(t*1.4+seed),.05*math.sin(t*1.1+seed),rot)
        q=t*2.6*kick+seed; pose(J,legL=.30+.42*math.sin(q),legR=.30-.42*math.sin(q),shinL=-.55-.35*math.sin(q+1),shinR=-.55+.35*math.sin(q+1),head=(look(t) if look else (.10+.04*math.sin(t*1.7),0,.06*math.sin(t*.9))))
        for s_,k in (('R',1),('L',-1)): c=math.sin(q*.8+(0 if k>0 else .7)); reach(J,s_,(k*(.50+.10*c),.30+.14*math.cos(q*.8),.40+.03*c),(k,-.2,-.9))
    on(J['root'],fn); [on(J[n],lambda t:None) for n in ('head','legL','legR','shinL','shinR','armL','armR','foreL','foreR')]; return J
def shark(path,L=3.0,seed=0,col='#5d6f7c',belly='#c9d3d0'):
    """grey shark swimming along path(t); nose +Y; the tail sweeps from side to side"""
    r=empty('shark'); st=((.50,.004,.006,0),(.44,.035,.030,0),(.34,.068,.062,0),(.18,.092,.092,0),(.02,.092,.094,0),(-.14,.070,.074,.005),(-.28,.042,.046,.010),(-.38,.020,.026,.014),(-.42,.012,.022,.016)); C,B=mat(col),mat(belly)
    o=loft([[(x*L,yy*L,z*L) for x,_,z in ring(0,w,h,c,8)] for yy,w,h,c in st],[C,B],lambda p:1 if p.normal.z<-.35 else 0,r,'shark'); P=[o]
    def fin(pts): P.append(obj('fin',[(x*L,y*L,z*L) for x,y,z in pts],[(0,1,2,3),(3,2,1,0)] if 0 else [(0,1,2,3)],C,None,r))
    fin([(0,.10,.085),(0,-.03,.19),(0,-.055,.185),(0,-.035,.080)]); fin([(0,-.24,.04),(0,-.28,.066),(0,-.29,.064),(0,-.285,.035)]); fin([(0,-.40,.02),(0,-.53,.17),(0,-.50,.12),(0,-.44,.012)]); fin([(0,-.40,.01),(0,-.475,-.085),(0,-.465,-.05),(0,-.44,.01)])
    for s_ in (1,-1): fin([(s_*.07,.20,-.045),(s_*.24,.07,-.09),(s_*.23,.045,-.09),(s_*.075,.09,-.05)]); ico(.0075*L,mat('#15181a'),r,(s_*.056*L,.39*L,.012*L),1)
    base=[[v.co.copy() for v in q.data.vertices] for q in P]
    def fn(t):
        p=V(path(t)); d=V(path(t+.05))-p; r.location=p; r.rotation_euler=(math.atan2(d.z,max(.001,math.hypot(d.x,d.y))),0,math.atan2(-d.x,d.y))
        for q,bs in zip(P,base):
            for v,c in zip(q.data.vertices,bs): u=c.y/L; v.co=(c.x+L*.085*max(0,.32-u)**1.5*math.sin(t*4.4+seed+u*5)*1.6,c.y,c.z)
            q.data.update()
    on(r,fn); [on(q,lambda t:None) for q in P]; return r
def craigbust(hat=True):
    b,h=bust(None,shirt=CHAM,tie=None,hair=HR_,hat=None,chev=0,skin=SK_); crop_hair(h,HR_); lib('isom').gob(h,.335,1.04) if hat else None; h.rotation_mode='XYZ'
    obj('vee',[(-.075,.150,.235),(.075,.150,.235),(0,.212,.09)],[(0,1,2)],mat(WHT),None,b); return b,h
# ---------------------------------------------------------------- ships
def destroyer(num='485',grey=('#6f7c88','#5a6671','#8794a0'),parent=None,det=True,men=0,seed=1,dark=False):
    """1942 US destroyer: 106 m, two funnels, four single 5-inch mounts, raised bow deck. Bow +Y, water z=0. returns root, gun list [(turret, barrel tip in turret space)]"""
    e=empty('dd',parent); G,D,L,K=mat(grey[0]),mat(grey[1]),mat(grey[2]),mat('#25292f')
    P=[(50,1.6,3.6,.5,46),(42,3.2,3.5,2.0,40),(28,5.0,3.4,4.1,28),(0,5.6,3.3,5.3,0),(-28,5.3,3.0,4.6,-28),(-44,4.2,2.8,2.6,-42),(-52.5,2.6,2.8,.8,-47)]
    loft([[(-w,y,z),(w,y,z),(wl,yb,-1.5),(-wl,yb,-1.5)] for y,w,z,wl,yb in P],[G,D],lambda p:1 if p.normal.z>.6 else 0,e,'hull')
    F=[(53.5,.15,7.6,.12,51.2),(46,2.5,7.1,1.9,45),(34,4.4,6.4,4.0,34),(20,5.4,6.0,5.25,20),(7,5.6,5.9,5.58,7)]; loft([[(-w,y,z),(w,y,z),(wl,yb,3.2),(-wl,yb,3.2)] for y,w,z,wl,yb in F],[G,D],lambda p:1 if p.normal.z>.6 else 0,e,'fo')
    box((6.6,9,2.7),L,e,(0,17.5,7.2)); box((5.8,7,2.4),G,e,(0,18,9.7)); box((6.4,5,.9),L,e,(0,18.6,11.3)); quads([((x,21.56,10.2),(.42,0,0),(0,0,.42)) for x in (-2.1,-1.05,0,1.05,2.1)]+[((s_*2.93,16+i*1.5,10.2),(0,.5,0),(0,0,.4)) for s_ in (1,-1) for i in range(4)],K,e); tube((0,15.6,11.6),(0,15.6,13.4),1.0,1.0,L,e,8); box((3.2,2.5,1.8),G,e,(0,15.6,14.2))
    tube((0,11.6,6),(0,10.6,28),.32,.14,D,e,5); box((5.6,.16,.16),D,e,(0,10.9,23)); box((1.6,.25,1.3),K,e,(0,10.7,27.4)) if det else None
    for y,h in ((7.0,12.6),(-4.5,12.0)): n=9; R=lambda z,dy=0,q=1:[(1.35*q*math.cos(2*pi*i/n),y+dy+2.0*q*math.sin(2*pi*i/n),z) for i in range(n)]; loft([R(3.4),R(h-1.2,-.7)],L,None,e); loft([R(h-1.2,-.7,1.02),R(h,-.85,1.02)],K,None,e)
    box((4.2,13,2.2),G,e,(0,-1.5,4.4)); box((4.6,11,2.4),G,e,(0,-24,4.3)); tube((0,-15,3.2),(0,-15,4.4),1.3,1.3,D,e,8); [tube((x,-18.4,4.8),(x,-11.4,4.8),.30,.30,L,e,6) for x in (-1.3,-.65,0,.65,1.3)]
    tube((0,-22,5.5),(0,-21.6,14),.2,.1,D,e,4); guns=[]
    for y,z,s_ in ((36,6.5,1),(28.5,8.3,1),(-31.5,5.5,-1),(-41,2.9,-1)):
        if z==8.3: box((4.6,6,2.1),L,e,(0,27,7.2))
        t=empty('mount',e,(0,y,z)); loft([[(-1.7,1.5*s_,0),(1.7,1.5*s_,0),(1.7,-1.9*s_,0),(-1.7,-1.9*s_,0)],[(-1.45,1.0*s_,2.3),(1.45,1.0*s_,2.3),(1.5,-1.8*s_,2.4),(-1.5,-1.8*s_,2.4)]],[G,L],lambda p:1 if p.normal.z>.6 else 0,t); b=empty('b',t,(0,1.2*s_,1.3)); tube((0,0,0),(0,5.2*s_,0),.17,.12,D,b,6); guns.append((t,b,s_))
    if det:
        for s_ in (1,-1):
            loft([[(s_*4.6+a_,y,z) for a_,z in ((-.5,6.2),(.5,6.2),(0,5.5))] if 0 else [(s_*4.4-.8*k_,y,6.4),(s_*4.4+.8*k_,y,6.4),(s_*4.4,y,5.3+.3*(1-k_))] for y,k_ in ((-2.5,.2),(0,1),(2,1),(4.6,.2))],mat('#b9c0bf'),None,e)
            Q=[(s_*(w-.1),y,z) for y,w,z,_,_ in F]+[]; [tube(V(a_)+V((0,0,1.0)),V(b_)+V((0,0,1.0)),.045,.045,L,e,3) for a_,b_ in zip(Q,Q[1:])]; Q=[(s_*(w-.1),y,z) for y,w,z,_,_ in P[3:]]; [tube(V(a_)+V((0,0,1.0)),V(b_)+V((0,0,1.0)),.045,.045,L,e,3) for a_,b_ in zip(Q,Q[1:])]
        if num: [letters(num,2.6,mat('#e9e6da'),e,(s_*2.55,44.3,5.5),(pi/2-.05,0,s_*(pi/2+s_*0)+(.20*s_))) for s_ in (1,-1)]
        tube((0,-52,2.8),(0,-53.4,7.5),.07,.05,L,e,4)
    return e,guns
def ddwake(e,v=1.0,L=130,seed=2,col='#dcebee'):
    """bow wave and wake, children of the ship"""
    W=mat(col); rd=random.Random(seed)
    for s_ in (1,-1):
        loft([[(s_*.2,51,-.3),(s_*.9,51,-.3),(s_*.4,50.5,.9*v)],[(s_*2.0,43,-.3),(s_*3.6,43,-.3),(s_*2.8,43.5,.8*v)],[(s_*4.6,30,-.3),(s_*7.0,30,-.3),(s_*6.2,31,.5*v)],[(s_*6,14,-.3),(s_*9,14,-.3),(s_*8.4,15,.2*v)]],W,None,e)
        for i in range(34): y=16-i*5; o=ico(1,W,e,(s_*(8+(16-y)*.075+rd.uniform(-1,1)),y,.0),1,.2,(rd.uniform(.5,1.5),rd.uniform(1.6,3.4),.35),i+seed*50)
    for i in range(46):
        y=-52-rd.random()*L; ico(1,W,e,(rd.uniform(-4,4)*(1+(-52-y)*.006),y,.0),1,.2,(rd.uniform(.6,1.7),rd.uniform(1,3),.32),i+seed*90)
    S=[]
    for i in range(16): o=ico(1,W,e,sub=1,jit=.2,seed=i); S.append(o); s_=1 if i%2 else -1; ph=rd.random(); on(o,lambda t,o=o,s_=s_,ph=ph:(lambda k:(setattr(o,'location',(s_*(1.5+6*k),49-9*k,1.2+4.2*v*k*(1-k)*2.2)),setattr(o,'scale',(.55*(1-k)+.05,)*3)))((t*1.5+ph)%1))
def sail(e,x,y,yaw=0,v=0,rock=.012,seed=0):
    d=V((-math.sin(yaw),math.cos(yaw),0)); on(e,lambda t:(setattr(e,'location',V((x,y,0))+d*v*t),setattr(e,'rotation_euler',(.006*math.sin(t*1.3+seed),rock*math.sin(t*1.0+seed),yaw)))); return e
def flash(loc,ts,r=3.0,parent=None,col='#ffd98a',d=.11,seed=1):
    """gun flashes at times ts"""
    a=ico(r,mat(col,1.25),parent,loc,1,.35,(1.3,1.3,1),seed); b=ico(r*.6,mat('#fff6d8',1.3),parent,V(loc)+V((0,0,r*.1)),1,.2,(1,1,1),seed+1)
    for o in (a,b): o.visible_shadow=False; on(o,lambda t,o=o:setattr(o,'scale',(1,)*3 if any(0<=t-q<d for q in ts) else (.0001,)*3))
def streak(a,b,t0,dur,col='#ffb45a',r=.35,L=9):
    o=box((r,L,r),mat(col,1.25)); o.visible_shadow=False; o.rotation_mode='QUATERNION'; a,b=V(a),V(b); o.rotation_quaternion=(b-a).to_track_quat('Y','Z'); on(o,lambda t:(setattr(o,'location',a.lerp(b,max(0,min(1,(t-t0)/dur)))+V((0,0,14*math.sin(pi*max(0,min(1,(t-t0)/dur)))*(b-a).length/900))),setattr(o,'scale',(1,)*3 if 0<=t-t0<dur else (.0001,)*3)))
def spout(loc,t0,h=14,r=2.2,seed=1,col='#cfe0ea'):
    rd=random.Random(seed)
    for i in range(16):
        o=ico(1,mat(col),None,sub=1,jit=.2,seed=seed*30+i); k=i/15; a=rd.uniform(0,6.3); q=rd.uniform(.3,1)
        def fn(t,o=o,k=k,a=a,q=q):
            u=(t-t0)/1.5
            if u<=0 or u>=1: o.scale=(.0001,)*3; return
            z=h*k*4*u*(1-u)*1.0; s_=r*(.35+.5*(1-k))*(1 if u<.7 else (1-u)/.3); o.location=V(loc)+V((math.cos(a)*r*.5*q*(1+u*k*2),math.sin(a)*r*.5*q*(1+u*k*2),z)); o.scale=(s_,s_,s_*1.5)
        on(o,fn)
def lcvp(parent=None,crew=True):
    """wooden landing craft, 11 m, square ramp in the bow. Bow +Y, floats with z=0 at the waterline"""
    e=empty('lcvp',parent); G,D,L=mat('#7f8a86'),mat('#5f6a68'),mat('#98a29c'); 
    for s_ in (1,-1): loft([[(s_*1.62,y,1.55 if y<4 else 1.75),(s_*1.45,y,1.55 if y<4 else 1.75),(s_*1.30,yb,-.5),(s_*1.45,yb,-.5)] for y,yb in ((-5.4,-5.2),(0,0),(3.6,3.2),(5.4,4.2))],G,None,e); quads([((s_*1.635,y,.85),(0,.05,0),(0,0,.68)) for y in range(-5,5)],D,e)
    loft([[(-1.5,4.2,-.5),(1.5,4.2,-.5),(1.5,4.3,-.35),(-1.5,4.3,-.35)],[(-1.55,5.45,1.85),(1.55,5.45,1.85),(1.55,5.3,1.9),(-1.55,5.3,1.9)]],L,None,e); quads([((x,5.0+.0,.75),(.05,0,0),(0,.58,1.08)) for x in (-1.0,-.35,.35,1.0)],D,e); box((3.1,.12,2.0),G,e,(0,-5.3,.55)); box((3.0,10,.1),D,e,(0,-.6,.0)); box((1.3,1.6,.9),L,e,(0,-3.6,.5)); box((1.0,.1,1.0),G,e,(-.75,-2.4,1.2)); tube((-1.4,-5.2,1.5),(-1.4,-5.2,3.6),.04,.03,D,e,4); return e
def marine43(loc,rot=0,parent=None,i=0,helm=True,h=1.76):
    J=fig('#7d8a6a','#74805f',('#d79c74','#e0ae88')[i%2],('#3a281c','#8a6a42')[i%2],None,None,parent,loc,rot,h); helmet(J['head'],'m1') if helm else None; [box((.045,.025,.46),mat('#a89a6c'),J['body'],(s_*.10,.142,.25),(.05,0,0)) for s_ in (1,-1)]; box((.40,.30,.05),mat('#a89a6c'),J['body'],(0,0,0)); return J
def tar(loc,rot=0,parent=None,i=0,hat='gob',h=1.76):
    """sailor in dungarees. hat: gob, helm or None"""
    J=fig(CHAM,DUNG,(SK_,'#c98f68','#e0ae88')[i%3],(HR_,'#2e2018','#8a6a42')[i%3],None,None,parent,loc,rot,h); lib('isom').gob(J['head'],.055,.90) if hat=='gob' else (helmet(J['head'],'m1',col='#6b7682') if hat=='helm' else None); return J
# ---------------------------------------------------------------- looks
NOONS=dict(sun=(.35,.62,.60),sunc='#fff0c6',sunp=2.7,amb_up='#a9d2ea',amb_dn='#5f8a96',fog='#cfe9ea',fogd=420,sky_top='#2f86cf',sky_hor='#e6f3e4',sky_bot='#a9d6dc')
NITE=dict(sun=(.45,-.45,.6),sunc='#a9c0ff',sunp=2.0,amb_up='#6880c8',amb_dn='#3f4c7c',fog='#2b3a6b',fogd=900,sky_top='#0f1a40',sky_hor='#3d5290',sky_bot='#2b3a6b',ao=2)
NSEA=('#2c5a86','#356895','#254e78')
BURN=dict(sun=(-.5,-.4,.45),sunc='#ffb06a',sunp=1.9,amb_up='#4f5a94',amb_dn='#5a3f4c',fog='#3d3a62',fogd=800,sky_top='#141b40',sky_hor='#6a4c68',sky_bot='#3d3a62',ao=2)
def stars(n=60,seed=3,y=700,z=(40,620),x=430):
    rd=random.Random(seed); [quads([((rd.uniform(-x,x),y,rd.uniform(*z)),(1.1*k,0,0),(0,0,1.1*k))],mat('#dfe8ff',1,1,False)) for k in [rd.uniform(.6,1.3) for _ in range(n)]]
def cone_isle(x,y,r,h,col='#1c2b4c',seed=1): rd=random.Random(seed); n=14; return loft([[(x+r*k*math.cos(2*pi*i/n)*rd.uniform(.88,1.1),y+r*k*math.sin(2*pi*i/n)*rd.uniform(.88,1.1),z*h*rd.uniform(.95,1.05)) for i in range(n)] for k,z in ((1,-.01),(.82,.22),(.55,.58),(.28,.88),(.08,1))],mat(col),None)
# ---------------------------------------------------------------- shots
def s01():   # the waterline: him, and two fins
    s=reset(NOONS); swell(); sund((.25,1,.42),700,34); glints((-7,9),(5,60),60,2)
    swimmer((0,0),.55,look=lambda t:(.05,0,-.35+.55*ease((t-.9)/.7))); foam(0,0,.62)
    F=lambda x0,y0,vx,vy,z:(lambda t:(x0+vx*t,y0+vy*t,z+float(H(x0+vx*t,y0+vy*t,t))))
    shark(F(-2.0,2.9,.95,-.16,-.40),3.1,0); shark(F(2.9,4.9,-.85,-.10,-.36),2.9,2)
    return lambda t:aim(s.camera,V((-.75+.12*t,-3.5+.16*t,.72+.06*math.sin(t*1.6))),V((.12,1.2,-.08+.05*math.sin(t*1.3))),32,.012*math.sin(t*1.2))
def s02():   # straight up. Nothing in any direction
    s=reset({**NOONS,'sun':(.45,.25,.72),'fogd':900}); swell(a=.28,k=.07,S=700,n=110); swimmer((0,0),.4,a=.28); foam(0,0,.7,16,3,.28); glints((-22,22),(-14,40),70,5,s=.3,a=.28)
    return lambda t:(lambda k:aim(s.camera,V((.4,-3.6-9*k,2.6+27*k)),V((0,.6+2.6*k,-.2)),32,.10*k))(ease((t+.12)/3.6))
def s03():
    s=reset({**NOONS,'sun':(.5,.75,.42),'fog':'#dfe8e6','fogd':700,'sky_hor':'#f4efd4'}); terrain(2600,60,1.2,24,('#3f86a8','#4a93b4','#387a9c'),(0,-1300,-7),7); [cloud(50+i*14,i,None,(-420+i*210,-1500,150+40*(i%3)),n=5) for i in range(5)]
    G=mat('#8794a0'); box((3.2,.5,2.7),G,None,(-2.3,-3.6,1.1)); box((3.4,.8,.12),mat('#6f7c88'),None,(-2.3,-3.5,2.5)); quads([((-1.55,-3.34,1.5),(.02,0,0),(0,0,1.0)),((-2.6,-3.34,1.5),(.55,0,0),(0,0,.9))],mat('#6f7c88')); [tube((-.6,-2.6,z),(5,-2.6,z),.022,.022,mat('#c4ccd0'),None,5) for z in (1.0,.62,.26)]; [tube((x,-2.6,-1),(x,-2.6,1.0),.03,.03,mat('#c4ccd0'),None,5) for x in (-.5,1.3,3.1)]
    b,h=craigbust(); on(h,lambda t:setattr(h,'rotation_euler',(.015*math.sin(t*1.6),0,-.42+.46*ease((t-.35)/.9)))); on(b,lambda t:setattr(b,'location',(0,0,.62+.005*math.sin(t*2)))); lib('davis').gulls((4,-18,5.0),4,1,(-1.2,0,.1))
    return lambda t:aim(s.camera,V((.42-.10*t,2.78-.13*t,1.14)),V((.0,0,.97)),40,.01)
SHED=dict(sun=(.62,.35,.55),sunc='#ffe0a4',sunp=2.9,amb_up='#c4bccc',amb_dn='#9a8270',fog='#6a5648',fogd=0,sky_top='#6a5648',sky_hor='#6a5648',sky_bot='#4a3c34',ao=.3)
def clockw(par,loc,k=1,open_=False):
    e=empty('clk',par,loc); e.scale=(k,)*3; W=mat('#7a4a2e'); loft([[(-.17,-.07,0),(.17,-.07,0),(.17,.07,0),(-.17,.07,0)],[(-.17,-.07,.3),(.17,-.07,.3),(.17,.07,.3),(-.17,.07,.3)],[(-.05,-.07,.43),(.05,-.07,.43),(.05,.07,.43),(-.05,.07,.43)]],W,None,e); disc(e,(0,-.073,.21),(0,-1,0),.125,mat('#d9b46a'),16); disc(e,(0,-.076,.21),(0,-1,0),.11,mat('#f6efdc'),16); quads([((.10*math.sin(a),-.078,.21+.10*math.cos(a)),(.004,0,0),(0,0,.007)) for a in [i*pi/6 for i in range(12)]],mat('#2a2220'),e)
    hs=[empty('hand',e,(0,-.080-.002*i,.21)) for i in (0,1)]; [quads([((0,0,L/2),(.006,0,0),(0,0,L/2))],mat('#2a2220'),q) for q,L in zip(hs,(.06,.09))]; return e,hs
def boy(loc,rot=0,h=1.5,shirt='#b5523e',pants='#4f5a74',parent=None): return fig(shirt,pants,SK_,HR_,None,None,parent,loc,rot,h)
def s04():   # a bench by a window: a clock that starts again, a bicycle
    s=reset(SHED); W=mat('#b08a64'); W2=mat('#7a5a40'); box((9,.1,5),W,None,(0,2.3,2)); quads([((x,2.24,2),(.015,0,0),(0,0,2.5)) for x in [-4+.45*i for i in range(19)]],W2); box((9,9,.1),mat('#6f5640'),None,(0,0,-.05)); box((1.5,.12,1.2),mat('#efe6d2'),None,(.55,2.24,2.35)); quads([((.55,2.17,2.35),(.66,0,0),(0,0,.50))],mat('#cfe6ee',1)); quads([((.55,2.16,2.35),(.02,0,0),(0,0,.5)),((.55,2.16,2.35),(.66,0,0),(0,0,.02))],mat('#efe6d2'))
    box((3.4,.85,.09),mat('#a5784e'),None,(.3,1.45,.92)); [box((.1,.1,.9),W2,None,(x,1.2,.45)) for x in (-1.2,1.8)]
    c,hs=clockw(None,(.42,1.36,.97),1.35); on(hs[0],lambda t:setattr(hs[0],'rotation_euler',(0,2.1+.9*max(0,t-.8),0))); on(hs[1],lambda t:setattr(hs[1],'rotation_euler',(0,.6+10*max(0,t-.8),0)))
    c2,_=clockw(None,(1.25,1.62,.97),1.0); c2.rotation_euler=(0,0,-.3); rd=random.Random(3); [tube((x:=rd.uniform(-.5,1.5),y:=rd.uniform(1.12,1.3),.965),(x,y,.98),r:=rd.uniform(.03,.06),r,mat(rd.choice(('#d9b46a','#c79a4a','#b8b4a8'))),None,8) for _ in range(9)]
    bk=lib('isom').bicycle((-1.15,1.95,.42),1.35); bk.rotation_euler=(0,0,1.45); tube((-1.15,2.0,.0),(-1.15,2.0,.62),.03,.03,W2,None,4)
    J=boy((-.28,.72,0),-.42); pose(J,body=(-.20,0,0),head=(-.22,0,-.12)); on(J['body'],lambda t:(reach(J,'R',(.30,.52,.32+.012*math.sin(t*9)*(t<.8)),(1,-.4,-.6)),reach(J,'L',(-.02,.55,.20),(-1,-.4,-.6)))); [on(J[n],lambda t:None) for n in ('armL','armR','foreL','foreR')]
    lib('leavey').dust(36,((-1.5,1.8),(.2,2),(.8,2.8)),4,(.003,.008),('#ffe6b0','#ffd694'),(.03,.01,.02))
    return lambda t:aim(s.camera,V((1.15-.10*t,-1.45+.12*t,1.75)),V((.02,1.35,1.02)),34,.0)
def jalopy(loc,rot=0,col='#7d5a48',parent=None,wreck=True):
    """a boxy 1920s car long past running. nose +Y"""
    e=empty('jal',parent,loc,(0,0,rot)); C,R,K,G=mat(col),mat('#9a5f3e'),mat('#2a2624'),mat('#8aa6ac'); box((1.25,3.3,.16),K,e,(0,0,.55)); box((1.35,1.55,.75),C,e,(0,-.62,1.0)); box((1.4,1.65,.10),mat('#4a403a'),e,(0,-.62,2.02),(0,.03 if wreck else 0,0)); [box((.07,.07,.65),C,e,(sx*.64,y,1.7)) for sx in (1,-1) for y in (-1.35,-.6,.12)]; quads([((0,.17,1.68),(.6,0,0),(0,0,.28))],G,e); quads([((0,-1.41,1.72),(.35,0,0),(0,0,.2))],K,e)
    lid=empty('hood',e,(0,.20,1.32),(.95 if wreck else 0,0,0)); box((.95,1.15,.06),R if wreck else C,lid,(0,.58,0)); box((.9,1.15,.50),C if not wreck else mat('#6a4a3a'),e,(0,.78,.92)); box((.55,.7,.2),K,e,(0,.8,1.22)); box((.98,.10,.72),mat('#a8a49a'),e,(0,1.40,.98)); [ico(.15,mat('#c9c4b4'),e,(sx*.52,1.45,1.10),1,scale=(1,.7,1)) for sx in (1,-1)]
    for sx in (1,-1):
        for y in (1.05,-1.1):
            f=wreck and sx==1 and y>0; tube((sx*.70,y,.40-.10*f),(sx*.82,y,.40-.10*f),.40,.40,K,e,12); tube((sx*.825,y,.40-.10*f),(sx*.835,y,.40-.10*f),.24,.24,mat('#b08a5a'),e,10); loft([[(sx*.62,y+.55*math.cos(a),.36+.55*math.sin(a)) for a in (.1,.8,1.57,2.3,3.04)],[(sx*.92,y+.55*math.cos(a),.36+.55*math.sin(a)) for a in (.1,.8,1.57,2.3,3.04)]],R if wreck and y<0 else C,None,e) 
        box((.22,1.3,.05),K,e,(sx*.78,-.05,.48))
    return e
FARMY=dict(sun=(-.5,-.5,.55),sunc='#ffe2ac',sunp=2.8,amb_up='#a3bfe6',amb_dn='#90886a',fog='#eee2c0',fogd=230,sky_top='#5b9ad6',sky_hor='#f7e9c4',sky_bot='#d9d0a8',ao=.6)
def s04b():   # one dead car
    s=reset(FARMY); terrain(300,44,.25,14,('#8c9c52','#9aa85c','#7d8d48'),(0,70,-.2),4); box((9,6,4),mat('#a5584a'),None,(-4.6,17,2)); loft([[(-9.4,13.7,4),(.2,13.7,4),(.2,20.3,4),(-9.4,20.3,4)],[(-9.4,16.9,6.6),(.2,16.9,6.6),(.2,17.1,6.6),(-9.4,17.1,6.6)]],mat('#6a5a54'),None); box((2.4,.1,3),mat('#efe6d2'),None,(-3.4,13.95,1.5)); box((2.1,.12,2.8),mat('#7a4238'),None,(-3.4,13.92,1.4)); [tree((x,y,0),h,i,('#5f8a45','#6f9a4e','#527a3c','#c79a4a')) for i,(x,y,h) in enumerate(((5,20,8),(9,27,10),(-13,28,11),(2.5,34,10)))]; ridge(170,26,'#8fa3a4',3,700,60,0,-4)
    jalopy((.30,5.2,-.02),2.55); tallgrass(700,-3.2,3.6,2.6,9,.55,3,('#8fa04e','#a3b05c','#7f9044'),skip=lambda x,y:abs(x-.3)<1.0 and abs(y-5.2)<1.7 and random.random()<.85)
    J=boy((-1.25,3.6,0),-.85); on(J['body'],lambda t:(pose(J,body=(-.10-.06*math.sin(t*2),0,0),head=(.05,0,-.1)),reach(J,'L',(-.22,.10,-.02),(-1,-.8,-.2)),reach(J,'R',V((.24,.12,.0)).lerp(V((.16,.46,.40)),ease((t-.2)/.6)),(1,-.4,-.6)))); [on(J[n],lambda t:None) for n in ('head','armL','armR','foreL','foreR')]
    return lambda t:aim(s.camera,V((-1.0+.15*t,-1.5+.35*t,1.55)),V((.02,5.0,.62)),33,.0)
WINT=dict(sun=(-.55,-.45,.45),sunc='#ffe0b4',sunp=2.3,amb_up='#a6bae0',amb_dn='#8a8ca4',fog='#d9dde4',fogd=170,sky_top='#7f9ccc',sky_hor='#f4e2cc',sky_bot='#cfd6e2',ao=.6)
def s05():   # the post office
    s=reset(WINT); terrain(300,34,.10,16,('#e8edf5','#dde4ef','#f2f5fa'),(0,60,-.10),3); box((26,3.0,.08),mat('#c4bfb6'),None,(0,7.6,.02)); B,T_,G=mat('#a5604c'),mat('#ece3d0'),mat('#54707c'); e=empty('po',None,(0,10,0)); box((15,8,6.2),B,e,(0,4,3.1)); box((15.5,8.4,.6),T_,e,(0,4,6.3)); box((5.6,.9,5.4),T_,e,(0,-.15,2.7)); loft([[(-3.1,-.8,5.4),(3.1,-.8,5.4),(3.1,.5,5.4),(-3.1,.5,5.4)],[(-.1,-.8,6.9),(.1,-.8,6.9),(.1,.5,6.9),(-.1,.5,6.9)]],T_,None,e)
    [tube((x,-.95,.4),(x,-.95,4.6),.20,.17,mat('#f6efe0'),e,9) for x in (-2.3,-1.25,1.25,2.3)]; box((5.6,1.4,.4),T_,e,(0,-.7,.2)); box((3.4,.5,.2),T_,e,(0,-1.6,.10)); quads([((0,-.62,1.75),(.85,0,0),(0,0,1.35))],mat('#5a3a2c'),e); quads([((x,-.63,2.0),(.32,0,0),(0,0,.8)) for x in (-.42,.42)],mat('#f0c878',1),e); quads([((x,-.03,z),(.75,0,0),(0,0,1.05)) for x in (-5.9,-3.9,3.9,5.9) for z in (1.9,4.6)],G,e); quads([((x,-.05,z),(.04,0,0),(0,0,1.05)) for x in (-5.9,-3.9,3.9,5.9) for z in (1.9,4.6)],T_,e); letters('U.S. POST OFFICE',.52,mat('#4a3f3a'),e,(0,-.62,4.98))
    p=empty('poster',e,(1.95,-2.9,0)); [tube((sx*.5,.1,0),(sx*.5,0,2.0),.03,.03,mat('#4a3f3a'),p,4) for sx in (1,-1)]; box((1.25,.05,1.55),mat('#26396e'),p,(0,-.02,1.30)); letters('JOIN THE',.22,mat('#f4efe2'),p,(0,-.055,1.83)); letters('NAVY',.46,mat('#ffcf5a'),p,(0,-.055,1.42)); quads([((0,-.05,.88),(.48,0,0),(0,0,.03)),((0,-.05,.78),(.36,0,0),(0,0,.02))],mat('#c0463c'),p)
    tube((-4.6,7.9,0),(-4.6,7.9,8),.06,.05,mat('#e8e4da'),None,6); flag_us(None,(-4.6,7.9,6.2),2.4,1.35,wind=.8); [lib('fike').bare_tree(x,y,h,i) for i,(x,y,h) in enumerate(((-9,9,8),(9.4,10,9)))]
    J=fig('#6a5040','#4a5066',SK_,HR_,None,'#6a5040',loc=(0,0,0),h=1.72); loft([ring_z(-.26,.225,.175),ring_z(.02,.205,.155)],mat('#6a5040'),None,J['body']); lib('davis').march(J,lambda t:(-1.5+.32*t,3.9+1.0*t,.06),4.8,amp=.36); J['root'].rotation_euler=(0,0,-.32); lib('fike').snowfall(60,((-5,5),(2,12),(0,8)),2)
    return lambda t:aim(s.camera,V((-.9+.12*t,-1.7+.35*t,1.45)),V((.15,9,2.5)),31,.0)
def s06():   # no. Then yes
    I=lib('isom'); s=lib('leavey').desk({**I.LAMP}); box((4,3,.1),mat('#7a5638'),None,(0,3,-.05)); K=mat('#3a3a4a'); p=empty('form',None,(0,0,.006)); box((1.0,1.34,.006),mat('#f3ead2'),p); letters("PARENTS' CONSENT",.095,K,p,(0,.54,.0045),(0,0,0)); quads([((0,.38-.06*i,.004),(.40-.05*(i%3),0,0),(0,.0045,0)) for i in range(6)],mat('#9a948a'),p); quads([((0,y,.004),(.40,0,0),(0,.003,0)) for y in (-.16,-.42)],K,p)
    M=mat('#27407c'); segs=[]; W=lambda y,sd:[(lambda u:V((-.36+.62*u,y+.045*math.sin(u*25+sd)*(1-.55*u)+.018*math.sin(u*61+sd),.006)))(i/26) for i in range(27)]
    for q,(y,sd,t0,t1) in enumerate(((-.135,.4,1.18,1.62),(-.395,2.1,1.85,2.25))):
        P=W(y,sd)
        for i,(a,b) in enumerate(zip(P,P[1:])): d=b-a; o=box((d.length*1.15,.011,.002),M,p,(a+b)/2,(0,0,math.atan2(d.y,d.x))); segs.append((o,t0+(t1-t0)*i/26))
    f,fs=lib('leavey').hand(None,(0,0,.1),(-.35,0,.5),SK_,'#7a4a44',1.9); lib('leavey').grip(fs,.55); pn=empty('pen'); tube((0,0,0),(.17,-.27,.20),.012,.016,mat('#2a3a5a'),pn,6); g,gs=lib('leavey').hand(None,(0,0,.1),(-.12,0,-.35),SK_,'#5f7f96',1.95); lib('leavey').grip(gs,.12)
    def slide(t): k=ease((t-.25)/.45)*(1-ease((t-.78)/.32)); return V((0,.62*k,.006))
    def fn(t):
        p.location=slide(t); p.rotation_euler=(0,0,.05+.10*ease((t-.25)/.45)*(1-ease((t-.78)/.32)))
        q=ease((t-.70)/.30); g.location=p.location+V((-.20,-.50,.05))+V((-.55,-1.0,.4))*(q+1-ease((t+.25)/.45))
        i=2 if t>1.74 else 1; y,sd,t0,t1=((-.135,.4,1.18,1.62),(-.395,2.1,1.85,2.25))[i-1]; u=max(0,min(1,(t-t0)/(t1-t0))); w=V((-.36+.62*u,y+.045*math.sin(u*25+sd)*(1-.55*u)+.018*math.sin(u*61+sd),.006)); pt=p.matrix_world@w if 0 else V((w.x+p.location.x,w.y+p.location.y,.012)); r=ease((t-.72)/.40); lift=.05*max(0,math.sin(pi*max(0,min(1,(t-1.62)/.23)))); pt=pt+V((.5,-.9,.4))*(1-r)+V((0,0,lift)); pn.location=pt; f.location=pt+V((.17,-.30,.12))
    on(p,fn); [on(o,lambda t,o=o,a=a:setattr(o,'scale',(1,)*3 if t>a else (.0001,)*3)) for o,a in segs]; [on(o,lambda t:None) for o in (g,pn,f)]
    return lambda t:aim(s.camera,V((-.02,-1.05+.04*t,1.72-.08*t)),V((-.02,.02,.0)),37,.0)
# ---------------------------------------------------------------- the night
def s07():   # a line of ships in the dark
    s=reset({**NITE,'fogd':1500}); swell(NSEA,a=.6,lam=5,S=2600,k=.18,n=90,loc=(0,250)); stars(90,3,1500,(60,1200),900); cone_isle(-150,900,330,190,'#22335a'); ridge(1300,120,'#2c3f6c',4,2600,200,500,-5)
    for i in range(5): e,_=destroyer('485' if i==1 else None,('#53648a','#42527a','#657699'),det=i<3); ddwake(e,.6,90,i+1,'#8ea6cc'); sail(e,16+i*7,30+i*150,.045,9,seed=i)
    return lambda t:aim(s.camera,V((-46+4*t,-96+14*t,40-4*t)),V((21,120,0)),33,.0)
def s07b():   # men at the rail, looking at nothing
    s=reset({**NITE,'ao':0}); swell(NSEA,a=.5,lam=4,S=1500,k=.12,n=80,z=-6,loc=(0,60)); stars(70,5); cone_isle(130,640,190,105,'#22335a',2); G,L=mat('#4a5a80'),mat('#657699'); box((7,3.2,.12),G,None,(0,1.6,-.06)); [tube((-4,3.0,z),(4,3.0,z),.022,.022,L,None,5) for z in (1.02,.66,.30)]; [tube((x,3.0,0),(x,3.0,1.02),.03,.03,L,None,5) for x in (-1.9,-.2,1.5)]
    for i,(x,r_) in enumerate(((-.70,.16),(.06,-.12),(.80,.05))):
        J=tar((x,2.45+.1*(i%2),0),r_,None,i,'helm'); pose(J,body=(-.10,0,0),legL=.12,shinL=-.15); reach(J,'R',(.20,.46,.10),(1,-.4,-.7)); reach(J,'L',(-.20,.46,.10),(-1,-.4,-.7)); kapok(J['body'],'#7f8a94'); on(J['head'],lambda t,J=J,i=i:pose(J,head=(.02,0,(.5-.45*i)*math.sin(t*.8+i)*.6)))
    flash((-60,560,4),(1.15,1.62),9); flash((20,600,4),(1.4,),8,seed=5)
    return lambda t:aim(s.camera,V((.20-.08*t,-1.35+.14*t,1.95)),V((.06,6,1.05)),33,.01*math.sin(t*1.5))
def enemy(x,y,yaw=0,k=1.3,seed=1,ts=(),col=('#26345c','#1f2c50','#2e3d68')):
    e,_=destroyer(None,col,det=False); e.scale=(k,)*3; e.location=(x,y,0); e.rotation_euler=(0,0,yaw); [flash((sx,yy,9),[q for k_,q in enumerate(ts) if (k_+i)%2==0],6.5,e,seed=i+seed) for i,(sx,yy) in enumerate(((0,36),(0,-32),(0,28)))]; return e
def s08():   # at her bow
    s=reset({**NITE,'fogd':1300,'sunp':2.2}); swell(NSEA,a=.8,lam=4,S=1500,k=.22,n=100,loc=(0,120)); stars(80,3,1400,(60,1100),850); e,g=destroyer('485',('#6a7ba2','#52638c','#7f90b4')); ddwake(e,1.5,130,2,'#c3d6ec'); sail(e,0,0,0,17,.02); ts=(.5,1.05,1.55,1.95); [flash((0,s_*6.3,1.3),ts[i%2::2] if i<2 else (),1.7,t_,seed=i) for i,(t_,b,s_) in enumerate(g)]
    [enemy(-70+i*170,900+40*i,1.3,1.4,i,(.35,.9,1.35,1.8)) for i in range(3)]
    return lambda t:aim(s.camera,V((-23+2*t,86+15.5*t,5.0+1.2*math.sin(t*1.6))),V((1.5,34+17*t,8.6)),34,.02*math.sin(t*1.7))
def s08b():   # from above: one wake leaves the line
    s=reset({**NITE,'fogd':3800,'ao':0,'sunp':2.1}); swell(NSEA,a=.9,lam=7,S=1900,k=.34,n=110,loc=(0,300))
    for i in range(4): e,_=destroyer(None,('#7f90b8','#6172a0','#94a5cc'),det=False); ddwake(e,.6,120,i+1,'#b4c8e8'); sail(e,-88,-130+i*150,0,9,seed=i)
    e,_=destroyer(None,('#9fb0d6','#8092bc','#b9c8e8'),det=False); ddwake(e,1.2,60,9,'#eaf3ff'); e.scale=(1.15,)*3; sail(e,-44,112,-1.0,26); W=mat('#d4e4fa'); [ico(1,W,None,(-88+52*(i/40)**1.7,-20+138*(i/40)**.8,.1),1,.2,(2.4,2.4,.3),i) for i in range(40)]
    [enemy(94+16*(i%2),40+i*120,.1,1.2,i,(.2,.6,1.0,1.4,1.8)) for i in range(4)]
    return lambda t:aim(s.camera,V((-8+8*t,-70+10*t,345-14*t)),V((4+3*t,142,0)),33,.04)
def s09():   # the first one comes from their side
    h=at('s09',HIT1); s=reset({**NITE,'fogd':1300,'sunp':2.2}); swell(NSEA,a=.7,lam=4,S=1500,k=.2,n=100,loc=(0,60)); stars(70,3,1400,(60,1100),850); e,g=destroyer('485',('#6a7ba2','#52638c','#7f90b4')); ddwake(e,1.2,130,2,'#c3d6ec'); sail(e,0,0,-1.2,11,.02)
    [enemy(-190+i*150,760+30*i,1.5,1.5,i,(.35,.8,1.2,1.62)) for i in range(4)]; a=V((-150,740,16))
    [streak((-190+150*i,760,14),q,t0,.62,L=16,r=.7) for i,(q,t0) in enumerate((((-34,20,0),.30),((46,34,0),.75),((14,60,0),1.05)))]; [spout(q,t0+.6,h=17+3*i,seed=i+1) for i,(q,t0) in enumerate((((-34,20,0),.30),((46,34,0),.75),((14,60,0),1.05)))]
    P=V((24,9,8)); streak(a,P,h-.55,.55,'#ffd08a',.9,18); lib('pirga').blast(P,h,.95,(-.1,-1),1.1); lib('pirga').chunks(P,h,4,16,13,.8,('#52638c','#33415f','#7f90b4')); flash(P,(h,),2.6,seed=9,d=.05); lib('davis').flames((24,9,6),7,9,18,3,t0=h+.1,grow=.5)
    return lambda t:aim(s.camera,V((2+6*t,-70+3*t,10))+shake(t,1.2*math.exp(-(t-h)*3) if t>h else .06,12),V((14+5*t,20,8)),34,.0)
def s09b():   # the second from her own line
    h=at('s09b',HIT2); s=reset({**NITE,'fogd':1300,'sunp':2.2}); swell(NSEA,a=.7,lam=4,S=1500,k=.2,n=100,loc=(0,60)); stars(70,8,1400,(60,1100),850); cone_isle(330,1100,230,130,'#22335a',3); e,g=destroyer('485',('#6a7ba2','#52638c','#7f90b4')); ddwake(e,1.2,130,2,'#c3d6ec'); sail(e,30,0,1.25,11,.02)
    for i in range(4): q,_=destroyer(None,('#5d6d96','#4a5a82','#7081a8'),det=False); q.scale=(1.35,)*3; q.location=(-170+i*140,600+25*i,0); q.rotation_euler=(0,0,1.5); [flash((0,yy,9),((.12,.62) if (i+k)%2 else (.38,.95)),4.2,q,seed=i+k) for k,yy in enumerate((36,-32))]
    P=V((10,2,12)); streak((90,590,16),P,h-.5,.5,'#9fe8ff',.9,18); lib('pirga').blast(P,h,1.05,(-.1,-1),1.1); lib('pirga').chunks(P,h,7,16,14,.8,('#52638c','#33415f','#7f90b4')); flash(P,(h,),2.8,seed=9,d=.05); lib('davis').flames((-4,3,6),7,10,18,3); lib('davis').flames((10,2,8),8,10,18,4,t0=h+.1,grow=.4); streak((-60,590,14),(-40,30,0),.15,.6,'#9fe8ff',.7,16); spout((-40,30,0),.72,18,seed=4)
    return lambda t:aim(s.camera,V((-8-4*t,-68,9))+shake(t,1.4*math.exp(-(t-h)*3) if t>h else .06,12),V((3-4*t,20,9)),34,.0)
def pyre(e,big=1.0,seed=1):
    fl=lib('davis').flames; [fl(q,w*big,h*big,n,seed+i,parent=e) for i,(q,w,h,n) in enumerate((((0,27,8),7,11,22),((0,16,12),7,13,24),((0,4,7),6,10,20)))]; column((0,18,18),120*big,13*big,30,seed+3,('#231f2c','#2f2836','#3d3140'),(-.32,.0),.10,parent=e)
def s10():
    s=reset({**BURN,'fogd':1200}); swell(('#2f3f66','#3a466c','#27365a'),a=.6,lam=4,S=1500,k=.2,n=100,loc=(0,60),special=('#d9683a',lambda x,y,rd:abs(x)<34 and -46<y<4 and rd.random()<.34*(1-abs(x)/40))); stars(60,4,1400,(200,1200),850); e,_=destroyer('485',('#5a5f7e','#474c6a','#6f7492')); sail(e,-8,4,-1.35,5,.03); pyre(e,1.25); ddwake(e,.6,90,3,'#b9a9b0'); rd=random.Random(3)
    return lambda t:aim(s.camera,V((-20+5*t,-92+5*t,7.5)),V((2+4*t,8,19)),33,.0)
BELOW=dict(sun=(-.13,-.95,.24),sunc='#ffa869',sunp=3.0,amb_up='#a47c88',amb_dn='#6a5066',fog='#3a2432',fogd=0,sky_top='#2a1a26',sky_hor='#3a2432',sky_bot='#1c121a',ao=.3)
def hold_(look=BELOW):
    """a steel compartment: a doorway in the far wall at y=2, jammed with gear"""
    s=reset(look); W,W2,K,P=mat('#8a8f98'),mat('#6f747e'),mat('#33343c'),mat('#a8713f'); box((6,8,.1),mat('#5a5c66'),None,(0,0,-.05)); box((6,8,.1),W2,None,(0,0,2.75)); [box((.1,8,2.8),W,None,(sx*1.75,0,1.35)) for sx in (1,-1)]
    for sx in (1,-1): box((1.45,.14,2.8),W,None,(sx*1.25,2.0,1.35)); quads([((sx*(.62+.42*i),1.92,1.35),(.02,0,0),(0,0,1.35)) for i in range(3)],W2)
    box((1.1,.14,.65),W,None,(0,2.0,2.45)); box((1.1,.14,.25),W,None,(0,2.0,.12)); [tube((sx*.54,1.9,.25),(sx*.54,1.9,2.12),.035,.035,W2,None,6) for sx in (1,-1)]; tube((-.54,1.9,2.12),(.54,1.9,2.12),.035,.035,W2,None,6)
    [tube((x,-3,z),(x,1.95,z),r,r,m,None,7) for x,z,r,m in ((-1.45,2.45,.09,P),(-1.2,2.5,.05,W2),(1.4,2.4,.12,W2),(1.12,2.52,.06,P))]; [tube((sx*1.62,y,0),(sx*1.62,y,2.7),.05,.05,W2,None,5) for sx in (1,-1) for y in (-1,.6)]; box((.22,.12,.16),K,None,(-.95,1.88,2.25)); ico(.075,mat('#ff5a3a',1.2),None,(-.95,1.80,2.20),1)
    box((3.4,3,2.7),mat('#2a1c2a'),None,(0,5.2,1.35)); return s
def jam(live):
    """racks, pipes, a grating and shell cases across the door. live: the pieces come away one after another"""
    B=[]; C=[mat(c) for c in ('#8a8f98','#6f747e','#a8713f','#b89a52','#5f6672')]
    q=[((-.26,1.70,.60),(.40,.16,.62),0),((.27,1.70,.55),(.42,.18,.52),4),((.0,1.70,1.02),(1.0,.12,.16),2),((-.20,1.70,1.32),(.52,.14,.34),1),((.32,1.70,1.30),(.36,.16,.30),0),((.0,1.70,1.62),(1.06,.10,.14),2)]
    H_=[2.55,2.35,1.95,1.55,1.15,.70]
    for (c,sz,m),h in zip(q,H_): o=box(sz,C[m],None,c); B.append(rigid(o,[a/2 for a in sz],hold=h if live else 99,vel=(random.Random(h).uniform(-.5,.5),-1.5,.4),spin=(-2.2,.6,.4)))
    if live: simulate(B,3.8,0,[dict(t=h,pos=(c[0]*.9,2.0,c[2]),radius=.42,speed=2.6) for (c,sz,m),h in zip(q,H_)])
    return B
def trapped(live=False):
    out_=[]
    for i,(x,r_) in enumerate(((-.24,pi+.1),(.26,pi-.12))): J=tar((x,2.62+.25*i,.18),r_,None,i+1,None); out_.append(J); pose(J,body=(-.16,0,0),head=(.02,0,.1)); reach(J,'R',(.10,.50,.42),(1,-.4,-.6)); reach(J,'L',(-.16,.50,.55),(-1,-.4,-.6))
    return out_
def s10b():   # behind the jam: two faces
    s=hold_(); jam(False); M=trapped(); [on(J['body'],lambda t,J=J,i=i:(pose(J,body=(-.16+.03*math.sin(t*9+i),0,.03*math.sin(t*6+i))),reach(J,'R',(.10,.52+.05*math.sin(t*10+i),.44),(1,-.4,-.6)))) for i,J in enumerate(M)]; [on(J[n],lambda t:None) for J in M for n in ('armR','foreR')]; puffs((0,1.2,2.75),-.8,10,1.6,.0,('#5a4450','#6a505a','#4a3846'),3,(2,3.4),(.12,.3),0)
    return lambda t:aim(s.camera,V((-.45+.16*t,-.72+.20*t,1.62))+shake(t,.03,9),V((.02,2.2,1.30)),33,.05)
def s11():   # piece by piece
    s=hold_(); jam(True); M=trapped(); J=tar((-.62,1.02,0),-.52,None,0,None); wr=empty('wr',J['foreR'],(.0,.05,-.33),(.4,0,0)); tube((0,-.05,0),(0,.30,0),.016,.016,mat('#c4ccd0'),wr,5); box((.09,.07,.03),mat('#c4ccd0'),wr,(0,.33,0))
    Hh=(.70,1.15,1.55,1.95,2.35,2.55); Z=(.78,.55,.50,.25,.0,-.05); done=2.75
    def fn(t):
        i=min(5,sum(t>h for h in Hh)); z0=Z[max(0,i-1)]; z=z0+(Z[i]-z0)*ease((t-(Hh[i-1] if i else 0))/.18); u=min(1,abs(t-Hh[i])/.12) if t<Hh[-1] else 1; j=1-u; k=ease((t-done)/.35)
        pose(J,body=(-.18-.10*max(0,.6-z)-.10*j,0,-.10+.10*j),head=(-.05,0,-.15),legL=.25,shinL=-.35,legR=-.12,shinR=-.12); reach(J,'R',V((.30,.42-.16*j,max(.02,z-.10)+.05*math.sin(t*13)*(1-k))),(1,-.4,-.6)); reach(J,'L',V((.02,.46-.18*j,max(.04,z-.02))).lerp(V((.12,.52,.30)),k),(-1,-.4,-.6)); J['root'].location=(-.62-.42*k,1.02-.25*k,0)
        for m,(A,x0) in enumerate(zip(M,(-.05,.10))): a=ease((t-done-.05-.36*m)/.75); pose(A,body=(-.25-.35*math.sin(pi*a),0,0),legL=.9*math.sin(pi*a*1.6)*(a<1),shinL=-1.0*max(0,math.sin(pi*a*1.6))*(a<1)); A['root'].location=V(((-.24,.26)[m],2.62+.25*m,.18)).lerp(V((x0+.50,.75+.45*m,0)),a)
    on(J['body'],fn); [on(J[n],lambda t:None) for n in ('root','head','armL','armR','foreL','foreR')]; [on(A[n],lambda t:None) for A in M for n in ('root','body','legL','shinL')]
    puffs((0,1.0,2.85),-.8,12,1.6,.0,('#5a4450','#6a505a','#4a3846'),3,(2.6,4.6),(.12,.3),0); lib('leavey').dust(30,((-1.4,1.4),(-1,2),(0,2.4)),4,(.004,.010),('#ffb45a','#ff8a3a'),(.10,-.05,.25)); su=s.objects['sun']
    return lambda t:aim(s.camera,V((.62-.12*t,-1.75+.10*t,1.70))+shake(t,.02,7),V((-.03,1.9,1.02)),33,-.03)
def s12():   # over the side
    s=reset({**BURN,'fogd':700,'ao':0}); swell(('#2f3f66','#3a466c','#27365a'),a=.25,lam=1.4,S=700,k=.06,n=90,special=('#e07a40',lambda x,y,rd:-6<x<10 and 1<y<16 and rd.random()<.30)); G,L,D=mat('#4d4f6c'),mat('#6a6c8a'),mat('#383a54'); loft([[(-40,9.5,4.6),(40,8.0,4.6),(40,8.6,-1),(-40,10.1,-1)],[(-40,20,4.6),(40,20,4.6),(40,20,-1),(-40,20,-1)]],G,None); quads([((x,8.68-.019*x,2.2),(.03,0,0),(0,.0,2.4)) for x in range(-20,24,3)],D); [tube((-14,9.35,4.6+z),(1.4,9.05,4.6+z),.03,.03,L,None,4) for z in (.35,.7,1.05)]; [tube((x,9.1-.019*x,4.6),(x,9.1-.019*x,5.65),.035,.035,L,None,4) for x in (-8,-6,-4,-2,0,1.4)]
    fl=lib('davis').flames; fl((-7,15,4.6),7,9,26,2); fl((5.5,16,4.6),8,11,28,5); fl((0,19,5),9,13,24,8); column((-2,20,10),60,7,18,3,('#2b2330','#3a2d38','#4d3a42'),(-.3,0),.12,fire=False)
    J=fig(CHAM,DUNG,SK_,HR_,None,h=1.78); kapok(J['body']); t0=.42; tl=1.36
    def fn(t):
        k=max(0,(t-t0)); x,y,z=2.35-.15*k,8.45-1.7*k,4.62+1.25*k-4.9*k*k
        if t<t0: x,y,z=2.35,8.95-.5*ease(t/t0),4.62-.10*math.sin(pi*t/t0)
        J['root'].location=(x,y,z); J['root'].rotation_euler=(-.15*min(1,k*2),0,pi+.25); w=min(1,k*3); pose(J,legL=.15+.55*w,shinL=-.3-.5*w,legR=.05+.15*w,shinR=-.2-.55*w,body=(-.1,0,0)); reach(J,'R',(.30+.18*w,.22,.10+.55*w),(1,0,-.5)); reach(J,'L',(-.30-.18*w,.22,.10+.55*w),(-1,0,-.5))
    on(J['root'],fn); [on(J[n],lambda t:None) for n in ('body','legL','legR','shinL','shinR','armL','armR','foreL','foreR')]
    return lambda t:(lambda k:aim(s.camera,V((-1.1,-1.8,.85+.05*math.sin(t*2))),V((1.9,8.4,4.0-2.6*k)),39,.0))(ease((t-.5)/.9))
def subsurf(look,cols,emit,special=None,a=.2): return swell(cols,a=a,S=120,k=.16,n=70,emit=emit,special=special,chop=.7)
DEEPN=dict(sun=(.2,.3,-.9),sunc='#6f8ad0',sunp=.5,amb_up='#3a5a90',amb_dn='#26406c',fog='#0f2444',fogd=11,sky_top='#0f2444',sky_hor='#0f2444',sky_bot='#0a1830')
def s13():   # under water. Orange above, black below
    s=reset(DEEPN); subsurf(None,('#1d4470','#245080','#173a62'),.9,('#ff8f45',lambda x,y,rd:rd.random()<.62*math.exp(-((x+1.5)**2/30+(y-5)**2/42))))
    J=swimmer((0,0),.5,a=.2,look=lambda t:(.35,0,.2)); r=J['root']; dz=lambda t:-2.3*math.exp(-max(0,t)*1.25)*(1-math.exp(-t*7)) ; b0=lambda t:setattr(r,'location',r.location+V((0,0,dz(t)))); on(empty('tick'),b0)
    bubbles((0,0,.1),70,3,(.02,.085),1.0,(.75,.75,2.2),'#ffc08a',.8); bubbles((0,0,-.8),34,5,(.012,.04),1.2,(.4,.4,2.6),'#9ec4e0',.7)
    return lambda t:aim(s.camera,V((1.1-.12*t,-4.1+.12*t,-3.1+.18*t)),V((-.05,.4,-.95)),32,.05*math.sin(t*.9))
DAWN=dict(sun=(.10,.95,.16),sunc='#ffb878',sunp=2.7,amb_up='#8f9ad0',amb_dn='#5f5a88',fog='#f2b594',fogd=360,sky_top='#4a68b0',sky_hor='#ffd09a',sky_bot='#e8a890')
def s14():
    s=reset(DAWN); swell(('#40679c','#4c74a6','#375a8c'),a=.2); a,b=sund((.10,1,.02),760,40,'#ffe9b4','#ffb87a'); [on(o,lambda t,o=o,z=o.location.z:setattr(o.location,'z',z-34+34*t)) for o in (a,b)]; swimmer((0,0),-.25,look=lambda t:(.12,0,.0)); foam(0,0,.62,col='#ffe0c4'); glints((-3.5,5),(4,70),70,3,'#ffd9a0'); cone_isle(-235,900,170,84,'#8a7aa0',5); [cloud(46+i*12,i,None,(-330+i*230,1500,150+36*(i%2)),mat('#f7b79a'),n=5) for i in range(4)]
    return lambda t:aim(s.camera,V((-.35+.08*t,-3.7+.10*t,.80+.04*math.sin(t*1.7))),V((.06,2,-.06)),32,.01*math.sin(t*1.3))
def s14b():   # the heat
    s=reset({**NOONS,'sun':(.42,.55,.70),'sunc':'#ffe6a8','sunp':3.0,'fog':'#e6e9d4','sky_hor':'#f6f0d0','sky_top':'#4f9ad4'}); swell(a=.12,loc=(0,-2)); J=swimmer((0,0),0,.12,burn=True,deep=1.28,kick=.6,look=lambda t:(-.05+.10*math.sin(t*1.2),.08,.18-.10*t)); foam(0,0,.62,a=.12); glints((-6,6),(-50,-3),50,4,a=.12)
    hd=J['head']; box((.10,.02,.016),mat('#a8503c'),hd,(0,.128,-.052)); [box((.05,.02,.012),mat(HR_),hd,(sx*.047,.125,.040)) for sx in (1,-1)]
    return lambda t:aim(s.camera,V((.42-.08*t,2.15-.10*t,.62+.03*math.sin(t*1.5))),V((0,0,.02)),36,.0)
DEEPD=dict(sun=(.2,.35,.9),sunc='#d9fff4',sunp=1.5,amb_up='#6fc4d4',amb_dn='#1f6a86',fog='#1c7a98',fogd=17,sky_top='#1c7a98',sky_hor='#1c7a98',sky_bot='#0e4a66')
def s15():   # they come up out of the blue, and pass under his feet
    s=reset(DEEPD); o=subsurf(None,('#6fd0da','#8fe0e2','#54bccb','#c4f4ea'),.95); o.visible_shadow=False; swimmer((0,0),.4,kick=.25,look=lambda t:(-.35,0,.3)); A=lib('anderson-james'); [A.beam((x,y,.1),(x-1.2,y-2.6,-9),.18,.7,.12,'#d4fff2') for x,y in ((-2.2,4),(1.2,6),(3.4,3.5),(-.4,8))]
    P=lambda c,vx,vy,vz,w:(lambda t:(c[0]+vx*t+.25*math.sin(t*1.1+w),c[1]+vy*t,c[2]+vz*t)); shark(P((-3.6,3.4,-2.9),2.05,-1.25,.12,0),3.2,0,'#486878','#a9c8c8'); shark(P((4.4,5.6,-2.2),-1.75,-.55,-.18,2),2.9,2,'#527282','#b4d0cc'); bubbles((0,0,.1),22,3,(.01,.035),.7,(.4,.4,2.0),'#dffaf4',.9)
    return lambda t:aim(s.camera,V((.7-.15*t,-4.6+.1*t,-4.3+.1*t)),V((-.05,.6,-1.75)),31,.03*math.sin(t*.8))
def s16():   # signature: nothing changes but the sun
    D_=T['s16'][1]-T['s16'][0]; s=reset({**NOONS,'sun':(.6,.6,.3),'sky_top':'#3f86cc','sky_hor':'#f6dcb4'}); swell(('#2f7ea6','#3a8db4','#277096')); J=swimmer((0,0),0,kick=1.3); foam(0,0,.62); glints((-6,6),(4,60),54,3); a,b=[disc(None,(0,0,0),(0,0,1),r_,mat(c_,e_,1,False),32) for r_,c_,e_ in ((46,'#ffd39c',1),(33,'#fff0c8',1.05))]; a.visible_shadow=b.visible_shadow=False; su=s.objects['sun']
    k=lambda t:max(0,min(1,t/D_)); d=lambda t:V((-.27+.54*k(t),1,.015+.215*math.sin(pi*(.04+.92*k(t))))).normalized()
    C=[(0,(1.0,.45,.20)),(.22,(1.0,.80,.52)),(.5,(1.0,.93,.76)),(.8,(1,.80,.50)),(1,(1.0,.60,.30))]
    def fn(t):
        u=k(t); q=d(t); a.location=q*768; b.location=q*760
        for o in (a,b): o.rotation_euler=(-q).to_track_quat('Z','Y').to_euler()
        su.rotation_quaternion=V((q.x*3,.45,max(.16,q.z*3.6))).to_track_quat('Z','Y')
        for (u0,c0),(u1,c1) in zip(C,C[1:]):
            if u0<=u<=u1: w=(u-u0)/(u1-u0); su.data.color=[p*(1-w)+r*w for p,r in zip(c0,c1)]; su.data.energy=1.7+1.4*math.sin(pi*min(1,u*1.05))
    on(su,fn); on(a,lambda t:None); on(b,lambda t:None); return lambda t:aim(s.camera,V((-.05,-4.3,.95)),V((-.02,2,-.10)),32,.0)
LATE=dict(sun=(-.55,-.35,.42),sunc='#ffd896',sunp=2.9,amb_up='#a3c0e4',amb_dn='#5f7f90',fog='#e6dcc0',fogd=420,sky_top='#3f86cc',sky_hor='#fbe6ba',sky_bot='#c9d0c0')
def crew(e,lean=0):
    M=[]
    for i,(x,y) in enumerate(((-.62,3.3),(.55,3.45))): J=marine43((x,y,.72),-.05+.1*i,e,i); M.append(J)
    J=tar((-.35,-3.0,.6),0,e,2); reach(J,'R',(.1,.4,.2),(1,-.4,-.6)); reach(J,'L',(-.2,.4,.2),(-1,-.4,-.6)); return M
def s17():   # a square bow
    s=reset(LATE); swell(a=.22); ridge(1500,150,'#8fa9ac',3,2600,200,-100,-6); e=lcvp(); M=crew(e); e.rotation_euler=(0,0,pi+.10); [reach(J,'L',(-.30,.40,.35),(-1,-.3,-.5)) for J in M]; J=M[0]; on(J['armR'],lambda t:reach(J,'R',(.42,.22,.80+.10*math.sin(t*8)),(1,-.2,-.3))); on(J['foreR'],lambda t:None); reach(M[1],'R',(.28,.44,.55),(1,-.3,-.5))
    on(e,lambda t:(setattr(e,'location',(.5-.15*t,17.5-3.2*t,.10+.14*math.sin(t*2.4))),setattr(e,'rotation_euler',(-.05+.03*math.sin(t*2.1),.03*math.sin(t*1.7),pi+.10)))); W=mat('#eef6f2')
    for i in range(26): o=ico(1,W,None,sub=1,jit=.2,seed=i); s_=1 if i%2 else -1; u=(i//2)/12; on(o,lambda t,o=o,s_=s_,u=u,i=i:(setattr(o,'location',(.5-.15*t+s_*(.5+1.9*u),17.5-3.2*t-5.0+4.5*u,.08+.12*math.sin(t*9+i))),setattr(o,'scale',(.38,.42,.24+.14*math.sin(t*8+i)))))
    swimmer((-.55,1.2),.05,.22,burn=True,look=lambda t:(.1,0,0)); foam(-.55,1.2,.6,a=.22)
    return lambda t:aim(s.camera,V((-1.05+.10*t,-2.5,.90+.06*math.sin(t*1.8))),V((.08,8,.55)),33,.015*math.sin(t*1.5))
def s17b():   # out
    s=reset(LATE); swell(a=.16); e=lcvp(); e.rotation_euler=(0,0,pi/2); e.location=(-.8,2.0,.12); M=[]
    lift=lambda t:ease((t-.35)/1.15)
    for i,x in enumerate((-.52,.48)): J=marine43((x,1.36,.80),pi+(.12 if i else -.12),None,i); M.append(J)
    S=fig(CHAM,DUNG,'#d9805f',HR_,None,loc=(0,-.05,-1.3),rot=pi,h=1.78); kapok(S['body']); S['root'].rotation_euler=(0,0,0)
    def fn(t):
        k=lift(t); S['root'].location=(0,.04+.22*k,-1.26+1.12*k+.02*math.sin(t*2)); pose(S,body=(-.05-.10*k,0,.03*math.sin(t*3)),head=(.18-.1*k,0,.1),legL=.1+.25*k,legR=.05,shinL=-.3,shinR=-.2); bpy.context.view_layer.update(); 
        for i,(J,sd,x) in enumerate(zip(M,('L','R'),(-.42,.42))):
            reach(S,sd,(x,.42,.78),(x*2,-.2,-.5)); pose(J,body=(-1.05+.45*k,0,0),head=(.35,0,0),legL=.12,legR=.25,shinL=-.2,shinR=-.25)
        bpy.context.view_layer.update()
        for i,(J,sd) in enumerate(zip(M,('foreL','foreR'))):
            hnd=S[sd].matrix_world@V((0,0,-.27)); iv=J['body'].matrix_world.inverted(); q=iv@hnd; reach(J,'R',q+V((.03,0,0)),(1,-.3,-.4)); reach(J,'L',q+V((-.04,.0,.03)),(-1,-.3,-.4))
    on(S['root'],fn); [on(S[n],lambda t:None) for n in ('body','head','legL','legR','armL','armR','foreL','foreR','shinL','shinR')]; [on(J[n],lambda t:None) for J in M for n in ('body','head','legL','legR','shinL','shinR','armL','armR','foreL','foreR')]
    foam(0,0,.6,18,a=.16); rd=random.Random(4)
    for i in range(20): o=ico(rd.uniform(.012,.028),mat('#eef8f6',.8),None,sub=1); x,y0,ph=rd.uniform(-.3,.3),rd.uniform(-.2,.2),rd.random(); on(o,lambda t,o=o,x=x,y0=y0,ph=ph:(lambda q:(setattr(o,'location',(x,y0,max(-.3,-.1+1.0*lift(t)-1.5*q*q))),setattr(o,'scale',(1,)*3 if t>.5 else (.0001,)*3)))((t*1.6+ph)%1))
    return lambda t:aim(s.camera,V((-1.35+.15*t,-3.5,1.15+.10*t)),V((.02,1.1,.92+.12*t)),32,.01*math.sin(t*1.6))
def s18():   # it hangs there, drying. Nothing else
    s=reset({**LATE,'sun':(-.5,-.45,.42),'sunc':'#ffd8a4','sky_hor':'#ffdcae','sky_top':'#5a80c0','fog':'#f0cfae'}); swell(('#4a7fa4','#568cb0','#3f7296'),a=.5,lam=4,S=1500,k=.12,n=80,z=-7,loc=(0,60)); sund((.22,1,.13),760,30); W=mat('#eceadf'); box((6,2,.12),mat('#a98a62'),None,(0,.4,-.06)); [tube((-4,1.2,z),(4,1.2,z),.026,.026,W,None,6) for z in (1.30,.86,.42)]; [tube((x,1.2,0),(x,1.2,1.30),.035,.035,W,None,6) for x in (-1.15,1.15)]
    j=empty('jk',None,(0,1.12,1.30)); k_=empty('b',j,(0,-.02,-.62)); kapok(k_); k_.rotation_euler=(0,0,pi); letters('U.S.N.',.075,mat('#4a4d42'),k_,(.13,.224,.435),(pi/2,0,pi)).visible_shadow=False; [tube((sx*.12,0,-.02),(sx*.05,0,.03),.02,.02,mat('#6f735c'),j,4) for sx in (1,-1)]; on(j,lambda t:setattr(j,'rotation_euler',(.03*math.sin(t*1.5),.05*math.sin(t*1.1),.10*math.sin(t*.8))))
    for i in range(5): o=ico(.014,mat('#eaf6f6',.9),None,sub=1); on(o,lambda t,o=o,i=i:(lambda q:setattr(o,'location',(-.16+.08*i,1.10,.74-1.6*q*q if q<.68 else -1)))((t*.7+i*.37)%1))
    return lambda t:aim(s.camera,V((-.35+.06*t,-1.35+.10*t,1.20)),V((0,1.2,.86)),35,.008*math.sin(t*1.1))
DOCK=dict(sun=(-.55,-.40,.50),sunc='#ffe0ae',sunp=2.8,amb_up='#a3bbe4',amb_dn='#8a8088',fog='#ecdcc4',fogd=700,sky_top='#5090d0',sky_hor='#fae6c4',sky_bot='#d9ccb4',ao=.6)
def s20():   # a new number on the bow, the same kind of ship
    s=reset(DOCK); terrain(1600,50,.7,20,('#3f7f9e','#4a8cab','#377292'),(0,600,-3.4),7); D=lib('davis'); box((30,300,4),mat('#b0a18c'),None,(-16.5,90,-1.55)); quads([((-16.5,y,.47),(15,0,0),(0,.05,0)) for y in range(-20,220,3)],mat('#968770')); [tube((-2.6,y,.4),(-2.6,y,1.15),.26,.22,mat('#3a3636'),None,8) for y in range(4,90,14)]; e,_=destroyer('639',('#8794a0','#6f7c88','#9fabb5')); sail(e,8.0,28,pi,0,.004); a,b=D.gangway((-3.4,6.5,.48),(2.5,21,4.0),1.5); d=b-a; L=d.length; d=d/L; yaw=math.atan2(-d.x,d.y)
    J=lib('isom').sailor((0,0,0),yaw,True,1.78,HR_); D.march(J,lambda t:a+d*(.8+1.3*t),4.7,0,arms=False,amp=.36); J['root'].rotation_euler=(0,0,yaw); reach(J,'R',(.28,.10,.52),(1,-.1,-.8)); pose(J,armL=.1,foreL=.25)
    [tar((x,y,.48),r_,None,i) for i,(x,y,r_) in enumerate(((-7,16,-1.2),(-8.2,18,-1.5),(-6,30,.4)))]; D.gulls((-3,48,13),4,2,(1.2,1,0)); [box((14,30,9),mat(c),None,(-28,40+i*46,4.5)) for i,c in enumerate(('#a5715c','#b98a6c','#96685a'))]
    return lambda t:aim(s.camera,V((-7.0+.25*t,-1.5+.55*t,2.2+.12*t)),V((1.6,24,5.8)),30,.0)
def s21():   # August 1943. The second one
    h=at('s21',HIT3); s=reset({**NITE,'fogd':1300,'sunp':2.2}); swell(NSEA,a=.4,lam=4,S=1500,k=.2,n=100,loc=(0,60)); stars(60,6,1400,(330,1200),850); ridge(760,105,'#2f3f6c',7,1500,140,0,-5); [quads([((x,640,8+i%3*5),(2.0,0,0),(0,0,1.1))],mat('#ffcf7a',1,1,False)) for i,x in enumerate((-190,-120,-30,60,150))]
    e,g=destroyer('639',('#6a7ba2','#52638c','#7f90b4')); sail(e,0,0,-1.35,3,.012); ddwake(e,.5,70,2,'#9fb6d6')
    for x,y,a0 in ((-120,500,.12),(110,520,-.1)): 
        q=empty('sl',None,(x,y,4)); o=obj('beam',[(-3,0,0),(3,0,0),(26,0,520),(-26,0,520)],[(0,1,2,3)],mat('#a9c0ea',.8,.16),None,q); o.visible_shadow=False; on(q,lambda t,q=q,a0=a0:setattr(q,'rotation_euler',(0,a0+.16*math.sin(t*1.1+a0*9),0)))
    rd=random.Random(5); [airburst((rd.uniform(-130,130),rd.uniform(330,470),rd.uniform(95,230)),.12+i*.24,7,i,cols=('#4a5478','#3d4768','#5a6488')) for i in range(9)]; [streak((-40+i*9,3,8),(-130+i*50,420,300),.15*i,.7,'#ffc46a',.4,8) for i in range(6)]
    P=V((3,.5,7)); bm=lib('isom').bomb(); bm.scale=(1.9,)*3; A=V((-46,60,96)); bm.rotation_mode='QUATERNION'; bm.rotation_quaternion=(P-A).to_track_quat('Y','Z'); on(bm,lambda t:(setattr(bm,'location',A.lerp(P,max(0,min(1,(t-h+.85)/.85))**1.25)),setattr(bm,'scale',(1.9,)*3 if h-.85<t<h else (.0001,)*3)))
    lib('pirga').blast(P,h,1.2,(-.1,-1),1.05); lib('pirga').chunks(P,h,4,18,14,.9,('#52638c','#33415f','#7f90b4')); flash(P,(h,),3.0,seed=9,d=.05); [spout((x,-8,0),h+.02,12,2.2,i+3) for i,x in enumerate((-6,12))]
    return lambda t:aim(s.camera,V((-7+3*t,-68+2*t,9))+shake(t,1.6*math.exp(-(t-h)*3) if t>h else .05,12),V((1,30,22-9*ease((t-h+1.0)/.9))),33,.0)
def s21b():   # from behind; only a shape in his arms
    s=reset(dict(sun=(.62,.55,.42),sunc='#c4d4ff',sunp=1.9,amb_up='#6478b8',amb_dn='#4c4c72',fog='#26345f',fogd=600,sky_top='#0f1a40',sky_hor='#43578f',sky_bot='#26345f')); swell(NSEA,a=.4,lam=4,S=1500,k=.12,n=80,z=-4.2,loc=(0,60)); stars(60,9); G,L=mat('#4a5674'),mat('#6a7898'); box((9,5,.12),G,None,(0,1.2,-.06)); [tube((-5,3.2,z),(5,3.2,z),.022,.022,L,None,5) for z in (1.02,.66,.30)]; [tube((x,3.2,0),(x,3.2,1.02),.03,.03,L,None,5) for x in (-2.0,.1,2.2)]
    J=tar((0,1.55,0),0,None,0,None); pose(J,legL=(1.55,0,.55),legR=(1.55,0,-.55),shinL=-1.9,shinR=-1.9,body=(-.34,0,.06),head=(-.55,0,.22)); J['root'].location=(0,1.55,-.76); reach(J,'R',(.30,.36,.12),(1,-.4,-.6)); reach(J,'L',(-.30,.34,.18),(-1,-.4,-.6)); on(J['body'],lambda t:pose(J,body=(-.34+.02*math.sin(t*2),0,.06+.03*math.sin(t*1.1)),head=(-.55,0,.22)))
    B=mat('#a9b6d4'); loft([[(x,1.92+w*math.cos(a),z+w*.8*math.sin(a)) for a in [2*pi*i/8 for i in range(8)]] for x,w,z in ((-.62,.13,.42),(-.25,.21,.36),(.2,.20,.30),(.62,.14,.20),(1.02,.09,.12))],B,None)
    lp_=empty('lamp',None,(1.35,2.1,0)); tube((0,0,0),(0,0,.05),.10,.10,L,lp_,8); tube((0,0,.05),(0,0,.24),.07,.07,mat('#ffc46a',1.2),lp_,8); tube((0,0,.24),(0,0,.30),.09,.05,L,lp_,8)
    return lambda t:aim(s.camera,V((-.35+.05*t,-2.15+.16*t,1.55)),V((.10,2.0,.42)),33,.0)
def s22():
    s=reset(dict(sun=(-.6,-.35,.32),sunc='#ffd8ac',sunp=2.1,amb_up='#94a4c4',amb_dn='#6f7488',fog='#c4c4cc',fogd=1900,sky_top='#6f88b4',sky_hor='#f0d4bc',sky_bot='#b4b8c4',ao=2)); swell(('#55748c','#62829a','#496880'),a=.7,lam=4,S=1700,k=.2,n=100,loc=(0,120)); vs=[(-900,820,-2),(900,860,-2),(900,900,62),(400,880,55),(60,860,66),(-300,850,50),(-900,840,64)]; obj('bluff',vs,[tuple(range(7))],mat('#8d9378')); quads([((0,815,1),(900,0,0),(0,22,0))],mat('#d4c4a0'))
    e,g=destroyer('639',('#7f8c98','#6a7682','#95a1ab')); sail(e,6,20,-1.42,4,.012); ddwake(e,.5,80,2,'#e4ecee'); K=((.30,1.25),(.45,1.55),(.80,1.85),(1.0,2.05))
    for i,((t_,b,s_),ts) in enumerate(zip(g,K)): t_.rotation_euler=(0,0,1.32 if s_>0 else -1.82); b.rotation_euler=(.12*s_,0,0); flash((0,s_*7.4,1.9),ts,3.4,t_,seed=i); on(b,lambda t,b=b,ts=ts,s_=s_:setattr(b,'location',(0,(1.2-sum(.9*math.exp(-(t-q)*6) for q in ts if t>q))*s_,1.3)))
    q=0
    for ts in K:
        for a in ts: q+=1; x=-190+(q*83)%380; pixel_fx('explosions/dirt-explosion',(x,812,6),5.0,t0=a+.35,face=(0,-1),speed=.9); 
    [column((-210+i*150,850,50),150,16,14,i+2,('#6a6668','#7f7a7a','#94908e'),(.4,0),.06,fire=False) for i in range(3)]
    for i in range(6): b=lcvp(); b.location=(-120+i*46,190+38*(i%3),0); b.rotation_euler=(0,0,.05); on(b,lambda t,b=b,i=i,y=190+38*(i%3):setattr(b,'location',(-120+i*46,y+5*t,.2*math.sin(t*2+i)))); [ico(1,mat('#eef4f2'),b,(sx*.8,-6-k*2.4,-.1),1,.2,(.8+.2*k,1.3,.3),k) for k in range(4) for sx in (1,-1)]
    return lambda t:aim(s.camera,V((14+4*t,-58+2*t,14)),V((27+2*t,60,8)),33,.0)
HOMEL=dict(sun=(-.5,-.5,.42),sunc='#ffd9a0',sunp=2.7,amb_up='#a3b4da',amb_dn='#94826e',fog='#efd9b8',fogd=420,sky_top='#6a98cc',sky_hor='#fae3bc',sky_bot='#d9ccb0',ao=.6)
AUT=('#c98a3a','#b5602f','#d9a548','#a8934a')
def river(s,y=60):
    quads([((0,y+90,-7.0),(900,0,0),(0,90,0))],mat('#7fa4bc')); ridge(y+330,130,'#8f8a86',5,1500,150,-60,-14); ridge(y+430,190,'#a3a0a8',8,1700,170,120,-14)
def s23():   # home, above the river
    s=reset(HOMEL); river(s); vs=[(-200,-20,-.02),(200,-20,-.02),(200,30,-.02),(-200,30,-.02),(200,58,-7.4),(-200,58,-7.4)]; obj('lawn',vs,[(0,1,2,3),(3,2,4,5)],mat('#97994f')); box((90,1.5,.04),mat('#cdb892'),None,(0,5.0,.0)); A=lib('anderson-james'); A.house((6.0,13.5,0),-.18,'#e6dcc0','#7a5a52'); [tree((x,y,-.1),h,i,AUT) for i,(x,y,h) in enumerate(((-6.5,17,10),(-11,24,11),(14,22,12),(.0,27,9)))]; A.falling(28,((-6,6),(2,14),(0,8)),5,('#c98a3a','#b5602f','#d9a548'),.7,.06); [box((.09,.05,.9),mat('#f4efe2'),None,(-7+i*.36,7.2,.45)) for i in range(24)]; box((8.6,.05,.08),mat('#f4efe2'),None,(-2.8,7.2,.68))
    J=lib('isom').sailor((0,0,0),-pi/2,True,1.8,HR_); lib('davis').march(J,lambda t:(-2.0+1.35*t,4.6,.03),4.9,arms=False,amp=.38); J['root'].rotation_euler=(0,0,-pi/2-.0); reach(J,'R',(.28,.10,.52),(1,-.1,-.8)); pose(J,armL=.1,foreL=.25)
    return lambda t:aim(s.camera,V((-.9+.9*t,-2.6,1.55)),V((.35+.75*t,8,1.75)),32,.0)
def auto(loc,rot,col):
    """rounded car of the 1940s, nose +Y"""
    e=empty('auto',None,loc,(0,0,rot)); C,G,K,S=mat(col),mat('#8fb3c4'),mat('#231f20'),mat('#dfe0d8'); R=lambda y,w,z0,z1,c=.62:[(-w,y,z0),(w,y,z0),(w,y,z0+(z1-z0)*.6),(w*c,y,z1),(-w*c,y,z1),(-w,y,z0+(z1-z0)*.6)]
    loft([R(-2.35,.62,.42,.85),R(-1.9,.86,.32,1.05),R(-.9,.90,.30,1.08),R(.7,.90,.30,1.08),R(1.8,.74,.34,1.10),R(2.35,.46,.42,.92)],C,None,e); loft([R(-1.75,.60,1.0,1.10,.8),R(-1.0,.74,1.0,1.60,.78),R(.05,.74,1.0,1.62,.78),R(.75,.70,1.0,1.10,.8)],[C,G],lambda p:0 if p.normal.z>.72 else 1,e); [tube((sx*.74,y,1.06),(sx*.62,y*.9,1.58),.03,.03,C,e,4) for sx in (1,-1) for y in (-.95,-.25,.30)]
    for sx in (1,-1):
        for y in (1.45,-1.45): tube((sx*.72,y,.35),(sx*.90,y,.35),.35,.35,K,e,12); tube((sx*.905,y,.35),(sx*.915,y,.35),.19,.19,S,e,10); ico(.55,C,e,(sx*.72,y,.52),1,.0,(.42,1,.62))
        ico(.12,S,e,(sx*.60,2.18,.80),1,scale=(1,.6,1))
    [box((.60-.05*i,.03,.03),S,e,(0,2.38,.55+.08*i)) for i in range(5)]; [box((1.5,.10,.12),S,e,(0,y,.42)) for y in (2.48,-2.45)]; return e
def s24():   # his own lot
    s=reset({**HOMEL,'sun':(-.5,-.55,.55),'sunc':'#ffe8bc','fog':'#e9e2c8','sky_top':'#4f97d8'}); river(s,90); box((70,34,.06),mat('#b9ab92'),None,(0,13,-.05)); terrain(400,30,.2,18,('#8f9f52','#9cab5c','#83924a'),(0,130,-.4),3); g=empty('garage',None,(-.9,21,0)); box((9,6,3.6),mat('#ece4d0'),g,(0,3,1.8)); box((9.4,6.4,.3),mat('#a5483c'),g,(0,3,3.7)); [quads([((x,-.03,1.4),(1.35,0,0),(0,0,1.35))],mat(c),g) for x,c in ((-2.4,'#5a6a70'),(1.4,'#4a4644'))]; quads([((-2.4,-.05,.3+.5*i),(1.35,0,0),(0,0,.02)) for i in range(5)],mat('#7f8f94'),g); box((5.2,.2,1.0),mat('#26396e'),g,(0,-.1,4.4)); letters('USED CARS',.72,mat('#ffcf5a'),g,(0,-.22,4.4))
    auto((2.1,8.6,0),2.45,'#a8443a'); auto((4.3,11.2,0),2.45,'#4f8a8c'); auto((-3.4,11.5,0),2.55,'#d9b45a'); auto((-1.2,15.5,0),2.5,'#5a6a94'); [tree((x,y,0),h,i,('#5f8a45','#6f9a4e','#527a3c')) for i,(x,y,h) in enumerate(((9,26,10),(-13,30,11),(4,34,10)))]
    P=[(-6.5+13*i/22,9.5+1.5*math.sin(i*.3),4.9-.8*math.sin(pi*((i%11)/11))) for i in range(23)]; [tube(a,b,.012,.012,mat('#efe6d4'),None,3) for a,b in zip(P,P[1:])]
    for i,p in enumerate(P): o=obj('pen',[(-.16,0,0),(.16,0,0),(0,0,-.42)],[(0,1,2)],mat(('#d9483c','#ffcf5a','#f4efe2','#3f7fb4')[i%4]),None,None,p); on(o,lambda t,o=o,i=i:setattr(o,'rotation_euler',(.35*math.sin(t*4+i),0,.2*math.sin(t*3+i))))
    J=fig('#efe8d6','#5a5148',SK_,HR_,None,None,loc=(-.72,5.0,0),rot=-pi/2+.25,h=1.8); pose(J,body=(-.06,0,0)); B=fig('#7f93a8','#4a4f5e','#d79c74','#6a5a4e','fedora','#6a5a48',loc=(.27,5.25,0),rot=pi/2+.25,h=1.76)
    def sh(t): k=ease((t-.5)/.55); q=.03*math.sin(t*11)*(t>1.05)*(t<2.3); reach(J,'R',V((.28,.08,-.05)).lerp(V((.04,.50,.18+q)),k),(1,-.5,-.5)); reach(B,'R',V((.28,.08,-.05)).lerp(V((.04,.50,.18+q)),k),(1,-.5,-.5)); reach(J,'L',(-.30,.06,-.10),(-1,-.5,-.4)); reach(B,'L',(-.30,.06,-.10),(-1,-.5,-.4)); pose(J,head=(.02,0,.05*math.sin(t*1.4)))
    on(J['armR'],sh); [on(q[n],lambda t:None) for q in (J,B) for n in ('foreR','armL','foreL')]; on(B['armR'],lambda t:None); on(J['head'],lambda t:None)
    return lambda t:aim(s.camera,V((-1.0+.20*t,-.4+.18*t,1.70)),V((.15,9.5,1.75)),32,.0)
def s25():   # the first frame again. He is not in it
    s=reset({**NOONS,'sun':(.10,.80,.35),'sunc':'#ffd08c','amb_up':'#9fb4e0','amb_dn':'#6a7494','fog':'#f3cfa4','sky_top':'#4a7cc4','sky_hor':'#ffdca6','sky_bot':'#dcb8a4'}); swell(('#3a78a4','#4686b2','#316a94')); sund((.12,1,.16),760,36,'#fff0c4','#ffc98a'); glints((-5,7),(3,70),90,2,'#ffe4b0')
    return lambda t:aim(s.camera,V((-.75+.12*t,-3.5+.16*t,.72+.06*math.sin(t*1.6))),V((.12,1.2,-.08+.05*math.sin(t*1.3))),32,.012*math.sin(t*1.2))
def s26():   # dry land
    s=reset({**HOMEL,'sun':(.25,.80,.24),'sunc':'#ffbf7a','amb_up':'#9a9ccc','amb_dn':'#8a7268','fog':'#f4c79c','sky_top':'#5a6cb4','sky_hor':'#ffd8a0','sky_bot':'#f0c49a','fogd':520}); swell(('#7a94b4','#8aa3c0','#c79a94'),a=.05,lam=1.3,S=500,k=.10,n=80,z=-.9,loc=(0,40)); ridge(330,95,'#8a7a98',5,1100,110,-60,-4); ridge(470,150,'#a8909c',8,1500,130,140,-4); sund((.16,1,.17),760,30); q=mat('#a07c5a'); K=mat('#7a5c46')
    [box((2.3,.26,.07),q if i%3 else K,None,(0,-3.4+.29*i,0)) for i in range(38)]; [tube((sx*1.1,y,-2),(sx*1.1,y,.55),.09,.08,K,None,7) for sx in (1,-1) for y in (-.5,2.2,4.9,7.4)]; glints((-2,8),(12,90),50,4,'#ffe4b0',a=.05,lam=1.3)
    J=fig('#efe8d6','#5a5148',SK_,HR_,None,None,loc=(0,5.6,.035),rot=-.06,h=1.8); reach(J,'R',(.24,.06,-.06),(1,-.9,-.2)); reach(J,'L',(-.24,.06,-.06),(-1,-.9,-.2)); on(J['head'],lambda t:pose(J,head=(.04,0,-.10+.06*math.sin(t*.9)))); A=lib('anderson-james'); [A.bird(lambda t,i=i:(-7+1.6*t+i*1.1,30+i*2,7.5+.3*t+.5*i),i,.5,'#6a5a6a') for i in range(3)]
    return lambda t:aim(s.camera,V((.55,.55-1.1*ease(t/2.6),1.62+.18*ease(t/2.6))),V((.06,7,1.05)),32,.0)
COUNT_SHOTS=()
LABELS=[(0,3.0,['TRUE STORY'],285),(3.3,6.2,['OCTOBER 12, 1942','NEAR SAVO ISLAND'],285),(6.55,8.7,['WARREN CRAIG','U.S. NAVY'],1465),(8.95,12.6,['NEW WINDSOR, NEW YORK'],285),(18.85,23.1,['OCTOBER 11, 1942','OFF GUADALCANAL'],285),(23.4,25.3,['USS DUNCAN','DESTROYER, DD-485'],285),
 (58.7,61.0,['AUGUST 4, 1943','USS SHUBRICK, OFF SICILY'],285),(63.25,65.4,['JUNE 6, 1944','NORMANDY'],285),(65.65,67.2,['1945'],285),(73.0,75.0,['WARREN CRAIG','WATER TENDER 2ND CLASS'],1465)]
SOURCE=(72.95,'SOURCE: NATIONAL PURPLE HEART HONOR MISSION')
HITS=[(HIT1,2),(HIT2,2),(HIT3,2)]
FLASHES=[]
INSERTS=[(48.35,50.7,'number',dict(to=14,label='HOURS IN THE WATER',run=1.95))]
def _lean(f):   # same picture, less render time
    def g(): c=f(); lean(); return c
    return g
for _n in T:
    if _n not in ('s16',): globals()[_n]=_lean(globals()[_n])
