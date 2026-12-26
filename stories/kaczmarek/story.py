"""Walter Kaczmarek: a short straw, a flag, three men face to face, and a seat at the front."""
import random
from lp import *
SLUG='kaczmarek'; FPS=30; END=75.0; PCT=67
VOICE='am_michael'; SPEED=1.18
SAY={'Kaczmarek':'Kazmarek','Hue':'Hway','1968':'nineteen sixty-eight','Coca-Cola':'Coca Cola'}
L=[
("s01","Walter picks first. It's the short straw.",0.35),
("s02","So his squad goes in first.",0.35),
("s03","Into a building held by the enemy.",0.5),
("s04","Walter Kaczmarek. A gunsmith from a small town.",0.35),
("s05","The Army offers him Germany. He joins the Marines.",0.5),
("s06","February 1968. Hue, Vietnam.",0.35),
("s07","The enemy has a headquarters here. Marines call it the Capitol.",0.35),
("s08","And high over its courtyard flies the enemy's flag.",0.45),
("s09","A big gun fires, to help them.",0.75),
("s10","The backblast knocks Walter out.",.9),
("s11","He gets up. And he goes in, on point.",0.4),
("s12","Office by office. Hallway by hallway.",0.4),
("s13","But will he ever reach that flag?",0.6),
("s14","He does. He and another Marine pull it down.",0.6),
("s15","There's no food or water. So they cook captured rice, in beer and Coca-Cola.",0.5),
("s16","Then a grenade comes in. An American one, stolen.",.85),
("s17","He's hit. In that city, his whole platoon is killed or wounded.",0.7),
("s18","He heals. And he goes back.",0.4),
("s19","He's last in line, when he meets three enemy soldiers. Face to face.",0.5),
("s20","Then he hears a mortar.",1.75),
("s21","It breaks his shoulder blade and three ribs.",0.45),
("s22","But a gifted surgeon gets his case.",0.6),
("s23","He flies home with a Bronze Star and two Purple Hearts.",0.4),
("s24","A ticket agent sees them.",0.5),
("s25","He was first through the door.",0.4),
("s26","Now, he's in first class.",1.2),
]

T={'s01':(0,2.45),'s02':(2.45,4.3),'s03':(4.3,6.5),'s04':(6.5,9.5),'s05':(9.5,13.15),'s06':(13.15,16.5),'s07':(16.5,18.35),'s07b':(18.35,20.1),'s08':(20.1,23.35),'s09':(23.35,24.7),'s10':(24.7,26.75),'s10b':(26.75,28.1),
   's11':(28.1,29.15),'s11b':(29.15,30.55),'s12':(30.55,33.15),'s13':(33.15,35.2),'s14':(35.2,36.55),'s14b':(36.55,38.05),'s15':(38.05,39.95),'s15b':(39.95,43.2),'s16':(43.2,44.85),'s16b':(44.85,46.95),'s17':(46.95,48.05),'s17b':(48.05,50.75),
   's18':(50.75,52.4),'s19':(52.4,54.15),'s19b':(54.15,55.6),'s19c':(55.6,56.8),'s20':(56.8,58.3),'s20b':(58.3,59.65),'s21':(59.65,62.15),'s22':(62.15,64.5),'s23':(64.5,65.95),'s23b':(65.95,68.15),'s24':(68.15,69.85),'s25':(69.85,71.55),'s26':(71.55,75.0)}
HIT1=25.40; HIT2=46.45; HIT3=58.62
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
def join(J,fn): on(J['body'],fn); [on(J[k],lambda t:None) for k in ('root','head','armL','armR','foreL','foreR','legL','legR','shinL','shinR')]
def still_(*O): [on(o,lambda t:None) for o in O]
def P(): return lib('palmieri')
def N(): return lib('nadal')
def mar(*a,**k): return P().mar(*a,**k)
def ports(J,*a): N().ports(J,*a)
def walk(*a,**k): P().walk(*a,**k)
def noshade(o): o.visible_shadow=False; return o
def glowq(Q,c,e=1.0): return noshade(quads(Q,mat(c,e,1,False)))
# ---------------------------------------------------------------- looks: wet grey-violet city with one low warm sun; dim corridor; lamp; green gold forest; cold ward; high clear air
HUE=dict(sun=(-.58,-.52,.46),sunc='#ffdcae',sunp=2.3,amb_up='#a3a9c0',amb_dn='#8b8388',fog='#c3bcc0',fogd=150,sky_top='#808aa6',sky_hor='#ecd9c8',sky_bot='#c3bcc0',ao=.9)
CLOSE={**HUE,'ao':0}
HALLW=dict(sun=(.62,.30,.62),sunc='#ffe2b4',sunp=2.4,amb_up='#8f8d9c',amb_dn='#75695f',fog='#8f8580',fogd=60,sky_top='#f4e6cc',sky_hor='#f4e6cc',sky_bot='#d9c9b0',ao=0)
FIRE=dict(sun=(-.25,-.25,.80),sunc='#ffbc78',sunp=2.2,amb_up='#6e6a94',amb_dn='#7a5548',fog='#3a3450',fogd=0,sky_top='#4a5488',sky_hor='#6a709c',sky_bot='#3a3450',ao=0)
SHOP=dict(sun=(.45,.50,.62),sunc='#ffe2ac',sunp=3.0,amb_up='#dccfc4',amb_dn='#b89c80',fog='#8a7460',fogd=0,sky_top='#bcd8ec',sky_hor='#f4ead2',sky_bot='#c9bfa8',ao=0)
TOWN=dict(sun=(-.50,-.55,.60),sunc='#fff0cc',sunp=2.8,amb_up='#a4c0e8',amb_dn='#9a8c78',fog='#e4e4da',fogd=400,sky_top='#5a9ede',sky_hor='#f2eed6',sky_bot='#d5cdb8',ao=.7)
WOOD=dict(sun=(.55,.62,.42),sunc='#ffe09a',sunp=2.9,amb_up='#93ab9a',amb_dn='#6c7448',fog='#cfd3a0',fogd=60,sky_top='#9ab4b0',sky_hor='#f2ecc0',sky_bot='#c9cf9c',ao=0)
COLD=dict(sun=(-.35,-.50,.72),sunc='#eaf6ff',sunp=2.1,amb_up='#a4bcc8',amb_dn='#7f9094',fog='#a4bcc8',fogd=0,sky_top='#b8ccd4',sky_hor='#b8ccd4',sky_bot='#8fa4aa',ao=0)
HIGH=dict(sun=(-.70,-.35,.45),sunc='#ffdca4',sunp=3.0,amb_up='#a0bef0',amb_dn='#a8a8cc',fog='#a8c4e8',fogd=1500,sky_top='#2f74cc',sky_hor='#ffe4c4',sky_bot='#7fa4d8',ao=0)
TERM=dict(sun=(-.45,-.60,.60),sunc='#fff0d4',sunp=2.2,amb_up='#b8bccc',amb_dn='#94888a',fog='#c9c4c4',fogd=0,sky_top='#c9d4e4',sky_hor='#c9d4e4',sky_bot='#b0a8a4',ao=0)
SKW='#d9a884'; HRW='#4a3524'; OCH=('#d8b266','#cfa75c','#e0bd76'); TRIM='#efe4c8'; SHUT=('#4f7f78','#5a8a80','#456f6c')
# ---------------------------------------------------------------- the flag of the enemy: red over blue, yellow star
def flag_nlf(parent=None,loc=(0,0,0),w=2.6,h=1.7,wind=1,nx=16,seed=0,rot=0):
    e=empty('nlf',parent,loc,(0,0,rot)); nz=8; vs=[(i/nx*w,0,k/nz*h) for k in range(nz+1) for i in range(nx+1)]; fs=[(k*(nx+1)+i,k*(nx+1)+i+1,(k+1)*(nx+1)+i+1,(k+1)*(nx+1)+i) for k in range(nz) for i in range(nx)]; mi=[0 if k>=nz//2 else 1 for k in range(nz) for i in range(nx)]
    base=[V(v) for v in vs]
    for off in (-.05,.05):
        q=len(base); base+=[V((w*.46,off,h*.5))]+[V((w*.46+(.30 if i%2==0 else .118)*h*math.sin(pi*i/5),off,h*.5+(.30 if i%2==0 else .118)*h*math.cos(pi*i/5))) for i in range(10)]; fs+=[(q,q+1+i,q+1+(i+1)%10) for i in range(10)]; mi+=[2]*10
    o=obj('flag',base,fs,[mat('#c03a34'),mat('#3565a8'),mat('#f4cf4a')],mi,e); me=o.data
    def fn(t):
        for i,b in enumerate(base):
            u=b.x/w; ph=t*4.6*wind-u*6+seed; me.vertices[i].co=(b.x*(1-.06*u),b.y+.12*w*u*math.sin(ph)*(.5+.5*u),b.z-.12*h*u*u+.05*h*u*math.sin(ph*.8+1))
        me.update()
    on(o,fn); return e
# ---------------------------------------------------------------- the Capitol: a walled two-storey house of offices. Front at y=30, door at x=0, pole in the court
POLE=(3.0,20.5)
def pocks(B,x0,x1,z0,z1,y,n,seed=1):
    rd=random.Random(seed)
    for _ in range(n): x,z,r=rd.uniform(x0,x1),rd.uniform(z0,z1),rd.uniform(.03,.10); B.add([(x+r*rd.uniform(.7,1.2)*math.cos(a),y,z+r*rd.uniform(.7,1.2)*math.sin(a)) for a in [2*pi*k/6 for k in range(6)]],[tuple(range(6))],rd.choice(('#8f7348','#7d6644','#a08858')))
def house(x,y,w,d,h,seed=1,floors=2,B=None,col=None,door=True,roof='#8a5444',rot=0):
    """a stucco town house of old Hue, front on its -Y side"""
    rd=random.Random(seed); own=B is None; B=B or Batch(); c=col or rd.choice(('#d8bd84','#cfc4ae','#c9a878','#bcb8b0','#d9c9a0','#b8a898')); M=Matrix.Translation((x,y,0))@Matrix.Rotation(rot,4,'Z')
    def bx(cx,cy,cz,sx,sy,sz,cc): v=[M@V((cx+a*sx/2,cy+b*sy/2,cz+e*sz/2)) for e in (-1,1) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]; B.add(v,[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],cc)
    bx(0,d/2,h/2,w,d,h,c); bx(0,d/2,h+.06,w+.4,d+.4,.18,'#d9ceb8'); fh=h/floors; n=max(1,round(w/2.3))
    if roof: B.add([M@V(p) for p in ((-w/2-.3,-.3,h+.15),(w/2+.3,-.3,h+.15),(w/2+.3,d+.3,h+.15),(-w/2-.3,d+.3,h+.15),(-w/2+w*.18,d/2,h+1.6),(w/2-w*.18,d/2,h+1.6))],[(0,1,5,4),(1,2,5),(2,3,4,5),(3,0,4)],roof)
    for f in range(floors):
        bx(0,-.04,f*fh+fh-.05,w,.10,.12,'#d9ceb8') if f<floors-1 else 0
        for i in range(n):
            u=-w/2+(i+.5)*w/n; z=f*fh+fh*.52
            if f==0 and door and i==n//2: bx(u,-.03,1.05,1.0,.08,2.1,'#4a4038'); continue
            bx(u,-.02,z,.86,.06,1.25,'#3a3a42')
            for sx in (-1,1):
                if rd.random()<.85: bx(u+sx*.62,-.07,z,.40,.05,1.3,SHUT[(seed+i)%3])
    if own: return B.done(name='house')
    return B
def capitol(look=HUE,flag=True,men=0,street=True,smoke=True,flashes=(),town=True):
    s=reset(look); ground_=N().ground(170,lambda x,y:0,('#a9a099','#b3aaa2','#9d948f'),34,3,(0,50),.3); B=Batch(); W=15; H1,H2=4.4,8.6; y=30
    def bx(cx,cy,cz,sx,sy,sz,c): v=[(cx+a*sx/2,cy+b*sy/2,cz+e*sz/2) for e in (-1,1) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]; B.add(v,[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],c)
    for sx in (-1,1): bx(sx*(W/2+.65),y+6,H2/2,W-1.3,12,H2,OCH[0])
    bx(0,y+6,(H2+3.4)/2,2.6,12,H2-3.4,OCH[0]); bx(0,y+8,1.7,2.6,.2,3.4,'#241f22'); [bx(sx*1.32,y+4,1.7,.06,8,3.4,'#5a4c40') for sx in (-1,1)]
    bx(0,y+6,H1,2*W+.5,12.5,.30,TRIM); bx(0,y+6,H2+.1,2*W+1.0,13,.45,TRIM); bx(0,y-.05,.35,2*W+.2,.2,.7,'#a8906a'); [bx(x,y-.12,H2/2,.45,.30,H2,TRIM) for x in (-15,-9,-2.6,2.6,9,15)]
    B.add([(-W-.6,y-.6,H2+.3),(W+.6,y-.6,H2+.3),(W+.6,y+12.6,H2+.3),(-W-.6,y+12.6,H2+.3),(-W+4.5,y+6,H2+3.6),(W-4.5,y+6,H2+3.6)],[(0,1,5,4),(1,2,5),(2,3,4,5),(3,0,4)],'#84503f')
    [bx(sx*2.1,y-1.7,1.9,.36,.36,3.8,TRIM) for sx in (-1,1)]; bx(0,y-1.0,3.95,5.2,2.6,.35,TRIM); [bx(0,y-1.2-.35*k,.32-.10*k,5.0,.7+.7*k*0+.7,.10,'#c9bfae') for k in range(3)]
    rd=random.Random(4)
    for f,z in ((0,2.25),(1,6.4)):
        for x in (-13.3,-11,-7.5,-4.8,4.8,7.5,11,13.3)+((0,) if f else ()):
            bx(x,y-.02,z,1.15,.10,2.1,'#2a2830'); bx(x,y-.10,z+1.16,1.5,.18,.16,TRIM); bx(x,y-.10,z-1.12,1.5,.22,.14,TRIM)
            for sx in (-1,1):
                if rd.random()<.82: bx(x+sx*.88,y-.10,z+rd.choice((0,0,-.12)),.56,.07,2.1,SHUT[rd.randrange(3)])
    pocks(B,-14.5,-3,.8,8,y-.012,70,2); pocks(B,3,14.5,.8,8,y-.012,70,3)
    for sx in (-1,1):   # the wall round the court
        bx(sx*10.3,11,1.15,16,.36,2.3,'#cdb98e'); bx(sx*10.3,11,2.36,16.2,.55,.16,'#a8937a'); bx(sx*2.3,11,1.5,.75,.75,3.0,TRIM); bx(sx*2.3,11,3.08,.98,.98,.2,'#b8a88a'); pocks(B,min(sx*3,sx*18),max(sx*3,sx*18),.4,2.1,10.80,34,5+sx); bx(sx*18.2,22,1.15,.36,22,2.3,'#cdb98e')
    for i in range(26): a,b=rd.uniform(-14,14),rd.uniform(24,29.4); a=a if abs(a)>2.8 else a+6; bx(a,b,.12,rd.uniform(.2,.6),rd.uniform(.2,.5),.24,rd.choice(OCH+('#8a5444',)))
    B.done(name='capitol'); tube((*POLE,0),(*POLE,11.6),.085,.05,mat('#e4ded0'),None,8); box((1.2,1.2,.4),mat('#c9bfae'),None,(*POLE,.2)); ico(.11,mat('#d9b54a'),None,(*POLE,11.68),1)
    if flag: flag_nlf(None,(POLE[0]+.05,POLE[1],9.6))
    if town:
        C=Batch(); q=0
        for x,yy,w,h,r in ((-27,38,9,7,0),(27,36,9,7.6,0),(-24,20,8,6.4,pi/2),(25,18,8,7,-pi/2),(-14,52,10,8,0),(6,54,11,7,0),(18,50,8,9,0)): q+=1; house(x,yy,w,8,h,q,B=C,rot=r)
        C.done(name='town'); [tree((x,yy,0),h,i,('#5d6f4a','#6b7d52','#526343')) for i,(x,yy,h) in enumerate(((-9,24,6),(11,25.5,6.5),(-20,47,9),(22,46,9),(-13,17,5)))]
    if smoke: column((-19,58,2),30,4.5,16,3,('#6d6672','#7d7580','#5d5764'),(.35,.05),.09,fire=False); column((16,66,2),34,5,16,5,('#6d6672','#7d7580','#5d5764'),(.30,.05),.08,fire=False)
    if flashes: N().flashes(flashes,3,size=.42)
    return s
WINS=[(-7.5,29.75,6.4),(4.8,29.75,6.4),(-4.8,29.75,2.3),(7.5,29.75,2.3),(-11,29.75,6.4)]
def foe(i,loc=(0,0,0),rot=0,rifle=True):   # a soldier of the other side, plain and unmarked
    J=fig(('#6f7650','#68704c','#767a58')[i%3],('#626a48','#5b6344')[i%2],('#c49a72','#b98d66','#cda37c')[i%3],'#241c18',None,loc=loc,rot=rot,h=1.66+.03*(i%2)); c=mat(('#6b7250','#646b4a','#727955')[i%3]); hd=J['head']; loft([[(x,y,z) for x,y,_ in ring_z(0,w,d,12)] for z,w,d in ((.050,.222,.240),(.066,.215,.232),(.080,.155,.175),(.15,.140,.158),(.205,.05,.06))],c,None,hd)
    b=J['body']; W=mat('#5b5236'); [box((.10,.06,.17),W,b,(x,.155,.20)) for x in (-.12,0,.12)]
    if rifle: J['rifle']=ak(b); ports(J,(.10,.24,.12),(.1,.35,.75))
    return J
def ak(parent=None):
    e=empty('ak',parent); K,W=mat('#2a2829'),mat('#7a4c2c'); box((.036,.26,.07),K,e,(0,.06,.05)); box((.03,.05,.10),W,e,(0,-.02,-.03),(-.3,0,0)); loft([[(-.018,-.06,.07),(.018,-.06,.07),(.018,-.06,.03),(-.018,-.06,.03)],[(-.02,-.32,.05),(.02,-.32,.05),(.02,-.32,-.07),(-.02,-.32,-.07)]],W,None,e); box((.04,.17,.05),W,e,(0,.29,.05)); tube((0,.36,.06),(0,.58,.06),.011,.011,K,e,5); box((.028,.07,.10),K,e,(0,.14,-.03),(.25,0,0)); box((.028,.06,.10),K,e,(0,.18,-.10),(.55,0,0)); return e
def motes(n,b,seed=1,r=(.003,.009),cols=('#ffe8c4','#d9c4a4'),drift=(.03,.01,-.02)): lib('leavey').dust(n,b,seed,r,cols,drift)
def soft(loc,t0,n=26,r=2,rise=1.2,seed=1,life=(1,2),size=(.1,.3),a=.20,cols=('#cfc2b6','#c4b8b0','#ddd0c0','#b8aca8'),**k):   # smoke: many see-through lumps, so it never looks like stones
    c_=bpy.context.scene.cycles; c_.transparent_max_bounces=64; c_.min_transparent_bounces=64; q=set(bpy.data.objects); puffs(loc,t0,n,r,rise,seed=seed,life=life,size=size,**k); C=[mat(c,.92,a,False) for c in cols]; [(o.data.materials.__setitem__(0,C[i%4]),setattr(o,'visible_shadow',False)) for i,o in enumerate([o for o in bpy.data.objects if o not in q])]
def flare(loc,t0,r=1.2,back=None,n=22,seed=1,d=.10):   # a burst of thin flames, never one big lump
    rd=random.Random(seed); O=[ico(r*.20,mat('#fff6d8',1.3),None,loc,1,.2)]
    for i in range(n):
        a=V((rd.gauss(0,1),rd.gauss(0,1),rd.gauss(0,1))).normalized(); a=(a*.55+V(back)).normalized() if back else V((a.x,a.y,abs(a.z)+.15)).normalized(); L=r*rd.uniform(.5,1.15); O.append(tube(V(loc)+a*r*.05,V(loc)+a*L,r*rd.uniform(.05,.10),r*.004,mat(('#ffd98a','#fff0c0','#ffb65a')[i%3],1.25),None,5))
    for o in O: noshade(o); on(o,lambda t,o=o:setattr(o,'hide_render',not(t0-.001<=t<t0+d)))
# ---------------------------------------------------------------- the hook: a fist of straws
def s01():
    s=reset({**CLOSE,'fogd':14,'sun':(-.50,-.45,.72)}); box((40,60,.1),mat('#8f8a8c'),None,(0,20,-.9)); house(-3.4,7,6,4,7,3,col='#cdb98e'); house(4.4,8.5,7,4,7,5,col='#b8a898'); H=lib('leavey')
    for i,(x,y,r) in enumerate(((-.50,1.95,pi-.30),(.70,2.05,pi+.35))): J=mar(i+1,(x,y,-1.62),r,rifle=False); pose(J,body=-.16,head=(-.35,0,0),armL=.5,armR=.5,foreL=.9,foreR=.9)
    f,fs=H.hand(None,(.0,.62,-.02),(0,-pi/2,.55),SKW,'#5f6a45',1.55); H.grip(fs,.86); K=mat('#e8cf86'); K2=mat('#c9a95c'); S=[]
    for i,(x,y) in enumerate(((-.060,.020),(-.020,-.005),(.022,.012),(.062,-.008))):
        e=empty('straw',None,(x+.02,.70+y,.0)); L=-.10 if i!=2 else .06; tube((0,0,L),(0,0,.235+.006*(i%2)),.0078,.0078,K,e,7); tube((0,0,.2352+.006*(i%2)),(0,0,.2365+.006*(i%2)),.0050,.0050,K2,e,6); e.rotation_euler=(.03*(i-1.5),.05*(i-1.5),0); S.append(e)
    g,gs=H.hand(None,(0,0,0),(0,0,0),SKW,'#59643f',1.45); H.grip(gs,.52); [still_(*[x for x in q if x]) for q in gs]
    def fn(t):
        a=ease((t-.15)/.55); u=ease((t-.98)/.55); z=.31+.19*u; g.location=V((.30,.30,.62)).lerp(V((.106,.560,z-.022)),a)+V((.03*u,-.10*u,0)); g.rotation_euler=(-.55+.1*u,.25,.10); H.grip(gs,.30+.32*a)
        S[2].location=(.042+.03*u,.712-.10*u,.0+.19*u)
    on(g,fn); still_(S[2]); return lambda t:aim(s.camera,V((-.06+.03*t,-.42+.05*t,.60)),V((.055,.72,.075)),34,.0)
def stack(n=5,x0=1.9,v=0,ph=0):   # a squad along the wall, on the street side
    for i in range(n):
        J=mar(i+1,(x0+i*.82,10.35-.10*(i%2),0),pi/2-.15); kneel(J,0,-.16) if i%2 else pose(J,body=-.16,legL=.25,legR=-.2,shinL=-.25,shinR=-.12); ports(J,(.10,.24,.12),(.1,.35,.75)); on(J['head'],lambda t,J=J,i=i:setattr(J['head'],'rotation_euler',(0,0,.35*math.sin(t*1.7+i*1.4)+(.25 if i==0 else 0))))
def s02():   # one behind the other at the gate
    s=capitol(HUE,flashes=WINS); stack(6,2.75); return lambda t:aim(s.camera,V((-1.7+.25*t,5.0+.25*t,1.55)),V((3.3,11.6,1.0)),31,.0)
def s03():   # what is behind it
    s=capitol(HUE,flashes=WINS); N().tracers([(-7.5,29.5,6.4),(4.8,29.5,6.4),(-4.8,29.5,2.3)],(0,6,.8),9,.26,.13,2,spread=6); [soft((x,y,.1),t0,12,1.1,.8,seed=i+1,life=(.7,1.3),size=(.12,.32)) for i,(x,y,t0) in enumerate(((-1.4,16,.3),(1.6,18,.9),(-.4,14,1.4)))]
    return lambda t:aim(s.camera,V((-.3+.1*t,5.6+1.1*t,1.75))+shake(t,.03,9),V((.5,29,2.9)),29,.0)
# ---------------------------------------------------------------- before
def s04():   # a small workshop, a rifle on the bench
    s=reset(SHOP); box((8,8,.1),mat('#8a6a4c'),None,(0,1,-.05)); W=mat('#b89a78'); box((8,.15,1.05),W,None,(0,4.0,.52)); box((8,.15,1.4),W,None,(0,4.0,3.2)); [box((2.9,.15,1.6),W,None,(sx*2.55,4.0,1.75)) for sx in (-1,1)]
    [box((.05,.10,1.5),mat('#efe6d2'),None,(x,3.94,1.75)) for x in (-1.1,0,1.1)]; [box((2.25,.10,.05),mat('#efe6d2'),None,(0,3.94,z)) for z in (1.04,1.75,2.48)]
    B=Batch(); [house(x,26,7,6,h,i+1,B=B,roof=None,col=c) for i,(x,h,c) in enumerate(((-9,6,'#b06a52'),(-1.6,7,'#d8c49a'),(5.8,6,'#a85c4a'),(13,7,'#c9b89a')))]; B.done(); box((60,40,.1),mat('#b8b0a0'),None,(0,24,-.3)); tree((3.4,17,0),6,2,('#7fa04c','#90b058','#6f9044')); lib('craig').auto((-2.8,18,-.2),pi/2,'#5f86a8')
    box((3.6,.85,.09),mat('#a07a50'),None,(0,2.75,.95)); [box((.12,.6,.9),mat('#7d5a3a'),None,(x,2.75,.45)) for x in (-1.6,1.6)]
    r=empty('r',None,(.42,2.62,1.16),(0,0,-pi/2)); P().m14(r,mag=False).scale=(1.15,)*3; [box((.12,.10,.16),mat('#6f4c30'),None,(x,2.62,1.07)) for x in (.22,.94)]
    for i,(x,z,L) in enumerate(((-1.75,2.05,.5),(-1.55,2.1,.38),(-1.95,2.0,.44),(1.65,2.1,.46),(1.9,2.05,.36))): tube((x,3.86,z-L/2),(x,3.86,z),.02,.02,mat('#8f969c'),None,6); tube((x,3.86,z),(x,3.86,z+.18),.032,.03,mat('#a8583c'),None,6)
    [tube((x+.25,2.98,1.0),(x+.25,2.98,1.0+h),.05,.05,mat(c),None,8) for x,h,c in ((1.25,.18,'#8a4a3a'),(1.42,.12,'#c9a24a'),(-1.35,.16,'#4f6f5a'))]
    J=fig('#8c4a3c','#4a5470',SKW,HRW,h=1.76); J['root'].location=(-.18,2.0,0); J['root'].rotation_euler=(0,0,-.42); loft([ring_z(-.35,.215,.155),ring_z(.25,.215,.155),ring_z(.36,.12,.15)],mat('#c2ae88'),None,J['body']); c=box((.13,.09,.05),mat('#f0e6d0'))
    def fn(t): q=.14*math.sin(t*5.2); pose(J,body=(-.24,0,-.04),head=(-.30,0,-.15+.1*math.sin(t*.9))); reach(J,'R',(.20+q,.52,.20),(1,-.3,-.6)); reach(J,'L',(-.27,.46,.20),(-1,-.3,-.6)); bpy.context.view_layer.update(); c.location=J['foreR'].matrix_world@V((0,.02,-.32))
    join(J,fn); still_(c); motes(60,((-1.4,1.4),(1.6,3.8),(.9,2.6)),4,(.002,.006)); return lambda t:aim(s.camera,V((1.25-.12*t,-.10+.08*t,1.80)),V((.02,2.7,1.08)),31,.0)
def s05():   # two doors on one street
    s=reset(TOWN); box((60,30,.1),mat('#c4bdb0'),None,(0,2,-.05)); box((60,3.4,.16),mat('#d9d2c4'),None,(0,8.4,.02)); B=Batch()
    def bx(cx,cy,cz,sx,sy,sz,c): v=[(cx+a*sx/2,cy+b*sy/2,cz+e*sz/2) for e in (-1,1) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]; B.add(v,[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],c)
    bx(-3.0,12,3.2,5.9,4,6.4,'#a9604a'); bx(3.0,12,3.6,6.0,4,7.2,'#cdb48c'); bx(-3,9.95,6.5,6.1,.3,.3,TRIM); bx(3,9.95,7.3,6.2,.3,.3,TRIM); [bx(x,9.96,5.0,.95,.1,1.4,'#53687c') for x in (-4.4,-2.9,-1.4,1.5,3,4.5)]
    for x0,c in ((-1.55,'#4a5a3a'),(1.62,'#8f2f30')): bx(x0,9.94,1.25,1.12,.12,2.35,TRIM); bx(x0,9.90,1.2,.92,.12,2.2,c); bx(x0,9.84,1.65,.62,.06,.95,'#9fc0d0'); bx(x0,9.84,3.05,2.6,.16,.72,c); ico(.035,mat('#e2b94a'),None,(x0+.34,9.80,1.15),1)
    letters('U.S. ARMY',.46,mat('#f7f0dc'),None,(-1.55,9.74,3.05)); letters('MARINES',.50,mat('#f7e2a0'),None,(1.62,9.74,3.05)); bx(-3.15,9.90,1.65,1.5,.08,2.0,TRIM); bx(.05,9.90,1.55,.95,.08,1.35,'#efe6d2')
    B.add([(-3.8,9.84,.82),(-2.5,9.84,.82),(-2.5,9.84,2.5),(-3.8,9.84,2.5)],[(0,1,2,3)],'#8fc0e0'); B.add([(-3.8,9.83,1.35),(-3.45,9.83,1.95),(-3.25,9.83,1.65),(-2.9,9.83,2.12),(-2.5,9.83,1.4),(-2.5,9.83,1.2),(-3.8,9.83,1.2)],[(0,1,2,3,4,5,6)],'#eef3f8'); B.add([(-3.8,9.82,.82),(-2.5,9.82,.82),(-2.5,9.82,1.35),(-3.1,9.82,1.42),(-3.8,9.82,1.28)],[(0,1,2,3,4)],'#3f6f42'); letters('GERMANY',.36,mat('#fffaf0'),None,(-3.15,9.79,1.06))
    B.add([(-.32,9.84,1.0),(.42,9.84,1.0),(.42,9.84,2.1),(-.32,9.84,2.1)],[(0,1,2,3)],'#b03a34'); B.add([(.05,9.83,2.0),(.32,9.83,1.62),(.05,9.83,1.12),(-.22,9.83,1.62)],[(0,1,2,3)],'#f0d27a'); B.done()
    J=fig('#8c4a3c','#4a5470',SKW,HRW,h=1.76); X=lambda t:-1.75+3.35*ease((t-1.35)/1.75)
    def fn(t):
        m=ease((t-1.25)/.3)*(1-ease((t-2.95)/.3)); a=2*pi*1.15*t; q,c=math.sin(a)*m,math.cos(a)*m; yaw=-pi/2*m; pose(J,body=(-.05,0,0),legL=.44*q,legR=-.44*q,shinL=-.1-.7*max(0,c),shinR=-.1-.7*max(0,-c),armL=-.35*q,armR=.35*q,foreL=.25,foreR=.25,head=(.12*(1-m),0,.35*ease((t-.3)/.4)*(1-ease((t-1.1)/.3)))); J['root'].location=(X(t),8.2+.75*ease((t-2.9)/.8),.1); J['root'].rotation_euler=(0,0,yaw)
    join(J,fn); return lambda t:aim(s.camera,V((-1.9+2.9*ease((t-.7)/2.5),1.0+.12*t,1.55)),V((-1.75+3.1*ease((t-.8)/2.4),9,1.35)),31,.0)
# ---------------------------------------------------------------- Hue
def s06():   # the river, the bridge, the smoke
    s=reset({**HUE,'fogd':620,'ao':2.5}); N().ground(1500,lambda x,y:0,('#8d9070','#989a7a','#828668'),30,3,(0,500),.3); quads([((0,215,.25),(700,0,0),(-14,58,0))],mat('#7f96b0')); [quads([((random.Random(i).uniform(-120,120),random.Random(i+50).uniform(165,262),.35),(random.Random(i+9).uniform(3,11),0,0),(0,.35,0))],mat('#b4c4d4')) for i in range(34)]
    B=Batch(); rd=random.Random(5)
    for i in range(150):
        far=i%5>1; x=rd.uniform(-150,150); y=rd.uniform(300,560) if far else rd.uniform(40,146)
        if not far and abs(x-6-(y-140)*-.0)<9: continue
        w,h=rd.uniform(9,17),rd.uniform(4.5,9); house(x,y,w,rd.uniform(8,13),h,i,B=B,rot=rd.choice((0,.12,pi/2)),roof=rd.choice(('#8a5444','#96604c','#7a4c42','#a06a54')),door=False)
    for k in range(6):   # the bridge
        y0=146+k*22; n=8
        for sx in (-3.4,3.4):
            Q=[V((6+sx,y0+22*j/n,2+6.2*math.sin(pi*j/n))) for j in range(n+1)]; [B.tube(a,b,.42,.42,'#c4c8d0',4) for a,b in zip(Q,Q[1:])]; [B.tube((6+sx,y0+22*j/n,2),(6+sx,y0+22*j/n,2+6.2*math.sin(pi*j/n)),.20,.20,'#b0b6c0',4) for j in range(1,n)]
        B.tube((6,y0,-3),(6,y0,2),1.4,1.4,'#a8a49c',6)
    B.done(name='city'); box((7.4,134,.7),mat('#a7a9b0'),None,(6,212,2)); box((420,5,8),mat('#96806c'),None,(-10,292,4)); box((26,10,9),mat('#a08a74'),None,(-70,290,4.5)); box((17,8,6),mat('#a08a74'),None,(-70,290,12)); tube((-70,290,15),(-70,290,34),.4,.25,mat('#d9d4c8'),None,5); flag_nlf(None,(-69.6,290,25),13,8.5,.5)
    [tree((rd.uniform(-130,130),rd.choice((rd.uniform(135,152),rd.uniform(280,287),rd.uniform(60,130))),0),rd.uniform(7,12),i,('#5d7450','#6b8259','#4f6546')) for i in range(46)]; ridge(1500,190,'#8f98b4',3,4200,320,0,-10); ridge(1050,90,'#a0a4b8',7,3200,240,0,-10)
    [column((x,y,3),h,w,15,i+2,('#5d5864','#6d6672','#7d7680'),(.42,.06),.06,fire=False) for i,(x,y,h,w) in enumerate(((-46,330,95,13),(60,120,70,9),(40,380,110,15),(-95,110,60,8)))]; return lambda t:aim(s.camera,V((-26+5*t,-40+13*t,60-2.0*t)),V((4,235,2)),31,.0)
def s07():   # in the court, from the roof across the street
    s=capitol(HUE); 
    for i,(x,y,v,r) in enumerate(((-1.5,16,.9,0),(1.0,18.5,1.0,.25),(-3.2,24,.95,-.35))): J=foe(i,rot=r); P().march(J,lambda t,x=x,y=y,v=v,r=r:(x-math.sin(r)*v*t,y+math.cos(r)*v*t,0,r),1.1,i*1.7,.42)
    for i,(x,y,r) in enumerate(((-2.9,28.6,pi+.2),(2.9,28.6,pi-.3),(6.4,23,2.2))): foe(i+1,(x,y,0),r)
    P().bag; B=Batch(); rd=random.Random(3); [P().bagrow(B,a,b,0,rd,i,rows=4) for i,(a,b) in enumerate((((-5.2,27.2),(-2.9,27.2)),((2.9,27.2),(5.2,27.2))))]; B.done(); return lambda t:aim(s.camera,V((-7.5+1.0*t,3.2+.5*t,9.6-.5*t)),V((.9,26,1.0)),32,.0)
def s07b():   # looking at it through a hole in a wall
    s=capitol(HUE); W=Batch(); rd=random.Random(8)
    def bx(cx,cy,cz,sx,sy,sz,c): v=[(cx+a*sx/2,cy+b*sy/2,cz+e*sz/2) for e in (-1,1) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]; W.add(v,[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],c)
    for i in range(22):
        for j in range(13):
            x,z=-2.75+i*.25+(.125 if j%2 else 0),.12+j*.24
            if ((x-.1)/1.05)**2+((z-1.75)/.95)**2<1+.16*rd.random(): continue
            bx(x,2.9,z,.24,.30,.225,('#8a7f86','#7d737c','#968a8e')[rd.randrange(3)])
    W.done(name='hole'); A=mar(1,(-.42,1.95,-.12),-.12); C=mar(3,(.62,2.05,-.12),.18); [ports(J,(.10,.24,.05),(.1,.35,.75)) for J in (A,C)]; pose(A,body=-.12); pose(C,body=-.10); on(A['head'],lambda t:setattr(A['head'],'rotation_euler',(.16*ease((t-.5)/.7),0,-.08))); on(C['head'],lambda t:setattr(C['head'],'rotation_euler',(.02,0,.30-.35*ease((t-.2)/.6)))); return lambda t:aim(s.camera,V((.0+.05*t,-.55+.16*t,1.55)),V((.15,3,1.42)),30,.0)
def s08():   # up the pole
    s=capitol({**HUE,'fogd':210}); return lambda t:aim(s.camera,V((1.9+.35*t,12.6+.35*t,1.5+3.0*ease(t/3.0))),V((POLE[0]+.75*ease(t/2.2),POLE[1],1.6+7.3*ease((t-.05)/2.4))),32,.0)
# ---------------------------------------------------------------- the big gun
def rr106(parent=None,loc=(0,0,0),rot=0):
    """106 mm recoilless rifle on its tripod, muzzle +Y. The breech is open at the back: that is where the blast goes"""
    e=empty('rr',parent,loc,(0,0,rot)); G,D,K=mat('#66704a'),mat('#525b3c'),mat('#26262a'); z=1.12; tube((0,-.55,z),(0,.4,z),.115,.105,G,e,10); tube((0,.4,z),(0,2.55,z),.082,.076,G,e,10); tube((0,2.55,z),(0,2.63,z),.092,.092,D,e,10); tube((0,-.55,z),(0,-.86,z),.13,.19,D,e,10); disc(e,(0,-.865,z),(0,-1,0),.165,K,10); tube((.0,-.1,z+.17),(0,1.35,z+.17),.028,.022,K,e,6); [box((.05,.08,.12),D,e,(0,y,z+.11)) for y in (.0,.8)]
    box((.30,.34,.24),D,e,(0,.10,z-.20)); [tube((0,.1,z-.26),p,.045,.035,G,e,6) for p in ((-.85,-.65,.03),(.85,-.65,.03),(0,1.35,.03))]; tube((-.18,-.05,z-.18),(-.34,-.12,z-.14),.022,.022,K,e,5); box((.09,.18,.10),K,e,(-.19,-.12,z+.10)); return e
def streets(look=HUE,seed=1):
    s=reset(look); N().ground(150,lambda x,y:0,('#8f8a90','#989299','#868188'),30,3,(0,50),.3); B=Batch(); rd=random.Random(seed)
    for i in range(6): house(-8.4,2+i*9.4,8.6,8,rd.uniform(5.6,8.4),seed*10+i,B=B,rot=pi/2); house(8.4,-1+i*9.4,8.6,8,rd.uniform(5.6,8.4),seed*20+i,B=B,rot=-pi/2)
    [quads([((sx*4.6,40,.06),(.9,0,0),(0,50,0))],mat('#aaa29c')) for sx in (-1,1)]; house(0,58,22,10,9,9,B=B,col=OCH[0]); [B.blob((rd.choice((-1,1))*rd.uniform(2.2,4.6),rd.uniform(3,34),.06),rd.uniform(.08,.30),rd.choice(('#c9b48c','#8a5444','#a89c94','#b8a898')),rd) for _ in range(60)]; B.done(name='st'); column((-3,64,4),30,5,15,3,('#6d6672','#7d7580','#5d5764'),(.35,.05),.08,fire=False)
    for i in range(5): tube((-4.9,6+i*11,0),(-4.9,6+i*11,6.6),.08,.06,mat('#5a5054'),None,5); box((1.3,.08,.08),mat('#5a5054'),None,(-4.9,6+i*11,6.2))
    return s
def s09():   # laid on the street
    s=streets(); e=rr106(loc=(.25,6.2,0)); A=mar(3,(-.32,5.75,0),-.05,rifle=False); kneel(A,0,-.18); reach(A,'R',(.24,.34,.50)); reach(A,'L',(.02,.44,.46)); C=mar(2,(1.05,5.3,0),.75,rifle=False); kneel(C,0,-.2); sh=empty('sh',C['body'],(-.05,.42,.36),(0,0,.5)); tube((0,-.42,0),(0,.05,0),.055,.055,mat('#c9a24a'),sh,8); tube((0,.05,0),(0,.42,0),.055,.008,mat('#5f6a45'),sh,8); reach(C,'R',(.14,.40,.32)); reach(C,'L',(-.16,.44,.30)); K=mar(1,(-1.5,9.6,0),.3); walk(K,lambda t:(-1.55+.2*t,8.6+.3*t,0,-.3),0,.8,.3)
    on(C['body'],lambda t:setattr(C['body'],'rotation_euler',(-.2-.12*ease(t/.8),0,.25*ease(t/.8)))); return lambda t:aim(s.camera,V((-1.55+.2*t,1.4+.25*t,1.35)),V((.35,8.4,.95)),31,.0)
def s10():   # it kicks backwards
    H=at('s10',HIT1); s=streets(seed=1); rr106(loc=(.75,7.0,0)); A=mar(3,(1.75,7.0,0),.1,rifle=False); kneel(A,0,-.25); reach(A,'L',(-.20,.40,.44)); reach(A,'R',(.12,.20,.74)); K=mar(1,(0,0,0),0); ports(K); x0,y0=-.75,4.7
    def fn(t):
        a=2*pi*1.05*min(t,H)+.5; q,c=math.sin(a),math.cos(a); k=ease((t-H-.04)/.55); m=min(t,H); pose(K,legL=.42*q*(1-k)+.55*k,legR=-.42*q*(1-k)+.15*k,shinL=-.15-.6*max(0,c)*(1-k)-.8*k,shinR=-.15-.6*max(0,-c)*(1-k)-.3*k,body=(-.08+.18*k,0,.1*k),head=(.35*k,0,.2*k)); K['root'].location=(x0+.35*m-.35*out((t-H)/.6)*(t>H),y0+.3*m-.5*out((t-H)/.6)*(t>H),(.45*math.sin(pi*min(1,max(0,(t-H)/.55)))+.16*k)); K['root'].rotation_euler=(1.45*k,0,-.55-.9*k)
    join(K,fn); flare((.75,6.05,1.12),H-.02,2.3,(0,-1,0),30); flare((.75,9.7,1.12),H-.02,1.2,(0,1,0),16,4)
    soft((.70,5.2,.7),H+.02,46,2.8,1.5,seed=4,life=(1.0,2.2),size=(.16,.46),a=.26); soft((.55,3.9,.3),H+.05,30,2.6,1.0,seed=7,life=(1.0,2.0),size=(.10,.32),a=.24)
    N().chunks((.7,5.2,.2),H,3,14,6,.07,('#a89c94','#c9b48c')); return lambda t:aim(s.camera,V((-1.35+.12*min(t,H),-.4+.2*min(t,H),1.35))+shake(t,.012+(.34*math.exp(-3.2*(t-H)) if t>H else 0),13),V((-.18,6.4,.82)),31,.0)
def s10b():   # near silence. A helmet, still rocking
    s=streets({**CLOSE,'fogd':26},seed=1); h=empty('h',None,(.05,2.7,.11),(2.75,.2,.5)); N().m1(h,-.02,1.05); on(h,lambda t:setattr(h,'rotation_euler',(2.95+.22*math.exp(-1.4*t)*math.sin(t*9),.24*math.exp(-1.2*t)*math.cos(t*9),.5))); r=empty('r',None,(-.62,3.1,.05),(0,pi/2,.9)); N().m16(r)
    soft((.2,6,.2),-1.0,30,4,1.4,seed=3,life=(3,5),size=(.35,.9)); motes(90,((-1.3,1.3),(1.2,5),(.05,2.2)),4,(.004,.011),('#e8dcd0','#c9bdb4'),(.10,.02,-.05)); return lambda t:aim(s.camera,V((-.18+.05*t,-.10+.08*t,.95)),V((.02,3.0,.16)),33,.05-.03*t)
# ---------------------------------------------------------------- inside
def s11():   # up again
    s=streets({**HUE,'fogd':90},seed=1); K=mar(1,(-.1,5.0,0),-.15); C=mar(2,(.95,5.4,0),.75,rifle=False); 
    def fn(t): k=ease((t-.05)/.75); pose(K,legL=1.45*(1-k)+.2*k,shinL=-1.45*(1-k)-.15*k,legR=-.05-.15*k,shinR=-1.5*(1-k)-.1*k,body=-.55*(1-k)-.1*k,head=(.25*k-.1,0,0)); K['root'].location=(-.1,5.0+.25*k,-.42*(1-k))
    ports(K,(.10,.26,.10),(.1,.35,.75)); join(K,fn); pose(C,body=-.25); on(C['foreL'],lambda t:reach(C,'L',V((-.30,.52,.12)).lerp(V((-.24,.50,.34)),ease(t/.7)))); still_(C['armL']); soft((.3,8,.2),-1.6,26,4,1.5,seed=5,life=(2.6,4),size=(.3,.8)); return lambda t:aim(s.camera,V((-1.0+.1*t,1.3+.1*t,1.25)),V((.10,5.6,.88)),31,.0)
def entry(s,v=1.15,y0=26.0,men=2):   # he walks into the dark, first
    K=mar(1); walk(K,lambda t:(0,y0+v*t,.0+.32*ease((y0+v*t-26.9)/1.5),0),.4,1.05,.44); [walk(mar(i+2),lambda t,i=i:((-.75,.8)[i],y0-2.1-i*1.0+v*t,.32*ease((y0-2.1-i+v*t-26.9)/1.5),0),1.9*i+1,1.05,.44) for i in range(men)]; return K
def dcam(s,t,y=20.4,push=.55): aim(s.camera,V((-.12+.04*t,y+push*t,1.65)),V((.0,30,1.45)),32,.0)   # the camera place used again at the end
def s11b(): s=capitol(HUE,town=False,smoke=False); entry(s); return lambda t:dcam(s,t)
def hall(look=HALLW,L=26,W=1.55,H=3.5,seed=3,flag=True):
    """a corridor of offices: tiles, ochre dado, doors left and right, daylight and the court at the far end"""
    s=reset(look); B=Batch(); n=int(L/.5)
    for j in range(n):
        for i in range(6): x0=-W+i*2*W/6; B.add([(x0,j*.5,0),(x0+2*W/6,j*.5,0),(x0+2*W/6,j*.5+.5,0),(x0,j*.5+.5,0)],[(0,1,2,3)],('#c9bda8','#8a5a4a')[(i+j)%2])
    def bx(cx,cy,cz,sx,sy,sz,c): v=[(cx+a*sx/2,cy+b*sy/2,cz+e*sz/2) for e in (-1,1) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]; B.add(v,[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],c)
    D={1:(4.2,9.4,14.6,19.8),-1:(6.8,12.0,17.2,22.4)}
    for sx in (-1,1):
        e=0
        for d in D[sx]+(L+.6,):
            a,b=e,d-.55; bx(sx*(W+.1),(a+b)/2,.55,.2,b-a,1.1,'#b88a4c'); bx(sx*(W+.1),(a+b)/2,(1.1+H)/2,.2,b-a,H-1.1,'#dcc894'); bx(sx*(W+.02),(a+b)/2,1.12,.1,b-a,.07,'#7d5a3c'); e=d+.55
            if d<L: bx(sx*(W+.1),d,(2.3+H)/2,.2,1.1,H-2.3,'#dcc894'); [bx(sx*(W+.03),d+q*.58,1.17,.16,.09,2.34,'#6d4c34') for q in (-1,1)]; bx(sx*(W+.03),d,2.36,.16,1.25,.10,'#6d4c34')
    B.done(name='hall'); 
    for sx in (-1,1):
        for d in D[sx]: glowq([((sx*(W+2.3),d,1.4),(0,1.6,0),(0,0,1.8))],'#ffe9c0',.95); quads([((sx*(W+1.2),d,.0),(1.2,0,0),(0,.9,0))],mat('#a8987c')); noshade(obj('beam',[(sx*W,d-.5,2.25),(sx*W,d+.5,2.25),(-sx*W*.3,d+.1,.02),(-sx*W*.3,d-.9,.02)],[(0,1,2,3)],mat('#fff0c8',1,.05,False))); quads([((sx*W*.32,d-.35,.012),(W*.52,0,0),(0,.42,0))],mat('#f4dfae',.85))
    box((2*W+.4,L,.1),mat('#a8987c'),None,(0,L/2,H+.05)).visible_shadow=False; rd=random.Random(seed); Q=Batch()
    for _ in range(64): x,y,a=rd.uniform(-W+.2,W-.2),rd.uniform(1.5,L-1),rd.uniform(0,3); q=Matrix.Rotation(a,3,'Z'); Q.add([V((x,y,.015+.004*rd.random()))+q@V(p) for p in ((-.11,-.15,0),(.11,-.15,0),(.11,.15,.01),(-.11,.15,.02))],[(0,1,2,3)],rd.choice(('#f0e8d4','#e2d8c0','#d9d4cc')))
    Q.done(); box((.7,.45,.75),mat('#7d5a3c'),None,(W-.45,7.4,.37),(0,0,.2)); box((.42,.42,.5),mat('#6d4c34'),None,(-W+.35,10.2,.22),(1.4,0,.5))
    bx=None; [box((W-.75,.2,H),mat('#cdb680'),None,(sx*(W+.75)/2,L,H/2)) for sx in (-1,1)]; box((1.5,.2,H-2.7),mat('#cdb680'),None,(0,L,(2.7+H)/2))
    q=glowq([((0,L+40,6),(40,0,0),(0,0,26))],'#f0dfca'); quads([((0,L+9,-.02),(20,0,0),(0,9,0))],mat('#c9bda8')); box((30,.5,3.0),mat('#d9c08a'),None,(0,L+17,1.5)); [tree((x,L+20,0),7,i,('#6f8a5a','#7f9a66','#5f7a4e')) for i,x in enumerate((-4,3.4))]; tube((.12,L+9,0),(.12,L+9,9),.06,.05,mat('#8a8078'),None,6)
    if flag: flag_nlf(None,(.16,L+9,2.0),1.9,1.25,seed=1)
    motes(110,((-1.3,1.3),(1,16),(.2,3)),5,(.004,.011)); return s
def s12():   # door by door, behind him
    s=hall(flag=False); K=mar(1); v=2.7; p=lambda t:4.0+v*t
    def path(t): return (.12*math.sin(t*2.2),p(t),0,0)
    walk(K,path,.3,1.55,.52); N().aimed(K,(.10,.34,.40),(0,0,0)); on(K['body'],lambda t:setattr(K['body'],'rotation_euler',(-.20,0,.42*math.sin(t*2.9+.4)))); on(K['head'],lambda t:setattr(K['head'],'rotation_euler',(.12,0,.30*math.sin(t*2.9+.9)))); [walk(mar(i+2),lambda t,i=i:((-.85,.9)[i],p(t)-(-2.7 if i==0 else -4.6)+0,0,(-.7,.6)[i]),i*2,1.4,.40) for i in range(0)]
    return lambda t:aim(s.camera,V((-.40+.75*ease(t/2.6),.7+v*t*.97,1.55))+V((.0,0,.03*abs(math.sin(t*9)))),V((.05,p(t)+3.5,1.16)),29,.0)
def s13():   # daylight at the end, and there it is
    s=hall(L=11,flag=False); flag_nlf(None,(-.72,17.6,1.55),2.4,1.6,seed=1); K=mar(1,(-.66,7.2,0),0); ports(K,(.10,.24,.10),(.1,.35,.75)); C=mar(3,(1.05,8.6,0),.5); kneel(C,0,-.12); ports(C); pose(K,body=-.08,legL=.2,legR=-.15,shinL=-.2); on(K['head'],lambda t:setattr(K['head'],'rotation_euler',(.05*ease(t/.8),0,.05-.2*ease((t-.1)/.6)))); soft((0,20,.1),-1,10,2,.6,seed=3,life=(3,4),size=(.2,.5)); return lambda t:aim(s.camera,V((.34-.06*t,2.2+.55*t,1.62)),V((.10,11,1.45)),33,.0)
# ---------------------------------------------------------------- the flag comes down
def haul(J,rate,ph=0):   # hand over hand
    def fn(t):
        a=2*pi*rate*t+ph; q=math.sin(a); reach(J,'R',(.05,.40,.52+.22*q),(1,-.3,-.6)); reach(J,'L',(-.05,.40,.52-.22*q),(-1,-.3,-.6)); pose(J,body=(-.05+.04*q,0,.06*q),head=(.45,0,0),legL=.18,legR=-.18,shinL=-.18,shinR=-.12)
    join(J,fn)
def s14():   # two men on one rope
    s=capitol(HUE); A=mar(1,(POLE[0]-.10,POLE[1]-.72,.0),.0,rifle=False); C=mar(3,(POLE[0]+.78,POLE[1]-.15,0),pi/2-.1,rifle=False); haul(A,1.5); haul(C,1.5,pi); [tube((POLE[0]+dx,POLE[1]-.14,.9),(POLE[0]+dx*.6,POLE[1]-.10,11.3),.012,.012,mat('#efe6d0'),None,4) for dx in (-.06,.06)]; return lambda t:aim(s.camera,V((POLE[0]-1.35+.15*t,POLE[1]-4.0+.1*t,1.05)),V((POLE[0]+.22,POLE[1],1.55)),32,.0)
def s14b():   # and down it comes
    s=capitol(HUE,flag=False); f=flag_nlf(None,(POLE[0]+.05,POLE[1],9)); on(f,lambda t:setattr(f,'location',(POLE[0]+.05,POLE[1]-.02,7.2-5.0*ease((t+.1)/1.6)))); A=mar(1,(POLE[0]-.55,POLE[1]-.35,0),-.55,rifle=False); C=mar(3,(POLE[0]+.3,POLE[1]+.75,0),pi-.2,rifle=False); haul(A,1.7); haul(C,1.7,pi); [tube((POLE[0]+dx,POLE[1]-.12,.9),(POLE[0]+dx*.6,POLE[1]-.10,11.3),.012,.012,mat('#efe6d0'),None,4) for dx in (-.06,.06)]
    [mar(i,(x,y,0),r) for i,(x,y,r) in enumerate(((-3.0,26,pi*1.2),(.2,27.6,pi),(7.4,25,2.5)))]; return lambda t:aim(s.camera,V((POLE[0]-1.5+.2*t,POLE[1]-8.4+.2*t,1.35)),V((POLE[0]+.6,POLE[1],3.7-1.3*ease((t+.1)/1.6))),32,.0)
# ---------------------------------------------------------------- rice
def den(look=FIRE,win=True):   # an office at night
    s=reset(look); box((8,8,.1),mat('#a8765c'),None,(0,2,-.05)); quads([((-4+i*.5,2,.004),(.008,0,0),(0,4,0)) for i in range(17)]+[((0,-2+i*.5,.004),(4,0,0),(0,.008,0)) for i in range(17)],mat('#7d5444')); W=mat('#cdb27c'); D=mat('#a87a48'); 
    box((8,.2,1.0),D,None,(0,4.4,.5)); box((8,.2,1.0),W,None,(0,4.4,3.2)); [box((3.2,.2,1.7),W,None,(sx*2.4,4.4,1.85)) for sx in (-1,1)]; [box((.05,.12,1.7),mat('#5a4434'),None,(x,4.36,1.85)) for x in (-.8,0,.8)]; box((1.6,.12,.05),mat('#5a4434'),None,(0,4.36,1.9)); glowq([((0,9,2.5),(7,0,0),(0,0,4))],'#4f5c92'); [setattr(o,'visible_shadow',False) for o in bpy.data.objects if o.type=='MESH' and o.location.z>3]; return s
def flames(x,y,z,k=1,n=9,seed=1):
    rd=random.Random(seed)
    for i in range(n):
        o=noshade(loft([[(r*math.cos(2*pi*j/5),r*math.sin(2*pi*j/5),q) for j in range(5)] for q,r in ((0,.035*k),(.07*k,.05*k),(.20*k,.004))],mat(('#ff9a3a','#ffc45a','#ff7a2e')[i%3],1.25,1,False))); a=rd.uniform(0,2*pi); d=rd.uniform(0,.10)*k; ph=rd.uniform(0,6); on(o,lambda t,o=o,a=a,d=d,ph=ph:(setattr(o,'location',(x+d*math.cos(a),y+d*math.sin(a),z)),setattr(o,'scale',(1,1,.7+.5*abs(math.sin(t*8+ph)))),setattr(o,'rotation_euler',(.12*math.sin(t*6+ph),.12*math.cos(t*7+ph),t+ph))))
def canteen(par=None,k=1): e=empty('ct',par); e.scale=(k,)*3; G=mat('#7a8456'); loft([ring_z(z,.078*q,.044*q,12) for z,q in ((-.115,.55),(-.10,.82),(-.07,.97),(-.02,1),(.03,.95),(.065,.75),(.085,.40),(.09,.32))],G,None,e); tube((0,0,.085),(0,0,.120),.021,.021,mat('#2c2c2e'),e,8); loft([ring_z(-.03,.0795,.0455,12),ring_z(-.015,.0795,.0455,12)],mat('#59623f'),None,e); return e
def sit_(J,x,y,rot,lean=-.30): P().sitting(J,x,y,rot,lean); J['root'].location.z-=.30
def s15():   # an upturned canteen, and one drop
    s=den(); [box((.62,.42,.30),mat(('#6f7a4a','#7d7348')[i%2]),None,(x,y,.15),(0,0,r)) for i,(x,y,r) in enumerate(((-.95,3.3,.1),(.95,3.35,-.1),(.0,3.75,0)))]; J=[mar(i,rifle=False) for i in (1,2,3)]; [sit_(q,x,y,r) for q,(x,y,r) in zip(J,((-.80,3.10,pi+.95),(.82,3.10,pi-.95),(0,3.55,pi)))]; [reach(q,'R',(.12,.36,.10)) or reach(q,'L',(-.12,.36,.10)) for q in J]
    f,fs=lib('leavey').hand(None,(.115,.92,1.12),(.10,1.45,.75),SKW,'#59643f',.95); lib('leavey').grip(fs,.62); [still_(*[x for x in q if x]) for q in fs]; c=canteen(None,1.15); c.location=(-.04,1.02,1.07); on(c,lambda t:setattr(c,'rotation_euler',(.15,pi-.25+.18*math.sin(t*9)*(t<.9),.2))); d=noshade(ico(.012,mat('#dfeef8',1.05),None,(0,0,-9),1,scale=(1,1,1.4))); on(d,lambda t:setattr(d,'location',(-.06,1.02,.90-4.9*(t-.8)**2) if .8<t<1.25 else (-.06,1.02,.91) if .35<t<=.8 else (0,0,-9))); flames(0,2.3,.02,1.2); [tube((.16*math.cos(a),2.3+.16*math.sin(a),.03),(-.12*math.cos(a),2.3-.12*math.sin(a),.05),.02,.02,mat('#5a4030'),None,5) for a in (0,1,2.1)]
    return lambda t:aim(s.camera,V((-.12+.05*t,-.20+.06*t,1.22)),V((.02,1.9,.80)),32,.0)
def s15b():   # beer and cola and rice
    s=den(); H=lib('leavey'); X,Y=0,1.25; flames(X,Y,.03,1.6,14); [box((.13,.09,.30),mat('#8a6a5a'),None,(X+.27*math.cos(a),Y+.27*math.sin(a),.12),(0,0,a)) for a in (.3,2.4,4.4)]; M=mat('#6d7078'); loft([ring_z(.27,.20,.20,14),ring_z(.30,.245,.245,14),ring_z(.46,.265,.265,14)],M,None,loc=(X,Y,0)); loft([ring_z(.455,.285,.285,14),ring_z(.475,.285,.285,14)],M,None,loc=(X,Y,0)); disc(None,(X,Y,.478),(0,0,1),.255,mat('#8a5c34'),16); B=Batch(); rd=random.Random(4)
    for _ in range(420): a,r=rd.uniform(0,2*pi),.245*rd.random()**.5; q=Matrix.Rotation(rd.uniform(0,3),3,'Z'); B.add([V((X+r*math.cos(a),Y+r*math.sin(a),.484))+q@V(p) for p in ((-.016,0,0),(0,-.0075,.002),(.016,0,0),(0,.0075,.005))],[(0,1,2,3)],rd.choice(('#f8f0dc','#efe4c8','#fffaf0')))
    B.done(); C=mat('#c9ccd0')
    def vessel(par,kind):
        if kind=='can': tube((0,-.10,0),(0,.10,0),.052,.052,mat('#d8b24c'),par,12); tube((0,-.045,0),(0,.045,0),.0535,.0535,mat('#f2ead6'),par,12); tube((0,.10,0),(0,.108,0),.050,.045,C,par,12)
        else: tube((0,-.15,0),(0,.01,0),.046,.044,mat('#4a2418'),par,10); tube((0,.01,0),(0,.10,0),.044,.018,mat('#5a3020'),par,10); tube((0,.10,0),(0,.145,0),.018,.018,mat('#7a5a44'),par,8)
    def pour(kind,sx,t0,t1,col):
        e=empty('v'); vessel(e,kind); f,fs=H.hand(e,(sx*.055,-.02,.02),(pi/2*0,sx*1.25,sx*1.35),SKW,'#59643f',1.25); H.grip(fs,.55); st=noshade(tube((0,0,0),(0,0,-1),.009,.005,mat(col,1.0),None,6))
        def fn(t):
            k=ease((t-t0)/.35)*(1-ease((t-t1)/.3)); tip=V((X+sx*.09,Y-.01,.80)); d=V((-sx*(.80),0,-.62*k+.30*(1-k))).normalized(); e.rotation_mode='QUATERNION'; e.rotation_quaternion=d.to_track_quat('Y','Z'); L=.108 if kind=='can' else .145; e.location=tip-d*L+V((sx*.45*(1-k),0,.22*(1-k))); fl=t0+.30<t<t1; st.location=tip if fl else (0,0,-9); st.scale=(1,1,.315) if fl else (1,1,.001)
        on(e,fn); still_(st,*[x for q in fs for x in q if x])
    pour('can',-1,.35,2.0,'#f0c460'); pour('cola',1,1.55,3.3,'#8a4a2c')
    for i in range(12):
        o=noshade(ico(1,mat('#cfc4d4',1,.10,False),None,sub=2)); ph=i/12; on(o,lambda t,o=o,ph=ph,i=i:(setattr(o,'location',(X+.10*math.sin(i*2.1)+.05*math.sin(t+i),Y+.08*math.cos(i*3),.55+.65*((ph+t*.28)%1))),setattr(o,'scale',(.03+.10*((ph+t*.28)%1),)*3)))
    J=[mar(i,rifle=False) for i in (2,3)]; [sit_(q,x,y,r) for q,(x,y,r) in zip(J,((-.62,3.2,pi+.5),(.66,3.2,pi-.5)))]; return lambda t:aim(s.camera,V((-.22+.07*t,-.32+.02*t,1.42)),V((.0,1.36,.50)),33,.0)
# ---------------------------------------------------------------- the grenade
def m26(par=None,k=1): e=empty('m26',par); e.scale=(k,)*3; G=mat('#66704a'); loft([ring_z(z,r,r,10) for z,r in ((-.050,.012),(-.040,.026),(-.015,.036),(.015,.036),(.036,.026),(.044,.015))],G,None,e); loft([ring_z(.020,.0350,.0350,10),ring_z(.030,.0312,.0312,10)],mat('#e2b63c'),None,e); tube((0,0,.042),(0,0,.066),.013,.012,mat('#9aa0a4'),e,8); box((.014,.008,.085),mat('#8d949a'),e,(.036,0,.028),(0,-.22,0)); box((.040,.014,.007),mat('#8d949a'),e,(.014,0,.068)); return e
def office(look=HALLW):
    s=reset({**look,'fogd':0}); B=Batch(); [B.add([(-3+i*.5,j*.5,0),(-2.5+i*.5,j*.5,0),(-2.5+i*.5,j*.5+.5,0),(-3+i*.5,j*.5+.5,0)],[(0,1,2,3)],('#c9bda8','#8a5a4a')[(i+j)%2]) for i in range(12) for j in range(13)]; B.done(); W=mat('#dcc894'); D=mat('#b88a4c'); [box((2.3,.2,2.6),W,None,(sx*2.0,6.1,2.3)) for sx in (-1,1)]; box((6.4,.2,1.05),D,None,(0,6.1,.5)); box((6.4,.2,2.2),W,None,(0,6.1,3.95)); [box((.2,6.5,3.6),W,None,(sx*3.1,3,1.8)).__setattr__('visible_shadow',False) for sx in (-1,1)]
    glowq([((0,16,3),(12,0,0),(0,0,6))],'#f4e2c4'); [box((.08,.16,1.9),mat('#6d4c34'),None,(x,6.0,1.95)) for x in (-.88,.88)]; [box((1.8,.16,.08),mat('#6d4c34'),None,(0,6.0,z)) for z in (1.06,2.84)]; box((.62,.05,1.8),mat(SHUT[0]),None,(1.28,5.86,1.92),(0,.10,-.4)); rd=random.Random(5); Q=Batch()
    for _ in range(26): x,y,a=rd.uniform(-2,2),rd.uniform(.8,5.6),rd.uniform(0,3); q=Matrix.Rotation(a,3,'Z'); Q.add([V((x,y,.012+.004*rd.random()))+q@V(p) for p in ((-.11,-.15,0),(.11,-.15,0),(.11,.15,.01),(-.11,.15,.02))],[(0,1,2,3)],rd.choice(('#f0e8d4','#e2d8c0','#d9d4cc')))
    Q.done(); box((1.5,.75,.06),mat('#7d5a3c'),None,(-1.75,4.6,.78)); [box((.08,.08,.76),mat('#6d4c34'),None,(-1.75+a*.65,4.6+b*.3,.38)) for a in (-1,1) for b in (-1,1)]; return s
def bounce(t,pts,vz=4.9):   # pts=[(t,x,y)]: parabolas from floor to floor
    for (a,x0,y0,z0),(b,x1,y1,z1) in zip(pts,pts[1:]):
        if t<b or (b,x1,y1,z1)==pts[-1]: k=max(0,min(1,(t-a)/(b-a))); T_=b-a; return V((x0+(x1-x0)*k,y0+(y1-y0)*k,z0+(z1-z0)*k+4.9*T_*T_*k*(1-k)))
def s16():   # through the window
    s=office(); g=m26(None,2.0); pts=[(.42,.10,7.6,1.9),(.86,.05,4.7,.06),(1.18,.02,3.7,.06),(1.42,.0,3.0,.06),(1.65,-.02,2.5,.06)]; on(g,lambda t:(setattr(g,'location',bounce(t,pts) if t>.42 else (0,0,-9)),setattr(g,'rotation_euler',(9*t,4*t,1)))); J=mar(1,(-1.05,3.6,0),-pi/2-.3,rifle=False); C=mar(3,(1.15,3.9,0),pi/2+.2,rifle=False)
    for X,sx in ((J,1),(C,-1)):
        def fn(t,X=X,sx=sx): k=ease((t-.95)/.4); pose(X,legL=1.25*(1-k)+.7*k,shinL=-1.4,legR=.9*(1-k)-.35*k,shinR=-1.5+.7*k,body=(-.30-.25*k,.0,0),head=(-.15,0,sx*.55*k)); X['root'].location.z=-.50+.18*k; X['root'].location.x=-sx*1.10-sx*.35*k; reach(X,'R',(.18,.36,.24+.2*k)); reach(X,'L',(-.18,.36,.24+.2*k))
        join(X,fn)
    motes(50,((-1.5,1.5),(1,5),(.3,2.6)),4); return lambda t:aim(s.camera,V((-.10+.04*t,-.55+.1*t,1.30)),V((.02,4.6,.92)),30,.0)
def s16b():   # one of ours
    H=at('s16b',HIT2)-.03; s=office(); g=m26(None,1.55); on(g,lambda t:(setattr(g,'location',(-.30+.32*out(t/1.1),1.02+.03*math.sin(t),.058)),setattr(g,'rotation_euler',(pi/2,.35+.1*math.sin(t*2),.9+5.5*out(t/1.2))),setattr(g,'scale',(1.55,)*3 if t<H else (.0001,)*3))); flare((.02,1.05,.07),H,.62,None,34,3,.12); soft((.02,1.15,.05),H+.03,44,1.5,1.0,seed=4,life=(.8,1.6),size=(.05,.17),a=.30); N().chunks((.02,1.2,.1),H,5,26,5,.045,('#c9bda8','#8a5a4a','#dcc894')); motes(40,((-.7,.7),(.4,2.5),(.05,.9)),5,(.0015,.004))
    return lambda t:aim(s.camera,V((-.16+.03*t,.12+.07*min(t,H),.62))+shake(t,.004+(.26*math.exp(-3.2*(t-H)) if t>H else 0),14),V((.0,1.16,.075)),34,.0)
def s17():   # dust, and a hand on his back
    s=office({**HALLW,'sunp':1.9,'amb_up':'#847f8c'}); J=mar(1,(-.15,3.0,0),-.7,rifle=False); kneel(J,0,-.75); reach(J,'R',(.24,.40,-.10)); reach(J,'L',(-.10,.30,.10)); C=mar(2,(.72,2.9,0),1.0,rifle=False); kneel(C,0,-.38); reach(C,'L',(-.10,.50,.36)); reach(C,'R',(.12,.44,.22)); box((.34,.20,.26),mat('#5c6440'),None,(1.05,2.3,.13),(0,0,.4)); on(J['head'],lambda t:setattr(J['head'],'rotation_euler',(-.35+.1*t,0,0))); soft((-.2,4.6,.1),-1.0,40,2.4,1.8,seed=6,life=(2.4,3.6),size=(.16,.42)); motes(130,((-1.4,1.4),(.8,5),(.05,2.6)),4,(.004,.012),('#e8dcc4','#c9b89c'),(.03,.01,-.08)); return lambda t:aim(s.camera,V((-.30+.06*t,-.35+.10*t,1.30)),V((.12,3.2,.62)),31,.0)
def cross16(x,y,rot=0,m=1):   # rifle, helmet, boots
    e=empty('x',None,(x,y,0),(0,0,rot)); r=empty('r',e,(0,0,.74),(-pi/2,0,0)); N().m16(r); h=empty('h',e,(0,0,1.10),(0,0,0)); N().m1(h,-.02,1.0); [box((.10,.27,.10),mat('#2f2a28'),e,(sx*.085,-.22,.05),(0,0,pi)) for sx in (-1,1)]; [tube((sx*.085,-.12,.05),(sx*.085,-.12,.26),.05,.055,mat('#4a5238'),e,7) for sx in (-1,1)]; return e
def s17b():   # a court full of them
    s=capitol({**HUE,'sun':(-.72,-.35,.26),'sunc':'#ffc48c','sunp':2.5,'amb_up':'#8f94b4','fogd':110},flag=False)
    for r in range(6):
        for c in range(4): cross16(-1.65+c*1.1+(.0 if r%2 else .0),14.2+r*1.9)
    J=mar(1,(.35,12.1,0),0,rifle=False); pose(J,head=-.25,body=-.06,armL=.05,armR=.05); b=loft([[(x*1.0,y,z) for x,y,_ in ring_z(0,.075,.072,7)] for z in (-.12,-.24)],mat('#efe8da'),None,J['armL']); return lambda t:aim(s.camera,V((-1.15+.22*t,7.9+.15*t,2.2+.12*t)),V((.10,17,.75)),31,.0)
# ---------------------------------------------------------------- back, to the green
def green(look=WOOD,seed=2,trail=1.0,grass=1100,x=(-11,11),y=(1.5,34),trees=26,hz_=True):
    s=reset(look); N().ground(120,lambda a,b:.10*noise.noise(V((a*.25,b*.25,seed)))+.30*ease((abs(a)-trail)/2.0),('#7f8a48','#8b9652','#727d40'),50,seed,(0,40),.3); quads([((.12*math.sin(i*1.4),i*1.6-2,.075+.002*(i%2)),(trail*.72,0,0),(0,1.0,0)) for i in range(30)],mat('#a58a5c'))
    N().blades(N().scatter(grass,*x,*y,seed,lambda a,b:abs(a)<trail),('#8fa64c','#7f9842','#a3b45c','#6f8a3c'),1.15,.05,seed,z=lambda a,b:.30*ease((abs(a)-trail)/2.0),per=7); rd=random.Random(seed); jungle([(sx*rd.uniform(3.6,13),rd.uniform(6,46),.2,rd.uniform(7,13)) for i in range(trees//2) for sx in (-1,1)],seed,under=2)
    if hz_: ridge(300,70,'#a3b48c',3,1300,120,0,-6); ridge(170,34,'#8fa670',6,900,80,0,-6)
    return s
def s18():   # off the helicopter, towards the hills
    s=reset({**WOOD,'sun':(-.55,-.40,.50),'fogd':260,'ao':.9,'amb_up':'#a4b8c8','sky_top':'#7faed0'}); N().ground(200,lambda x,y:.12*noise.noise(V((x*.2,y*.2,2))),('#8b9a50','#98a65a','#7d8c46'),50,3,(0,60),.3); N().blades(N().scatter(900,-14,14,2,40,3,lambda x,y:abs(x)<1.2),('#8fa64c','#a3b45c','#7f9842'),.45,.05,3,per=6); h=N().huey(text=False); N().fly(h,lambda t:V((-1.9-.2*t,17.5+1.0*t*t,2.0+2.2*t*t)),lambda t:(-.05-.05*t,.05,.5)); jungle([(-34+i*4.2,44+(i*7)%12,0,9+(i*3)%5) for i in range(17)],4,under=2); ridge(420,120,'#7f9a8c',3,1700,170,0,-6); ridge(280,60,'#7a9a70',6,1300,120,0,-6)
    K=mar(1); walk(K,lambda t:(.35,6.0+1.25*t,0,-.05),.3,1.05,.46); box((.36,.20,.44),mat('#5c6440'),K['body'],(0,-.27,.28)); return lambda t:aim(s.camera,V((-.75+.12*t,1.5+.5*t,1.35)),V((.30,11,1.55)),31,.0)
def s19():   # the last man
    s=green(); [walk(mar(i+(2 if i else 1),radio=i==3),lambda t,i=i:(.10*math.sin(i*2),5.0+i*2.5+.95*t,.08,0),i*1.7,.95,.40,head=(lambda t:(0,0,.75*ease((t-.7)/.5))) if i==0 else None) for i in range(6)]; motes(70,((-2,2),(2,12),(.2,3)),4,(.006,.016),('#fff2b8','#e8e0a0')); return lambda t:aim(s.camera,V((-.75+.1*t,1.0+.6*t,1.45)),V((.15,9,1.15)),31,.0)
def trio(s,y0,gap=.85,v=0,t0=0):   # three of them out of the green
    for i,(x,dy) in enumerate(((-.85,.5),(.05,0),(.95,.6))):
        J=foe(i,rot=pi+(-.12,0,.12)[i]); xs=(-2.6,2.4,3.0)[i]
        def fn(t,J=J,i=i,x=x,dy=dy,xs=xs): k=ease((t-t0-.10*i)/.75) if v else 1; a=t*8+i; m=(1-k)*(k>0); pose(J,body=-.12,legL=.4*math.sin(a)*m+.15*k,legR=-.4*math.sin(a)*m-.15*k,shinL=-.3*m-.1,shinR=-.3*m-.1,head=(0,0,0)); J['root'].location=(xs+(x-xs)*k,y0+dy,.12)
        join(J,fn)
def s19b():   # he turns, and they are there
    s=green(seed=5,trees=22); K=mar(1,(-.50,4.5,.08),-.12); P().kneel; ports(K,(.10,.26,.16),(.0,.30,.55)); pose(K,legL=.2,legR=-.2,shinL=-.2,body=-.08); on(K['head'],lambda t:setattr(K['head'],'rotation_euler',(0,0,.7-.72*ease((t-.05)/.3)))); trio(s,7.7,v=1,t0=.0); motes(60,((-2,2),(2,9),(.2,3)),4,(.006,.016),('#fff2b8','#e8e0a0')); return lambda t:aim(s.camera,V((.55-.02*t,.7+.25*t,1.62)),V((.08,8,1.02)),31,.0)
def s19c():   # an arm's length, dark against the light
    s=green({**WOOD,'sun':(.10,.93,.30),'amb_up':'#5f7468','amb_dn':'#46502f','fogd':22,'fog':'#f0e2a0','sky_hor':'#fff0b8','sky_top':'#d9dca0'},seed=7,trail=2.2,trees=16,grass=700); K=mar(1,(-.78,5.0,.05),-pi/2+.1); ports(K,(.10,.26,.16),(.0,.30,.45)); pose(K,legL=.35,legR=-.3,shinL=-.35,body=-.16); on(K['body'],lambda t:setattr(K['body'],'rotation_euler',(-.16-.05*t,0,0)))
    for i,(x,y,r) in enumerate(((.78,5.0,pi/2),(1.22,5.8,pi/2+.2),(1.05,4.35,pi/2-.25))): J=foe(i,(x,y,.05),r); pose(J,legL=.25,legR=-.25,shinL=-.2,body=-.12)
    motes(80,((-2,2),(3,9),(.2,3)),4,(.006,.018),('#fff6c0','#ffeaa0')); return lambda t:aim(s.camera,V((-.05,.95+.35*t,1.42)),V((.12,5.2,1.02)),32,.0)
def s20():   # from where it falls
    s=green({**WOOD,'sun':(-.45,-.30,.80),'fogd':46},seed=9,trail=2.0,trees=0,grass=1500,x=(-9,9),y=(-4,20),hz_=False); K=mar(1,(0,7.6,.05),0); ports(K,(.10,.26,.16),(.0,.30,.45)); pose(K,legL=.3,legR=-.3,shinL=-.3); on(K['head'],lambda t:setattr(K['head'],'rotation_euler',(1.05*ease((t-.35)/.35),0,0))); on(K['body'],lambda t:setattr(K['body'],'rotation_euler',(-.12+.26*ease((t-.35)/.4),0,0))); trio(s,9.9); jungle([(x,y,0,h) for x,y,h in ((-5.2,4,8),(5,3.2,9),(-6,12,9),(6,12.5,8))],3,under=2)
    lv=Batch(); rd=random.Random(3); [lv.add([V((x,y,z))+V(p)*k for p in ((-.5,0,0),(0,-.16,.05),(.5,0,0),(0,.16,.05))],[(0,1,2,3)],rd.choice(JG)) for x,y,z,k in [(rd.choice((-1,1))*rd.uniform(1.0,2.6),rd.uniform(-.6,3.4),rd.uniform(8.6,10.4),rd.uniform(.5,1.0)) for _ in range(90)]]; noshade(lv.done()); return lambda t:aim(s.camera,V((.15,-.6+2.4*ease(t/1.5)*1.0,13.5-6.3*(t/1.5)**1.6)),V((.05,8.0,.2)),31,.10-.12*t)
def s20b():   # it lands
    H=at('s20b',HIT3); s=green(seed=5,trees=22); K=mar(1,(-.45,6.0,.05),.2)
    def fn(t): k=ease((t-H-.03)/.45); pose(K,legL=.3+.9*k,legR=-.3-.0*k,shinL=-.3-.9*k,shinR=-.15-1.2*k,body=(-.1-.75*k,0,-.3*k),head=(.35-.6*k,0,0)); K['root'].location=(-.45-.55*k,6.0-.25*k,.05-.40*k)
    ports(K); join(K,fn); lib('pirga').blast((1.7,10.0,.3),H,.34); N().chunks((1.6,9.8,.4),H,3,26,8,.12,('#8a7048','#6f7a40','#5a4a34')); lib('parlatore').dust((1.5,9.6,.3),H+.05,60,3.4,2.4,seed=5,life=(1.0,2.0),size=(.12,.42)); return lambda t:aim(s.camera,V((-.15+.05*t,.8+.2*t,1.45))+shake(t,.01+(.42*math.exp(-3*(t-H)) if t>H else 0),13),V((.12,8,1.05)),31,.0)
# ---------------------------------------------------------------- the surgeon
def s21():   # a film held to the light
    s=reset({**COLD,'sunp':.9,'amb_up':'#8fa8b8','amb_dn':'#64757f'}); box((6,.2,5),mat('#7d929c'),None,(0,2.6,1.5)); box((1.62,.10,1.92),mat('#d5dcdc'),None,(0,2.44,1.55)); glowq([((0,2.38,1.55),(.74,0,0),(0,0,.89))],'#1d3a54',1.0); B=Batch(); y=2.36; cb='#ffffff'; c2='#d4f0ff'; 
    def poly(pts,c,yy=y): B.add([(a,yy,b) for a,b in pts],[tuple(range(len(pts)))],c)
    def bone(pts,w,c,yy=y):
        for (a,b),(d,e) in zip(pts,pts[1:]): n=V((-(e-b),d-a)).normalized()*w/2; poly([(a+n.x,b+n.y),(d+n.x,e+n.y),(d-n.x,e-n.y),(a-n.x,b-n.y)],c,yy)
    [poly([(.40-.055,2.28-i*.185),(.40+.055,2.28-i*.185),(.40+.065,2.15-i*.185),(.40-.065,2.15-i*.185)],c2) for i in range(8)]
    brk={2,3,4}
    for i in range(7):
        R=[(.36-.92*math.sin(u)*(.72+.05*i if i<4 else .92),2.20-i*.165-.30*(1-math.cos(u*1.05))) for u in [k*1.35/9 for k in range(10)]]
        if i in brk: bone(R[:6],.052,c2,y-.001*i); bone([(a-.012,b-.055) for a,b in R[6:]],.052,c2,y-.001*i)
        else: bone(R,.052,c2,y-.001*i)
    bone([(.32,2.30),(.05,2.36),(-.28,2.31),(-.50,2.33)],.060,cb,y-.012)   # collarbone
    S1=[(-.50,2.18),(-.16,2.10),(-.18,1.90),(-.46,1.93)]; S2=[(-.47,1.88),(-.19,1.84),(-.27,1.52),(-.36,1.42)]; poly(S1,cb,y-.014); poly(S2,cb,y-.014); poly([(-.66,2.26),(-.50,2.30),(-.48,2.12),(-.62,2.08)],cb,y-.015); bone([(-.63,2.10),(-.68,1.70),(-.69,1.10)],.13,cb,y-.016)
    B.done(name='xray').visible_shadow=False; marks=[((-.33,1.895),.0,.17),((-.395,1.62),.75,.075),((-.43,1.45),.95,.075),((-.46,1.285),1.15,.075)]
    for (a,b),t0,r in marks: o=noshade(obj('ring',[(q*math.cos(2*pi*k/20),0,q*math.sin(2*pi*k/20)) for q in (r,r-.013) for k in range(20)],[(k,(k+1)%20,20+(k+1)%20,20+k) for k in range(20)],mat('#ffc94a',1.1,1,False),None,None,(a,y-.03,b))); t1=at('s21',60.55 if t0==0 else 61.15+t0*.5); on(o,lambda t,o=o,t1=t1:setattr(o,'scale',(max(.0001,(1+.5*(1-ease((t-t1)/.18)))*(t>t1)),)*3))
    f,fs=lib('leavey').hand(None,(.60,2.12,.62),(1.25,0,.25),'#e4e8e0','#8fb8a8',1.35); lib('leavey').grip(fs,.42); [still_(*[x for x in q if x]) for q in fs]; motes(24,((-.8,.8),(.8,2.2),(.7,2.4)),3,(.001,.003),('#cfe6f0','#a8c4d0')); return lambda t:aim(s.camera,V((.04+.02*t,-.95+.10*t,1.40)),V((.03,2.4,1.20)),34,.0)
def surgeon(loc,rot,h=1.8,lamp=False): 
    J=fig('#7fae9c','#7fae9c','#d9a884','#5a4030',h=h,loc=loc,rot=rot); hd=J['head']; C=mat('#8fbcaa'); loft([ring_z(.035,.140,.152,10),ring_z(.12,.142,.155,10),ring_z(.175,.07,.08,10)],C,None,hd); loft([[(x,y+.0,z) for x,y,_ in ring_z(0,w,d,10)] for z,w,d in ((-.115,.085,.115),(-.06,.128,.150),(-.012,.130,.152))],mat('#e8efe8'),None,hd); 
    for n in 'LR': tube((0,0,-.02),(0,0,-.24),.060,.050,C,J['fore'+n],6); ico(.058,mat('#efe8dc'),J['fore'+n],(0,0,-.29),1,scale=(.8,1,1.3))
    return J
def s22():   # under the lamp
    s=reset({**COLD,'sun':(.05,-.25,.95),'sunp':2.6,'amb_up':'#6f8c98','amb_dn':'#5a6c70'}); box((9,9,.1),mat('#7f9698'),None,(0,2,-.05)); box((9,.2,4),mat('#6d8a8e'),None,(0,5.4,2)); box((.72,2.0,.12),mat('#a8b8b8'),None,(0,2.9,.90)); loft([[(-.42,1.9,.93),(.42,1.9,.93),(.30,1.9,1.12),(-.30,1.9,1.12)],[(-.42,2.6,.93),(.42,2.6,.93),(.32,2.6,1.20),(-.32,2.6,1.20)],[(-.42,3.8,.93),(.42,3.8,.93),(.22,3.8,1.06),(-.22,3.8,1.06)]],mat('#8fbcaa'),None); box((1.0,1.95,.03),mat('#7fae9c'),None,(0,2.9,.92))
    A=surgeon((-.62,2.75,0),-pi/2,1.80); C=surgeon((.66,2.95,0),pi/2+.1,1.70); D=surgeon((.05,4.35,0),pi,1.74)
    for J,ph in ((A,0),(C,2),(D,4)): 
        def fn(t,J=J,ph=ph): pose(J,body=(-.26,0,0),head=(-.42,0,.05*math.sin(t+ph))); reach(J,'R',(.08+.02*math.sin(t*2.3+ph),.50,.24+.02*math.sin(t*3+ph)),(1,-.3,-.5)); reach(J,'L',(-.10,.50+.02*math.sin(t*2+ph),.23),(-1,-.3,-.5))
        join(J,fn)
    L=empty('lamp',None,(0,2.8,2.62)); loft([ring_z(0,.50,.50,14),ring_z(.10,.46,.46,14),ring_z(.24,.14,.14,14)],mat('#c9d2d2'),None,L); tube((0,0,.2),(0,.4,1.6),.03,.03,mat('#a8b4b4'),L,6); [noshade(disc(L,(.27*math.cos(a)*(k>0),.27*math.sin(a)*(k>0),-.012),(0,0,-1),.13,mat('#fffbe8',1.4,1,False),12)) for k,a in enumerate((0,0,1.05,2.09,3.14,4.19,5.24))]; [setattr(o,'visible_shadow',False) for o in L.children]
    for q,al in ((1.0,.05),(.7,.05),(.4,.05)): noshade(loft([ring_z(1.12,.62*q,.62*q,14),ring_z(2.58,.40*q,.40*q,14)],mat('#f4fbf0',1.0,al,False),None,loc=(0,2.8,0)))
    box((.55,.4,.04),mat('#c9d2d2'),None,(-.95,1.75,.95)); tube((-.95,1.75,0),(-.95,1.75,.95),.03,.03,mat('#a8b4b4'),None,6); [tube((-1.15+.09*i,1.62,.985),(-1.15+.09*i,1.86,.985),.010,.006,mat('#eef2f2'),None,5) for i in range(5)]; return lambda t:aim(s.camera,V((-.22+.09*t,-.55+.16*t,1.62)),V((.02,3.0,1.42)),30,.0)
# ---------------------------------------------------------------- the way home
def clouds(z,n,seed,y,x,r=(12,22),c=('#ffffff','#f4f2fa'),flat=.40):
    rd=random.Random(seed)
    for i in range(n): cloud(rd.uniform(*r),seed*50+i,None,(rd.uniform(-x,x),rd.uniform(*y),z+rd.uniform(-5,3)),mat(c[i%2]),6,flat)
def jet(parent=None):
    """four-engine airliner of the late 1960s, no airline's livery"""
    r=empty('jet',parent); W,S,D,B=mat('#f2efe8'),mat('#b8bfc8'),mat('#3a4048'),mat('#c9562f'); RR=lambda y,q,z=0:ring(y,q,q*1.06,z,12)
    loft([RR(22,.12,-.5),RR(21.2,.8,-.35),RR(19.5,1.45,-.12),RR(16.5,1.85),RR(-8,1.85),RR(-15,1.25,.45),RR(-21,.35,1.0)],[W,S],lambda p:1 if p.normal.z<-.25 else 0,r); [quads([((sx*1.87,2,.18),(0,17,0),(0,0,.16))],B,r) for sx in (-1,1)]; quads([((sx*1.875,16-i*1.0,.62),(0,.22,0),(0,0,.24)) for i in range(25) for sx in (-1,1)],D,r); quads([((sx*.62,20.45,.62),(.40,-.45*sx*0,0),(0,-.45,.30)) for sx in (-1,1)],D,r)
    for sx in (-1,1):
        wing(sx,1.4,20.5,8.2,2.2,3.2,-9.5,-.9,.9,.95,.22,[S,S],r); wing(sx,.3,6.6,3.4,1.4,-16.6,-19.4,1.0,1.4,.35,.12,[W,S],r)
        for x,y in ((7.6,2.2),(13.2,-2.4)): z=-1.75+.09*x*.9; loft([[(sx*x+a,yy,z+b) for a,_,b in ring(0,q,q,0,10)] for yy,q in ((y+3.0,.62),(y+2.6,.78),(y+.4,.76),(y-1.8,.45))],[S,D],lambda p:1 if abs(p.normal.y)>.9 else 0,r); box((.16,2.6,.9),S,r,(sx*x,y-.1,z+.95),(.0,0,0))
    _p=[(0,-14.2,1.5),(0,-19.6,1.7),(0,-22.0,8.6),(0,-19.2,8.6)]; loft([[(sx*.16,b,c) for _,b,c in _p] for sx in (-1,1)],B,None,r); return r
def s23():
    s=reset(HIGH); clouds(-34,46,3,(70,420),130); clouds(-40,30,5,(420,1000),380,(30,55)); j=jet(); on(j,lambda t:(setattr(j,'location',V((-7+6*t,70+3*t,4+1.0*t))),setattr(j,'rotation_euler',(.05,.16,-pi/2+.62)))); q=V((-.70,.25,.40)); return lambda t:aim(s.camera,V((-2+1*t,0,9)),V((-4+5*t,70,-4.5)),34,.0)
def bronze_star(par):
    H=lib('hackford'); G=mat('#b9793c'); H.star_(par,1.0,.42,-.02,-.20,G); H.star_(par,.20,.08,-.20,-.28,mat('#d9a05c')); loft([[(-.24,.03,.90),(.24,.03,.90),(.24,-.05,.90),(-.24,-.05,.90)],[(-.3,.03,1.12),(.3,.03,1.12),(.3,-.05,1.12),(-.3,-.05,1.12)]],G,None,par); R,W,B='#b0303a','#f4efe6','#27408c'; H.ribbon(par,((.36,R),(.04,W),(.20,B),(.04,W),(.36,R)),1.10); box((.17,.03,.20),mat('#d9a05c'),par,(0,-.04,1.85))
def coat(par): 
    C,C2=mat('#56603f'),mat('#4b5437'); loft([ring_z(-.9,.33,.21,12),ring_z(-.35,.36,.22,12),ring_z(-.02,.39,.21,12),ring_z(.12,.36,.19,12),ring_z(.23,.15,.13,12)],C,None,par); return C2
def s23b():   # on his chest
    s=reset({**TERM,'sun':(-.55,-.55,.55),'sunp':2.8}); glowq([((0,9,.5),(9,0,0),(0,0,9))],'#9fb0c8'); b=empty('b'); box((2.4,.10,3.0),mat('#56603f'),b,(0,.10,0)); 
    loft([[(-.60,.03,.62),(-.30,.03,.62),(-.42,.03,-.75),(-.75,.03,-.75)],[(-.60,-.02,.62),(-.30,-.02,.62),(-.42,-.02,-.75),(-.75,-.02,-.75)]],mat('#4b5437'),None,b); box((.60,.05,.34),mat('#5d6845'),b,(.12,.03,-.40)); box((.64,.06,.10),mat('#4f593a'),b,(.12,.02,-.24)); ico(.028,mat('#8a7a4a'),b,(.12,-.02,-.265),1)
    M=[(bronze_star,-.14,.30),(lib('hackford').purple_heart,.12,1.05),(lib('hackford').purple_heart,.38,1.45)]
    for f,x,t0 in M: e=empty('m',b,(x,.02,.02)); e.scale=(.105,)*3; f(e); on(e,lambda t,e=e,t0=t0,x=x:setattr(e,'rotation_euler',(0,.05*math.sin(t*2.2+x*9),.55*math.exp(-3*max(0,t-t0))*math.sin(7*max(0,t-t0)))))
    on(b,lambda t:setattr(b,'location',(0,0,.006*math.sin(t*2)))); return lambda t:aim(s.camera,V((.06+.05*t,-1.62+.07*t,.08)),V((.12,.0,-.075)),35,.0)
UNI=dict(shirt='#56603f',pants='#4f593a')
def s24():   # the counter
    s=reset(TERM); box((14,14,.1),mat('#b8aea8'),None,(0,4,-.05)); box((14,.2,5),mat('#d9d4c8'),None,(0,6.2,2.5)); box((3.6,.12,1.15),mat('#26303c'),None,(.1,6.05,2.75)); letters('LOS ANGELES - NEWARK',.30,mat('#ffd878',1.0),None,(.2,5.97,3.02)); [letters(x,.22,mat('#e8ecf0',1.0),None,(px,5.97,2.55)) for x,px in (('GATE 7',-1.0),('ON TIME',1.1))]; box((5,.75,1.05),mat('#b8653c'),None,(0,4.35,.52)); box((5.1,.9,.07),mat('#efe6d6'),None,(0,4.35,1.08)); [box((.05,.02,.9),mat('#a05632'),None,(-2.2+i*.55,3.965,.52)) for i in range(9)]
    A=fig('#3f5f8c','#3f5f8c','#d9a27c','#5a3a28',loc=(.62,5.0,0),rot=pi+.12,h=1.68); box((.20,.10,.05),mat('#d8583c'),A['body'],(0,.115,.50)); K=fig(UNI['shirt'],UNI['pants'],SKW,HRW,'garrison','#56603f',loc=(-.42,3.10,0),rot=-.35,h=1.77); pose(K,armL=.1,foreL=.5); tk=box((.20,.10,.008),mat('#fff6e0'))
    def fn(t): k=ease((t-.75)/.6); pose(A,body=(-.10-.10*k,0,0),head=(-.32+.30*ease((t-.1)/.35),0,-.05)); reach(A,'R',V((.16,.34,.22)).lerp(V((.02,.60,.26)),k),(1,-.3,-.5)); reach(A,'L',(-.18,.34,.18),(-1,-.3,-.5)); bpy.context.view_layer.update(); tk.location=A['foreR'].matrix_world@V((0,0,-.36))+V((0,-.04,.02)); tk.rotation_euler=(.3,0,.1)
    join(A,fn); still_(tk); return lambda t:aim(s.camera,V((.42+.06*t,.30+.14*t,1.66)),V((.12,4.6,1.30)),32,.0)
def s25(): s=capitol(HUE,town=False,smoke=False); entry(s,1.15,26.6); return lambda t:dcam(s,t,20.8)
def seat(x,y,c='#c4573a'):
    C,D=mat(c),mat('#8f3d2c'); e=empty('seat',None,(x,y,0)); box((.62,.60,.20),C,e,(0,0,.40)); box((.62,.18,.86),C,e,(0,-.34,.80),(.14,0,0)); box((.46,.14,.20),mat('#f4ead6'),e,(0,-.41,1.18),(.14,0,0)); [box((.10,.58,.10),D,e,(sx*.36,0,.62)) for sx in (-1,1)]; [box((.06,.08,.40),mat('#a8aab0'),e,(sx*.36,0,.38)) for sx in (-1,1)]; box((.5,.4,.3),mat('#a8aab0'),e,(0,0,.15)); return e
def s26():   # through the curtain, to a wide seat and a window full of sky
    s=reset({**HIGH,'sun':(-.80,.30,.42),'sunp':2.9,'amb_up':'#dcd4dc','amb_dn':'#b8a49a','fogd':0,'sky_hor':'#9cc8f4','sky_top':'#3f86d8'}); W=1.62; box((2*W,16,.1),mat('#5f6f94'),None,(0,6,-.05)); quads([((0,6,.006),(.32,0,0),(0,8,0))],mat('#7484a8')); B=Batch(); PW=mat('#f0e8da')
    def bx(cx,cy,cz,sx,sy,sz,c): v=[(cx+a*sx/2,cy+b*sy/2,cz+e*sz/2) for e in (-1,1) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]; B.add(v,[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],c)
    wy=[-1.2+i*.62 for i in range(20)]
    for sx in (-1,1):
        bx(sx*(W+.05),5,.42,.10,15,.86,'#e2d8c8'); bx(sx*(W+.05),5,1.62,.10,15,.62,'#f0e8da'); 
        for i,y in enumerate(wy): bx(sx*(W+.05),y+.31,1.08,.10,.24,.50,'#f0e8da'); bx(sx*(W+.0),y,1.325,.05,.36,.03,'#cfc4b4'); bx(sx*(W+.0),y,.835,.05,.36,.03,'#cfc4b4')
        bx(sx*(W-.28),5,1.98,.62,15,.34,'#e8dfd0'); bx(sx*(W-.10),5,1.80,.12,15,.05,'#c4573a')
    bx(0,5,2.28,2.1,15,.08,'#f7f0e4'); B.done(name='cabin').visible_shadow=True; bpy.data.objects['cabin']; noshade(glowq([((0,5,2.235),(.16,0,0),(0,7,0))],'#fff6dc',1.05)); box((2*W,.15,2.4),mat('#d9cbb4'),None,(0,11.6,1.2)); 
    [seat(sx*x,y) for sx in (-1,1) for x in (.52+.0,1.22) for y in (3.4,5.5,7.5) if not(sx<0 and x<1 and y<4)]
    J=fig(UNI['shirt'],UNI['pants'],SKW,HRW,h=1.76); J['root'].location=(-1.22,3.48,0); pose(J,legL=1.45,legR=1.45,shinL=-1.35,shinR=-1.35,body=.08); J['root'].location.z=.52-.93; reach(J,'R',(.30,.16,.06),(1,-.5,-.5)); reach(J,'L',(-.20,.30,.0),(-1,-.5,-.5)); on(J['head'],lambda t:setattr(J['head'],'rotation_euler',(.02,0,.95*ease((t-1.2)/.9)))); G=mat('#56603f'); 
    [setattr(o,'visible_shadow',False) for o in bpy.data.objects if o.type=='MESH' and o.name.startswith('cabin') and 0]; cy=Batch()
    for sx in (-1,1):
        for i in range(7): x=sx*(.42+.17*i); cy.tube((x,1.15+.05*(i%2),.0),(x,1.15+.05*(i%2),2.24),.10,.10,('#3f4f78','#465884')[i%2],6)
    c=cy.done(name='curtain'); c.visible_shadow=False; tube((-W,1.18,2.2),(W,1.18,2.2),.02,.02,mat('#c9c4bc'),None,5); [cloud(7+i%4,i,None,(-(34+9*(i%3)),4+i*7,-5+3.2*(i%3)),mat('#ffffff'),6,.42) for i in range(9)]; motes(40,((-1.4,1.4),(1.6,7),(.6,2.1)),4,(.002,.005),('#fff4d8','#ffe8c0'))
    u=lambda t:ease(t/3.3); return lambda t:aim(s.camera,V((.30*u(t),-1.55+3.75*u(t),1.50+.05*u(t))),V((-.10-1.05*u(t),4.6-.75*u(t),1.12-.20*u(t))),30,.0)
COUNT_SHOTS=()
LABELS=[(0,2.4,['TRUE STORY'],285),(6.6,9.4,['WALTER KACZMAREK','2ND BATTALION, 5TH MARINES'],1465),(13.3,16.4,['FEBRUARY 1968','HUE, VIETNAM'],285),(23.5,24.6,['106 MM RECOILLESS RIFLE'],285),(50.85,52.3,['THREE MONTHS AFTER THE FIRST WOUND'],285),(66.0,68.1,['BRONZE STAR WITH VALOR','TWO PURPLE HEARTS'],285),(71.7,75.0,['CPL. WALTER KACZMAREK','UNITED STATES MARINE CORPS'],1465)]
SOURCE=(71.7,'SOURCE: NATIONAL PURPLE HEART HONOR MISSION')
HITS=[(HIT1,2),(HIT2,2),(HIT3,3)]
FLASHES=[(HIT1,.08),(HIT2,.08),(HIT3,.10)]
INSERTS=[]
def _lean(f):   # same picture, less render time
    def g(): c=f(); lean(); return c
    return g
for _n in T: globals()[_n]=_lean(globals()[_n])
