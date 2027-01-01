"""Richard Poles: one friend on his left, one friend on his right."""
import random
from lp import *
SLUG='poles'; FPS=30; END=75.0; PCT=67; REAL=True
VOICE='am_michael'; SPEED=1.19
SAY={'1944':'nineteen forty-four','1945':'nineteen forty-five','2021':'twenty twenty-one','27':'twenty-seven','Cherbourg':'Sherburg','Roer':'Roor','Panzerfaust':'Pahnzer-fowst','Mulloy':'Mulloy'}
L=[
("s01","Germany. A mild, sunny day. He's riding on top of a tank.",0.3),
("s02","One man on his left. One man on his right.",0.4),
("s03","Soon, only one of these three will be alive.",0.6),
("s04","Richard Poles. Leonard Acker. Martin Mulloy.",0.35),
("s05","At Camp Swift, Texas, they train in the same mortar squad.",0.5),
("s07","September 1944. Cherbourg, France.",0.35),
("s08","Then the Roer, a river in flood.",0.45),
("s09","Then the Rhine. And still, all three.",0.45),
("s10","April 11, 1945. Wooded hills near Hannover.",0.4),
("s11","The war in Europe has 27 days left. They can't know.",0.45),
("s12","There are still German soldiers in these trees.",0.4),
("s13","So why sit up here, in the open?",0.5),
("s14","Orders. On tanks, they can move faster.",0.4),
("s15","Six, maybe eight men, holding on.",1.65),
("s16","The tank stops dead. Richard is on the ground, on his back.",0.45),
("s17","Machine guns are firing.",0.5),
("s18","Shrapnel in his face, his arms, his chest.",0.6),
("s19","Surgery. Two weeks in hospital. Then, back to his division.",0.4),
("s20","And only then, they tell him.",0.7),
("s21","It was a Panzerfaust. One shot, made to kill a tank.",0.45),
("s22","It killed two men inside.",0.45),
("s23","And Leonard. And Martin.",0.9),
("s24","They're buried in the same cemetery, in the Netherlands.",0.5),
("s25","Richard lived until 2021. His back never healed.",0.5),
("s26","And he told people who sat beside him that day.",0.4),
("s27","One man on his left. One man on his right.",1.5),
]
T={'s01':(0,1.85),'s01b':(1.85,3.6),'s02':(3.6,6.35),'s03':(6.35,9.1),'s04':(9.1,11.8),'s05':(11.8,13.6),'s05b':(13.6,15.45),'s07':(15.45,17.05),'s07b':(17.05,18.65),'s08':(18.65,20.6),'s09':(20.6,22.75),
   's10':(22.75,24.9),'s10b':(24.9,26.85),'s11':(26.85,28.9),'s11b':(28.9,30.55),'s12':(30.55,33.0),'s13':(33.0,35.1),'s14':(35.1,37.5),'s15':(37.5,39.55),'s15b':(39.55,40.95),'s16':(40.95,42.55),'s16b':(42.55,44.45),'s17':(44.45,46.2),
   's18':(46.2,48.85),'s19':(48.85,50.85),'s19b':(50.85,52.55),'s20':(52.55,54.45),'s21':(54.45,56.0),'s21b':(56.0,57.8),'s22':(57.8,59.5),'s23':(59.5,61.55),'s24':(61.55,64.85),'s25':(64.85,66.7),'s25b':(66.7,68.6),'s26':(68.6,71.35),'s27':(71.35,75.0)}
HIT1=40.20
surface('wood','#7a5638','#8a6a48')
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
JN=('root','head','armL','armR','foreL','foreR','legL','legR','shinL','shinR')
def join(J,fn): on(J['body'],fn); [on(J[k],lambda t:None) for k in JN]
def noshade(o): o.visible_shadow=False; return o
def soft(*a,**k): lib('kaczmarek').soft(*a,**k)
def flare(*a,**k): lib('kaczmarek').flare(*a,**k)
def motes(*a,**k): lib('palmieri').motes(*a,**k)
def go(J,path,rate=5.2,ph=0,gun=True,amp=.42): lib('davis').march(J,path,rate,ph,not gun,amp)
# ---------------------------------------------------------------- looks: a green wood in the sun; Texas; harbour; river before dawn; big river; the same wood grown cold; canvas; lawn; late light
SPRING=dict(sun=(-.48,-.42,.66),sunc='#fff0c4',sunp=3.2,amb_up='#a8c0c8',amb_dn='#7f8458',fog='#d6dfae',fogd=135,sky_top='#5aa4e0',sky_hor='#f0f2d0',sky_bot='#cdd6a0',ao=.7,beams=.25)
GLADE={**SPRING,'sun':(.38,.66,.60),'sunc':'#ffe9ae','amb_up':'#9fb8b4','beams':.36,'fogd':115}
SHADE={**SPRING,'sun':(.50,.62,.42),'sunc':'#ffe2a0','sunp':2.7,'amb_up':'#7f9a98','amb_dn':'#5c6446','fog':'#b9c590','fogd':80,'beams':.40}
STILL={**SPRING,'sun':(-.55,.50,.50),'sunc':'#f4ecd0','sunp':2.2,'amb_up':'#8fa4ac','amb_dn':'#666a58','fog':'#b4bca8','fogd':85,'sky_top':'#88a8b8','sky_hor':'#d8dccc','sky_bot':'#a8b098','beams':.28}
TEXAS=dict(sun=(-.52,-.46,.60),sunc='#ffe6b4',sunp=3.3,amb_up='#a8bce4',amb_dn='#a08860',fog='#f0dcb4',fogd=260,sky_top='#3f90dc',sky_hor='#fbe8c4',sky_bot='#dcc49a',ao=.7,beams=.15)
PORT=dict(sun=(-.50,-.50,.48),sunc='#ffe8cc',sunp=2.6,amb_up='#a4b2cc',amb_dn='#7c8088',fog='#c8d0d4',fogd=420,sky_top='#7c9cc0',sky_hor='#ecdfd0',sky_bot='#b0b8bc',ao=.8,beams=.15,wet=dict(amount=.35,size=5))
NIGHT=dict(sun=(.45,.55,.50),sunc='#b4c8f4',sunp=2.1,amb_up='#8296c4',amb_dn='#59648a',fog='#5d6e98',fogd=110,sky_top='#26386c',sky_hor='#7f8cb4',sky_bot='#5d6e98',ao=0,beams=.2)
RHINE=dict(sun=(.45,.60,.34),sunc='#ffd6a0',sunp=3.0,amb_up='#a4b0d4',amb_dn='#84809a',fog='#f0d4b8',fogd=420,sky_top='#6c98d4',sky_hor='#ffe2bc',sky_bot='#d8bca8',ao=.7,beams=.2)
CANVAS=dict(sun=(-.25,.60,.62),sunc='#ffeecc',sunp=2.9,amb_up='#a8a8b4',amb_dn='#94846a',fog='#d8ccb0',fogd=90,sky_top='#8cb4d8',sky_hor='#f4ecd4',sky_bot='#c8bc9c',ao=.4,beams=.6,mist=7)
LAWN=dict(sun=(-.55,.42,.44),sunc='#ffe8bc',sunp=3.0,amb_up='#a8bce0',amb_dn='#7c9468',fog='#e4e4cc',fogd=320,sky_top='#5c9cdc',sky_hor='#fbecd0',sky_bot='#d0d4b4',ao=.5,beams=.2)
LATE=dict(sun=(.28,.72,.30),sunc='#ffcf8c',sunp=3.1,amb_up='#a4a4c4',amb_dn='#7f7a60',fog='#f2cf9c',fogd=130,sky_top='#7ca0d0',sky_hor='#ffe4b4',sky_bot='#e8c898',ao=.6,beams=.45)
LEAF=('#a9c552','#95b84a','#bcd163','#84aa44'); PINE=('#3f6a4a','#4a7852','#365e42'); BARK=('#8d8778','#7c7566','#99927f'); DUFF=('#9a7a50','#8b6d46','#a88a5c'); ROADC='#a88c64'
TAN='#a59a72'
# ---------------------------------------------------------------- the three. 0 = Leonard Acker (sergeant's stripes), 1 = Richard Poles, 2 = Martin Mulloy. Their faces are invented
def gi(i,loc=(0,0,0),rot=0,gun=True,hat='m1'): return lib('davis').soldier(loc,rot,i,hat,gun)
def man(w,loc=(0,0,0),rot=0,gun=False,hat='m1'):
    J=fig(('#77714a','#6f6843','#7f7850')[w],('#6a6442','#625b3b','#6a6442')[w],('#d39a72','#dfac86','#e6b792')[w],('#2b2018','#6b4426','#b08a4e')[w],loc=loc,rot=rot,hatcol=('#77714a','#6f6843','#7f7850')[w],h=(1.80,1.75,1.71)[w])
    if hat: helmet(J['head'],hat)
    b=J['body']; [box((.045,.02,.50),mat(TAN),b,(sx*.10,.145,.24),(.06,0,0)) for sx in (1,-1)]; loft([ring_z(-.06,.20,.155),ring_z(.01,.20,.155)],mat(TAN),None,b); [box((.085,.06,.10),mat('#948a62'),b,(sx*(.07+.10*k),.15-.03*k,-.03)) for sx in (1,-1) for k in (0,1)]
    if w==0:
        for sx,a in ((1,'armR'),(-1,'armL')): [obj('chev',[(sx*.071,-.05,-.13-.035*k),(sx*.074,0,-.10-.035*k),(sx*.071,.05,-.13-.035*k),(sx*.071,.05,-.147-.035*k),(sx*.074,0,-.117-.035*k),(sx*.071,-.05,-.147-.035*k)],[(0,1,4,5),(1,2,3,4)],mat('#e0d6a8'),None,J[a]) for k in range(3)]
    if gun: J['gun']=rifle(J['body'],(.02,.24,.22),(.1,-.5,1.1)); reach(J,'R',(.16,.2,.14)); reach(J,'L',(-.12,.24,.30),wrist=.29)
    return J
def perch(J,par,x,y,z,rot=pi,ph=0,k=1.0):   # sitting on an edge, legs over the side, swaying with the ride
    J['root'].parent=par; q=J['root'].scale[0]; J['root'].location=(x,y,z+.10-.93*q); J['root'].rotation_euler=(0,0,rot); pose(J,legL=1.42,legR=1.36,shinL=-1.20,shinR=-1.05)
    on(J['body'],lambda t:setattr(J['body'],'rotation_euler',(-.10+k*.025*math.sin(t*5.3+ph),k*.05*math.sin(t*3.1+ph*.7),0))); on(J['head'],lambda t:setattr(J['head'],'rotation_euler',(.06,0,.14*math.sin(t*.9+ph*2)))); return J
TX=(.72,0,-.72)   # seen from behind the tank: Leonard on the left of the picture, Martin on the right
def trio(par,hands=True):
    M=[]
    for w in (0,1,2):
        J=man(w,gun=False); perch(J,par,-TX[w],-2.52,1.88,pi,w*1.7)
        r=rifle(J['body'],(.0,.30,.02),(0,0,0)); r.rotation_euler=((.12,.0,1.62) if w!=1 else (1.25,0,.15)); r.location=(-.05,.34,.02) if w!=1 else (.10,.36,-.02)
        if w!=1: reach(J,'R',(.20,.34,.03)); reach(J,'L',(-.22,.34,.03))
        else: reach(J,'R',(.13,.36,.16)); reach(J,'L',(-.27,-.02,-.05))
        M.append(J)
    return M
def others(par,n=4):
    A=[]
    for i,(x,y,r) in enumerate(((.95,-1.30,-pi/2),(-.95,-1.30,pi/2))[:n]): J=gi(i+3,gun=True); perch(J,par,x,y,1.94,r,i+3); A.append(J)
    for i,(x,y) in enumerate(((-.38,-1.62),(.42,-1.55))[:max(0,n-2)]):
        J=gi(i+5,gun=False); J['root'].parent=par; kneel(J,1.94,-.25); J['root'].location=(x,y,1.94-.42); reach(J,'R',(.18,.50,.42)); reach(J,'L',(-.18,.50,.42)); A.append(J)
    return A
def rear(h):   # doors, exhaust and tail lamps on the back plate
    D,K,L=mat('#55542f'),mat('#2b2a26'),mat('#7a784a'); [box((.60,.03,.44),D,h,(sx*.33,-2.775,1.42),(-.13,0,0)) for sx in (1,-1)]; [box((.04,.05,.10),L,h,(sx*.10,-2.80,1.42)) for sx in (1,-1)]; [tube((sx*.45,-2.50,.98),(sx*.45,-2.72,.90),.07,.07,K,h,8) for sx in (1,-1)]; [box((.10,.05,.07),K,h,(sx*1.12,-2.80,1.58)) for sx in (1,-1)]; box((.16,.14,.10),K,h,(0,-2.55,.62)); [tube((sx*.9,-2.80,1.20),(sx*.9,-2.86,1.20),.05,.05,L,h,7) for sx in (1,-1)]
def drive(f,x=0,yaw=0,seed=0,**k):   # a Sherman that rolls f(t) metres along its nose
    J=sherman(f,**{**dict(stow=False),**k}); rear(J['hull']); d=V((-math.sin(yaw),math.cos(yaw),0)); J['root'].rotation_euler=(0,0,yaw); x=V(x) if isinstance(x,(tuple,V)) else V((x,0,0)); sp=lambda t:min(1,abs(f(t+.02)-f(t-.02))/.04/2.5)
    on(J['root'],lambda t:setattr(J['root'],'location',x+d*f(t))); on(J['hull'],lambda t:(setattr(J['hull'],'rotation_euler',(.014*noise.noise(V((t*2.6,seed,1)))*2*sp(t)+k.get('pitch',lambda t:0)(t) if 0 else .028*noise.noise(V((t*2.6,seed,1)))*sp(t),.020*noise.noise(V((t*2.1,seed,5)))*sp(t),0)),setattr(J['hull'],'location',(0,0,.03*noise.noise(V((t*6,seed,9)))*sp(t))))); return J
# ---------------------------------------------------------------- the wood: tall grey beeches in first leaf, a few dark spruces, last year's leaves on the ground
def treekit(seed=1,n=5,spruce=2,low=0):
    K=[]
    for q in range(n):
        rd=random.Random(seed*50+q); B=Batch(); h=rd.uniform(15,19); lx,ly=rd.uniform(-.5,.5),rd.uniform(-.5,.5); c=BARK[q%3]; B.tube((0,0,-.3),(lx*.4,ly*.4,h*.45),.24,.17,c,7); B.tube((lx*.4,ly*.4,h*.45),(lx,ly,h*.85),.17,.06,c,6)
        for i in range(8):
            a=i*2.4+rd.uniform(-.4,.4); z=h*rd.uniform(.38,.80); r=rd.uniform(1.6,3.6)*(1.2-z/h*.6); p=V((lx*z/h,ly*z/h,z)); e=p+V((math.cos(a)*r,math.sin(a)*r,rd.uniform(.9,2.2))); B.tube(p,e,.06,.02,c,4)
            for j in range(2): B.blob(e+V((rd.uniform(-.8,.8),rd.uniform(-.8,.8),rd.uniform(-.3,.5))),rd.uniform(.55,1.15),rd.choice(LEAF),rd,.5)
        B.blob((lx,ly,h*.92),1.3,rd.choice(LEAF),rd,.7); K.append(B.done(name='beech'))
    for q in range(spruce):
        rd=random.Random(seed*70+q); B=Batch(); h=rd.uniform(11,15); B.tube((0,0,-.3),(0,0,h*.9),.16,.05,'#5e4c3c',5)
        for i in range(7):
            z0=h*(.12+.12*i); r=h*(.17-.019*i); m=8; c=PINE[i%3]; vs=[(r*rd.uniform(.85,1.12)*math.cos(2*pi*j/m),r*rd.uniform(.85,1.12)*math.sin(2*pi*j/m),z0) for j in range(m)]+[(0,0,z0+h*.20)]; B.add(vs,[(j,(j+1)%m,m) for j in range(m)]+[tuple(range(m-1,-1,-1))],c)
        K.append(B.done(name='spruce'))
    return K
def hz(x,y,w=3.0,k=.16,top=9): a=max(0,abs(x)-w); return min(top,k*a+.010*a*a)+.25*noise.noise(V((x*.22,y*.22,3)))*min(1,a)
def wood(look=SPRING,seed=2,n=150,track=1.9,yr=(-8,95),xr=34,clear=3.4,skip=None,leaves=2600,z=hz,spr=.22,far=True,twigs=True,near=None):
    s=reset(look); near=near or (lambda x,y:False); G=lib('nadal').ground(230,lambda x,y:z(x,y)-.02,DUFF,76,seed,(0,70),.3); rd=random.Random(seed); K=treekit(seed); P=[]
    while len(P)<n:
        x,y=rd.uniform(-xr,xr),rd.uniform(*yr)
        if abs(x)<clear or (skip and skip(x,y)) or any((x-a)**2+(y-b)**2<5.5 for _,(a,b,_z),_r,_s in P[-60:]): continue
        P.append((5+rd.randrange(2) if rd.random()<spr and abs(x)>5 else rd.randrange(5),(x,y,z(x,y)),(0,0,rd.uniform(0,6.28)),rd.uniform(.8,1.15)))
    scatter(kit(*K),P,'trees')
    if track: quads([((.08*math.sin(i*1.3),i*1.9-14,.035+.003*(i%2)),(track+.15*math.sin(i*2.1),0,0),(0,1.05,0)) for i in range(70)],mat(ROADC)); [quads([((sx*1.1+.03*math.sin(i),i*1.9-14,.048+.003*(i%2)),(.24,0,0),(0,1.0,0)) for i in range(70)],mat('#8f7450')) for sx in (1,-1)]
    zz=lambda x,y:z(x,y)+.01; litter('leaves',leaves,(-13,13),(yr[0],42),zz,seed,lambda x,y:abs(x)<track*.95 or (skip and skip(x,y)),1.5,('#b5803f','#9a6a38','#c49a54','#8a6a40')); litter('tufts',int(leaves*.55),(-13,13),(yr[0],42),zz,seed+1,lambda x,y:abs(x)<track or near(x,y),1.1,('#93b048','#a6c058','#7f9c42'))
    if twigs: litter('branches',150,(-12,12),(yr[0],36),zz,seed+2,lambda x,y:abs(x)<track+.4 or near(x,y))
    litter('stones',140,(-10,10),(yr[0],36),zz,seed+3,lambda x,y:abs(x)<track or near(x,y),1.3,('#9a9686','#87836f','#aaa694')); far and ridge(190,46,'#a9bd78',seed,900,80,0,-4); return s
def V3(): return 3.0
def behind(s,t,v=3.0,y0=-7.3,x=.30,z=2.55,tz=2.02,lens=31,dx=0): aim(s.camera,V((x+dx,y0+v*t,z))+shake(t,.035,4),V((.0,-2.5+v*t,tz)),lens,.006*math.sin(t*2.1))
def rolling(look=SPRING,seed=2,n=150,y0=0,v=3.0,k=4): s=wood(look,seed,n,yr=(-16,90)); J=drive(lambda t:v*t,(0,y0,0),0,1); M=trio(J['hull']); others(J['hull'],k); return s,J,M
def dustbehind(y0,v,seed=1,n=5,z=.2): [soft((sx*1.1,y0-2.8+v*(.35*k),z),.35*k-.5,18,.8,.7,a=.09,seed=seed+k*3+(sx>0),life=(.9,1.7),size=(.05,.20),cols=('#d8c69a','#cbb688','#e2d2a8','#c2ac7c')) for k in range(n) for sx in (1,-1)]
# ================================================================ the shots
def s01():   # three men on the back of a tank
    s,J,M=rolling(); dustbehind(0,3.0,1,5); motes(40,((-3,3),(-6,6),(.5,4)),3,(.004,.010)); return lambda t:behind(s,t,y0=-9.3+.35*t,x=.7-.2*t,z=2.35,tz=1.75)
def s01b():   # it passes close, through the light
    s=wood(GLADE,5,150,yr=(-12,80)); J=drive(lambda t:3.4*t,(0,9.5,0),pi,2); trio(J['hull']); others(J['hull'],4); [on(J['turret'],lambda t:setattr(J['turret'],'rotation_euler',(0,0,.10*math.sin(t*.9))))]; motes(50,((-3,3),(1,10),(.3,4)),4,(.004,.012))
    return lambda t:aim(s.camera,V((-3.1,.2,.75))+shake(t,.05*ease(t/1.2),9),V((-.5+.1*t,9.5-2.2*t,1.95)),30,-.02)
def s02():   # along the row: left, middle, right
    s,J,M=rolling(SPRING,7); k=lambda t:ease((t-.15)/2.3); dustbehind(0,3.0,4,7)
    return lambda t:aim(s.camera,V((-1.05+2.1*k(t),-5.75+3.0*t,2.72))+shake(t,.025,4),V((-.62+1.24*k(t),-2.5+3.0*t,2.32)),30,0)
def s03():   # from inside the trees
    s=wood(SHADE,9,190,clear=2.9,skip=lambda x,y:(-9<x<-2.6 and -1<y<8.5 and abs(x+5.2+(y-1)*.0)<1.9)); J=drive(lambda t:2.6*t,(0,4.5,0),0,3); trio(J['hull']); others(J['hull'],4)
    B=Batch(); rd=random.Random(3)
    for x,y,r in ((-8.3,9.6,.20),): B.tube((x,y,0),(x+.2,y,14),r,r*.7,'#4f4a40',9)
    for i in range(16): a=V((-9.6+rd.uniform(-.2,1.9),4.6+rd.uniform(-.3,1.2),.9)); e=a+V((rd.uniform(-.5,.5),rd.uniform(-.3,.3),rd.uniform(.5,1.1))); B.tube(a-V((0,0,.6)),e,.012,.005,'#5a4c38',4); B.blob(e,rd.uniform(.05,.11),rd.choice(LEAF),rd,.5)
    B.done(name='edge'); return lambda t:aim(s.camera,V((-10.6+.25*t,2.6+.3*t,2.5)),V((-.6,6.0+1.5*t,1.55)),31,.01)
def camp(look=TEXAS,seed=4,huts=True):
    s=reset(look); terrain(340,80,.3,14,('#c9b071','#bda366','#d4bd80'),(0,100,-.15),seed); litter('tufts',2600,(-17,17),(-34,46),seed=seed,skip=lambda x,y:abs(x)<2.6 and -1<y<10,cols=('#b8a858','#a89a50','#c8b868')); litter('stones',500,(-14,14),(-26,34),seed=seed+2,skip=lambda x,y:abs(x)<3.4 and -1<y<10,cols=('#c8b48c','#b4a078','#d4c29c'))
    rd=random.Random(seed); [tree((x,y,-.2),h,i+5,('#6f8a4a','#7f9a56','#5f7a42')) for i,(x,y,h) in enumerate(((-12,24,5),(13,28,6),(-20,38,6),(21,42,7),(-6,52,6),(8,56,6),(28,60,7)))]
    if huts: [lib('davis').wood_barracks((x,44+(i%2)*4,0),0,20) for i,x in enumerate((-25,0,25))]; [lib('davis').wood_barracks((x,-34-(i%2)*4,0),pi,20) for i,x in enumerate((-25,0,25))]; [tree((x,y,-.2),6,i+20,('#6f8a4a','#7f9a56','#5f7a42')) for i,(x,y) in enumerate(((-9,-20),(10,-24),(17,-15),(-20,-26)))]
    return s
def s04():   # three young men, one line
    s=camp(); M=[man(w,(-TX[w]*-1.02 if 0 else (-.86,0,.86)[w],4.3+(.05,0,.08)[w],0),pi+(.10,0,-.10)[w],False) for w in (0,1,2)]
    for w,J in enumerate(M):
        pose(J,armL=.04,armR=.04,foreL=.14,foreR=.14); t0=.05+.82*w; on(J['head'],lambda t,J=J,w=w,t0=t0:setattr(J['head'],'rotation_euler',(.04+.10*ease((t-t0)/.22)-.10*ease((t-t0-.35)/.3),0,(.16,0,-.16)[w]*(1-ease((t-t0)/.3))+.03*math.sin(t*1.5+w)))); on(J['body'],lambda t,J=J,w=w:setattr(J['body'],'location',(0,0,.95+.004*math.sin(t*2+w))))
    tube((2.6,13,0),(2.6,13,8),.05,.035,mat('#efe8d8'),None,6); flag_us(None,(2.6,13,5.6),2.4,1.3); k=lambda t:ease(t/2.5); return lambda t:aim(s.camera,V((-.60+1.2*k(t),.55-.0*t,1.42)),V((-.22+.44*k(t),4.3,1.34)),33,0)
def mortar(loc=(0,0,0),rot=0,el=1.15):   # US 60 mm: base plate, tube, two legs. Fires toward +Y
    e=empty('mortar',None,loc,(0,0,rot)); G,K=mat('#5f6442@metal'),mat('#2e2f2c'); box((.34,.28,.035),G,e,(0,-.02,.02)); d=V((0,math.cos(el),math.sin(el))); a=V((0,-.02,.06)); tube(a,a+d*.73,.040,.038,G,e,10); tube(a+d*.70,a+d*.74,.046,.046,K,e,10); tube(a,a+d*.05,.055,.055,K,e,8); c=a+d*.50; [tube(c,(sx*.24,.42,0),.013,.011,G,e,5) for sx in (1,-1)]; box((.30,.05,.04),K,e,tuple(c)); box((.05,.05,.09),K,e,(-.11,c.y-.03,c.z+.05)); return e,a+d*.75,d
def squad(s,y=4.6,fire=.9):
    e,p,d=mortar((0,y,0)); M=[]
    for w,(x,yy,r) in enumerate(((-.66,y-.25,-1.0),(.10,y-.80,0),(.70,y-.10,1.25))):
        J=man(w,(x,yy,0),r); kneel(J,0,-.30); M.append(J)
    for i,(x,yy,r) in enumerate(((1.55,y-1.15,.35),(-1.55,y-1.05,-.35))): J=gi(i+4,(x,yy,0),r,False); kneel(J,0,-.25); reach(J,'R',(.14,.34,-.02)); reach(J,'L',(-.14,.34,-.02)); M.append(J); box((.5,.26,.20),mat('#6a6a42@wood'),None,(x-.55*(1 if x>0 else -1),yy+.1,.10)); [tube((x-.55*(1 if x>0 else -1)+.10*q,yy+.0,.24),(x-.55*(1 if x>0 else -1)+.10*q,yy+.22,.24),.03,.022,mat('#8a7a3a'),None,7) for q in (-1,0,1)]
    return e,p+V((0,y,0)),d,M
def s05():   # drill: five men and one short tube
    s=camp({**TEXAS,'sun':(-.50,.50,.60)},6,True); e,p,d,M=squad(s); A,R,B=M[:3]; sh=tube((0,-.11,0),(0,.11,0),.030,.018,mat('#b8a040'),None,8); [box((.07,.004,.05),mat('#8a7a3a'),sh,(0,-.10,0),(0,r,0)) for r in (0,pi/2)]
    reach(A,'L',(-.10,.44,.26)); reach(A,'R',(.14,.48,.30)); q=lambda t:ease((t-.25)/.75)
    def fn(t): m=V((.62,4.35,.62)).lerp(p+d*.13,q(t))+V((0,0,.16*math.sin(pi*q(t)))); sh.location=m; sh.rotation_mode='QUATERNION'; sh.rotation_quaternion=(-d).to_track_quat('Y','Z'); bpy.context.view_layer.update(); h=B['body'].matrix_world.inverted()@m; reach(B,'R',h+V((.02,-.02,.03)),(1,-.3,-.6)); reach(B,'L',(-.14,.36,.10))
    on(sh,fn); join(B,lambda t:None); reach(R,'R',(.16,.40,.24)); reach(R,'L',(-.16,.40,.24)); return lambda t:aim(s.camera,V((-1.75+.35*t,8.0-.15*t,1.35)),V((.02,4.3,.56)),33,.01)
def s05b():   # and it fires
    h=.42; s=camp({**TEXAS,'sun':(-.55,.40,.50)},8,True); e,p,d,M=squad(s); C=M[:3]
    for w,J in enumerate(C): 
        reach(J,'R',(.15,.10,.70),(1,-.2,-.1)); reach(J,'L',(-.15,.10,.70),(-1,-.2,-.1)); on(J['body'],lambda t,J=J,w=w:setattr(J['body'],'rotation_euler',(-.42+.10*ease((t-h-.25)/.4)-.06*math.exp(-max(0,t-h)*7)*(t>=h),0,0)))
    for J in M[3:]: reach(J,'R',(.15,.10,.70),(1,-.2,-.1)); reach(J,'L',(-.15,.10,.70),(-1,-.2,-.1))
    flare(tuple(p),h,.75,tuple(d),16,3,.08); soft(tuple(p),h,16,.9,1.3,seed=3,life=(.7,1.4),size=(.08,.28),cols=('#efe6d4','#e2d8c4','#f6f0e0','#d4cab6')); soft((0,4.7,.08),h,16,1.6,.5,seed=7,life=(.6,1.2),size=(.08,.24),cols=('#dcc490','#cfb47e','#e8d4a4','#c4a870'))
    o=tube((0,-.11,0),(0,.11,0),.035,.02,mat('#b8a040'),None,6); o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Y','Z'); on(o,lambda t:setattr(o,'location',p+d*26*(t-h) if h<t else (0,0,-9))); return lambda t:aim(s.camera,V((1.9-.15*t,8.4,.95))+shake(t,.05*math.exp(-max(0,t-h)*6)*(t>=h),13),V((.0,4.4,1.10)),31,-.01)
def s07():   # the harbour
    s=reset(PORT); lib('davis').sea(2400,60,.5,15,('#5b8096','#678da2','#4f7488'),(0,800,-2.2)); lib('davis').ship(20,300,1.25,8,600,True); rd=random.Random(4); B=Batch()
    def bx(x,y,z,a,b,c,col): B.add([(x+i*a/2,y+j*b/2,z+k*c/2) for k in (-1,1) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],col)
    bx(0,8,-1.4,60,22,2.8,'#9a948a@block'); bx(-26,70,-1.2,24,90,3,'#8c877e@block'); [bx(-34+rd.uniform(-3,3),32+i*9,3+h/2,8,8,h,('#b8a68c','#a8988a','#c4b298')[i%3]) for i,h in enumerate((7,4,9,3,8,5,10,6))]
    for i in range(7): x=6+rd.uniform(-1,24); y=40+rd.uniform(0,70); B.tube((x,y,-3),(x+rd.uniform(-4,4),y+2,rd.uniform(2,8)),.35,.3,'#5a4a42',6)   # wrecked masts and pilings
    B.done(name='port'); M=[man(w,(0,0,0),0,True) for w in (0,1,2)]
    for w,J in enumerate(M): go(J,lambda t,w=w:((-.85,0,.85)[w],6.4+.2*(w%2)+.75*t,0),4.4,w*1.2,True,.32); box((.38,.20,.46),mat('#7a7650'),J['body'],(0,-.27,.26)); tube((-.24,-.27,.52),(.24,-.27,.52),.09,.09,mat('#8c865c'),J['body'],8)
    lib('davis').gulls((-4,34,9),6,2,(2,.5,.1)); return lambda t:aim(s.camera,V((.35-.1*t,1.7+.4*t,1.45+.15*t)),V((.1,26,3.6)),32,0)
def s07b():   # down the gangplank, three in front
    s=reset({**PORT,'sun':(-.45,-.62,.48),'fogd':200}); box((40,40,.2),mat('#a39c90@block'),None,(0,8,-.1)); lib('davis').sea(1600,40,.5,15,('#5b8096','#678da2','#4f7488'),(0,830,-2.4)); S_=box((60,6,16),mat('#6d7a86'),None,(0,30,6)); box((60,6.2,.5),mat('#58646f'),None,(0,30,9)); [noshade(disc(None,(x,26.95,7.2),(0,-1,0),.28,mat('#2c3640'),10)) for x in range(-20,21,3)]
    a,b=V((0,26.9,4.6)),V((0,11,.05)); g=empty('gang'); d=b-a; obj('plank',[(-1.0,a.y,a.z),(1.0,a.y,a.z),(1.0,b.y,b.z),(-1.0,b.y,b.z)],[(0,1,2,3)],mat('#9a8260@wood')); [tube((sx,a.y,a.z+1),(sx,b.y,b.z+1),.03,.03,mat('#d8d2c4'),None,5) for sx in (-1.05,1.05)]; [tube((sx,a.y+d.y*q,a.z+d.z*q),(sx,a.y+d.y*q,a.z+d.z*q+1),.025,.025,mat('#d8d2c4'),None,4) for sx in (-1.05,1.05) for q in (0,.2,.4,.6,.8,1)]
    zz=lambda y:0 if y<11 else (y-11)/15.9*4.6
    for w in (0,1,2): J=man(w,(0,0,0),pi,True); go(J,lambda t,w=w:((-.86,0,.86)[w],8.0+(.1,0,.2)[w]-1.25*t,0),5.0,w*1.4,True,.38); J['root'].rotation_euler=(0,0,pi); [tube((-.24,-.20,.55),(.24,-.20,.55),.10,.10,mat('#8c865c'),J['body'],8)]
    for i in range(10): y=11.2+1.3*i; J=gi(i+3,(0,0,0),pi); go(J,lambda t,i=i,y=y:((-.45,.45)[i%2],y-1.15*t,zz(y-1.15*t)),4.8,i*1.1,True,.36); J['root'].rotation_euler=(0,0,pi)
    return lambda t:aim(s.camera,V((-.30+.15*t,2.3-.75*t,1.30)),V((0,8,1.52)),33,0)
def raft(par=None):   # US plywood assault boat, square stern, blunt bow toward +Y, 4.9 m
    e=empty('raft',par); G,I_=mat('#6a7048'),mat('#8a8458@wood'); sec=lambda y,w,z0,z1:[(-w,y,z1),(-w*.72,y,z0),(w*.72,y,z0),(w,y,z1)]
    S=[sec(-2.45,.72,-.18,.42),sec(-.8,.80,-.20,.40),sec(1.2,.78,-.18,.44),sec(2.1,.58,-.02,.56),sec(2.45,.36,.22,.64)]; vs=[p for q in S for p in q]; fs=[(4*i+j,4*i+j+1,4*i+j+5,4*i+j+4) for i in range(4) for j in range(3)]+[(0,1,2,3),(16,17,18,19)]; obj('hullb',vs,fs,G,None,e); obj('hulli',[(x*.95,y*.98,z+.03) for x,y,z in vs],fs,I_,None,e); [tube((sx*a[3][0],a[3][1],a[3][2]),(sx*b[3][0],b[3][1],b[3][2]),.03,.03,I_,e,5) for a,b in zip(S,S[1:]) for sx in (1,-1)]; return e
def s08():   # before dawn: too much water, going too fast
    s=reset(NIGHT); C=lib('craig'); C.swell(('#54698e','#5f7599','#485c80'),a=.26,lam=1.0,S=170,k=.07,n=120,loc=(0,66),chop=.6); quads([((0,300,-.25),(600,0,0),(0,200,0))],mat('#54698e')); ridge(118,9,'#3f4f6c',4,700,40,0,-2); [lib('fike').bare_tree(x,104+(i*7)%9,8+i%4,i) for i,x in enumerate(range(-36,40,7))]; A_=(.26,1.0)
    for i,(x,y) in enumerate(((0,6.2),(-5.2,13),(5.6,17),(-10,24),(1.5,28),(11,33))):
        b=raft()
        for j in range(8 if i else 6):
            x_,y_=(-.44,.44)[j%2],1.35-.95*(j//2)
            J=man((0,2)[j-2] if j in(2,3) else 1,(x_,y_,0),0) if (i==0 and j in(2,3,4)) else gi(j+i,(x_,y_,0),0,False); J['root'].parent=b; kneel(J,-.16,-.30); J['root'].location=(x_,y_,-.16-.42); sx=1 if x_>0 else -1; pd=tube((0,0,0),(0,0,-1.25),.018,.018,mat('#9a7a50'),J['body'],5); bl=box((.16,.02,.42),mat('#9a7a50'),pd,(0,0,-1.35))
            def fn(t,J=J,pd=pd,sx=sx,j=j,i=i): a=math.sin(t*5.2+i+.2*(j//2)); pose(J,body=(-.32-.14*a,0,0)); pd.location=(sx*.30,.42+.12*a,.46); pd.rotation_euler=(.55*a,sx*-.32,0); reach(J,'R' if sx>0 else 'L',(sx*.36,.42+.06*a,.10)); reach(J,'L' if sx>0 else 'R',(sx*.22,.42+.11*a,.46),(-sx,-.3,-.3))
            join(J,fn); on(pd,lambda t:None)
        def mv(t,b=b,x=x,y=y): p=V((x+.9*t,y+1.0*t,0)); z=lambda u,v:float(C.H(p.x+u,p.y+v,t,*A_)); b.location=(p.x,p.y,z(0,0)+.10); b.rotation_euler=(.6*(z(0,1.5)-z(0,-1.5))/3,-.6*(z(.8,0)-z(-.8,0))/1.6,-.22)
        on(b,mv); [(lambda o,q,ph:on(o,lambda t:(setattr(o,'location',(x+.9*t+q*(1+.5*((t*1.4+ph)%1)),y+1.0*t+1.6-2.6*((t*1.4+ph)%1),.10)),setattr(o,'scale',(.20*(1-((t*1.4+ph)%1))+.03,.30,.06)))))(noshade(ico(1,mat('#c4d2e8'),None,sub=1,jit=.3,seed=k)),(.95 if k%2 else -.95),k*.17) for k in range(8)] if i<3 else None
    return lambda t:aim(s.camera,V((-2.6+.9*t,.2+.9*t,2.35))+V((0,0,.10*math.sin(t*2))),V((.5+.9*t,8.5+t,.55)),33,.04*math.sin(t*1.7))
def s09():   # the widest river, on a bridge of boats
    s=reset(RHINE); C=lib('craig'); C.swell(('#6f88a8','#7c95b4','#627a9a'),a=.06,lam=1.1,S=1400,k=.05,n=100,loc=(0,120),chop=.4); C.sund((.45,.60,.34),800,26); ridge(330,18,'#9a8f8a',5,1500,90,0,-3); B=Batch(); W,K='#a08660@wood','#5f6a5c'
    def bx(x,y,z,a,b,c,col): B.add([(x+i*a/2,y+j*b/2,z+k*c/2) for k in (-1,1) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],col)
    for i in range(44): y=-4+i*5.2; bx(0,y,.28,9.0,1.9,.75,K); B.tube((-4.5,y,.28),(-5.4,y,.55),.5,.12,K,6); B.tube((4.5,y,.28),(5.4,y,.55),.5,.12,K,6)
    for sx in (-1,1): bx(sx*1.15,108,.82,1.1,232,.16,'#77725c'); bx(sx*1.75,108,1.0,.10,232,.22,'#8a8468')
    bx(0,108,.74,1.4,232,.06,W); B.done(name='bridge'); [lib('durante').casa if 0 else lib('loren-anderson').casa(x,236+i%2*8,.1,('#d8c8b0','#c8b49c')[i%2],9,6) for i,x in enumerate((-34,-20,18,32))]
    for w in (0,1,2): J=man(w,(0,0,0),0,True); go(J,lambda t,w=w:((-.95,0,.95)[w],5.6+(0,.25,.1)[w]+1.2*t,.90 if w!=1 else .78),5.0,w*1.4,True,.38); box((.36,.18,.42),mat('#7a7650'),J['body'],(0,-.26,.26))
    for i in range(12): J=gi(i+2,(0,0,0),0); go(J,lambda t,i=i:((-1.1,1.1)[i%2],10.5+1.7*i+1.2*t,.90),5.0,i*1.3,True,.38)
    return lambda t:aim(s.camera,V((-.25+.15*t,.9+.9*t,2.35+.45*t)),V((.1,26,1.9)),32,0)
def hills(look=SPRING,seed=3):   # from the air
    s=reset({**look,'fogd':620,'ao':2,'beams':.1}); f=lambda x,y:26*noise.noise(V((x*.008+4,y*.0052,1)))+9*noise.noise(V((x*.022,y*.018,5))); r=lambda y:10*math.sin(y*.022)+4*math.sin(y*.05); g=lambda x,y:f(r(y),y)*(1-ease((abs(x-r(y))-8)/40))+f(x,y)*ease((abs(x-r(y))-8)/40)
    lib('nadal').ground(900,g,('#9db85c','#8fac52','#aec268'),130,seed,(0,330),.3); rd=random.Random(seed); K=treekit(seed,4,3); P=[]
    while len(P)<5200:
        x,y=rd.uniform(-190,190),rd.uniform(10,620)
        if abs(x-r(y))<7 or noise.noise(V((x*.016,y*.016,9)))<-.24: continue
        P.append((4+rd.randrange(3) if rd.random()<.3 else rd.randrange(4),(x,y,g(x,y)-.5),(0,0,rd.uniform(0,6.28)),rd.uniform(.65,1.05)))
    scatter(kit(*K),P,'trees'); quads([((r(y),y,g(r(y),y)+.55),(2.6,0,.0),(r(y+3)-r(y),3.2,g(r(y+3),y+3)-g(r(y),y))) for y in range(0,600,5)],mat('#cdb488')); return s,r,g
def s10():   # green hills, one pale track
    s,r,g=hills({**SPRING,'sun':(-.60,.30,.50)}); ridge(760,120,'#9db49a',4,2600,200,0,-20); ridge(980,190,'#b4c4b8',8,3000,240,0,-20)
    for i,y in enumerate((118,136,154)):
        J=sherman(lambda t:4*t,stow=True); J['root'].scale=(1.5,)*3; on(J['root'],lambda t,J=J,y=y:(setattr(J['root'],'location',(r(y+5*t),y+5*t,g(r(y+5*t),y+5*t)+.6)),setattr(J['root'],'rotation_euler',(0,0,-math.atan(r(y+5*t+1)-r(y+5*t))))))
    [lib('anderson-james').bird(lambda t,i=i:(-14+5*t+i*3,70+i*6,48+i),i,1.0) for i in range(3)]; return lambda t:aim(s.camera,V((-12+4*t,14+9*t,66-2*t)),V((4,165+6*t,14)),33,.02-.01*t)
def s10b():   # uphill between the trunks
    zz=lambda x,y:hz(x,y,60)+.0+max(0,(y-4)*.10)+.22*noise.noise(V((x*.3,y*.3,2))); s=wood(GLADE,11,150,0,(-6,70),26,1.3,None,2800,zz,.15,False)
    for i,(x,y) in enumerate(((-.95,5.0),(.1,6.4),(1.15,5.5),(-2.6,9.5),(2.9,10.5),(-.4,12.5),(1.6,15))):
        J=man(i,(0,0,0),0,True) if i<3 else gi(i,(0,0,0),0); go(J,lambda t,x=x,y=y:(x,y+.95*t,zz(x,y+.95*t)),4.5,i*1.3,True,.36); on(J['head'],lambda t,J=J,i=i:setattr(J['head'],'rotation_euler',(.06,0,.5*math.sin(t*1.5+i*1.9))))
    motes(50,((-3,3),(1,10),(.4,4)),4,(.004,.010)); return lambda t:aim(s.camera,V((-.2+.15*t,.9+.7*t,1.55+zz(0,1))),V((.15,14,3.35)),32,0)
def log_(x0,x1,y,z=.24,r=.24): B=Batch(); B.tube((x0,y,z),(x1,y+.15,z+.05),r,r*.9,'#6f6353',9); [B.tube((x,y+.07,z),(x+.2*s_,y+.1+s_*.3,z+.5),.05,.02,'#6f6353',5) for x,s_ in ((x0+.5,1),(x1-.6,-1))]; [B.add([(x,y+.15*math.cos(a)+(0 if x<x0+.5 else .15),z+(r if x<x0+.5 else r*.9)*math.sin(a)) for a in [2*pi*k/9 for k in range(9)]],[tuple(range(9))],'#c4a678') for x in (x0-.005,x1+.005)]; B.done(name='log')
def s11():   # a rest: three on a log
    s=wood({**SPRING,'sun':(-.40,-.55,.62)},13,130,0,(-4,70),26,3.2,None,2600,lambda x,y:hz(x,y,8,.10),.2,True,near=lambda x,y:abs(x)<2.2 and y<4.6); log_(-1.75,1.8,4.75)
    for w in (0,1,2):
        J=man(w,(0,0,0),pi,False,'m1' if w!=1 else None); q=J['root'].scale[0]; J['root'].location=((-.92,0,.92)[w],4.72,.55-.93*q); pose(J,legL=1.30,legR=1.42,shinL=-1.15,shinR=-1.30); 
        if w==0: reach(J,'R',(.10,.34,.14)); reach(J,'L',(-.10,.34,.14)); box((.16,.02,.11),mat('#e8dcc0'),J['body'],(0,.38,.16),(-.5,0,0)); on(J['head'],lambda t,J=J:setattr(J['head'],'rotation_euler',(-.35,0,.05*math.sin(t))))
        if w==1:
            c=lib('kaczmarek').canteen(J['body'],1.15)
            def fn(t,J=J,c=c): k=ease((t-.15)/.5)*(1-ease((t-1.55)/.4)); h=V((.12,.32,.10)).lerp(V((.05,.26,.72)),k); c.location=h+V((-.02,0,.05)); c.rotation_euler=(.9*k,0,0); reach(J,'R',h,(1,-.2,-.5)); reach(J,'L',(-.20,.36,.02)); J['head'].rotation_euler=(.30*k,0,0)
            on(J['body'],lambda t:None); join(J,fn); on(c,lambda t:None); hd=empty('hh',None,(.46,4.05,.20)); helmet(hd,'m1',0,1.0); hd.rotation_euler=(0,0,.5); hd.rotation_euler=(.1,.1,.5)
        if w==2: reach(J,'R',(.20,.30,.04)); reach(J,'L',(-.20,.30,.04)); on(J['head'],lambda t,J=J:setattr(J['head'],'rotation_euler',(.06,0,.55*ease((t-.4)/.5)-.1)))
        r=rifle(None,((-1.35,.45,1.38)[w],4.55,.32),(1.25,0,.1)); 
    motes(30,((-2,2),(1,6),(.3,3)),5,(.004,.009)); return lambda t:aim(s.camera,V((-.35+.18*t,.85-.05*t,1.28)),V((-.05,4.7,1.02)),33,0)
def s11b():   # up through the first leaves, and they walk on
    zz=lambda x,y:hz(x,y,5,.12); s=wood(GLADE,15,160,1.2,(-6,80),28,2.4,None,2600,zz,.15,True)
    for w in (0,1,2): J=man(w,(0,0,0),0,True); go(J,lambda t,w=w:((-.95,0,.95)[w],6.4+(0,.3,.1)[w]+1.05*t,.04),4.7,w*1.5,True,.38)
    k=lambda t:ease(t/1.3); return lambda t:aim(s.camera,V((.1,1.4+.6*t,1.5)),V((.0,13,7.5-5.6*k(t))),31,0)
def jer(loc,rot=0,gun=True):
    J=fig('#6f7460','#676b58','#d9a98a','#8a6a42',None,'#6f7460',loc=loc,rot=rot,h=1.78); helmet(J['head'],'stahl')
    if gun: J['gun']=rifle(J['body'],(.02,.24,.22),(.1,-.5,1.1)); reach(J,'R',(.16,.2,.14)); reach(J,'L',(-.12,.24,.30),wrist=.29)
    return J
def s12():   # from behind them
    s=wood({**SHADE,'sun':(.30,.70,.48)},17,170,1.9,(-4,80),28,2.6,lambda x,y:-3.4<x<2.6 and y<7.5,2800,lambda x,y:hz(x,y,9,.10),.25,False); log_(-2.1,1.4,3.45,.30,.30)
    for i,(x,r) in enumerate(((-.95,-.06),(.12,.10))):
        J=jer((x,2.55,0),r,False); kneel(J,0,-.42); J['root'].location=(x,2.55,-.50); reach(J,'R',(.16,.50,.34)); reach(J,'L',(-.06,.56,.40)); g=rifle(J['body'],(.08,.60,.40),(.42,0,0)); on(J['head'],lambda t,J=J,i=i:setattr(J['head'],'rotation_euler',(.34,0,.25*math.sin(t*1.1+i*2.2))))
    B=Batch(); rd=random.Random(6)
    for i in range(34): a=V((rd.uniform(-2.2,1.7),3.6+rd.uniform(0,.5),.3)); e=a+V((rd.uniform(-.25,.25),rd.uniform(-.1,.2),rd.uniform(.25,.60))); B.tube(a,e,.010,.005,'#6a5a40',4); [B.blob(e+V((rd.uniform(-.12,.12),0,rd.uniform(-.1,.1))),rd.uniform(.04,.08),rd.choice(LEAF),rd,.5) for _ in range(2)]
    B.done(name='bush'); motes(40,((-2,2),(3,12),(.4,4)),8,(.005,.012)); return lambda t:aim(s.camera,V((-.55+.16*t,.0+.10*t,1.42)),V((-.15,9,1.25)),31,0)
def s13():   # straight down on them
    s=wood({**SPRING,'sun':(-.50,-.30,.74),'beams':.15,'fogd':160},19,120,1.9,(-20,60),26,5.0,None,3000,hz,.2,False,True); J=drive(lambda t:2.6*t,(0,0,0),0,4,star=True); trio(J['hull']); others(J['hull'],4); dustbehind(0,2.6,8,6)
    return lambda t:aim(s.camera,V((.9-.25*t,-6.4+2.9*t,9.6-.35*t)),V((.0,-1.75+2.6*t,1.4)),33,.22-.10*t)
def s14():   # a hand up
    s=wood({**SPRING,'sun':(-.60,-.38,.60)},21,140,1.9,(-10,70),28,3.2,lambda x,y:x<-1 and y<6,2400,hz,.2,True); J=drive(lambda t:0,(0,7.2,0),-pi/2+.0,5); h=J['hull']; O=others(h,4)
    A=man(0); A['root'].parent=h; kneel(A,1.93,-.50); A['root'].location=(.55,-1.92,1.93-.42); A['root'].rotation_euler=(0,0,-pi/2-.45); M=man(2); perch(M,h,-.60,-2.45,1.88,pi,3,.3); R=man(1); k=lambda t:ease((t-.45)/1.35)
    def fn(t):
        q=k(t); R['root'].location=V((-2.05+.10*q,5.62+.12*q,.02+.85*q)); R['root'].rotation_euler=(0,0,-.10); pose(R,body=(-.22-.20*q,0,0),legL=.10+1.15*math.sin(pi*min(1,q*1.1)*.9),shinL=-.15-1.15*math.sin(pi*min(1,q*1.1)*.9),legR=.05-.15*q,shinR=-.10-.25*q,head=(.35,0,-.25)); bpy.context.view_layer.update(); w=V((-1.52,6.10,1.86+.30*q)); reach(R,'R',R['body'].matrix_world.inverted()@w,(1,-.2,-.5)); reach(R,'L',(-.20,.42,.46)); reach(A,'L',A['body'].matrix_world.inverted()@(w+V((.05,.02,.05))),(-1,-.2,.2)); reach(A,'R',(.24,.24,.02)); A['head'].rotation_euler=(-.30,0,.2)
    join(R,fn); join(A,lambda t:None); return lambda t:aim(s.camera,V((-3.3+.22*t,1.5+.10*t,1.55)),V((-1.35,6.3,1.62)),32,0)
def s15():   # closer now; the trees go by
    s,J,M=rolling({**GLADE,'sun':(-.52,-.30,.62),'beams':.3},23,170,0,4.2); dustbehind(0,4.2,11,5); return lambda t:aim(s.camera,V((.62-.10*t,-5.9+4.2*t+.18*t,2.35))+shake(t,.05,6),V((.05,-2.5+4.2*t,2.12)),31,.02*math.sin(t*2.6))
def stopf(t,h,v=3.6): return v*min(t,h)+(v/9)*(1-math.exp(-9*max(0,t-h)))
def s15b():   # from the trees on the right of the road
    h=at('s15b',HIT1); s=wood({**SPRING,'sun':(-.45,-.45,.66)},25,150,1.9,(-10,70),28,3.0,lambda x,y:-4.2<x<0 and y<9,2200,hz,.2,True); f=lambda t:stopf(t,h); J=drive(f,(0,12.2,0),pi,6); others(J['hull'],2); [on(J['turret'],lambda t:None)]; on(J['hull'],lambda t:setattr(J['hull'],'rotation_euler',(-.05*math.exp(-max(0,t-h)*5)*math.cos(max(0,t-h)*11)*(t>=h)+.02*noise.noise(V((t*2.6,1,1))),.07*math.exp(-max(0,t-h)*6)*(t>=h),0)))
    p=V((1.38,12.2-f(h)-.6,1.25)); a=V((9.5,13.0,1.5)); d=(p-a); o=box((.13,.45,.13),mat('#4f523c'),None); o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Y','Z'); on(o,lambda t:setattr(o,'location',a.lerp(p,(t-h+.24)/.24) if h-.24<t<h else (0,0,-9)))
    flare(tuple(a),h-.27,1.3,tuple(d.normalized()),16,2,.09); soft(tuple(a),h-.25,16,1.4,.7,seed=2,life=(.7,1.2),size=(.10,.35)); flare(tuple(p),h-.03,2.9,(.75,-.55,.35),34,5,.13); flare(tuple(p),h+.06,1.5,(.4,-.3,1),16,8,.12); lamp(tuple(p+V((.8,-.9,.5))),'#ffb060',45,16,on=lambda t:math.exp(-max(0,t-h)*8)*(t>=h-.03),shadow=False,beam=.5)
    lib('nadal').chunks(tuple(p),h,7,20,8,.07,('#54463a','#4a4a38','#3a3530')); soft(tuple(p),h+.02,34,2.6,2.4,seed=6,life=(.9,1.9),size=(.22,.75),cols=('#5a544e','#6c655c','#4a4642','#7c7468')); soft((0,12.2-f(h),.3),h+.03,26,3.6,1.2,seed=9,life=(.9,1.6),size=(.2,.6),cols=('#c2ac7c','#b09a6c','#d0bc8c','#a48e62'))
    return lambda t:aim(s.camera,V((-2.9,1.5,1.25))+shake(t,.24*math.exp(-max(0,t-h)*5)*(t>=h)+.02,14),V((.55,11.0-1.2*t,1.72)),29,-.02)
def s16():   # falling, and then only leaves
    s=wood({**GLADE,'sun':(.30,.35,.80),'beams':.5,'fogd':120},27,190,1.9,(-16,60),26,2.6,lambda x,y:x*x+(y-1)**2<5,1400,hz,.12,False); k=lambda t:ease(t/.42); soft((.9,2.4,1.2),-.35,30,2.4,3.4,seed=4,life=(1.2,2.6),size=(.25,.8),cols=('#6c665e','#7c756a','#5c5750','#8a8276')); rd=random.Random(3)
    for i in range(44):
        o=obj('lf',[(-.05,0,0),(0,-.03,.012),(.06,0,0),(0,.03,.012)],[(0,1,2),(0,2,3)],mat(rd.choice(LEAF+('#b5803f',)))); a,b,z0,w=rd.uniform(-1.6,1.6),rd.uniform(-.6,3.0),rd.uniform(1.4,6),rd.uniform(2,6); on(o,lambda t,o=o,a=a,b=b,z0=z0,w=w:(setattr(o,'location',(a+.25*math.sin(t*w*.6+a),b+.2*math.cos(t*w*.5),z0-.75*t)),setattr(o,'rotation_euler',(t*w,t*w*.7,a))))
    def c(t): q=k(t); g=.10*math.exp(-max(0,t-.42)*5)*(t>.42); aim(s.camera,V((.1,-.6-.9*q,2.55-2.15*q**1.6-g*.3))+shake(t,.10*(1-q)+.02*math.exp(-t),9),V((.25,7-5.9*q,2.3+8.5*q)),24,.55*(1-q)+.10)
    return c
def s16b():   # on his back, beside the track
    s=wood({**SPRING,'sun':(-.50,-.35,.70),'beams':.35},29,60,0,(-14,50),30,13,lambda x,y:abs(x)<2.9 and -6<y<7,3600,lambda x,y:hz(x,y,5,.12),.15,False,True,lambda x,y:abs(x)<1.1 and -1<y<4); J=man(1,(0,0,0),0,False,None); r=J['root']; r.rotation_euler=(pi/2,0,0); r.location=(.0,1.15,.145); pose(J,legL=(-.01,0,-.10),legR=(.22,0,.12),shinL=-.03,shinR=-.48); reach(J,'R',(.48,.03,.10),(1,0,-.3)); reach(J,'L',(-.10,.17,.16),(-1,.1,-.2)); on(J['body'],lambda t:setattr(J['body'],'scale',(1,1+.035*math.sin(t*4.2),1))); on(J['head'],lambda t:setattr(J['head'],'rotation_euler',(.02,0,.38*ease((t-.35)/.7)-.12)))
    hd=empty('hh',None,(.78,.05,.17)); helmet(hd,'m1',0,1.0); on(hd,lambda t:setattr(hd,'rotation_euler',(pi-.35+.14*math.exp(-t*1.5)*math.sin(t*8),.25+.12*math.exp(-t*1.5)*math.cos(t*8),.5))); rifle(None,(-.95,.2,.06),(0,pi/2,.5)); soft((0,-4.2,.4),-.6,20,2.6,1.6,seed=3,life=(1.6,2.8),size=(.14,.5),cols=('#8a8478','#9a9386','#7a7468','#aaa294'))
    return lambda t:aim(s.camera,V((.50-.18*t,2.75-.05*t,2.75+.18*t)),V((.06,.42,.10)),37,.14-.05*t)
def dead(loc=(0,0,0),yaw=0,smoke=True,hatch=True,**k): J=sherman(stow=False,hatch=hatch,**k); rear(J['hull']); J['root'].location=loc; J['root'].rotation_euler=(0,0,yaw); J['turret'].rotation_euler=(0,0,.12); return J
def s17():   # flat on the ground, looking along it
    s=wood({**SHADE,'sun':(-.45,.50,.52),'sunp':2.9},31,170,1.9,(-4,70),28,3.0,lambda x,y:y<4.5 and abs(x)<3 or (0<x<5.6 and y<21),2600,lambda x,y:hz(x,y,8,.10),.2,False); dead((-1.55,9.6,0),-.25); soft((-.9,9.6,2.5),-1.2,26,1.5,3.8,seed=4,life=(1.8,3.2),size=(.22,.75),cols=('#5f5a54','#6f6960','#4f4b46','#7f776c')); D=[(3.3,17.5,1.05),(1.6,21,1.15),(5.0,21,1.3)]
    for i,(x,y,z) in enumerate(D): [flare((x,y,z),.06+i*.05+j*(.13 if i==0 else .17),.75 if i==0 else .6,(-.1,-.7,.35),12,i*20+j,.066) for j in range(11)]
    lib('nadal').tracers([D[0],D[1],D[2]],(3.1,3.5,.9),12,.26,.10,4,'#d8ffae',1.3,1.6,.016)
    for i in range(7): (lambda o,t0,a,b:None)(0,0,0,0); lib('nadal').dirt((-.9+.42*i+.2*(i%2),4.4+.5*((i*3)%4),.02),.10+.21*i,i,8,.55,('#8b6d46','#a88a5c'))
    J=gi(4,(1.25,5.4,0),0,True); r=J['root']; r.rotation_euler=(-1.42,0,.15); r.location=(1.25,4.9,.20); pose(J,legL=.1,legR=.3,shinR=-.7,head=.5); return lambda t:aim(s.camera,V((.15+.05*t,.9,.48))+shake(t,.03,13),V((.35,12,1.45)),29,.05)
def cross_(par,k=1): box((.03*k,.006,.10*k),mat('#c8322c'),par); box((.10*k,.006,.03*k),mat('#c8322c'),par)
def medic(loc,rot,i=0):
    M=gi(i,loc,rot,False); hd=M['head']; [(disc(hd,(sx*.165,.0,.115),(sx,0,.25),.060,mat('#f4efe4'),12),quads([((sx*.172,0,.115),(0,.036,0),(-sx*.003,0,.012)),((sx*.172,0,.115),(0,.012,0),(-sx*.009,0,.036))],mat('#c8322c'),hd)) for sx in (1,-1)]; box((.15,.15,.10),mat('#f4efe4'),M['armL'],(0,0,-.16)); box((.02,.04,.07),mat('#c8322c'),M['armL'],(-.075,0,-.16)); box((.02,.085,.025),mat('#c8322c'),M['armL'],(-.075,0,-.16)); return M
def s18():   # sitting against a tree: cheek, arm, chest
    s=wood({**SPRING,'sun':(-.42,-.56,.58)},33,140,0,(-4,70),26,3.0,lambda x,y:y<7 and abs(x)<4,2800,lambda x,y:hz(x,y,6,.12),.2,True,near=lambda x,y:abs(x)<2.2 and y<4.6); B=Batch(); B.tube((-.15,4.55,-.2),(-.05,4.65,15),.42,.28,BARK[0],10); [B.tube((-.15,4.5,.25),(-.15+.95*math.cos(a),4.55+.95*math.sin(a),-.05),.16,.05,BARK[1],6) for a in (-2.6,-.5,.3,2.9)]; B.done(name='bole')
    J=man(1,(0,0,0),pi,False,None); q=J['root'].scale[0]; J['root'].location=(-.12,3.98,.16-.93*q); pose(J,legL=1.46,shinL=-.10,legR=1.62,shinR=-.75,body=(.10,0,0)); G,W_=mat('#f4efe2'),mat('#e4ddcc'); hd=J['head']; loft([ring_z(z,w,d,10) for z,w,d in ((.045,.147,.160),(.095,.145,.160))],G,None,hd); box((.075,.03,.06),G,hd,(-.075,.118,-.045),(0,0,.5)); [tube((0,0,-z),(0,0,-z-.05),.063,.063,(G,W_)[k%2],J['foreR'],8) for k,z in enumerate((.06,.11,.16))]; [tube((0,0,-z),(0,0,-z-.055),.078,.076,(G,W_)[k%2],J['armL'],8) for k,z in enumerate((.10,.155))]; loft([ring_z(.16,.222,.158),ring_z(.24,.226,.158)],G,None,J['body']); loft([ring_z(.245,.226,.158),ring_z(.33,.232,.156)],W_,None,J['body'])
    reach(J,'R',(.30,.20,-.02)); reach(J,'L',(-.34,.08,-.04)); on(hd,lambda t:setattr(hd,'rotation_euler',(.06-.05*math.sin(t*1.3),0,.20-.22*ease((t-.5)/1.0))))
    M=medic((.80,3.25,0),.95,0); kneel(M,0,-.42); M['root'].location=(.84,3.22,-.42); N_=medic((-1.15,3.3,0),-.95,2); kneel(N_,0,-.35); N_['root'].location=(-1.18,3.28,-.42)
    def fm(t): reach(M,'R',(.06+.03*math.sin(t*3),.52,.30+.03*math.cos(t*3)),(1,-.3,-.5)); reach(M,'L',(-.16,.52+.02*math.sin(t*2.2),.26),(-1,-.3,-.5))
    join(M,fm); reach(N_,'R',(.10,.50,.20)); reach(N_,'L',(-.14,.46,.14)); box((.32,.2,.22),mat('#8a8258'),None,(.55,2.55,.11)); motes(30,((-2,2),(1,6),(.3,3)),5,(.004,.009)); return lambda t:aim(s.camera,V((-.28+.14*t,.45+.10*t,1.45)),V((-.10,4.0,.80)),31,0)
def tent(look=CANVAS,n=3):
    s=reset(look); terrain(260,60,.15,9,('#a8b070','#98a262','#b4bc7c'),(0,120,-.12),4); box((7.4,13,.06),mat('#a08c64'),None,(0,3.5,-.02)); K,K2=mat('#c6be94'),mat('#aaa27a'); W=3.2
    for sx in (1,-1): obj('side',[(sx*W,-3,0),(sx*W,10,0),(sx*W,10,1.8),(sx*W,-3,1.8)],[(0,1,2,3)],K2); obj('roof',[(sx*(W+.1),-3,1.8),(sx*(W+.1),10,1.8),(0,10,3.4),(0,-3,3.4)],[(0,1,2,3)],K); obj('front',[(sx*W,10,0),(sx*.95,10,0),(sx*.70,10,2.35),(0,10,2.75),(0,10,3.4),(sx*W,10,1.8)],[(0,1,2,3,4,5)],K2)
    [tube((0,y,2.3),(0,y,3.35),.05,.045,mat('#8a6a48'),None,7) for y in ()]; C=lib('durante').cot; [C((sx*2.25,y,0),pi/2*sx) for sx in (1,-1) for y in (1.2,3.2,5.2,7.2)]; [tree((x,y,0),9,i,LEAF) for i,(x,y) in enumerate(((-6,26),(5,30),(1,42),(-12,38),(12,40)))]; return s
def s19():   # two weeks on a cot
    s=tent(); C=lib('durante').cot; C((.15,4.2,0),0); J=man(1,(0,0,0),0,False,None); G=mat('#f4efe2'); r=J['root']; r.rotation_euler=(pi/2-.16,0,pi); r.location=(.15,3.20,.66); pose(J,legL=.04,legR=.04,head=(-.16,0,0)); loft([ring_z(z,w,d,10) for z,w,d in ((.045,.147,.160),(.095,.145,.160))],G,None,J['head']); loft([ring_z(.16,.222,.158),ring_z(.33,.232,.156)],G,None,J['body']); [tube((0,0,-.06),(0,0,-.20),.063,.063,G,J['foreR'],8)]; reach(J,'R',(.12,.19,.08)); reach(J,'L',(-.30,.06,-.05)); on(J['body'],lambda t:setattr(J['body'],'scale',(1,1+.03*math.sin(t*2.4),1)))
    obj('sheet',[(x+.15,y,z) for x,y,z in ((-.44,3.0,.46),(.44,3.0,.46),(.44,4.12,.50),(-.44,4.12,.50),(-.24,3.02,.92),(.24,3.02,.92),(.27,4.10,1.00),(-.27,4.10,1.00))],[(4,5,6,7),(0,4,7,3),(1,2,6,5),(0,1,5,4),(3,2,6,7)],mat('#8a8f6a@cloth')); N_=person('#eef0ea','#e4e6e0','#dfae8c','#5a3a28',1.66,'#f0f0ea',loc=(1.15,4.9,0),rot=1.9); arm(N_,(-.21,0,1.40),(-.27,.12,1.18),(-.16,.34,1.10),mat('#eef0ea'),mat('#dfae8c')); arm(N_,(.21,0,1.40),(.28,.10,1.18),(.14,.34,1.10),mat('#eef0ea'),mat('#dfae8c')); box((.24,.02,.32),mat('#c8a878'),N_,(0,.38,1.16),(-.9,0,0))
    motes(60,((-2,2),(1,8),(.4,2.8)),4,(.004,.010)); return lambda t:aim(s.camera,V((-1.15+.16*t,1.05+.10*t,1.62)),V((.25,4.9,.95)),33,0)
def s19b():   # up the road to his own people
    s=reset({**SPRING,'fogd':150,'beams':.2,'sun':(.45,-.42,.60)}); zz=lambda x,y:hz(x,y,5,.05,4); lib('nadal').ground(260,zz,('#9dba58','#8fae4e','#adc566'),70,5,(0,90),.3); quads([((.1*math.sin(i),i*2-4,.03+.003*(i%2)),(1.7+.1*math.sin(i*2),0,0),(0,1.1,0)) for i in range(60)],mat('#c8ac7c')); litter('tufts',3000,(-16,16),(0,50),zz,5,lambda x,y:abs(x)<1.8,1.2,('#93b048','#a6c058','#d8d878')); rd=random.Random(5)
    for i in range(7):
        for sx in (1,-1):   # apple trees in flower along the road
            x,y=sx*(4.4+(i%2)*.8),7+i*8.5; B=Batch(); B.tube((x,y,0),(x+.1,y,1.9),.14,.10,'#6a5a4a',6); [B.blob((x+rd.uniform(-1.3,1.3),y+rd.uniform(-1.3,1.3),2.7+rd.uniform(-.5,.9)),rd.uniform(.5,.85),rd.choice(('#fbeef0','#f6dfe4','#ffffff','#cfe0a0')),rd,.75) for _ in range(9)]; B.done(name='apple')
    L=lib('loren-anderson'); L.truck(-2.4,27,.0); L.truck(2.6,33,pi); L.casa(-15,46,.3,'#e0d0b4'); L.casa(14,54,-.2,'#d4c0a0'); [gi(i+3,(x,y,0),r) for i,(x,y,r) in enumerate(((-.9,24,2.9),(.7,26,3.3),(2.2,23.5,2.6)))]
    J=man(1,(0,0,0),0,False); go(J,lambda t:(.05,5.4+1.05*t,.03),4.7,.4,False,.38); box((.38,.18,.42),mat('#8c865c'),J['body'],(0,-.25,.26)); pose(J,armL=.05,armR=.05,foreL=.2,foreR=.2); ridge(260,46,'#9db87c',4,1200,100,0,-5); return lambda t:aim(s.camera,V((.45-.05*t,1.2+.6*t,1.5)),V((.0,16,1.9)),33,0)
def s20():   # three of the company, and the news
    s=reset({**STILL,'fogd':120,'beams':.25,'sun':(-.58,.28,.50)}); zz=lambda x,y:hz(x,y,7,.06,4); lib('nadal').ground(220,zz,('#8fa85a','#82994f','#9db266'),60,7,(0,80),.3); litter('tufts',2200,(-14,14),(0,40),zz,7,lambda x,y:abs(x)<2 and y<5,1.1,('#8aa04c','#9ab058','#74883e')); L=lib('loren-anderson'); L.truck(4.2,13,.5); L.casa(-9,24,.3,'#d4c4a8'); [tree((x,y,-.2),10,i,LEAF) for i,(x,y) in enumerate(((-16,30),(12,32),(2,44),(20,40)))]; ridge(220,40,'#8fa680',4,1100,90,0,-5)
    for i,(x,y,r) in enumerate(((-1.20,5.15,2.75),(-.45,5.5,3.05),(.27,5.2,3.30))):
        J=gi((3,4,6)[i],(x,y,0),r,False,'m1' if i!=1 else None); pose(J,armL=.05,armR=.05,foreL=.15,foreR=.15); on(J['head'],lambda t,J=J,i=i:setattr(J['head'],'rotation_euler',(-.10-(.30,.22,.38)[i]*ease((t-.3-.25*i)/.8),0,(.1,0,-.1)[i])))
        if i==1: e=empty('hh',J['body'],(0,.34,.02)); helmet(e,'m1',0,1.0); e.rotation_euler=(-.5,0,0); reach(J,'R',(.18,.32,.02)); reach(J,'L',(-.18,.32,.02))
    R=man(1,(.47,2.75,0),.16,False); pose(R,armL=.05,armR=.05,foreL=.15,foreR=.15); on(R['head'],lambda t:setattr(R['head'],'rotation_euler',(.02-.30*ease((t-1.0)/.7),0,0))); return lambda t:aim(s.camera,V((-.42+.10*t,.35+.16*t,1.72)),V((-.02,4.8,1.36)),31,0)
def faust(par=None,loaded=True):   # the German one-shot weapon: thin tube, fat pointed head. Points +Y, 1 m long
    e=empty('faust',par); T_,H_,K=mat('#a89a68'),mat('#b4a672'),mat('#4a4a40'); tube((0,-.45,0),(0,.36,0),.023,.023,T_,e,10); tube((0,-.46,0),(0,-.45,0),.018,.018,K,e,8); box((.012,.05,.09),T_,e,(0,.05,.055)); box((.02,.22,.014),T_,e,(0,.02,.030)); box((.016,.10,.014),mat('#a83a2a'),e,(0,-.18,.03))
    if loaded: R=lambda y,r,n=12:[(r*math.cos(2*pi*i/n),y,r*math.sin(2*pi*i/n)) for i in range(n)]; loft([R(.34,.028),R(.40,.045),R(.47,.074),R(.56,.076),R(.64,.045),R(.68,.018),R(.69,.002)],H_,None,e); loft([R(.505,.0775),R(.525,.0775)],K,None,e)
    return e
def s21():   # lying where a man was
    s=wood({**STILL,'sun':(-.50,-.20,.60),'fogd':80,'beams':.2},35,110,0,(-2,40),20,3.0,lambda x,y:y<4 and abs(x)<2,3000,lambda x,y:hz(x,y,6,.10),.2,False,True,lambda x,y:abs(x)<1.6 and y<2.9); log_(-1.5,1.6,2.55,.20,.21); e=faust(); e.scale=(1.35,)*3; e.location=(-.05,2.50,.50); e.rotation_euler=(.03,0,-pi/2+.22); f=faust(None,False); f.location=(.35,1.85,.05); f.rotation_euler=(0,.3,1.1); litter('leaves',300,(-1.3,1.3),(1.2,3.2),None,9,None,1.1,('#b5803f','#9a6a38','#c49a54','#8a6a40')); return lambda t:aim(s.camera,V((-.55+.30*t,.42,1.12-.03*t)),V((.04+.06*t,2.5,.38)),30,.03)
def s21b():   # one shot, slowed down
    s=wood({**STILL,'sun':(.40,.55,.60),'fogd':95},37,180,0,(-4,60),26,1.9,None,2400,lambda x,y:hz(x,y,7,.10),.18,False); J=dead((.2,33,0),pi/2,hatch=False); e=empty('warhead'); e.scale=(1.5,)*3; f=lambda t:4+6.2*t; H_,B=mat('#b4a672'),mat('#8c8468'); R=lambda y,r,n=12:[(r*math.cos(2*pi*i/n),y,r*math.sin(2*pi*i/n)) for i in range(n)]; loft([R(.34,.028),R(.40,.045),R(.47,.074),R(.56,.076),R(.64,.045),R(.68,.018),R(.69,.002)],H_,None,e); loft([R(.505,.0775),R(.525,.0775)],mat('#4a4a40'),None,e); tube((0,.04,0),(0,.36,0),.018,.024,mat('#9a7a50'),e,8); [box((.004,.13,.085),B,e,(.045*math.cos(a),.10,.045*math.sin(a)),(0,pi/2-a,0)) for a in (.78,2.36,3.93,5.5)]
    on(e,lambda t:(setattr(e,'location',(0,f(t),1.52-.05*t)),setattr(e,'rotation_euler',(-.02,2.2*t,0))))
    return lambda t:aim(s.camera,V((-.95+.10*t,f(t)-1.15-.25*t,1.80)),V((.10,f(t)+1.7,1.28)),27,.05)
def s22():   # the hatch is open. Nobody comes out
    s=wood({**STILL,'sun':(-.45,.60,.52),'beams':.35,'fogd':75},39,150,1.9,(-6,60),26,3.0,lambda x,y:-5<x<0 and y<8,2400,hz,.2,False); dead((.35,9.0,0),pi+.42); soft((.3,8.8,2.9),-1.5,16,.8,3.4,seed=4,life=(2.2,3.6),size=(.14,.5),cols=('#8a867c','#9a958a','#7c786e','#aaa498')); motes(40,((-3,3),(2,9),(.4,4)),4,(.004,.010)); return lambda t:aim(s.camera,V((-2.5+.16*t,.3+.22*t,1.30)),V((.85,8.6,1.55)),29,0)
def s23():   # the same place behind the tank. Three spaces
    s=wood({**STILL,'sun':(-.48,-.42,.64),'sunp':2.5,'beams':.35},2,150,yr=(-16,90)); dead((0,0,0),0); motes(40,((-2,2),(-6,-1),(1,4)),3,(.004,.010)); rd=random.Random(5)
    for i in range(9): o=obj('lf',[(-.05,0,0),(0,-.03,.012),(.06,0,0),(0,.03,.012)],[(0,1,2),(0,2,3)],mat(LEAF[i%4])); a,b,z0,w=rd.uniform(-1.2,1.2),rd.uniform(-3.6,-2.2),rd.uniform(2.2,4.4),rd.uniform(2,4); on(o,lambda t,o=o,a=a,b=b,z0=z0,w=w:(setattr(o,'location',(a+.2*math.sin(t*w*.6+a),b,max(1.95,z0-.55*t))),setattr(o,'rotation_euler',(t*w if z0-.55*t>1.95 else 0,t*w*.7 if z0-.55*t>1.95 else 0,a))))
    return lambda t:aim(s.camera,V((.30,-7.3+.16*t,2.55)),V((0,-2.5,2.02)),31,0)
def s24():   # Margraten
    s=reset(LAWN); terrain(700,50,.5,70,('#84a65a','#7b9c52','#8fb066'),(0,300,-.45),3); W=mat('#f6f4ec'); c=merge([box((.09,.07,1.10),W,None,(0,0,.55)),box((.62,.07,.09),W,None,(0,0,.78))],'cr'); P=[]
    for r in range(64):
        R=26+r*2.9; m=int(R*.62/1.9)
        for i in range(-m,m+1): a=i*1.9/R; P.append((0,(R*math.sin(a)*1.0,R*math.cos(a)-21,-.02),(0,0,-a),1))
    P=[p for p in P if abs(p[1][0])>.9]; scatter(kit(c),P,'crosses'); rd=random.Random(4)
    for i in range(46): x=-120+i*5.4; tree((x,205+rd.uniform(-8,8)-abs(x)*.25,-.3),rd.uniform(13,19),i,('#5f8a48','#6f9a52','#547e40'))
    tube((0,186,0),(0,186,34),.28,.16,mat('#efece2'),None,7); flag_us(None,(.2,186,25),12,6.8); [cloud(34,i,None,(-260+i*170,900,150+30*(i%2)),mat('#ffffff'),6,.35) for i in range(4)]; return lambda t:aim(s.camera,V((-1.7+.95*t,-.6+.35*t,1.35+.35*t)),V((.6+.15*t,46,1.5)),32,0)
def bench(x=0,y=0,rot=0):
    e=empty('bench',None,(x,y,0),(0,0,rot)); W,K=mat('#8b6c4a'),mat('#3a3c3c'); [box((2.5,.11,.04),W,e,(0,-.02+.14*i,.46)) for i in range(3)]; [box((2.5,.035,.11),W,e,(0,-.14-.03*i,.62+.16*i),(.18,0,0)) for i in range(3)]
    for sx in (1,-1): box((.06,.50,.05),K,e,(sx*1.05,.08,.43)); box((.06,.05,.45),K,e,(sx*1.05,.30,.22)); box((.06,.05,1.02),K,e,(sx*1.05,-.16,.50),(.10,0,0)); box((.05,.42,.04),K,e,(sx*1.12,.10,.68))
    return e
def park(look=LATE,seed=41):
    s=reset(look); zz=lambda x,y:.25*noise.noise(V((x*.1,y*.1,2)))-.1-max(0,y-7)*.03; lib('nadal').ground(260,zz,('#a8b65a','#9aaa50','#b6c268'),70,seed,(0,90),.3); litter('tufts',2600,(-14,14),(3.5,44),zz,seed,None,1.1,('#a6b450','#b8c464','#94a446')); K=treekit(seed,5,0); rd=random.Random(seed); P=[]
    for i in range(34): x=rd.uniform(-34,34); y=rd.uniform(20,80); (abs(x)>3+y*.09) and P.append((rd.randrange(5),(x,y,zz(x,y)),(0,0,rd.uniform(0,6.28)),rd.uniform(.7,1.05)))
    P+=[(1,(-6.4,10.5,0),(0,0,1),.8),(3,(7.0,14,0),(0,0,2),.9)]; scatter(kit(*K),P,'trees'); ridge(240,40,'#c0a884',seed,1200,90,0,-9); return s
def elder(loc=(0,0,0),rot=0): J=fig('#5f7088','#5a564e','#dba88a','#e4e0d6',None,None,None,loc,rot,1.72); loft([ring_z(-.10,.215,.165),ring_z(.06,.215,.16),ring_z(.30,.225,.155)],mat('#5f7088'),None,J['body']); return J
def rest(J,x=0,y=.10): q=J['root'].scale[0]; J['root'].location=(x,y,.52-.93*q); pose(J,legL=1.48,legR=1.42,shinL=-1.42,shinR=-1.36,body=(-.06,0,0)); reach(J,'R',(.19,.34,.02)); reach(J,'L',(-.19,.34,.02))
def s25():   # an old man, from behind, room on both sides
    s=park(); bench(0,4.3); J=elder(); rest(J,0,4.45); on(J['head'],lambda t:setattr(J['head'],'rotation_euler',(-.04,0,.22*math.sin(t*.9)))); motes(40,((-3,3),(2,10),(.3,3)),4,(.004,.011)); return lambda t:aim(s.camera,V((.55-.14*t,.55+.16*t,1.50)),V((.0,7,1.22)),33,0)
def s25b():   # getting up takes a hand on the back
    s=park({**LATE,'sun':(-.62,.30,.36)},43); bench(-.1,5.0,-.55); J=elder((0,0,0),-.55)
    def fn(t): k=ease((t-.1)/1.3); q=J['root'].scale[0]; a=.38*math.sin(pi*min(1,k))+.14*k; z=(.52-.93*q)*(1-k); J['root'].location=(.0+.14*k,5.12+.22*k,z); pose(J,legL=1.48*(1-k)+.12*k,legR=1.42*(1-k)-.04*k,shinL=-1.42*(1-k)-.10*k,shinR=-1.36*(1-k)-.05*k,body=(-.10-a,0,0),head=(.12*k,0,0)); reach(J,'L',V((-.24,.28,.0)).lerp(V((-.09,-.19,.05)),ease((t-.35)/.7)),(-1,-.9,.0)); reach(J,'R',V((.22,.34,.0)).lerp(V((.34,.30,-.06)),k),(1,-.3,-.2))
    join(J,fn); cn=empty('cane'); tube((0,0,0),(0,0,.84),.014,.016,mat('#5a4030'),cn,6); tube((0,-.06,.84),(0,.07,.84),.018,.018,mat('#5a4030'),cn,6); cn.location=(.55,5.38,0); cn.rotation_euler=(.05,-.08,-.5); return lambda t:aim(s.camera,V((-1.55+.10*t,1.55,1.28)),V((.05,5.2,.98)),33,0)
def s26():   # people who listen
    s=park({**LATE,'sun':(.20,.80,.34)},45); bench(0,3.9); J=elder(); rest(J,0,4.05); [bench(x,y,r) for x,y,r in ()]
    def fn(t): a=ease((t-.25)/.45)*(1-ease((t-1.9)/.5)); reach(J,'L',V((-.19,.34,.02)).lerp(V((-.46,.22,.16)),a),(-1,-.4,-.3)); b=ease((t-1.1)/.45)*(1-ease((t-2.2)/.5)); reach(J,'R',V((.19,.34,.02)).lerp(V((.46,.22,.16)),b),(1,-.4,-.3)); J['head'].rotation_euler=(.02,0,.35*a-.35*b)
    join(J,fn); g=lib('patton').guest
    for i,(x,y,h) in enumerate(((-1.75,7.6,1.72),(-.85,8.2,1.62),(.35,8.5,1.78),(1.25,8.0,1.60),(2.0,7.4,1.70))): Q=g(i,(x,y,-.05),pi+(.22*(-x)*-1 if 0 else -.12*x),h,i%2==1)
    [o.data.materials.__setitem__(0,mat('#4a5470')) for o in bpy.data.objects if o.type=='MESH' and o.data.materials and o.data.materials[0]==mat('#2b2018')]
    motes(40,((-3,3),(2,10),(.3,3)),6,(.004,.011)); return lambda t:aim(s.camera,V((-.45+.12*t,.35+.12*t,1.62)),V((.05,6,1.24)),32,0)
def s27():   # the first picture again. They go on into the light
    s,J,M=rolling({**SPRING,'sunc':'#ffe6ac','fogd':75},2,150,0,2.6); dustbehind(0,2.6,1,9); motes(40,((-3,3),(-6,10),(.5,4)),3,(.004,.010))
    return lambda t:aim(s.camera,V((.10,-6.6+2.6*t-.30*t-.38*t*t*.9,2.55+.10*t)),V((0,-2.5+2.6*t,2.05)),31,0)
COUNT_SHOTS=()
LABELS=[(0,3.3,['TRUE STORY'],285),(11.9,13.5,['CAMP SWIFT, TEXAS','60 MM MORTAR SQUAD'],285),(15.6,18.5,['SEPTEMBER 1944','CHERBOURG, FRANCE'],285),(18.75,20.5,['FEBRUARY 1945','THE ROER, GERMANY'],285),(22.9,24.8,['APRIL 11, 1945','NEAR HANNOVER'],285),(61.8,64.7,['NETHERLANDS AMERICAN CEMETERY','MARGRATEN'],285),(71.5,75.0,['ACKER . POLES . MULLOY','407TH INFANTRY REGIMENT'],285)]
SOURCE=(71.6,'SOURCE: NATIONAL PURPLE HEART HONOR MISSION')
HITS=[(HIT1,3)]
FLASHES=[(HIT1,.10)]
INSERTS=[(27.0,28.85,'number',dict(to=27,label='DAYS OF WAR LEFT'))]
