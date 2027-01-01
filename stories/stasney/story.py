"""Cole Stasney: a door closes, a door opens, and an hour between them is gone."""
import random
from lp import *
SLUG='stasney'; FPS=30; END=75.0; PCT=67; REAL=True
VOICE='am_michael'; SPEED=1.19
SAY={'2010':'twenty ten','500-pound':'five-hundred-pound','Stasney':'Stazny','Doohen':'Doo-en','Ghazni':'Gahz-nee','Bagram':'Bah-grahm','Io':'Eye-oh'}
L=[
("s01","He shuts the truck door, and sits down.",0.3),
("s02","Next thing he knows, he's upside down, and he can't breathe.",0.45),
("s03","The hour in between is gone.",0.75),
("s04","Specialist Cole Stasney, Vermont National Guard.",0.35),
("s05","May 1, 2010. Highway 1, Afghanistan.",0.35),
("s06","Four trucks, heading back from a mission. His is the third.",0.45),
("s08","The bomb weighs 500 pounds.",1.25),
("s09","The truck flips. Twice.",1.05),
("s10","It lands in a ditch, facing the wrong way.",0.4),
("s11","Behind it, rockets set the fourth truck on fire.",0.5),
("s12","Cole knows none of this. He just wakes up.",0.45),
("s13","Feet above his head. Body armor against his throat.",0.4),
("s14","The gunner's legs aren't moving.",0.45),
("s15","His seat belt is locked. He screams for help.",0.45),
("s16","But everyone in here is hurt. So who's coming?",0.55),
("s17","The man hanging above him. His team leader, Sergeant Doohen.",0.4),
("s18","There's a deep cut in his head. He gets himself loose.",0.45),
("s19","Then he cuts Cole free.",1.45),
("s20","Air.",1.05),
("s21","Then their platoon gets the door open.",0.4),
("s22","They all crawl out alive. Even the gunner.",0.45),
("s23","Helicopters take the wounded to Bagram.",0.4),
("s24","Cole has a brain injury. That hour never comes back.",0.45),
("s25","Two years later, a shelter animal joins him. Her name is Io.",0.35),
("s26","She's always there when he needs her, he says.",0.55),
("s27","One door closed. One door opened.",0.35),
("s28","And in between, somebody cut him loose.",1.3),
]
T={'s01':(0,2.05),'s02':(2.05,3.65),'s02b':(3.65,5.25),'s03':(5.25,7.3),'s04':(7.3,10.4),'s05':(10.4,13.6),'s06':(13.6,15.2),'s06b':(15.2,16.9),'s08':(16.9,18.9),'s08b':(18.9,20.6),'s09':(20.6,22.2),'s10':(22.2,24.6),'s11':(24.6,26.1),'s11b':(26.1,27.5),
   's12':(27.5,30.2),'s13':(30.2,31.75),'s13b':(31.75,33.4),'s14':(33.4,35.35),'s15':(35.35,36.55),'s15b':(36.55,38.1),'s16':(38.1,39.55),'s16b':(39.55,41.0),'s17':(41.0,42.7),'s17b':(42.7,44.5),'s18':(44.5,46.1),'s18b':(46.1,47.75),'s19':(47.75,50.35),'s20':(50.35,51.9),
   's21':(51.9,53.95),'s22':(53.95,56.5),'s23':(56.5,59.05),'s24':(59.05,60.9),'s24b':(60.9,62.4),'s25':(62.4,64.4),'s25b':(64.4,66.3),'s26':(66.3,69.0),'s27':(69.0,70.15),'s27b':(70.15,71.4),'s28':(71.4,75.0)}
HIT1,HIT2,CUT=19.15,21.75,49.10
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
def flare(*a,**k): lib('kaczmarek').flare(*a,**k)
def join(J,fn): lib('leavey').pjoin(J,fn)
def motes(n,b,seed=1,r=(.002,.006),drift=(.03,.01,.02),cols=('#ffe6b0','#ffd694')): lib('leavey').dust(n,b,seed,r,cols,drift)
def look_at(cam,loc,tgt,up,lens=28):   # a camera whose own idea of up can be turned
    f=(V(tgt)-V(loc)).normalized(); r=f.cross(V(up)).normalized(); u=r.cross(f); cam.location=loc; cam.rotation_mode='QUATERNION'; cam.rotation_quaternion=Matrix((r,u,-f)).transposed().to_quaternion(); cam.data.lens=lens
def slerp(a,b,k): a,b=V(a).normalized(),V(b).normalized(); return V(a.slerp(b,k))
# ---------------------------------------------------------------- looks: high dry plain in spring; dust; inside the wreck; dark; evening; hospital; home
PLAIN=dict(sun=(-.55,-.42,.56),sunc='#ffecc6',sunp=3.2,amb_up='#a4b8dc',amb_dn='#a08a68',fog='#ecd9b6',fogd=520,sky_top='#3f86cc',sky_hor='#f6e8cc',sky_bot='#e2cfa8',ao=.8,beams=.12)
HAZE={**PLAIN,'sun':(.50,.58,.46),'fog':'#e2c594','fogd':75,'sky_top':'#b99d72','sky_hor':'#efd8a8','sky_bot':'#dcc08e','beams':.35}
UP=(.77,0,-.64)   # inside the wreck the truck is drawn standing; this is where the real "up" points
HULL=dict(sun=(.90,.16,.10),sunc='#ffe2aa',sunp=4.6,amb_up='#b2b2bc',amb_dn='#a2a2b2',fog='#b79f78',fogd=26,sky_top='#d8c094',sky_hor='#f2dcae',sky_bot='#d8c094',ao=.45,beams=.75,mist=60,plain=True)
INSIDE={**HULL,'sun':(.45,-.55,.70),'sunp':2.8,'amb_up':'#a6a8b2','amb_dn':'#8a8478','fog':'#cbb896','fogd':60,'beams':.35}
DARK=dict(sun=(.2,-.9,.3),sunc='#9fb4e8',sunp=.5,amb_up='#4a5678',amb_dn='#3c4564',fog='#1c2440',fogd=14,sky_top='#1c2440',sky_hor='#1c2440',sky_bot='#1c2440',ao=0,beams=0,plain=True)
EVE=dict(sun=(-.58,.50,.28),sunc='#ffbe80',sunp=2.9,amb_up='#949cc8',amb_dn='#8a6a66',fog='#f0b48a',fogd=640,sky_top='#4f6cb0',sky_hor='#ffcf9c',sky_bot='#eab088',ao=.8,beams=.2)
WARD=dict(sun=(-.45,-.55,.62),sunc='#fff0d4',sunp=1.9,amb_up='#a9b8c8',amb_dn='#8f9698',fog='#cfd8d8',fogd=90,sky_top='#9fb8c8',sky_hor='#dfe8e4',sky_bot='#b9c4c4',ao=.4,beams=.15,plain=True)
HOME=dict(sun=(.55,.55,.42),sunc='#ffdca0',sunp=3.4,amb_up='#b4b0c4',amb_dn='#a48a6c',fog='#e8cfa4',fogd=190,sky_top='#9cc0e0',sky_hor='#ffeecb',sky_bot='#e0cca4',ao=.35,beams=.22,mist=20,plain=True)
ACU=('#9aa08f','#858c7c','#b0b3a2'); VEST='#7f8577'; SKN='#dca57e'; HC='#6a4527'; HD='#2b2018'   # faces and hair are invented
TN,TN2,TN3,GLS,BLK='#c6b085','#a8926a','#d9c69c','#4a5a60','#2a2826'
# ---------------------------------------------------------------- the truck
def cougar(par=None,dist=lambda t:0,gunner=True,open_=None,burnt=False):
    """Cougar 4x4: nose +Y, wheels on z=0. J: root, body (pitch it about its middle), turret, doorL/doorR (rear), wheels"""
    J={}; r=J['root']=empty('cougar',par); b=J['body']=empty('cbody',r,(0,0,1.45)); q=empty('cz',b,(0,0,-1.45)); M,D,L,G,K=[mat(c) for c in ((TN,TN2,TN3,GLS,BLK) if not burnt else ('#5a5048','#463e3a','#6a5e52','#1e1c1c','#221f1e'))]
    sec=lambda y,w,z0,z1,wt:[(-w*.42,y,z0),(w*.42,y,z0),(w,y,z0+.55),(w,y,z1-.16),(wt,y,z1),(-wt,y,z1),(-w,y,z1-.16),(-w,y,z0+.55)]
    loft([sec(-3.15,1.12,.62,2.72,1.0),sec(1.05,1.12,.62,2.72,1.0),sec(1.62,1.10,.66,2.02,1.0)],[M,L,D],lambda p:1 if p.normal.z>.5 else 2 if p.normal.z<-.2 else 0,q,'hull')
    loft([sec(1.55,1.0,.72,1.92,.92),sec(3.05,.86,.80,1.66,.78)],[M,L,D],lambda p:1 if p.normal.z>.5 else 2 if p.normal.z<-.2 else 0,q,'hood')
    quads([((sx*.47,1.40,2.34),(.38,0,0),(0,-.235,.225)) for sx in (1,-1)],G,q); [box((.05,.06,.66),D,q,(x,1.40,2.35),(.80,0,0)) for x in (0,.93,-.93)]
    for sx in (1,-1):
        quads([((sx*1.125,y,2.12),(0,h,0),(0,0,.20)) for y,h in ((.45,.36),(-.75,.22),(-1.65,.22),(-2.5,.22))],G,q); [box((.03,2*h+.14,.05),D,q,(sx*1.13,y,zz)) for y,h in ((.45,.36),(-.75,.22),(-1.65,.22),(-2.5,.22)) for zz in (1.89,2.35)]
        box((.04,1.0,1.45),L,q,(sx*1.125,.45,1.68)); quads([((sx*1.15,.45,2.14),(0,.34,0),(0,0,.19))],G,q); box((.05,.16,.05),K,q,(sx*1.17,.12,1.66)); box((.42,.9,.07),D,q,(sx*1.28,.45,.86))   # front door, step
        box((.34,1.55,.10),D,q,(sx*1.16,2.1,1.42)); box((.34,1.5,.10),D,q,(sx*1.20,-1.9,1.36)); box((.30,1.0,.45),D,q,(sx*1.20,-.45,1.05))   # mudguards, side locker
        box((.20,.10,.18),K,q,(sx*.70,3.08,1.30)); disc(q,(sx*.70,3.14,1.30),(0,1,0),.085,mat('#fff1c8',.95) if not burnt else K,8); tube((sx*1.1,1.30,2.3),(sx*1.48,1.42,2.3),.02,.02,K,q,4); box((.05,.20,.34),K,q,(sx*1.48,1.42,2.25)); box((.10,.05,.20),mat('#a83a2c'),q,(sx*.98,-3.17,1.30)); tube((sx*.9,-2.9,2.70),(sx*.92,-3.0,4.4),.012,.006,K,q,4)
    box((1.15,.06,.52),K,q,(0,3.06,1.22)); quads([((x,3.10,1.22),(.03,0,0),(0,0,.22)) for x in [-.48+.16*i for i in range(7)]],D,q); box((2.1,.20,.28),D,q,(0,3.18,.86)); [box((.12,.14,.14),L,q,(sx*.6,3.32,.86)) for sx in (1,-1)]
    for sx,n in ((-1,'doorL'),(1,'doorR')):   # the two rear doors, hinged outside
        d=J[n]=empty(n,q,(sx*.74,-3.17,1.70)); box((.72,.07,1.42),L,d,(-sx*.365,0,0)); quads([((-sx*.37,-.045,.36),(.17,0,0),(0,0,.16))],G,d); box((.05,.09,.34),K,d,(-sx*.62,-.07,-.12)); [box((.10,.05,.10),D,d,(-sx*.02,-.04,z)) for z in (-.5,.5)]
    box((1.0,.45,.06),D,q,(0,-3.38,.72)); [box((.05,.40,.30),D,q,(sx*.47,-3.36,.86)) for sx in (1,-1)]
    J['wheels']=[]
    for sx in (1,-1):
        for y in (2.1,-1.9):
            w=empty('wheel',q,(sx*.98,y,.60)); J['wheels'].append(w); tube((-.19,0,0),(.19,0,0),.60,.60,K,w,14); tube((sx*.17,0,0),(sx*.20,0,0),.34,.30,D,w,9); tube((sx*.19,0,0),(sx*.25,0,0),.12,.10,L,w,7); [box((.40,.11,.05),mat('#1d1b1a'),w,(0,.60*math.cos(a),.60*math.sin(a)),(a+pi/2,0,0)) for a in [2*pi*i/14 for i in range(14)]]
            on(w,lambda t,w=w:setattr(w,'rotation_euler',(-dist(t)/.60,0,0)))
    t=J['turret']=empty('turret',q,(0,-.55,2.72)); tube((0,0,0),(0,0,.10),.56,.54,D,t,12); [box((.05,.70,.62),M,t,(sx*.50,.05,.40),(0,0,0)) for sx in (1,-1)]; [box((.44,.05,.62),M,t,(sx*.33,.50,.40),(0,0,-sx*.35)) for sx in (1,-1)]; quads([((sx*.535,.05,.50),(0,.20,0),(0,0,.11)) for sx in (1,-1)],G,t); box((.60,.05,.40),M,t,(0,-.50,.30)); tube((0,.45,.48),(0,1.55,.50),.032,.026,K,t,6); box((.13,.55,.16),K,t,(0,.20,.46))
    if gunner: g=J['gunner']=gi(5,(0,-.02,-1.02),0,None); g['root'].parent=t; reach(g['body'] and g,'R',(.12,.36,.34)); reach(g,'L',(-.12,.36,.34))
    return J
def gi(i,loc=(0,0,0),rot=0,arms='rifle',gear=True,hair=None): return lib('leavey').trooper(ACU,VEST,('#dca57e','#c98f68','#e0ae88','#8a5a3c','#d9a27c')[i%5],hair or ('#6a4527','#2b2018','#4a321f','#1d1512','#7a5a34')[i%5],(1.78,1.82,1.75,1.80,1.74)[i%5],loc,rot,i+3,False,gear,arms)
def cole(loc=(0,0,0),rot=0,helm=False,**k): J=gi(0,loc,rot,None); helm or bare(J); return J
def doohen(loc=(0,0,0),rot=0): J=gi(1,loc,rot,None); bare(J); return J
def bare(J): [bpy.data.objects.remove(o) for o in list(J['head'].children) if o.name.startswith('helmet') or (o.name.startswith('box') and o.location.y>.15)]
def roll(J,f,v,seed=0):   # drive along +Y with a little life in the springs
    on(J['root'],lambda t:setattr(J['root'],'location',f(t))); on(J['body'],lambda t:(setattr(J['body'],'rotation_euler',(.012*noise.noise(V((t*3,seed,1))),.016*noise.noise(V((t*2.3,seed,5))),0)),setattr(J['body'],'location',(0,0,1.45+.03*noise.noise(V((t*5,seed,9))))))) ; return J
# ---------------------------------------------------------------- Highway 1
def land(f,xs,ys,cols,seed=1,name='terrain'):
    rd=random.Random(seed); n=len(xs); vs=[(x+(rd.uniform(-.2,.2)*(xs[min(n-1,i+1)]-xs[i]) if abs(x)>4.6 else 0),y,0) for y in ys for i,x in enumerate(xs)]; vs=[(x,y,f(x,y)) for x,y,_ in vs]; fs=[]
    for j in range(len(ys)-1):
        for i in range(n-1): a=j*n+i; q=(a,a+1,a+n+1,a+n); fs+=[(q[0],q[1],q[2]),(q[0],q[2],q[3])] if (i+j)%2 else [(q[0],q[1],q[3]),(q[1],q[2],q[3])]
    return obj(name,vs,fs,[mat(c) for c in cols],lambda p:max(0,min(len(cols)-1,int((noise.noise(p.center*.11)+.5+rd.uniform(-.2,.2))*len(cols)))))
def prof(x,y):   # raised road, a ditch on each side, then the plain
    a=abs(x); z=0 if a<4.3 else -1.35*ease((a-4.3)/2.0) if a<6.5 else -1.35+1.0*ease((a-6.9)/2.6); return z+(.45*noise.noise(V((x*.10,y*.10,3)))+1.2*noise.noise(V((x*.02,y*.02,7))) if a>9 else .10*noise.noise(V((x*.6,y*.6,2)))*(a>4.4))
CR=(.6,0.0)   # crater
def hole(x,y): d=math.hypot(x-CR[0],y-CR[1]); return -2.0*math.exp(-(d/2.5)**2)+.55*math.exp(-((d-4.1)/1.1)**2)
def highway(look=PLAIN,seed=3,crater=False,yr=(-60,260),town=True,hills_=True,stones=900):
    s=reset(look); f=(lambda x,y:prof(x,y)+hole(x,y)) if crater else prof; E_=[4.3,4.8,5.4,6.0,6.6,7.2,8,9,10.5,12.5,15,19,25,33,45,62,90,140,230,380]; xs=[-e for e in E_[::-1]]+[-3.6,-2.6,-1.6,-.6,.4,1.4,2.4,3.4]+E_
    ys=[]; y=yr[0]
    while y<yr[1]: ys.append(y); y+=.7 if crater and abs(y)<8 else 1.6 if -12<y<45 else 4
    ys+=[yr[1]+40,yr[1]+120,yr[1]+300]; land(f,xs,ys,('#cdb384','#bfa373','#d9c296','#b39a6c'),seed); rd=random.Random(seed)
    A,W=mat('#8f8a86'),mat('#e6dfcc'); Q=[]
    for i in range(int((yr[1]-yr[0])/2)):   # road surface in slabs, so that some of them can be missing
        for k in range(3):
            x=-2.43+2.43*k; yy=yr[0]+1+2*i
            if crater and math.hypot(x-CR[0],yy-CR[1])<4.2: continue
            Q.append(((x,yy,.03),(1.225,0,0),(0,1.01,0)))
    (quads(Q,A) if crater else quads([((0,(yr[0]+yr[1])/2,.03),(3.65,0,0),(0,(yr[1]-yr[0])/2,0))],A)); quads([((0,yr[0]+4*i,.045),(.07,0,0),(0,.9,0)) for i in range(int((yr[1]-yr[0])/4)) if not(crater and abs(yr[0]+4*i)<5)],W); quads([((sx*3.45,(yr[0]+yr[1])/2,.04),(.05,0,0),(0,(yr[1]-yr[0])/2,0)) for sx in (1,-1)] if not crater else [((sx*3.45,c,.04),(.05,0,0),(0,h,0)) for sx in (1,-1) for c,h in (((yr[0]-5)/2,(-5-yr[0])/2),((yr[1]+5)/2,(yr[1]-5)/2))],W)
    if crater:
        for i in range(46): a=rd.uniform(0,6.28); d=rd.uniform(3.0,6.5); x,y=CR[0]+d*math.cos(a),CR[1]+d*math.sin(a); o=box((rd.uniform(.4,1.3),rd.uniform(.4,1.1),.14),mat(('#8f8a86','#7d7874','#6b6663')[i%3]),None,(x,y,f(x,y)+.12),(rd.uniform(-.5,.5),rd.uniform(-.5,.5),a))
        litter('rubble',260,(-9,9),(-10,12),lambda x,y:f(x,y)+.03,seed,None,.7,('#7d7874','#a08a68','#6b6663'))
    litter('stones',stones,(-24,24),(yr[0]*.4,60),lambda x,y:f(x,y),seed,lambda x,y:abs(x)<4.4,1.5,('#b8a27a','#a08a66','#cbb68e')); litter('tufts',900,(-30,30),(-16,80),lambda x,y:f(x,y),seed+1,lambda x,y:abs(x)<7.6,1.5,('#9a9a5c','#848a52','#b0a868'))
    if town:
        H=lib('leavey'); [H.house(x,y,w,d,h,i) for i,(x,y,w,d,h) in enumerate(((46,90,12,10,3.6),(62,112,10,12,4),(-58,120,14,10,3.8),(-44,150,10,9,3.4),(84,150,12,10,3.8)))]; W2=mat('#c2a678'); [box((26,.5,2.4),W2,None,(54,78,.6)),box((.5,40,2.4),W2,None,(41,98,.6)),box((30,.5,2.4),W2,None,(-54,108,.6))]
        for i in range(26): sx=rd.choice((1,-1)); tree((sx*rd.uniform(34,100),rd.uniform(70,190),-.6),rd.uniform(4,8),i,('#7f9a54','#6f8a4a','#8fa85e'))
    if hills_: ridge(1500,150,'#9a93a8',seed,4200,420,0,-20); ridge(900,58,'#b09a86',seed+4,3200,260,200,-14)
    return s
def convoy(v,y0,x=1.7,gap=17,n=4,dusty=True):
    R=[]
    for i in range(n):
        J=cougar(dist=lambda t:v*t); roll(J,lambda t,i=i:(x,y0-gap*i+v*t,0),v,i); J['turret'].rotation_euler=(0,0,(.1,.7,-.7,2.8)[i]); R.append(J)
        if dusty: [soft((x+sx,y0-gap*i-3+v*.4*k,.1),.4*k-1,8,.9,.9,seed=i*9+k+(sx>0)*40,life=(1.0,1.8),size=(.12,.5),a=.12,cols=('#e2c99c','#d6ba8a','#ecd8b0','#cbb07e')) for k in range(8) for sx in (.9,-.9)]
    return R
# ---------------------------------------------------------------- inside. Cole sits on the left wall, Doohen on the right, the gunner stands in the ring in front
IW,IH,IL='#c4b795','#8d8468','#d8cba8'
def cab(look=HULL,door=True,lit=True,loose=True,front=True):
    s=reset(look); W,D,L,K,S,ST=[mat(c) for c in (IW,IH,IL,'#33322f','#5c6250','#3a3c38')]; J={}
    def wall(sx):   # a wall with three real window holes
        ws=(-1.45,-.35,.75); h=.24; x=sx*1.10; box((.10,4.6,1.05),W,None,(x,0,.525)); box((.10,4.6,.42),W,None,(x,0,1.64)); e=[-2.3]+[q for c in ws for q in (c-h,c+h)]+[2.3]
        for a,b in zip(e[::2],e[1::2]): box((.10,b-a,.40),W,None,(x,(a+b)/2,1.24))
        for c in ws:
            [box((.16,.05,.48),D,None,(x,c+q*(h+.02),1.24)) for q in (1,-1)]; [box((.16,2*h+.08,.05),D,None,(x,c,1.24+q*.22)) for q in (1,-1)]
            noshade(quads([((x+sx*.03,c,1.24),(0,h,0),(0,0,.20))],mat('#fff0c8',1.15) if sx>0 and lit else mat('#57482f' if lit else '#3a4262')))
        for y in (-1.9,-.9,.2,1.3): box((.05,.07,1.75),L,None,(sx*1.03,y,.9))
        tube((sx*.98,-2.2,1.72),(sx*.98,2.0,1.72),.022,.022,K,None,5)
    wall(1); wall(-1); box((2.3,4.6,.08),D,None,(0,0,-.04)); quads([((0,-2.1+.3*i,.004),(1.0,0,0),(0,.02,0)) for i in range(15)],K)
    for x,y,a,b in ((0,-1.15,2.3,2.3),(0,1.95,2.3,.7),(-.87,.80,.56,1.6),(.87,.80,.56,1.6)): box((a,b,.08),L,None,(x,y,1.89))   # roof round the gunner's ring
    box((2.3,1.62,.05),D,None,(0,.8,1.935)); tube((0,.80,1.86),(0,.80,2.25),.62,.62,K,None,14); [tube((0,.8,z),(0,.8,z+.03),.64,.64,D,None,14) for z in ()]
    if front: box((.72,.10,1.85),W,None,(-.76,2.3,.92)); box((.72,.10,1.85),W,None,(.76,2.3,.92)); box((.9,.10,.50),W,None,(0,2.3,1.62)); box((.9,.5,1.35),mat('#3c3a36'),None,(0,2.75,.68)); [box((.5,.12,.85),S,None,(sx*.55,2.5,.95)) for sx in (1,-1)]
    for sx in (1,-1):
        for y in (-1.35,-.35): chair(sx,y)
    box((.34,.30,.34),K,None,(-.90,.38,.70)); [box((.02,.22,.09),mat('#6f7568'),None,(-.72,.38,z)) for z in (.62,.76)]; noshade(box((.012,.05,.02),mat('#8affa0',1.2),None,(-.705,.33,.77))); tube((-.9,.45,.88),(-.95,.6,1.7),.010,.010,K,None,4); box((.10,.10,.42),mat('#b3402e'),None,(.98,1.45,.5))   # radios, extinguisher
    if door:
        J['d']=[]; box((.40,.10,1.85),W,None,(-.95,-2.3,.92)); box((.40,.10,1.85),W,None,(.95,-2.3,.92)); box((1.6,.10,.22),W,None,(0,-2.3,1.74))
        for sx in (1,-1):
            d=empty('door',None,(sx*.75,-2.30,.82)); J['d'].append(d); box((.745,.08,1.62),L,d,(-sx*.3725,0,0)); box((.60,.03,1.40),W,d,(-sx*.37,.05,0)); noshade(quads([((-sx*.37,.072,.42),(.16,0,0),(0,0,.13))],mat('#fff0c8',1.1) if lit else mat('#3a4262'),d)); box((.07,.10,.40),K,d,(-sx*.64,.09,-.08)); tube((-sx*.64,.13,-.26),(-sx*.30,.13,-.26),.022,.022,K,d,6); [box((.06,.04,.12),K,d,(-sx*.03,.06,z)) for z in (-.55,.55)]
    return s,J
def chair(sx,y):   # blast seat hung on the wall, with its four straps added by belts()
    S,ST=mat('#5c6250'),mat('#3a3c38'); box((.44,.46,.08),S,None,(sx*.72,y,.44)); box((.10,.44,.62),S,None,(sx*.97,y,.84)); box((.10,.26,.20),S,None,(sx*.97,y,1.26)); [tube((sx*1.02,y+q,.30),(sx*1.02,y+q,1.55),.018,.018,ST,None,5) for q in (.19,-.19)]; box((.40,.05,.30),ST,None,(sx*.74,y,.27))
def belts(J,cut=None):   # straps over shoulders and lap, on the man
    b=J['body']; B=mat('#26282a'); o=[]
    for sx in (1,-1): o.append(box((.05,.02,.46),B,b,(sx*.10,.215,.20),(.10,0,sx*-.0))); box((.05,.20,.02),B,b,(sx*.10,.10,.455)); o.append(box((.17,.02,.05),B,b,(sx*.12,.205,-.02)))
    box((.075,.035,.075),mat('#c0a040'),b,(0,.222,-.01)); return o

# ---------------------------------------------------------------- the throw: rear over front, twice, 8 m down the road, into the right-hand ditch, nose to the rear
from mathutils import Quaternion as Qn
QEND=(Matrix.Rotation(pi-.42,3,'Z')@Matrix.Rotation(math.radians(-112),3,'Y')).to_quaternion(); PEND=V((6.9,8.5,-.12))
def thrown(P,ft):   # ft = film time
    u=max(0,min(1,(ft-HIT1)/(HIT2-HIT1))); d=ft-HIT1
    if d<=0: P.location=(1.7,1.9+10*d,1.45); P.rotation_quaternion=(1,0,0,0); return
    e=ease(u*.9+.1*u*u); P.rotation_quaternion=Qn((1,0,0,0)).slerp(QEND,e)@Qn((1,0,0),-4*pi*min(1,u*1.02)**.94); P.location=V((1.7,1.9,1.45)).lerp(PEND,u)+V((0,0,4.5*4*u**.72*(1-u**.72)))
    if ft>HIT2: k=ft-HIT2; P.location=PEND+V((0,0,.28*math.exp(-k*5)*abs(math.sin(k*9)))); P.rotation_quaternion=Qn((0,0,1),.03*math.exp(-k*4)*math.sin(k*14))@QEND
def flyer_(ft0,gunner=False,**k):
    P=empty('pivot'); P.rotation_mode='QUATERNION'; J=cougar(P,dist=lambda t:10*min(t,HIT1-ft0) if ft0<HIT1 else 1.0*(1-math.exp(-t*.8)),gunner=gunner,**k); J['root'].location=(0,0,-1.45); J['turret'].rotation_euler=(0,0,-.7); on(P,lambda t:thrown(P,ft0+t)); return P,J
def wreck(open_=0,**k):
    P,J=flyer_(HIT2+9,**k)
    if open_: J['doorL'].rotation_euler=(0,0,-1.9); J['doorR'].rotation_euler=(0,0,1.9); J['doorR'].location.z-=.0
    return P,J
def dustbank(seed=1,n=5,a=.10,y=(2,16),x=(-2,12),z=.4): rd=random.Random(seed); [soft((rd.uniform(*x),rd.uniform(*y),z),-2.5+.35*i,10,4,1.6,seed=seed*7+i,life=(4,7),size=(.5,1.6),a=a,cols=('#dcc194','#cfb285','#e6cfa4','#c4a678')) for i in range(n)]
def burning(loc,seed=1,h=14,w=1.5,flames=True,t0=0):
    q_=set(bpy.data.objects); column((loc[0],loc[1],loc[2]+.9),h,w,46,seed,('#3a3434','#4a4240','#5c524c','#2c2828'),(.35,.10),.13,fire=False); c_=bpy.context.scene.cycles; c_.transparent_max_bounces=64; c_.min_transparent_bounces=64
    for i,o in enumerate([o for o in bpy.data.objects if o not in q_]): o.data.materials[0]=mat(('#3a3434','#544a46','#6a5e56','#2c2828')[i%4],.9,.42,False); t0 and on(o,lambda t,o=o:setattr(o,'hide_render',t<t0+1.2*(i%7)/7))
    if flames:
        rd=random.Random(seed); O=[]
        for i in range(34):
            o=noshade(ico(1,mat(('#ff7a1a','#ffb52e','#ff5a1a','#ffe08a')[i%4],1.15),None,sub=1,jit=.3,seed=i)); ph=rd.random(); ox,oy=rd.uniform(-.9,.9),rd.uniform(-1.8,1.8); q=rd.uniform(.25,.6); O.append(o)
            on(o,lambda t,o=o,ph=ph,ox=ox,oy=oy,q=q:(lambda k:(setattr(o,'location',(loc[0]+ox*(1-.5*k)+.2*k,loc[1]+oy*(1-.3*k),loc[2]+2.0*k)),setattr(o,'scale',(q*(1-k)**.6*.8+.001,q*(1-k)**.6*.8+.001,q*(1-k)**.6*1.7+.001)),setattr(o,'hide_render',t<t0)))((t*1.5+ph)%1))
# ---------------------------------------------------------------- faces
def face(who='cole',loc=(-.70,-.35,.72),rot=-pi/2,k=.80,vest=.0,helm=False,glasses=False,plain=False,hand_=None):
    """portrait in the seat. vest = how far the armor has ridden up. Returns body, head, parts"""
    F=lib('fike'); b,h=F.fikebust(ACU if not plain else ('#8fa3a8',),False,None,(1,-1)); b.location=loc; b.rotation_euler=(0,0,rot); b.scale=(k,)*3; sk={'cole':SKN,'doohen':'#c98f68'}[who]; hc={'cole':HC,'doohen':HD}[who]; P={}
    for o in h.children_recursive+b.children_recursive:
        if o.type=='MESH':
            for i,m in enumerate(o.data.materials):
                if m==mat(F.SKF): o.data.materials[i]=mat(sk)
                elif m==mat(F.HRF): o.data.materials[i]=mat(hc)
                elif m==mat('#d2966e') and who=='doohen': o.data.materials[i]=mat('#b97e58')
    if not helm and not plain: F.crop_hair(h,hc)
    if not plain: v=vest; P['vest']=loft([ring_z(-.9,.37,.26),ring_z(-.2+v,.392,.262),ring_z(.03+v,.33,.232),ring_z(.10+v,.25,.215)],mat(VEST),None,b,'vest'); [box((.17,.05,.20),mat('#747a6c'),b,(x,.262,-.42+v)) for x in (-.2,0,.2)]; box((.20,.03,.05),mat('#6b705e'),b,(0,.268,-.13+v))
    if helm: lib('leavey').helmet(h,ACU,1.12,.30); [tube((sx*.150,.05,.20),(sx*.06,.12,0),.010,.010,mat('#6b705e'),h,4) for sx in (1,-1)]
    if glasses: [box((.100,.012,.062),mat('#5f6f78',1,.45,False),h,(sx*.060,.186,.192),(0,0,-sx*.28)) for sx in (1,-1)]; box((.235,.016,.012),mat('#22211f'),h,(0,.190,.226)); [tube((sx*.115,.17,.215),(sx*.158,.0,.205),.006,.006,mat('#22211f'),h,4) for sx in (1,-1)]
    P['lids']=[box((.058,.020,.040),mat(sk),h,(x*.058,.161,.194),(0,0,-x*.25)) for x in (-1,1)]; [setattr(o,'hide_render',True) for o in P['lids']]
    P['mouth']=noshade(box((.066,.010,.05),mat('#4a201c'),h,(0,.1555,.072))); P['mouth'].hide_render=True; return b,h,P
def shut(P,until): [on(o,lambda t,o=o:setattr(o,'hide_render',t>=until)) for o in P['lids']]
def strap(b,v=0,w=.06,both=True):   # shoulder belts on a portrait
    S=mat('#26282a'); return [[box((w,.025,.44),S,b,(sx*.15,.283,-.16+v),(.06,0,sx*.10)),box((w,.26,.025),S,b,(sx*.165,.13,.115+v),(-.28,0,0))] for sx in (1,-1)]
def shell(**k): s,J=cab(HULL,**k); lamp((.55,-.95,1.45),'#ffdca4',2.5,2.8,beam=.25,shadow=False); motes(46,((-1,1),(-2,1.4),(.1,1.8)),4,(.002,.005),(-.10,.01,.07)); return s,J
def seated(w=0,z=.05):
    J=(cole if w==0 else doohen)((-.70,-.35,0) if w==0 else (.70,-.35,0),-pi/2 if w==0 else pi/2); seat(J,z,.06,1.45); belts(J); return J
# ================================================================ the shots
def doorshot(t0,speed=1,who=True,look=INSIDE):   # from inside: the right-hand door swings shut at t0
    s,J=cab(look); lamp((.35,.7,1.05),'#ffe0b0',4.2,4.4,beam=.2,shadow=False); box((60,60,.1),mat('#cdb384'),None,(0,-32,-1.0)); [box((3,2,2.2),mat('#b39c74'),None,(x,-16,.1)) for x in range(-12,13,3)]; J['d'][0].rotation_euler=(0,0,0); d=J['d'][1]
    a=lambda t:1.45*(1-ease(max(0,(t-t0+.95*speed)/(.95*speed))**1.5)); on(d,lambda t:setattr(d,'rotation_euler',(0,0,-a(t)))); motes(30,((-1,1),(-2,1),(.2,1.8)),3); return s,J,d,a
def s01():   # the door, his arm, the last daylight
    s,J,d,a=doorshot(1.30); C=cole((.24,-1.62,0),pi,True)
    def f(t):
        k=ease((t-1.45)/.6); C['root'].rotation_euler=(0,0,pi+1.15*k); pose(C,body=(-.18-.10*k,0,0),head=(.10,0,.10),legL=.16+.5*k,legR=.10+.7*k,shinL=-.2-.6*k,shinR=-.2-.8*k); C['root'].location=(.24-.06*k,-1.62+.25*k,-.03-.16*k); w=V((-.75+.64*math.cos(a(t)),-2.18-.64*math.sin(a(t)),.80)); bpy.context.view_layer.update(); h=C['body'].matrix_world.inverted()@w
        if h.length>.95: h=h*(.95/h.length)
        reach(C,'R',h.lerp(V((.25,.18,.05)),k),(1,-.3,-.6)); reach(C,'L',(-.28,.16,.05),(-1,-.4,-.5))
    join(C,f); return lambda t:aim(s.camera,V((-.22+.05*t,1.30-.16*t,1.42))+shake(t,.05*math.exp(-max(0,t-1.3)*8)*(t>1.3),16),V((.12,-1.9,1.02)),27,0)
def struggle(J,amp=1):   # one hand at the collar of the armor, the other looking for something to hold
    def f(t): pose(J,head=(.20+.06*math.sin(t*5),0,.25*math.sin(t*2.7)),body=(.05,0,.05*math.sin(t*4)),legL=1.45+.10*math.sin(t*6)*amp,legR=1.62-.10*math.sin(t*6+1)*amp,shinL=-1.05,shinR=-1.25); reach(J,'R',(.07+.02*math.sin(t*9),.22,.50),(1,.1,-.4)); reach(J,'L',(-.36-.05*math.sin(t*3.1),.24+.08*math.sin(t*4),.52),(-1,-.2,.2))
    join(J,f)
def s02():   # the wrong way up
    s,_=shell(); J=seated(); struggle(J); return lambda t:look_at(s.camera,V((.20-.10*t,-2.15+.16*t,1.10)),V((-.66,-.35,1.02)),slerp(UP,(.86,.0,-.5),t/1.6),27)
def s02b():
    s,_=shell(); b,h,P=face(vest=.17); strap(b,.10); on(h,lambda t:setattr(h,'rotation_euler',(.16+.05*math.sin(t*7),0,.16*math.sin(t*3.3)))); m=P['mouth']; m.hide_render=False; on(m,lambda t:setattr(m,'scale',(1,1,.5+.4*abs(math.sin(t*4.4)))))
    return lambda t:look_at(s.camera,V((.24-.05*t,-.78,1.10)),V((-.66,-.35,1.10)),UP,31)
def gap(f):   # darkness, and the thin line of light round a door. f(t) = how much is left of it
    s=reset(DARK); box((6,.1,5),mat('#4a5068'),None,(0,0,1.2)); box((1.5,.10,2.0),mat('#565d78'),None,(0,-.10,1.15)); box((.08,.12,.5),mat('#2c3146'),None,(.0,-.20,1.05)); L=[((-.75,-.17,1.15),(.007,0,0),(0,0,1.0)),((.75,-.17,1.15),(.007,0,0),(0,0,1.0)),((0,-.17,2.15),(.75,0,0),(0,0,.007)),((0,-.17,.15),(.75,0,0),(0,0,.010)),((0,-.17,1.15),(.004,0,0),(0,0,1.0))]; M=[]
    for i,q in enumerate(L):
        o=noshade(quads([((0,0,0),q[1],q[2])],mat('#ffe2a8',1.5,1,False))); o.location=q[0]; on(o,lambda t,o=o,i=i:setattr(o,'scale',(max(.34,f(t)) if i in(0,1,4) else 1,1,max(.34,f(t)) if i in(2,3) else 1))); M.append(o)
    lamp((0,-.9,1.2),'#ffd898',2.2,4,on=f,beam=0,shadow=False); return s
def s03():
    s=gap(lambda t:1-.90*ease((t-.15)/1.5)); return lambda t:aim(s.camera,V((.0,-3.2-.55*t,1.25)),V((0,0,1.02)),30,.02*t)
def yard(look=PLAIN,truck=True):
    s=reset({**look,'fogd':300}); land(lambda x,y:.06*noise.noise(V((x*.4,y*.4,2))),[-120,-60,-30]+list(range(-16,17,2))+[30,60,120],[-20,-10]+list(range(-4,40,2))+[60,120,220],('#cdb384','#bfa373','#d9c296'),4); [lib('pixler').hesco(x,21,6) for x in (-14,-3.2,7)]; litter('stones',260,(-12,12),(2,20),None,3,None,1,('#b8a27a','#a08a66','#cbb68e'))
    if truck: C=cougar(gunner=False); C['root'].location=(2.7,10.5,0); C['root'].rotation_euler=(0,0,2.55)
    box((4.6,6,2.5),mat('#a8a48a'),None,(-5.4,14,1.25)); ridge(900,70,'#b09a86',5,3000,260,0,-10); return s
def s04():   # Cole
    s=yard({**PLAIN,'sun':(.50,-.62,.50)}); b,h,P=face('cole',(.02,2.05,.72),pi,1.0,0,True,True); on(h,lambda t:setattr(h,'rotation_euler',(.02*math.sin(t*1.5),0,.50-.50*ease((t-.35)/.9)))); on(b,lambda t:setattr(b,'location',(.02,2.05,.72+.005*math.sin(t*2)))); motes(24,((-1.5,1.5),(.8,3),(.6,2.2)),3,(.002,.006)); return lambda t:aim(s.camera,V((.34-.10*t,.18+.05*t,1.28)),V((.03,2.05,1.10)),35,.01)
def s05():   # from high up: one road, four trucks
    s=highway({**PLAIN,'ao':2},5,yr=(-120,420),stones=300); convoy(11,20,gap=19); [on(o,lambda t:None) for o in ()]; k=lambda t:ease(t/3.3); return lambda t:aim(s.camera,V((-27+7*k(t),-62+9.5*t,36-14*k(t))),V((1.5,-10.5+11*t,1.0+1*k(t))),35,.02-.02*k(t))
def s06():   # they pass: one, two
    s=highway({**PLAIN,'sun':(-.55,-.50,.50)},6,stones=1300); convoy(12,17,gap=15.5); return lambda t:aim(s.camera,V((-4.9,3.2,1.05))+shake(t,.05,9),V((1.5,13.5-3.4*ease(t/1.6),1.55)),27,.01)
def s06b():   # the third
    s=highway({**PLAIN,'sun':(-.60,-.30,.52)},6,stones=1300); convoy(12,31,gap=15.5); return lambda t:aim(s.camera,V((-4.3+.2*t,5.6+12*t-.9*t,1.9))+shake(t,.04,7),V((1.7,.3+12*t,1.62)),29,-.01)
def s08():   # at the edge of the asphalt, where the shoulder has been dug
    s=highway({**HAZE,'fogd':170,'sun':(-.52,.52,.44)},7,stones=1600); R=convoy(9,10.5,gap=15.5,dusty=True); ico(.9,mat('#b39a6c'),None,(3.9,1.35,-.42),2,.10,(1.5,1.3,.62),5); [ico(.11,mat('#a08a66'),None,(3.9+.9*math.cos(a),1.35+.8*math.sin(a),.03),1,.3,(1.2,1,.7),i) for i,a in enumerate((.2,1.3,2.6,3.7,4.9))]
    return lambda t:aim(s.camera,V((4.9,4.3-.35*t,.55))+shake(t,.018*(1+t),12),V((2.3,-6+1.0*t,1.15)),27,-.02)
def chunks(n,loc,dur,t0,seed=3,sp=10,zf=-.3):
    rd=random.Random(seed); B=[]
    for i in range(n): h=(rd.uniform(.12,.42),rd.uniform(.12,.36),.07); o=box([2*q for q in h],mat(('#8f8a86','#6b6663','#a08a68')[i%3]),None,(loc[0]+rd.uniform(-1.4,1.4),loc[1]+rd.uniform(-1.4,1.4),-1.2-.25*(i%4))); B.append(rigid(o,h,(rd.uniform(-4,4),rd.uniform(-5,5),rd.uniform(6,15)),[rd.uniform(-9,9) for _ in range(3)],hold=t0+.01)); o.location.z=.15+.2*(i%5)
    for b in B: o=b['o']; on(o,lambda t,o=o:setattr(o,'hide_render',t<t0))
    simulate(B,dur,ground=zf,blasts=[dict(t=t0+.01,pos=(loc[0],loc[1],-.8),radius=5,speed=sp)])
def s08b():
    h=at('s08b',HIT1); s=highway({**HAZE,'fogd':210},8,crater=True,stones=500); [on(o,lambda t,o=o:setattr(o,'hide_render',t<h+.12)) for o in list(bpy.data.objects) if o.name.split('.')[0] in('box','rubble') and abs(o.location.x)<12]; G=quads([((0,0,.05),(3.64,0,0),(0,6.6,0))],mat('#8f8a86')); S=quads([((sx*5.8,0,.02),(2.2,0,0),(0,6.4,0)) for sx in (1,-1)],mat('#c2a878')); [on(o,lambda t,o=o:setattr(o,'hide_render',t>=h)) for o in (G,S)]
    P,J=flyer_(T['s08b'][0]); A=cougar(dist=lambda t:10*t); roll(A,lambda t:(1.7,18+10*t,0),10,1); D=cougar(dist=lambda t:10*min(t,h)+4*(1-math.exp(-max(0,t-h)*2)),gunner=False); roll(D,lambda t:(1.7,-16+10*min(t,h)+4*(1-math.exp(-max(0,t-h)*2)),0),10,3)
    b=(1.7,-1.0,0); [soft((b[0],b[1],.1+1.1*q),h+.03*q,16,1.5+.35*q,1.8+.9*q,seed=60+q,life=(1.2,2.6),size=(.3,1.0+.1*q),a=.34,cols=('#8f7450','#a88a5e','#7a6244','#c0a070')) for q in range(5)]; flare((b[0],b[1],.3),h-.02,4.2,(0,-.1,1),30,2,.12); soft((b[0],b[1],.2),h,34,7,5,seed=5,life=(1.5,3),size=(.5,1.7),a=.26,cols=('#b89a6c','#a88a5e','#cbb082','#94784f')); chunks(44,b,2.2,h)
    return lambda t:aim(s.camera,V((-19+1.2*t,-1.5+2.5*t,2.3))+shake(t,.55*math.exp(-max(0,t-h)*3.0)*(t>=h),14),V((1.5,1.5+3.2*ease((t-h)/1.3),2.0+2.4*ease((t-h)/.8))),30,.03*math.sin(t*9)*math.exp(-max(0,t-h)*3))
def s09():   # over, and over again
    s=highway({**HAZE,'fogd':230,'sun':(-.50,.30,.50)},8,crater=True,stones=600); P,J=flyer_(T['s09'][0]); l=at('s09',HIT2); dustbank(3,3,.06,(-4,6),(-3,6)); chunks(18,(3,1,0),1.9,.05,7,6); soft((6.6,8.4,-.9),l,46,6,2.2,seed=9,life=(1.2,2.4),size=(.25,.9),a=.24,cols=('#c9ab7a','#b89a6a','#dcc094','#a88a5c'))
    return lambda t:aim(s.camera,V((-5.2+.8*t,-.8+1.9*t,2.1))+shake(t,.42*math.exp(-max(0,t-l)*4)*(t>=l),15),V((4.4+2.0*ease(t/l),5.2+3.0*ease(t/l),3.7-3.1*ease(t/l))),29,.05*ease(t/l))
def s10():   # nose to the rear
    s=highway({**HAZE,'fogd':150,'sun':(-.58,-.30,.55)},8,crater=True); P,J=wreck(); dustbank(5,6,.09); A=cougar(); A['root'].location=(1.7,40,0); B=cougar(); B['root'].location=(1.7,56,0); k=lambda t:ease(t/2.4); soft((7,8,0),-1,14,2,3,seed=4,life=(2.5,4),size=(.3,.9),a=.16,cols=('#8d8478','#a0968a'))
    return lambda t:aim(s.camera,V((-2.6+1.1*k(t),-1.2+1.2*k(t),1.8+4.6*k(t))),V((6.4-.5*k(t),9+2.2*k(t),.2)),26,.0)
def rpg(a,b,t0,d,seed=1):   # a rocket and its thread of smoke
    o=empty('rpg'); K=mat('#3c4034'); tube((0,-.45,0),(0,.35,0),.045,.045,K,o,6); tube((0,.35,0),(0,.62,0),.085,.02,K,o,6); noshade(tube((0,-.45,0),(0,-1.1,0),.05,.005,mat('#ffd27a',1.3),o,5)); a,b=V(a),V(b); o.rotation_mode='QUATERNION'; o.rotation_quaternion=(b-a).to_track_quat('Y','Z'); on(o,lambda t:(setattr(o,'location',a.lerp(b,(t-t0)/d)),[setattr(c,'hide_render',not(t0<=t<t0+d)) for c in o.children])); [on(c,lambda t:None) for c in o.children]
    for i in range(13): u=i/13; soft(tuple(a.lerp(b,u)),t0+d*u,2,.25,.25,seed=seed*40+i,life=(.9,1.5),size=(.12,.26),a=.30,cols=('#e8e0d4','#d8cec0'))
def s11():   # the last truck in line
    s=highway({**HAZE,'fogd':150,'sun':(-.50,.50,.46)},9,crater=True,stones=500); D=cougar(gunner=False); D['root'].location=(1.7,-13,0); H=((1.0,-11.3,1.5),(.75,-14,1.9),(1.2,-12.6,1.2)); S=((-46,-2,1.5),(-44,6,3.4),(-40,16,1.0))
    for i,(a,b,t0) in enumerate(zip(S,H,(.0,.38,.72))): rpg(a,b,t0-.10,.30,i+1); flare(b,t0+.20,1.9,(-1,0,.4),18,i+3,.09); soft(b,t0+.20,16,2.2,1.6,seed=i+20,life=(.8,1.6),size=(.2,.8),a=.34,cols=('#4a4240','#5c524c','#8d7f70','#3a3434'))
    burning((1.7,-13,1.5),3,16,1.6,t0=.30); return lambda t:aim(s.camera,V((-12.5+.8*t,-20.5+.8*t,1.5))+shake(t,.14*sum(math.exp(-(t-h)*7) for h in (.2,.58,.92) if t>=h),16),V((1.2,-12.8,2.3)),29,.01)
def s11b():   # the road is cut
    s=highway({**HAZE,'fogd':330,'ao':2},8,crater=True,stones=500); P,J=wreck(); [setattr(cougar(gunner=i>0,burnt=i==0)['root'],'location',(1.7,y,0)) for i,y in enumerate((-13,40,57))]; burning((1.7,-13,1.5),5,18,1.7); dustbank(8,4,.07); k=lambda t:ease(t/1.6); return lambda t:aim(s.camera,V((-15+2*t,-30+3*t,19+1.5*t)),V((4.6,1+2*t,0)),27,-.03)
def s12():   # he thinks he is sitting up
    s,_=shell(); b,h,P=face(vest=.15); strap(b,.10); w=at('s12',28.95); shut(P,w); on(h,lambda t:setattr(h,'rotation_euler',(-.20+.32*ease((t-w+.1)/.35),0,-.22+.30*ease((t-w-.2)/.5)))); k=lambda t:ease((t-w-.10)/1.05)
    return lambda t:look_at(s.camera,V((.30-.06*t,-.62,1.12)),V((-.66,-.35,1.10)),Matrix.Rotation(math.radians(140)*k(t),3,'X' if 0 else V((1,-.25,0)).normalized())@V((0,0,1)),32)
def s13():   # boots first, then all the way down to his face
    s,_=shell(); J=seated(); struggle(J,.6); k=lambda t:ease((t-.35)/1.15); return lambda t:look_at(s.camera,V((.05,-1.75+.05*t,.55)).lerp(V((-.42,-1.55,1.28)),k(t)),V((-.16,-.35,.22)).lerp(V((-.78,-.35,1.21)),k(t)),UP,30)
def s13b():   # the armor and the hand that pulls at it
    s,_=shell(); b,h,P=face(vest=.20); strap(b,.13); on(h,lambda t:setattr(h,'rotation_euler',(.26+.04*math.sin(t*8),0,.10*math.sin(t*4)))); H=lib('leavey'); e,fs=H.hand(b,(.10,.40,.02),(.25,0,.10),'#dca57e',ACU,1.25); H.grip(fs,.55); m=P['mouth']; m.hide_render=False; on(m,lambda t:setattr(m,'scale',(1,1,.35+.3*abs(math.sin(t*5))))); on(e,lambda t:(setattr(e,'location',(.06,.37+.02*math.sin(t*7),.20-.035*abs(math.sin(t*3.6)))),setattr(e,'rotation_euler',(1.15,.1,.35))))
    return lambda t:look_at(s.camera,V((-.02,-.86+.04*t,1.09)),V((-.70,-.35,1.05)),UP,25)
def s14():   # up front, in the ring: two legs
    s,_=shell(); G=gi(5,(0,.80,.55),0,None); G['body'].location.z=.95; pose(G,legL=(.12,1.18,0),legR=(-.10,1.50,0),shinL=(-.35,0,0),shinR=(-.25,.35,0)); noshade(box((.02,.02,.02),mat('#57482f'),None,(0,2,1)))
    return lambda t:look_at(s.camera,V((-.50+.03*t,-1.20+.22*t,1.10)),V((-.42,.80,1.20)),slerp(UP,(.70,0,-.72),t/2),27)
def s15():   # the buckle
    s,_=shell(); b,h,P=face(vest=.02); strap(b,0); B=mat('#26282a'); box((.62,.03,.075),B,b,(0,.292,-.44)); q=box((.13,.05,.12),mat('#8d8f92'),b,(0,.318,-.42)); box((.07,.02,.055),mat('#b3402e'),b,(0,.348,-.42)); H=lib('leavey'); e,fs=H.hand(b,(.02,.47,-.36),(0,0,0),'#dca57e',ACU,1.15); H.grip(fs,.30)
    on(e,lambda t:(setattr(e,'location',(.10+.01*math.sin(t*20),.53-.045*max(0,math.sin(t*13)),-.28)),setattr(e,'rotation_euler',(-2.2,0,2.75)))); return lambda t:look_at(s.camera,V((.22,-.66+.05*t,.60))+shake(t,.012,14),V((-.46,-.36,.44)),UP,34)
def s15b():   # he calls out
    s,_=shell(); b,h,P=face(vest=.16); strap(b,.10); m=P['mouth']; m.hide_render=False; on(m,lambda t:setattr(m,'scale',(1+.1*math.sin(t*9),1,1.45-.9*(1-ease(t/.25))+.2*math.sin(t*15)))); on(h,lambda t:setattr(h,'rotation_euler',(.42*ease(t/.3)+.04*math.sin(t*13),0,.10*math.sin(t*3)))); return lambda t:look_at(s.camera,V((.26,-.70-.22*t,1.12))+shake(t,.012,16),V((-.66,-.35,1.10)),UP,30)
def s16():   # nobody near
    s=highway({**HAZE,'fogd':150,'sun':(-.45,.50,.50)},8,crater=True); P,J=wreck(); tracers(((-60,40,3),),lambda t:(9,4,1.5),10,1.9,5,3,'#ffcf7a',2.4,.035); [flare((x,y,-.2),t,.5,(0,0,1),8,i,.07) for i,(x,y,t) in enumerate(((3.4,5.2,.35),(4.9,11.0,.8),(3.9,7.1,1.15)))]; [soft((x,y,-.2),t,6,.5,.9,seed=i+50,life=(.6,1.1),size=(.08,.3),a=.35,cols=('#cfb285','#b89a6a')) for i,(x,y,t) in enumerate(((3.4,5.2,.35),(4.9,11.0,.8),(3.9,7.1,1.15)))]
    return lambda t:aim(s.camera,V((1.9+.35*t,15.6-.5*t,1.25)),V((6.6,8.8,.35)),30,.02)
def hang_(J,t,look=0):   # a man in his straps, face to the ground
    pose(J,head=(-.45+.30*look,0,.05*math.sin(t*2)),body=(-.10,0,.03*math.sin(t*1.3)),legL=1.15,legR=1.02,shinL=-.55,shinR=-.75); reach(J,'L',(-.22,.50+.02*math.sin(t*1.7),.62),(-1,-.1,-.3)); reach(J,'R',(.24,.52+.02*math.sin(t*1.9+1),.56),(1,-.1,-.3))
def s16b():   # the camera looks up
    s,_=shell(); C=seated(); struggle(C,.4); D=seated(1); join(D,lambda t:hang_(D,t)); k=lambda t:ease((t-.1)/1.1); return lambda t:look_at(s.camera,V((-.15,-2.05,1.02)).lerp(V((-.05,-2.15,1.0)),k(t)),V((-.58,-.35,.95)).lerp(V((.30,-.35,.98)),k(t)),UP,28)
def s17():   # he lifts his head
    s,_=shell(); D=seated(1); q=lambda t:ease((t-.35)/.7); join(D,lambda t:hang_(D,t,2.2*q(t))); return lambda t:look_at(s.camera,V((-.62+.05*t,-1.28+.05*t,1.30)),V((.36,-.35,1.02)),UP,29)
def s17b():   # Doohen
    s,_=shell(); b,h,P=face('doohen',(.70,-.35,.72),pi/2,.80,.05); strap(b,.03); on(h,lambda t:setattr(h,'rotation_euler',(-.05+.04*math.sin(t*2),0,.25-.30*ease(t/.9)))); return lambda t:look_at(s.camera,V((-.30+.06*t,-.55,1.16)),V((.62,-.35,1.11)),(.35,-.60,.72),34)
def s18():   # one hand on the rail, one on the buckle
    s,_=shell(); D=seated(1); r=lambda t:ease(t/.55)
    def f(t): hang_(D,t,1.6); g=math.sin(t*12)*.015; reach(D,'L',V((-.22,.50,.62)).lerp(V((-.10,.24+g,.04)),r(t)),(-1,.2,-.4)); reach(D,'R',V((.24,.52,.56)).lerp(V((.24,-.02,.93)),ease((t-.15)/.6)),(1,.4,.1)); pose(D,head=(-.55,0,.1))
    join(D,f); return lambda t:look_at(s.camera,V((-.45,-1.72+.10*t,1.05)),V((.42,-.35,.92)),UP,30)
def s18b():   # he lets go, and comes down beside him
    s,_=shell(door=False); C=seated(); struggle(C,.3); D=doohen(); R=D['root']; R.rotation_mode='QUATERNION'; up=V(UP).normalized(); fw=V((0,1,0)); rt=fw.cross(up).normalized(); q1=Matrix((rt,fw,up)).transposed().to_quaternion(); q0=Qn((0,0,1),pi/2); p0=V((.70,-.35,-.48)); p1=V((-.72,-1.18,1.52))-up*.52; k=lambda t:ease((t-.12)/.95)
    def f(t):
        u=k(t); R.location=p0.lerp(p1,u)+V((.10,-.25,0))*math.sin(pi*u); R.rotation_quaternion=q0.slerp(q1,u); pose(D,head=(-.3+.1*u,0,0),body=-.10-.35*u,legL=1.3-.0*u,legR=1.2-.9*u,shinL=-.9-.6*u,shinR=-.8-.7*u); reach(D,'R',V((.24,.1,.93)).lerp(V((.20,.50,.45)),ease((t-.5)/.6)),(1,.1,-.4)); reach(D,'L',V((-.15,.3,.1)).lerp(V((-.16,.55,.35)),u),(-1,.1,-.4))
    join(D,f); return lambda t:look_at(s.camera,V((.10,-2.55,1.10)),V((-.02-.28*k(t),-.5,1.05)),UP,25)
def knife(par): e=empty('knife',par); box((.030,.13,.022),mat('#26282a'),e,(0,-.06,0)); obj('blade',[(0,0,-.014),(0,.10,-.012),(0,.125,.006),(0,0,.014),(.004,0,.0)],[(0,1,2,3),(0,1,4),(1,2,4)],mat('#cfd4d8'),None,e); return e
def s19():   # one strap. Then the world turns the right way up
    s,_=shell(); b,h,P=face(vest=.12); S=strap(b,.06); c=at('s19',CUT); H=lib('leavey'); a1,a2=S[1]; lower=box((.06,.025,.20),mat('#26282a'),b,(-.15,.290,-.20),(.06,0,-.10)); upper=box((.06,.025,.20),mat('#26282a'),b,(-.15,.290,.01),(.06,0,-.10)); bpy.data.objects.remove(a1)
    on(lower,lambda t:(setattr(lower,'location',(-.15-.05*ease((t-c)/.2),.290+.05*ease((t-c)/.2),-.20-.10*ease((t-c)/.25))),setattr(lower,'rotation_euler',(.06+.9*ease((t-c)/.25),0,-.10)))); on(upper,lambda t:(setattr(upper,'location',(-.15,.290+.07*ease((t-c)/.18),.01+.05*ease((t-c)/.18))),setattr(upper,'rotation_euler',(.06-1.1*ease((t-c)/.22),0,-.10))))
    e,fs=H.hand(b,(-.34,.44,-.10),(0,0,0),'#c98f68',ACU,1.15); H.grip(fs,.80); n=knife(e); n.location=(.02,.055,-.015); n.rotation_euler=(0,0,-.95); saw=lambda t:.035*math.sin(t*15)*(t<c)
    on(e,lambda t:(setattr(e,'location',(-.33+saw(t)-.55*ease((t-c-.05)/.5),.40+.10*ease((t-c)/.3),-.14)),setattr(e,'rotation_euler',(-.1,.3,-.95)))); on(h,lambda t:setattr(h,'rotation_euler',(.10+.10*ease((t-c)/.4),0,.45-.45*ease((t-c-.2)/.6)))); k=lambda t:ease((t-c-.12)/1.05)
    return lambda t:look_at(s.camera,V((.16-.02*t,-.56,.74)).lerp(V((.34,-.50,1.14)),k(t)),V((-.42,-.17,.66)).lerp(V((-.66,-.35,1.08)),k(t)),Matrix.Rotation(math.radians(140)*(1-k(t)),3,V((1,-.25,0)).normalized())@V((0,0,1)),32)
def s20():   # air
    s,_=cab({**HULL,'amb_up':'#b8b4b4','sunp':5.0}); lamp((.50,-.90,1.55),'#ffe2ae',5.0,3.2,beam=.3,shadow=False); motes(40,((-1,1),(-1.5,1),(.5,1.8)),6,(.002,.007),(-.02,.01,.02)); b,h,P=face(vest=-.02); m=P['mouth']; m.hide_render=False; br=lambda t:ease(t/.55)-ease((t-.85)/.6); on(m,lambda t:setattr(m,'scale',(1,1,.25+.55*br(t)))); on(b,lambda t:(setattr(b,'scale',(.80*(1+.012*br(t)),.80*(1+.03*br(t)),.80)),setattr(b,'location',(-.70,-.35,.72+.012*br(t))))); on(h,lambda t:setattr(h,'rotation_euler',(.22*br(t)-.05,0,.05))); [on(o,lambda t,o=o:setattr(o,'hide_render',not(.15<t<.62))) for o in P['lids']]
    return lambda t:look_at(s.camera,V((.34-.05*t,-.50,1.14)),V((-.66,-.35,1.08)),(0,0,1),32)
def silh(x,y,rot,i,arms=None): J=gi(i,(x,y,-.95),rot,arms); return J
def s21(k0=.35):   # the other side of the same door
    s,J=cab({**INSIDE,'sun':(.25,-.80,.42),'sunp':4.4,'amb_up':'#8f8c94','amb_dn':'#7c7674','beams':.9}); box((80,60,.1),mat('#cdb384'),None,(0,-32,-1.0)); ridge_=lib('fike'); M=[silh(.55,-4.0,.10,3),silh(-.70,-4.5,-.15,6)]
    for i,sx in enumerate((-1,1)): d=J['d'][i]; on(d,lambda t,d=d,sx=sx,i=i:setattr(d,'rotation_euler',(0,0,-sx*2.0*ease((t-k0-.16*(1-i))/.75)))); 
    for i,Q in enumerate(M): join(Q,lambda t,Q=Q,i=i:(pose(Q,body=-.38-.1*i,head=(.2,0,0),legL=.2,legR=-.15,shinL=-.15,shinR=-.1),reach(Q,'R',(.20,.56,.40+.12*ease((t-.9)/.6)),(.25,-.3,-1)),reach(Q,'L',(-.20,.50,.38),(-.25,-.3,-1)),setattr(Q['root'],'location',(Q['root'].location.x,(-4.0-.5*i)+.9*ease((t-.7)/1.2),-.95))))
    motes(50,((-1,1),(-2.2,1),(.2,1.8)),3,(.003,.009)); return lambda t:aim(s.camera,V((-.15,1.20-.30*t,1.28)),V((.0,-2.2,1.02)),27,.05-.05*ease(t/1.5))
def s22():   # out, one after another
    s=highway({**HAZE,'fogd':170,'sun':(.48,-.50,.50)},8,crater=True); P,J=wreck(1); n=QEND@V((0,-1,0)); o=PEND+n*3.2; gz=lambda p:prof(p.x,p.y)+hole(p.x,p.y); R=V((-n.y,n.x,0)).normalized(); f2=V((n.x,n.y,0)).normalized(); yaw=math.atan2(-f2.x,f2.y)
    def put(J,a,b,z=0): p=o+f2*a+R*b; J['root'].location=(p.x,p.y,gz(p)+z); return p
    C=cole(); put(C,1.25,-.45); C['root'].rotation_euler=(0,0,yaw)
    def crawl(t): a=math.sin(t*3.4); p=o+f2*(.95+.34*t)+R*-.45; C['root'].location=(p.x,p.y,gz(p)-.47); pose(C,body=-1.22,head=(.85,0,.1),legL=.25+.30*a,legR=.25-.30*a,shinL=-1.55,shinR=-1.55); reach(C,'L',(-.20,.42,.66+.10*a),(-1,0,-.2)); reach(C,'R',(.20,.42,.66-.10*a),(1,0,-.2))
    join(C,crawl); D=doohen(); put(D,2.1,1.75,-.44); D['root'].rotation_euler=(0,0,yaw+2.4); kneel(D,0,-.30); z=gz(o+f2*2.1+R*1.75); D['root'].location.z=z-.42; reach(D,'R',(.20,.50,.30)); reach(D,'L',(-.15,.42,.10)); tube((0,-.02,.055),(0,-.02,.10),.150,.150,mat('#efe8d8'),D['head'],10)
    G=gi(5,(0,0,0),0,None); p=put(G,2.9,.55); G['root'].rotation_euler=(0,0,yaw-.35); pose(G,body=.10,legL=1.45,legR=1.30,shinL=-.35,shinR=-.9); G['root'].location.z=gz(p)-.80; reach(G,'L',(-.34,-.10,-.02)); reach(G,'R',(.30,.20,.02))
    for i,(a,b,r,kn) in enumerate(((2.3,-1.45,pi-.3,1),(2.9,2.5,-2.2,0),(4.2,-3.1,-.6,0))):
        Q=gi(i+1,arms=None if kn else 'rifle'); p=put(Q,a,b); Q['root'].rotation_euler=(0,0,yaw+r)
        if kn: kneel(Q,gz(p),-.35); reach(Q,'R',(.10,.58,.22)); reach(Q,'L',(-.22,.52,.30))
    c0=o+f2*7.6+R*.4; return lambda t:aim(s.camera,V((c0.x,c0.y,.95+.25*t))+R*(-.25*t),V((o.x,o.y,-.25))+f2*1.0,30,0)
def medevac(par=None): return lib('leavey').blackhawk(par)
def s23():
    s=reset({**PLAIN,'sun':(-.60,-.35,.42),'sunc':'#ffe0b0','fogd':1500,'ao':0}); f=lambda x,y:46*noise.fractal(V((x*.0032,y*.0032,2)),1,2,4)-46; lib('nadal').ground(2600,f,('#c0a47c','#b0946c','#cdb48c','#a88a66'),90,4,(0,1000),.3); ridge(2300,260,'#9c93ac',3,5200,500,0,-60); [cloud(60,i,None,(-700+i*230,1500+(i%3)*160,170+(i%2)*40),mat('#fff2e0'),5,.35) for i in range(7)]
    for i,(x,y,z) in enumerate(((0,17,0),(15,40,1.0))): h=medevac(); on(h,lambda t,h=h,x=x,y=y,z=z,i=i:(setattr(h,'location',V((x-.6+1.2*t,y+5.5*t,z))+shake(t+i*3,.25,1.2)),setattr(h,'rotation_euler',(-.09,.04*math.sin(t*1.6+i),-.32))))
    return lambda t:aim(s.camera,V((-13+1.2*t,27+3.4*t,1.2+.5*t)),V((-.6+1.2*t,19.0+5.5*t,.3)),30,-.03+.02*t)
def s24():   # Bagram
    s=reset(WARD); box((9,9,.1),mat('#a8aca4'),None,(0,1,-.05)); box((9,.1,3.4),mat('#b9c6c2'),None,(0,3.0,1.7)); box((9,.06,1.0),mat('#93a8a6'),None,(0,2.95,.5)); P_=lib('pirga'); P_.bed((.15,1.55,0),pi/2,'#8fb0b8',None,'#c9ccc8'); box((.5,.45,.62),mat('#d8d6c8'),None,(-1.35,2.5,.31)); box((.42,.20,.32),mat('#4a5258'),None,(-1.35,2.5,.80)); tr=noshade(quads([((-1.50+.05*i,2.39,.82+(.07 if i==3 else -.04 if i==4 else 0)),(.027,0,0),(0,0,.006)) for i in range(7)],mat('#8affa0',1.3)))
    tube((.62,2.35,0),(.62,2.35,1.95),.018,.018,mat('#c9ccc8'),None,6); box((.36,.02,.02),mat('#c9ccc8'),None,(.62,2.35,1.95)); bag=empty('iv',None,(.48,2.33,1.93)); box((.15,.05,.26),mat('#dfeef2'),bag,(0,0,-.17)); tube((0,0,-.30),(-.02,0,-.55),.006,.006,mat('#dfeef2'),bag,4); on(bag,lambda t:setattr(bag,'rotation_euler',(0,.05*math.sin(t*2),0)))
    b,h,P=face('cole',(-.05,1.55,.80),0,1.0,plain=True); b.rotation_euler=Matrix(((0,0,-1),(-1,0,0),(0,1,0))).to_euler(); bl=loft([[(x,1.55+y*w,.70+z) for y,z in ((-.44,-.12),(-.42,.12),(-.24,.32),(.0,.37),(.24,.32),(.42,.12),(.44,-.12))] for x,w in ((-.18,1.0),(-.14,1.06),(0,1.06),(.45,1.0),(.95,.9),(1.12,.8))],mat('#8fb0b8'),None); on(bl,lambda t:setattr(bl,'scale',(1,1,1+.012*math.sin(t*2.4)))); [setattr(o,'hide_render',False) for o in P['lids']]; shut(P,.95); on(h,lambda t:setattr(h,'rotation_euler',(0,0,-.35-.75*ease((t-.9)/.7)))); box((.05,.02,.03),mat('#efe3cc'),h,(.085,.150,.285),(0,0,-.4))
    return lambda t:aim(s.camera,V((-.30+.06*t,-.62+.12*t,1.66)),V((-.40,1.62,.98)),34,.02)
def s24b(): s=gap(lambda t:.5*(1-.5*ease(t/1.3))); return lambda t:aim(s.camera,V((0,-4.4+.3*t,1.25)),V((0,0,1.02)),30,-.02)
def room_(look=HOME):
    s=reset(look); box((8,9,.1),mat('#a87c54@wood'),None,(0,2,-.05)); W=mat('#d8cdb8'); box((2.6,.1,3),W,None,(-2.7,5,1.5)); box((2.6,.1,3),W,None,(2.7,5,1.5)); box((3,.1,.9),W,None,(0,5,.45)); box((3,.1,.7),W,None,(0,5,2.65)); [box((.1,9,3),W,None,(sx*4,2,1.5)) for sx in (1,-1)]; F=mat('#efe8d8'); [box((.07,.12,1.5),F,None,(x,4.98,1.62)) for x in (-1.4,0,1.4)]; [box((2.9,.14,.07),F,None,(0,4.97,z)) for z in (.90,1.62,2.33)]; noshade(box((8.2,9.2,.1),mat('#e4dac6'),None,(0,2,3.05))); box((60,60,.1),mat('#a8a868'),None,(0,38,-.8)); ridge(600,90,'#93a0c0',4,1600,200,0,-10); [tree((x,16+abs(x),-.8),5,i+3,('#7f9a54','#8fa85e','#6f8a4a')) for i,x in enumerate((-7,-4.2,4.5,8))]; return s
def s25():   # a carrier on the floor; the little door opens; it is dark in there
    s=room_({**HOME,'sun':(.45,.75,.40)}); e=empty('carrier',None,(.0,2.2,0),(0,0,pi+.42)); A,B,K=mat('#cfc8ba'),mat('#4f7f8c'),mat('#1c1a1c'); box((.52,.72,.22),B,e,(0,0,.13)); box((.50,.70,.24),A,e,(0,0,.38),(0,0,0),.84); box((.36,.02,.34),K,e,(0,.362,.25)); tube((-.10,0,.53),(.10,0,.53),.018,.018,B,e,6); [tube((sx*.10,0,.49),(sx*.10,0,.53),.018,.018,B,e,5) for sx in (1,-1)]; quads([((sx*.262,y,.38),(0,.035,0),(0,0,.03)) for sx in (1,-1) for y in (-.18,-.06,.06,.18)],K,e)
    d=empty('gate',e,(-.18,.375,.08)); M=mat('#b8bcc0'); [tube((x,0,0),(x,0,.34),.006,.006,M,d,5) for x in (0,.06,.12,.18,.24,.30,.36)]; [tube((0,0,z),(.36,0,z),.006,.006,M,d,5) for z in (0,.11,.23,.34)]; on(d,lambda t:setattr(d,'rotation_euler',(0,0,2.0*ease((t-.45)/.9)))); box((1.9,1.5,.015),mat('#a8584a@cloth'),None,(0,2.0,.01))
    H=lib('leavey'); h,fs=H.hand(None,(-.05,1.3,.3),(0,0,0),'#dca57e','#4c6a8a',1.1); H.grip(fs,.45); on(h,lambda t:(lambda p:(setattr(h,'location',p),setattr(h,'rotation_euler',(-.15,.2,-.25-.6*ease((t-.45)/.9)))))(V((.34,1.66,.27)).lerp(V((.52,1.42,.26)),ease((t-.45)/.9)))); motes(26,((-1,1),(1,3),(.1,1.4)),3,(.002,.005)); return lambda t:aim(s.camera,V((-.42+.10*t,.35+.10*t,.78-.05*t)),V((.20,2.0,.28)),32,0)
def s25b():   # her tag
    s=room_({**HOME,'sun':(-.45,-.50,.55)}); H=lib('leavey'); box((3,.08,2),mat('#b8a890'),None,(0,2.0,1.2)); R=.15; c=empty('collar',None,(0,1.25,1.32),(1.25,0,0)); n=22; C=mat('#3f7f9a'); vs=[(r*math.cos(2*pi*i/n),r*math.sin(2*pi*i/n),z) for i in range(n) for r,z in ((R,-.016),(R,.016),(R+.007,.016),(R+.007,-.016))]; obj('band',vs,[(4*i+k,4*i+(k+1)%4,4*((i+1)%n)+(k+1)%4,4*((i+1)%n)+k) for i in range(n) for k in range(4)],C,None,c); box((.045,.014,.042),mat('#c8ccd0'),c,(.0,R+.004,0)) 
    g=empty('tagp',None,(0,1.225,1.168)); tube((0,0,.012),(0,0,-.018),.006,.006,mat('#c8ccd0'),g,6); t_=disc(g,(0,0,-.088),(0,-1,0),.070,mat('#e0b85a'),26); tube((0,.006,-.088),(0,.0005,-.088),.074,.074,mat('#b98f3a'),g,26); letters('Io',.098,mat('#4a3418'),g,(0,-.006,-.088)); on(g,lambda t:setattr(g,'rotation_euler',(0,.16*math.sin(t*5)*math.exp(-t*1.1),.9*math.cos(t*3.0)*math.exp(-t*1.5))))
    e,fs=H.hand(None,(.20,1.27,1.50),(0,0,0),'#dca57e','#4c6a8a',1.15); H.grip(fs,.85); e.rotation_euler=(-.25,.2,1.35); e.location=(.135,1.24,1.475); motes(20,((-.5,.5),(.7,1.8),(.8,1.7)),3,(.001,.003)); return lambda t:aim(s.camera,V((.03-.03*t,.34+.05*t,1.06)),V((.02,1.22,1.04)),40,0)
def s26():   # from behind the sofa. She is there; the back of the sofa hides her
    s=room_(); J=fig('#4c6a8a','#4a5060',SKN,HC,None,'#4c6a8a',loc=(.28,3.05,0),rot=0,h=1.78); lib('fike'); seat(J,.06,.10,1.45); S,S2=mat('#8a6f5a@cloth'),mat('#9a7e68@cloth'); box((2.3,.26,.50),S,None,(0,2.66,.62)); box((2.3,.95,.42),S2,None,(0,3.15,.24)); [box((.26,1.0,.66),S,None,(sx*1.2,3.12,.34)) for sx in (1,-1)]; box((.95,.05,.035),mat('#c46a4a'),None,(-.35,2.66,.885))
    join(J,lambda t:(pose(J,head=(-.38,0,.55+.05*math.sin(t*1.2)),body=(-.02,-.10,.10)),reach(J,'L',(-.50,.16+.10*math.sin(t*2.6),.06+.03*math.cos(t*2.6)),(-1,-.3,.1)),reach(J,'R',(.24,.34,-.02),(1,-.3,-.4)))); tube((1.75,3.6,0),(1.75,3.6,1.45),.02,.02,mat('#4a4038'),None,6); tube((1.75,3.6,1.38),(1.75,3.6,1.68),.20,.12,mat('#ffe2a8',1.05),None,10); motes(34,((-2,2),(2,4.8),(.5,2.2)),5,(.003,.007)); return lambda t:aim(s.camera,V((-.30+.06*t,.10+.18*t,1.62)),V((-.05,3.2,1.16)),31,0)
def s27():
    s,J,d,a=doorshot(.62,.6); return lambda t:aim(s.camera,V((-.12,1.0-.12*t,1.30))+shake(t,.05*math.exp(-max(0,t-.62)*8)*(t>.62),16),V((.05,-2.2,1.05)),27,0)
def s27b(): f=s21(-.10); s=bpy.context.scene; return lambda t:aim(s.camera,V((0,.7-.35*t,1.28)),V((0,-2.2,1.05)),27,0)
def s28():   # the two of them at the side of the road, waiting for the helicopters
    s=highway({**PLAIN,'sun':(.52,.50,.40),'sunc':'#ffe2b0','fogd':420,'fog':'#f0dcb6','beams':.2},8,crater=True,town=False); P,J=wreck(1); M=[]
    for w,(x,y) in enumerate(((-7.55,2.2),(-8.5,2.25))):
        Q=(cole if w==0 else doohen)((x,y,0),0); z=prof(x,y); pose(Q,body=-.20,legL=1.72,legR=1.55,shinL=-1.45,shinR=-1.20); Q['root'].location.z=z-.80; M.append(Q)
        if w==0: join(Q,lambda t,Q=Q:(pose(Q,head=(-.10,0,.05+.35*ease((t-1.0)/.9)),body=(-.20,0,.02*math.sin(t))),reach(Q,'R',(.22,.52,.28)),reach(Q,'L',(-.20,.50,.30))))
        else: join(Q,lambda t,Q=Q:(pose(Q,head=(-.04,0,-.05-.25*ease((t-1.5)/.9)),body=(-.16,0,0)),reach(Q,'R',(.20,.50,.28)),reach(Q,'L',(-.20,.50,.28)))); tube((0,-.02,.055),(0,-.02,.10),.150,.150,mat('#efe8d8'),Q['head'],10)
    for i,(x,y,z) in enumerate(((-26,150,26),(4,190,32))): h=medevac(); h.scale=(1.5,)*3; on(h,lambda t,h=h,x=x,y=y,z=z:(setattr(h,'location',(x+1.0*t,y-13*t,z-1.6*t)),setattr(h,'rotation_euler',(-.06,0,pi+.10))))
    return lambda t:aim(s.camera,V((-8.05+.05*t,-1.55-.62*t,.45+.22*t)),V((-8.0,14,1.35+.1*t)),30,0)
COUNT_SHOTS=()
LABELS=[(0,3.5,['TRUE STORY'],285),(7.5,10.3,['SPC. COLE STASNEY','BRAVO TROOP, 1-172 CAVALRY'],285),(10.6,13.5,['MAY 1, 2010','GHAZNI PROVINCE, AFGHANISTAN'],285),(42.8,44.4,['SGT. DOOHEN','TEAM LEADER'],285),(59.2,60.8,['BAGRAM AIRFIELD'],285),(62.5,64.3,['JUNE 2012'],285)]
SOURCE=(71.6,'SOURCE: NATIONAL PURPLE HEART HONOR MISSION')
HITS=[(HIT1,3),(HIT2,2)]
FLASHES=[(HIT1,.10)]
INSERTS=[(17.0,18.85,'number',dict(to=500,label='POUNDS'))]
