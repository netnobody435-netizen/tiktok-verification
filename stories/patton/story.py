"""Curtis Patton: a night walk without a sound, and the man they had to leave."""
import random
from lp import *
SLUG='patton'; FPS=30; END=75.0; PCT=67
VOICE='am_michael'; SPEED=1.19
SAY={'2026':'twenty twenty-six','1968':'nineteen sixty-eight','58':'Fifty-eight','75':'seventy-five','26':'twenty-six','4th':'fourth','Hue':'Hway'}
L=[
("s01","Two hundred Americans are sneaking through enemy lines.",0.3),
("s02","One sound could give them away.",0.35),
("s03","And they've had to leave Curtis behind.",0.55),
("s04","Curtis Patton. Drafted, and a staff sergeant at 26.",0.3),
("s05","February 1968, Vietnam. His battalion is trying to reach Hue.",0.3),
("s06","They attack across open ground. Their artillery hasn't arrived.",0.35),
("s07","They take a village. Then they're surrounded.",0.4),
("s08","February 4th. The rockets come around seven.",0.75),
("s09","That day, Curtis is killed.",1.0),
("s10","There's no room on the helicopters for the dead.",0.3),
("s11","So they bury them in the sand, to come back for later.",0.45),
("s12","But how do the others get out?",0.45),
("s13","After dark, they tie down everything that rattles.",0.35),
("s14","They slip through a gap, 75 meters wide.",0.4),
("s15","Then, a machine gun clicks. The scouts freeze.",0.95),
("s16","The gunners are only cleaning it.",0.4),
("s17","Lookouts even light the way. They think it's their own men.",0.4),
("s18","Behind them, the gear they left blows up.",1.05),
("s19","After dawn, they reach a hill. They're out.",0.45),
("s20","Later, Curtis is found, and buried in Virginia.",0.4),
("s21","But his Purple Heart disappears.",0.45),
("s22","58 years go by.",0.45),
("s23","Then someone cleans out an apartment in Dallas.",0.25),
("s24","And there it is. Still in its box.",0.5),
("s25","July 2026. It's handed to his sister.",0.55),
("s26","That night, they had to leave him behind.",0.4),
("s27","Now, the last piece of him is home.",1.3),
]

T={'s01':(0,1.75),'s01b':(1.75,3.05),'s02':(3.05,4.75),'s03':(4.75,7.0),'s04':(7.0,8.9),'s04b':(8.9,10.6),'s05':(10.6,13.2),'s05b':(13.2,15.85),'s06':(15.85,17.5),'s06b':(17.5,19.4),'s07':(19.4,20.6),'s07b':(20.6,21.8),
   's08':(21.8,23.6),'s08b':(23.6,25.05),'s09':(25.05,27.3),'s10':(27.3,29.95),'s11':(29.95,31.6),'s11b':(31.6,33.1),'s12':(33.1,34.9),'s13':(34.9,36.5),'s13b':(36.5,37.85),'s14':(37.85,40.8),'s15':(40.8,42.3),'s15b':(42.3,44.2),
   's16':(44.2,46.1),'s17':(46.1,47.7),'s17b':(47.7,49.35),'s18':(49.35,50.6),'s18b':(50.6,52.35),'s19':(52.35,54.8),'s20':(54.8,56.2),'s20b':(56.2,57.85),'s21':(57.85,60.0),'s22':(60.0,61.8),'s23':(61.8,64.45),'s24':(64.45,66.7),
   's25':(66.7,68.3),'s25b':(68.3,70.2),'s26':(70.2,72.25),'s27':(72.25,75.0)}
HIT1=24.5; HIT2=51.45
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
def moves(o,loc=None,rot=None): on(o,lambda t:(loc and setattr(o,'location',loc(t)),rot and setattr(o,'rotation_euler',rot(t))))
def at(n,x): return x-T[n][0]   # film time -> shot time
ALLJ=('root','head','armL','armR','foreL','foreR','legL','legR','shinL','shinR')
def join(J,fn): on(J['body'],fn); [on(J[k],lambda t:None) for k in ALLJ]
def gi(i,loc=(0,0,0),rot=0,**k): return lib('nadal').gi(loc,rot,i,**k)
def ports(J,*a): lib('nadal').ports(J,*a)
# ---------------------------------------------------------------- looks: grey days under low cloud; a blue night; one clean dawn; warm rooms at the end
GREY=dict(sun=(-.5,-.45,.70),sunc='#f2ead8',sunp=1.7,amb_up='#a9b7c4',amb_dn='#7c7a66',fog='#bcc6c4',fogd=120,sky_top='#8b9caa',sky_hor='#cdd5d0',sky_bot='#bcc6c4',ao=.8)
MORN=dict(sun=(-.6,.35,.42),sunc='#f3dcc0',sunp=1.9,amb_up='#a0aec0',amb_dn='#7a7268',fog='#c0bfb8',fogd=95,sky_top='#8794a6',sky_hor='#d6d0c2',sky_bot='#c0bfb8',ao=.8)
NIGHT=dict(sun=(.45,.55,.62),sunc='#c6d3f6',sunp=2.0,amb_up='#6b7ba8',amb_dn='#464e70',fog='#41507a',fogd=62,sky_top='#1b2444',sky_hor='#566690',sky_bot='#41507a',ao=.8)
DUSK=dict(sun=(-.62,.45,.30),sunc='#ffc79a',sunp=2.1,amb_up='#8790b8',amb_dn='#7a6a72',fog='#a99aa8',fogd=130,sky_top='#5f6c9c',sky_hor='#e3b8a4',sky_bot='#a99aa8',ao=.4)
DAWN=dict(sun=(.40,.80,.20),sunc='#ffc88e',sunp=2.8,amb_up='#98a4d2',amb_dn='#8c7468',fog='#e8bd9c',fogd=420,sky_top='#5b7fbe',sky_hor='#ffd6a4',sky_bot='#e8bd9c',ao=.8)
VIRG=dict(sun=(-.45,-.50,.60),sunc='#fff0cc',sunp=2.8,amb_up='#a6c4ec',amb_dn='#90937a',fog='#e2ecdc',fogd=260,sky_top='#4f97dc',sky_hor='#f1f0d6',sky_bot='#cfdcc0',ao=.6)
SHELF=dict(sun=(-.45,-.55,.60),sunc='#ffd9a4',sunp=2.0,amb_up='#8d88a6',amb_dn='#6f5c58',fog='#4a4048',fogd=0,sky_top='#4a4048',sky_hor='#4a4048',sky_bot='#3a3038',ao=.3)
APT=dict(sun=(.55,.50,.62),sunc='#fff0cf',sunp=2.7,amb_up='#c2cbe2',amb_dn='#a8957f',fog='#c9c4b8',fogd=0,sky_top='#bcd8ee',sky_hor='#eef2e8',sky_bot='#c9c4b8',ao=.3)
LAKE=dict(sun=(.35,.80,.42),sunc='#ffeec4',sunp=2.8,amb_up='#a9c2e6',amb_dn='#8a8a74',fog='#dfe9ea',fogd=700,sky_top='#4f97dc',sky_hor='#f3f1da',sky_bot='#cfe0e2',ao=.6)
HOMEL=dict(sun=(.42,.62,.50),sunc='#ffdfae',sunp=3.0,amb_up='#a99fb8',amb_dn='#8c725e',fog='#e8d2b0',fogd=0,sky_top='#8fc0e6',sky_hor='#fbeccb',sky_bot='#cfb894',ao=.3)
RICE=('#6f8f4a','#7d9b52','#627f42'); RICEN=('#5a7a5e','#65866a','#4e6c54')
# ---------------------------------------------------------------- the country north-west of Hue: wet fields, low banks, villages like islands of trees
def paddy(look,rows=(26,46,70,100),cols=(-34,-12,12,34),rice=1500,seed=1,skip=None,night=False,x=(-26,26),y=(-4,66),h=.42):
    s=reset(look); W=mat('#8fa3a6' if not night else '#5b6b90'); quads([((0,300,-.05),(700,0,0),(0,420,0))],W); C=mat('#8d7f58'),mat('#7f8a4e')
    for yy in rows: loft([[(-300,yy-.9,-.1),(300,yy-.9,-.1),(300,yy+.9,-.1),(-300,yy+.9,-.1)],[(-300,yy-.5,.32),(300,yy-.5,.32),(300,yy+.5,.32),(-300,yy+.5,.32)]],C[1],None)
    for xx in cols: loft([[(xx-.9,-20,-.1),(xx+.9,-20,-.1),(xx+.9,240,-.1),(xx-.9,240,-.1)],[(xx-.45,-20,.30),(xx+.45,-20,.30),(xx+.45,240,.30),(xx-.45,240,.30)]],C[0],None)
    N=lib('nadal'); rd=random.Random(seed); N.blades(N.scatter(rice,x[0],x[1],y[0],y[1],seed,lambda a,b:rd.random()<(max(0,b)/y[1])**.6*.6 or (skip and skip(a,b))),RICEN if night else RICE,h,.055,seed,z=lambda a,b:-.05,per=5,lean=.5); return s
def isle(y,x0,x1,n,seed=1,h=(6,10),depth=9,night=False,houses=0):
    rd=random.Random(seed); G=('#33503f','#3c5c48','#2c4638') if night else JG
    jungle([(x0+(x1-x0)*(i+.5)/n+rd.uniform(-1,1),y+rd.uniform(0,depth),0,rd.uniform(*h)) for i in range(n)],seed,G,'#5c4d40',1); B=Batch()
    for i in range(n): a=x0+(x1-x0)*rd.random(); B.blob((a,y-.6+rd.uniform(0,1.5),.4),rd.uniform(.9,1.9),rd.choice(G),rd,.7)
    B.done(name='hedge')
    for i in range(houses): thatch((x0+(x1-x0)*(i+.5)/houses,y+1.5,0),rd.uniform(-.3,.3))
def thatch(loc,rot=0,k=1):
    e=empty('hut',None,loc,(0,0,rot)); e.scale=(k,)*3; box((6,4.2,2.2),mat('#a98f6a'),e,(0,0,1.1)); loft([[(-3.6,-2.9,2.0),(3.6,-2.9,2.0),(3.6,2.9,2.0),(-3.6,2.9,2.0)],[(-2.7,-.1,4.1),(2.7,-.1,4.1),(2.7,.1,4.1),(-2.7,.1,4.1)]],mat('#8d7450'),None,e); quads([((0,-2.12,.95),(.5,0,0),(0,0,.95))],mat('#3f352c'),e); [tube((x,-2.7,0),(x,-2.7,2.1),.06,.06,mat('#6b563f'),e,5) for x in (-3.2,-1.1,1.1,3.2)]; return e
def grave(x,y,r=1.6,seed=0,night=False):   # old family graves: a low round mound inside a horseshoe wall
    A,B=mat('#8a8f86' if not night else '#77829a'),mat('#7f8a52' if not night else '#4f6a5a'); ico(r*.62,B,None,(x,y,-.05),1,.06,(1,1,.62),seed); n=11
    for i in range(n):
        a,b=[-pi/2+.55+(2*pi-1.1)*j/n for j in (i,i+1)]; c=(a+b)/2; box((2*r*math.sin((b-a)/2)+.08,.24,.62),A,None,(x+r*math.cos(c),y+r*math.sin(c),.28),(0,0,c+pi/2))
def low_cloud(n=9,seed=2,z=(46,64),y=(60,420),col='#cfd6d6'):
    rd=random.Random(seed); [cloud(rd.uniform(38,60),seed*9+i,None,(-220+i*440/n,rd.uniform(*y),rd.uniform(*z)),mat(col),5,.12) for i in range(n)]
def wade(x,y,t0=0,n=3,k=1,col='#c4d2ea'):   # rings on the water
    for j in range(n):
        q=quads([((math.cos(a),math.sin(a),0),(-math.sin(a)*.20,math.cos(a)*.20,0),(math.cos(a)*.035,math.sin(a)*.035,0)) for a in [2*pi*i/16 for i in range(16)]],mat(col)); q.visible_shadow=False
        def fn(t,q=q,j=j):
            u=(t-t0-j*.28)/1.5; ok=0<u<1; q.location=(x,y,-.035+.002*j if ok else -9); q.scale=((.10+.85*out(u))*k,)*2+(1,) if ok else (.001,)*3
        on(q,fn)
def sneak(J,path,ph=0,rate=.72,stride=.34,stop=None,lean=-.26):
    """careful walk, bent forward, rifle held close. path(t)->(x,y,z,yaw). stop = time he freezes"""
    def fn(t):
        u=min(t,stop) if stop is not None else t; a=2*pi*rate*u+ph; q,c=math.sin(a),math.cos(a); x,y,z,yaw=path(u); pose(J,body=(lean,0,.04*q),legL=stride*q+.16,legR=-stride*q+.16,shinL=-.28-.70*max(0,c),shinR=-.28-.70*max(0,-c),head=(.20,0,.22*math.sin(t*.8+ph) if stop is None or t<stop else .0))
        J['root'].location=(x,y,z-.06-.02*abs(q)); J['root'].rotation_euler=(0,0,yaw)
    ports(J,(.10,.26,.10),(-.15,.35,.80)); join(J,fn)
def file_(n,path,gap=1.7,seed=1,**k):   # path(d)->(x,y,z,yaw), d = distance along the way
    o=[]
    for i in range(n): J=gi(i+seed,radio=i==3); sneak(J,lambda t,i=i:path(k.get('v',.75)*t-i*gap+.25*math.sin(i*2.1)),i*1.9); o.append(J)
    return o
def torch(pos,aimf,L=26,r=2.4,a=.13,lampr=.16,col='#ffe9b0',man=True):
    """an enemy lookout's lamp: a point, a beam, and at most a dark shape behind it"""
    e=empty('torch'); f=ico(lampr,mat('#fff3cc',1.5,1,False),e,(0,0,0),1); g=ico(lampr*3.2,mat(col,1.0,.22,False),e,(0,0,0),2); n=12; b=[obj('beam',[(0,.1,0)]+[(r*.42*q*math.cos(2*pi*i/n),L*q,r*.42*q*math.sin(2*pi*i/n)) for i in range(n)],[(0,1+i,1+(i+1)%n) for i in range(n)],mat(col,1.0,a*.55,False),None,e) for q in (1,.72,.45)]
    for o in (f,g,*b): o.visible_shadow=False
    e.rotation_mode='QUATERNION'
    def fn(t): p=V(pos(t)) if callable(pos) else V(pos); e.location=p; e.rotation_quaternion=(V(aimf(t))-p).to_track_quat('Y','Z')
    on(e,fn)
    if man and not callable(pos): shape((pos[0]+.18,pos[1]+.35,pos[2]-1.25))
    return e
def shape(loc,rot=pi,k=.95):   # a figure that stays a dark shape
    J=fig('#2a3350','#252d48','#3a4468','#20273f',loc=loc,rot=rot,h=1.62*k); loft([ring_z(.055,.235,.235,11),ring_z(.085,.20,.20,11),ring_z(.17,.03,.03,11)],mat('#2f3856'),None,J['head']); return J
def spot(aimf,r=1.5,col='#b9b48a'):   # where a beam lands
    d=disc(None,(0,0,0),(0,0,1),r,mat(col,.75,.45,False),18); d.visible_shadow=False; on(d,lambda t:setattr(d,'location',V(aimf(t)))); return d
SANDN=('#8589a0','#9094aa','#7b8096'); SANDD=('#d2bd94','#dac7a0','#c7b189')
def patch(look,night=True,helm=True,rice=True):
    """the place in the sand. The same frame three times"""
    s=reset(look); C=SANDN if night else SANDD; N=lib('nadal'); z=lambda x,y:.10*math.exp(-((x/1.5)**2+((y-3.6)/1.0)**2))+.05*noise.noise(V((x*.35,y*.35,2))); N.ground(60,z,C,64,2,(0,18),.2); quads([((0,140,-.12),(300,0,0),(0,90,0))],mat('#5b6b90' if night else '#9fb4b8'))
    rd=random.Random(5); N.blades([(sx*rd.uniform(1.7,7),rd.uniform(2.2,13)) for i in range(60) for sx in (-1,1)],RICEN if night else ('#a8a665','#b7b371','#97965a'),.5,.04,4,z=z,per=6)
    if helm: h=empty('h',None,(.05,3.55,HZ),(.10,.10,.5)); h.scale=(1.05,)*3; N.m1(h,-.02,1.05); loft([ring_z(-.055,.17,.195,12),ring_z(-.02,.15,.17,12)],mat('#3a3d2c'),None,h)
    return s
HZ=.165
PCAM=(V((-.34,.55,.82)),V((.16,5.2,.20)))
def pcam(s,t,push=.10): aim(s.camera,PCAM[0]+V((.02*t,push*t,0)),PCAM[1],32,0)
# ---------------------------------------------------------------- the walk out
def nightfield(seed=1,rice=1300,lamps=True,**k): return paddy({**NIGHT},rice=rice,seed=seed,night=True,**k)
def s01():   # they come straight at us
    s=nightfield(1,skip=lambda x,y:abs(x+.02*y)<.8,cols=(-26,26)); isle(52,-40,-7,12,2,night=True); isle(56,8,42,12,3,night=True)
    file_(9,lambda d:(.10*math.sin(d*.7)-.02*d+.1,5.6-d,-.02,pi-.10),1.75,1,v=.85); torch((-9,49,1.7),lambda t:V((-3+4.5*t,18,.6)),34,2.0); torch((13,53,1.7),lambda t:V((12-2*t,22,.8)),30,1.8,.10)
    [wade(.1*(-1)**i,5.2-i*.6,.1+.4*i,2,.6) for i in range(4)]
    return lambda t:aim(s.camera,V((-.55+.1*t,.6-.50*t,1.05)),V((.05,9,1.02)),31,.01)
def s01b():   # from beside: a chain of bent backs, lamps behind
    s=nightfield(2,skip=lambda x,y:3.2<y<5.4,cols=(-30,30)); isle(40,-34,34,22,4,night=True); file_(11,lambda d:(4.2+d*-1,4.4+.1*math.sin(d),-.02,pi/2),1.55,2,v=-.0+.9) if 0 else [sneak(J,lambda t,i=i:(-4.4+i*1.5+.85*t,4.5+.12*math.sin(i*2),-.02,-pi/2),i*1.7) for i,J in enumerate([gi(i+2,radio=i==4) for i in range(7)])]
    torch((-6.5,37,1.8),lambda t:V((-5+6*t,12,1)),30,1.9); torch((6.0,37.5,1.8),lambda t:V((2+3*t,14,1)),30,1.7,.10)
    return lambda t:aim(s.camera,V((-1.0+.5*t,-1.1,.95)),V((-.5+.8*t,6,1.02)),33,-.01)
def s02():   # a boot, slowly, into the water
    s=nightfield(3,700,skip=lambda x,y:(x-.1)**2+(y-2.2)**2<.8,cols=(-26,26),y=(-1,24)); isle(34,-24,24,14,3,night=True)
    J=gi(1); J['root'].rotation_euler=(0,0,pi*.80)
    def fn(t): k=ease((t-.15)/.95); J['root'].location=(.40-.10*k,3.05-.30*k,-.12); pose(J,body=-.3,legL=(.05-.25*k,0,0),shinL=(-.12-.15*k,0,0),legR=(1.0-.42*k,0,0),shinR=(-1.25+.75*k,0,0))
    ports(J); join(J,fn); wade(.12,2.15,.95,3,1.0); wade(.55,3.05,-.4,2,.8)
    K=gi(3); sneak(K,lambda t:(-.55,6.3-.5*t,-.06,pi),1)
    return lambda t:aim(s.camera,V((-.35+.06*t,.75,.46)),V((.24,3.0,.14)),37,.02)
def leaving(s,v=.8,y0=8.5,n=7):
    for i in range(n): J=gi(i+1); sneak(J,lambda t,i=i:(.9+.10*(y0+i*2.0)*.5-.5,y0+i*2.0+v*t,.0,-.05),i*1.6)
def s03():   # what stays
    s=patch(NIGHT); isle(44,-30,30,16,3,night=True); leaving(s); return lambda t:pcam(s,t)
# ---------------------------------------------------------------- who he was. His face is never shown: we have no picture to go by
def s04():
    s=paddy({**GREY,'ao':.4,'fogd':170},rows=(20,44,80),cols=(-20,24),rice=700,seed=4,y=(3,50)); isle(62,-46,46,20,2,houses=2); ridge(420,60,'#9fb0b0',3,1500,140,0,-6); low_cloud()
    b,h=bust(None,OD,None,'#2b2018',None,chev=0,skin='#a87a5a'); b.rotation_euler=(0,0,-.18); b.location=(.02,2.1,.72); W=mat('#6d6a48'); [box((.05,.014,.42),W,b,(sx*.16,-.205,-.06)) for sx in (-1,1)]; box((.36,.14,.24),W,b,(0,-.25,-.52)); lib('nadal').m1(h,.27,1.16); loft([ring_z(.06,.158,.172,12),ring_z(.20,.166,.182,12),ring_z(.30,.160,.176,12)],mat('#2b2018'),None,h,loc=(0,-.028,0)); loft([ring_z(.10,.20,.16),ring_z(.24,.13,.13)],mat(OD),None,b); lib('nadal').m16(b,False,(.33,.05,.02),(1.2,0,.2))
    loft([ring_z(.09,.27,.205,12),ring_z(.17,.25,.205,12),ring_z(.25,.17,.165,12),ring_z(.34,.125,.135,12)],mat('#7a7f58'),None,b)
    on(h,lambda t:setattr(h,'rotation_euler',(-.02,0,.10-.22*ease((t-.3)/1.0)))); on(b,lambda t:setattr(b,'location',(.02,2.1,.72+.006*math.sin(t*2))))
    return lambda t:aim(s.camera,V((-.55+.20*t,.02,1.24)),V((.03,2.3,1.02)),33,.0)
OD='#5a6440'
def s04b():   # at the head of his squad along a bank
    s=paddy(GREY,rows=(24,46,80),cols=(0,-24,26),rice=1100,seed=5,skip=lambda x,y:abs(x)<1); isle(70,-46,46,20,4,houses=3); ridge(420,60,'#9fb0b0',3,1500,140,0,-6); low_cloud(seed=3)
    for i in range(7): J=gi(i+1,radio=i==2); lp_march(J,lambda t,i=i:(.0+.12*math.sin(i*2),13.0-i*1.75+1.25*t,.30,0),i*1.4)
    return lambda t:aim(s.camera,V((-1.6+.2*t,-1.9+.9*t,2.35)),V((.75,18,-.9)),31,.0)
def lp_march(J,path,ph=0,rate=.95,stride=.42,head=None):
    march(J,path,rate,ph,stride,head=head); ports(J,(.10,.24,.10),(-.1,.35,.85))
def bird(path,i=0,**k): H=lib('nadal').huey(**{'text':False,**k}); lib('nadal').fly(H,path,lambda t:(-.08,.04*math.sin(t*1.7+i),0)); return H
def s05():   # under the cloud
    s=paddy(GREY,rows=(30,64,110,160),cols=(-46,-14,18,50),rice=300,seed=6,y=(10,80)); isle(120,-90,90,34,3,(8,13),16,houses=3); ridge(520,90,'#93a6a8',3,1800,160,0,-6); low_cloud(9,4,(40,52))
    for i,(x,y,z) in enumerate(((-1.5,30,9),(10,48,11),(-13,56,10),(3,78,12))): bird(lambda t,x=x,y=y,z=z:V((x,y+13*t,z-.8*t+.3*math.sin(t*2+x))),i,seats=((1.05,.5,1),(-1.05,.5,2)) if i<2 else (),gunner=i<2)
    return lambda t:aim(s.camera,V((-7+1.2*t,6+9*t,5.2+.8*t)),V((.5,48+12*t,7.0)),30,-.03)
def s05b():   # the road to Hue: a long file under a grey lid
    s=paddy(GREY,rows=(18,40,66,100,140),cols=(-3,-30,26,54),rice=900,seed=7,skip=lambda x,y:abs(x+3)<1); isle(130,-90,90,34,5,(8,13),16,houses=5); isle(60,16,44,10,6,houses=1); ridge(520,90,'#93a6a8',3,1800,160,0,-6); low_cloud(9,5,(40,56))
    for i in range(20): J=gi(i,radio=i==4); lp_march(J,lambda t,i=i:(-3+.15*math.sin(i*2),8+i*2.3+1.2*t,.30,0),i*1.3)
    return lambda t:aim(s.camera,V((2.8+.4*t,-2.0-.5*t,3.0+2.4*ease(t/2.6))),V((-1.6,30,1.0)),31,.0)
def runners(ps,v=3.7,rot=0,seed=1):
    for i,(x,y) in enumerate(ps): J=gi(i+seed,radio=i==3); ports(J); lib('nadal').legs(J,2.8,i*1.9,.8,-.30,lambda t,x=x,y=y:V((x,y+v*t,0)))
def s06():   # open ground, a few graves for cover
    s=paddy(GREY,rows=(60,),cols=(-60,60),rice=900,seed=8,h=.3,y=(2,56),skip=lambda x,y:abs(x)<3); terrain(90,30,.10,9,('#8f8c58','#9b9762','#838350'),(0,30,.0),2); isle(58,-46,46,24,7,houses=2); [grave(x,y,1.7,i) for i,(x,y) in enumerate(((-3.6,13),(3.3,18),(-1.2,27),(6.5,30),(-8,24)))]
    runners(((.3,5.2),(-1.5,7.0),(1.8,8.6),(-.5,11.2),(3.0,12.6),(-3.0,16.0))); N=lib('nadal'); N.flashes([(-16,56.6,1.5),(-7,56.8,1.3),(1,56.5,1.6),(9,56.8,1.2),(18,56.7,1.5)],3,size=.7); N.tracers([(-7,56,1.4),(1,56,1.6),(9,56,1.3)],(0,2,1.8),12,.30,.11,3,spread=5); [N.dirt((x,y,0),q,i) for i,(x,y,q) in enumerate(((1.2,7,.2),(-1.3,10,.6),(.8,12,1.0),(-2.0,9,1.3)))]
    return lambda t:aim(s.camera,V((.8-.2*t,.4+2.7*t,1.55))+shake(t,.09,7),V((-.1,24+2.6*t,1.25)),31,.02*math.sin(t*4))
def bags(x,y,r,n,a0=0,a1=2*pi,h=3,m=('#a8986e','#9a8a62')):
    for k in range(h):
        for i in range(n): a=a0+(a1-a0)*(i+.5*(k%2))/n; box((2*pi*r/n*(a1-a0)/(2*pi)*.96,.36,.19),mat(m[(i+k)%2]),None,(x+r*math.cos(a),y+r*math.sin(a),.10+.19*k),(0,0,a+pi/2),.9)
def s06b():   # a gun pit and no gun in it
    s=reset(GREY); terrain(300,44,.12,9,('#9c8a62','#a8966c','#8f7d58'),(0,60,-.05),3); bags(0,11,4.2,22,-pi/2+.35,1.5*pi-.35,4); isle(70,-50,50,20,3); low_cloud(8,6); ridge(420,60,'#9fb0b0',3,1500,140,0,-6)
    J=gi(2,(1.2,9.6,0),.5,rifle=False); pose(J,legL=.05,legR=-.04); reach(J,'R',(.10,.17,.80),(1,.2,-.3)); reach(J,'L',(-.30,.02,-.02),(-1,-.6,0)); on(J['head'],lambda t:setattr(J['head'],'rotation_euler',(.12,0,.5-.8*ease(t/1.6)))); [box((1.0,.4,.34),mat('#7f7a4c'),None,(-1.9+.1*i,12.2,.17+.35*i),(0,0,.06*i)) for i in range(2)]; disc(None,(0,11,.02),(0,0,1),1.5,mat('#86754f'),16)
    R=rain((0,8,2.5),(9,12,8),260,11,.10); return lambda t:aim(s.camera,V((-1.6+.25*t,1.0+.25*t,3.3)),V((.1,11.5,.75)),31,.0)
# ---------------------------------------------------------------- the village
def yard(look,seed=3,bag=True):
    s=reset(look); terrain(120,40,.14,8,('#a89468','#b4a075','#9a875d'),(0,30,-.05),seed); thatch((-4.4,16,0),.25); thatch((5.4,21,0),-.3); thatch((-1,31,0),.1); isle(38,-34,34,20,seed,(8,12)); jungle([(-8.5,12,0,8),(9.5,14,0,9),(-10,22,0,9),(11,26,0,10)],seed); [grave(8.6,9,1.4)]
    if bag: bags(0,8.2,2.3,12,pi+.2,2*pi-.2,3,('#b09a6c','#a28c60'))
    return s
def s07():
    s=yard(GREY); N=lib('nadal'); runners(((.9,3.5),(-1.7,5.0),(2.6,7.4),(-.3,10.5)),2.8,seed=2); N.tracers([(-20,37,1.5),(12,37,1.6)],(0,4,2.0),6,.3,.2,4,spread=3); return lambda t:aim(s.camera,V((-.6+.2*t,.0+1.6*t,1.6))+shake(t,.05,7),V((.4,20,1.5)),30,.01)
def s07b():   # an island, and guns on every side of it
    s=paddy({**GREY,'fogd':520},rows=(-60,-30,30,60),cols=(-60,-30,30,60),rice=10,seed=9,y=(20,60)); quads([((0,-150,-.06),(400,0,0),(0,200,0))],mat('#8fa3a6')); rd=random.Random(3); ico(17,mat('#a89468'),None,(0,0,-.1),3,.05,(1.12,.92,.02),4); Q=[(rd.gauss(0,1)*7,rd.gauss(0,1)*7) for i in range(46)]; jungle([(x,y,0,rd.uniform(4,7)) for x,y in Q if 5<math.hypot(x,y)<17],2,under=0); [thatch((x,y,0),r) for x,y,r in ((-2,1,.3),(3,-2,-.4),(1,4.5,1.2))]
    P=[(46*math.cos(a)*rd.uniform(.9,1.1),46*math.sin(a)*rd.uniform(.9,1.1)) for a in [2*pi*i/16 for i in range(16)]]; jungle([(x+rd.uniform(-5,5),y+rd.uniform(-5,5),0,rd.uniform(5,8)) for x,y in P for _ in range(3)],4,under=0); N=lib('nadal'); N.flashes([(x*.88,y*.88,3) for x,y in P],2,size=1.5); N.tracers([(x*.88,y*.88,3) for x,y in P[::2]],(0,0,3),14,.35,.07,2,spread=5,L=5,w=.12)
    return lambda t:aim(s.camera,V((-6+3*t,-58-3*t,78+4*t)),V((0,-5,0)),33,-.05+.05*t)
def rocketf(a,b,t0,d,k=1):   # a point of fire with a pale trail
    e=empty('rk'); f=ico(.20*k,mat('#fff0b8',1.4,1,False),e,(0,0,0),1); f.visible_shadow=False; P=[ico(.24*k,mat('#d9d6cf'),None,(0,0,-99),1,.15,seed=i) for i in range(34)]; a,b=V(a),V(b); pos=lambda u:a.lerp(b,u)+V((0,0,-9*u*u+9*u))
    def fn(t):
        u=(t-t0)/d; e.location=pos(u) if 0<=u<1 else (0,0,-99)
        for i,o in enumerate(P):
            w=u-.012*(i+1); ok=0<w<1 and u<1.4; o.location=pos(w) if ok else (0,0,-99); o.scale=(.45+.045*i,)*3
    on(e,fn); [on(o,lambda t:None) for o in P]
def s08():   # seven in the morning; they look up
    s=yard(MORN,4); 
    for i,(x,y,r_) in enumerate(((-.95,7.0,-.15),(.35,6.8,.1),(1.45,7.1,.3))): J=gi(i+1,(x,y,-.45),r_); pose(J,legL=.2,legR=-.1,body=-.12); lib('nadal').aimed(J,(.10,.34,.38),(.05,0,0)); on(J['head'],lambda t,J=J,i=i:setattr(J['head'],'rotation_euler',(.10+.42*ease((t-.45-.1*i)/.4),0,.1*math.sin(i*3))))
    rocketf((-26,120,34),(2,2,16),.35,1.55,2.0); rocketf((14,130,30),(-14,20,14),.65,1.6,2.0); rocketf((-4,130,38),(9,18,12),.95,1.6,1.8)
    return lambda t:aim(s.camera,V((-.35,2.9+.12*t,1.55-.1*t)),V((.15,13,1.9+1.1*ease((t-.3)/1.1))),31,.0)
def s08b():
    s=yard(MORN,4); H=at('s08b',HIT1); B=[]; rd=random.Random(4)
    for i in range(16): B.append(rigid(box((.62,.36,.24),mat(('#a8986e','#9a8a62')[i%2]),None,(1.6+.66*(i%4),13.2+.4*(i//8),.14+.26*((i//4)%4)),taper=.92),(.30,.17,.12)))
    simulate(B,1.5,0,[dict(t=H,pos=(2.6,14.2,-.2),radius=3.6,speed=9)]); rocketf((-6,70,40),(2.7,14.3,.4),.15,H-.15,1.8)
    for i,(x,y,r_) in enumerate(((-1.0,6.6,-.1),(-2.1,7.0,.1))): J=gi(i+1,(x,y,0),r_); K=ports(J); lib('nadal').kneel(J,-.45); j0=J['root'].location.z; on(J['body'],lambda t,J=J:setattr(J['body'],'rotation_euler',(-.45-.55*ease((t-H)/.18),0,0)))
    lib('pirga').blast((2.7,14.6,.1),H,.34); chunks_((2.7,14.4,.3),H,3,22,9,.16); puffs((2.7,14.4,.3),H+.08,26,4.4,1.8,('#c4b08a','#b09b76','#9d8a68'),5,(1.1,2),(.35,.9)); puffs((-9,24,.3),-.4,18,4,2.4,('#c4b08a','#b09b76'),7,(1.6,2.6),(.5,1.1))
    return lambda t:aim(s.camera,V((-.9,1.2,1.75))+shake(t,.02+(.45*math.exp(-3*(t-H)) if t>H else 0),13),V((.9,14,1.55)),30,.02)
def chunks_(*a,**k): lib('nadal').chunks(*a,**k)
def s09():   # near silence. A helmet at the edge of a hole
    s=reset({**MORN,'ao':.4,'fogd':34}); N=lib('nadal'); z=lambda x,y:-.55*math.exp(-(((x-.5)/.9)**2+((y-5.0)/.75)**2)**2)+.04*noise.noise(V((x,y,1))); N.ground(60,z,('#a89468','#b4a075','#9a875d'),110,3,(0,18),.25); thatch((-4.4,17,0),.25); isle(26,-20,20,12,3)
    h=empty('h',None,(-.42,3.85,.05),(.25,.12,.7)); h.scale=(1.0,)*3; N.m1(h,-.02,1.05); loft([ring_z(-.055,.17,.195,12),ring_z(-.02,.15,.17,12)],mat('#3a3d2c'),None,h); N.m16(None,False,(.42,3.85,.05),(0,pi/2,1.1)); N.blades([(-1.5,4.2),(1.5,3.6),(1.7,4.4),(-1.7,5.2),(-1.2,3.2)],('#a8a665','#b7b371'),.6,.04,4,per=7); column((5,30,.5),15,2.0,26,3,('#b5b2b0','#a5a3a4','#c0bcb6'),(.35,0),.07,fire=False); lib('leavey').dust(40,((-1.6,1.6),(2.6,6),(0,1.6)),3,(.004,.010),('#d8cbb0','#c4b494'),(.25,.05,-.02))
    return lambda t:aim(s.camera,V((-.10+.05*t,1.25+.09*t,.92)),V((.02,4.6,.10)),33,.0)
def s10():   # it is full; it goes
    s=yard({**GREY},5); H=lib('nadal').huey(text=False); lib('nadal').fly(H,lambda t:V((2.2+.6*t*t,17+1.2*t+2.0*t*t,.9+1.0*t+1.1*t*t)),lambda t:(-.05-.05*t,.03,-.9)); puffs((2.2,17,.1),-.6,26,8,.5,('#c9b78e','#b9a67c'),3,(1.6,2.8),(.25,.7),.25)
    for i,(x,y,r_) in enumerate(((-1.15,7.4,-.25),(.0,6.7,-.15),(1.5,8.2,.15))): J=gi(i+2,(x,y,0),r_); pose(J,legL=.04,legR=-.04); ports(J,(.10,.22,.02),(-.4,.35,.85)); on(J['head'],lambda t,J=J:setattr(J['head'],'rotation_euler',(.02+.32*ease(t/2.2),0,-.15)))
    return lambda t:aim(s.camera,V((-.8+.1*t,1.4,1.7)),V((.7+.2*t,16,2.2+1.2*ease(t/2.4))),30,.0)
def spade(par,loc=(0,0,0)): e=empty('spade',par,loc); tube((0,0,-.35),(0,0,.45),.018,.018,mat('#a98a5c'),e,6); box((.17,.02,.24),mat('#4f5440'),e,(0,0,-.46),taper=.9); return e
def s11():   # spades in the sand
    s=reset(DUSK); N=lib('nadal'); N.ground(80,lambda x,y:.06*noise.noise(V((x*.3,y*.3,2))),SANDD,60,2,(0,25),.25); isle(30,-26,26,16,3); thatch((8,24,0),-.3)
    ico(.8,mat(SANDD[2]),None,(1.55,8.2,-.05),1,.08,(1.3,.9,.55),2)
    for i,(x,y,r_) in enumerate(((-1.0,7.4,-.75),(1.05,6.6,.55))):
        J=gi(i*2+1,(x,y,0),r_,rifle=False); sp_=spade(J['body'])
        def fn(t,J=J,sp_=sp_,i=i): c=math.sin(t*4.0+i*2.2); pose(J,body=-.62-.14*c,legL=.35,shinL=-.35,legR=-.15,shinR=-.2,head=.1); sp_.location=(.02,.42,.02+.07*c); sp_.rotation_euler=(.55+.25*c,0,.1); reach(J,'R',(.05,.46,.30+.07*c),(1,-.4,-.4)); reach(J,'L',(-.02,.36,-.06+.07*c),(-1,-.4,-.4))
        join(J,fn); on(sp_,lambda t:None)
    K=gi(4,(2.9,11,0),2.6); pose(K,head=-.45); ports(K); return lambda t:aim(s.camera,V((-.25+.1*t,1.3,1.55)),V((.1,9,.72)),31,.0)
def s11b():   # the sand is smooth again
    s=patch({**DUSK}, night=False,helm=False); isle(44,-30,30,16,3); f,fs=lib('leavey').hand(None,(0,0,0),(0,0,0),'#7a5f4e',OD,2.0); lib('leavey').grip(fs,.7); h=empty('h',None,(0,0,0),(.10,.10,.5)); h.scale=(1.05,)*3; lib('nadal').m1(h,-.02,1.05); loft([ring_z(-.055,.17,.195,12),ring_z(-.02,.15,.17,12)],mat('#3a3d2c'),None,h)
    def fn(t): k=ease((t-.05)/.65); u=ease((t-.85)/.5); p=V((.05,3.55,HZ)); h.location=p+V((.25,-.1,.42))*(1-k); f.location=h.location+V((.30,-.22,.12))+V((.5,-.5,.35))*u; f.rotation_euler=(.1,.35,.75)
    on(h,fn); on(f,lambda t:None); return lambda t:pcam(s,t)
# ---------------------------------------------------------------- night
def s12():   # an island in the dark with lights all round
    s=paddy({**NIGHT,'fogd':190},rows=(-60,-30,30,60),cols=(-60,-30,30,60),rice=10,seed=9,night=True,y=(20,60)); quads([((0,-150,-.06),(400,0,0),(0,200,0))],mat('#5b6b90')); rd=random.Random(3); ico(17,mat(SANDN[0]),None,(0,0,-.1),3,.05,(1.12,.92,.02),4); G=('#33503f','#3c5c48','#2c4638'); Q=[(rd.gauss(0,1)*7,rd.gauss(0,1)*7) for i in range(46)]; jungle([(x,y,0,rd.uniform(4,7)) for x,y in Q if 5<math.hypot(x,y)<17],2,G,under=0); [thatch((x,y,0),r) for x,y,r in ((-2,1,.3),(3,-2,-.4),(1,4.5,1.2))]
    P=[(46*math.cos(a)*rd.uniform(.9,1.1),46*math.sin(a)*rd.uniform(.9,1.1)) for a in [2*pi*i/16 for i in range(16)]]; jungle([(x+rd.uniform(-5,5),y+rd.uniform(-5,5),0,rd.uniform(5,8)) for x,y in P for _ in range(3)],4,G,under=0)
    for i,(x,y) in enumerate(P):
        if i%2==0: f=ico(.7,mat('#ffd98a',1.4,1,False),None,(x*.86,y*.86,1.5),1); f.visible_shadow=False; on(f,lambda t,f=f,i=i:setattr(f,'scale',(1,)*3 if noise.noise(V((t*1.3+i*5,i,0)))>-.25 else (.0001,)*3))
    return lambda t:aim(s.camera,V((-6+2*t,-62+4*t,76-5*t)),V((0,-5,0)),33,.05-.03*t)
def s13():   # tape round the metal
    s=reset({**NIGHT,'sun':(-.4,-.45,.70),'sunp':2.6,'fogd':0}); box((3,3,.05),mat('#4a5470'),None,(0,.3,-.16)); tube((0,-.16,0),(0,.16,0),.085,.085,mat('#7b8794'),None,12); tube((0,.16,0),(0,.21,0),.045,.045,mat('#8f9aa8'),None,10); tube((0,.21,0),(0,.245,0),.055,.055,mat('#3a4058'),None,10); [tube((-.02+.02*i,.235-.02*i,.05),(.0+.02*i,.215-.02*i,.05),.006,.006,mat('#9aa6b4'),None,5) for i in range(3)]
    TP=mat('#5f6a58'); n=30; R=[]
    for i in range(n): a=2*pi*2.6*i/n; o=box((.0,.06,.0) if 0 else (.050,.06,.006),TP,None,(.089*math.sin(a),-.05+.075*i/n,.089*math.cos(a)),(0,a,0)); on(o,lambda t,o=o,i=i:setattr(o,'scale',(1,1,1) if t*20>i else (.0001,)*3))
    roll=empty('roll'); tube((0,-.03,0),(0,.03,0),.045,.045,mat('#6f7a66'),roll,12); L_=lib('leavey'); f,fs=L_.hand(None,(0,0,0),(0,0,0),'#8a7468','#5a6440',1.25); L_.grip(fs,.62); g,gs=L_.hand(None,(-.12,-.24,.10),(-.25,.55,-.35),'#8a7468','#5a6440',1.25); L_.grip(gs,.55)
    def fn(t): i=min(n,t*20); a=2*pi*2.6*i/n; roll.location=(.15*math.sin(a),-.05+.075*i/n,.15*math.cos(a) if math.cos(a)>-.4 else -.06); f.location=roll.location+V((.07,-.10,.05)); f.rotation_euler=(-.2,.3,.55)
    on(roll,fn); on(f,lambda t:None); return lambda t:aim(s.camera,V((.05,-.62+.03*t,.92)),V((.02,.03,-.05)),40,.10-.04*t)
def s13b():   # nobody speaks
    s=yard({**NIGHT,'fogd':50},6,False); 
    for i,(x,y,r_) in enumerate(((-.85,6.6,2.6),(.2,7.6,3.2),(1.15,6.7,3.9))):
        J=gi(i+1,(x,y,0),r_,rifle=i==1); lib('nadal').kneel(J,-.30)
        if i==1: ports(J,(.10,.26,.10),(-.15,.35,.80))
        else: on(J['armR'],lambda t,J=J,i=i:(reach(J,'R',(.12,.34+.02*math.sin(t*9+i),.10+.05*math.sin(t*7+i))),reach(J,'L',(-.10,.32,.12+.05*math.cos(t*7+i))))); [on(J[k],lambda t:None) for k in ('foreR','armL','foreL')]; box((.09,.11,.16),mat('#7b8794'),J['body'],(0,.36,.10))
        on(J['head'],lambda t,J=J,i=i:setattr(J['head'],'rotation_euler',(-.35+.30*ease((t-.4-.12*i)/.35),0,(.5,-.1,-.5)[i]*ease((t-.4)/.4))))
    [sneak(gi(i+3),lambda t,i=i:(-3.5+i*1.7+.5*t,11.5,0,-pi/2),i) for i in range(3)]
    return lambda t:aim(s.camera,V((-.1+.1*t,1.9+.12*t,1.35)),V((.15,7.5,.55)),31,.0)
def s14():   # signature: one thread of men between two dark shores
    s=paddy({**NIGHT,'fogd':210,'sky_hor':'#43527c'},rows=(-34,-12,34,60),cols=(-90,90),rice=900,seed=11,night=True,x=(-30,30),y=(-20,40),h=.5,skip=lambda x,y:abs(y-9)<1.0); isle(28,-60,60,36,3,(6,10),10,True); G=('#33503f','#3c5c48','#2c4638'); rd=random.Random(2); jungle([(-60+i*4.2,-21+rd.uniform(-3,0),0,rd.uniform(5,8)) for i in range(30)],5,G,under=1); quads([((0,-150,-.06),(400,0,0),(0,200,0))],mat('#5b6b90')); [grave(x,y,1.7,i,True) for i,(x,y) in enumerate(((-11,14),(7,15.5),(14,3),(-5,2)))]
    for i in range(24): J=gi(i,radio=i in(5,14)); sneak(J,lambda t,i=i:(-19+i*1.75+.95*t,9+.35*math.sin(i*.6),-.03,-pi/2),i*1.9)
    torch((-13,26,1.8),lambda t:V((-16+7*t,16,.4)),20,1.8,.16,.24,man=False); torch((9,27,1.8),lambda t:V((13-4*t,17,.4)),20,1.8,.16,.24,man=False); torch((-4,-17.5,1.8),lambda t:V((-8+4*t,-6,.4)),18,1.6,.16,.24,man=False)
    return lambda t:aim(s.camera,V((-7+1.3*t,-24-.3*t,17.5-.5*t)),V((-1.0+.8*t,7.4,.0)),30,.0)
def grass_front(s,seed=3,n=26,y=(1.0,1.9)): rd=random.Random(seed); lib('nadal').blades([(rd.choice((-1,1))*rd.uniform(.35,1.3),rd.uniform(*y)) for _ in range(n)],RICEN,.85,.03,seed,per=6)
def scouts(stop,y0=7.2,v=.9):
    o=[]
    for i,(x,y) in enumerate(((.0,0),(.85,1.7),(-.7,2.9),(.35,4.6))): J=gi(i+2,skin=lib('nadal').SK[i]); sneak(J,lambda t,x=x,y=y:(x,y0+y-v*t,-.02,pi),i*1.7,stop=stop+.10*i,lean=-.36); o.append(J)
    return o
def s15():   # then everything stops
    st_=at('s15',42.05); s=nightfield(12,1200,cols=(-26,26),skip=lambda x,y:abs(x)<1.1); isle(50,-40,40,20,4,night=True); scouts(st_); 
    return lambda t:aim(s.camera,V((-.45,1.9-.35*min(t,st_),.95)),V((.02,7.4,.98)),33,.0)
def gun_(par=None):
    e=empty('mg',par); K,K2=mat('#3a4468'),mat('#4a5680'); box((.09,.62,.13),K,e,(0,-.10,0)); tube((0,.20,.02),(0,1.05,.02),.028,.024,K2,e,8); tube((0,.95,.02),(0,1.12,.02),.045,.055,K2,e,8); tube((0,.45,-.03),(0,.75,-.03),.03,.03,K,e,7); box((.05,.05,.18),mat('#6a5a5c'),e,(0,-.36,-.11),(-.3,0,0)); box((.045,.34,.10),mat('#6a5a5c'),e,(0,-.56,-.02)); [tube((0,.70,-.02),(sx*.24,.80,-.42),.012,.010,K2,e,5) for sx in (-1,1)]; box((.16,.16,.15),K,e,(-.11,.02,-.03)); b=empty('bolt',e,(.055,.10,.03)); tube((0,0,0),(.09,0,0),.013,.013,mat('#aab6da'),b,6); ico(.022,mat('#aab6da'),b,(.10,0,0),1); return e,b
def s15b():   # the bolt, close
    s=reset({**NIGHT,'fogd':26,'sun':(.70,-.30,.55),'sunp':3.2}); terrain(40,20,.1,5,SANDN[:2],(0,0,-.02),3); g,b=gun_(); g.location=(0,0,.62); tc=at('s15b',42.45); lib('nadal').blades([(-1.6-.35*(i%4),-1.3+i*.17) for i in range(18)],RICEN,1.0,.035,4,per=6); pass
    [jungle([(-26-(i%3)*4,-14+i*2.6,0,7+i%3) for i in range(12)],3,('#33503f','#3c5c48','#2c4638'))]; f,fs=lib('leavey').hand(None,(0,0,0),(0,0,0),'#7c84a0','#5a668c',1.15); lib('leavey').grip(fs,.8); k=lambda t:out((t-tc)/.10)*(1-ease((t-tc-.13)/.09))
    def fn(t): b.location=(.055,.12-.20*k(t),.03); bpy.context.view_layer.update(); p=b.matrix_world.translation; f.location=p+V((.13,-.085,-.035)); f.rotation_euler=(.25,.9,.45)
    on(b,fn); on(f,lambda t:None); return lambda t:aim(s.camera,V((1.25-.10*t,-.42+.05*t,.90))+shake(max(0,t-tc),.010*math.exp(-6*max(0,t-tc)) if t>tc else 0,14),V((0,.10,.50)),37,.04)
def s16():   # a cloth, a gun, two men who do not look round
    s=nightfield(13,900,cols=(-26,26),rows=(26,46),skip=lambda x,y:abs(x)<2.6 and y<11); terrain(16,14,.08,5,SANDN[:2],(0,8.5,-.02),3); bags(.05,6.9,1.45,10,.08*pi,.92*pi,3,('#66708c','#5d6682')); isle(34,-26,26,16,3,night=True); g,b=gun_(); g.location=(-.15,6.35,.56); g.rotation_euler=(0,0,-1.45); g.scale=(1.15,)*3
    lamp=ico(.06,mat('#ffd98a',1.5,1,False),None,(.15,6.85,.22),1); lamp.visible_shadow=False
    for q,al in ((.24,.12),(.52,.07)): o=ico(q,mat('#ffcf7a',1.0,al,False),None,(.15,6.85,.24),2); o.visible_shadow=False
    for i,(x,y,r_) in enumerate(((-.72,6.75,-1.25),(.82,6.75,1.25))):
        J=shape((x,y,0),r_); pose(J,legL=1.5,legR=1.4,shinL=-1.6,shinR=-1.5,body=-.34,head=-.30); J['root'].location.z=-.62; on(J['armR'],lambda t,J=J,i=i:(reach(J,'R',(.02+(.13*math.sin(t*7) if i==0 else 0),.50,.10)),reach(J,'L',(-.14,.44,.08)))); [on(J[k],lambda t:None) for k in ('foreR','armL','foreL')]
    for i,(x,y) in enumerate(((-.80,3.7),(.80,3.4))):
        J=gi(i+2); lib('nadal').kneel(J,-.45); ports(J,(.10,.26,.10),(-.15,.35,.80)); on(J['root'],lambda t,J=J,x=x,y=y,i=i:setattr(J['root'],'location',(x,y-.45*max(0,t-.8),-.62))); on(J['head'],lambda t,J=J:setattr(J['head'],'rotation_euler',(.35,0,.0)))
    return lambda t:aim(s.camera,V((-.06+.06*t,-.1,1.78)),V((.05,6.8,.22)),40,.0)
def s17():   # a lamp on a bank, swung to show the way
    s=nightfield(14,900,rows=(9.0,30,52),cols=(-26,26)); isle(40,-34,34,20,5,night=True); J=shape((.25,9.0,.30),pi); bm=lambda t:V((-5.2+3.0*math.sin(t*2.2-1.0),3.6,.1)); 
    on(J['armR'],lambda t:(reach(J,'R',(.22,.42,.36+.03*math.sin(t*3)),(1,-.3,-.5)))); on(J['foreR'],lambda t:None); torch(lambda t:V((.02,8.55,1.55)),bm,9,1.5,.15,.09,man=False); K=shape((1.7,9.2,.30),pi-.4); reach(K,'L',(-.1,.3,.1)); reach(K,'R',(.2,.3,.1))
    return lambda t:aim(s.camera,V((-.5+.1*t,2.3,1.05)),V((.3,9,1.15)),32,.0)
def s17b():   # the light goes over them
    s=nightfield(15,1200,cols=(-26,26),skip=lambda x,y:3.8<y<5.6); isle(42,-34,34,20,4,night=True)
    for i in range(8): J=gi(i+1,radio=i==3); sneak(J,lambda t,i=i:(-5.2+i*1.5+.8*t,4.8+.12*math.sin(i*2),-.02,-pi/2),i*1.7)
    bm=lambda t:V((-3.6+4.6*t,4.6,.02)); torch((3.6,20,2.0),bm,17,1.0,.20,.17); spot(lambda t:bm(t)+V((0,0,.0)),1.25,'#c9c69c'); return lambda t:aim(s.camera,V((-.9+.4*t,-1.4,1.25)),V((-.5+.6*t,6,1.0)),32,.0)
# ---------------------------------------------------------------- what they left
def crates(x,y,B=None,k=1):
    C=('#7f7a4c','#8a8452','#6f6a42'); o=[]
    for i in range(12): b=box((.95*k,.5*k,.42*k),mat(C[i%3]),None,(x+(-1.02+1.02*(i%3))*k,y+(.0 if i<9 else .1)*k,(.23+.44*(i//3))*k)); o.append(b)
    return o
def s18():   # a pile of gear, a wire, nobody
    s=yard({**NIGHT,'fogd':50},6,False); crates(.2,7.0); N=lib('nadal'); N.m16(None,False,(-1.6,6.5,.35),(1.15,0,.3)); [box((.42,.26,.46),mat('#5d6843'),None,(1.75+.1*i,6.5+.3*i,.23+.1*i),(0,0,.4*i)) for i in range(3)]; q=box((.30,.09,.16),mat('#d8d2b0'),None,(.2,6.72,.72)); tk=ico(.035,mat('#ff6a3a',1.5,1,False),None,(.2,6.66,.86),1); tk.visible_shadow=False; on(tk,lambda t:setattr(tk,'scale',(1,)*3 if (t%.42)<.21 else (.0001,)*3)); lib('leavey').leash(lambda t:V((.33,6.66,.72)),lambda t:V((1.5,5.6,.02)),1.9,.014,'#c9c39a',26,.0,.4)
    return lambda t:aim(s.camera,V((-1.5+.10*t,1.3+.35*t,1.9)),V((.25,7.2,.45)),36,.0)
def s18b():   # behind their backs
    s=nightfield(16,1100,cols=(-40,40),skip=lambda x,y:abs(x)<1.1 and y<16); isle(62,-34,34,26,4,(7,11),10,True); H=at('s18b',HIT2); file_(8,lambda d:(.12*math.sin(d*.7),7.6-d,-.02,pi+.02),1.7,2,v=.7)
    lib('pirga').blast((-6.5,57,0),H,1.7,(0,-1),1.0); lib('pirga').blast((-13,59,0),H+.20,1.0,(0,-1),1.1); puffs((-6.5,60,1),H+.25,20,10,7,('#5c628a','#6a6f96','#525880'),5,(1.8,3),(2,4)); g=quads([((-4.5,38,-.03),(5,0,0),(0,17,0))],mat('#ff9a4a',1.0,.20,False)); g.visible_shadow=False; on(g,lambda t:setattr(g,'scale',(1,1,1) if 0<t-H<1.2 else (.0001,)*3))
    return lambda t:aim(s.camera,V((-.75+.1*t,-.35-.3*t,1.12))+shake(t,.10*math.exp(-3*(t-H)) if t>H else .01,12),V((.6,30,2.6)),31,.0)
def s19():   # the hill, and light
    s=reset(DAWN); hz=lambda x,y:7.5*math.exp(-((x-1)**2/420+(y-24)**2/330))-1.6; N=lib('nadal'); N.ground(150,hz,('#7f8a52','#8c9560','#73804a'),64,3,(0,30),.3); quads([((0,900,-1.5),(1500,0,0),(0,860,0))],mat('#b7a9a4')); rd=random.Random(4); jungle([(rd.uniform(-160,160),rd.uniform(130,420),-1.5,rd.uniform(8,13)) for i in range(120)],3,('#5f6f56','#6b7a5c','#55654f'),under=0); ridge(1200,150,'#a893a8',3,3600,360,0,-10); N.blades(N.scatter(900,-16,16,2,36,4,lambda x,y:abs(x-.6)<1.0),('#a39a5a','#8f8f52','#b5a866'),.55,.05,4,z=hz,per=6)
    q=V((.20,1,.235)); [setattr(disc(None,q*k,-q,r,mat(c,1.05,1,False),32),'visible_shadow',False) for k,r,c in ((3000,190,'#ffdcaa'),(2950,140,'#fff3d2'))]
    for i in range(10): J=gi(i+1,radio=i==3); lp_march(J,lambda t,i=i:(.6+.25*math.sin(i*2),6.5+i*2.0+.9*t,hz(.6,6.5+i*2.0+.9*t),0),i*1.5,.72,.36)
    return lambda t:aim(s.camera,V((-1.7+.15*t,.8,1.6+1.1*ease(t/2.4))),V((.9,24,5.0)),31,.0)
# ---------------------------------------------------------------- the long way home
def s20():   # the same place, by day. Someone came back
    s=patch({**GREY,'sunp':2.4,'fogd':200,'ao':.4},night=False); isle(44,-30,30,16,3); ridge(420,60,'#9fb0b0',3,1500,140,0,-6)
    J=gi(1,(-.62,5.0,.0),pi-.35,rifle=False); lib('nadal').kneel(J,-.62); reach(J,'R',(.22,.56,.02)); reach(J,'L',(-.22,.52,.0)); on(J['head'],lambda t:setattr(J['head'],'rotation_euler',(-.42,0,-.1))); K=gi(2,(1.35,7.0,0),pi+.25,rifle=False); e=spade(K['body'],(.30,.30,.0)); reach(K,'R',(.30,.30,.30)); reach(K,'L',(.24,.32,.10)); pose(K,head=-.35); H=lib('nadal').huey(text=False); H.location=(-6.5,24,.1); H.rotation_euler=(0,0,.9)
    return lambda t:pcam(s,t)
def brickchurch(loc,rot=0):   # an old brick church with a square tower and stepped gable
    e=empty('church',None,loc,(0,0,rot)); B,R_,W=mat('#a8614c'),mat('#6d5f58'),mat('#e4d8c0'); box((8,17,5),B,e,(0,9,2.5)); loft([[(-4.3,.2,5),(4.3,.2,5),(4.3,17.8,5),(-4.3,17.8,5)],[(-.05,.2,10),(.05,.2,10),(.05,17.8,10),(-.05,17.8,10)]],[R_,B],lambda p:1 if abs(p.normal.y)>.6 else 0,e); box((5.2,5,11.5),B,e,(0,-1.5,5.75)); [box((5.5,5.3,.3),W,e,(0,-1.5,z)) for z in (5.2,8.6,11.6)]; loft([ring_z(11.7,3.6,3.6,4),ring_z(14.5,.05,.05,4)],R_,None,e,'cap',(0,-1.5,0)); ar=lambda x,y,z,w,h,m:obj('arch',[(x+a*w,y,z+b*h) for a,b in ((-1,0),(1,0),(1,.7),(.62,.9),(0,1),(-.62,.9),(-1,.7))],[tuple(range(7))],m,None,e); ar(0,-4.03,0,1.0,3.3,mat('#4a3a34')); ar(0,-4.03,5.9,.7,2.0,mat('#52647a')); [ar(sx*3.3,-.0+.48,1.2,.4,2.4,mat('#52647a')) for sx in (-1,1)]; return e
def s20b():   # Smithfield, Virginia
    s=reset(VIRG); terrain(300,40,.10,14,('#6f9f4c','#7dac57','#639143'),(0,80,-.12),3); brickchurch((2.8,31,0),-.25); I=lib('isom'); rd=random.Random(4); [tree((x,y,0),h,i,I.SUM) for i,(x,y,h) in enumerate(((-9,30,12),(13,36,13),(-15,42,14),(-5,50,13)))]
    for i in range(18): x,y=(i%6-2.5)*2.3+rd.uniform(-.3,.3),10+(i//6)*3.2; box((rd.uniform(.5,.8),.14,rd.uniform(.7,1.1)),mat(rd.choice(('#b9b7ae','#c9c6bb','#a8a79f'))),None,(x,y,.42))
    I.headstone(-.05,5.6,'PATTON',1.15); I.minif(.42,5.45,3); return lambda t:aim(s.camera,V((-.75+.14*t,1.6+.12*t,1.05)),V((.35,7.5,.02)),33,.0)
def carton(loc,rot=0,k=1,open_=0,sz=(.62,.46,.42),lids=True,tape=True):
    """a cardboard box, flaps on X sides. open_ 0..1 may be a function of t"""
    e=empty('carton',None,loc,(0,0,rot)); e.scale=(k,)*3; C,C2,I_=mat('#b98f5e'),mat('#a97f50'),mat('#8f6b44'); x,y,z=sz; box((x,y,.012),I_,e,(0,0,.006)); [box((.014,y,z),C,e,(sx*x/2,0,z/2)) for sx in (-1,1)]; [box((x,.014,z),C2,e,(0,sy*y/2,z/2)) for sy in (-1,1)]
    if lids:
        for sx in (-1,1):
            f=empty('flap',e,(sx*x/2,0,z)); box((x/2-.004,y,.010),C,f,(-sx*x/4,0,0)); a=open_ if callable(open_) else (lambda t,o=open_:o); on(f,lambda t,f=f,sx=sx,a=a:setattr(f,'rotation_euler',(0,sx*2.35*a(t),0)))
        if tape and not callable(open_) and open_==0: box((.07,y+.01,.012),mat('#d9c08a'),e,(0,0,z+.004))
    return e
def s21():   # the lid closes, and that is the last of it
    s=reset({**SHELF,'sun':(-.25,-.42,.85)}); box((4,3,.1),mat('#6d4f3a'),None,(0,0,-.05)); K=lambda t:1-ease((t-.55)/.85); carton((0,0,0),.06,1.0,K,(.62,.50,.30)); lib('fike').laid(False,(-.02,0,.10),.10,.072); box((.55,.42,.05),mat('#8a7a6c'),None,(0,0,.04)); return lambda t:aim(s.camera,V((-.05,-.52+.02*t,1.45+.05*t)),V((.0,.07,.12)),36,.04-.02*t)
def s22():   # a shelf of boxes, and light that keeps passing
    s=reset({**SHELF,'sunp':.9}); box((5,.1,4),mat('#7d6c6a'),None,(0,.75,1.2)); [box((3.4,.8,.06),mat('#5d4634'),None,(0,.3,z)) for z in (.28,1.10,1.92)]; [box((.08,.8,3.4),mat('#5d4634'),None,(x,.3,1.2)) for x in (-1.35,1.35)]
    for i,(x,z,k,r_) in enumerate(((-.72,.31,1.05,.06),(.05,.31,.95,-.05),(.80,.31,1.0,.08),(-.85,1.13,.9,-.04),(-.02,1.13,1.15,.03),(.86,1.13,.85,-.1),(-.55,1.95,1.0,.05),(.45,1.95,1.1,-.06))): carton((x,.25,z),r_,k)
    w=quads([((x,z_,y_),(.30,0,0),(.10,0,.42)) for x in (-.36,.36) for z_,y_ in ((0,-.46),(0,.46))],mat('#ffe2a4',1.0,.13,False)); w.visible_shadow=False; moves(w,lambda t:(-2.6+((t*3.4)%1.0)*5.2,-.24,1.25+.2*math.sin(((t*3.4)%1)*pi)))
    lib('leavey').dust(50,((-1.3,1.3),(-1.2,-.2),(.3,2.4)),3,(.003,.008),('#ffe6b0','#c9b494'),(.04,0,-.02)); return lambda t:aim(s.camera,V((.05,-3.0+.28*t,1.35)),V((0,.3,1.12)),33,.0)
def s23():   # rooms being emptied
    s=reset(APT); F=mat('#b58c62'); box((8,9,.1),F,None,(0,3,-.05)); quads([((-4+.25*i,3,.003),(.006,0,0),(0,4.5,0)) for i in range(33)],mat('#a37c55')); W=mat('#e6ded0'); box((8,.2,1.0),W,None,(0,6.6,.5)); box((8,.2,.6),W,None,(0,6.6,3.0)); [box((w,.2,1.8),W,None,(x,6.6,1.8)) for x,w in ((-2.9,2.2),(0,.5),(2.9,2.2))]; [box((.05,.08,1.7),mat('#f6f2e8'),None,(x,6.55,1.8)) for x in (-1.0,1.0)]; [box((1.6,.08,.05),mat('#f6f2e8'),None,(x,6.55,1.75)) for x in (-1.02,1.02)]; box((.2,9,3.3),mat('#d6ccbb'),None,(-2.6,3,1.65)); box((.2,9,3.3),mat('#dcd3c3'),None,(2.6,3,1.65))
    [box((5.5+4*(i%2),3,9+5*((i*7)%4)),mat(('#8fa6bc','#a3b6c8','#7d96b0')[i%3],1.0,1,False),None,(-24+i*7,60,-4+4*((i*7)%4))) for i in range(9)]
    [carton((x,y,z),r_,k) for x,y,z,r_,k in ((-1.65,4.6,0,.1,1.15),(-1.6,4.6,.49,-.1,1.0),(-1.7,3.3,0,.3,1.0),(1.75,5.2,0,-.1,1.2),(1.7,5.2,.52,.2,.9),(1.75,4.0,0,.15,1.0))]; carton((.62,4.5,0),-.15,1.1,1.0); box((.5,.5,.9),mat('#7f8f86'),None,(1.8,6.1,.45))
    box((8,9,.1),mat('#c9c3b8',1.0,1,False),None,(0,3,3.35)).visible_shadow=False
    J=fig('#5f8a94','#4a4f5c','#8f6a52','#2f2520',h=1.68); J['root'].rotation_euler=(0,0,-.45)
    c=carton((0,0,0),0,.62)
    def fn(t): k=ease((t-.9)/1.1); pose(J,body=-.72+.58*k,head=-.15+.02*k,legL=.42*(1-k)+.02,shinL=-.55*(1-k),legR=.30*(1-k)-.02,shinR=-.5*(1-k)); J['root'].location=(.12,3.75,-.09*(1-k)); a=(.13,.44-.08*k,-.02+.20*k); reach(J,'R',a,(1,-.4,-.5)); reach(J,'L',(-a[0],a[1],a[2]),(-1,-.4,-.5)); bpy.context.view_layer.update(); q=(J['foreR'].matrix_world@V((0,0,-.30))+J['foreL'].matrix_world@V((0,0,-.30)))/2; c.location=q+V((0,0,-.12)); c.rotation_euler=(0,0,-.45)
    join(J,fn); on(c,lambda t:None); lib('leavey').dust(60,((-2,2),(1.5,6),(.2,2.6)),3,(.003,.008),('#fff3d0','#f2e2ba'),(.03,.01,-.02)); return lambda t:aim(s.camera,V((-.75+.12*t,-.6+.16*t,1.55)),V((.18,5,1.12)),30,.0)
def s24():   # the lid opens
    s=reset({**SHELF,'sun':(-.25,-.42,.85),'sunp':2.9,'amb_up':'#b8b2c6','amb_dn':'#94806c'}); box((4,3,.1),mat('#b58c62'),None,(0,0,-.05)); quads([((-2+.25*i,0,.003),(.006,0,0),(0,1.5,0)) for i in range(17)],mat('#a37c55')); K=lambda t:ease((t-.05)/.75); carton((0,0,0),.06,1.0,K,(.62,.50,.30)); lib('fike').laid(False,(-.02,0,.10),.10,.072); box((.55,.42,.05),mat('#e8dfcc'),None,(0,0,.04)); lib('leavey').dust(40,((-.4,.4),(-.4,.4),(.1,1.0)),3,(.0015,.004),('#fff3d0','#f2e2ba'),(.02,.01,.03))
    return lambda t:aim(s.camera,V((-.05,-.52+.03*t,1.45-.42*ease((t-.4)/1.7))),V((.0,.075,.12)),36,.02+.02*t)
def lakeside():
    s=reset(LAKE); quads([((0,420,-.6),(800,0,0),(0,405,0))],mat('#6fa3c4')); rd=random.Random(2); quads([((rd.uniform(-60,60),rd.uniform(18,220),-.58),(rd.uniform(.6,2.5),0,0),(0,.10,0)) for i in range(150)],mat('#d3e6ec')); terrain(60,24,.08,9,('#7da856','#89b260','#719c4c'),(0,-15,-.05),3); ridge(300,16,'#6f9a72',3,900,50,0,-2); ridge(420,26,'#93b39a',5,1300,60,0,-2); [cloud(24,i,None,(-150+i*85,520,95+(i%2)*26),mat('#ffffff'),5,.35) for i in range(5)]
    P=mat('#c9b490'); box((3.0,14,.14),P,None,(4.6,20,-.15)); [tube((sx*1.4+4.6,y,-1),(sx*1.4+4.6,y,.5),.10,.10,mat('#8f7a5c'),None,6) for sx in (-1,1) for y in (14,18,22,26)]
    for x,y,r_ in ((-9,46,.3),(7,70,-.4),(-20,90,.2)): e=empty('boat',None,(x,y,-.4),(0,0,r_)); loft([[(-.9,0,.7),(.9,0,.7),(0,0,-.1)] if 0 else [(-.8,-2,.6),(.8,-2,.6),(.4,-2,0),(-.4,-2,0)],[(-1.0,0,.6),(1.0,0,.6),(.5,0,0),(-.5,0,0)],[(-.05,2.6,.8),(.05,2.6,.8),(.04,2.4,.2),(-.04,2.4,.2)]],mat('#f4f1e8'),None,e); tube((0,.3,.6),(0,.3,7),.05,.03,mat('#e8e4da'),e,5); obj('sail',[(0,.2,1.2),(0,-2.0,1.2),(0,.25,6.6)],[(0,1,2)],mat('#fbf8f0',1.0),None,e)
    return s
SIL=('#46506e','#525c78','#3f4966','#5a6480')   # people against the bright water: shapes, nobody's likeness
def guest(i,loc,rot=0,h=1.7,dress=False):
    c=SIL[i%4]
    if dress: p=person(c,c,'#4a5470','#39425e',h,SIL[(i+1)%4],loc=loc,rot=rot); [arm(p,(sx*.21,0,1.4),(sx*.29,.02,1.14),(sx*.24,.12,.95),mat(c),mat('#4a5470')) for sx in (1,-1)]; return p
    J=fig(c,SIL[(i+1)%4],'#4a5470','#39425e',loc=loc,rot=rot,h=h); pose(J,armL=.08,armR=.08,foreL=.2,foreR=.2); return J
def s25():   # Chippewa Lake
    s=lakeside(); [guest(i,(x,y,0),r_,h,i%2==0) for i,(x,y,r_,h) in enumerate(((-2.6,9.5,-.5,1.6),(-1.7,10.2,-.3,1.76),(-.7,10.7,-.1,1.62),(1.0,10.7,.15,1.78),(1.9,10.2,.35,1.58),(2.7,9.5,.5,1.75)))]; tube((-3.6,11,0),(-3.6,11,5.6),.05,.035,mat('#e9e6da'),None,6); flag_us(None,(-3.6,11,4.2),1.9,1.1)
    A=lib('anderson-james'); [A.bird(lambda t,i=i:(-6+3*t+i*1.6,40+i*4,8+.4*i),i,.6) for i in range(3)]
    return lambda t:aim(s.camera,V((-1.2+.5*t,-1.0+.6*t,2.1)),V((.1,14,1.75)),31,.0)
def s25b():   # from one pair of hands to another
    s=lakeside(); A=guest(0,(-.52,4.6,0),-pi/2,1.80); B=fig(SIL[1],SIL[2],'#4a5470','#5a6480',loc=(.62,4.6,0),rot=pi/2,h=1.60); loft([ring_z(.45,.26,.23),ring_z(.95,.19,.15)],mat(SIL[2]),None,B['root']); c,m=lib('fike').case(None,False); c.scale=(.050,)*3
    def fn(t):
        k=ease((t-.25)/.75); u=ease((t-1.0)/.5); x=.02+.12*k-.0*u; z=1.16; c.location=(x,4.55,z-.04); c.rotation_euler=(-.35,0,0); q=A['root'].scale[0]; w=B['root'].scale[0]
        reach(A,'R',(.04,(x+.52)/q-.10-.30*u,z/q-.95-.06),(1,-.4,-.6)); reach(A,'L',(-.10,(x+.52)/q-.10-.30*u,z/q-.95-.06),(-1,-.4,-.6)); r=.62-x; reach(B,'R',(.10,max(.18,r/w-.08),z/w-.95-.08),(1,-.4,-.6)); reach(B,'L',(-.10,max(.18,r/w-.08),z/w-.95-.08),(-1,-.4,-.6)); pose(A,body=-.08,head=-.22); pose(B,body=-.05,head=-.30)
    join(A,fn); [on(B[k],lambda t:None) for k in ALLJ+('body',)]; on(c,lambda t:None)
    return lambda t:aim(s.camera,V((.05,.9+.12*t,1.38)),V((.05,4.6,1.17)),33,.0)
def s26(): s=patch(NIGHT); isle(44,-30,30,16,3,night=True); return lambda t:pcam(s,t,.07)   # the first frame, and they have gone
def s27():   # the same frame, by a window
    s=reset(HOMEL); box((8,5,.1),mat('#a87850'),None,(0,3.6,-.02)); quads([((0,1.4+.42*i,.032),(4,0,0),(0,.006,0)) for i in range(11)],mat('#956845')); W=mat('#efe6d6'); box((8,.2,.62),W,None,(0,6.2,.0)); [box((.16,.2,3),W,None,(x,6.2,1.6)) for x in (-2.0,.15,2.3)]; box((8,.2,.10),W,None,(0,6.2,1.55)); quads([((0,300,-2),(500,0,0),(0,250,0))],mat('#7fb0cc')); ridge(560,34,'#7fa884',3,1500,60,0,-4); rd=random.Random(2); quads([((rd.uniform(-90,90),rd.uniform(60,330),-1.95),(rd.uniform(1,4),0,0),(0,.3,0)) for i in range(120)],mat('#e0eef0')); [cloud(30,i,None,(-150+i*100,620,90+(i%2)*30),mat('#ffffff'),5,.35) for i in range(4)]
    c,m=lib('fike').case(None,False); c.scale=(.155,)*3; c.location=(.05,3.55,.26); c.rotation_euler=(-.20,0,.10); box((.46,.30,.03),mat('#2c2430'),None,(.05,3.45,.045),(0,0,.10)); v=empty('v',None,(1.0,4.2,.03)); loft([ring_z(0,.10,.10),ring_z(.12,.15,.15),ring_z(.30,.07,.07),ring_z(.36,.09,.09)],mat('#dfe6ea'),None,v); [(tube((0,0,.3),(.16*math.cos(a),.12*math.sin(a),.62+.05*(i%3)),.008,.006,mat('#5f8a45'),v,4),ico(.055,mat(('#f4efe2','#e8b84a','#f4efe2')[i%3]),v,(.16*math.cos(a),.12*math.sin(a),.64+.05*(i%3)),1,.12,seed=i)) for i,a in enumerate([2*pi*k/7 for k in range(7)])]
    lib('leavey').dust(50,((-1.4,1.6),(2,5.5),(.1,1.6)),3,(.002,.005),('#fff0c4','#ffe2a0'),(.03,.01,.02)); return lambda t:pcam(s,t,.16)
COUNT_SHOTS=()
LABELS=[(0,3.0,['TRUE STORY'],285),(7.1,10.5,['STAFF SGT. CURTIS R. PATTON','COMPANY B, 2ND BATTALION, 12TH CAVALRY'],1465),(10.8,15.7,['FEBRUARY 1968','NEAR HUE, VIETNAM'],285),(22.0,24.4,['FEBRUARY 4, 1968'],285),(35.1,37.8,['AFTER 8 P.M.'],285),(56.3,57.8,['SMITHFIELD, VIRGINIA'],285),(61.95,64.4,['DALLAS, TEXAS','2026'],285),(66.85,70.1,['JULY 20, 2026','CHIPPEWA LAKE, OHIO'],285),(72.4,75.0,['STAFF SGT. CURTIS R. PATTON','1941 TO 1968'],1465)]
SOURCE=(72.4,'SOURCE: NATIONAL PURPLE HEART HONOR MISSION')
HITS=[(HIT1,3),(HIT2,3)]
FLASHES=[(HIT1,.10),(HIT2,.10)]
INSERTS=[(60.05,61.8,'years',dict(points=[(1968,'KILLED'),(2026,'58 YEARS')],at=1))]
def _lean(f):   # same picture, less render time
    def g(): c=f(); lean(); return c
    return g
for _n in T: globals()[_n]=_lean(globals()[_n])
