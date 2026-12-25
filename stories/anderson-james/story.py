"""anderson-james: a tune that breaks off and is picked up again."""
import random
from lp import *
SLUG='anderson-james'; FPS=30; END=74.3; PCT=67
VOICE='am_michael'; SPEED=1.08
SAY={'February 27th, 1967':'February twenty-seventh, nineteen sixty-seven','1966':'nineteen sixty-six','1968':'nineteen sixty-eight','1942':'nineteen forty-two','2009':'two thousand and nine','DMZ':'D M Z','Cam Lo':'Cahm Low','Anderson Jr.':'Anderson Junior','200':'two hundred'}
L=[
("s01","A grenade lands in a group of Marines.",0.25),
("s02","There's no time to throw it back.",0.5),
("s03","The Marine it rolls up to is twenty years old.",0.5),
("s04","James Anderson Jr. grew up in Compton, California.",0.2),
("s05","The first boy, after five sisters.",0.35),
("s06","He played clarinet in the school band.",0.2),
("s07","He sang in the church choir.",0.3),
("s08","In 1966, he joined the Marines.",0.4),
("s09","By December, he was in Vietnam, just south of the DMZ.",0.45),
("s10","February 27th, 1967. A Marine patrol is surrounded.",0.35),
("s11","The next day, his platoon leads the way in to get them out.",0.35),
("s12","They make it 200 meters.",0.55),
("s13","Now they're pinned down, bunched together, twenty meters from the guns.",0.3),
("s14","What can one private do for all of them?",0.6),
("s15","Then, the grenade.",0.5),
("s16","He reaches out. He pulls it to his chest.",0.25),
("s17","And he curls himself around it.",2.9),
("s18","The Marines beside him lived.",0.9),
("s20","In 1968, his parents accepted his Medal of Honor.",0.3),
("s21","Until 1942, the Marine Corps wouldn't even take Black recruits.",0.25),
("s22","He was the first Black Marine to receive that medal.",0.4),
("s23","A Navy ship carried his name until 2009.",0.55),
("s24","There was no time to throw it back.",0.35),
("s25","So James Anderson held on.",1.6),
]
T={'s01':(0,2.4),'s02':(2.4,4.35),'s03':(4.35,7.1),'s04':(7.1,10.9),'s05':(10.9,13.2),'s06':(13.2,15.3),'s07':(15.3,17.0),'s08':(17.0,20.3),'s09':(20.3,24.6),
   's10':(24.6,27.6),'s10b':(27.6,29.95),'s11':(29.95,33.55),'s12':(33.55,35.8),'s13':(35.8,37.9),'s13b':(37.9,39.85),'s14':(39.85,42.5),'s15':(42.5,44.0),'s16':(44.0,46.4),'s17':(46.4,48.4),'s17b':(48.4,50.85),
   's18':(50.85,53.4),'s20':(53.4,55.6),'s20b':(55.6,57.45),'s21':(57.45,59.7),'s21b':(59.7,62.3),'s22':(62.3,65.35),'s23':(65.35,69.0),'s24':(69.0,71.0),'s25':(71.0,74.3)}
HIT1=.40; HIT2=35.45; HIT3=43.40   # grenade on the ground; first round into a tree; grenade again. Nothing on his death.
JUN=dict(sun=(-.5,-.42,.72),sunc='#ffe9b0',sunp=3.1,amb_up='#b4c69c',amb_dn='#6d7356',fog='#c3c793',fogd=30,sky_top='#8fb0a0',sky_hor='#e6dfae',sky_bot='#a9b07c',ao=.4)
WAR=dict(sun=(-.5,-.45,.66),sunc='#ffd596',sunp=3.1,amb_up='#a3b59a',amb_dn='#666752',fog='#a9aa7c',fogd=22,sky_top='#6f8a86',sky_hor='#d9cb93',sky_bot='#8f9468',ao=.4)
HOME=dict(sun=(-.5,-.55,.5),sunc='#ffe3b0',sunp=2.7,amb_up='#a9bfe6',amb_dn='#8f7a80',fog='#f9d9b0',fogd=260,sky_top='#4f94d2',sky_hor='#fde2b6',sky_bot='#f3cfae',ao=.4)
GOLDH=dict(sun=(-.45,.7,.28),sunc='#ffc080',sunp=2.7,amb_up='#a795bd',amb_dn='#8f6068',fog='#fbbd84',fogd=260,sky_top='#5b6aa6',sky_hor='#ffcf90',sky_bot='#f6b184',ao=.35)
HIM='#74492f'; SKB=('#6b432c','#7d5236','#5c3925','#8a5c3d'); SKW=('#dca57e','#c98f68','#e0ae88'); INK='#17120f'
OD,OD2,VEST='#66704a','#5f6a40','#4d5538'
GR=('#5f8b3c','#4f7a35','#739b45','#3f6a33'); PL={}
def rs(look):
    PL.clear(); s=reset(look); s.cycles.samples=2; s.cycles.use_light_tree=False; return s   # 2 clean samples are enough in busy shots; FINE shots take 3
def sun_disc(r,dist,el,az=0,col='#fff0c8',halo='#ffd39c'):
    q=V((math.sin(az)*math.cos(el),math.cos(az)*math.cos(el),math.sin(el)))*dist; n=-q; disc(None,q*1.01,n,r*1.35,mat(halo,1,1,False),32); disc(None,q,n,r,mat(col,1.05,1,False),32)
def sky_wall(col,y): return quads([((0,y,20),(200,0,0),(0,0,80))],mat(col,1,1,False))
# ---- jungle: a few plant meshes, used many times
def plant(kind,seed,cols=GR):
    k=(kind,seed,cols)
    if k in PL: return PL[k]
    rd=random.Random(seed*7+len(kind)); vs=[];fs=[];mi=[]
    def leaf(a,L,up,w,droop,base=(0,0,0),n=4):
        d=V((math.cos(a),math.sin(a),0)); s=V((-d.y,d.x,0)); c=rd.randrange(len(cols)); b=len(vs)
        for i in range(n+1):
            u=i/n; p=V(base)+d*L*u*(1-.15*u)+V((0,0,up*math.sin(u*pi*.62)-droop*u**2.4)); q=w*math.sin(pi*(.08+.90*u))**.8
            vs.extend([p+s*q+V((0,0,q*.35)),p,p-s*q+V((0,0,q*.35))])
        for i in range(n): j=b+i*3; fs.extend([(j,j+1,j+4,j+3),(j+1,j+2,j+5,j+4)]); mi.extend([c,(c+1)%len(cols)])
    def blob(c,r,seed,sub=1,flat=.7):
        import bmesh; bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=r); bm.verts.ensure_lookup_table(); b=len(vs); q=random.Random(seed)
        for v in bm.verts: k_=1+q.uniform(-.17,.17); vs.append(V((v.co.x*k_,v.co.y*k_,v.co.z*k_*flat))+V(c))
        for f in bm.faces: fs.append(tuple(b+v.index for v in f.verts)); mi.append(q.randrange(len(cols)))
        bm.free()
    if kind=='broad':
        for i in range(8): leaf(2*pi*i/8+rd.uniform(-.3,.3),rd.uniform(.7,1.15),rd.uniform(.5,1.0),rd.uniform(.12,.19),rd.uniform(.1,.5))
    if kind=='fern':
        for i in range(12): leaf(2*pi*i/12+rd.uniform(-.2,.2),rd.uniform(.5,.8),rd.uniform(.25,.5),.055,.2)
    if kind=='grass':
        for i in range(26):
            a=rd.uniform(0,2*pi); o=(rd.uniform(-.28,.28),rd.uniform(-.28,.28),0); leaf(a,rd.uniform(.15,.55),rd.uniform(.8,1.35),.022,rd.uniform(0,.5),o,3)
    if kind=='litter':
        for i in range(60): leaf(rd.uniform(0,2*pi),rd.uniform(.06,.14),rd.uniform(.004,.03),rd.uniform(.014,.03),0,(rd.uniform(-1,1),rd.uniform(-1,1),rd.uniform(.004,.02)),2)
    if kind=='crown':
        for i in range(7): a=rd.uniform(0,2*pi); q=rd.uniform(0,.75); blob((q*math.cos(a),q*math.sin(a),rd.uniform(-.1,.35)),rd.uniform(.38,.6),seed*9+i)
    me=obj(kind,vs,fs,[mat(c) for c in cols],mi); d=me.data; bpy.data.objects.remove(me); PL[k]=d; return d
def put(kind,seed,loc,sc=1,rot=0,cols=GR,parent=None):
    o=bpy.data.objects.new(kind,plant(kind,seed,cols)); bpy.context.scene.collection.objects.link(o); o.parent=parent; o.location=loc; o.scale=(sc,)*3 if not isinstance(sc,tuple) else sc; o.rotation_euler=(0,0,rot); return o
def jtree(x,y,h,r,seed,crown=True,cols=('#4f7a35','#5d8a3c','#436c30'),trunk='#6b5a42'):
    rd=random.Random(seed); T_=mat(trunk); b=V((x,y,-.1)); m=b+V((rd.uniform(-.3,.3),rd.uniform(-.3,.3),h*.5)); t=b+V((rd.uniform(-.8,.8),rd.uniform(-.5,.5),h)); tube(b,m,r,r*.72,T_,None,7); tube(m,t,r*.72,r*.5,T_,None,7)
    for i in range(4): a=2*pi*i/4+rd.random(); d=V((math.cos(a),math.sin(a),0)); s=V((-d.y,d.x,0))*r*.22; obj('butt',[b+d*r*2.6+s,b+d*r*2.6-s,b+V((0,0,r*4.6))+d*r*.6,b],[(0,1,2),(0,2,3),(1,3,2)],T_)
    if crown: put('crown',seed%4,t,h*.34,rd.random()*6,cols)
def sway(o,a=.05,ph=0): r=o.rotation_euler.copy(); ANIM.append((o,lambda t:setattr(o,'rotation_euler',(r[0]+a*math.sin(t*1.9+ph),r[1]+a*math.sin(t*1.5+ph*2),r[2]))))
def scatter(seed,n,xr,yr,keep=lambda x,y:True,kinds=('broad','fern','grass'),sc=(.7,1.4),mv=False,cols=GR):
    rd=random.Random(seed)
    for i in range(n):
        x,y=rd.uniform(*xr),rd.uniform(*yr); k=rd.choice(kinds); q=rd.uniform(*sc); r=rd.random()*6; s=rd.randrange(4)
        if keep(x,y): o=put(k,s,(x,y,-.03),q,r,cols); mv and sway(o,.05,i)
def floor(size=60,n=30,cols=('#8a7f4c','#7d7644','#988b56'),amp=.18): return terrain(size,n,amp,5,cols,(0,0,-amp*.55),3)
def beam(p,q,r0,r1,a=.10,col='#fff0b8'):
    o=tube(p,q,r0,r1,mat(col,1.0,a,False),None,7); o.visible_shadow=False; return o
# ---- gear
def helmet(hd,z=0,k=1.0,seed=1):
    """M1 with a leaf-pattern cover and band. z = brim height, k = head half width / .135"""
    rd=random.Random(seed); R=lambda zz,w,d,y=0:[(a*k,(b+y)*k,z+zz*k) for a,b,_ in ring_z(0,w,d,12)]
    loft([R(-.055,.158,.188,.004),R(-.045,.172,.205,.006),R(.0,.165,.192),R(.075,.152,.178),R(.135,.11,.13),R(.165,.045,.055)],[mat(c) for c in ('#66703f','#7f8450','#535d36','#8b7a50')],lambda p:rd.choice((0,0,0,1,2,2,3)),hd,'helmet'); loft([R(.0,.168,.195),R(.022,.166,.192)],mat('#3f452c'),None,hd,'band')
def m14(parent=None,loc=(0,0,0),rot=(0,0,0)):
    """rifle along +Y, grip at the origin, up +Z"""
    e=empty('m14',parent,loc,rot); W,D=mat('#6d4529'),mat('#2b2c2c'); vs=[]
    loft([[(-.018,-.34,.02),(.018,-.34,.02),(.018,-.34,-.10),(-.018,-.34,-.10)],[(-.016,-.05,.035),(.016,-.05,.035),(.016,-.07,-.02),(-.016,-.07,-.02)],[(-.02,.02,.045),(.02,.02,.045),(.02,.02,-.012),(-.02,.02,-.012)],[(-.016,.44,.04),(.016,.44,.04),(.016,.44,.0),(-.016,.44,.0)]],W,None,e)
    box((.03,.22,.03),D,e,(0,.09,.058)); tube((0,.2,.05),(0,.74,.045),.010,.009,D,e,5); box((.024,.07,.13),D,e,(0,.11,-.075),(-.12,0,0)); box((.006,.02,.03),D,e,(0,.68,.066)); return e
def grenade(parent=None,k=1):
    """stick grenade: iron head, wooden handle, along Z"""
    e=empty('grenade',parent); e.scale=(k,)*3; I,W=mat('#3f4340'),mat('#a9794a'); tube((0,0,.0),(0,0,.095),.029,.029,I,e,9); tube((0,0,.095),(0,0,.107),.029,.018,I,e,9); tube((0,0,.0),(0,0,-.012),.029,.017,I,e,9); tube((0,0,-.01),(0,0,-.115),.014,.017,W,e,7); tube((0,0,-.115),(0,0,-.13),.018,.018,I,e,7); return e
def kit(J,seed,pack=False,vest=True):
    b=J['body']
    if vest: loft([ring_z(.02,.225,.17),ring_z(.25,.235,.175),ring_z(.44,.25,.16),ring_z(.525,.14,.11)],mat(VEST),None,b,'vest')
    loft([ring_z(-.06,.2,.15),ring_z(.0,.2,.15)],mat('#4e5337'),None,b)
    for sx in (-1,1): box((.1,.07,.12),mat('#6a6f49'),b,(sx*.13,.16,-.04)); ico(.06,mat('#4c5238'),b,(sx*.17,-.13,-.05),1,scale=(.8,.7,1.3))
    if pack: box((.32,.17,.36),mat('#5a6040'),b,(0,-.24,.28),(-.05,0,0)); tube((-.2,-.25,.5),(.2,-.25,.5),.07,.07,mat('#6e7350'),b,7)
    helmet(J['head'],.05,.98,seed)
def marine(skin,seed=0,loc=(0,0,0),rot=0,parent=None,pack=True,h=1.78,helm=True):
    J=fig(OD if seed%2 else OD2,OD2,skin,INK,None,OD if seed%2 else OD2,parent,loc,rot,h); kit(J,seed,pack); return J
def hold(J,loc,rot):
    """rifle across the body, both hands on it"""
    r=m14(J['body'],loc,rot); M=Matrix.LocRotScale(V(loc),Euler(rot),None); reach(J,'R',M@V((0,-.03,-.05)),(.5,-.6,-1)); reach(J,'L',M@V((0,.30,-.02)),(-.6,-.3,-1)); return r
def walk(J,path,rate=4.6,ph=0,amp=.36,lean=-.10,crouch=0,on=lambda t:1):
    def w(t):
        k=on(t); a=math.sin(t*rate+ph)*k; c=math.cos(t*rate+ph)*k; J['root'].location=V(path(t))-V((0,0,crouch*.16)); pose(J,body=lean-crouch*.25,legL=amp*a+crouch*.5,legR=-amp*a+crouch*.5,shinL=-.14-.45*max(0,c)-crouch*.8,shinR=-.14-.45*max(0,-c)-crouch*.8,head=.08+crouch*.25)
    ANIM.append((J['root'],w)); [ANIM.append((J[n],lambda t:None)) for n in ('body','head','legL','legR','shinL','shinR')]
def prone(x,y,yaw,skin,seed,rifle=True,look=1.05,parent=None,z=0,jit=1):
    P=empty('prone',parent,(x,y,z),(0,0,yaw)); J=marine(skin,seed,parent=P,pack=False); J['root'].rotation_euler=(-pi/2,0,0); J['root'].location=(0,-1.0,.17); rd=random.Random(seed)
    pose(J,body=.16,legL=(0,-.16-.2*rd.random(),0),legR=(0,.16+.2*rd.random(),0),shinL=-.1,shinR=-.1); J['head'].rotation_euler=(look,0,0)
    if rifle: hold(J,(.10,.10,.62),(pi/2,0,0))
    else: reach(J,'L',(-.2,.12,.85),(-1,0,.2)); reach(J,'R',(.22,.12,.80),(1,0,.2))
    if jit: ANIM.append((J['head'],lambda t:setattr(J['head'],'rotation_euler',(look+.05*math.sin(t*5+seed),0,.12*math.sin(t*2.3+seed*2)))))
    J['P']=P; return J
def muzzle(loc,seed,on=lambda t:1,r=.16,rate=.33,col='#ffcf5a'):
    o=ico(r,mat(col,1.15),None,loc,1,.35,(1,1,.8),seed); o.visible_shadow=False; o2=ico(r*1.9,mat('#ffa648',1.0,.16,False),None,loc,1,.2,seed=seed); o2.visible_shadow=False
    def fn(t):
        q=on(t) and random.Random(int(t*30)//2*131+seed*17).random()<rate; o.scale=o2.scale=(1,)*3 if q else (.0001,)*3
    ANIM.append((o,fn)); ANIM.append((o2,lambda t:None))
def tracer(a,b,t0,every,seed,v=60,L=1.6,col='#c9ff9e',r=.014):
    a,b=V(a),V(b); d=(b-a).normalized(); D=(b-a).length; o=tube((0,0,-L/2),(0,0,L/2),r*.4,r,mat(col,1.25,1,False),None,4); o.visible_shadow=False; o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y')
    def fn(t):
        u=(t-t0)
        if u<0: o.scale=(.0001,)*3; return
        n=int(u/every); s=(u-n*every)*v; j=random.Random(seed+n); w=V((j.uniform(-.7,.7),0,j.uniform(-.25,.35))); o.scale=(1,)*3 if s<D else (.0001,)*3; o.location=a+w+d*s
    ANIM.append((o,fn))
def falling(n,box_,seed,cols=('#8fb050','#a7b75a','#6f9a40'),v=.7,s=.07,t0=-9):
    rd=random.Random(seed)
    for i in range(n):
        o=obj('leaf',[(0,-s,0),(s*.45,0,.01),(0,s,0),(-s*.45,0,.01)],[(0,1,2),(0,2,3)],mat(rd.choice(cols))); a,b,c=[rd.uniform(*q) for q in box_]; H=box_[2][1]-box_[2][0]; q=rd.uniform(.7,1.3)
        ANIM.append((o,lambda t,o=o,a=a,b=b,c=c,q=q:(setattr(o,'location',(a+.25*math.sin(t*1.7+c*5),b+.2*math.cos(t*1.3+c*3),box_[2][0]+(c-box_[2][0]-v*q*max(0,t-t0))%H)),setattr(o,'rotation_euler',(t*2*q+c,t*1.6+a,c)))))
def motes(n,box_,seed=1,r=.008,col='#fff0c0'):
    rd=random.Random(seed)
    for i in range(n): o=ico(r*rd.uniform(.6,1.4),mat(col,1,1,False),None,sub=1); a,b,c=[rd.uniform(*q) for q in box_]; ANIM.append((o,lambda t,o=o,a=a,b=b,c=c:setattr(o,'location',(a+.12*math.sin(t*.8+c*9),b+.1*math.cos(t*.7+a*5),c+.07*t+.05*math.sin(t+a)))))
def bird(path,seed=0,s=.5,col='#f2efe0',rate=11):
    g=empty('bird'); W=mat(col); g.scale=(s,)*3; loft([[(x*.1,-.5,z*.05) for x,z in ((1,0),(0,1),(-1,0),(0,-1))],[(x*.13,.1,z*.12) for x,z in ((1,0),(0,1),(-1,0),(0,-1))],[(x*.03,.6,z*.03+.05) for x,z in ((1,0),(0,1),(-1,0),(0,-1))]],W,None,g); A=[]
    for sx in (1,-1): A.append((sx,obj('w',[(0,.25,0),(0,-.2,0),(sx*1.1,-.2,.0),(sx*.6,.2,.05)],[(0,1,2,3)],W,None,g)))
    def fn(t):
        p=V(path(t)); d=V(path(t+.03))-p; g.location=p; g.rotation_euler=(0,0,math.atan2(-d.x,d.y)) if d.length>1e-5 else (0,0,0)
        for sx,w in A: w.rotation_euler=(0,sx*(.15-.75*math.sin(t*rate+seed*1.7)),0)
    ANIM.append((g,fn)); [ANIM.append((w,lambda t:None)) for _,w in A]
# ---- him
def recolor(hd,skin,nose,lip,wide=1.25):
    for o in hd.children:
        if o.type!='MESH' or not o.data.materials: continue
        n=o.data.materials[0].name
        if n.startswith('lp_#d2966e'): o.data.materials[0]=mat(nose); o.scale=(wide,.92,.92)
        if n.startswith('lp_#9c5a48'): o.data.materials[0]=mat(lip); o.scale=(1.05,1,1.35)
def james(kind,parent=None,helm=True):
    """portrait of James Anderson Jr. kind: field (utilities, vest, helmet), blues, shirt"""
    if kind=='field': b,h=bust(parent,OD,None,INK,None,None,0,HIM)
    elif kind=='blues': b,h=bust(parent,'#1f2740',None,INK,None,None,0,HIM)
    else: b,h=bust(parent,'#f1ead9','#33415f',INK,None,None,0,HIM)
    recolor(h,HIM,'#6a412a','#5f342a')
    if kind=='field':
        loft([ring_z(-.9,.36,.25),ring_z(-.35,.385,.255),ring_z(-.02,.38,.245),ring_z(.10,.30,.22),ring_z(.16,.2,.17)],mat(VEST),None,b,'vest'); box((.03,.02,.8),mat('#3c422d'),b,(0,.262,-.36))
        for sx in (-1,1): box((.13,.05,.15),mat('#565c3e'),b,(sx*.17,.25,-.34))
        if helm: helmet(h,.305,1.12,5); [tube((sx*.165,.03,.27),(sx*.15,.06,.1),.007,.007,mat('#4b5136'),h,4) for sx in (-1,1)]
    if kind=='blues':
        C,R,G=mat('#1f2740'),mat('#b3232c'),mat('#e2b04a',.75)
        loft([ring_z(.17,.125,.115,10),ring_z(.275,.112,.105,10)],C,None,b,'collar'); loft([ring_z(.272,.114,.107,10),ring_z(.284,.112,.105,10)],R,None,b)
        for o in list(b.children):
            if o.name.startswith('collar') and len(o.data.vertices)==4: bpy.data.objects.remove(o)
        for o in list(b.children):
            if o.name.startswith('box'): bpy.data.objects.remove(o)
        box((.012,.012,1.1),R,b,(.028,.216,-.4))
        for i in range(5): ico(.02,G,b,(0,.222,.09-.15*i),1)
        for sx in (-1,1): ico(.018,G,b,(sx*.05,.117,.225),1)
        for sx in (-1,1):
            z=-.12; obj('chev',[(sx*.405-.07,.112,z-.05),(sx*.405,.126,z),(sx*.405+.07,.10,z-.05),(sx*.405+.07,.10,z-.075),(sx*.405,.126,z-.025),(sx*.405-.07,.112,z-.075)],[(0,1,4,5),(1,2,3,4)],G,None,b)
        k=1.12; z=.30; r=lambda zz,w,d,n=12:[(x*k,y*k,z+zz*k) for x,y,_ in ring_z(0,w,d,n)]
        loft([r(-.01,.152,.17),r(.045,.156,.174)],mat('#1b2033'),None,h); loft([r(.045,.158,.176),r(.09,.205,.225),r(.115,.2,.22),r(.13,.1,.11)],mat('#f4f1e8'),None,h); box((.25,.13,.014),mat('#121118'),h,(0,.215,z-.005),(-.32,0,0)); ico(.03,G,h,(0,.205,z+.075),1)
    return b,h
def clarinet(parent,a,b_):
    """black tube with silver rings and a bell, mouthpiece at a, bell at b_"""
    a,b_=V(a),V(b_); d=b_-a; K,S=mat('#1d1a1c'),mat('#cfd4d8'); q=lambda u:a+d*u
    tube(q(0),q(.12),.007,.013,K,parent,7); tube(q(.12),q(.86),.0135,.015,K,parent,8); tube(q(.86),q(1),.016,.038,K,parent,9)
    for u in (.13,.5,.86): tube(q(u),q(u+.012),.018,.018,S,parent,8)
    s=d.cross(V((1,0,0))).normalized(); s=-s if s.y<0 else s
    for i in range(9): c=q(.2+.07*i+(.03 if i>3 else 0))+s*.016; box((.014,.014,.014),S,parent,c)
    tube(q(.18)+s*.022+V((.012,0,0)),q(.8)+s*.022+V((.012,0,0)),.003,.003,S,parent,4)
def play(J,look=.05):
    """standing player: clarinet from the mouth down and out"""
    clarinet(J['body'],(0,.145,.665),(0,.44,.16)); reach(J,'L',(-.02,.30,.44),(-1,-.1,-.6)); reach(J,'R',(.03,.385,.31),(1,-.1,-.6)); J['head'].rotation_euler=(-look,0,0)
# ---- shots
GL=(-1.6,.2); 
def nade_drop(p0,vel,spin,t0=0,rot=(.4,1.2,.3),z=0):
    """a real fall and roll (Rapier). Returns the grenade's empty"""
    g=grenade(); e=empty('hold'); g.parent=None; g.location=p0; g.rotation_euler=rot
    simulate([rigid(g,(.03,.03,.12),vel,spin,hold=t0,bounce=.25,friction=.9,drag=.3)],4,z,gravity=-9.8); return g
def s01():   # ground level: it lands between them
    s=rs({**WAR,'ao':.25}); floor(40,40,amp=.05)
    g=nade_drop((-.50,1.05,1.06),(1.0,-1.35,-.4),(5,3,2)); g.scale=(1.3,)*3
    for x,y,yaw,i in ((-.82,1.25,-.1,0),(.02,1.6,.05,1),(.86,1.3,.2,2)): prone(x,y+1.0*0,yaw+pi,(SKW[0],SKB[1],SKW[1])[i],i+1,look=.95)
    for i in range(3): put('litter',i,(-.4+i*.7,.2+.5*i,0),1.1,i,('#8a7a45','#6f7a3c','#9c8a4e'))
    scatter(4,46,(-7,7),(4.6,12),sc=(.9,1.9),mv=True); scatter(8,10,(-3,3),(.2,1.6),lambda x,y:abs(x)>.85,('fern','grass'),(.35,.6))
    for i,(x,y) in enumerate(((-3.4,8),(2.6,9.5),(5,7),(-6,11))): jtree(x,y,9,.3,i)
    for i in range(4): tracer((-1.5+i,-3,1.5),(-1.5+i*1.1,14,1.3),.1*i,.5,i,50)
    falling(14,((-3,3),(1,6),(0,4)),2)
    return lambda t:aim(s.camera,V((.05,-.98+.10*t,.36))+shake(t,.012+.05*math.exp(-abs(t-HIT1)*9),9),V((.06,1.2,.12-.26*ease(t/.9))),30,.03)
def huddle(look):
    """the group on the ground, facing the guns (+Y), bunched together. He is the third"""
    s=rs(look); floor(40,40,amp=.10); H=[]
    for i,(x,y,yaw,sk) in enumerate(((-1.75,-.15,.10,SKW[1]),(-.95,.15,.03,SKW[0]),(0,0,-.02,HIM),(.98,.18,-.05,SKB[1]),(1.8,-.2,-.12,SKW[2]))): H.append(prone(x,y,yaw,sk,i+1))
    scatter(5,60,(-5,5),(-5,6),lambda x,y:not(-2.6<x<2.6 and -2.6<y<1.7),('broad','fern','grass'),(.5,1.0)); return s,H
def s02():   # overhead
    s,H=huddle({**WAR,'fogd':60}); g=grenade(None,1.9); g.location=(.42,.62,.05); g.rotation_mode='QUATERNION'
    ANIM.append((g,lambda t:(setattr(g,'location',(.62-.16*out(t/.9),.70-.1*out(t/.9),.05)),setattr(g,'rotation_quaternion',Euler((0,pi/2,.5+1.2*out(t/.9))).to_quaternion()@Euler((0,0,-6*out(t/.9))).to_quaternion()))))
    for i in range(5): tracer((-1.8+i*.9,9,.75),(-1.8+i*.9,-9,.95),.05*i,.42+.06*i,i,v=55)
    falling(16,((-3,3),(-3,3),(0,3.5)),5)
    return lambda t:aim(s.camera,V((.22,-.55+.2*t,5.7-.75*t))+shake(t,.04,9),V((.22,.22,0)),36,-.12+.08*t)
def bg_jungle(seed=1,y=(-14,-3),x=(-7,7)): 
    scatter(seed,56,x,y,sc=(1.0,2.0),mv=True); [jtree(a,b,9,.3,i) for i,(a,b) in enumerate(((-3,-9),(2.4,-8),(5,-12),(-6.5,-12),(.2,-13)))]
def s03():   # low, close: he sees it
    s=rs({**WAR,'fogd':14,'sun':(-.55,.62,.6),'ao':.25}); floor(40,20); bg_jungle(3); e=empty('him',None,(0,0,.62),(-.42,0,0)); b,h=james('field',e)
    ANIM.append((h,lambda t:setattr(h,'rotation_euler',(.36-.34*ease((t-.35)/.5),0,.16-.40*ease((t-.35)/.5)))))
    for i in range(3): tracer((-1.4+i*1.5,4,2.1),(-3+i*3,-14,2.4),.15*i,.55,i,45)
    falling(12,((-2,2),(-4,1),(0,3)),4)
    put('fern',1,(-.75,.55,0),1.0); put('broad',2,(.85,.35,0),.9)
    return lambda t:aim(s.camera,V((.25-.10*t,2.45-.16*t,.80))+shake(t,.02,7),V((0,0,1.08)),44,.02)
def house(loc,rot,wall,roof='#8c5a48',parent=None,trim='#f6efe0'):
    e=empty('house',parent,loc,(0,0,rot)); W,R,T_,G=mat(wall),mat(roof),mat(trim),mat('#4b6470'); box((9,7,3),W,e,(0,0,1.5))
    loft([[(-5.1,-4.6,3.0),(5.1,-4.6,3.0),(5.1,4.2,3.0),(-5.1,4.2,3.0)],[(-3.2,-.3,4.7),(3.2,-.3,4.7),(3.2,.1,4.7),(-3.2,.1,4.7)]],R,None,e)
    box((3.6,1.8,.35),mat('#c9bba4'),e,(0,-4.2,.17)); [tube((x,-4.9,.3),(x,-4.9,3.0),.09,.09,T_,e,6) for x in (-1.7,1.7)]
    box((1.1,.1,2.2),mat('#7a3b34'),e,(0,-3.55,1.45)); [(box((1.75,.1,1.35),T_,e,(x,-3.52,1.75)),box((1.5,.12,1.1),G,e,(x,-3.55,1.75))) for x in (-2.9,2.9)]; return e
def sedan(loc,rot,col):
    e=empty('car',None,loc,(0,0,rot)); C,G,K,S=mat(col),mat('#8fb3c4'),mat('#231f20'),mat('#e4e2da'); P=lambda y,z0,z1,w:[(-w,y,z0),(w,y,z0),(w,y,z1),(-w,y,z1)]
    loft([P(-2.4,.4,.8,.8),P(-2.2,.3,.95,.92),P(2.2,.3,.95,.92),P(2.4,.4,.82,.85)],C,None,e); loft([[(-.82,-1.7,.95),(.82,-1.7,.95),(.82,1.0,.95),(-.82,1.0,.95)],[(-.62,-1.0,1.42),(.62,-1.0,1.42),(.62,.3,1.42),(-.62,.3,1.42)]],[C,G],lambda p:0 if p.normal.z>.8 else 1,e)
    for x in (-.85,.85):
        for y in (-1.45,1.45): tube((x-.08,y,.34),(x+.08,y,.34),.34,.34,K,e,10)
    for y in (-2.42,2.42): box((1.7,.08,.14),S,e,(0,y,.45))
    return e
def street(look):
    s=rs(look); terrain(400,24,.1,20,('#8aa355','#97ae5e','#7f974c'),(0,0,-.12),4); box((9,240,.06),mat('#8f8a88'),None,(6.8,60,.0)); box((2.2,240,.08),mat('#d8cdb8'),None,(0,60,.0)); quads([((0,-20+i*3,.045),(1.1,0,0),(0,.03,0)) for i in range(50)],mat('#b7ab96')); quads([((6.8,i*8,.035),(.09,0,0),(0,1.6,0)) for i in range(14)],mat('#e8dfc4'))
    for i,c in enumerate(('#e8d3a8','#b9d0c6','#e9b99a','#d9dcc0','#c9c3dc')): house((-10.5,4+i*13,0),pi/2,c,('#8c5a48','#6f6a66')[i%2])
    for i,c in enumerate(('#d9dcc0','#e9b99a','#c4d6dc','#e8d3a8')): house((20,12+i*13,0),-pi/2,c)
    for i in range(7): palm((-2.4,2+i*9.5,0),11+(i*5%4),i,sway=.03)
    for i in range(6): palm((12.6,6+i*10,0),11+(i*3%4),i+9,sway=.03)
    sedan((9.6,14,0),0,'#5f9aa3'); sedan((4.0,33,0),0,'#b5493f'); return s
def lad(shirt='#f1ead9',pants='#4a4f66',loc=(0,0,0),rot=0,h=1.74,parent=None):
    J=fig(shirt,pants,HIM,INK,None,None,parent,loc,rot,h); return J
def s04():
    s=street({**HOME,'fogd':200}); J=lad(loc=(0,3,0),rot=pi); walk(J,lambda t:(.1,5.4-1.05*t,.04),4.9,0,.40,-.02); c=empty('case',J['foreR'],(0,0,-.36)); box((.13,.46,.24),mat('#3a2620'),c,(0,0,-.10)); box((.14,.10,.02),mat('#d9b25a'),c,(0,0,.03)); pose(J,armR=.03,foreR=.05)
    ANIM.append((J['armL'],lambda t:setattr(J['armL'],'rotation_euler',(-.35*math.sin(t*4.9),0,0)))); pose(J,foreL=.25)
    return lambda t:aim(s.camera,V((1.35-.12*t,-3.0+.15*t,1.05+.05*t)),V((-.12,7,1.95-.10*t)),30,.01)
def girl(dress,skin,h,loc,rot=0,style=0):
    p=person(dress,dress,skin,INK,h,dress,None,None,None,loc,rot); H,S=mat(INK),mat(skin); 
    if style%3==0: ico(.075,H,p,(0,-.13,1.86),1)
    if style%3==1: [ico(.07,H,p,(sx*.14,-.05,1.70),1) for sx in (-1,1)]
    if style%3==2: ico(.165,H,p,(0,-.045,1.69),2,scale=(1.02,.95,1.08))
    for sx in (-1,1): box((.024,.02,.022),mat('#1c1512'),p,(sx*.045,.133,1.672)); arm(p,(sx*.22,0,1.40),(sx*.27,.02,1.16),(sx*.22,.10,.95),mat(dress),S)
    return p
def s05():   # the family line: five girls, then a boy steps in
    s=rs({**HOME,'sun':(.5,-.6,.5),'ao':.3}); terrain(200,24,.08,20,('#8aa355','#97ae5e','#7f974c'),(0,0,-.1),4); house((0,7.6,0),0,'#e8d3a8'); box((2.2,7,.05),mat('#d8cdb8'),None,(0,0,.0))
    for i in range(3): palm((-9+i*9,16,0),10+i,i)
    for i,(c,h) in enumerate((('#c9605a',1.62),('#e2b04a',1.52),('#5f9aa3',1.42),('#d98fa6',1.31),('#8aa35f',1.20))): p=girl(c,SKB[(i*3)%4],h,(-1.42+i*.56,1.0,0),pi,i); ANIM.append((p,lambda t,p=p,i=i:setattr(p,'rotation_euler',(0,.015*math.sin(t*2+i),pi-.35*ease((t-.5-.06*i)/.5)))))
    J=lad('#7fa8c4','#5a4a3c',(1.9,1,0),pi,.98); walk(J,lambda t:(2.9-1.62*ease(t/1.35),1.0-.05*ease(t/1.35),0),9,0,.42,0,on=lambda t:1-ease((t-1.0)/.35)); ANIM.append((J['root'],lambda t:setattr(J['root'],'rotation_euler',(0,0,pi/2+pi/2*ease((t-1.05)/.4)))))
    pose(J,armL=.1,armR=.1,foreL=.2,foreR=.2)
    return lambda t:aim(s.camera,V((.30-.12*t,-5.8+.35*t,1.15)),V((-.07,1,1.36)),34,0)
def s06():   # school band, he is in front
    s=rs(dict(sun=(-.5,-.75,.55),sunc='#ffe0a8',sunp=2.6,amb_up='#a89ab0',amb_dn='#7a5a58',fog='#8a5a52',fogd=60,sky_top='#6a3a3c',sky_hor='#8a4a44',sky_bot='#6a3a3c',ao=.3)); box((16,12,.1),mat('#b07a4c'),None,(0,2,-.05)); quads([((0,-3+i*.6,.004),(8,0,0),(0,.012,0)) for i in range(16)],mat('#8c5c38'))
    vs=[(-6+i*.35,5.6+.16*(i%2),z) for z in (0,7) for i in range(35)]; obj('curtain',vs,[(i,i+1,i+36,i+35) for i in range(34)],[mat('#7c2f33'),mat('#8f3a3c')],lambda p:p.index%2)
    B=('#33415f','#33415f'); 
    for i,(x,y,z,k) in enumerate(((-1.35,1.5,.0,0),(1.35,1.5,.0,1),(-2.2,3.0,.4,2),(-.75,3.0,.4,1),(.75,3.0,.4,2),(2.2,3.0,.4,0))):
        J=fig(B[0],'#2a3148',(SKB+SKW)[(i*3+1)%7],(INK,'#3b2a1c')[i%2],None,B[0],None,(x,y,z),pi,1.7); G=mat('#e2b04a')
        if k==0: play(J)
        if k==1: tube((0,.17,.68),(0,.62,.72),.012,.014,G,J['body'],6); tube((0,.62,.72),(0,.74,.735),.02,.075,G,J['body'],10); box((.05,.2,.09),G,J['body'],(0,.38,.67)); reach(J,'L',(-.04,.36,.62),(-1,0,-1)); reach(J,'R',(.05,.42,.66),(1,0,-1))
        if k==2: tube((0,.17,.68),(0,.26,.5),.01,.012,G,J['body'],6); tube((0,.26,.5),(.02,.24,.12),.02,.035,G,J['body'],7); tube((.02,.24,.12),(.02,.36,.02),.04,.045,G,J['body'],7); tube((.02,.36,.02),(.02,.42,.22),.05,.085,G,J['body'],9); reach(J,'L',(-.05,.27,.42),(-1,0,-1)); reach(J,'R',(.06,.27,.2),(1,0,-1))
        ANIM.append((J['body'],lambda t,J=J,i=i:setattr(J['body'],'rotation_euler',(-.02+.03*math.sin(t*6+i*.4),0,0))))
    box((8,1.6,.4),mat('#9a683e'),None,(0,3.0,.2))
    J=fig(B[0],'#2a3148',HIM,INK,None,B[0],None,(0,.1,0),pi,1.76); play(J); ANIM.append((J['body'],lambda t:setattr(J['body'],'rotation_euler',(-.03+.05*math.sin(t*3),0,.10*math.sin(t*1.5)))))
    motes(20,((-2,2),(-1.5,1),(.8,3)),3)
    return lambda t:aim(s.camera,V((-1.35+.55*t,-3.2+.05*t,1.45)),V((.02,.1,1.42)),36,.01)
def s07():   # church choir against the window
    s=rs(dict(sun=(.2,-.7,.75),sunc='#ffdca0',sunp=2.6,amb_up='#b5a5bd',amb_dn='#7d6470',fog='#caa07a',fogd=70,sky_top='#5a3f55',sky_hor='#6f4c58',sky_bot='#4a3448',ao=.3)); box((12,14,.1),mat('#7d5238'),None,(0,0,-.05)); W=mat('#c9ad8c'); y=4.6
    box((12,.3,1.9),W,None,(0,y,.95)); [box((4.2,.3,9),W,None,(sx*3.75,y,4.5)) for sx in (-1,1)]
    A_=[(1.6*math.cos(a),4.2+1.9*math.sin(a)) for a in [i*pi/10 for i in range(11)]]; obj('spandrel',[(a,y-.15,b) for a,b in A_]+[(a,y-.15,9) for a,_ in A_],[(i,i+1,i+12,i+11) for i in range(10)],W)
    C=[mat(c,1.0,1,False) for c in ('#ffd98a','#f2a65a','#e0705a','#7fb0c8','#ffe9b4')]; Q=[(-1.6,1.9)]+[(-1.6,4.2)]+[(-1.6+1.6*(1-math.cos(a)),4.2+1.9*math.sin(a)) for a in (.4,.8,1.2,1.57,1.94,2.34,2.74)]+[(1.6,4.2),(1.6,1.9)]; cc=(0,3.9)
    obj('glass',[(cc[0],y,cc[1])]+[(a,y,b) for a,b in Q],[(0,i+1,(i+1)%len(Q)+1) for i in range(len(Q))],C,lambda p:p.index%5); K=mat('#4a3440')
    for a,b in Q: tube((cc[0],y-.05,cc[1]),(a,y-.05,b),.03,.03,K,None,4)
    for i in range(len(Q)): tube((*Q[i][:1],y-.05,Q[i][1]),(Q[(i+1)%len(Q)][0],y-.05,Q[(i+1)%len(Q)][1]),.07,.07,K,None,4)
    ico(.45,C[4],None,(0,y-.04,3.9),1,scale=(1,.05,1)); box((8,1.1,.45),mat('#6a4430'),None,(0,2.9,.22)); 
    for i in range(9):
        r=i>=5; x=(-1.9+(i-5)*1.27) if r else -2.2+i*1.1; me=(i==2); p=person('#7a2f3c','#7a2f3c',HIM if me else SKB[(i*3+1)%4],INK,1.76 if me else 1.62+.05*(i%3),'#7a2f3c',None,None,None,(x,2.9 if r else 1.7,.45 if r else 0),pi); obj('stole',[(-.10,.165,1.46),(0,.17,1.18),(.10,.165,1.46),(.06,.16,1.48),(0,.175,1.27),(-.06,.16,1.48)],[(0,1,4,5),(1,2,3,4)],mat('#f1e2bc'),None,p)
        loft([ring_z(.16,.31,.27),ring_z(.95,.2,.155)],mat('#7a2f3c'),None,p,'robe')
        for sx in (-1,1): box((.024,.02,.022),mat('#1c1512'),p,(sx*.045,.133,1.672)); arm(p,(sx*.22,0,1.40),(sx*.26,.12,1.18),(sx*.09,.30,1.20),mat('#7a2f3c'),mat(SKB[1]))
        box((.30,.02,.22),mat('#2a2a3a'),p,(0,.33,1.25),(-.5,0,0)); mo=box((.05,.02,.03),mat('#3a1a1a'),p,(0,.138,1.595)); ANIM.append((mo,lambda t,mo=mo:setattr(mo,'scale',(1,1,.5+.6*abs(math.sin(t*4))))))
    return lambda t:aim(s.camera,V((-.6+.35*t,-3.0+.25*t,1.15)),V((0,2.2,1.86+.1*t)),32,0)
def s08():   # recruits
    s=rs({**HOME,'sun':(-.55,-.45,.42),'sunc':'#ffd49a','fogd':170,'ao':.4}); terrain(300,20,.03,20,('#c9b48c','#c2ac84','#d0bc96'),(0,0,-.03),4); W=mat('#ecd29a'); y=9
    box((70,5,2.6),W,None,(8,y+2.5,6.2)); loft([[(-29,y-.6,7.5),(45,y-.6,7.5),(45,y+5.6,7.5),(-29,y+5.6,7.5)],[(-29,y+2.4,9),(45,y+2.4,9),(45,y+2.6,9),(-29,y+2.6,9)]],mat('#b5613f')); box((70,.3,5),mat('#8c6a4e'),None,(8,y+4.6,2.5))
    for i in range(-5,10):
        x=i*4.2; box((.9,.9,5),W,None,(x,y+.2,2.5)); obj('arch',[(x+.45,y,4.95),(x+.45,y,3.2),(x+.9,y,4.1),(x+1.5,y,4.6),(x+2.1,y,4.75),(x+2.7,y,4.6),(x+3.3,y,4.1),(x+3.75,y,3.2),(x+3.75,y,4.95)],[(0,1,2),(0,2,3),(0,3,4),(0,4,8),(4,5,8),(5,6,8),(6,7,8)],W)
    for i in range(3): palm((-8+i*9,6.6,0),10+i,i,sway=.03)
    for r in range(3):
        for c in range(6):
            me=(r==0 and c==2); sk=HIM if me else (SKW+SKB)[(r*5+c*2)%7]; J=fig(OD2,OD2,sk,INK,None,OD2,None,(0,0,0),-pi/2,1.76 if me else 1.72+.03*((r+c)%3)); hd=J['head']; K=mat('#5d6641'); loft([ring_z(.055,.152,.165),ring_z(.15,.15,.16),ring_z(.165,.09,.1)],K,None,hd); box((.2,.13,.014),K,hd,(0,.2,.06),(-.2,0,0))
            walk(J,lambda t,r=r,c=c:(-4.4+c*1.35+1.5*t,1.6+r*1.15,0),5.6,0,.42,-.02); m14(J['body'],(.20,.13,.34),(1.95,0,0)); reach(J,'R',(.20,.19,.22),(.6,-.6,-1)); ANIM.append((J['armL'],lambda t,J=J:setattr(J['armL'],'rotation_euler',(.5*math.sin(t*5.6),0,0)))); pose(J,foreL=.1)
    return lambda t:aim(s.camera,V((-1.5+1.25*t,-4.2+.1*t,1.15)),V((-.35+1.35*t,2.2,1.65)),32,0)
def heli(parent=None):
    """tandem-rotor transport, flies toward +Y"""
    e=empty('heli',parent); G,D,GL_,B=mat('#4f5b3c'),mat('#39422e'),mat('#9fc0c4'),mat('#26282a')
    loft([ring(7.0,.5,.45,-.2),ring(6.3,1.0,.95,-.1),ring(4.8,1.15,1.15,.05),ring(-4.6,1.15,1.15,.05),ring(-6.6,1.0,.75,.55)],[G,GL_,D],lambda p:1 if (p.center.y>5.0 and p.center.z>-.35 and p.normal.z<.85) else 0,e,'body')
    P=lambda y0,y1,z,w:[(-w,y0,z),(w,y0,z),(w,y1,z),(-w,y1,z)]
    loft([P(3.4,5.6,1.0,.6),P(3.9,5.0,1.9,.35)],G,None,e); loft([P(-7.2,-3.0,.9,.85),P(-7.4,-4.4,2.7,.5)],G,None,e); tube((0,4.4,1.8),(0,4.4,2.2),.16,.12,B,e,6); tube((0,-5.8,2.6),(0,-5.8,3.1),.16,.12,B,e,6)
    for sx in (-1,1): box((.7,2.4,.6),G,e,(sx*1.35,-3.6,-.75),taper=.8); tube((sx*1.4,-3.8,-1.0),(sx*1.4,-3.8,-1.45),.06,.06,B,e,4); tube((sx*1.3,-3.8,-1.5),(sx*1.5,-3.8,-1.5),.28,.28,B,e,9); quads([((sx*1.17,y,.35),(0,.26,0),(0,0,.24)) for y in (-3,-1.4,.2,1.8)],GL_,e); tube((sx*.75,-3.6,1.75),(sx*.75,-5.4,1.85),.36,.3,D,e,7)
    tube((-.0,4.6,-1.1),(0,4.6,-1.45),.06,.06,B,e,4); tube((-.12,4.6,-1.5),(.12,4.6,-1.5),.24,.24,B,e,9)
    for y,z,sg in ((4.4,2.2,1),(-5.8,3.1,-1)):
        r=empty('rotor',e,(0,y,z)); disc(r,(0,0,0),(0,0,1),7.6,mat('#2b2f2a',1,.10,False),24)
        for i in range(3): a=2*pi*i/3; box((7.4,.42,.04),B,r,(3.8*math.cos(a),3.8*math.sin(a),0),(0,0,a))
        ANIM.append((r,lambda t,r=r,sg=sg:setattr(r,'rotation_euler',(0,0,sg*t*27))))
    return e
def canopy_land(seed=2,size=520,n=46,amp=26,loc=(0,120,-60),n2=230,cols=('#4f7a35','#5d8a3c','#436c30')):
    """hills under unbroken forest"""
    g=terrain(size,n,amp,130,('#4a7334','#54803a','#3f662d'),loc,seed); rd=random.Random(seed); B=[V(loc)+v.co for v in g.data.vertices]; B=[v for v in B if v.y>5 and abs(v.x)<24+v.y*.48]; rd.shuffle(B)
    for v in B[:n2]: put('crown',rd.randrange(4),v+V((0,0,1.0)),rd.uniform(.62,.95)*size/n*(1+v.y/500),rd.random()*6,cols)
def s09():
    s=rs({**JUN,'sun':(-.55,.35,.55),'fogd':520,'fog':'#dcdcb4','sky_top':'#6ea0b4','sky_hor':'#f3e6b8','sky_bot':'#cdd2a0','ao':3}); canopy_land(5,520,46,26,(0,250,-52),620); ridge(560,120,'#6f9468',3,1500,200,z=-60); ridge(720,150,'#7f9f7c',9,1600,200,z=-60); ridge(980,240,'#9db49a',6,2200,200)
    for i,(x,y,z,k) in enumerate(((0,0,0,1),(-24,52,9,1),(26,92,13,1))):
        h=heli(); ANIM.append((h,lambda t,h=h,x=x,y=y,z=z,i=i:(setattr(h,'location',V((-9+x+2.0*t,8+y+13*t,4+z+1.1*math.sin(t*.8+i)))),setattr(h,'rotation_euler',(-.09,.06*math.sin(t*.9+i),-.16)))))
    return lambda t:aim(s.camera,V((9-1.2*t,-19+6.5*t,9.5-.9*t))+shake(t,.06,3),V((-5.5+1.2*t,28+11*t,4.2)),30,-.03)
def clearing(look,R=7,seed=2):
    s=rs(look); floor(120,44,('#b3a861','#bfb46b','#a69c57'),.25); rd=random.Random(seed)
    for i in range(110):
        a=rd.uniform(0,2*pi); q=R+rd.random()**.8*26; put('crown',i%4,(q*math.cos(a),q*.92*math.sin(a),rd.uniform(1.5,3.4)),rd.uniform(2.2,3.6),rd.random()*6,('#4f7a35','#5d8a3c','#436c30'))
    scatter(seed,90,(-R,R),(-R,R),kinds=('grass','fern'),sc=(.5,.9)); return s
def s10():   # from high up: a few men crossing a clearing
    s=clearing({**JUN,'sun':(-.55,.25,.6),'fogd':150,'ao':1.2},6.5)
    for i in range(6): J=marine((SKW+SKB)[(i*3)%7],i,rot=-.5,h=1.8); hold(J,(.12,.27,.18),(-.25,0,.5)); d=V((math.sin(.5),math.cos(.5),0)); walk(J,lambda t,i=i:V((-.6-d.x*i*1.45+(i%2)*.5,-.5-d.y*i*1.45,0))+d*(1.1*t+1.2),5,i*1.7,.36,-.14,.25)
    return lambda t:aim(s.camera,V((1.2-.4*t,-8.0+.7*t,17.5-1.1*t)),V((-.7+.25*t,-1.9+.8*t,0)),38,.10-.03*t)
def s10b():   # same clearing: the tree line lights up on every side
    s=clearing({**WAR,'sun':(-.55,.25,.6),'fogd':120,'ao':1.2},6.5); rd=random.Random(3)
    for i in range(6):
        a=2*pi*i/6+.3; J=marine((SKW+SKB)[(i*3)%7],i,(1.15*math.cos(a),1.15*math.sin(a),-.42),a-pi/2,h=1.8); pose(J,body=-.12,legL=1.35,shinL=-1.4,legR=.05,shinR=-1.5); hold(J,(.13,.24,.36),(-.02,0,0)); muzzle((2.55*math.cos(a),2.55*math.sin(a),.9),i+30,r=.10,rate=.25)
    for i in range(22): a=2*pi*i/22+rd.uniform(-.1,.1); q=5.3+rd.uniform(-.3,.4); t0=.08+.9*((i*5)%22)/22; muzzle((q*math.cos(a),q*.95*math.sin(a),1.1),i,lambda t,t0=t0:t>t0,.17,.6); tracer((q*math.cos(a),q*.95*math.sin(a),1.4),(-3*math.cos(a+.3),-3*math.sin(a+.3),1.2),t0,.45+rd.random()*.4,i,45,1.3,r=.03)
    return lambda t:aim(s.camera,V((.35-.25*t,-7.0+.3*t,18-1.0*t))+shake(t,.08,9),V((0,-1.1,0)),38,.02-.05*t)
def trail(look,x=(-9,9),y=(-3,40),gap=1.5,n=110,seed=4,trees=16):
    s=rs(look); floor(120,40); scatter(seed,n,x,y,lambda a,b:abs(a)>gap,('broad','fern','grass','broad'),(1.0,2.0)); rd=random.Random(seed)
    for i in range(trees): sx=(-1,1)[i%2]; jtree(sx*rd.uniform(gap+1,9),y[0]+3+(y[1]-y[0])*i/trees,rd.uniform(9,13),rd.uniform(.22,.4),i)
    return s
def s11():   # the lead platoon, side on, through the grass
    s=rs({**JUN,'fogd':26}); floor(90,40); scatter(6,90,(-9,14),(1.3,9),sc=(1.0,2.0)); scatter(7,34,(-7,11),(-1.6,-.5),kinds=('grass','fern'),sc=(.6,1.0),mv=True)
    for i in range(9): jtree(-8+i*2.7,3.5+(i*5%4)*1.3,11,.3,i)
    for i in range(6): J=marine(HIM if i==2 else (SKW+SKB)[(i*3+1)%7],i,rot=-pi/2,h=1.8); hold(J,(.12,.27,.20),(-.2,0,.45)); walk(J,lambda t,i=i:(3.2-i*1.55+1.15*t,.35*(i%2),0),5.2,i*1.7,.38,-.14,.3)
    for i in range(3): beam((-3+i*4,6,9),(-1.2+i*4,1.5,0),.5,.9,.07)
    for i,x in enumerate((-1.6,1.4,4.6)): sway(put('broad',i,(x,-2.7,-.25),1.25,i*2),.04,i)
    motes(22,((-3,8),(-1,2),(.4,2.6)),5,.012)
    return lambda t:aim(s.camera,V((-1.9+1.25*t,-5.2,1.35)),V((-1.2+1.25*t,.6,1.42)),34,.01)
def chips(loc,t0,seed,n=16,sp=3.2,sz=.09,cols=('#d9b27c','#c59a62','#6b5a42')):
    rd=random.Random(seed)
    for i in range(n):
        o=box((sz*rd.uniform(.4,1),sz*rd.uniform(.8,2.2),sz*.35),mat(rd.choice(cols))); d=V((rd.uniform(-1,1),rd.uniform(-1.4,-.1),rd.uniform(-.2,1.2)))*sp; w=rd.uniform(5,14)
        ANIM.append((o,lambda t,o=o,d=d,w=w:(setattr(o,'location',V(loc)+d*max(0,t-t0)+V((0,0,-5))*max(0,t-t0)**2),setattr(o,'rotation_euler',(w*t,w*.7*t,0)),setattr(o,'scale',(1,)*3 if t>t0 else (.0001,)*3))))
def s12():   # behind them; the first round hits the tree beside us
    h=HIT2-T['s12'][0]; s=trail({**JUN,'fogd':38},gap=1.5)
    for i,(x,y) in enumerate(((-.55,3.0),(.6,4.4),(-.3,6.3),(.75,8.4),(-.7,10.5))): J=marine((SKB[0],HIM,SKW[0],SKW[1],SKB[1])[i],i,h=1.8); hold(J,(.12,.27,.20),(-.2,0,.45)); walk(J,lambda t,x=x,y=y:(x,y+1.0*min(t,h+.02),-.55*ease((t-h-.05)/.3)),5,i*1.9,.36,-.12,.3,on=lambda t:1-ease((t-h)/.2))
    jtree(.98,2.3,12,.20,3,False); chips((.86,2.05,1.72),h,3,20,2.6)
    for i,(x,y,z) in enumerate(((-2.2,21,1.4),(.3,23,1.8),(2.6,20,1.3),(4,24,2.3))): muzzle((x,y,z),i,lambda t:t>h-.02,.34,.5); tracer((x,y,z),(x*.2+(i-1.5)*.5,-3,2.0),h+.03*i,.3,i,60)
    for i in range(2): beam((-2+i*3,14,9),(-.8+i*1.6,8,0),.5,.9,.07)
    return lambda t:aim(s.camera,V((-.15,-2.7+.85*min(t,h),1.35-.3*ease((t-h)/.3)))+shake(t,.10*math.exp(-(t-h)*3) if t>h else .02,11),V((.1,8,1.75)),30,.02)
def s13():   # over their backs toward the guns
    s=trail({**WAR,'fogd':24},gap=2.4,y=(3.5,30),n=90,trees=12)
    for i,(x,y) in enumerate(((-1.5,2.4),(-.5,2.75),(.5,2.45),(1.45,2.7))): prone(x,y,.06*(1-i),(SKW[0],HIM,SKB[1],SKW[1])[i],i+1); muzzle((x+.1,y+.95,.33),i+20,r=.09,rate=.3)
    for i in range(7): x=-4+i*1.35; muzzle((x,17+(i*3%4),1.3+.4*(i%3)),i,lambda t:1,.27,.45); tracer((x,17,1.3),(x*.35,-3,1.15+.1*(i%3)),.04*i,.26+.03*i,i,58,2.0,r=.02)
    falling(26,((-3,3),(0,9),(0,4)),3); [chips((-1.2+i*.9,3.9,.15),.25+.38*i,i,9,2.4,.06,('#6f6a3e','#8a7a45')) for i in range(4)]
    return lambda t:aim(s.camera,V((-.25+.12*t,-1.5+.15*t,1.55))+shake(t,.05,10),V((.0,7,.95)),29,-.02)
def s13b():   # overhead: no room between them
    s,H=huddle({**WAR,'fogd':50}); 
    for i in range(6): tracer((-2+i*.8,9,.8),(-2+i*.8,-9,1.0),.05*i,.32+.04*i,i,v=52,r=.018)
    for i,x in enumerate((-1.65,-.85,.1,1.08,1.9)): muzzle((x,.90,.3),i+9,r=.08,rate=.25)
    falling(16,((-3,3),(-3,3),(0,3.0)),5)
    return lambda t:aim(s.camera,V((1.8-.35*t,-3.3+.1*t,4.3-.15*t))+shake(t,.05,9),V((.12,-.25,.1)),32,.10)
def s14():   # his face, the noise far away
    s=rs({**WAR,'fogd':13,'sun':(-.25,.75,.6),'ao':.25}); floor(40,20); bg_jungle(8); e=empty('him',None,(0,0,.60),(-.34,0,.75)); b,h=james('field',e); ANIM.append((h,lambda t:setattr(h,'rotation_euler',(.28+.02*math.sin(t*2),0,-.05-.42*ease((t-.7)/.8)))))
    for i in range(3): tracer((-1.2+i*1.3,4,2.0),(-3+i*3,-14,2.3),.2+.3*i,.9,i,34,1.4)
    falling(14,((-2,2),(-3,1.2),(0,3)),6,v=.35); put('fern',2,(.75,.6,0),.9); put('grass',1,(-.8,.5,0),.8)
    return lambda t:aim(s.camera,V((-.30+.10*t,2.75-.22*t,.86)),V((0,0,1.06)),44,-.02)
def s15():
    s=rs({**WAR,'ao':.2,'fogd':14}); floor(40,60,amp=.035); h=HIT3-T['s15'][0]; g=nade_drop((.55,.95,.95),(-.95,-.95,.2),(4,2,5),t0=.42,rot=(.3,1.0,.2)); ANIM.append((g,lambda t:setattr(g,'scale',(1.35,)*3 if t>.42 else (.0001,)*3)))
    prone(-.62,1.55,pi-.5,HIM,3,rifle=False,look=.9); prone(.75,2.3,pi+.2,SKW[0],2,look=.9)
    for i in range(4): put('litter',i,(-.5+i*.45,.1+.35*(i%2),0),.8,i,('#8a7a45','#6f7a3c','#9c8a4e'))
    scatter(4,40,(-6,6),(3.4,10),sc=(.8,1.8)); scatter(12,8,(-1.6,1.6),(-.1,1.2),lambda x,y:abs(x)>.55,('fern',),(.25,.4))
    return lambda t:aim(s.camera,V((.02,-.80+.07*t,.21))+shake(t,.05*math.exp(-abs(t-h)*8),9),V((.0,.6,.075)),30,.04)
def hand(parent=None):
    """an open right hand and forearm along +Z, thumb toward +X; fingers curl about X. Returns (root, finger empties)"""
    e=empty('hand',parent); S,S2=mat(HIM),mat('#8d6146'); tube((0,0,-.85),(0,0,-.15),.075,.050,mat(OD),e,8); tube((0,0,-.17),(0,0,-.145),.054,.053,mat('#4f5838'),e,8); tube((0,0,-.25),(0,0,-.05),.034,.03,S,e,8); box((.088,.034,.10),S,e,(0,0,0)); F=[]
    for i in range(4):
        L=(.034,.040,.038,.030)[i]; a=empty('f',e,(-.033+i*.022,0,.05)); box((.019,.022,L*1.25),S,a,(0,0,L*.6)); b=empty('g',a,(0,0,L*1.2)); box((.018,.020,L*1.2),S,b,(0,0,L*.55)); F.append((a,b))
    th=empty('t',e,(.045,.008,-.012),(0,.75,0)); box((.022,.024,.05),S,th,(0,0,.025)); tb=empty('t2',th,(0,0,.05)); box((.02,.022,.036),S,tb,(0,0,.016)); return e,F,th,tb
def s16():   # his hand closes on it and takes it out of the picture
    s=rs({**WAR,'ao':.12,'fogd':9,'sun':(.35,-.35,.8)}); floor(20,60,amp=.02); g=grenade(None,1.05); e,F,th,tb=hand(); e.rotation_mode=g.rotation_mode='QUATERNION'
    for i in range(5): put('litter',i%4,(-.5+i*.28,.05+.22*(i%3),0),.62,i,('#8a7a45','#6f7a3c','#9c8a4e'))
    scatter(4,34,(-4,4),(1.5,6),sc=(.6,1.3)); scatter(9,9,(-.9,.9),(.35,1.1),kinds=('fern',),sc=(.2,.34)); G0=V((.02,.10,.035)); QG=Euler((0,pi/2,.35)).to_quaternion()
    def fn(t):
        k=ease((t-.05)/.95); c=ease((t-.92)/.34); u=ease((t-1.35)/1.0); lift=V((-.46,.10,.30))*u
        H=V((-.62,-.10,.30)).lerp(G0+V((-.075,.0,.050)),k)+lift; d=(V((.80,.28,-.34+.14*k)).normalized()).lerp(V((.80,.28,-.1)).normalized(),u*.0); e.location=H-V((.05,0,0))*(1-k); q=d.to_track_quat('Z','Y'); y=q@V((0,1,0)); tw=Matrix((d.cross(V((0,0,1))).normalized(),d.cross(V((0,0,1))).normalized().cross(d)*1,-d)).transposed()   # palm down
        X=d.cross(V((0,0,-1))).normalized(); Y=d.cross(X); M=Matrix((X,Y,d)).transposed(); e.rotation_quaternion=M.to_quaternion()
        for i,(a,b) in enumerate(F): a.rotation_euler=(.12+1.0*c,0,0); b.rotation_euler=(.12+1.25*c,0,0)
        th.rotation_euler=(.9*c,.75-.35*c,0); g.location=G0+lift; g.rotation_quaternion=QG.slerp(Euler((.5,pi/2,1.0)).to_quaternion(),0)
    ANIM.append((e,fn)); [ANIM.append((q,lambda t:None)) for q in [x for p in F for x in p]+[th,g]]
    return lambda t:aim(s.camera,V((.10+.02*t,-.78+.04*t,.36)),V((-.02-.20*ease((t-1.3)/1.1),.12,.10+.13*ease((t-1.3)/1.1))),40,.02)
def updown(cam,loc,tgt,lens,roll=0):
    d=(V(tgt)-V(loc)).normalized(); z=-d; y=(V((0,1,0))-z*V((0,1,0)).dot(z)).normalized(); x=y.cross(z); cam.location=loc; cam.rotation_mode='QUATERNION'; cam.rotation_quaternion=Matrix((x,y,z)).transposed().to_quaternion()@Euler((0,0,roll)).to_quaternion(); cam.data.lens=lens
def s17():   # we look away: up, to the leaves and the light
    s=rs({**JUN,'fogd':90,'fog':'#e6e0a8','sky_top':'#f2edbf','sky_hor':'#f6eebc','sky_bot':'#c9c98a','sun':(.1,.25,.95),'amb_dn':'#76854a','ao':.6}); rd=random.Random(4)
    for i in range(9): a=2*pi*i/9+.2; q=rd.uniform(4.6,6.4); jtree(q*math.cos(a),q*math.sin(a),rd.uniform(9,11),.24,i,i%3==0)
    for i in range(9): a=2*pi*i/9; q=rd.uniform(6.6,8.0); put('crown',i%4,(q*math.cos(a),q*math.sin(a),rd.uniform(10,14)),rd.uniform(1.8,2.6),i)
    for i in range(9): a=2*pi*i/9+.5; sway(put('broad',i%4,(rd.uniform(1.15,1.5)*math.cos(a),rd.uniform(1.15,1.6)*math.sin(a),rd.uniform(1.0,1.7)),1.0,i),.05,i)
    falling(12,((-1.2,1.2),(-1.2,1.2),(1.5,7)),6,v=.8,s=.09,cols=('#c9c260','#a7b75a','#8fb050')); motes(18,((-1,1),(-1,1),(1.5,4)),4,.008)
    return lambda t:updown(s.camera,V((.05*t,-.1,.15+.10*t)),(0,.35-.1*t,9),24,.10+.05*t)
def s17b():   # above the forest: birds, and no sound
    s=rs({**JUN,'sun':(-.55,.45,.45),'sunc':'#ffdca0','fogd':190,'fog':'#ecdcae','sky_top':'#7fa8b4','sky_hor':'#fbe6b0','sky_bot':'#cdd2a0','ao':3}); canopy_land(9,380,42,14,(0,185,-14),760); ridge(400,60,'#7d9c74',8,1100,120,z=-30); ridge(520,95,'#8faa86',4,1300,160); ridge(760,150,'#b3c3a0',7,1800,160); rd=random.Random(6)
    m=mat('#fff3c4',1,.0+.55,False)
    for i in range(26):
        a=rd.uniform(-1.3,1.3); v=rd.uniform(9,15); up=rd.uniform(5,9); d=rd.uniform(0,.45); x,y=rd.uniform(-5,5),36+rd.uniform(-4,4); bird(lambda t,a=a,v=v,up=up,d=d,x=x,y=y,i=i:(x+math.sin(a)*v*max(0,t+.25-d),y+math.cos(a)*v*max(0,t+.25-d)*.6-3*t,-4+up*max(0,t+.25-d)**.85*.9+.3*math.sin(t*3+i)),i,1.25)
    return lambda t:aim(s.camera,V((0,-4+.7*t,14+.5*t)),V((0,60,4.5)),32,0)
def s18():   # they get up. Nothing else is shown
    s=trail({**JUN,'sun':(-.55,-.5,.62),'fogd':22,'fog':'#dcd59c'},gap=2.6,y=(3,24),n=80,trees=12)
    a=marine(SKW[0],1,(-.75,2.6,0),-1.2,h=1.8,pack=False); b=marine(SKB[1],2,(.32,2.75,-.42),1.25,h=1.8,pack=False); c=marine(SKW[1],3,(1.7,4.2,0),2.6,h=1.8,pack=False); d=marine(SKW[2],4,(-1.9,4.8,0),-2.2,h=1.8,pack=False)
    def lift(t):
        k=ease((t-.5)/1.4); b['root'].location=(.32-.05*k,2.75,-.42+.42*k); pose(b,body=-.30+.24*k,legL=1.45*(1-k)+.05,shinL=-1.5*(1-k)-.05,legR=.1*(1-k),shinR=-1.45*(1-k)-.05,head=.25-.15*k); reach(b,'R',(.02,.44-.03*k,.36+.02*k),(.4,-.3,-1)); reach(b,'L',(-.26,.12,-.05),(-1,0,-.3)); pose(a,body=-.42+.30*k,legL=.42-.3*k,shinL=-.35+.25*k,legR=-.2+.15*k,shinR=-.12,head=-.1); reach(a,'L',(-.02,.47,.18+.18*k),(-.4,-.3,-1)); reach(a,'R',(.24,.2,.05),(1,0,-.3))
    ANIM.append((b['root'],lift)); [ANIM.append((J[n],lambda t:None)) for J in (a,b) for n in ('body','head','legL','shinL','legR','shinR','armL','armR','foreL','foreR')]
    for J in (c,d): hold(J,(.12,.25,.05),(-.7,0,.5)); pose(J,head=-.22); ANIM.append((J['body'],lambda t,J=J:setattr(J['body'],'rotation_euler',(-.04+.01*math.sin(t*2),0,0))))
    for i in range(3): beam((-4.2+i*3.0,10,10),(-2.2+i*2.2,7,0),.22,.5,.13)
    motes(26,((-2,2),(0,4),(.3,2.8)),5,.010); falling(6,((-2,2),(1,5),(0,4)),6,v=.4)
    return lambda t:aim(s.camera,V((.25-.10*t,-1.9+.15*t,1.05)),V((-.15,3,1.42)),33,0)
def moh(par):
    """Navy Medal of Honor: star with trefoil points, hung from an anchor, light blue neck ribbon with 13 stars"""
    G,G2,B,W=mat('#d9a441'),mat('#f0c56a'),mat('#86b6dc'),mat('#f7f4ea'); P=[]
    for i in range(10): a=pi*i/5+pi; r=1.0 if i%2==0 else .44; P.append((r*math.sin(a),r*math.cos(a)))
    vs=[(0,-.14,0),(0,.06,0)]+[(x,-.0,z) for x,z in P]; obj('star',vs,[(0,i+2,(i+1)%10+2) for i in range(10)]+[(1,i+2,(i+1)%10+2) for i in range(10)],G2,None,par)
    for i in range(0,10,2):
        x,z=P[i]; u=V((x,0,z)).normalized(); s_=V((u.z,0,-u.x)); [ico(.085,G,par,V((x,-.01,z))+u*.05*q[0]+s_*q[1],1,scale=(1,.55,1)) for q in ((1.2,0),(-.6,.085),(-.6,-.085))]
    tube((0,-.10,0),(0,-.17,0),.46,.44,G,par,20); tube((0,-.17,0),(0,-.175,0),.385,.385,G2,par,20); star5(par,(0,-.185,0),.20,G)
    A=lambda p,q,r=.05:tube(p,q,r,r,G,par,6); A((0,-.03,.62),(0,-.03,1.62)); A((-.24,-.03,1.42),(.24,-.03,1.42),.045)
    for sx in (-1,1): A((0,-.03,.66),(sx*.30,-.03,.80),.055); A((sx*.30,-.03,.80),(sx*.42,-.03,1.02),.045)
    [tube((.10*math.cos(a),-.03,1.72+.10*math.sin(a)),(.10*math.cos(a+.7),-.03,1.72+.10*math.sin(a+.7)),.028,.028,G,par,5) for a in [i*pi/4 for i in range(8)]]
    n=[(-.62,1.95),(-.62,2.55),(.62,2.55),(.62,1.95),(.40,1.78),(-.40,1.78)]; loft([[(x,-.02,z) for x,z in n],[(x,.05,z) for x,z in n]],B,None,par)
    for sx in (-1,1): loft([[(sx*.62,-.02,2.0),(sx*.62,-.02,2.5),(sx*.62,.05,2.5),(sx*.62,.05,2.0)],[(sx*1.75,.25,3.7),(sx*1.45,.25,4.0),(sx*1.45,.32,4.0),(sx*1.75,.32,3.7)]],B,None,par)
    for x,z in ((0,2.47),(-.2,2.37),(.2,2.37),(-.4,2.45),(.4,2.45),(-.1,2.22),(.1,2.22),(-.32,2.2),(.32,2.2),(-.2,2.03),(.2,2.03),(-.42,2.0),(.42,2.0)): star5(par,(x,-.03,z),.062,W)
def star5(par,loc,r,m):
    st=[((r if i%2==0 else r*.42)*math.sin(pi*i/5),(r if i%2==0 else r*.42)*math.cos(pi*i/5)) for i in range(10)]; return obj('star',[loc]+[(loc[0]+a,loc[1],loc[2]+b) for a,b in st],[(0,i+1,(i+1)%10+1) for i in range(10)],m,None,par)
def s20():   # his parents, from behind; the case is handed over
    s=rs({**HOME,'sun':(-.55,-.5,.55),'fogd':140,'ao':.35}); terrain(200,24,.05,20,('#86a558','#93b061','#7b994e'),(0,0,-.06),4); W=mat('#a9604a'); T_=mat('#f1e8d6'); box((60,8,7),W,None,(0,24,3.5)); box((61,8.6,.5),T_,None,(0,24,7.1)); loft([[(-31,19.6,7.3),(31,19.6,7.3),(31,28.4,7.3),(-31,28.4,7.3)],[(-28,23.9,9.6),(28,23.9,9.6),(28,24.1,9.6),(-28,24.1,9.6)]],mat('#6b6a70'))
    for i in range(-6,7): x=i*3.4; box((.35,.35,3.4),T_,None,(x,18.6,1.7)); quads([((x+1.7,19.95,5.2),(.6,0,0),(0,0,1.0)),((x+1.7,19.95,1.9),(.7,0,0),(0,0,1.5))],mat('#4b5a66'))
    box((46,2.4,.35),T_,None,(0,19,3.55)); [tree((x,15.5,0),7,i,('#6f9a48','#7faa52','#5f8a40')) for i,x in enumerate((-13,12,18))]
    f=fig('#3c3f4a','#33363f',HIM,'#6f665e',None,'#3c3f4a',None,(-.66,0,0),-.30,1.78); m=person('#e6d3b0','#e6d3b0',SKB[1],INK,1.64,'#e6d3b0',None,None,None,(.62,.02,0),.32); loft([ring_z(1.77,.155,.165),ring_z(1.84,.14,.15),ring_z(1.87,.08,.09)],mat('#e6d3b0'),None,m); arm(m,(-.22,0,1.4),(-.30,.03,1.14),(-.26,.02,.92),mat('#e6d3b0'),mat(SKB[1])); arm(m,(.22,0,1.4),(.27,.12,1.16),(.14,.26,1.10),mat('#e6d3b0'),mat(SKB[1])); pose(f,armR=.12,foreR=.1)
    c=fig('#40485e','#40485e',SKW[0],'#8d8074',None,'#40485e',None,(-.12,1.95,0),pi,1.8); J=fig('#1f2740','#8fa6cc',SKW[1],'#3b2a1c','service','#f4f1e8',None,(1.35,3.2,0),pi+.25,1.8); salute(J)
    k=empty('case'); box((.34,.24,.05),mat('#2a3350'),k); box((.30,.20,.02),mat('#86b6dc'),k,(0,0,.03)); g=ico(.055,mat('#f0c56a',.9),k,(0,0,.05),1,scale=(1,1,.4)); 
    def give(t):
        q=ease((t-.35)/1.0); p=V((-.14,1.40,1.12)).lerp(V((-.20,.72,1.12)),q); k.location=p
        for J_,sd in ((c,'L'),(c,'R')): J_['root'].rotation_euler=(0,0,pi)
        inv=lambda J_,w:(J_['body'].matrix_world.inverted()@V(w)); bpy.context.view_layer.update(); pose(c,body=-.20*q); reach(c,'L',inv(c,p+V((.17,0,-.02))),(-1,0,-.6)); reach(c,'R',inv(c,p+V((-.17,0,-.02))),(1,0,-.6)); reach(f,'L',inv(f,V((-.5,.52,1.02)).lerp(p+V((-.17,-.05,-.03)),q)),(-1,0,-.6)); reach(f,'R',inv(f,V((-.3,.50,1.0)).lerp(p+V((.15,-.05,-.03)),q)),(1,0,-.6))
    ANIM.append((k,give)); [ANIM.append((J_[n],lambda t:None)) for J_ in (c,f) for n in ('body','armL','armR','foreL','foreR')]
    return lambda t:aim(s.camera,V((.35-.15*t,-3.9+.25*t,1.62)),V((.0,1,1.28)),35,0)
def s20b():
    s=rs(dict(sun=(-.45,-.75,.5),sunc='#ffe2b0',sunp=2.9,amb_up='#7f8aa6',amb_dn='#3f4258',fog='#1c2a44',fogd=0,sky_top='#1a2745',sky_hor='#35496e',sky_bot='#1c2a44',ao=.3)); e=empty('medal'); moh(e); ANIM.append((e,lambda t:setattr(e,'rotation_euler',(0,.02*math.sin(t*2),.50-.42*t))))
    motes(26,((-2,2),(-1,2),(-2,4)),4,.018,'#ffe2a4'); return lambda t:aim(s.camera,V((0,-8.8+.5*t,1.0)),(0,0,-.25),42)
def huts(n=5,y=12,rot=0):
    for i in range(n):
        for sx in (-1,1):
            e=empty('hut',None,(sx*9.5,y+i*9,0),(0,0,0)); box((7,5.6,2.6),mat('#b7a27c'),e,(0,0,1.3)); loft([[(-3.8,-3.1,2.6),(3.8,-3.1,2.6),(3.8,3.1,2.6),(-3.8,3.1,2.6)],[(-3.8,-.1,4.1),(3.8,-.1,4.1),(3.8,.1,4.1),(-3.8,.1,4.1)]],mat('#6f7a52'),None,e); quads([((x,-2.83,1.6),(.45,0,0),(0,0,.45)) for x in (-2,0,2)],mat('#4b5a5c'),e); quads([((-sx*3.53,y_,1.5),(0,.42,0),(0,0,.5)) for y_ in (-1.4,1.4)],mat('#4b5a5c'),e)
def pines(seed,n,xr,yr):
    rd=random.Random(seed)
    for i in range(n): tree((rd.uniform(*xr),rd.uniform(*yr),0),rd.uniform(9,14),i,('#4f6f4a','#5a7a50','#466444'),None,True)
def s21():   # a shut gate, and the men outside it
    s=rs({**GOLDH,'fogd':120,'sun':(.45,.7,.30)}); terrain(300,24,.06,20,('#b39a72','#a8906a','#bda57c'),(0,0,-.06),4); sun_disc(17,260,.13,.10); huts(4,16); pines(4,22,(-40,40),(56,80)); W=mat('#8a6a4a'); D=mat('#5d4836')
    for sx in (-1,1): box((.45,.45,4.2),W,None,(sx*2.6,6,2.1)); [box((9,.1,.12),D,None,(sx*7.3,6,z)) for z in (.5,1.1,1.7)]; [box((.16,.16,2.0),D,None,(sx*(3.4+i*1.5),6,1.0)) for i in range(6)]
    box((5.9,.35,.75),W,None,(0,6,4.1)); 
    for sx in (-1,1): 
        g=empty('gate',None,(sx*2.35,6,0)); [box((2.25,.08,.13),D,g,(-sx*1.15,0,z)) for z in (.35,1.0,1.65)]; [box((.10,.10,1.6),D,g,(-sx*(.08+i*.53),0,1.0)) for i in range(5)]; tube((-sx*.1,0,.35),(-sx*2.2,0,1.65),.045,.045,D,g,4); ANIM.append((g,lambda t,g=g,sx=sx:setattr(g,'rotation_euler',(0,0,-sx*.012*math.sin(t*3)*math.exp(-t)))))
    for i,(x,y,c,p,h) in enumerate(((-.95,1.4,'#7a5a44','#4a4038',1.78),(-.05,1.0,'#5c6a7c','#3a3c48',1.74),(.9,1.5,'#8c7a56','#4a4438',1.80))):
        J=fig(c,p,SKB[i],INK,'fedora' if i!=1 else None,('#4a4038','','#5a4a3a')[i] or None,None,(x,y,0),0,h); pose(J,armL=.03,armR=.03,foreL=.08,foreR=.08); ANIM.append((J['body'],lambda t,J=J,i=i:setattr(J['body'],'location',(0,0,.95+.005*math.sin(t*2+i))))); b=empty('bag',J['foreR'],(0,0,-.34)); box((.16,.5,.34),mat(('#6d4a30','#3a2e2a','#7d5a3a')[i]),b,(0,0,-.18)); tube((0,-.07,.02),(0,.07,.02),.012,.012,mat('#2a201c'),b,4)
    return lambda t:aim(s.camera,V((.35-.1*t,-4.0+.5*t,1.25)),V((0,6,2.05)),33,0)
def s21b():   # 1942: the first Black recruits, in ranks
    s=rs({**HOME,'fogd':130,'sun':(-.55,-.5,.5),'ao':.35}); terrain(300,24,.05,20,('#cdb88f','#c4ae84','#d6c39c'),(0,0,-.05),4); huts(5,11); pines(5,26,(-40,40),(52,78))
    for r in range(4):
        for c in range(5):
            x=-1.9+c*.95; J=fig('#b7a678','#ab9a6c',SKB[(r*3+c*5)%4],INK,'garrison' if 0 else None,None,None,(x+(.0),1.6+r*1.35,0),pi,1.72+.035*((r*2+c)%4)); hat_on(J['head'],'campaign' if 0 else 'garrison',.075,1.06,'#a5946a'); pose(J,armL=(0,.05,0),armR=(0,-.05,0),foreL=.06,foreR=.06); ANIM.append((J['body'],lambda t,J=J,r=r,c=c:setattr(J['body'],'location',(0,0,.95+.005*math.sin(t*2+r+c)))))
    return lambda t:aim(s.camera,V((-2.6+.75*t,-3.4,1.75)),V((.1,2.6,2.02)),32,0)
def s22():
    s=rs(dict(sun=(-.6,.62,.5),sunc='#ffdca4',sunp=2.7,amb_up='#b9b2b6',amb_dn='#7a6468',fog='#5a2a30',fogd=0,sky_top='#5f2a32',sky_hor='#8c4642',sky_bot='#4a2028',ao=.3)); e=empty('him',None,(0,0,1.0)); b,h=james('blues',e)
    ANIM.append((h,lambda t:setattr(h,'rotation_euler',(.02,0,.26-.26*ease((t-.3)/1.4))))); ANIM.append((b,lambda t:setattr(b,'location',(0,0,.005*math.sin(t*1.8))))); motes(24,((-1.2,1.2),(-1.5,.6),(.3,2.4)),4,.008,'#ffe2a4')
    return lambda t:aim(s.camera,V((-.55+.20*t,2.65-.10*t,1.34)),V((0,0,1.36)),42,0)
def txt(body,size,m,parent,loc,rot,ext=.02):
    c=bpy.data.curves.new('txt','FONT'); c.body=body; c.size=size; c.extrude=ext; c.align_x='CENTER'; c.align_y='CENTER'; c.resolution_u=3; c.font=bpy.data.fonts.load('/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf',check_existing=True); c.space_character=1.12; o=bpy.data.objects.new('txt',c); bpy.context.scene.collection.objects.link(o); c.materials.append(m); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); q=bpy.data.objects.new('txt',me); bpy.context.scene.collection.objects.link(q); bpy.data.objects.remove(o); q.parent=parent; q.location=loc; q.rotation_euler=rot; return q
def s23():   # the ship with his name
    s=rs({**GOLDH,'sun':(.72,.30,.42),'fogd':1300,'ao':3,'sky_top':'#4f74a8','sky_hor':'#ffd9a0','fog':'#f8c998'}); w=terrain(1500,90,1.5,17,('#3f7a92','#4a879d','#366d86'),(0,500,-.6),9); e=empty('ship'); H,L_,R,WH,D=mat('#7d8a96'),mat('#dfe3e2'),mat('#9c4a40'),mat('#f1efe8'),mat('#4a5660')
    f=[(0,112,17),(-7,96,16.4),(-12.5,78,16),(-13.5,40,16),(-13.5,-100,16)]; g=[(0,100,-2),(-3,90,-2),(-9.5,70,-2),(-13.5,38,-2),(-13.5,-96,-2)]; mid=[(a[0]*.5+b[0]*.5*.9,a[1]*.5+b[1]*.5,2.0) for a,b in zip(f,g)]
    for sx in (1,-1): m=lambda P:[(p[0]*sx,p[1],p[2]) for p in P]; vs=m(f)+m(mid)+m(g); obj('hull',vs,[(k*5+i,k*5+i+1,k*5+i+6,k*5+i+5) for k in (0,1) for i in range(4)],[H,R],lambda p:1 if p.center.z<1.5 else 0,e)
    obj('deck',f+[(-a,b,c) for a,b,c in f[::-1][:-1]],[tuple(range(9))],mat('#8a6f5e'),None,e); box((26,20,20),WH,e,(0,-72,26)); box((28,8,3),WH,e,(0,-62,37)); box((25,.3,1.4),D,e,(0,-57.9,37.3)); box((8,8,12),mat('#5b7f9c'),e,(0,-86,32))
    for y in (52,8,-36):
        for i in (-1,1): box((10.5,15,5.2),mat(('#8d9aa2','#7d8c78')[(y//4+i)%2]),e,(i*6,y-13,18.8))
        tube((0,y,16),(0,y,31),1.7,1.4,L_,e,8); [tube((i*1.6,y,30),(i*4.5,y-22,39),.7,.4,L_,e,5) for i in (-1,1)]
    tube((0,99,16.6),(0,99,27),.4,.25,L_,e,5)
    a,b=V((12.5,78,16)),V((7,96,16.4)); c_=V(mid[2]); c_.x*=-1; u=(a-b).normalized(); n=(c_-a).cross(u); n=n if n.x>0 else -n; n.normalize(); up=n.cross(u); up=up if up.z>0 else -up; R3=Matrix((u,up,u.cross(up))).transposed().to_euler()   # plane of the bow plate
    NM=txt('PFC JAMES ANDERSON JR',3.9,WH,e,V((13.42,22,10.6)),(pi/2,0,pi/2)); 
    for i in range(16): o=ico(1.0,mat('#f3efe4'),e,sub=1,jit=.2,seed=i); ANIM.append((o,lambda t,o=o,i=i:(setattr(o,'location',(2+out((i*.37+t*.35)%1)*12.6,97-((i*.37+t*.35)%1)*70,-1.1)),setattr(o,'scale',(1.0+1.0*((i*.37+t*.35)%1),2.6,1.25*(1-((i*.37+t*.35)%1)**2)+.05)))))
    ANIM.append((e,lambda t:(setattr(e,'location',(0,3.2*t,.5*math.sin(t*1.1))),setattr(e,'rotation_euler',(.008*math.sin(t*1.1),.012*math.sin(t*.8),0)))))
    for i in range(6): bird(lambda t,i=i:(26+4*math.sin(t*.6+i*2)+i*2,80+i*7+4*t,17+3*math.sin(t*.8+i)+i),i,.9,rate=7)
    return lambda t:aim(s.camera,V((62-2.0*t,78-1.0*t,7.5+1.0*t)),V((8,28+2.2*t,12.5)),31,.01)
def s24():   # the same ground from above, empty and green
    s=rs({**JUN,'fogd':70,'sun':(-.45,.35,.8)}); floor(40,40,('#6f7a3e','#7a8646','#647036'),.03); scatter(5,60,(-5,5),(-5,6),lambda x,y:not(-2.6<x<2.6 and -2.6<y<1.7),('broad','fern','grass'),(.6,1.1)); scatter(15,30,(-2.6,2.6),(-2.7,1.8),lambda x,y:x*x+(y+.2)**2>.8,('fern','grass'),(.3,.62),True)
    rd=random.Random(3); [ico(.036,mat(('#f7f1dc','#f2d77a')[i%2]),None,(.42+rd.gauss(0,.42),.5+rd.gauss(0,.42),.035+.02*rd.random()),1,scale=(1,1,.5)) for i in range(26)]
    motes(20,((-2,2),(-2,2),(.2,4)),5,.012); [bird(lambda t,i=i:(-3.5+3.2*t+i*.9,-1.6+1.3*t+i*.8,1.5+.2*math.sin(t*4+i)),i,.16,'#f0d060',9) for i in range(2)]
    return lambda t:aim(s.camera,V((.15,-.75-.15*t,4.7+.55*t)),V((.15,.05,0)),36,.05-.08*t)
def s25():   # the boy with the clarinet, low sun
    s=street({**GOLDH,'sun':(.38,.72,.24),'fogd':170}); sun_disc(15,250,.135,-.005); J=lad('#f1ead9','#4a4f66',(0,3.0,.04),pi-.55); play(J); ANIM.append((J['body'],lambda t:(setattr(J['body'],'rotation_euler',(-.03+.05*math.sin(t*2.2),0,.10*math.sin(t*1.1))),setattr(J['body'],'location',(0,0,.95+.005*math.sin(t*4.4))))))
    motes(24,((-2,2),(1,6),(.5,3.4)),8,.014,'#ffe2a4')
    return lambda t:aim(s.camera,V((-.8+.24*t,-.2-.42*t,1.25+.04*t)),V((.05,3.0,1.36+.05*t)),35,0)
COUNT_SHOTS=()
LABELS=[(0,2.3,['TRUE STORY'],285),(7.3,10.8,['PFC. JAMES ANDERSON JR.','COMPTON, CALIFORNIA'],285),(20.6,24.5,['DECEMBER 1966','QUANG TRI PROVINCE, VIETNAM'],285),(24.8,29.8,['FEBRUARY 27, 1967','NORTHWEST OF CAM LO'],285),(30.1,33.4,['FEBRUARY 28, 1967','COMPANY F, 2ND BATTALION, 3RD MARINES'],285),(53.5,55.5,['AUGUST 21, 1968'],285),(71.2,74.3,['PFC. JAMES ANDERSON JR.','1947 - 1967'],1465)]
SOURCE=(71.6,'SOURCE: NATIONAL PURPLE HEART HONOR MISSION')
HITS=[(HIT1,2),(HIT2,2),(HIT3,1)]
FLASHES=[(48.35,.35)]   # light only, over the cut away from him
INSERTS=[(59.85,62.25,'years',dict(points=[[1942,''],[1968,'26 YEARS LATER']],at=1))]
FINE=('s03','s14','s20b','s22','s23','s25')
def fine(f):
    def g(): c=f(); bpy.context.scene.cycles.samples=3; return c
    return g
for _n in FINE: globals()[_n]=fine(globals()[_n])
def _lean(f):   # same picture, less render time
    def g(): c=f(); lean(); return c
    return g
for _n in T: globals()[_n]=_lean(globals()[_n])
