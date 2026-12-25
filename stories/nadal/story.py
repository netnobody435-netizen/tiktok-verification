"""Nadal: one creek bank, crossed three times."""
import random
from lp import *
SLUG='nadal'; FPS=30; END=75.5; PCT=67
VOICE='am_michael'; SPEED=1.13
SAY={'November 14th, 1965':'November fourteenth, nineteen sixty-five','Ia Drang':'Eeya Drang','Nadal':'Nah doll','X-Ray':'X ray'}
L=[
("s01","His men are pinned down in the open.",0.2),
("s01","He calls for smoke to hide them.",0.25),
("s02","There isn't any.",0.5),
("s03","November 14th, 1965. The Ia Drang Valley, Vietnam.",0.2),
("s04","Sixteen Hueys bring in the first wave.",0.3),
("s05","Captain Tony Nadal is 29, on his second tour.",0.2),
("s06","He asked to come back.",0.4),
("s07","By afternoon, he's fighting from a dry creek bed.",0.3),
("s08","Lieutenant Robert Taft is hit, out front.",0.25),
("s09","Nadal and his radio sergeant, Jack Gell, crawl out for him.",0.25),
("s10","Grenades land around them.",0.4),
("s11","They bring him back. Then they go out again, for another man.",0.5),
("s12","Then, a whole platoon is cut off.",0.25),
("s13","Who goes to get them?",0.5),
("s14","Nadal tells his men to fix bayonets.",0.2),
("s15","He's the first one over the bank.",0.35),
("s16","They don't get far.",0.35),
("s17","A machine gun cuts down the men beside him.",0.2),
("s17","Jack Gell is killed.",0.85),
("s18","His order is, nobody goes back until everybody comes back.",0.3),
("s19","But there's no smoke.",0.25),
("s20","Only white phosphorus. Shells of burning white smoke.",0.25),
("s21","They fire it in close.",1.5),
("s22","The guns go quiet.",0.3),
("s22","Not one of his men is hit.",0.4),
("s23","Behind that white wall, they carry each other back.",0.5),
("s24","The lost platoon held on all night. Help came the next day.",0.35),
("s25","Seventy-nine Americans died at X-Ray.",0.35),
("s26","Years later, Nadal still spoke of them.",0.179),
("s27","He was the first man over the bank.",0.3),
("s28","And the last man back.",1.0),
]
T={'s01':(0,3.77),'s02':(3.77,5.1),'s03':(5.1,7.2),'s03b':(7.2,9.95),'s04':(9.95,12.2),'s05':(12.2,15.7),'s06':(15.7,17.05),'s07':(17.05,20.15),'s08':(20.15,22.6),'s09':(22.6,26.8),'s10':(26.8,28.55),
   's11':(28.55,29.95),'s11b':(29.95,31.9),'s12':(31.9,33.8),'s13':(33.8,35.3),'s14':(35.3,36.75),'s14b':(36.75,37.85),'s15':(37.85,39.65),'s16':(39.65,41.0),'s17':(41.0,43.6),'s17b':(43.6,45.6),'s18':(45.6,47.5),'s18b':(47.5,49.35),'s19':(49.35,50.75),
   's20':(50.75,52.6),'s20b':(52.6,54.15),'s21':(54.15,56.9),'s22':(56.9,60.0),'s23':(60.0,63.05),'s24':(63.05,65.1),'s24b':(65.1,66.8),'s25':(66.8,69.35),'s26':(69.35,71.85),'s27':(71.85,73.75),'s28':(73.75,75.5)}
HIT1=27.25; HIT2=55.3
DAY=dict(sun=(-.55,-.5,.6),sunc='#ffedc8',sunp=2.8,amb_up='#a4bce0',amb_dn='#7f7250',fog='#e2d9b4',fogd=700,sky_top='#4f8fc8',sky_hor='#efe6c2',sky_bot='#d9cf9e',ao=.5)
FIGHT=dict(sun=(-.6,.45,.42),sunc='#ffd091',sunp=2.9,amb_up='#9a9fae',amb_dn='#7a6244',fog='#dcb988',fogd=150,sky_top='#7d8ca0',sky_hor='#f0cd98',sky_bot='#d9b684',ao=.4)
WHITE=dict(sun=(-.3,.5,.7),sunc='#fff6e4',sunp=1.9,amb_up='#cdd2d8',amb_dn='#a39d92',fog='#f1efe9',fogd=26,sky_top='#f3f2ee',sky_hor='#f1efe9',sky_bot='#e9e6dd',ao=.4)
NIGHT=dict(sun=(.4,.5,.6),sunc='#8fb0e8',sunp=1.0,amb_up='#3a4f86',amb_dn='#1f2540',fog='#26345c',fogd=120,sky_top='#0c1230',sky_hor='#34467a',sky_bot='#26345c',ao=.5)
DAWN=dict(sun=(.5,.75,.22),sunc='#ffc083',sunp=2.7,amb_up='#97a0cc',amb_dn='#8a6a5c',fog='#f2bd8c',fogd=260,sky_top='#5b7fb8',sky_hor='#ffcf98',sky_bot='#f2bd8c',ao=.5)
SK=('#c98f68','#d9a27c','#8a5a3c','#e0ae88','#b87f5a'); NAD='#cf9870'
OD,OD2,WEB='#5a6440','#525b3a','#6d6a48'
GR=('#c9b06c','#d8c07c','#b89c58','#a68f52')
_reset=reset
def reset(look):   # 2 samples: this film is mostly grass, which is slow. Faces get 3
    s=_reset(look); s.cycles.samples=SPP; return s
SPP=2
def bare(c):   # a colour without the contact-shadow ray: for grass, where it costs the most and shows the least
    k=('bare',c)
    if k not in MATS: q=LOOK.get('ao'); m0=MATS.pop((c,0,1,True),None); LOOK['ao']=0; MATS[k]=mat(c); MATS.pop((c,0,1,True)); LOOK['ao']=q; MATS.update({(c,0,1,True):m0} if m0 else {})
    return MATS[k]
# ---- ground
def spin(o,fn): ANIM.append((o,fn))
def lane(L):
    def f(x,y):
        for ax,ay,bx,by,r in L:
            dx,dy=bx-ax,by-ay; k=max(0,min(1,((x-ax)*dx+(y-ay)*dy)/(dx*dx+dy*dy+1e-6)))
            if (x-ax-dx*k)**2+(y-ay-dy*k)**2<r*r: return True
        return False
    return f
def low(L,z=lambda x,y:0,cols=None,n=0,h=.34):
    if L:
        f=lane(L); xs=[q for a in L for q in (a[0],a[2])]; ys=[q for a in L for q in (a[1],a[3])]; m=max(a[4] for a in L); blades(scatter(n or 260,min(xs)-m,max(xs)+m,min(ys)-m,max(ys)+m,9,lambda x,y:not f(x,y)),cols or GR,h,.06,9,z=z,per=5,lean=.8)
def blades(P,cols,h=1.2,w=.05,seed=1,z=lambda x,y:0,parent=None,lean=.35,per=7):
    """elephant grass: one mesh of tall triangles. P=[(x,y)] tuft centres"""
    rd=random.Random(seed); vs=[];fs=[];mi=[]
    for x,y in P:
        zz=z(x,y); k=rd.randrange(len(cols)); s=rd.uniform(.7,1.15)
        for j in range(per):
            a=rd.uniform(0,2*pi); r=rd.uniform(0,.16)*h; bx,by=x+r*math.cos(a),y+r*math.sin(a); q=rd.uniform(0,2*pi); hh=h*s*rd.uniform(.65,1.1); l=lean*hh*rd.uniform(.2,1); tx,ty=bx+l*math.cos(a)+.10*hh,by+l*math.sin(a); n=len(vs); c,d=math.cos(q)*w*h,math.sin(q)*w*h
            vs+=[(bx-c,by-d,zz-.05),(bx+c,by+d,zz-.05),((bx*.55+tx*.45)+c*.8,(by*.55+ty*.45)+d*.8,zz+hh*.6),((bx*.55+tx*.45)-c*.8,(by*.55+ty*.45)-d*.8,zz+hh*.6),(tx+.10*hh,ty,zz+hh)]
            fs+=[(n,n+1,n+2,n+3),(n+3,n+2,n+4)]; mi+=[k,k]
    me=bpy.data.meshes.new('grass'); me.from_pydata(vs,[],fs); [me.materials.append(bare(c)) for c in cols]
    for p,i in zip(me.polygons,mi): p.material_index=i
    o=bpy.data.objects.new('grass',me); bpy.context.scene.collection.objects.link(o); o.parent=parent; return o
def scatter(n,x0,x1,y0,y1,seed=1,skip=None):
    rd=random.Random(seed); o=[]
    while len(o)<n:
        x,y=rd.uniform(x0,x1),rd.uniform(y0,y1)
        if skip and skip(x,y): continue
        o.append((x,y))
    return o
def sway(P,h=1.25,seed=5,cols=GR,per=9,w=.05,z=lambda x,y:0,amt=.09):
    """big foreground tufts that move in the wind"""
    for i,(x,y) in enumerate(P):
        o=blades([(0,0)],[cols[i%len(cols)]],h*(.85+.3*((i*37)%10)/10),w,seed+i,per=per); o.location=(x,y,z(x,y)); spin(o,lambda t,o=o,i=i:setattr(o,'rotation_euler',(amt*.6*math.sin(t*1.9+i*1.3),amt*math.sin(t*2.3+i*.9)+.04,0)))
def ground(size,zf,cols=('#b79a5c','#c2a566','#ab8d52'),n=70,seed=3,loc=(0,0),jitter=.3):
    rd=random.Random(seed); vs=[];fs=[]
    for j in range(n+1):
        for i in range(n+1):
            x=loc[0]+(i/n-.5)*size+rd.uniform(-jitter,jitter)*size/n; y=loc[1]+(j/n-.5)*size+rd.uniform(-jitter,jitter)*size/n; vs.append((x,y,zf(x,y)))
    for j in range(n):
        for i in range(n): a=j*(n+1)+i; fs+=[(a,a+1,a+n+2),(a,a+n+2,a+n+1)] if (i+j)%2 else [(a,a+1,a+n+1),(a+1,a+n+2,a+n+1)]
    ms=[mat(c) for c in cols]; return obj('ground',vs,fs,ms,lambda p:rd.randrange(len(ms)))
def scrub(loc,h,seed): return tree(loc,h,seed,('#5f7340','#6d8148','#54683a','#7a8a50'))
def hills(y,h,col,seed=1,w=2600,x=0,z=-10,n=44):
    vs=[];fs=[]; rd=random.Random(seed)
    for i in range(n+1):
        u=i/n; q=h*(.55+.32*math.sin(u*7+seed)+.22*noise.noise(V((u*9+seed,seed*1.3,0)))+.05*rd.uniform(-1,1)); px=x+(u-.5)*w; vs+=[(px,y-h*2.6,z),(px+rd.uniform(-12,12),y-h*1.2,z+q*rd.uniform(.38,.52)),(px+rd.uniform(-12,12),y,z+q),(px,y+h,z)]
    for i in range(n):
        for k in range(3): a=i*4+k; b=a+4; fs+=[(a,b,b+1),(a,b+1,a+1)] if (i+k)%2 else [(a,b,a+1),(b,b+1,a+1)]
    return obj('hills',vs,fs,mat(col))
def wmat(c):
    k=('w',c)
    if k in MATS: return MATS[k]
    q=dict(LOOK); LOOK.update(amb_up='#ecebe8' if LOOK.get('fogd',0)<40 else '#d9d8d6',amb_dn='#dad7d3' if LOOK.get('fogd',0)<40 else '#b9b5b4',ao=0,fogd=LOOK.get('fogd',0)*(1.15 if LOOK.get('fogd',0)<40 else 2.2)); m=MATS.pop((c,0,1,True),None); w=mat(c); MATS.pop((c,0,1,True)); LOOK.clear(); LOOK.update(q); MATS[k]=w
    if m: MATS[(c,0,1,True)]=m
    return w
def anthill(x,y,h=2.2,seed=1,z=0):
    c=[mat('#9c6a48'),mat('#8f5f40'),mat('#a87552')]; rd=random.Random(seed)
    for i in range(5):
        a=i*1.3+seed; q=0 if i==0 else h*.26; k=1 if i==0 else rd.uniform(.4,.75); X,Y=x+q*math.cos(a),y+q*math.sin(a); r=h*.24*(1 if i==0 else .8); loft([[(X+px*rd.uniform(.85,1.15),Y+py*rd.uniform(.85,1.15),z+zz) for px,py,_ in ring_z(0,w,w,7)] for zz,w in ((-.2,r*1.5),(h*.3*k,r*1.1),(h*.7*k,r*.7),(h*k,r*.22))],c,lambda p,rd=rd:rd.randrange(3),None,'mound')
def treeline(y,x0,x1,n,seed=1,h=(7,11),depth=9,z=0):
    rd=random.Random(seed)
    for i in range(n): scrub((x0+(x1-x0)*(i+.5)/n+rd.uniform(-1,1),y+rd.uniform(0,depth),z),rd.uniform(*h)*rd.choice((.7,1,1.1)),seed*50+i)
    for i in range(int(n*1.6)): q=rd.uniform(1.1,2.3); ico(q,mat(rd.choice(('#5f7340','#54683a','#6d7a44'))),None,(x0+(x1-x0)*rd.random(),y+rd.uniform(-1,depth*.6),z+q*.35),1,.16,(1.3,1,.8),seed*90+i)
# ---- fire seen from far away: flashes in the trees, tracers. Never a person.
def flashes(P,seed=1,rate=9,on=lambda t:1,size=.6):
    for i,p in enumerate(P):
        o=ico(1,mat('#ffe9a0',1.25),None,sub=1,jit=.3,seed=i,scale=(1,1,1)); o.visible_shadow=False
        def fn(t,o=o,p=p,i=i):
            burst=noise.noise(V((t*1.5+i*7.3,seed,0)))>-.05; k=int(t*30)*rate//30; f=random.Random(k*131+i*17+seed).random()>.35
            o.location=p; o.scale=(size*(1.5 if f and burst and on(t) else .0001),)*3 if not(f and burst and on(t)) else (size,size,size*(.7+.5*random.Random(k+i).random()))
        ANIM.append((o,fn))
def tracers(src,dst,n=10,dur=.35,every=.16,seed=1,col='#b8ff8a',spread=2.5,L=2.2,w=.034,t0=0,t1=99):
    """streaks of light. enemy green, ours red"""
    rd=random.Random(seed)
    for i in range(n):
        a=V(src[i%len(src)]); b=V(dst)+V((rd.uniform(-1,1)*spread,rd.uniform(-1,1)*spread*.5,rd.uniform(-.35,.35)*spread)); d=(b-a); o=box((w,L,w),mat(col,1.3,1,False)); o.visible_shadow=False; o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Y','Z'); per=n*every; ph=i*every
        def fn(t,o=o,a=a,d=d,per=per,ph=ph):
            q=(t-ph)%per; k=q/dur; ok=0<=k<=1 and t0<=t-q and t-q<=t1; o.location=a+d*k if ok else (0,0,-900); o.scale=(1,1,1) if ok else (.0001,)*3
        ANIM.append((o,fn))
def dirt(loc,t0,seed=1,n=9,h=1.3,col=('#8f6d44','#a78253')):
    rd=random.Random(seed)
    for i in range(n):
        o=ico(rd.uniform(.03,.09),mat(rd.choice(col)),None,sub=1,jit=.2,seed=i); v=V((rd.uniform(-.7,.7),rd.uniform(-.7,.7),rd.uniform(2.2,4.4)*h**.5))
        ANIM.append((o,lambda t,o=o,v=v:(setattr(o,'location',V(loc)+v*max(0,t-t0)+V((0,0,-4.9))*max(0,t-t0)**2),setattr(o,'scale',(1,1,1) if 0<=t-t0<.9 else (.0001,)*3))))
# ---- soldiers, 1965
def m1(hd,z=.04,k=1.0,col='#6a7048',band=True):
    r=lambda zz,w,d,yo=0:[(x*k,(y+yo)*k,z+zz*k) for x,y,_ in ring_z(0,w,d,12)]; c=mat(col)
    loft([r(-.035,.182,.212,.006),r(-.02,.172,.198),r(.05,.166,.19),r(.12,.142,.163),r(.165,.09,.105),r(.182,.03,.035)],c,None,hd,'m1')
    if band: loft([r(-.004,.176,.202),r(.022,.176,.2)],mat('#4a4f34'),None,hd,'band')
def m16(parent=None,bayonet=False,loc=(0,0,0),rot=(0,0,0)):
    """M16, muzzle toward +Y, pistol grip at the origin"""
    e=empty('m16',parent,loc,rot); K,G=mat('#26282b'),mat('#34373a'); box((.036,.24,.062),K,e,(0,.06,.055)); box((.03,.06,.1),K,e,(0,-.01,-.02),(-.3,0,0)); box((.026,.058,.14),K,e,(0,.115,-.04),(.12,0,0))
    loft([[(-.018,-.06,.09),(.018,-.06,.09),(.018,-.06,.03),(-.018,-.06,.03)],[(-.02,-.31,.085),(.02,-.31,.085),(.02,-.31,-.055),(-.02,-.31,-.055)]],G,None,e)
    box((.02,.2,.018),K,e,(0,.05,.135)); 
    for y in (-.04,.14): box((.018,.02,.05),K,e,(0,y,.108))
    loft([[(-.03,.18,.03),(.03,.18,.03),(0,.18,.092)],[(-.022,.47,.036),(.022,.47,.036),(0,.47,.082)]],G,None,e); tube((0,.47,.06),(0,.68,.06),.010,.010,K,e,5); box((.012,.03,.07),K,e,(0,.49,.09)); tube((0,.68,.06),(0,.73,.06),.014,.014,K,e,5)
    if bayonet: loft([[(-.006,.60,.045),(.006,.60,.045),(.006,.60,.015),(-.006,.60,.015)],[(-.005,.86,.043),(.005,.86,.043),(.005,.86,.017),(-.005,.86,.017)],[(-.001,.93,.04),(.001,.93,.04),(.001,.93,.036),(-.001,.93,.036)]],mat('#c9d0d2'),None,e,'bayonet'); box((.03,.09,.036),K,e,(0,.57,.03))
    return e
def prc25(parent,loc=(0,-.25,.24),whip=.95):
    """AN/PRC-25 back radio: tall green box, tape antenna. handset is separate"""
    e=empty('radio',parent,loc); G=mat('#4c5636'); box((.28,.11,.40),G,e); box((.29,.12,.05),mat('#3e472d'),e,(0,0,.215)); box((.29,.118,.02),mat('#3e472d'),e,(0,0,-.05))
    for x in (-.08,.0,.08): tube((x,0,.24),(x,0,.27),.017,.017,mat('#2a2d2a'),e,6)
    tube((.11,0,.24),(.13,-.02,.24+whip),.007,.003,mat('#2f342a'),e,4); return e
def handset(parent=None,loc=(0,0,0),rot=(0,0,0),k=1):
    e=empty('handset',parent,loc,rot); e.scale=(k,)*3; K=mat('#2b2e2c'); box((.036,.032,.15),K,e); box((.05,.05,.052),K,e,(0,.018,.09)); box((.05,.05,.052),K,e,(0,.018,-.09)); return e
def cord(pts,parent=None,r=.007):
    for a,b in zip(pts,pts[1:]): tube(a,b,r,r,mat('#22241f'),parent,4)
def gi(loc=(0,0,0),rot=0,seed=0,radio=False,rifle=True,bay=False,skin=None,h=1.76,parent=None):
    J=fig(OD if seed%2 else OD2,OD2 if seed%2 else OD,skin or SK[seed%5],'#2b2018',None,OD if seed%2 else OD2,loc=loc,rot=rot,h=h,parent=parent); b=J['body']; W=mat(WEB)
    loft([ring_z(-.03,.2,.148),ring_z(.03,.2,.148)],W,None,b)
    for sx in (1,-1): box((.045,.012,.42),W,b,(sx*.11,.142,.25),(.03,0,0)); box((.085,.05,.12),W,b,(sx*.12,.155,.0)); box((.045,.012,.40),W,b,(sx*.10,-.145,.25))
    ico(.075,W,b,(.17,-.1,-.05),1,scale=(.8,.7,1.15)); m1(J['head'])
    if radio: J['radio']=prc25(b)
    else: box((.24,.13,.15),W,b,(0,-.2,.02))
    if rifle: J['rifle']=m16(b,bay)
    return J
def ports(J,at=(.10,.24,.14),rot=(.25,.35,.75)):
    """rifle across the chest, both hands on it"""
    r=J['rifle']; r.location=at; r.rotation_euler=rot; M=Matrix.LocRotScale(V(at),Euler(rot),None); reach(J,'R',M@V((0,-.01,-.02)),(1,-.2,-1)); reach(J,'L',M@V((0,.30,.03)),(-1,-.1,-1))
def aimed(J,at=(.10,.32,.44),rot=(0,0,0)): ports(J,at,rot)
def legs(J,rate=2.7,ph=0,amp=.85,lean=-.25,path=None,on=None):
    """running legs under a fixed upper body"""
    def fn(t):
        a=2*pi*rate*t/2+ph; s,c=math.sin(a),math.cos(a); pose(J,body=(lean,0,.05*s),legL=amp*s+.15,legR=-amp*s+.15,shinL=-.35-.75*max(0,c),shinR=-.35-.75*max(0,-c)); J['body'].location=(0,0,.95+.035*abs(c))
        if path: J['root'].location=path(t)
    J['head'].rotation_euler=(-lean*.9,0,0); ANIM.append((J['body'],fn)); [ANIM.append((J[n],lambda t:None)) for n in ('legL','legR','shinL','shinR','root')]
def kneel(J,lean=-.12,drop=.47): pose(J,legL=1.45,shinL=-1.5,legR=-.12,shinR=-1.45,body=lean); J['root'].location.z-=drop
def prone(J,yaw,z=.17,tilt=0):
    J['root'].rotation_euler=(-pi/2+.10+tilt,0,yaw); J['root'].location.z+=z; pose(J,legL=(.0,-.22,0),legR=(.0,.22,0),shinL=0,shinR=0,head=.95)
def poncho_litter(par,L=1.8):
    e=empty('poncho',par); loft([[(-.3,-L/2,.05),(.3,-L/2,.05),(.12,-L/2,.12),(-.12,-L/2,.12)],[(-.38,-.4,.0),(.38,-.4,.0),(.2,-.4,.24),(-.2,-.4,.24)],[(-.4,.3,.0),(.4,.3,.0),(.22,.3,.27),(-.22,.3,.27)],[(-.3,L/2,.05),(.3,L/2,.05),(.1,L/2,.14),(-.1,L/2,.14)]],mat('#48523a'),None,e); return e
def nadal(arms=(1,-1)):
    bpy.context.scene.cycles.samples=3; e=empty('nadal'); b,h=bust(e,OD,None,'#241b14',None,chev=0,skin=NAD,arms=arms); C=mat(WEB)
    for sx in (1,-1): box((.05,.014,.62),C,b,(sx*.2,.206,-.16),(.02,0,0)); box((.05,.014,.4),C,b,(sx*.2,-.2,-.05))
    m1(h,.30,1.13); 
    for sx in (1,-1): tube((sx*.165,.05,.28),(sx*.12,.10,.02),.008,.008,mat('#55583c'),h,4)
    return e,b,h
# ---- the Huey
def huey(name='huey',doors=True,gunner=True,text=True,seats=()):
    """UH-1D: nose +Y, skids at z=0, long cabin, big sliding doors pushed back, two-blade rotor. Returns (root, joints)"""
    r=empty(name); G,G2,K,GL,IN,SIL=mat('#4e5a38'),mat('#434d30'),mat('#22252a'),mat('#8fb6c4'),mat('#2c3127'),mat('#8d9189')
    # section points: floor half width, belly z, side top z, roof z
    def sec(y,w,zb,zs,zt,wt): return [(-w*.72,y,zb),(w*.72,y,zb),(w,y,zb+.28),(w,y,zs),(wt,y,zt),(-wt,y,zt),(-w,y,zs),(-w,y,zb+.28)]
    # nose: lower shell, chin glass, windscreen
    loft([sec(3.62,.34,.92,1.12,1.20,.24),sec(3.35,.78,.68,1.22,1.36,.60),sec(2.75,1.12,.56,1.30,1.42,.98),sec(2.05,1.25,.52,1.32,1.40,1.2)],[G,GL,G2],lambda p:1 if (p.center.z<.93 and p.center.y>2.6 and abs(p.center.x)>.2 and p.normal.z<.1 and p.normal.y>.1) else (0 if p.normal.z>-.5 else 2),r,'nose')
    loft([[(-.98,2.95,1.38),(.98,2.95,1.38),(.94,2.9,1.44),(-.94,2.9,1.44)],[(-1.17,1.7,1.36),(1.17,1.7,1.36),(1.0,1.95,2.34),(-1.0,1.95,2.34)]],GL,None,r,'windscreen')
    for x in (-.98,0,.98): tube((x,2.95,1.42),(x*1.0,1.97,2.34),.035,.035,G,r,4)
    # floor, roof, back wall, cabin posts; the side is open
    loft([sec(2.1,1.25,.52,.80,.86,1.2),sec(-1.3,1.25,.52,.80,.86,1.2)],[G,IN,G2],lambda p:1 if p.normal.z>.6 else (2 if p.normal.z<-.5 else 0),r,'floor')
    loft([[(-1.22,2.1,2.28),(1.22,2.1,2.28),(1.0,2.1,2.46),(-1.0,2.1,2.46)],[(-1.24,-1.35,2.28),(1.24,-1.35,2.28),(1.0,-1.35,2.52),(-1.0,-1.35,2.52)]],G,None,r,'roof')
    for sx in (1,-1):
        box((.06,1.0,.70),G,r,(sx*1.23,1.55,1.13)); quads([((sx*1.235,1.56,1.86),(0,.40,0),(0,0,.36))],GL,r); box((.07,.07,1.6),G,r,(sx*1.22,1.05,1.55)); box((.07,.07,1.0),G,r,(sx*1.2,2.02,1.85),(-.15,0,0)); box((.07,1.0,.06),G,r,(sx*1.23,1.55,2.25))
        box((.05,1.5,1.42),G,r,(sx*1.29,-1.95 if doors else -.2,1.56)); [quads([((sx*1.325,-1.95+dy,1.86),(0,.30,0),(0,0,.28))],GL,r) for dy in (-.36,.36)]
    box((2.4,.08,1.6),IN,r,(0,-1.3,1.55))
    # engine housing, exhaust, tail boom
    loft([[(-1.25,-1.3,.52),(1.25,-1.3,.52),(1.25,-1.3,2.3),(-1.25,-1.3,2.3)],[(-1.1,-2.5,.75),(1.1,-2.5,.75),(1.0,-2.5,2.2),(-1.0,-2.5,2.2)],[(-.42,-3.7,1.18),(.42,-3.7,1.18),(.42,-3.7,1.95),(-.42,-3.7,1.95)]],[G,G2],lambda p:1 if p.normal.z<-.4 else 0,r,'aft')
    loft([[(-.62,1.0,2.45),(.62,1.0,2.45),(.45,1.0,2.55),(-.45,1.0,2.55)],[(-.72,.3,2.45),(.72,.3,2.45),(.55,.3,3.02),(-.55,.3,3.02)],[(-.72,-1.6,2.4),(.72,-1.6,2.4),(.52,-1.6,3.0),(-.52,-1.6,3.0)],[(-.4,-2.9,2.05),(.4,-2.9,2.05),(.3,-2.9,2.5),(-.3,-2.9,2.5)]],[G,G2],None,r,'cowl')
    tube((0,-2.6,2.42),(0,-3.45,2.52),.24,.27,K,r,8)
    loft([ring(-3.5,.40,.42,1.58),ring(-6.2,.27,.29,1.78),ring(-8.6,.16,.18,1.95)],[G,G2],lambda p:1 if p.normal.z<-.5 else 0,r,'boom')
    loft([[(-.09,-8.0,1.95),(.09,-8.0,1.95),(.09,-8.75,1.85),(-.09,-8.75,1.85)],[(-.06,-8.85,3.35),(.06,-8.85,3.35),(.06,-9.45,3.35),(-.06,-9.45,3.35)]],G,None,r,'fin')
    for sx in (1,-1): box((1.15,.62,.07),G,r,(sx*.68,-6.6,1.82),(0,0,0))
    # skids
    for sx in (1,-1):
        tube((sx*1.28,2.35,.06),(sx*1.28,-1.35,.06),.05,.05,K,r,6); tube((sx*1.28,2.35,.06),(sx*1.28,2.85,.24),.05,.045,K,r,6)
        for y in (1.55,-.75): tube((sx*1.28,y,.07),(sx*.75,y,.60),.045,.045,K,r,5)
    # mast and rotors
    tube((0,0,2.9),(0,0,3.62),.09,.07,SIL,r,6); rot=empty('rotor',r,(0,0,3.62)); box((.34,.9,.12),SIL,rot); box((.10,2.6,.05),K,rot,(0,0,.16),(0,0,pi/2))
    for sg in (1,-1): box((.50,6.4,.045),K,rot,(0,sg*3.95,.0)); box((.50,.35,.05),mat('#d9b23c'),rot,(0,sg*7.0,.0))
    D=mat('#3a3d38',0,.11,False); dd=disc(r,(0,0,3.63),(0,0,1),7.15,D,40); dd.visible_shadow=False
    tr=empty('tailrotor',r,(.22,-9.05,3.15)); box((.03,.2,2.4),K,tr); td=disc(r,(.23,-9.05,3.15),(1,0,0),1.25,mat('#3a3d38',0,.18,False),20); td.visible_shadow=False
    ANIM.append((rot,lambda t:setattr(rot,'rotation_euler',(.0,.0,t*13.7)))); ANIM.append((tr,lambda t:setattr(tr,'rotation_euler',(t*19.1,0,0))))
    if text:
        for sx in (1,-1):
            c=bpy.data.curves.new('t','FONT'); c.body='UNITED STATES ARMY'; c.size=.26; c.align_x='CENTER'; o=bpy.data.objects.new('t',c); bpy.context.scene.collection.objects.link(o); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o); me.materials.clear(); me.materials.append(mat('#d9d6c4')); m=bpy.data.objects.new('mark',me); bpy.context.scene.collection.objects.link(m); m.parent=r; m.location=(sx*.385,-5.45,1.66); m.rotation_euler=(pi/2,0,sx*pi/2+sx*.052)
    for sx in (-1,1):   # two pilots
        p=empty('pilot',r,(sx*.55,1.75,1.05)); loft([ring_z(0,.2,.14),ring_z(.4,.23,.14),ring_z(.52,.1,.08)],mat(OD2),None,p); ico(.14,mat(SK[1]),p,(0,.02,.66),1); ico(.175,mat('#59623f'),p,(0,-.01,.72),2)
    if gunner:
        for sx in (1,-1):
            g=empty('dg',r,(sx*.95,-.95,.86)); loft([ring_z(.1,.2,.14),ring_z(.6,.23,.14),ring_z(.72,.1,.08)],mat(OD2),None,g); ico(.13,mat(SK[4]),g,(0,.02,.86),1); ico(.17,mat('#59623f'),g,(0,-.01,.92),2); q=empty('m60',r,(sx*1.4,-.9,1.42),(-.35,0,-sx*pi/2+sx*.35)); box((.07,.6,.1),K,q); tube((0,.3,.02),(0,.85,.02),.018,.018,K,q,5); tube((sx*1.35,-.9,.9),(sx*1.38,-.9,1.38),.03,.03,K,r,5)
    for x,y,s in seats:   # men in the open door, feet on the skid
        J=gi((x,y,.0),-pi/2 if x>0 else pi/2,s,parent=r); J['root'].location=(x,y,.02); pose(J,legL=1.35,legR=1.3,shinL=-1.2,shinR=-1.1,body=.02); ports(J)
    return r
def fly(r,path,att=lambda t:(0,0,0)): ANIM.append((r,lambda t:(setattr(r,'location',path(t)),setattr(r,'rotation_euler',att(t)))))
# ---- the creek bed. It runs along X. y<0 is ours, +y is toward the trees. The far bank top is at y=2.2, the floor at z=-1.15
def cz(x,y):
    m=.55*math.sin(x*.21)+.25*math.sin(x*.53+1); d=abs(y-m); k=max(0,min(1,(d-1.35)/.85)); return -1.15*(1-k*k*(3-2*k))+.06*noise.noise(V((x*.6,y*.6,0)))
def creek(look,far=62,trees=16,grass_=1900,near=True,fl=True,seed=1,size=150,on=lambda t:1,clear=(),h=1.25):
    s=reset(look); fine=[]
    rd=random.Random(seed); vs=[];fs=[]; xs=[-40+i*.8 for i in range(101)]; ys=[-15,-11,-7,-5,-3.6,-2.9,-2.5,-2.1,-1.7,-1.2,-.6,0,.6,1.2,1.7,2.1,2.5,2.9,3.6,5,7,11,15]
    for y in ys:
        for x in xs: X=x+rd.uniform(-.22,.22); Y=y+rd.uniform(-.08,.08); vs.append((X,Y,cz(X,Y)))
    n=len(xs)
    for j in range(len(ys)-1):
        for i in range(n-1): a=j*n+i; fs+=[(a,a+1,a+n+1),(a,a+n+1,a+n)] if (i+j)%2 else [(a,a+1,a+n),(a+1,a+n+1,a+n)]
    C=[mat(c) for c in ('#b79a5c','#c2a566','#a9774a','#98683f','#cdb98c','#bda679')]
    obj('creek',vs,fs,C,lambda p:(rd.randrange(2) if p.center.z>-.12 else 2+rd.randrange(2) if p.center.z>-1.0 else 4+rd.randrange(2)))
    for sg in (1,-1): ground(size,lambda x,y:-.02 if abs(y)>13 else -1.6,n=30,loc=(0,sg*(size/2+6)))
    for i in range(70): x=rd.uniform(-14,14); y=rd.uniform(-1.3,1.6); q=rd.uniform(.05,.2); ico(q,mat(rd.choice(('#a79a82','#8f8470','#bcae92'))),None,(x,y,cz(x,y)+q*.3),1,.2,(1.2,1,.7),i)
    blades(scatter(grass_,-24,24,2.5,far-6,seed,lambda x,y:rd.random()<(y/far)**.5*.75 or lane(clear)(x,y)),GR,h,.045,seed,z=cz,per=6)
    if near: blades(scatter(500,-16,16,-9,-2.7,seed+1,lane(clear)),GR,1.0,.045,seed+1,z=cz,per=6)
    low(clear,cz)
    treeline(far,-46,46,trees,seed,(8,12)); treeline(far+14,-60,60,trees,seed+3,(11,15)); hills(420,75,'#7f8a74',4,1300); anthill(-9,34,2.6,2); anthill(12,27,2.2,3)
    if fl: flashes([(-22,far-1,1.6),(-13,far-2,1.2),(-5,far-1,1.8),(3,far-2,1.3),(10,far-1,1.7),(19,far-2,1.4),(27,far-1,1.2)],seed,on=on,size=.75)
    return s
# ---- white phosphorus: a burst that throws arcs of burning white, then a wall of cloud
WH3=('#fbfaf6','#f3f0ea','#eae6df')
def wp(loc,t0,seed=1,k=1,streams=15,core=34,stay=9):
    rd=random.Random(seed)
    for i in range(core):
        o=ico(1,wmat(WH3[i%3]),None,sub=2,jit=.09,seed=seed*40+i); a=rd.uniform(0,2*pi); d=V((math.cos(a)*rd.uniform(.2,1),math.sin(a)*rd.uniform(.2,.7),rd.uniform(.1,1.5)))*2.6*k; q=rd.uniform(.55,1.15)*k; w=rd.uniform(-1,1)
        def fn(t,o=o,d=d,q=q,w=w):
            u=t-t0
            if u<=0 or u>stay: o.scale=(.0001,)*3; return
            o.location=V(loc)+d*out(u*1.6)*1.15+V((.25*u,0,q*.4+.45*u)); o.scale=(q*(.25+.95*out(u*1.5)+.10*u),)*3; o.rotation_euler=(w*u*.6,w*u*.4,w)
        ANIM.append((o,fn))
    for i in range(streams):
        a=rd.uniform(0,2*pi); v=V((math.cos(a)*rd.uniform(3,8),math.sin(a)*rd.uniform(2,6),rd.uniform(6,12)))*k**.5; g=V((0,0,-4.6)); n=9
        for j in range(n):
            u0=.10*(j+1); head=j==n-1; o=ico(1,mat('#fff7dc',1.15) if j>5 else wmat(WH3[j%2]),None,sub=1,jit=.12,seed=i*9+j); o.visible_shadow=False
            def fn(t,o=o,v=v,j=j,u0=u0):
                u=t-t0; age=u-u0
                if u<=0 or u>2.6: o.scale=(.0001,)*3; return
                q=max(0,u-(n-1-j)*.055) ; o.location=V(loc)+v*q*.62+g*q*q*.5+V((0,0,.5)); o.scale=(k*(.11+.035*(n-1-j)+.14*min(1,q))*(1 if u<1.7 else max(0,(2.6-u)/.9)),)*3
                if o.location.z<0: o.scale=(.0001,)*3
            ANIM.append((o,fn))
def wall(t0,x=(-16,16),y=(8,12),n=70,h=9,seed=2,grow=1.1,r=(1.6,3.2),start=0):
    rd=random.Random(seed)
    for i in range(n):
        px=rd.uniform(*x); py=rd.uniform(*y); pz=rd.random()**1.2*h; q=rd.uniform(*r); w=rd.uniform(-.5,.5); dl=pz/h*.7+rd.uniform(0,.25); o=ico(1,wmat(WH3[i%3]),None,sub=2,jit=.08,seed=seed*70+i,scale=(1.15,1,.9)); o.visible_shadow=False
        def fn(t,o=o,px=px,py=py,pz=pz,q=q,w=w,dl=dl):
            u=(t-t0-dl)/grow
            if u<=0: o.scale=(.0001,)*3; return
            m=out(u); o.location=(px+.35*(t-t0)+w*.5*math.sin(t*.8+w*9),py-.10*(t-t0),pz*(.4+.6*m)+.22*(t-t0)); o.scale=(q*(.15+.85*m)*(1+.03*math.sin(t*1.3+px)),)*3; o.rotation_euler=(w*.25*t,w*.2*t,w)
        ANIM.append((o,fn))
def fire_smoke(pts,seed=1,col=('#cdb692','#bda684','#d8c4a0')):
    """thin battle smoke far off, opaque facets"""
    for i,p in enumerate(pts): column(p,13,2.1,30,seed+i,col,lean=(.45,0),speed=.07,fire=False)
def field(look,far=60,trees=16,n=2300,fl=True,seed=2,keep=(),r=1.0,flash_on=lambda t:1,h=1.2,mtn=True,clear=()):
    """open elephant grass in front of the tree line. keep = spots where the grass is trodden down"""
    s=reset(look); ground(170,lambda x,y:-.02,n=46); rd=random.Random(seed); sk=lambda x,y:rd.random()<(max(0,y)/far)**.6*.7 or any((x-a)**2+(y-b)**2<r*r for a,b in keep) or lane(clear)(x,y); low(clear)
    blades(scatter(n,-22,22,-6,far-4,seed,sk),GR,h,.045,seed,per=6); blades(scatter(500,-9,9,-5,14,seed+5,sk),GR,h*.95,.04,seed+5,per=6)
    treeline(far,-46,46,trees,seed,(8,12)); treeline(far+14,-60,60,trees,seed+3,(11,15)); anthill(-10,33,2.6,2); anthill(13,28,2.2,3)
    if mtn: hills(460,80,'#7f8a74',4,1400)
    if fl: flashes([(-22,far-1,1.6),(-13,far-2,1.2),(-5,far-1,1.8),(3,far-2,1.3),(10,far-1,1.7),(19,far-2,1.4),(27,far-1,1.2)],seed,on=flash_on,size=.75)
    return s
def phone(J,k=1):
    """handset at the right ear"""
    reach(J,'R',(.20,.10,.70),(1,.3,-1)); h=handset(J['fore'+'R'],(0,.0,-.30),(.1,0,0)); return h
# ==== shots
def s01():
    s=field(FIGHT,keep=((1.7,1.4),(-2.6,2.4)),r=.85,far=52,clear=((.9,-5,.1,.2,1.15),(-.7,0,.3,0,.9))); fire_smoke([(-14,40,0),(9,44,0)])
    N=gi((.25,0,0),.12,1,rifle=False,skin=NAD); kneel(N,-.30); phone(N); reach(N,'L',(-.30,.34,.10),(-1,0,-.5))
    ANIM.append((N['head'],lambda t:setattr(N['head'],'rotation_euler',(.05,0,.30*math.sin(t*1.7+.5)))))
    R=gi((-.75,-.05,0),-.10,2,radio=True); kneel(R,-.62,.50); aimed(R,(.10,.34,.40),(.32,0,0)); cord([(-.35,-.10,1.05),(-.15,-.22,.82),(.15,-.12,.88),(.50,.12,1.16)])
    for i,(x,y,a) in enumerate(((1.75,1.5,.05),(-2.7,2.5,-.1),(3.0,5.0,.1),(-1.2,6.0,0))): J=gi((x,y,0),a,i+3); prone(J,a,.18); aimed(J,(.08,.05,.86),(pi/2-.15,0,0))
    tracers([(-13,50,1.4),(3,50,1.4),(10,51,1.8)],(-.5,-6,2.3),16,.36,.09,3); tracers([(-5,51,1.8),(19,50,1.4)],(1,4,.5),8,.34,.21,5,spread=3)
    for i,(x,y,q) in enumerate(((1.2,2.6,.35),(-1.9,3.4,.9),(2.3,2.2,1.5),(-.9,4.0,2.1),(1.0,3.4,2.75),(-2.0,2.0,3.3))): dirt((x,y,0),q,i)
    sway([(-1.5,-1.9),(2.0,-1.2),(-1.9,-.9)],.95)
    return lambda t:aim(s.camera,V((1.0-.16*t,-4.1+.40*t,1.75-.05*t))+shake(t,.05,6),V((-.12,4,1.05)),31,.02)
def radio_bust(look):
    s=reset(look); ground(160,lambda x,y:-1.6,n=40); blades(scatter(900,-14,14,-34,-3,3),GR,1.25,.045,3,z=lambda x,y:-1.6); treeline(-52,-34,34,14,4,(9,13),z=-1.6); fire_smoke([(-9,-40,-1.6),(8,-36,-1.6)])
    e,b,h=nadal((-1,)); C,S=mat(OD),mat(NAD); el=(.60,.13,-.40); tube((.35,-.01,.08),el,.115,.095,C,b,7); f=empty('fore',b,el); q=V((.265,.10,.50))-V(el); tube((0,0,0),q*.88,.094,.072,C,f,7); ico(.085,S,f,q*.94,2,scale=(.8,.95,1.1)); hs=handset(f,q+V((-.045,.0,.0)),(.12,.05,0),1.5); cord([q+V((-.05,.03,-.16)),q+V((.05,.12,-.36)),q+V((.0,.14,-.62)),q+V((-.10,.10,-.9))],f,.012)
    return s,b,h,f
def s02():
    s,b,h,f=radio_bust(FIGHT)
    ANIM.append((f,lambda t:setattr(f,'rotation_euler',(-.10*ease((t-.75)/.6),.50*ease((t-.75)/.6),0)))); ANIM.append((h,lambda t:setattr(h,'rotation_euler',(.02-.10*ease((t-.8)/.5),.05*math.sin(t*3),-.25+.45*ease((t-.35)/.5))))); ANIM.append((b,lambda t:setattr(b,'location',(0,0,.012*math.sin(t*5)))))
    tracers([(-9,-50,1.5),(7,-50,1.8)],(.5,6,1.4),7,.30,.17,3,spread=2)
    return lambda t:aim(s.camera,V((-.75+.18*t,2.75-.22*t,.62))+shake(t,.02,6),(.05,0,.38),40,.02)
def valley(look,seed=3):
    s=reset(look); z=lambda x,y:9*noise.fractal(V((x/160+3,y/160,1)),1,2,3); ground(1500,z,('#8a8a50','#97945a','#7c8048','#a89c60'),90,seed,(0,420)); rd=random.Random(seed); base=[ico(1,mat(c),None,(0,0,-900),1,.16,(1,1,.85),i) for i,c in enumerate(('#50683a','#5d7442','#486035','#6b7f4a'))]
    for i in range(900):
        x,y=rd.gauss(0,150),rd.uniform(-60,900)
        if noise.noise(V((x/70,y/70,3)))<-.12: continue
        q=rd.uniform(2.6,5.5); o=bpy.data.objects.new('t',base[i%4].data); bpy.context.scene.collection.objects.link(o); o.location=(x,y,z(x,y)+q*.7); o.scale=(q,q,q); o.rotation_euler=(0,0,rd.random()*6)
    hills(1250,250,'#54705a',7,3400); hills(1900,430,'#78907c',9,5200); return s
def s03():
    s=valley({**DAY,'fogd':1500,'ao':1.5})
    for i,(x,y,z) in enumerate(((0,0,0),(-13,-13,2),(13,-15,1.5),(1,-27,3.5))):
        r=huey(text=i==0,seats=((1.05,.5,1),(1.05,-.25,2),(-1.05,.5,3),(-1.05,-.25,0)) if i==0 else ()); fly(r,lambda t,x=x,y=y,z=z:V((x-.6,5+22*t+y,24.4+1.0*t+z)),lambda t,i=i:(-.10,.06*math.sin(t*1.7+i),.02*math.sin(t*2+i)))
    return lambda t:aim(s.camera,V((2.2,2+2*t,20.8))+shake(t,.10*max(0,1-t),12),V((0,60,28.5+2*t)),28,.03)
def s03b():
    s=valley({**DAY,'fogd':1700,'ao':1.5},5); n=0
    for g in range(4):
        for k,(dx,dy) in enumerate(((0,0),(-17,-14),(17,-14),(0,-29))):
            x,y,z=(-3,9,-13,6)[g]+dx*.8,14+g*48+dy*.9,31+(k%2)*2-g; r=huey(text=n<2,gunner=n<3,seats=((-1.05,.5,1),(-1.05,-.25,2)) if n<3 else ()); fly(r,lambda t,x=x,y=y,z=z,n=n:V((x,y+16*t,z+.5*math.sin(t*1.3+n))),lambda t,n=n:(-.10,.05*math.sin(t*1.1+n),.03*math.sin(t+n))); n+=1
    return lambda t:aim(s.camera,V((-9-1.5*t,-24+17*t,41-.9*t)),V((1+1.5*t,60+16*t,27)),30,-.04+.02*t)
def lz(look,seed=4,clear=(),h=1.0):
    s=reset(look); ground(240,lambda x,y:-.02,n=50); blades(scatter(2600,-26,26,-10,55,seed,lambda x,y:random.Random(int(x*99+y*7)).random()<max(0,y)/80 or lane(clear)(x,y)),GR,h,.05,seed,per=6); low(clear); treeline(75,-60,60,20,seed,(9,13)); treeline(92,-70,70,18,seed+3,(12,16)); anthill(-17,40,2.6,2); hills(620,110,'#5f7a5c',7,1900); hills(1000,210,'#7f957f',9,3000); return s
def s04():
    s=lz(DAY,clear=((.8,-5,-1.5,14,2.0),),h=.85); land=lambda t:8.5*(1-ease((t+.25)/1.35))
    A=huey(seats=((1.05,-.3,2),)); fly(A,lambda t:V((-1.8,17-1.5*(1-ease(t/1.2)),.15+land(t)*.55+.25)),lambda t:(.16*(1-ease((t-.2)/1.0)),.02*math.sin(t*4),-2.35)); B=huey(text=False); fly(B,lambda t:V((13,42-6*t*.4,2.5+land(t-.7)*1.3)),lambda t:(.17,.03,-2.5)); C=huey(text=False,gunner=False); fly(C,lambda t:V((-17+2*t,62-7*t,13-2.5*t)),lambda t:(.12,.02,-2.6))
    puffs((-1.8,17,.1),.3,30,10,.5,('#dccb9c','#cdb985','#c0aa74'),3,(1.2,2.0),(.15,.45),.2)
    for i,(x,y,t0) in enumerate(((-.6,14.6,.95),(-2.0,13.9,1.15),(.8,14.2,1.4))):
        J=gi((x,y,0),pi-.25*i+.2,i+1,h=1.8); ports(J); d=V((math.sin(-(pi-.25*i+.2)),math.cos(pi-.25*i+.2),0)); legs(J,2.8,i,path=lambda t,x=x,y=y,t0=t0,d=d:V((x,y,.55*(1-ease((t-t0)/.25))))+d*3.6*max(0,t-t0)); J2=J['root']; ANIM.append((J2,lambda t,J2=J2,t0=t0:setattr(J2,'scale',(1.03,)*3 if t>t0-.05 else (.0001,)*3)))
    sway([(-2.4,1.0),(2.6,1.2),(-3.0,4),(2.0,4.5)],1.05,amt=.28)
    return lambda t:aim(s.camera,V((1.2-.25*t,-1.0+.5*t,1.75)),V((-1.3,17,2.2)),28,.02)
def s05():
    s=valley({**DAY,'fogd':1300,'ao':.4,'sun':(-.5,.55,.6)},6); g=empty('world')
    for o in list(bpy.context.scene.objects):
        if o.type=='MESH' and o.parent is None: o.parent=g; 
    g.rotation_euler=(0,0,pi-.5); spin(g,lambda t:setattr(g,'location',V((-30*t,60,-60+1.5*math.sin(t)))))
    IN,G=mat('#363c2c'),mat('#4e5a38'); e,b,h=nadal(); e.rotation_euler=(0,0,-.35)
    box((3.6,.10,.14),G,None,(0,-.75,1.32)); box((.12,.12,3.2),G,None,(-.95,-.75,0)); box((.10,.10,3.2),IN,None,(1.15,-.75,0)); box((3.6,1.6,.06),IN,None,(0,.1,1.42)); box((3.6,.5,.12),IN,None,(0,-.6,-1.0))
    r=m16(e,False,(-.18,.42,-.62),(pi/2-.18,0,.25)); 
    for sx,hz in ((-1,-.36),(1,-.62)): ico(.075,mat(NAD),e,(sx*.03-.16,.36,hz),1,scale=(1,.9,1.1))
    q=gi((1.05,-1.35,-1.62),-pi/2-.5,2); q['root'].scale=(1.0,)*3
    spin(h,lambda t:setattr(h,'rotation_euler',(.02*math.sin(t*2),.02*math.sin(t*3),-.62+.88*ease((t-.35)/1.2)))); spin(b,lambda t:setattr(b,'location',shake(t,.02,5)))
    return lambda t:aim(s.camera,V((-.65+.28*t,2.9-.12*t,.62))+shake(t,.012,8),(.0,0,.36),40,.02*math.sin(t*2))
def s06():
    s=lz(DAY,7,clear=((-.3,-5,.2,6,1.7),(.2,3,-2,12,2.2)),h=.9); A=huey(); fly(A,lambda t:V((-2.6-.5*t,12,.6+2.0*t+1.4*t*t)),lambda t:(-.10-.05*t,.05,-2.1)); puffs((-2.6,11,.1),-.3,30,9,.5,('#dccb9c','#cdb985','#c0aa74'),4,(1.2,2.0),(.15,.42),.2)
    N=gi((.15,5.2,0),pi+.05,1,skin=NAD); ports(N); legs(N,2.5,.4,.75,-.16,lambda t:V((.15,2.9-3.0*t,0))); R=gi((1.4,6.8,0),pi-.05,2,radio=True); ports(R); legs(R,2.6,2,.8,-.24,lambda t:V((1.35,5.0-3.2*t,0))); M=gi((-1.5,8,0),pi+.1,3); ports(M); legs(M,2.7,1,.8,-.24,lambda t:V((-1.5,5.9-3.2*t,0)))
    sway([(-2.0,.2),(2.0,.4),(-2.4,2)],.95,amt=.25)
    return lambda t:aim(s.camera,V((-.4,-3.6-.7*t,1.0))+shake(t,.05,7),V((.05,8,1.75)),30,.02)
def line_men(xs,seed=1,bay=False,skipx=None):
    out_=[]
    for i,x in enumerate(xs):
        J=gi((x,1.05+.2*(i%2),cz(x,1.05)),.06*((i*7)%5-2),seed+i,bay=bay); y=J['root'].location.y; J['root'].location.z=-1.08; pose(J,legL=.75,shinL=-.75,legR=-.35,shinR=-.25,body=-.42,head=.34); J['root'].location.z-=.17; aimed(J,(.10,.36,.42),(.40,0,0)); out_.append(J)
        if x!=skipx: spin(J['body'],lambda t,J=J,i=i:setattr(J['body'],'rotation_euler',(-.42+.05*noise.noise(V((t*4,i,0))),0,.04*math.sin(t*1.5+i))))
    return out_
def s07():
    s=creek(FIGHT,seed=3,clear=((-8,-3.2,-4,-3.4,3.2),)); fire_smoke([(-6,44,0),(14,48,0),(30,40,0)]); line_men((-5.6,-3.9,-2.2,-.5,1.2,2.7,4.6,6.6,8.8,11.2,14))
    o=gi((-1.6,-.6,-1.12),-.9,2,radio=True,rifle=False); kneel(o,-.3); phone(o)
    tracers([(-13,60,1.4),(3,60,1.4),(10,61,1.8),(27,60,1.4)],(3,-3,.9),12,.36,.12,3,spread=7); tracers([(-2.6,2,.35),(2.7,2,.35),(6.6,2,.35)],(8,58,2),6,.34,.23,8,'#ff9a6a',5)
    for i in range(7): dirt((-3+i*1.7,2.6+.3*(i%2),0),.2+i*.4,i)
    return lambda t:aim(s.camera,V((-7.2+.5*t,-3.0-.25*t,.15+.75*t))+shake(t,.03,6),V((1.0+.3*t,3.2+1.2*t,-.15+.12*t)),29,.03)
def lone_helmet(loc,rot=0,k=1):
    e=empty('h',None,loc,(2.75,.25,rot)); e.scale=(k,)*3; m1(e,-.05); loft([ring_z(-.07,.15,.175,12),ring_z(.02,.13,.15,12)],mat('#3a3d2c'),None,e); return e
def s08():
    s=creek(FIGHT,seed=5,near=False); fire_smoke([(-8,42,0),(6,46,0)]); a=.0
    lone_helmet((.02,.55,cz(.02,.55)+.15),.6); r=m16(None,False,(.75,.65,cz(.75,.65)+.05),(0,pi/2,2.2))
    tracers([(-5,60,1.8),(3,60,1.4),(10,61,1.8)],(0,-3,1.0),10,.34,.14,3,spread=3)
    for i,(x,y,q) in enumerate(((-.8,1.0,.3),(.9,1.5,.85),(-.3,1.9,1.3),(1.2,.2,1.75),(-1.0,.2,2.1))): dirt((x,y,cz(x,y)),q,i,12,1.5)
    sway([(-1.7,2.7),(1.6,2.8),(.4,3.0),(-.6,2.9),(2.5,2.6)],1.3,z=cz)
    return lambda t:aim(s.camera,V((-.75+.10*t,-1.75+.22*t,-.05-.10*t))+shake(t,.03,6),V((.12,1.7,-1.55)),31,-.03)
def crawl(J,x0,y0,yaw,sp=.75,ph=0,rate=1.5):
    d=V((-math.sin(yaw),math.cos(yaw),0))
    def fn(t):
        q=math.sin(2*pi*rate*t/2+ph); p=V((x0,y0,0))+d*(sp*t+.06*math.sin(2*pi*rate*t+ph)); J['root'].location=(p.x,p.y,cz(p.x,p.y)+.23); J['root'].rotation_euler=(-pi/2+.20,.06*q,yaw+.07*q)
        pose(J,armL=(2.35+.45*q,.0,-.25),armR=(2.35-.45*q,.0,.25),foreL=(.55-.35*q,0,0),foreR=(.55+.35*q,0,0),legL=(0,-.28-.30*q,0),legR=(0,.28-.30*q,0),shinL=(0,.25+.3*q,0),shinR=(0,-.25+.3*q,0),head=(1.28,0,.12*math.sin(t*2+ph)))
    for n in ('armL','armR','foreL','foreR'): J[n].rotation_mode='XYZ'
    ANIM.append((J['root'],fn)); [ANIM.append((J[n],lambda t:None)) for n in ('armL','armR','foreL','foreR','legL','legR','shinL','shinR','head')]
def crawlers(x0,sp=.75):
    N=gi((0,0,0),0,1,rifle=False,skin=NAD); crawl(N,x0,-.15,-pi/2,sp,0); G=gi((0,0,0),0,3,radio=True,rifle=False,skin=SK[1]); crawl(G,x0-1.55,.62,-pi/2+.05,sp,2.1)
    m16(N['body'],False,(.06,-.19,.12),(pi/2+.10,.35,0))
    return N,G
def s09():
    s=creek(FIGHT,seed=6); crawlers(-1.4); fire_smoke([(-12,46,0)])
    line_men((-8.5,-10.4,-12.4),4)
    tracers([(-18,60,1.8),(-3,60,1.4),(10,61,1.8)],(-2,-3,.55),12,.34,.12,3,spread=3.5)
    for i,(x,y,q) in enumerate(((-2.4,1.7,.4),(-.6,1.9,1.1),(-3.0,1.5,1.7),(.2,1.7,2.4),(-1.0,1.5,3.1),(.6,1.6,3.7))): dirt((x,y,cz(x,y)),q,i,12,1.4)
    sway([(-1.0,2.7),(.6,2.8),(-2.6,2.7),(1.6,2.6)],1.25,z=cz)
    return lambda t:aim(s.camera,V((2.6+.62*t,-.85,-.42+.03*t))+shake(t,.03,6),V((-1.6+.72*t,.25,-1.12)),32,.03)
def s10():
    h=HIT1-T['s10'][0]; s=creek(FIGHT,seed=6,near=False); N,G=crawlers(.9,.22); fire_smoke([(-12,46,0)])
    pixel_fx('explosions/dirt-explosion',(-.7,2.9,-.05),.20,h,(-.4,-1),speed=1.5); chunks((-.7,2.8,0),h,3,18,7,.13); puffs((-.7,2.7,0),h,18,2.2,.9,('#c9a878','#b8946a','#a37f58'),2,(.9,1.6),(.15,.42))
    pixel_fx('explosions/dirt-explosion',(-4.6,1.9,-.4),.17,h+.72,(-.2,-1),speed=1.5); chunks((-4.6,1.9,-.3),h+.72,5,14,6,.12); puffs((-4.6,1.8,-.3),h+.72,12,2,1,('#c9a878','#b8946a','#a37f58'),4,(.9,1.5),(.15,.38))
    g=empty('grenade'); tube((0,0,-.05),(0,0,.05),.035,.035,mat('#4a4f3a'),g,6); tube((0,0,-.05),(0,0,-.2),.016,.016,mat('#a98a5a'),g,5); g.scale=(1.6,)*3; a,c=V((-3.5,10.5,.8)),V((-.7,2.9,-.05)); spin(g,lambda t:(setattr(g,'location',a.lerp(c,min(1,(t+.25)/(h+.25)))+V((0,0,2.4*math.sin(pi*min(1,(t+.25)/(h+.25)))))),setattr(g,'rotation_euler',(t*14,t*5,0)),setattr(g,'scale',(1.6,)*3 if t<h else (.0001,)*3)))
    k=lambda t:(.35*math.exp(-(t-h)*3.2) if t>h else 0)+(.25*math.exp(-(t-h-.72)*3.2) if t>h+.72 else 0)
    return lambda t:aim(s.camera,V((4.3+.1*t,-1.05,-.10))+shake(t,.02+k(t),14),V((-.7,1.1,-.95)),29,-.03)
def chunks(loc,t0,seed,n=14,sp=8,sz=.15,cols=('#98683f','#a9774a','#7e5434')):
    rd=random.Random(seed)
    for i in range(n):
        o=ico(sz*rd.uniform(.5,1.3),mat(rd.choice(cols)),None,sub=1,jit=.25,seed=i); a=rd.uniform(0,2*pi); d=V((math.cos(a)*rd.uniform(.2,.8),math.sin(a)*rd.uniform(.2,.6),rd.uniform(.5,1.1)))*sp; w=rd.uniform(3,9)
        ANIM.append((o,lambda t,o=o,d=d,w=w:(setattr(o,'location',V(loc)+d*max(0,t-t0)+V((0,0,-4.9))*max(0,t-t0)**2),setattr(o,'rotation_euler',(w*t,w*.6*t,0)),setattr(o,'scale',(1,1,1) if 0<t-t0<1.6 else (.0001,)*3))))
BANK=(V((-1.25,-3.0,.62)),V((.1,5,.42)))   # the one camera place that sees every crossing
def bankcam(s,t,k=0,push=.12): aim(s.camera,BANK[0]+V((.06*t,push*t,0))+shake(t,.03+k,6),BANK[1],27,.02)
def bankz(y,x=0): return cz(x,y)
def s11():
    s=creek(FIGHT,seed=7,near=False); fire_smoke([(-10,44,0),(8,48,0)]); G=empty('carry'); P=lambda t:V((.35-.10*t,4.7-1.75*t,0))
    for y,i,sk in ((1.25,1,NAD),(-1.25,3,SK[1])):
        J=gi((0,y,0),0,i,radio=i==3,rifle=False,skin=sk,parent=G); reach(J,'L',(-.30,.02,-.12),(-1,-.3,-1)); reach(J,'R',(.30,.02,-.12),(1,-.3,-1)); legs(J,2.3,i*1.7,.5,-.38)
        J['root'].rotation_euler=(0,0,0)
    G.rotation_euler=(0,0,pi); l=poncho_litter(G); l.location=(0,0,.62)
    spin(G,lambda t:setattr(G,'location',P(t)+V((0,0,.03*math.sin(t*14)))))
    line_men((-3.6,-2.45,1.75,3.0),2)
    tracers([(-13,60,1.4),(3,60,1.4),(10,61,1.8)],(0,-3,1.8),10,.34,.13,3,spread=4)
    for i,(x,y,q) in enumerate(((-1.2,3.6,.2),(1.7,4.6,.6),(-.5,5.2,1.0))): dirt((x,y,0),q,i)
    return lambda t:bankcam(s,t)
def over(J,t0,x,y0=.5,sp=3.6,ph=0,lean=-.35,back=False,bay=0):
    """out of the creek bed and into the grass (or the way back)"""
    def path(t):
        u=max(0,t-t0); y=y0+sp*u*(1 if not back else -1); zz=cz(x,y); return V((x,y,max(zz,-1.12)))
    legs(J,2.7,ph,.85,lean,path)
def s11b():
    s=creek(FIGHT,seed=7,near=False); fire_smoke([(-10,44,0),(8,48,0)]); line_men((-3.6,-2.45,1.75,3.0),2)
    N=gi((0,0,0),0,1,skin=NAD); ports(N); over(N,.10,.1,.9,2.9,0,-.45); G=gi((0,0,0),0,3,radio=True,skin=SK[1]); ports(G); over(G,.35,1.0,.6,2.9,2,-.45)
    tracers([(-13,60,1.4),(3,60,1.4),(10,61,1.8)],(0,-3,1.5),12,.34,.12,4,spread=4)
    for i,(x,y,q) in enumerate(((-1.0,3.4,.3),(1.9,4.0,.7),(-.4,6.2,1.1),(1.2,7,1.5))): dirt((x,y,0),q,i)
    return lambda t:bankcam(s,t)
def lost(look,fl=1,seed=8):
    s=reset(look); z=lambda x,y:1.6*math.exp(-(x*x+y*y)/90); ground(170,z,n=50); rd=random.Random(seed)
    blades(scatter(1500,-28,28,-28,28,seed,lambda x,y:x*x+y*y<30),GR,1.0,.05,seed,z=z,per=6)
    for i in range(46): a=rd.uniform(0,2*pi); r=rd.uniform(13,44); x,y=r*math.cos(a),r*math.sin(a); scrub((x,y,z(x,y)-.1),rd.uniform(6,10),i)
    M=[]
    for i in range(11):
        a=2*pi*i/11+rd.uniform(-.12,.12); r=rd.uniform(3.0,3.9); x,y=r*math.cos(a),r*math.sin(a); J=gi((x,y,z(x,y)),a-pi/2,i); prone(J,a-pi/2,.18); aimed(J,(.08,.05,.86),(pi/2-.15,0,0)); M.append(J)
    for i,(x,y) in enumerate(((.3,.2),(-1.0,-.5))): J=gi((x,y,z(x,y)),1+i*2,i+2,radio=i==0); kneel(J,-.45); ports(J)
    anthill(2.3,1.7,1.5,3,1.3)
    if fl: flashes([(19*math.cos(a)*(1+.2*(i%3)),19*math.sin(a)*(1+.2*(i%3)),1.4) for i,a in enumerate([2*pi*k/12 for k in range(12)])],3,size=.75)
    return s,M
def s12():
    s,_=lost(FIGHT); tracers([(19*math.cos(a),19*math.sin(a),1.3) for a in (0.2,1.4,2.5,3.6,4.8,5.7)],(0,0,2.1),12,.30,.11,5,spread=4)
    return lambda t:aim(s.camera,V((-3.5+.6*t,-10-1.6*t,8+6.5*ease(t/1.9))),V((0,1.2+.4*t,1.4)),30,-.10+.10*t)
def s13():
    s=reset({**FIGHT,'fogd':90}); ground(120,lambda x,y:-1.75,n=40); box((40,1.2,2.6),mat('#98683f'),None,(0,-2.6,-1.9),(.18,0,0)); blades(scatter(420,-9,9,-9,-2.4,3),GR,1.25,.04,3,z=lambda x,y:-.62); treeline(-44,-30,30,13,4,(9,13),z=-1)
    e,b,h=nadal(); spin(h,lambda t:setattr(h,'rotation_euler',(.02,0,.75-.80*ease((t-.25)/.55)))); spin(b,lambda t:setattr(b,'location',(0,0,.012*math.sin(t*4))))
    for i,(x,y) in enumerate(((-1.05,-.85),(1.15,-1.0))): J=gi((x,y,-1.42),.0+.5*(-1 if i else 1),i+2); aimed(J,(.1,.32,.40),(.1,0,0)); J['root'].rotation_euler=(0,0,pi-.3*(1 if i else -1))
    tracers([(-9,-42,1.8),(7,-42,2)],(.5,6,1.6),7,.30,.17,3,spread=2)
    return lambda t:aim(s.camera,V((.45-.1*t,2.7-.38*t,.52))+shake(t,.018,6),(0,0,.40),40,-.02)
def s14():
    s=creek(FIGHT,seed=9,fl=False); fire_smoke([(-6,44,0),(14,48,0)])
    N=gi((-1.6,-.2,-1.10),-pi/2-.1,1,skin=NAD,bay=True); pose(N,body=-.12,legL=.2,shinL=-.3,legR=-.15,shinR=-.1); ports(N,(.10,.26,.16),(1.05,.25,.45)); N['armL'].rotation_mode='XYZ'; 
    spin(N['head'],lambda t:setattr(N['head'],'rotation_euler',(0,0,.35*math.sin(t*2.2)))); 
    def wave(t): reach(N,'L',V((-.30,.45,.35)).lerp(V((-.42,.42,.62)),.5+.5*math.sin(t*6)),(-1,0,-1))
    spin(N['armL'],wave); spin(N['foreL'],lambda t:None)
    for i,x in enumerate((.0,1.0,2.1,3.3,4.6,6.0,7.6)):
        J=gi((x,.55-.9*(i%2),-1.12),pi/2+.15*(i%3-1),i+2,bay=i%2==0); kneel(J,-.12); ports(J,(.08,.27,.12),(1.1,.1,.35)); spin(J['head'],lambda t,J=J,i=i:setattr(J['head'],'rotation_euler',(.18,.03*math.sin(t*2+i),0)))
    sway([(-3,2.7),(-1.2,2.8),(.8,2.7),(2.6,2.9),(4.4,2.7)],1.3,z=cz)
    return lambda t:aim(s.camera,V((-4.3+.25*t,-1.35+.05*t,.42))+shake(t,.02,5),V((1.0,.15,-.28)),32,.02)
def s14b():
    c=.42; s=reset({**FIGHT,'fogd':80,'ao':.15}); ground(100,lambda x,y:-1.3,n=30); blades(scatter(500,-8,8,3,22,3),GR,1.4,.04,3,z=lambda x,y:-1.3); treeline(34,-24,24,12,4,(8,12),z=-1.3)
    r=m16(None,False,(-.12,0,-.42),(1.05,0,-.35)); K=mat('#2a2c2e'); B=empty('bay',r,(0,0,0)); loft([[(-.006,.60,.045),(.006,.60,.045),(.006,.60,.012),(-.006,.60,.012)],[(-.005,.85,.043),(.005,.85,.043),(.005,.85,.015),(-.005,.85,.015)],[(-.001,.93,.04),(.001,.93,.04),(.001,.93,.036),(-.001,.93,.036)]],mat('#d4dadb'),None,B); box((.034,.10,.04),K,B,(0,.55,.028)); box((.03,.02,.085),K,B,(0,.60,.045))
    S=mat(NAD); ico(.052,S,B,(.012,.53,.02),2,scale=(1.0,1.25,.9)); [tube((-.03,.50+.028*j,.045),(.035,.505+.028*j,.055),.013,.012,S,B,5) for j in range(3)]; tube((.02,.50,.0),(.16,.28,-.10),.042,.058,mat(OD),B,7); tube((.16,.28,-.10),(.34,.06,-.3),.058,.075,mat(OD),B,7)
    ico(.055,S,r,(-.01,.30,.05),2,scale=(1,1.3,.95)); tube((-.03,.27,.02),(-.28,.05,-.10),.042,.065,mat(OD),r,7)
    spin(B,lambda t:setattr(B,'location',(0,.20*(1-ease(t/c)) if t<c else .006*math.exp(-(t-c)*18)*math.cos((t-c)*60),0)))
    return lambda t:aim(s.camera,V((-.62+.03*t,-1.10,.22)),V((-.0,.30,.12)),40,-.05)
def s15():
    s=creek({**FIGHT,'sun':(-.45,.6,.45)},near=True,seed=10,fl=False,grass_=1100,clear=((-1.1,8.5,.1,2,1.3),(.1,2,.1,-1,1.0))); N=gi((0,0,0),0,1,bay=True,skin=NAD); ports(N,(.10,.28,.12),(.35,.25,.55)); over(N,.0,0,.5,2.85,.6,-.30)
    for i,(x,t0) in enumerate(((1.7,.62),(-1.9,.78),(3.3,.95),(-3.5,1.02))): J=gi((0,0,0),0,i+2,bay=True,radio=i==0); ports(J,(.10,.28,.12),(.35,.25,.55)); over(J,t0,x,.3,3.3,i*1.3,-.32)
    tracers([(-13,60,1.4),(3,60,1.4),(10,61,1.8)],(0,-6,1.8),10,.34,.13,4,spread=4)
    treeline(-34,-40,40,16,6,(9,13)); hills(-420,70,'#7f8a74',4,1300); 
    for i,(x,y,q) in enumerate(((-.9,3.6,.5),(1.2,4.4,.9),(-1.6,5.2,1.3))): dirt((x,y,0),q,i)
    return lambda t:aim(s.camera,V((-1.0-.1*t,8.3-.10*t,.62))+shake(t,.05,7),V((.05,1.5,.80)),31,.04)
def runners(s,ps,y0,sp,seed=1,bay=True):
    R=[]
    for i,(x,dy) in enumerate(ps):
        J=gi((0,0,0),0,seed+i,bay=bay,radio=i==1,skin=NAD if i==0 else None); ports(J,(.10,.30,.14),(.15,.2,.35)); legs(J,2.9,i*1.9,.9,-.34,lambda t,x=x,dy=dy,i=i:V((x+.08*math.sin(t*3+i),y0+dy+sp*t,0))); R.append(J)
    return R
def s16():
    s=field(FIGHT,seed=6,far=58,n=2600,h=1.0); fire_smoke([(-12,44,0),(10,46,0)]); runners(s,((-3.3,.9),(-1.9,-.5),(1.3,.6),(-.5,1.3),(2.8,-.9),(.6,-1.6)),-1,4.3)
    tracers([(-13,58,1.4),(3,58,1.4),(10,58,1.8)],(0,-6,1.6),12,.32,.11,4,spread=5)
    for i in range(5): dirt((-2+i*1.1,3+i*1.3,0),.15+i*.25,i)
    return lambda t:aim(s.camera,V((-5.6+.3*t,-1.6+4.0*t,1.25))+shake(t,.10,8),V((.2,3.2+4.3*t,1.05)),29,.05)
def s17():
    s=field(FIGHT,seed=9,far=50,n=2600,h=1.0,fl=False,clear=((-.8,-5,0,10,2.1),)); fire_smoke([(-15,42,0),(13,44,0)]); g=(1.5,49,1.5)
    flashes([g,(1.9,49,1.6),(1.2,49,1.4)],2,rate=15,size=.62,on=lambda t:t>.45); flashes([(-17,49,1.4),(17,49,1.5)],7,size=.4)
    sp=3.6; stop=1.9
    def go(J,x,dy,ph,fall=None,side=1):
        def fn(t):
            q=t if fall is None else min(t,fall); q=q if q<stop else stop+.12*math.log(1+(q-stop)*8)
            a=2*pi*2.9*q/2+ph; s_,c=math.sin(a),math.cos(a); k=ease((t-fall)/.42) if fall else 0; kn=ease((t-stop)/.4) if fall is None else 0; pose(J,body=(-.34-.75*k+.10*kn,0,0),legL=(.85*s_+.15)*(1-k)*(1-kn)+1.45*kn,legR=(-.85*s_+.15)*(1-k)*(1-kn)-.12*kn,shinL=(-.35-.75*max(0,c))*(1-k)*(1-kn)-1.5*kn-1.3*k,shinR=(-.35-.75*max(0,-c))*(1-k)*(1-kn)-1.45*kn-1.3*k)
            J['root'].location=(x+.25*side*k,dy+sp*q+.5*k,-.47*kn-1.15*k); J['root'].scale=(1.006,)*3 if k<.97 else (.0001,)*3
        ANIM.append((J['body'],fn)); [ANIM.append((J[n],lambda t:None)) for n in ('legL','legR','shinL','shinR','root')]
    for i,(x,dy,f,sd) in enumerate(((0,1.2,None,1),(-1.25,.7,1.18,-1),(1.3,.9,1.42,1),(2.5,.1,1.62,1),(-3.2,-.3,None,1),(-4.6,.6,None,1))):
        J=gi((0,0,0),0,i+1,bay=True,radio=i==1,skin=NAD if i==0 else None); ports(J,(.10,.30,.14),(.15,.2,.35)); J['head'].rotation_euler=(.3,0,0); go(J,x,dy,i*1.9,f,sd)
    def sweep(i,n=16):
        o=box((.03,3.0,.03),mat('#b8ff8a',1.3,1,False)); o.visible_shadow=False; o.rotation_mode='QUATERNION'; t0=.5+i*.105; e=V((-7+13*((i*.085)%1),-9,1.0+.25*(i%3))); d=e-V(g); o.rotation_quaternion=d.to_track_quat('Y','Z'); ANIM.append((o,lambda t:(setattr(o,'location',V(g)+d*max(0,(t-t0)/.34)),setattr(o,'scale',(1,1,1) if t0<t<t0+.34 and o.location.y>1.5 else (.0001,)*3))))
    for i in range(19): sweep(i)
    for i in range(11): dirt((-4+i*.8,5.6+.4*(i%3),0),.85+i*.09,i,9,1.6)
    return lambda t:aim(s.camera,V((-.7+.1*t,-3.4+2.9*min(t,1.9),1.75))+shake(t,.06+.05*(t>.6),8),V((.2,14,.95)),30,.03)
def s17b():
    s=reset({**FIGHT,'sun':(-.8,.5,.28),'sunp':3.1,'ao':.25}); ground(60,lambda x,y:-.02,n=40); blades(scatter(420,-4,4,.9,9,3),GR,1.1,.035,3); blades(scatter(90,-3,3,-.9,.8,4,lambda x,y:abs(x)<.95),GR,.8,.03,4); treeline(36,-24,24,12,4,(8,12))
    e=prc25(None,(-.12,.25,.13),.95); e.rotation_euler=(-pi/2+.12,0,.55); e.scale=(1.15,)*3; h=handset(None,(.42,-.12,.05),(pi/2,.3,1.0),1.25); cord([(.0,.55,.16),(.22,.62,.05),(.40,.40,.03),(.30,.14,.03),(.48,.0,.05)],None,.010); lone_helmet((.52,.72,.14),1.0)
    sway([(.85,.55),(-.98,.15),(1.05,1.1),(-.3,1.25),(.35,1.3),(-1.2,.95),(.75,-.35)],.95,w=.035,amt=.10)
    return lambda t:aim(s.camera,V((.10+.05*t,-1.62-.10*t,.80+.02*t)),V((.08,.38,-.10)),36,0)
def s18():
    s=field({**FIGHT,'fogd':95},seed=11,far=52,clear=((-1.2,-4.5,.1,.3,1.25),(.4,-4,.1,0,1.0)),keep=((0,0),(-1.6,1.2),(1.7,.8),(2.9,2.2),(-3,2.6)),r=.9); fire_smoke([(-12,30,0),(10,34,0)])
    N=gi((0,0,0),pi-.35,1,bay=True,skin=NAD); kneel(N,-.22); N['rifle'].location=(.16,.26,.05); N['rifle'].rotation_euler=(.9,0,.3); M=Matrix.LocRotScale(V((.16,.26,.05)),Euler((.9,0,.3)),None); reach(N,'R',M@V((0,-.01,-.02)),(1,-.2,-1))
    def beck(t): k=.5+.5*math.sin(t*5.5-1); reach(N,'L',V((-.50,.30,.55)).lerp(V((-.22,.42,.95)),k),(-1,-.1,-.6))
    spin(N['armL'],beck); spin(N['foreL'],lambda t:None); spin(N['head'],lambda t:setattr(N['head'],'rotation_euler',(.10,0,.55-1.1*ease((t-.5)/.6))))
    for i,(x,y,a) in enumerate(((-1.7,1.3,.2),(1.8,.9,-.1),(3.0,2.3,0))): J=gi((x,y,0),a,i+2,radio=i==0); prone(J,a,.18); aimed(J,(.08,.05,.86),(pi/2-.15,0,0))
    tracers([(-13,50,1.4),(3,50,1.4),(10,51,1.8)],(0,-6,2.1),12,.32,.12,3,spread=3); [dirt((x,y,0),q,i) for i,(x,y,q) in enumerate(((1.0,2.2,.3),(-.9,2.8,.8),(1.9,3,1.3)))]
    sway([(-1.7,-.2),(1.9,-.6)],.9)
    return lambda t:aim(s.camera,V((-1.1+.6*t,-3.5+.1*t,1.15))+shake(t,.05,6),V((.05,.6,.86)),32,.03)
def s18b():
    s=creek({**FIGHT,'ao':.8},seed=12,grass_=2300,fl=True,far=44,h=.55); line_men((-6,-3.6,3.2,6),2)
    rd=random.Random(4)
    for i,(x,y) in enumerate(((-4.5,13),(-1.6,15.5),(1.8,14),(4.8,16),(-6.5,17.5),(6.8,12.5),(0.2,18.5))): J=gi((x,y,0),rd.uniform(-.2,.2),i+1); prone(J,rd.uniform(-.2,.2),.45); aimed(J,(.08,.05,.86),(pi/2-.15,0,0))
    for k,(x,y,ph) in enumerate(((-.6,10.5,0),(3.6,9.6,2))):   # one man brings another back
        G=empty('pair'); A=gi((-.28,0,0),pi,k+1,parent=G); B=gi((.30,0,0),pi,k+3,rifle=False,parent=G); ports(A); helped(A,B,ph); spin(G,lambda t,G=G,x=x,y=y:setattr(G,'location',(x,y-1.5*t,0)))
    tracers([(-18,43,1.4),(-6,43,1.4),(6,43,1.8),(17,43,1.5)],(0,2,1.0),14,.34,.10,4,spread=7,L=3,w=.05)
    return lambda t:aim(s.camera,V((-2.0+.3*t,-4.6+.4*t,9.2+.8*t)),V((.2,8.8,.0)),29,.06-.03*t)
def helped(A,B,ph=0,rate=1.9):
    """A holds up B: both walk, B's arm over A's shoulders"""
    legs(A,rate,ph,.45,-.18); legs(B,rate,ph+.5,.38,-.34); A['rifle'].location=(-.34,.10,.12); A['rifle'].rotation_euler=(-1.2,0,0); reach(A,'L',(-.33,.12,.08),(-1,-.3,-1)); reach(A,'R',(.42,-.14,.12),(1,-1,-.6)); reach(B,'L',(-.62,.02,.56),(-.3,-1,.2),.33); reach(B,'R',(.16,.20,.12),(1,-.2,-1)); spin(B['head'],lambda t:setattr(B['head'],'rotation_euler',(-.32,.10*math.sin(t*4),.15)))
def s19():
    s,b,h,f=radio_bust({**FIGHT,'sun':(-.75,.35,.45)}); spin(h,lambda t:setattr(h,'rotation_euler',(-.04-.05*ease(t/.8),0,.18-.30*ease((t-.4)/.6)))); spin(b,lambda t:setattr(b,'location',(0,0,.012*math.sin(t*5)))); f.rotation_euler=(0,0,0)
    tracers([(-9,-50,1.5),(7,-50,1.8)],(.5,6,1.4),7,.30,.17,3,spread=2)
    return lambda t:aim(s.camera,V((1.15-.10*t,1.85-.20*t,.50))+shake(t,.02,6),(.10,0,.46),42,-.03)
def howitzer(parent=None,loc=(0,0,0),rot=0,el=.75):
    """towed 105 mm gun, muzzle +Y"""
    e=empty('gun',parent,loc,(0,0,rot)); G,D,K=mat('#5a6440'),mat('#48512f'),mat('#24262a')
    for sx in (-1,1):
        tube((sx*.95,0,.52),(sx*1.18,0,.52),.52,.52,K,e,12); tube((sx*1.18,0,.52),(sx*1.22,0,.52),.24,.2,G,e,8); tube((sx*.35,-.2,.5),(sx*1.25,-3.4,.14),.11,.08,G,e,5); box((.5,.14,.4),D,e,(sx*1.28,-3.5,.12)); box((.62,.05,1.15),G,e,(sx*.52,.38,1.12),(-.18,0,-sx*.12))
    tube((-1,0,.52),(1,0,.52),.09,.09,D,e,6); c=empty('cradle',e,(0,.1,1.05),(el,0,0)); box((.28,2.0,.18),D,c,(0,.35,-.14)); box((.24,1.3,.14),D,c,(0,.4,.17)); b=empty('barrel',c); tube((0,-.6,0),(0,2.3,0),.10,.075,G,b,8); box((.30,.42,.30),D,b,(0,-.68,0)); return e,c,b
def s20():
    s=reset({**DAY,'fogd':420,'ao':.5,'sun':(-.6,-.35,.5)}); ground(200,lambda x,y:-.02,n=44); blades(scatter(700,-30,30,7,50,3),GR,.9,.05,3); treeline(62,-50,50,18,4,(9,13)); hills(620,110,'#5f7a5c',7,1900)
    for i,(x,y,t0) in enumerate(((0,0,.28),(5.2,5.5,.72),(-6.0,8,1.12))):
        e,c,b=howitzer(None,(x,y,0),-.35,.62); m=c; spin(b,lambda t,b=b,t0=t0:setattr(b,'location',(0,-(.85*math.exp(-(t-t0)*3.4) if t>t0 else 0),0))); d=V((math.sin(.35)*math.cos(.62),math.cos(.35)*math.cos(.62),math.sin(.62))); mz=V((x,y,1.05))+d*2.5
        f=ico(1,mat('#fff0a0',1.3),None,mz+d*.5,1,.25,(1,1,1)); f.visible_shadow=False; spin(f,lambda t,f=f,t0=t0:setattr(f,'scale',(.75*max(.0001,1-(t-t0)/.10),)*3 if 0<=t-t0<.10 else (.0001,)*3)); puffs(mz+d*.6,t0,26,2.0,.6,('#efe9da','#e2dbc9','#d5cdb8'),3+i,(.7,1.4),(.12,.42),.1); puffs((x,y+1,0),t0,16,3,.2,('#d8c393','#c9b27f'),13+i,(.6,1.1),(.08,.22))
        for k,(dx,dy,a) in enumerate(((-1.3,-1.1,-.4),(1.35,-1.5,.5),(.4,-3.0,.0))):
            J=gi((x+dx,y+dy,0),a-.3,k+i+1,rifle=False); pose(J,body=-.10,legL=.1,legR=-.08); [reach(J,q,(sx*.17,.10,.72),(sx,.4,.2)) for q,sx in (('L',-1),('R',1))] if k<2 else pose(J,armL=.5,foreL=1.2,armR=.4,foreR=1.0)
            spin(J['body'],lambda t,J=J,t0=t0,k=k:setattr(J['body'],'rotation_euler',(-.10-.14*(math.exp(-(t-t0)*5) if t>t0 else 0)-.02*math.sin(t*3+k),0,0)))
    k=lambda t:sum(.16*math.exp(-(t-q)*5) for q in (.28,.72,1.12) if t>q)
    return lambda t:aim(s.camera,V((-4.2+.25*t,-6.6+.2*t,1.35))+shake(t,.01+k(t),14),V((.7,4,2.0)),31,.03)
def s20b():
    s=field(FIGHT,seed=13,far=46,n=2300,clear=((.5,-4,0,3.5,1.6),),flash_on=lambda t:t<.7); wp((2,33,1),.32,3,1.7,16,18); wp((-9,37,1),.70,5,1.6,14,16); wp((11,38,1),1.02,7,1.5,13,14)
    for i,(x,y,a) in enumerate(((-.55,1.9,.05),(.95,2.5,-.05))): J=gi((x,y,0),a,i+1,radio=i==1,skin=NAD if i==0 else None); kneel(J,-.35); ports(J)
    tracers([(-13,45,1.4),(3,45,1.4)],(0,-6,1.7),8,.32,.14,3,spread=3,t1=.5)
    return lambda t:aim(s.camera,V((.5,-2.6+.25*t,1.55))+shake(t,.04+(.12*math.exp(-(t-.32)*4) if t>.32 else 0),9),V((.6,30,5.2+.3*t)),29,.0)
def s21():
    h=HIT2-T['s21'][0]; s=field(FIGHT,seed=14,far=46,n=2300,keep=((-1.6,1.6),(1.7,1.8)),clear=((.7,-5,0,1.5,1.4),(-1,1,.4,1,1.0)),flash_on=lambda t:t<h+.35); wp((3.5,27,0),.25,9,1.4,12,14); wp((-7,24,0),.62,11,1.4,12,14); wp((.6,15,0),h,3,1.75,20,20)
    wall(h+.15,(-13,14),(12,17),105,12,2,.9,(1.1,2.3)); wall(h+.55,(-9,10),(7.5,10.5),70,8,6,.9,(.8,1.7))
    N=gi((0,1,0),.0,1,rifle=False,skin=NAD); kneel(N,-.30); phone(N); reach(N,'L',(-.34,.30,.2),(-1,0,-1)); R=gi((-1.15,1.2,0),-.05,2,radio=True); kneel(R,-.55,.5); aimed(R,(.10,.34,.40),(.25,0,0))
    for i,(x,y) in enumerate(((1.8,1.9),(3.2,3.4),(-3,3.4))): J=gi((x,y,0),0,i+3); prone(J,0,.18); aimed(J,(.08,.05,.86),(pi/2-.15,0,0))
    def duck(t): k=ease((t-h)/.18)*(1-ease((t-h-.9)/.8)); pose(N,body=(-.30-.45*k,0,0),head=(-.2*k,0,0)); pose(R,body=(-.55-.2*k,0,0))
    spin(N['body'],duck); spin(N['head'],lambda t:None); spin(R['body'],lambda t:None)
    tracers([(-13,45,1.4),(3,45,1.4),(10,45,1.6)],(0,-6,1.8),10,.32,.13,3,spread=3,t1=h-.1); sway([(-1.8,.2),(2.1,-.1)],.95,amt=.2)
    return lambda t:aim(s.camera,V((.75-.05*t,-3.7+.12*t,1.45))+shake(t,.03+(.35*math.exp(-(t-h)*3) if t>h else 0),13),V((.15,12,2.4+.5*ease((t-h)/1.2))),30,.01)
def embers(n=26,seed=1,x=(-5,5),y=(2,14),z=8):
    rd=random.Random(seed)
    for i in range(n): o=ico(rd.uniform(.012,.035),mat('#fffbe8',1.2),None,sub=1); a,b,c=rd.uniform(*x),rd.uniform(*y),rd.uniform(0,z); ANIM.append((o,lambda t,o=o,a=a,b=b,c=c:setattr(o,'location',(a+.25*math.sin(t*1.3+c),b,(c-.55*t)%z))))
def s22():
    s=field(WHITE,seed=15,far=46,n=1900,fl=False,mtn=False,keep=((-1.3,1.6),(1.9,2.0)),r=.8,clear=((1,-5,.2,.4,1.4),)); wall(-3,(-10,10),(9,15),80,9,4,.9,(1.0,2.0)); embers()
    N=gi((.3,0,0),.15,1,rifle=False,skin=NAD); kneel(N,-.38); phone(N); h=N['foreR']
    spin(N['body'],lambda t:setattr(N['body'],'rotation_euler',(-.42+.24*ease((t-.7)/1.4),0,.0))); spin(N['head'],lambda t:setattr(N['head'],'rotation_euler',(-.12+.20*ease((t-.7)/1.2),0,.55*ease((t-1.5)/.8)-.35*ease((t-.4)/.8))))
    for i,(x,y) in enumerate(((-1.35,1.7),(1.95,2.1))):
        J=gi((x,y,0),.05,i+2); prone(J,.0,.18); aimed(J,(.08,.05,.86),(pi/2-.15,0,0)); spin(J['head'],lambda t,J=J,i=i:setattr(J['head'],'rotation_euler',(.55+.5*ease((t-1.3-.3*i)/.7),0,.3*math.sin(t+i*2)*ease((t-1.6)/.6))))
    sway([(-1.5,-.4),(2.2,-.5)],.95,amt=.05)
    return lambda t:aim(s.camera,(1.0,-3.6,1.5),V((.05,3,1.12)),32,.0)
def s23():
    s=field(WHITE,seed=16,far=40,n=1900,fl=False,mtn=False,h=1.0,clear=((-.2,-4,-.3,6,1.5),)); wall(-3,(-11,11),(13,19),90,10,4,.9,(1.1,2.2)); embers(18,3)
    for k,(x,y,ph) in enumerate(((-.45,5.4,0),(1.5,8.2,2),(-2.2,10.3,1))):
        G=empty('pair'); A=gi((-.28,0,0),0,k+1,parent=G); B=gi((.30,0,0),0,k+3,rifle=False,parent=G); ports(A); helped(A,B,ph); G.rotation_euler=(0,0,pi+(.08,-.1,.06)[k]); spin(G,lambda t,G=G,x=x,y=y,k=k:setattr(G,'location',(x-.05*t,y-1.25*t,0)))
    J=gi((3.0,6.4,0),pi-.3,4); ports(J); legs(J,1.9,.7,.45,-.2,lambda t:V((2.7-.1*t,8.4-1.3*t,0)))
    sway([(-1.9,1.2),(1.7,1.0)],.9,amt=.05)
    return lambda t:aim(s.camera,V((-.2,-2.6-.35*t,1.25)),V((.0,7,1.35)),33,.012*math.sin(t*1.6))
def s24():
    s,_=lost(NIGHT); f=ico(.22,mat('#fff3c8',1.4,1,False),None); f.visible_shadow=False; f2=ico(.6,mat('#ffe9a8',1.1,.25,False),None); f2.visible_shadow=False; so=bpy.data.objects['sun']; so.data.color=hexc('#ffe3ae'); so.data.energy=2.1
    P=lambda t:V((4.5+1.4*math.sin(t*1.5),14,12.5-.8*t))
    spin(f,lambda t:setattr(f,'location',P(t))); spin(f2,lambda t:setattr(f2,'location',P(t))); spin(so,lambda t:setattr(so,'rotation_quaternion',(P(t)*V((1,.5,.55)) if False else V((P(t).x*1.4,9,11))).to_track_quat('Z','Y')))
    for i in range(60): rd=random.Random(i); q=V((rd.uniform(-1,1),1.2,rd.uniform(.25,1.2))).normalized()*900; o=ico(rd.uniform(.7,1.4),mat('#cfdcff',1,1,False),None,q,1)
    for x,y,t0 in ((-17,34,.35),(15,38,.95),(-4,42,1.5)): pixel_fx('explosions/big-explosion',(x,y,.5),.55,t0,(0,-1),speed=1.3)
    tracers([(19*math.cos(a),19*math.sin(a),1.3) for a in (.6,1.4,2.5,3.6)],(0,0,2.1),7,.30,.24,5,spread=4)
    return lambda t:aim(s.camera,V((-3.2+.9*t,-10.5+.3*t,4.6-.2*t)),V((.2,5,2.9)),31,.03)
def s24b():
    s,M=lost({**DAY,'sun':(-.5,.45,.5)},0,8); 
    for i in range(9):
        J=gi((0,0,0),pi,i+1,radio=i==2); ports(J); x=-4+i*1.15+.4*(i%2); y=9+1.5*(i%3); legs(J,2.0,i*1.3,.5,-.14,lambda t,x=x,y=y:V((x*.9,y-1.7*t,1.6*math.exp(-((x*.9)**2+(y-1.7*t)**2)/90))))
    J=gi((-1.5,1.6,1.58),-.1,2,rifle=False); 
    def up(t): k=ease((t-.2)/.7); pose(J,legL=1.45*(1-k),shinL=-1.5*(1-k),legR=-.12*(1-k),shinR=-1.45*(1-k),body=-.25*(1-k)); J['root'].location=(-1.5,1.6,1.32-.47*(1-k)); reach(J,'R',V((.35,.2,.3)).lerp(V((.45,.12,1.02)),ease((t-.5)/.5)),(1,-.2,-.5))
    spin(J['body'],up); [spin(J[n],lambda t:None) for n in ('legL','legR','shinL','shinR','root','armR','foreR')]
    return lambda t:aim(s.camera,V((-1.0+.25*t,-6.6+.3*t,4.0)),V((-.3,6,1.9)),29,-.02)
def s25():
    s=reset({**DAWN,'sun':(-.45,.6,.28)}); ground(260,lambda x,y:-.02,('#9a7f5c','#a68a62','#8f7552'),40); blades(scatter(1700,-22,22,1.4,42,4,lambda x,y:abs(x)<.0),('#b89a68','#c9aa74','#a68658','#94764e'),1.0,.045,4); treeline(70,-50,50,18,5,(9,13)); hills(620,95,'#8d7a86',7,1900); hills(1000,190,'#a98d94',9,3000)
    q=V((-.13,.8,.115)).normalized()*1500; disc(None,q,-q,75,mat('#fff0c8',1.05,1,False),32); disc(None,q*1.01,-q,100,mat('#ffd39c',1,1,False),32)
    s.cycles.samples=3; e=empty('memorial'); r=m16(e,True,(0,0,.86),(-pi/2,0,0)); h=empty('h',e,(0,-.02,1.24)); m1(h,-.02,1.05); K=mat('#2c241e')
    for sx in (-1,1): box((.105,.29,.09),K,e,(sx*.10,-.18,.045)); tube((sx*.10,-.08,.05),(sx*.10,-.07,.30),.062,.07,mat('#4a4c34'),e,7)
    sway([(-1.0,.5),(.95,.6),(1.5,.1),(-1.6,.2),(.45,1.2),(-.4,1.3)],.95,cols=('#b89a68','#c9aa74','#a68658'),amt=.08)
    return lambda t:aim(s.camera,V((-.65+.16*t,-3.5-.18*t,.78+.05*t)),V((0,0,1.02+.03*t)),36,0)
def s26():
    s=reset(dict(sun=(.75,.55,.5),sunc='#ffdca8',sunp=2.5,amb_up='#8d8a96',amb_dn='#5c4a48',fog='#3a3038',fogd=0,sky_top='#3a3038',sky_hor='#3a3038',sky_bot='#3a3038',ao=.3)); W=mat('#6f6058'); box((12,.2,8),W,None,(0,-2.6,1)); box((1.5,.12,1.9),mat('#3f2f28'),None,(-1.15,-2.45,1.0)); box((1.36,.13,1.76),mat('#c8a36a'),None,(-1.15,-2.43,1.0))
    P=empty('pic',None,(-1.15,-2.35,1.0)); obj('sky',[(-.6,0,-.8),(.6,0,-.8),(.6,0,.8),(-.6,0,.8)],[(0,1,2,3)],mat('#e8c890'),None,P); obj('hill',[(-.6,.01,-.8),(.6,.01,-.8),(.6,.01,.05),(.2,.01,.28),(-.15,.01,.12),(-.6,.01,.2)],[(0,1,2,3,4,5)],mat('#7d8f6a'),None,P); obj('gr',[(-.6,.02,-.8),(.6,.02,-.8),(.6,.02,-.35),(-.6,.02,-.28)],[(0,1,2,3)],mat('#c2a566'),None,P)
    tube((1.35,-1.9,-1.6),(1.35,-1.9,.55),.03,.03,mat('#2c2622'),None,6); loft([ring_z(.5,.36,.36,10),ring_z(.95,.22,.22,10)],mat('#ffdf9c',1.05),None,None,loc=(1.35,-1.9,0)); box((1.5,.28,1.5),mat('#5a3a30'),None,(0,-.42,-.38))
    s.cycles.samples=3; e=empty('him'); b,h=bust(e,'#e8e3d6',None,'#c9c4bc',None,chev=0,skin='#cf9c78',older=True,coat='#39435a'); obj('shirt',[(-.10,.232,.16),(.10,.232,.16),(.02,.236,-.34),(-.02,.236,-.34)],[(0,1,2,3)],mat('#e8e3d6'),None,b); spin(h,lambda t:setattr(h,'rotation_euler',(-.02-.09*ease((t-1.1)/.8),0,-.38+.22*ease((t-.2)/1.2)))); spin(b,lambda t:setattr(b,'location',(0,0,.007*math.sin(t*2))))
    return lambda t:aim(s.camera,V((-.72+.10*t,2.75-.16*t,.55)),(.02,0,.36),41,0)
def s27():
    s=creek({**FIGHT,'sun':(.25,.85,.34),'sunc':'#ffc787'},seed=7,near=False); line_men((-3.6,-2.45,1.75,3.0),2,True)
    N=gi((0,0,0),0,1,skin=NAD,bay=True); ports(N,(.10,.28,.12),(.35,.25,.55)); over(N,.25,.15,.2,2.9,0,-.30); tracers([(-13,60,1.4),(3,60,1.4),(10,61,1.8)],(0,-3,2.0),9,.34,.14,4,spread=4)
    return lambda t:bankcam(s,t)
def s28():
    s=creek(WHITE,seed=7,near=False,fl=False,far=50); wall(-3,(-12,12),(10,17),100,10,4,.9,(1.1,2.2)); embers(16,4); line_men((-3.6,-2.45,1.75,3.0),2,True)
    N=gi((0,0,0),0,1,skin=NAD); ports(N,(.10,.26,.10),(.5,.2,.6))
    def fn(t):
        y=5.0-2.55*t if t<1.25 else 5.0-2.55*1.25-.5*out((t-1.25)/.5); yaw=pi+.05; a=2*pi*2.0*t/2; s_,c=math.sin(a),math.cos(a); k=1-ease((t-1.2)/.35); pose(N,body=(-.26,0,.03*s_),legL=.55*s_*k+.12,legR=-.55*s_*k+.12,shinL=-.3-.55*max(0,c)*k,shinR=-.3-.55*max(0,-c)*k); N['root'].location=(.15,y,max(-1.12,cz(.15,y))); N['root'].rotation_euler=(0,0,yaw); N['head'].rotation_euler=(.05,0,-.9*ease((t-.35)/.35)*(1-ease((t-1.0)/.35)))
    spin(N['body'],fn); [spin(N[n],lambda t:None) for n in ('legL','legR','shinL','shinR','root','head')]
    return lambda t:bankcam(s,t)
COUNT_SHOTS=()
LABELS=[(0,3.6,['TRUE STORY'],285),(5.3,9.9,['NOVEMBER 14, 1965','IA DRANG VALLEY, VIETNAM'],285),(12.5,15.6,['CAPT. TONY NADAL','A COMPANY, 1ST BATTALION, 7TH CAVALRY'],1465),(73.8,75.5,['COL. RAMON "TONY" NADAL','SILVER STAR, IA DRANG 1965'],1465)]
SOURCE=(73.8,'SOURCE: NATIONAL PURPLE HEART HONOR MISSION')
HITS=[(HIT1,2),(HIT2,3)]
FLASHES=[(HIT2,.12)]
INSERTS=[(66.95,69.3,'number',dict(to=79,label='AMERICANS KILLED AT X-RAY'))]
def _lean(f):   # same picture, less render time
    def g(): c=f(); lean(); return c
    return g
for _n in T: globals()[_n]=_lean(globals()[_n])
