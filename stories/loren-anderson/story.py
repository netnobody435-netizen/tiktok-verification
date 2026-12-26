"""Loren Anderson: the aisle. A chapel at night, a camp gate, a church by day."""
import random
from lp import *
SLUG='loren-anderson'; FPS=30; END=75.0; PCT=67
VOICE='am_michael'; SPEED=1.18
SAY={'1945':'nineteen forty-five','1946':'nineteen forty-six','Neuendorf':'Noyen-dorf','Ohrdruf':'Ohr-droof','Loren':'Loren'}
L=[
("s01","Midnight. He's lying under a church pew.",0.25),
("s02","The enemy is outside.",0.3),
("s03","And a shell is coming down the aisle.",0.5),
("s04","Loren Anderson was a farm boy from Ohio, drafted out of high school.",0.3),
("s06","He sailed on the Queen Elizabeth, and joined Patton's army.",0.4),
("s07","Early 1945. Neuendorf, Germany.",0.3),
("s08","He's at the head of a night patrol when the Germans open fire.",0.3),
("s10","There's a little chapel. They run for it.",0.35),
("s11","They block the door. Loren and a buddy crawl under two pews.",0.25),
("s12","Others take cover by the altar.",0.4),
("s13","Then the shell comes in. Past Loren, into the altar.",1.05),
("s14","Next come the grenades.",0.95),
("s15","His helmet takes most of it. His glasses are gone.",0.45),
("s16","But he's alive.",0.45),
("s17","Three weeks in a hospital. Then back to the front.",0.35),
("s18","And the war has one more place to show him.",0.5),
("s19","Ohrdruf. The first Nazi camp freed by American troops.",0.35),
("s20","Eisenhower orders nearby units to go and see it.",0.4),
("s21","Loren walks in. Decades later, he still remembered the smell.",0.75),
("s22","The war ends. He helps send other soldiers home.",0.3),
("s23","In February 1946, it's his turn.",0.35),
("s24","He goes to college, meets his wife, and they leave for Guatemala.",0.3),
("s25","As missionaries, for decades.",0.35),
("s26","The Army, he said, just delayed him a little.",0.4),
("s27","He once hid from the war in a chapel.",0.35),
("s28","When it was over, he went back to church.",1.35),
]
T={'s01':(0,2.12),'s02':(2.12,3.55),'s03':(3.55,5.65),'s04':(5.65,7.9),'s04b':(7.9,10.15),'s06':(10.15,12.1),'s06b':(12.1,13.65),'s07':(13.65,16.9),'s08':(16.9,18.85),'s08b':(18.85,20.45),
   's10':(20.45,22.6),'s11':(22.6,24.1),'s11b':(24.1,26.25),'s12':(26.25,28.2),'s13':(28.2,29.75),'s13b':(29.75,32.0),'s14':(32.0,34.15),'s15':(34.15,35.75),'s15b':(35.75,37.4),'s16':(37.4,38.75),
   's17':(38.75,40.0),'s17b':(40.0,41.5),'s18':(41.5,44.05),'s19':(44.05,47.9),'s20':(47.9,50.9),'s21':(50.9,52.2),'s21b':(52.2,55.0),'s22':(55.0,58.1),'s23':(58.1,61.2),'s24':(61.2,63.3),'s24b':(63.3,64.95),
   's25':(64.95,66.85),'s26':(66.85,69.45),'s27':(69.45,71.55),'s28':(71.55,75.0)}
HIT1=31.15; HIT2=33.55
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
def hold(J,*n): [on(J[k],lambda t:None) for k in (n or ('root','head','armL','armR','foreL','foreR','legL','legR','shinL','shinR'))]
OD1,OD2='#77714a','#6a5f42'; SKL,HRL='#dfa781','#6b4a2c'; SKS=('#dca57e','#c98f68','#e0ae88','#b87f5a'); WD,WD2,WD3='#966b47','#7f5a3c','#a87d56'
# ---------------------------------------------------------------- looks: blue moon and candle; brown farm light; a colourless camp; a white day at the end
MOON=dict(sun=(.70,.34,.50),sunc='#c6d5ff',sunp=4.4,amb_up='#8796cc',amb_dn='#5c608e',fog='#36406c',fogd=60,sky_top='#16204a',sky_hor='#38447a',sky_bot='#2b3358',ao=.3)
OUT=dict(sun=(.55,-.50,.55),sunc='#b9ccff',sunp=2.6,amb_up='#6678b2',amb_dn='#444a72',fog='#38446e',fogd=130,sky_top='#141d46',sky_hor='#4d5b92',sky_bot='#38446e',ao=.8)
FARM=dict(sun=(-.55,-.45,.42),sunc='#ffdc9c',sunp=2.9,amb_up='#a9bbdc',amb_dn='#8d765a',fog='#f2dcae',fogd=330,sky_top='#5f9ad0',sky_hor='#ffeabf',sky_bot='#f2dcae',ao=.9)
SEAL=dict(sun=(-.55,-.5,.55),sunc='#fff0d2',sunp=2.7,amb_up='#a9c2e8',amb_dn='#7f8696',fog='#f0d9c0',fogd=3600,sky_top='#3f86cf',sky_hor='#fbdfc0',sky_bot='#f0d9c0')
MARCH=dict(sun=(.5,-.55,.45),sunc='#ffe3bc',sunp=2.4,amb_up='#a7b4cc',amb_dn='#80735f',fog='#d6cfc0',fogd=150,sky_top='#8fa9c6',sky_hor='#e8dcc6',sky_bot='#d6cfc0',ao=.9)
GREY=dict(sun=(-.4,-.55,.72),sunc='#e6e6e2',sunp=1.35,amb_up='#a3a8ad',amb_dn='#6e6c6a',fog='#b5b7b6',fogd=135,sky_top='#8f969c',sky_hor='#c4c6c4',sky_bot='#b5b7b6',ao=.9)
ROOM=dict(sun=(.55,-.55,.62),sunc='#ffe3b6',sunp=2.5,amb_up='#a3aecb',amb_dn='#8a7468',fog='#8fa0a8',fogd=0,sky_top='#8fa0a8',sky_hor='#a7b4b8',sky_bot='#6a6058',ao=.3)
AUT=dict(sun=(-.5,-.55,.50),sunc='#ffdfa8',sunp=2.8,amb_up='#a6bce0',amb_dn='#8f7c66',fog='#efdcb8',fogd=260,sky_top='#5d97d2',sky_hor='#ffeac6',sky_bot='#efdcb8',ao=.9)
GUA=dict(sun=(-.5,-.5,.62),sunc='#fff0c8',sunp=2.9,amb_up='#a8c6ea',amb_dn='#8f8a68',fog='#dbe7dc',fogd=2600,sky_top='#3c8bd6',sky_hor='#eaf1de',sky_bot='#dbe7dc',ao=.9)
DAY=dict(sun=(.70,.34,.50),sunc='#ffe9ba',sunp=3.6,amb_up='#dedbe0',amb_dn='#c2ad96',fog='#fbeed2',fogd=130,sky_top='#8fc0ea',sky_hor='#fff3d2',sky_bot='#efe0c4',ao=.3)
# ---------------------------------------------------------------- the building with the aisle. Door at y=-4, altar at y=9
Y0,Y1,HW=-4.0,9.6,3.2; PEW=[.15+1.05*i for i in range(4)]
def pew(x0,x1,y,m,m2,par=None,rot=0):
    e=empty('pew',par,((x0+x1)/2,y,0),(0,0,rot)); w=x1-x0; box((w,.36,.05),m,e,(0,0,.50)); box((w,.05,.34),m,e,(0,-.20,.78),(-.10,0,0)); box((w,.03,.10),m2,e,(0,-.17,.42))
    for x in (-w/2+.05,w/2-.05): box((.07,.34,.48),m2,e,(x,0,.24),taper=.8); box((.07,.07,.52),m2,e,(x,-.20,.70))
    return e
def nave(look,day=False,door='shut',pews=True,altar=True,wins=(-2.0,.3,2.5,4.75,7.2),row=PEW,shade=True):
    s=reset(look); W=mat('#e9dfca' if day else '#c9c4bb'); W2=mat('#d8c9ab' if day else '#b4aea8'); F=mat('#b98a62' if day else '#8b8078'); F2=mat('#a87a54' if day else '#7a7069'); B=mat(WD2)
    box((2*HW,Y1-Y0,.1),F,None,(0,(Y0+Y1)/2,-.05)); quads([((x,(Y0+Y1)/2,.003),(.010,0,0),(0,(Y1-Y0)/2,0)) for x in (-.72,0,.72)]+[((0,Y0+.7*i,.003),(HW,0,0),(0,.010,0)) for i in range(20)],F2)
    N=[]; N.append(box((.3,Y1-Y0,3.6),W,None,(-HW-.15,(Y0+Y1)/2,1.8))); G=mat('#8fc4e8' if day else '#4a62a6',1.0)
    for y in wins:   # far wall: glass; moon wall: real holes
        N.append(quads([((-HW+.012,y,2.05),(0,.44,0),(0,0,.80))],mat('#efe6d2' if day else '#8e8a8c'))); N.append(quads([((-HW+.02,y,2.05),(0,.36,0),(0,0,.72))],G)); N.append(quads([((-HW+.03,y,2.05),(0,.02,0),(0,0,.72)),((-HW+.03,y,2.2),(0,.36,0),(0,0,.02))],B))
    box((.3,Y1-Y0,1.25),W,None,(HW+.15,(Y0+Y1)/2,.625)); box((.3,Y1-Y0,.75),W,None,(HW+.15,(Y0+Y1)/2,3.225)); e=[Y0]+[q for y in wins for q in (y-.55,y+.55)]+[Y1]; [box((.3,b-a,1.6),W,None,(HW+.15,(a+b)/2,2.05)) for a,b in zip(e[::2],e[1::2])]; [box((.05,.04,1.6),B,None,(HW+.1,y,2.05)) for y in wins]
    for sx in (-1,1): box((HW-.75,.3,3.6),W2,None,(sx*(HW+.75)/2,Y0-.15,1.8))
    box((1.5,.3,1.2),W2,None,(0,Y0-.15,3.0)); obj('gable',[(-HW,Y0,3.6),(HW,Y0,3.6),(0,Y0,5.6)],[(0,1,2)],W2); obj('gable',[(-HW,Y1,3.6),(HW,Y1,3.6),(0,Y1,5.6)],[(0,1,2)],W2); box((2*HW,.3,3.6),W2,None,(0,Y1+.15,1.8))
    for sx in (-1,1): loft([[(sx*(HW+.3),Y0-.3,3.45),(sx*(HW+.3),Y0-.3,3.6),(0,Y0-.3,5.75),(0,Y0-.3,5.6)],[(sx*(HW+.3),Y1+.3,3.45),(sx*(HW+.3),Y1+.3,3.6),(0,Y1+.3,5.75),(0,Y1+.3,5.6)]],mat('#c7a57a' if day else '#5f4c42'),None)
    for y in (-2.6,-.2,2.2,4.6,7.0): box((2*HW,.16,.20),B,None,(0,y,3.55)); [tube((sx*HW,y,3.6),(0,y,5.5),.07,.07,B,None,4) for sx in (-1,1)]
    if door!='none':
        op=1.75 if door=='open' else 0
        for sx in (-1,1):
            d=empty('leaf',None,(sx*.74,Y0+.02,0),(0,0,-sx*op if op else 0)); s['leaf%d'%sx]=1
            for i in range(4): box((.178,.06,2.38),mat(WD3 if i%2 else WD),d,(-sx*(.095+.185*i),0,1.20))
            [box((.70,.03,.10),B,d,(-sx*.37,.045,z)) for z in (.45,1.95)]
    if pews: [pew(sx*.72 if sx>0 else -2.95,2.95 if sx>0 else -.72,y,mat(WD),mat(WD2)) for sx in (1,-1) for y in row]
    if altar: ALT(day)
    for o in N: o.visible_shadow=False
    if not shade:   # a lamp-like key for close work: walls and roof do not block it
        for o in bpy.data.objects:
            if o.type=='MESH' and max(o.dimensions)>5: o.visible_shadow=False
    return s
def cand(x,y,z,lit=True,k=1):
    e=empty('candle',None,(x,y,z)); e.scale=(k,)*3; tube((0,0,0),(0,0,.05),.07,.05,mat('#c9a24c'),e,8); tube((0,0,.05),(0,0,.22),.018,.018,mat('#c9a24c'),e,6); tube((0,0,.22),(0,0,.44),.028,.026,mat('#f4ecd4'),e,7)
    if lit: f=ico(.035,mat('#ffcf66',1.2),e,(0,0,.50),1,scale=(.8,.8,1.9)); f.visible_shadow=False; on(f,lambda t:setattr(f,'scale',(.8+.1*math.sin(t*11+x),.8,1.8+.35*math.sin(t*8+x*3))))
    return e
def cross(y,z=2.65,k=1): W=mat('#5a3c28'); box((.13*k,.08,1.35*k),W,None,(0,y,z)); box((.80*k,.08,.13*k),W,None,(0,y,z+.22*k))
def ALT(day=False,lit=True):
    box((3.6,1.9,.16),mat('#9a8f86'),None,(0,8.6,.08)); box((2.0,.75,.95),mat('#d6cdbd'),None,(0,8.75,.64)); box((2.2,.85,.08),mat('#efe8d8'),None,(0,8.75,1.15)); box((.7,.01,.55),mat('#e9e2d2'),None,(0,8.32,.90)); [cand(x,8.8,1.19,lit) for x in (-.8,.8)]; cross(9.55)
# ---------------------------------------------------------------- him
def specs(par,z=.192,y=.196,w=.058,r=.040,arms=True,t_=.0045):
    G=mat('#c9b27a'); P=lambda sx,a:(sx*w+r*math.cos(a),y,z+r*.92*math.sin(a))
    for sx in (1,-1):
        [tube(P(sx,i*pi/5),P(sx,(i+1)*pi/5),t_,t_,G,par,4) for i in range(10)]
        if arms: tube((sx*(w+r),y,z+.005),(sx*w*2.78,y*.12,z+.012),t_,t_,G,par,4)
    tube((-w+r,y,z+.008),(w-r,y,z+.008),t_,t_,G,par,4)
def me(helm=True,glass=True,shirt=OD1,older=False,crop=True,par=None,arms=(1,-1),skin=SKL,hair=HRL,coat=None,tie=None):
    b,h=bust(par,arms=arms,shirt=shirt,tie=tie,hair=hair,hat=None,chev=0,skin=skin,older=older,coat=coat)
    if helm: helmet(h,'m1',.285,1.12)
    elif crop: crop_hair(h,hair)
    if glass: specs(h)
    return b,h
def low(x=.95,y=3.0,glass=True,helm=True,skin=SKL,hair=HRL,look=lambda t:(1.18,0,0)):
    """portrait lying on the floor, head to +Y, on folded arms. x,y = chest"""
    e=empty('low',None,(x,y,.155)); e.scale=(.88,)*3; b,h=me(helm,glass,arms=(),par=e,skin=skin,hair=hair); b.rotation_euler=(-1.42,0,0); on(h,lambda t:setattr(h,'rotation_euler',look(t))); C,S=mat(OD1),mat(skin)
    for sx in (1,-1): tube((sx*.33,-.02,.02),(sx*.40,.40,-.07),.115,.09,C,e,7); tube((sx*.40,.38,-.08),(sx*.13,.60,-.10),.088,.07,C,e,7); ico(.062,S,e,(sx*.07,.63,-.10),1,scale=(1.3,.9,.7))
    for sx in (1,-1): tube((sx*.13,-.80,-.02),(sx*.17,-1.35,-.05),.13,.11,mat(OD2),e,6); tube((sx*.17,-1.35,-.05),(sx*.19,-1.85,-.07),.10,.08,mat(OD2),e,6)
    return e,h
def gi(i,loc=(0,0,0),rot=0,gun=True,glass=False,hat='m1'):
    J=lib('davis').soldier(loc,rot,i,hat,gun)
    if glass: specs(J['head'],.012,.150,.047,.031,True,.004)
    return J
def run(J,path,ph=0,rate=2.9,yaw=0,lean=-.30,gun=True):
    def fn(t):
        k=lib('parlatore').running(J,t,ph,rate,.85,lean); p=path(t); J['root'].location=(p[0],p[1],p[2] if len(p)>2 else 0); J['root'].rotation_euler=(0,0,yaw); J['body'].location=(0,0,.95+k)
        if gun: reach(J,'R',(.16,.2,.14)); reach(J,'L',(-.12,.24,.30),wrist=.29)
    on(J['body'],fn); hold(J)
def march(J,path,rate=4.8,ph=0,gun=True,amp=.40): lib('davis').march(J,path,rate,ph,not gun,amp)
def flash(*a,**k): return lib('craig').flash(*a,**k)
def tracers(*a,**k): return lib('nadal').tracers(*a,**k)
def dust(n,b,seed=1,r=(.003,.008),cols=('#cfd8f4','#aebbe0'),drift=(.05,.02,-.02)): lib('leavey').dust(n,b,seed,r,cols,drift)
def cracks(ts,d=.10):   # gunfire outside, seen through the door
    q=quads([((x,Y0-.02,1.2),(.012,0,0),(0,0,1.18)) for x in (-.555,-.37,-.185,0,.185,.37,.555)]+[((0,Y0-.02,.02),(.72,0,0),(0,0,.02))],mat('#ffc36a',1.25)); q.visible_shadow=False
    on(q,lambda t:setattr(q,'location',(0,.07 if any(0<=t-a<d for a in ts) else -3,0)))
def barricade():
    M,M2=mat(WD),mat(WD2); a=pew(-1.15,1.15,-3.45,M,M2); b=pew(-1.05,1.05,-3.30,M,M2); b.location.z=.98; b.rotation_euler=(.12,.10,.06); c=pew(-.9,.9,-2.95,M,M2); c.rotation_euler=(.95,0,-.35); c.location.z=.15
def chunks(loc,t0,seed=1,n=16,sp=5,sz=.12,cols=(WD,WD3,WD2),d=(0,1,.35),g=5.0,spread=.8):   # splinters thrown along d, a little slower than life
    rd=random.Random(seed)
    for i in range(n):
        o=box((sz*rd.uniform(.4,1),sz*rd.uniform(1.5,4),sz*.4),mat(cols[i%len(cols)])); v=(V(d)+V((rd.uniform(-1,1),rd.uniform(-1,1)*.5,rd.uniform(-.6,1)))*spread)*sp*rd.uniform(.5,1.1); p=V(loc)+V((rd.uniform(-.6,.6),0,rd.uniform(-.9,.9))); r=[rd.uniform(-7,7) for _ in range(3)]
        def fn(t,o=o,v=v,p=p,r=r):
            u=t-t0
            if u<0: o.scale=(.0001,)*3; return
            q=p+v*u+V((0,0,-.5*g*u*u)); q.z=max(.03,q.z); o.scale=(1,1,1); o.location=q; o.rotation_euler=[a*min(u,1.1) for a in r]
        on(o,fn)
def shell(path,k=1.0):
    e=empty('shell'); q=[ico(.085*k,mat('#fff3c4',1.3),e,(0,0,0),1,scale=(1,2.6,1)),ico(.14*k,mat('#ffb23c',1.15),e,(0,-.30*k,0),1,scale=(.8,2.6,.8)),ico(.12*k,mat('#ff7a1a',1.05),e,(0,-.85*k,0),1,scale=(.55,3.6,.55))]
    for o in q: o.visible_shadow=False
    P=[ico(.10*k,mat(('#8f8b8d','#a39e9d')[i%2]),None,(0,0,-9),1,.2,seed=i) for i in range(16)]
    def fn(t):
        p=path(t); e.location=p if p else (0,0,-99); e.rotation_euler=(0,t*9,0)
        for i,o in enumerate(P):
            u=.045*(i+1); w=path(t-u); o.location=(V(w)+V((math.sin(i*5)*.05,-.5,math.cos(i*3)*.05+.1*u))) if w else (0,0,-99); o.scale=(.5+2.2*u,)*3
    on(e,fn); [on(o,lambda t:None) for o in P]; return e
AISLE=(V((.40,6.15,.44)),V((.22,-4.0,.62)))
def s01():   # under the bench, the door behind him
    s=nave(MOON,altar=False); barricade(); cracks((.55,.68,1.25,1.7)); e,h=low(.98,3.15,look=lambda t:(1.18+.02*math.sin(t*5),0,.16-.10*ease((t-1.1)/.5))); low(-1.0,2.95,glass=False,skin=SKS[1],hair='#2b2018'); dust(40,((-1.2,1.6),(1,5),(.1,1.6)))
    return lambda t:aim(s.camera,V((.40+.03*t,5.65-.32*t,.46)),V((.74+.03*t,3.2,.42)),33,.03)
def s02():
    s=nave(MOON,altar=False); barricade(); cracks((.08,.22,.36,.75,.89,1.15)); dust(40,((-1.2,1.2),(-3,1),(.3,2.2)),2)
    [puffs((x,Y0+.2,z),t0,6,.7,.3,('#b3aeab','#9c9798'),i,(.8,1.4),(.03,.075)) for i,(x,z,t0) in enumerate(((-.2,1.6,.1),(.3,1.9,.4),(-.4,1.3,.8)))]
    return lambda t:aim(s.camera,V((.15,.95-.75*t,1.05+.03*t))+shake(t,.02,9),V((0,-4,1.42)),31,-.02)
def s03():   # slower than life: it comes through the door
    s=nave(MOON,door='none',altar=False); tb=.42; e,h=low(.98,3.15,look=lambda t:(1.18,0,-.05)); low(-1.0,2.95,glass=False,skin=SKS[1],hair='#2b2018')
    for sx in (-1,1):
        d=empty('leaf',None,(sx*.74,Y0+.02,0)); [box((.178,.06,2.38),mat(WD3 if i%2 else WD),d,(-sx*(.095+.185*i),0,1.20)) for i in range(4)]; on(d,lambda t,d=d,sx=sx:setattr(d,'rotation_euler',(0,0,sx*1.9*out(max(0,t-tb)/.8))))
    flash((0,Y0+.2,1.25),(tb,),1.1,d=.16); chunks((0,Y0+.2,1.2),tb,3,30,5.2,.13); puffs((0,Y0+.4,.9),tb,26,2.0,1.0,('#b3aeab','#9c9798'),4,(1.6,2.6),(.16,.42),1.2)
    shell(lambda t:(.03,Y0+.2+3.9*(t-tb)**1.12,1.16-.13*(t-tb)) if t>=tb else None,1.15)
    return lambda t:aim(s.camera,AISLE[0]+V((0,-.12*t,0))+shake(t,.03 if t>tb else .006,12),AISLE[1]+V((0,0,.10)),27,.02)
# ---------------------------------------------------------------- Ohio
def barn(x,y,rot=0):
    e=empty('barn',None,(x,y,0),(0,0,rot)); R,W=mat('#a8442f'),mat('#f1e8d6'); box((9,14,5),R,e,(0,0,2.5)); loft([[(-4.7,yy,5),(4.7,yy,5),(3.1,yy,7.6),(0,yy,8.9),(-3.1,yy,7.6)] for yy in (-7.3,7.3)],[mat('#6f6a66'),R],lambda p:1 if abs(p.normal.y)>.8 else 0,e); quads([((0,-7.05,1.8),(1.5,0,0),(0,0,1.8)),((0,-7.36,6.7),(.6,0,0),(0,0,.6))],mat('#6d2c20'),e); quads([((sx*1.5,-7.08,1.8),(.08,0,0),(0,0,1.8)) for sx in (-1,1)]+[((0,-7.08,3.65),(1.6,0,0),(0,0,.09))]+[((0,-7.09,1.8),(sx*1.45,0,1.7),(.05,0,-.05)) for sx in (-1,1)],W,e); tube((6.6,1,0),(6.6,1,9.5),1.7,1.7,mat('#c9c2b4'),e,12); ico(1.72,mat('#8f9aa2'),e,(6.6,1,9.5),2,scale=(1,1,.7)); return e
def s04():
    s=reset(FARM); terrain(600,44,.5,40,('#b7a24e','#c4af58','#a89446'),(0,200,-.5),3); ridge(420,26,'#8fa878',3,1500,160,0,-4); barn(-5.5,30,.35); rd=random.Random(2)
    M=[mat(c) for c in ('#8f9a45','#a3a84f','#c2a94e')]; Q=[[],[],[]]
    for r_ in range(9):
        for k in range(60):
            x,y=1.75+r_*.8+rd.uniform(-.1,.1),1.5+k*.48; h=rd.uniform(1.0,1.5); a=rd.uniform(0,pi); Q[k%3].append(((x,y,h/2),(.05*math.cos(a),.05*math.sin(a),0),(0,0,h/2))); [Q[(k+j)%3].append(((x+.16*math.cos(a+j*2.4),y+.16*math.sin(a+j*2.4),h*(.45+.18*j)),(.17*math.cos(a+j*2.4),.17*math.sin(a+j*2.4),.08),(0,.035,.0))) for j in range(3)]
    [quads(q,m) for q,m in zip(Q,M)]; quads([((0,60,.03),(1.5,0,0),(0,62,0))],mat('#cdb584')); [tree((x,y,0),h,i,('#7f9a45','#93a84e','#b39a48')) for i,(x,y,h) in enumerate(((-15,40,10),(5,48,9),(-20,26,8)))]
    J=fig('#8a9cb0','#4f5f80',SKL,HRL,loc=(0,0,0),h=1.70); march(J,lambda t:(-.35+.02*t,5.4+1.25*t,.03),5.0,0,False); hat_on(J['head'],'fedora',.06,.94,'#d9bd7a'); [quads([((sx*.09,.145,.22),(.03,0,0),(0,0,.26)),((sx*.09,-.150,.22),(.03,0,0),(0,0,.26))],mat('#4f5f80'),J['body']) for sx in (-1,1)]
    p=empty('pail',J['foreR'],(0,0,-.34)); on(p,lambda t:setattr(p,'rotation_euler',(.3*math.sin(t*5),0,0))); tube((0,0,-.40),(0,0,-.12),.11,.14,mat('#a9b4ba'),p,9); [cloud(18,i,None,(-70+i*55,330,95+(i%2)*22)) for i in range(4)]
    return lambda t:aim(s.camera,V((.55-.1*t,.6+.75*t,1.35+.1*t)),V((-1.6,24,3.3)),31,.0)
def flagpole(x,y,h=7,z=5): tube((x,y,0),(x,y,h),.05,.035,mat('#e8e4da'),None,6); flag_us(None,(x,y,z),2.2,1.2)
def school(x=0,y=34):
    e=empty('school',None,(x,y,0)); B,W=mat('#a8604a'),mat('#efe4cc'); box((26,9,9),B,e,(0,0,4.5)); box((26.6,9.6,.6),W,e,(0,0,9.2)); box((6.5,1.5,10.4),B,e,(0,-4.9,5.2)); box((7,1.9,.5),W,e,(0,-4.9,10.5)); quads([((-11+i*2.45,-4.54,z),(.8,0,0),(0,0,1.0)) for i in range(10) if abs(-11+i*2.45)>3.4 for z in (2.6,6.4)],mat('#5a7088'),e); quads([((x_,-5.68,6.6),(.7,0,0),(0,0,1.1)) for x_ in (-1.8,0,1.8)],mat('#5a7088'),e); quads([((0,-5.68,1.7),(1.5,0,0),(0,0,1.7))],W,e); quads([((sx*.62,-5.70,1.5),(.56,0,0),(0,0,1.4)) for sx in (-1,1)],mat('#5b3a2c'),e); [box((5-i*.6,.6,.18),W,e,(0,-7.4+i*.6,.09+i*.18)) for i in range(3)]; return e
def s04b():   # out of the school, into the uniform: a portrait
    s=reset({**FARM,'sun':(-.45,.62,.50),'ao':.4,'fogd':210}); terrain(400,30,.2,30,('#8aa052','#97ac5c','#7f9549'),(0,-120,-.2),3); q=school(0,-24); q.rotation_euler=(0,0,pi); [tree((x,-20,0),9,i,('#7f9a45','#93a84e')) for i,x in enumerate((-12,12.5))]
    b,h=me(False,crop=False); crop_hair(h,HRL); lib('parlatore').HRC=HRL; lib('parlatore').trim(h); b.location=(0,0,.72); quads([((sx*.105,.226,.075),(.022,0,0),(0,0,.022)) for sx in (-1,1)],mat('#e0b84e'),b); on(h,lambda t:setattr(h,'rotation_euler',(.01*math.sin(t*2),0,-.40+.42*ease((t-.15)/.8)))); on(b,lambda t:setattr(b,'location',(0,0,.72+.005*math.sin(t*2))))
    return lambda t:aim(s.camera,V((-.34+.10*t,2.75-.16*t,1.20)),V((.02,0,1.02)),40,.0)
def queen(x,y,yaw,v,men=700):
    e=liner(men=men,funnels=((36,25),(-16,24))); d=V((-math.sin(yaw),math.cos(yaw),0)); lib('davis').wake(e); on(e,lambda t:(setattr(e,'location',V((x,y,0))+d*v*t),setattr(e,'rotation_euler',(.004*math.sin(t*.9),.010*math.sin(t*.7),yaw)))); return e
def s06():
    s=reset(SEAL); lib('davis').sea(); queen(-20,60,-1.75,20); [cloud(120+i*22,i,None,(-1300+i*560,3000+150*(i%2),360+70*(i%3)),n=5) for i in range(5)]; lib('davis').gulls((60,-130,60),4,2)
    return lambda t:aim(s.camera,V((330-12*t,-420+10*t,62+9*t)),V((0+12*t,60,22)),37,.0)
def truck(x,y,rot=0,v=0,men=0,seed=0,star=True):
    """US 2.5 ton truck, nose +Y"""
    e=empty('truck',None,(x,y,0),(0,0,rot)); C,K,D,G=mat('#6b6a3d'),mat('#2a2826'),mat('#4f4e30'),mat('#8fa6ac'); box((2.1,6.0,.22),D,e,(0,-.2,.85)); loft([[(-.62,3.1,.75),(.62,3.1,.75),(.55,3.1,1.65),(-.55,3.1,1.65)],[(-.72,1.6,.75),(.72,1.6,.75),(.66,1.6,1.85),(-.66,1.6,1.85)]],C,None,e); quads([((x_,3.13,1.2),(.035,0,0),(0,0,.36)) for x_ in (-.36,-.18,0,.18,.36)],K,e); box((1.95,1.3,.95),C,e,(0,.95,1.35)); loft([[(-.95,.35,1.8),(.95,.35,1.8),(.95,1.55,1.8),(-.95,1.55,1.8)],[(-.86,.40,2.55),(.86,.40,2.55),(.86,1.35,2.55),(-.86,1.35,2.55)]],[C,G],lambda p:0 if abs(p.normal.z)>.5 else 1,e); box((2.0,1.3,.08),mat('#7d7650'),e,(0,.85,2.58))
    [ico(.13,mat('#e8e6d2'),e,(sx*.68,3.08,1.5),1) for sx in (-1,1)]
    if men==0: loft([[(-1.08,yy,1.0),(1.08,yy,1.0),(1.08,yy,2.35),(.65,yy,2.95),(-.65,yy,2.95),(-1.08,yy,2.35)] for yy in (.25,-3.3)],mat('#8a8258'),None,e)
    else: [box((.08,3.6,.75),C,e,(sx*1.05,-1.5,1.35)) for sx in (-1,1)]; [gi(i,(0,0,0),0,False)['root'].__setattr__('parent',e) for i in range(0)]
    for y_ in (2.35,-1.5,-2.7): [tube((sx*.80,y_,.48),(sx*1.08,y_,.48),.48,.48,K,e,12) for sx in (-1,1)]
    if v: d=V((-math.sin(rot),math.cos(rot),0)); on(e,lambda t:setattr(e,'location',V((x,y,.02*math.sin(t*13+seed)))+d*v*t))
    return e
def s06b():   # Patton's army on the road
    s=reset(MARCH); terrain(600,44,.8,40,('#8f8a56','#9c965e','#7f7a4c'),(0,180,-.9),6); quads([((0,140,.02),(3.8,0,0),(0,160,0))],mat('#b5a27e')); ridge(300,26,'#9aa598',3,1300,130,0,-6); rd=random.Random(3)
    for i in range(12): x=(-6.4 if i%2 else 6.4); y=8+i*7; tube((x,y,0),(x,y,rd.uniform(7,9)),.16,.09,mat('#6b5a4c'),None,5); [tube((x,y,4+k),(x+rd.uniform(-1.6,1.6),y+rd.uniform(-1,1),6+k*1.1),.05,.02,mat('#6b5a4c'),None,4) for k in range(4)]
    [lib('davis').tank(1.5,17+i*12,pi,4.6,i) for i in range(3)]; [march(gi(i,rot=pi),lambda t,i=i:(-2.4+.35*(i%2),7.2+i*1.7-1.25*t,.02),4.9,i*1.7) for i in range(9)]
    return lambda t:aim(s.camera,V((-.6-.1*t,-.6+.25*t,1.65+.2*t)),V((-.2,14,2.1)),32,.01)
# ---------------------------------------------------------------- Neuendorf, from outside
def chapelx(x,y,rot=0,door=True):
    e=empty('chapel',None,(x,y,0),(0,0,rot)); W,R=mat('#d9d2c2'),mat('#5d5560'); box((7,13,3.7),W,e,(0,6.5,1.85)); loft([[(-3.9,yy,3.6),(3.9,yy,3.6),(0,yy,6.6)] for yy in (-.4,13.4)],[R,W],lambda p:1 if abs(p.normal.y)>.8 else 0,e); box((1.7,1.7,2.0),W,e,(0,1.3,6.9)); loft([ring_z(7.9,1.45,1.45,4),ring_z(10.4,.05,.05,4)],R,None,e,'spire',(0,1.3,0)); quads([((0,.43,7.1),(.36,0,0),(0,0,.5))],mat('#2c3050'),e); quads([((0,1.3,10.8),(.035,0,0),(0,0,.55)),((0,1.29,10.95),(.26,0,0),(0,0,.035))],mat('#c9b27a'),e)
    quads([((sx*3.52,y_,2.1),(0,.45,0),(0,0,.8)) for sx in (-1,1) for y_ in (2.6,5,7.4,9.8)],mat('#2c3557'),e); quads([((0,-.03,1.35),(.95,0,0),(0,0,1.38))],mat('#b7ab98'),e)
    if door: quads([((0,-.05,1.2),(.74,0,0),(0,0,1.2))],mat('#5c3f2b'),e); quads([((x_,-.06,1.2),(.012,0,0),(0,0,1.2)) for x_ in (-.37,0,.37)],mat('#33231a'),e)
    else: quads([((0,-.05,1.2),(.74,0,0),(0,0,1.2))],mat('#1a1d34'),e)
    ob=quads([((0,-.04,4.7),(.35,0,0),(0,0,.35))],mat('#2c3557'),e); return e
def town(look=OUT,cx=-7,cy=36,fl=()):
    s=reset(look); terrain(500,60,.22,9,('#6a6a4c','#747353','#5f6046'),(0,120,-.2),5); quads([((0,29.5,.03),(70,0,0),(0,1.9,0))],mat('#8c8272')); chapelx(cx,cy); H=lib('davis').house; H((7.5,40,0),.05,(10,8,4.6),'#cfc5b2','#6a5560'); H((17,48,0),-.2,(9,8,5),'#c4b8a6','#5d5058'); H((-19,46,0),.2,(9,8,4.8),'#c9beaa','#655462'); H((1,62,0),.0,(13,8,5.2),'#bdb2a2','#5d5058'); H((-9,66,0),.1,(9,8,5),'#c9beaa','#6a5560'); box((9,.5,1.5),mat('#a59c8e'),None,(.2,43,.75)); box((.5,9,1.5),mat('#a59c8e'),None,(12.9,37,.75))
    ridge(190,34,'#3b4876',4,900,90,0,-6); ridge(150,16,'#2f3a64',6,800,70,40,-4); rd=random.Random(4)
    for x,y in ((-13,34),(13.5,33),(23,40),(-26,38)): tube((x,y,0),(x,y,5.5),.2,.1,mat('#3d3a48'),None,5); [tube((x,y,2.6+k*.5),(x+rd.uniform(-2,2),y+rd.uniform(-1,1),5+k*.5),.07,.02,mat('#3d3a48'),None,4) for k in range(7)]
    if fl: [flash(p,ts,r) for p,ts,r in fl]
    return s
def moon(x,y,z,r=9): d=V((x,y,z)); disc(None,d,-d,r,mat('#f3f1dc',1.05,1,False),24)
def s07():
    s=town(); moon(-70,420,170,13); lib('craig').stars(60,3,700,(60,520),330)
    for i in range(6): march(gi(i,glass=False),lambda t,i=i:(1.6-i*.95,13.5-i*1.0+1.05*t,.02),4.2,i*1.4,True,.32)
    return lambda t:aim(s.camera,V((2.8-.35*t,.2+.55*t,2.5-.15*t)),V((-1.2,36,4.5)),32,.0)
FIELD=dict(OUT,sun=(-.50,-.62,.50))
def s08():   # the front man
    s=reset({**OUT,'sun':(.30,-.78,.42),'sunp':3.0,'fogd':60}); terrain(300,60,.25,8,('#6a6a4c','#747353','#5f6046'),(0,60,-.2),5); ridge(120,18,'#2f3a64',4,700,70,0,-3); moon(38,300,86,8); lib('craig').stars(40,5,700,(80,560),330)
    for i in range(6): march(gi(i,rot=pi,glass=i==0),lambda t,i=i:((.0,-1.15,1.2,-1.9,.75,-.7)[i],3.1+i*1.35-1.0*t,.0),4.1,i*1.9,True,.32)
    return lambda t:aim(s.camera,V((-.45+.05*t,-.1-.80*t,1.25)),V((.05,3.4-.9*t,1.33)),33,.02)
def s08b():
    f=[((5.0,35.8,2.6),(.18,.31,.44,.9,1.03,1.16),.55),((9.4,35.8,2.6),(.30,.43,.8,1.1,1.3),.5),((1.6,42.6,1.7),(.24,.36,.6,.95,1.2,1.4),.6),((15,43,2.7),(.4,.7,1.05,1.35),.5)]; s=town(fl=f); tracers([(5,35.6,2.6),(1.6,42.4,1.7),(9.4,35.6,2.6)],(-.6,6,1.7),16,.26,.09,2,'#ffb35a',3.5,1.6,.022,.18)
    for i,(x,y) in enumerate(((.55,9.2),(-1.2,8.0),(1.9,7.3),(-2.6,6.6))):
        J=gi(i); t0=.26+.07*i
        def fn(t,J=J,x=x,y=y,t0=t0):
            k=ease((t-t0)/.34); u=min(t,t0+.2); pose(J,legL=1.45*k+.2*(1-k),shinL=-1.5*k-.2,legR=-.12*k-.2*(1-k),shinR=-1.45*k-.1,body=-.30*k-.04); J['root'].location=(x,y+1.0*u,-.47*k); reach(J,'R',(.16,.2,.14)); reach(J,'L',(-.12,.24,.30),wrist=.29)
        on(J['body'],fn); hold(J)
    return lambda t:aim(s.camera,V((-.5,3.2+.25*t,1.55-.25*ease((t-.25)/.4)))+shake(t,.05 if t>.2 else .01,10),V((1.0,30,3.0)),33,-.03*ease((t-.25)/.3))
def s10():   # across the road to the only door
    f=[((9.4,35.8,2.6),(.1,.5,.9,1.3,1.7,2.0),.5),((3.6,36.0,1.6),(.3,.42,.8,1.25,1.6,1.9),.55)]; s=town(cx=-2.2,cy=33.5,fl=f); tracers([(9.4,35.6,2.6),(5,42,1.7)],(-4,22,1.8),16,.24,.10,3,'#ffb35a',3.5,1.7,.025)
    for i,(x,y,tx) in enumerate(((-.3,20.5,-1.9),(-1.6,18.8,-2.4),(1.1,18.2,-2.0),(-.6,16.8,-2.5))): run(gi(i,glass=False),lambda t,x=x,y=y,tx=tx:(x+(tx-x)*min(1,t/2.6),y+4.4*t,0),i*1.7,3.0,.10)
    return lambda t:aim(s.camera,V((.9-.35*t,13.6+3.6*t,1.45))+shake(t,.07,7),V((-1.6,34,3.0-.2*t)),32,.02*math.sin(t*4))
def s11():   # benches against the door
    s=nave({**MOON,'sun':(.45,.62,.62),'sunp':2.8},altar=False,shade=False); cracks((.1,.22,.6,.72,1.0,1.3)); M,M2=mat(WD),mat(WD2); p=pew(-1.15,1.15,-2,M,M2); on(p,lambda t:setattr(p,'location',(0,-1.75-1.70*out(t/.75),0))); q=pew(-1.0,1.0,0,M,M2); on(q,lambda t:setattr(q,'location',(.05,-.45-2.45*ease((t-.35)/1.05),0)))
    for i,(x,o,t0) in enumerate(((-.62,p,0),(.66,p,0),(.10,q,.35))):
        J=gi(i+1 if i<2 else 0,rot=pi,gun=False,glass=i==2)
        def fn(t,J=J,x=x,o=o,i=i):
            pose(J,legL=.75+.35*math.sin(t*9+i),shinL=-.7,legR=-.45+.35*math.sin(t*9+i+pi),shinR=-.45,body=-.62,head=.35); J['root'].location=(x,o.location.y+1.02,-.10); [reach(J,S,(sx*.20,.50,.42),(sx,0,-.7)) for S,sx in (('R',1),('L',-1))]
        on(J['body'],fn); hold(J)
    dust(30,((-1.2,1.2),(-3,1),(.2,2)),2); return lambda t:aim(s.camera,V((-1.15+.12*t,2.7-.35*t,1.55)),V((.05,-3.6,1.25)),30,.02)
def s11b():   # two men go down beside the aisle
    s=nave(MOON); cracks((.3,.5,1.2)); 
    for i,(x,y,t0) in enumerate(((.95,2.62,.05),(-1.0,2.45,.25))):
        J=gi(0 if i==0 else 2,gun=False,glass=i==0)
        def fn(t,J=J,x=x,y=y,t0=t0,i=i):
            u=max(0,t-t0); a=u*7+i*2; g=.62*min(u,1.45); J['root'].rotation_euler=(-1.50,0,.05*math.sin(a)); J['root'].location=(x+.035*math.sin(a),y-1.15+g,.17); k=1 if u<1.45 else 0; pose(J,head=(.98,0,.10*math.sin(a*.5)),legL=(.25+.25*math.sin(a)*k,0,0),legR=(.25-.25*math.sin(a)*k,0,0),shinL=-.35,shinR=-.35)
            for S,sx,q in (('R',1,0),('L',-1,pi)): reach(J,S,(sx*.17,.10,.74+.12*math.sin(a+q)*k),(sx,.1,.1))
        on(J['body'],fn); hold(J)
    dust(36,((-1.4,1.4),(0,4),(.1,1.2)),3); return lambda t:aim(s.camera,V((-.02+.02*t,7.45-.22*t,.80-.08*t)),V((.0,1.6,.20)),27,-.02)
def s12():
    s=nave({**MOON,'sun':(-.45,-.62,.55),'sunp':1.9,'sunc':'#f0dcc8'},row=[],shade=False)
    for i,(x,y,r_) in enumerate(((-.98,7.55,-.25),(1.02,7.6,.3),(.02,7.45,.05))):
        J=gi(i+1); kneel(J,.0,-.20-.08*(i==2)); J['root'].location.x=x; J['root'].location.y=y; J['root'].rotation_euler=(0,0,pi+r_); on(J['head'],lambda t,J=J,i=i:setattr(J['head'],'rotation_euler',(.10+.04*math.sin(t*3+i),0,.35*math.sin(t*1.3+i*2))))
    dust(40,((-1.6,1.6),(5,8),(.4,2.6)),4,cols=('#ffd99a','#aebbe0')); return lambda t:aim(s.camera,V((.35-.18*t,2.4+.45*t,1.25)),V((0,8.0,1.18)),29,.0)
def s13():   # across the courtyard, one gun
    s=town({**OUT},cx=-3.2,cy=33.5); tg=.42; g=empty('gun0'); G_=at_gun(g); g.location=(9.0,19,0); g.scale=(.9,)*3; d=(V((-3.2,33.4,0))-V((9,19,0))); yaw=math.atan2(-d.x,d.y); g.rotation_euler=(0,0,yaw); u=d.normalized(); m=V((9,19,1.05))+u*3.7; flash(m,(tg,),.7,d=.13); puffs(m-V((0,0,.6)),tg,16,2.2,.6,('#b3aeab','#9c9798'),3,(.9,1.6),(.12,.32))
    shell(lambda t:m+(V((-3.2,33.4,1.25))-m)*((t-tg)/.62) if tg<=t<tg+.62 else None,1.6); flash((-3.2,33.3,1.3),(tg+.62,),1.0,d=.2); chunks((-3.2,33.2,1.2),tg+.62,2,20,4.5,.2,d=(.2,-1,.6)); puffs((-3.2,33,.6),tg+.62,24,3,1.6,('#b3aeab','#9c9798'),5,(1.2,2),(.35,.8),1)
    return lambda t:aim(s.camera,V((13.2-.3*t,11.2+.3*t,2.9))+shake(t,.10 if t>tg else .01,12),V((.9,30,.2)),30,.0)
def s13b():   # past them, into the altar
    s=nave(MOON,door='none',altar=False); H=at('s13b',HIT1); A_=mat('#d6cdbd'); A2=mat('#c2b8a8'); box((3.6,1.9,.16),mat('#9a8f86'),None,(0,8.6,.08)); cross(9.55); B=[]
    for i in range(5):
        for j in range(3): B.append(rigid(box((.385,.72,.295),A_ if (i+j)%2 else A2,None,(-.80+.40*i,8.75,.32+.31*j)),(.19,.36,.145)))
    for i in range(3): B.append(rigid(box((.70,.82,.07),mat('#efe8d8'),None,(-.73+.73*i,8.75,1.135)),(.35,.41,.035)))
    for sx in (-1,1): e=cand(sx*.8,8.75,1.20); on(e,lambda t,e=e:setattr(e,'scale',(1,)*3 if t<H else (.0001,)*3)); B.append(rigid(tube((0,0,-.2),(0,0,.2),.03,.03,mat('#c9a24c')),(.05,.05,.2),hold=9)); B[-1]['o'].location=(sx*.4,9.2,.42)
    [B.append(rigid(o,(3.2,.10,1.8),fixed=True)) for o in (box((6.4,.2,3.6),mat('#b4aea8'),None,(0,9.72,1.8)),)]
    simulate(B,2.4,.16,[dict(t=H,pos=(0,9.05,.45),radius=2.4,speed=7.5)])
    shell(lambda t:(-.25+.28*max(0,t)/H,-1.5+(9.9)*max(0,min(1,(t/H)))**1.35,1.12-.12*(t/H)) if 0<=t<H else None,.8); low(.98,3.15,look=lambda t:(1.0-.45*ease((t-.7)/.3),0,.1)); low(-1.0,2.95,glass=False,skin=SKS[1],hair='#2b2018',look=lambda t:(.9-.4*ease((t-.7)/.3),0,0))
    flash((0,8.4,1.0),(H,),.75,d=.17); lib('pirga').blast((0,8.5,.4),H,.17); puffs((0,8.2,.5),H+.12,34,3.0,1.6,('#b9b0a6','#a39b96','#c9b8a2'),6,(1.6,2.6),(.18,.48),1.2); chunks((0,8.2,.9),H,7,22,4.6,.11,('#d6cdbd','#c2b8a8',WD),(0,-1,.45))
    return lambda t:aim(s.camera,V((.20-.02*t,.55+.12*t,.66))+shake(max(0,t),.10*math.exp(-2.5*max(0,t-H)) if t>H else .012,13),V((.02,8.8,1.02)),27,-.02)
def grenade(par=None):
    e=empty('gren',par); tube((0,-.18,0),(0,.10,0),.013,.013,mat('#a98a5c'),e,6); tube((0,.10,0),(0,.21,0),.036,.036,mat('#5c6354'),e,9); return e
def s14():   # two of them come through the hole where the door was
    s=nave(MOON,door='none',altar=False); H=at('s14',HIT2); e0,h0=low(.98,3.15,look=lambda t:(1.05-.55*ease((t-.95)/.25),0,-.1)); chunks((0,-3.2,.3),-3,9,26,1.2,.13,d=(0,1,0)); [pew(-1.1,1.1,-3.0,mat(WD),mat(WD2)).__setattr__('rotation_euler',(1.4,.1,.5))]
    G=[]
    for i,(x0,x1,y1,t0) in enumerate(((-.2,.12,2.3,.12),(.3,-.25,1.5,.50))):
        g=grenade(); g.scale=(2.0,)*3
        def fn(t,g=g,x0=x0,x1=x1,y1=y1,t0=t0,i=i):
            u=t-t0
            if u<0 or t>=H: g.scale=(.0001,)*3; return
            g.scale=(2.0,)*3; k=min(1,u/.95); y=Y0+(y1-Y0)*(1-(1-k)**1.5); z=.05+abs(math.cos(min(1,k*1.05)*pi*2.4))*1.35*(1-k)**1.6; g.location=(x0+(x1-x0)*k,y,z); g.rotation_euler=(u*11 if k<.85 else 0,0,1.2+k*3)
        on(g,fn)
    flash((.05,.9,.4),(H,),.6,d=.13); lib('pirga').blast((.05,.9,.1),H,.13,(0,1)); puffs((.05,.9,.2),H+.10,30,2.2,1.4,('#b9b0a6','#a39b96','#8f8a8c'),8,(1.2,2),(.14,.38),1); dust(40,((-1.4,1.4),(-2,5),(.1,2)),5,(.004,.014))
    return lambda t:aim(s.camera,V((.30,6.25-.16*t,.60))+shake(t,.12 if t>H else .012,13),V((.12,-1.2,.62)),27,.03)
def s15():   # it takes most of it
    s=nave({**MOON,'fog':'#5c5a70','fogd':22,'sun':(-.35,.72,.55),'sunp':3.0,'sunc':'#ecd9c8'},altar=False,door='none',shade=False); e,h=low(.98,3.15,glass=False,look=lambda t:(.80+.03*math.sin(t*19)*math.exp(-t),0,.12)); HP=0
    for i,(t0,x,y,z) in enumerate(((.10,.86,3.86,.70),(.34,1.12,3.80,.76),(.52,.80,3.72,.80),(.85,1.0,3.88,.74),(1.1,.84,3.75,.82))): flash((x,y,z),(t0,),.035,d=.07); chunks((x,y,z),t0,i,5,1.7,.022,('#ffcf7a','#b9b0a8'),(0,.6,.9),4,1.0)
    dust(60,((-.4,2),(2.4,4.8),(.1,1.6)),6,(.004,.013),('#b9b6cc','#8f90b4'),(.1,.05,-.25)); 
    return lambda t:aim(s.camera,V((.55+.05*t,5.5-.14*t,.66))+shake(t,.045*math.exp(-1.4*(t%.4)),14),V((.88,3.4,.47)),36,.05)
def s15b():   # what is left of them on the floor
    s=nave({**MOON,'fog':'#4a4a62','fogd':20,'sun':(.55,.42,.45),'sunp':3.6},altar=False,door='none',shade=False); e=empty('specs',None,(.32,3.2,0),(0,0,.42)); e.scale=(1.7,)*3; q=empty('q',e,(0,-.10,-.045),(.29,.0,0)); specs(q,.040,.17,.058,.040,True,.0042); disc(q,(.058,.168,.040),(0,1,0),.036,mat('#a9bdea',.9),12); K=mat('#3a4264'); [quads([((.058+a,.1705,.040+b),(c*.5,0,d*.5),(-d*.03,0,c*.03))],K,q) for a,b,c,d in ((0,.0,.06,.022),(.008,.006,-.018,.05),(-.012,-.008,.03,-.03))]
    [obj('glass',[(a,b,.004),(a+.026,b+.010,.004),(a+.010,b+.030,.012)],[(0,1,2)],mat('#c3d1f0',1),None,e) for a,b in ((-.10,.13),(-.05,.16),(-.14,.10),(-.02,.12),(-.08,.19))]
    rd=random.Random(4); [ico(rd.uniform(.008,.028),mat(('#d6cdbd','#a59a94',WD)[i%3]),None,(rd.uniform(-.7,1.3),rd.uniform(2.3,3.05) if i%2 else rd.uniform(3.6,4.6),.012),1,.2,seed=i) for i in range(46)]; dust(70,((-.5,1.1),(2.6,4.2),(.02,.9)),7,(.002,.006),('#c4c6da','#9498b8'),(.05,.02,-.16))
    return lambda t:aim(s.camera,V((.14+.04*t,4.25-.10*t,.46-.03*t)),V((.31,3.2,.03)),37,.03)
def s16():   # he lifts his head
    s=nave({**MOON,'fog':'#5c5a70','fogd':24,'sun':(-.35,.72,.55),'sunp':2.8,'sunc':'#d9dcf0'},altar=False,door='none',shade=False); K=lambda t:ease((t-.12)/.75); e,h=low(.98,3.15,glass=False,look=lambda t:(.42+.80*K(t),0,.18-.30*ease((t-.65)/.5))); dust(60,((-.4,2),(2.4,4.8),(.05,1.4)),8,(.003,.009),('#c4c6da','#9498b8'),(.05,.02,-.12)); rd=random.Random(3); [ico(rd.uniform(.015,.04),mat(('#d6cdbd','#a59a94')[i%2]),None,(rd.uniform(-.2,1.5),rd.uniform(3.9,4.8),.02),1,.2,seed=i) for i in range(26)]
    return lambda t:aim(s.camera,V((.55,5.4-.16*t,.54)),V((.88,3.4,.22)),36,.02)
# ---------------------------------------------------------------- hospital, and back
def s17():
    s=reset({**ROOM,'sun':(-.45,-.55,.62)}); box((9,9,.1),mat('#a08f70'),None,(0,1,-.05)); quads([((0,3.4,1.9),(5,0,0),(0,0,1.95))],mat('#d8caa0')); [quads([((x,3.38,1.9),(.012,0,0),(0,0,1.95))],mat('#b9aa80')) for x in (-3,-1.8,-.6,.6,1.8,3)]; tube((1.0,3.0,0),(1.0,3.0,4),.05,.05,mat('#8a6a48'),None,6); P=lib('pirga'); P.bed((.15,1.55,0),pi/2,'#7d7f52')
    b,h=me(False,False,shirt='#d5dcd8',arms=()); b.location=(-.05,1.55,.80); b.rotation_euler=Matrix(((0,0,-1),(-1,0,0),(0,1,0))).to_euler(); loft([[(x_,y_-.02,z) for x_,y_,z in ring_z(zz,w_,d_,12)] for zz,w_,d_ in ((.30,.166,.184),(.36,.162,.182))],mat('#f7f2e6'),None,h); on(h,lambda t:setattr(h,'rotation_euler',(0,0,-.10-.75*ease((t-.15)/.7))))
    loft([[(x,1.55+y*w,.70+z) for y,z in ((-.44,-.12),(-.42,.12),(-.24,.32),(.0,.37),(.24,.32),(.42,.12),(.44,-.12))] for x,w in ((-.18,1.0),(-.14,1.06),(0,1.06),(.45,1.0),(.95,.9),(1.12,.8))],mat('#7d7f52'),None)
    N=person('#eef0ec','#eef0ec',SKS[2],'#6b4426',1.66,'#eef0ec',loc=(.42,2.55,0),rot=pi*.86); [box((.024,.02,.022),mat('#2b2018'),N,(sx*.045,.133,1.672)) for sx in (-1,1)]; box((.20,.16,.09),mat('#f7f7f2'),N,(0,-.03,1.86)); [arm(N,(sx*.21,0,1.4),(sx*.27,.10,1.16),(sx*.10,.30,1.12),mat('#eef0ec'),mat(SKS[2])) for sx in (-1,1)]; box((.24,.02,.30),mat('#c9a35a'),N,(0,.34,1.14),(-.5,0,0))
    return lambda t:aim(s.camera,V((-.20+.07*t,-1.75+.12*t,1.75)),V((-.05,1.7,1.12)),33,.02)
def s17b():   # along the Rhine
    s=reset({**MARCH,'fogd':420,'sun':(-.5,-.5,.5)}); quads([((-34,150,-.6),(30,0,0),(0,190,0))],mat('#7fa0b4')); quads([((-34+((i*37)%50-25),8+i*5,-.57),(3.5,0,0),(0,.10,0)) for i in range(50)],mat('#c3d3d8')); quads([((22,150,-.05),(26,0,0),(0,190,0))],mat('#8f9458')); quads([((0,150,.0),(2.6,0,0),(0,190,0))],mat('#bba983')); ridge(300,42,'#7f9476',4,1300,130,0,-6); ridge(420,80,'#93a596',3,1500,150,0,-8)
    for i in range(12): march(gi(i,glass=i==1),lambda t,i=i:((-.95 if i%2 else .95),4.4+i*1.35+1.3*t,.0),4.9,i*1.3)
    truck(6.2,16,0,4.0); [tree((8.5+(i%2)*3,14+i*11,0),7+i%3,i,('#8a9a55','#7b8d4c')) for i in range(7)]
    return lambda t:aim(s.camera,V((-.1+.1*t,.2+1.0*t,1.9)),V((-3.2,34,4.4)),32,.0)
# ---------------------------------------------------------------- Ohrdruf: no people but the soldiers who came to see
def wire(x0,x1,y,rot=0,loc=None,h=3.0,step=3.0):
    e=empty('wire',None,loc or (0,0,0),(0,0,rot)); n=int((x1-x0)/step); P=mat('#7d7a74')
    for i in range(n+1): x=x0+i*step; tube((x,y,0),(x,y,h),.085,.075,P,e,5); tube((x,y,h),(x,y-.45,h+.38),.07,.05,P,e,5)
    quads([(((x0+x1)/2,y,.25+.30*k),((x1-x0)/2,0,0),(0,0,.011)) for k in range(10)]+[(((x0+x1)/2,y-.18*k,h+.12*k),((x1-x0)/2,0,0),(0,0,.011)) for k in range(4)],mat('#55524e'),e)
    quads([((x0+.6*k,y,.25+.30*(k*7%10)),(.05,0,.05),(.012,0,-.012)) for k in range(int((x1-x0)/.6))],mat('#55524e'),e); return e
def hutw(x,y,rot=0,L=22,broken=0):
    e=empty('hut',None,(x,y,0),(0,0,rot)); W,D=mat('#7c7266'),mat('#3d3a38'); box((8,L,2.8),W,e,(0,0,1.6)); loft([[(-4.4,yy,2.95),(4.4,yy,2.95),(0,yy,4.7)] for yy in (-L/2-.3,L/2+.3)],[mat('#5c5a58'),W],lambda p:1 if abs(p.normal.y)>.8 else 0,e); quads([((sx*4.02,-L/2+1.6+i*2.6,1.9),(0,.55,0),(0,0,.42)) for sx in (-1,1) for i in range(int(L/2.6))]+[((0,-L/2-.02,1.35),(.55,0,0),(0,0,1.05))]+[((sx*2.3,-L/2-.02,1.9),(.5,0,0),(0,0,.42)) for sx in (-1,1)],D,e); quads([((-4+i*.5,-L/2-.03,1.6),(.012,0,0),(0,0,1.4)) for i in range(17)],mat('#675e54'),e); return e
def tower(x,y,h=6.5):
    e=empty('tower',None,(x,y,0)); W=mat('#6b6258'); [tube((sx*1.4,sy*1.4,0),(sx*1.0,sy*1.0,h),.12,.10,W,e,5) for sx in (-1,1) for sy in (-1,1)]; [tube((-1.3,sy*1.3,1),(1.1,sy*1.1,h-1),.06,.06,W,e,4) for sy in (-1,1)]; box((2.8,2.8,.15),W,e,(0,0,h)); box((2.8,2.8,1.0),W,e,(0,0,h+.55)); [tube((sx*1.25,sy*1.25,h+1),(sx*1.25,sy*1.25,h+2.4),.06,.06,W,e,4) for sx in (-1,1) for sy in (-1,1)]; loft([ring_z(h+2.4,2.4,2.4,4),ring_z(h+3.3,.05,.05,4)],mat('#55524f'),None,e); return e
def camp(look=GREY,gate=0):
    s=reset(look); terrain(500,60,.12,7,('#8d857a','#968e82','#827a70'),(0,120,-.1),5); quads([((0,20,.025),(2.0,0,0),(0,50,0))],mat('#a39a8c')); wire(-32,-2.4,14); wire(2.4,32,14); tower(-7.2,17.5); P=mat('#5d564d')
    for sx in (-1,1): box((.32,.32,4.2),P,None,(sx*2.35,14,2.1))
    box((5.3,.28,.30),P,None,(0,14,4.15))
    for sx in (-1,1): g=empty('gate',None,(sx*2.15,14,0),(0,0,-sx*1.35)); [box((2.05,.09,.10),P,g,(-sx*1.03,0,z)) for z in (.3,1.6,2.9)]; [box((.08,.08,2.7),P,g,(-sx*x,0,1.6)) for x in (.04,2.0)]; quads([((-sx*1.03,0,.55+.27*k),(1.0,0,0),(0,0,.010)) for k in range(9)],mat('#55524e'),g)
    for i in range(4): hutw(-10.5,31+i*0+i*27,0); hutw(10.5,31+i*27,0)
    ridge(170,20,'#8f9593',4,900,90,0,-4); rd=random.Random(6); [tree((-60+i*7.5+rd.uniform(-2,2),130+rd.uniform(-8,8),0),rd.uniform(11,16),i,('#6f7874','#7a837e'),cone=True) for i in range(17)]; return s
def s18():   # a road into the woods
    s=reset({**GREY,'fogd':42,'sunc':'#f0e6d2'}); terrain(300,50,.2,9,('#7f7a62','#8a846a','#756f59'),(0,80,-.2),5); quads([((0,60,.03),(2.3,0,0),(0,70,0))],mat('#a0968a')); rd=random.Random(5)
    for i in range(64): x=rd.choice((-1,1))*rd.uniform(3.8,20); y=rd.uniform(3,75); h=rd.uniform(12,17); tube((x,y,0),(x,y,h*.6),.18,.12,mat('#5a5148'),None,5); [loft([ring_z(h*(.36+.2*k),h*(.17-.04*k),h*(.17-.04*k),7),ring_z(h*(.66+.17*k),.02,.02,7)],mat(('#5b6a5a','#667564','#52604f')[(i+k)%3]),None,None,'fir',(x,y,0)) for k in range(3)]
    for i in range(8): march(gi(i),lambda t,i=i:((-.75 if i%2 else .75),4.2+i*1.3+1.15*t,.0),4.4,i*1.5,True,.34)
    return lambda t:aim(s.camera,V((.05,-.4+.45*t,1.75+.05*t)),V((0,22,2.7)),33,.0)
def s19(): s=camp(); return lambda t:aim(s.camera,V((-.7,-5.2+.16*t,1.75)),V((-.5,14,3.1)),31,.0)   # nothing moves
def s20():   # units brought to see it
    s=camp(); truck(5.6,6.4,.04); rd=random.Random(3)
    for i in range(22): march(gi(i,gun=False),lambda t,i=i:((-.8 if i%2 else .8)+.12*math.sin(i*3),7.6-(i//2)*1.5+.85*t,.02),3.6,i*.9+(i//2),False,.28)
    return lambda t:aim(s.camera,V((7.5-.35*t,-13.5+.3*t,8.6)),V((-.6,12,1.2)),32,.0)
def s21():   # from inside: he comes through
    s=camp({**GREY,'sun':(.45,.60,.66)}); 
    truck(-3.6,1.5,.0); truck(4.6,-1,.1)
    for i,(x,y) in enumerate(((.10,14.6),(-.95,13.2),(1.15,12.8),(-.4,11.4))): march(gi(i,rot=0,gun=False,glass=i==0),lambda t,x=x,y=y:(x,y+1.0*t,.02),3.9,i*1.3,False,.30)
    return lambda t:aim(s.camera,V((-.7,20.6+.1*t,1.6)),V((.05,12.6,1.95)),29,.0)
def s21b():   # he stands there
    s=reset({**GREY,'sun':(.45,.55,.66),'ao':.4,'fogd':60}); terrain(300,40,.12,7,('#8d857a','#968e82','#827a70'),(0,-60,-.1),5); hutw(-8.5,-19,.0); hutw(8.0,-25,0); wire(-30,30,-34); b,h=me(True); b.location=(.04,0,.72); on(h,lambda t:setattr(h,'rotation_euler',(-.02-.16*ease((t-1.1)/1.0),0,.42-.36*ease((t-.1)/1.2)))); on(b,lambda t:setattr(b,'location',(.04,0,.72+.006*math.sin(t*1.7))))
    return lambda t:aim(s.camera,V((.40-.05*t,2.75-.10*t,1.20)),V((.05,0,1.03)),40,.0)
# ---------------------------------------------------------------- paper, and his turn
def s22():
    s=reset({**ROOM,'sun':(-.5,-.42,.72),'amb_up':'#bcc3d6','amb_dn':'#a08c7c'}); box((9,9,.1),mat('#a58763'),None,(0,2,-.05)); box((9,.1,4),mat('#d3caa6'),None,(0,5,2)); quads([((sx*1.5,4.93,2.1),(.75,0,0),(0,0,.75)) for sx in (-1,1)],mat('#dcecf2',1)); quads([((sx*1.5,4.92,2.1),(.02,0,0),(0,0,.75)) for sx in (-1,1)]+[((sx*1.5,4.92,2.1),(.75,0,0),(0,0,.02)) for sx in (-1,1)],mat('#e8dfc6'))
    box((2.6,.85,.06),mat(WD),None,(0,1.0,.78)); [box((.08,.75,.75),mat(WD2),None,(sx*1.2,1.0,.375)) for sx in (-1,1)]; J=fig('#8a7b4e','#8a7b4e',SKL,HRL,loc=(-.45,.42,0),h=1.76); specs(J['head'],.012,.150,.047,.031,True,.004); seat(J,.04,-.06); box((.46,.44,.06),mat(WD2),None,(-.45,.36,.44)); box((.42,.05,.45),mat(WD2),None,(-.45,.12,.72))
    [box((.24,.32,.05+.03*i),mat('#f4eddc'),None,(x,1.08,.83+.015*i),(0,0,.1*i)) for i,x in enumerate((-1.0,.75))]; p=box((.25,.34,.006),mat('#fbf6e8'),None,(-.40,.98,.815)); ln=quads([((-.40,.88+.035*i,.820),(.09,0,0),(0,.004,0)) for i in range(7)],mat('#8a8578')); st=empty('stamp'); tube((0,0,0),(0,0,.035),.045,.045,mat('#3a3034'),st,8); tube((0,0,.035),(0,0,.14),.016,.022,mat('#8a5a34'),st,7)
    def fn(t):
        c=(t+.15)%1.0; z=.10*abs(math.sin(pi*min(1,c/.45))) if c<.45 else 0; a=ease((c-.5)/.4); st.location=(-.30,.92,.835+z*1.4); w=st.matrix_basis.translation; q=J['root'].scale[0]; r=V((w.x+.45,w.y-.42,w.z+.13-J['root'].location.z))/q-V((0,0,.95)); reach(J,'R',(r.x,r.y-.02,r.z),(1,-.4,-.6)); reach(J,'L',(-.18,.50,-.08),(-1,-.4,-.6)); pose(J,head=(-.30+.16*ease((c-.6)/.3),0,0))
    on(st,fn); hold(J)
    for i in range(4):
        K=lib('davis').soldier((0,0,0),pi*.96,i+1,'overseas',False); march(K,lambda t,i=i:(1.95-.85*i-.42*t if 0 else -1.35+i*.82+.30*t,2.15+.12*(i%2),0),3.0,i,False,.16); b=tube((0,0,-.78),(0,0,-.05),.17,.15,mat('#7d7650'),K['foreL'],8)
    return lambda t:aim(s.camera,V((-1.55+.12*t,-1.55+.10*t,1.75)),V((-.10,1.35,1.12)),31,.0)
def s23():   # out of the gate with a bag
    s=reset({**MARCH,'sunc':'#ffdfb4','fogd':210,'sky_top':'#7fa9d8'}); terrain(500,50,.10,18,('#e6e8ea','#dadfe6','#eff0ee'),(0,150,-.1),3); quads([((0,70,.03),(2.6,0,0),(0,80,0))],mat('#b9aa96')); [lib('davis').wood_barracks((sx*13,30+i*13,0),0,17) for i in range(4) for sx in (-1,1)]; ridge(260,34,'#a9b4c4',3,1200,130,0,-6)
    flagpole(-2.7,17,7,4.6)
    J=lib('davis').soldier((0,0,0),pi,0,'overseas',False); specs(J['head'],.012,.150,.047,.031,True,.004); [loft([ring_z(.0,.215,.155),ring_z(.30,.235,.165),ring_z(.50,.25,.14)],mat('#6b6540'),None,J['body'])]; tube((0,0,-.86),(0,0,-.30),.17,.15,mat('#8a8258'),J['foreR'],8); march(J,lambda t:(-.1+.03*t,9.6-1.35*t,.03),5.0,0,False); 
    [tree((sx*(7+i%2),20+i*9,0),8,i,('#8c8a86','#9b9994')) for i in range(3) for sx in (-1,1)]; lib('leavey').snowfall(60,((-4,4),(1,14),(0,6)),2)
    return lambda t:aim(s.camera,V((-.75+.05*t,1.4-.30*t,1.30)),V((.02,9-1.0*t,1.95)),33,.0)
def she(loc=(0,0,0),rot=0,dress='#c8574a',h=1.64,older=False):
    p=person(dress,dress,'#e6b795','#a49a90' if older else '#5a3826',h,dress,loc=loc,rot=rot); ico(.15,mat('#a49a90' if older else '#5a3826'),p,(0,-.05,1.66),2,scale=(1.12,.9,1.15)); [arm(p,(sx*.21,0,1.4),(sx*.26,.03,1.14),(sx*.24,.14,.95),mat(dress),mat('#e6b795')) for sx in (-1,1)]; return p
def s24():   # a college in Kentucky
    s=reset(AUT); terrain(500,44,.12,20,('#8fa052','#9aab5c','#84954a'),(0,150,-.12),3); quads([((0,20,.02),(1.5,0,0),(0,28,0))],mat('#d9c8a4')); e=empty('hall',None,(0,44,0)); B,W=mat('#a8553f'),mat('#f6efe0'); box((30,11,10),B,e,(0,0,5)); box((30.8,11.8,.7),W,e,(0,0,10.2)); loft([[(-15.6,-6,10.5),(15.6,-6,10.5),(15.6,6,10.5),(-15.6,6,10.5)],[(-12,-.2,14),(12,-.2,14),(12,.2,14),(-12,.2,14)]],mat('#6a6a70'),None,e); [tube((x,-7.6,.6),(x,-7.6,9.2),.5,.42,W,e,10) for x in (-4.5,-1.5,1.5,4.5)]; box((11.5,3.2,.9),W,e,(0,-7,9.6)); obj('ped',[(-5.9,-8.6,10),(5.9,-8.6,10),(0,-8.6,12.6)],[(0,1,2)],W,None,e); box((11,3.4,.6),W,e,(0,-7,.3)); box((3.4,3.4,3.2),W,e,(0,0,15)); ico(2.0,mat('#7f9a8a'),e,(0,0,16.6),2); quads([((-13+i*2.9,-5.55,z),(.7,0,0),(0,0,1.2)) for i in range(10) if abs(-13+i*2.9)>5.4 for z in (3,7.2)],mat('#51657c'),e); quads([((x,-5.56,2.4),(.8,0,0),(0,0,1.8)) for x in (-3,0,3)],mat('#4a3a34'),e)
    [tree((x,y,0),h,i,('#d98f3a','#c9702f','#e0a948')) for i,(x,y,h) in enumerate(((-8,18,9),(8.5,22,10),(-14,32,10),(14,35,11),(-7.5,30,8)))]; lib('anderson-james').falling(30,((-4,4),(3,14),(0,7)),3,('#d9943a','#c9702f','#e0b04a'),.7,.07)
    J=fig('#4f6a86','#6b5d4a',SKL,HRL,loc=(-.62,0,0),h=1.78); specs(J['head'],.012,.150,.047,.031,True,.004); march(J,lambda t:(-.52,6.1+.55*t,.02),3.6,0,False,.24); p=she(rot=0); on(p,lambda t:setattr(p,'location',(.42,6.1+.55*t,.02+.012*abs(math.sin(t*3.6)))));
    on(J['head'],lambda t:setattr(J['head'],'rotation_euler',(0,0,-.75*ease((t-.35)/.5)))); box((.05,.20,.27),mat('#7a3b34'),J['foreL'],(-.02,.03,-.26))
    return lambda t:aim(s.camera,V((-.15+.05*t,1.2+.35*t,1.45)),V((0,30,6.0)),31,.0)
def s24b():   # lake, volcanoes, two people with suitcases
    s=reset(GUA); quads([((0,900,-30),(1800,0,0),(0,860,0))],mat('#3f87a8')); P=lib('pixler'); [P.volcano(x,y,r,h,-32,k,2,('#5f8a6a','#567f62','#6a9674'),('#6a9674','#6a9674')) for x,y,r,h,k in ((-230,1150,470,330,2),(330,1400,560,380,5))]; ridge(1700,150,'#93b3b4',3,4600,500,0,-70); terrain(120,30,.6,7,('#7f9f4a','#8cab54','#728f42'),(0,-50,-.75),4); [cloud(40,i,None,(-420+i*230,1350,250+(i%2)*50),mat('#ffffff'),5,.35) for i in range(5)]
    J=fig('#e9e2cf','#8a7a5a',SKL,HRL,hat='fedora',hatcol='#c9b07a',loc=(-.42,6.2,-.12),h=1.78); pose(J,armL=.05,armR=.05,foreL=.1,foreR=.1); she((.42,6.25,-.12),0,'#5f8fb0'); [(box((.17,.50,.36),mat(c),None,(x,6.25,.17)),tube((x,6.15,.38),(x,6.35,.38),.015,.015,mat('#3a2a22'),None,5)) for x,c in ((-.80,'#8a5a3a'),(.82,'#a8683f'))]; [lib('nadal').scrub((x,y,-.6),h,i) for i,(x,y,h) in enumerate(((-3.4,8.5,2.0),(3.6,9,2.4)))]; ter=box((9,5,.4),mat('#8cab54'),None,(0,5,-.32))
    return lambda t:aim(s.camera,V((.2-.25*t,1.0+.25*t,2.3)),V((.0,40,1.2)),31,.0)
def casa(x,y,rot,c,w=7,h=3.4):
    e=empty('casa',None,(x,y,0),(0,0,rot)); box((w,6,h),mat(c),e,(0,0,h/2)); loft([[(-w/2-.4,-3.5,h),(w/2+.4,-3.5,h),(w/2+.4,3.5,h),(-w/2-.4,3.5,h)],[(-w/2-.3,-.1,h+1.5),(w/2+.3,-.1,h+1.5),(w/2+.3,.1,h+1.5),(-w/2-.3,.1,h+1.5)]],mat('#b5623f'),None,e); quads([((0,-3.02,1.05),(.5,0,0),(0,0,1.05))],mat('#5d7a6a'),e); quads([((sx*w*.32,-3.02,1.7),(.5,0,0),(0,0,.5)) for sx in (-1,1)],mat('#5a4636'),e); return e
def iglesia(x,y):
    e=empty('iglesia',None,(x,y,0)); W,T_=mat('#f6f0e0'),mat('#e3b65a'); box((9,18,6),W,e,(0,9,3)); loft([[(-5,.2,6),(5,.2,6),(5,18.3,6),(-5,18.3,6)],[(-.1,.2,8),(.1,.2,8),(.1,18.3,8),(-.1,18.3,8)]],mat('#b5623f'),None,e); box((10.4,1.2,7.6),W,e,(0,-.3,3.8)); box((10.8,1.5,.35),T_,e,(0,-.3,7.6)); loft([[(xx,yy,z) for xx,z in ((-3.6,7.7),(3.6,7.7),(2.5,9.6),(1.1,10.0),(1.1,11.2),(-1.1,11.2),(-1.1,10.0),(-2.5,9.6))] for yy in (-.8,.2)],W,None,e); quads([((0,-.86,9.7),(.55,0,0),(0,0,.75))],mat('#5a7a94'),e); quads([((0,-.3,12),(.07,0,0),(0,0,.8)),((0,-.31,12.2),(.45,0,0),(0,0,.07))],mat('#6d4a34'),e)
    [box((.55,.25,7.2),T_,e,(sx*x_,-.98,3.6)) for sx in (-1,1) for x_ in (2.3,4.7)]; obj('door',[(a,-.93,b) for a,b in ((-1.3,0),(1.3,0),(1.3,2.9),(.8,3.7),(0,4.0),(-.8,3.7),(-1.3,2.9))],[tuple(range(7))],mat('#7a4a2e'),None,e); quads([((0,-.95,1.7),(.03,0,0),(0,0,1.7))],mat('#4a2c1c'),e); quads([((sx*3.5,-.93,4.6),(.45,0,0),(0,0,.8)) for sx in (-1,1)],mat('#5a7a94'),e); return e
def s25():
    s=reset({**GUA,'fogd':1500}); terrain(300,40,.06,14,('#cdb68a','#d6c096','#c2aa7e'),(0,100,-.06),3); iglesia(.6,30); [casa(*q) for q in ((-8.8,18,pi/2,'#e39a5a'),(-8.8,27,pi/2,'#7fb0b8'),(9.6,17,-pi/2,'#e0c25a'),(9.6,26,-pi/2,'#d98a7a'))]; lib('pixler').volcano(-150,620,330,250,-6,3,2,('#5f8a6a','#567f62','#6a9674'),('#6a9674','#6a9674')); [palm((x,y,0),h,i) for i,(x,y,h) in enumerate(((-6.6,31,8),(8.2,33,9)))]; [cloud(26,i,None,(-190+i*120,560,175+(i%2)*26),mat('#ffffff'),5,.35) for i in range(4)]
    J=fig('#efe8d6','#6b5d4a',SKL,HRL,loc=(-.45,8.2,0),rot=.35,h=1.78); specs(J['head'],.012,.150,.047,.031,True,.004); she((.35,8.4,0),-.25,'#5f8fb0'); C=(('#c8433a','#3f4f7a'),('#3f7fa8','#7a3f5a'),('#d9a03a','#4a3a5a'),('#8a4a8a','#3a5a6a'),('#4a8a5a','#8a3a3a'))
    for i,(x,y,h) in enumerate(((-1.75,9.3,1.60),(1.55,9.5,1.55),(-.35,10.1,1.62),(.75,10.3,1.66),(-1.1,10.9,1.58))): c,k=C[i]; hh=h*.96; p=person(c,k,('#b87f5a','#a8704c','#c08a62')[i%3],'#1f1712',hh,k if i%2==0 else None,loc=(x,y,0),rot=pi+(-.35 if x>0 else .35) if 1 else 0); [arm(p,(sx*.21,0,1.4),(sx*.27,.03,1.14),(sx*.24,.13,.93),mat(c),mat('#b87f5a')) for sx in (-1,1)]
    def wv(t): reach(J,'R',(.42,.16,.62+.0*t),(1,0,-.6)); J['foreR'].rotation_quaternion=J['foreR'].rotation_quaternion@Euler((0,.35*math.sin(t*7),0)).to_quaternion()
    on(J['armR'],wv); on(J['foreR'],lambda t:None); pose(J,armL=.05,foreL=.2)
    return lambda t:aim(s.camera,V((-.5+.2*t,2.3+.35*t,1.65)),V((.15,20,4.6)),31,.0)
def s26():   # many years later
    s=reset({**GUA,'sun':(-.42,.62,.55),'ao':.4,'fogd':260,'sunc':'#ffe6b6'}); terrain(200,30,.2,14,('#8fa856','#9bb460','#84994c'),(0,-70,-.2),3); rd=random.Random(3); [tree((x,y,-.2),h,i,('#6f9450','#7fa45a','#648746')) for i,(x,y,h) in enumerate(((-6,-13,7),(6.5,-15,8),(-1.5,-24,9),(12,-26,9),(-13,-25,10)))]; [ico(.10,mat(('#e0574a','#f0b04a','#f3e2d0')[i%3]),None,(rd.uniform(-3,3),rd.uniform(-5,-3),rd.uniform(.55,1.05)),1) for i in range(26)]; [ico(rd.uniform(.35,.6),mat(('#5f8a48','#6f9a54')[i%2]),None,(-3.2+i*.8,-5+.3*(i%2),.45),1,.15,seed=i) for i in range(9)]
    b,h=me(False,True,shirt='#e9e4d8',older=True,crop=False,hair='#dad6cc',coat='#6a7f94',skin='#dba68a'); b.location=(0,0,.72); mth=box((.075,.012,.010),mat('#8a4a3c'),h,(0,.157,.078)); on(h,lambda t:setattr(h,'rotation_euler',(.02+.035*math.sin(t*2.2),.03*math.sin(t*1.1),-.26+.30*ease((t-.3)/1.0)))); on(b,lambda t:setattr(b,'location',(0,0,.72+.006*math.sin(t*1.8)))); on(mth,lambda t:setattr(mth,'scale',(1,1,1+1.4*abs(math.sin(t*6.5))*(1 if .1<t<2.3 else 0))))
    return lambda t:aim(s.camera,V((-.32+.06*t,2.7-.13*t,1.20)),V((0,0,1.02)),40,.0)
def s27():   # the same frame as the beginning
    s=nave(MOON,altar=False); barricade(); low(.98,3.15,look=lambda t:(1.18+.02*math.sin(t*3),0,-.05)); low(-1.0,2.95,glass=False,skin=SKS[1],hair='#2b2018'); dust(40,((-1.2,1.6),(1,5),(.1,1.6)))
    return lambda t:aim(s.camera,AISLE[0]+V((0,-.06*t,0)),AISLE[1],27,.0)
def s28():   # and by day, somewhere else
    s=nave(DAY,day=True,door='open',altar=False); box((60,60,.1),mat('#e2cda0'),None,(0,-35,-.06)); casa(-1.0,-24,pi,'#e39a5a',9); lib('pixler').volcano(60,-420,260,190,-6,3,2,('#6f9a78','#668f70','#7aa684'),('#7aa684','#7aa684')); [ico(.06,mat(('#e0574a','#f0b04a','#f6efe0')[(i+j)%3]),None,(sx*.70,y+.08*j-.08,.98+.05*(j%2)),1) for i,y in enumerate(PEW) for sx in (-1,1) for j in range(3)]
    J=fig('#efe8d6','#6b5d4a',SKL,HRL,h=1.78); specs(J['head'],.012,.150,.047,.031,True,.004); march(J,lambda t:(.02,-4.7+1.95*t,.0),5.6,0,False,.36); dust(50,((-1.6,1.8),(-2,5),(.2,2.6)),3,(.003,.008),('#fff0c4','#ffe2a0'),(.03,.01,.03))
    return lambda t:aim(s.camera,AISLE[0]+V((0,-.06*t,.0)),AISLE[1]+V((0,0,.12*ease(t/3))),27,.0)
COUNT_SHOTS=()
LABELS=[(0,2.1,['TRUE STORY'],285),(7.95,10.1,['LOREN ANDERSON','87TH INFANTRY DIVISION'],1465),(13.8,16.8,['EARLY 1945','NEUENDORF, GERMANY'],285),(38.85,40.0,['PURPLE HEART'],285),(44.3,47.8,['OHRDRUF, GERMANY','LIBERATED APRIL 4, 1945'],285),(61.3,63.2,['KENTUCKY'],285),(65.0,66.8,['GUATEMALA'],285),(72.0,75.0,['CPL. LOREN ANDERSON','U.S. ARMY, 87TH INFANTRY DIVISION'],1465)]
SOURCE=(72.0,'SOURCE: NATIONAL PURPLE HEART HONOR MISSION')
HITS=[(HIT1,3),(HIT2,2)]
FLASHES=[(HIT1,.10),(HIT2,.07)]
INSERTS=[(58.35,60.6,'years',dict(points=[(1945,'THE WAR ENDS'),(1946,'DISCHARGED')],at=1))]
from lp import _dense,_rg,_panel
def _lean(f):   # same picture, less render time
    def g(): c=f(); lean(); return c
    return g
for _n in T: globals()[_n]=_lean(globals()[_n])
