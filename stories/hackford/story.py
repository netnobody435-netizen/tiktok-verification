"""Hackford: everything hangs from one cable. New models (f105, hh3, a1e, a10, karst, canopy, hang) live in engine/lp.py."""
import random
from lp import *
SLUG='hackford'; FPS=30; PCT=67
VOICE='am_michael'; SPEED=1.08
SAY={'May 22nd, 1966':'May twenty-second, nineteen sixty-six','in 1966':'in nineteen sixty-six','F-105':'F one-oh-five','A-10':'A ten','Jolly Green 56':'Jolly Green fifty-six','Butera':'Byootaira'}
L=[
("s01","Fifty feet below this helicopter, a man hangs on a cable.",.2),
("s02","There are guns in the trees.",.2),
("s02b","And the helicopter is already leaving.",.4),
("s03","May 22nd, 1966. Laos.",.25),
("s04","Lieutenant Richard Hackford is twenty-four.",.2),
("s05","He grew up on military bases around the world.",.2),
("s06","Now he flies the F-105. One engine. One seat.",.25),
("s07","His target is a truck park.",.2),
("s08","He attacks. And he's hit.",.45),
("s09","He keeps the jet flying, fifteen more miles.",.25),
("s10","Then he has to get out.",.9),
("s11","Below: jungle. Enemy troops. Anti-aircraft guns.",.3),
("s12","He's injured. The only way out is up.",.35),
("s13","But how do you hover over all those guns?",.4),
("s14","Jolly Green 56. Four men aboard.",.25),
("s15","Attack planes lay smoke to cover them.",.2),
("s16","The cable goes down through the trees.",.3),
("s17","The helicopter is hit. More than once.",.25),
("s18","Then they see him, clear of the branches.",.2),
("s19","Captain James Butera doesn't wait.",.2),
("s20","He goes, with Hackford still fifty feet down.",1.2),
("s21","That day, they took a picture. Four rescuers. One pilot.",.3),
("s22","Two of them earned the Silver Star. Hackford, the Purple Heart.",.2),
("s24","Later, he worked on the A-10: a jet built to take hits and get its pilot home.",.3),
("s25","He retired a colonel after twenty-six years.",.3),
("s26","And in 1966, it all hung on one cable.",1.2),
]
END=75.0; HIT1=23.33; HIT2=46.0
T={'s01':(0,3.8),'s02':(3.8,5.45),'s02b':(5.45,7.85),'s03':(7.85,11.3),'s04':(11.3,13.7),'s05':(13.7,16.42),'s06':(16.42,19.3),'s06b':(19.3,20.4),'s07':(20.4,22.1),'s08':(22.1,23.75),'s09':(23.75,26.7),'s10':(26.7,28.0),'s10b':(28.0,29.5),'s11':(29.5,30.9),'s11b':(30.9,32.3),'s12':(32.3,34.8),'s13':(34.8,37.4),'s14':(37.4,40.3),'s15':(40.3,42.5),'s16':(42.5,44.75),'s17':(44.75,47.35),'s18':(47.35,49.65),'s19':(49.65,51.95),'s20':(51.95,53.75),'s20b':(53.75,55.7),'s21':(55.7,59.2),'s22':(59.2,61.15),'s22b':(61.15,62.7),'s24':(62.7,65.2),'s24b':(65.2,67.8),'s25':(67.8,70.75),'s26':(70.75,75.0)}
_reset=reset
def reset(look):   # wide aerial shots need fewer rays than faces
    s=_reset(look); s.cycles.samples=2 if look.get('ao',0)>=1.2 else 3; return s
SKIN='#dca57e'; HAIR='#4a321f'; SUIT='#66704a'
HUM=dict(sun=(-.55,-.5,.62),sunc='#fff0cf',sunp=2.7,amb_up='#a9c4d8',amb_dn='#6f7a62',fog='#dfe0c4',fogd=420,sky_top='#4f93c4',sky_hor='#eee6c6',sky_bot='#dfe0c4',ao=2)
RES=dict(sun=(.55,-.45,.5),sunc='#ffd9a0',sunp=2.8,amb_up='#9aa6c0',amb_dn='#6d6456',fog='#e8c79c',fogd=330,sky_top='#5f7fae',sky_hor='#f6d3a2',sky_bot='#e8c79c',ao=2)
EVE=dict(sun=(-.45,.75,.24),sunc='#ffbe80',sunp=2.7,amb_up='#8f8ac0',amb_dn='#7c5262',fog='#f3ac80',fogd=520,sky_top='#3f4a86',sky_hor='#ffc48c',sky_bot='#f3ac80',ao=1)
def sun_disc(r,dist,el,az=0,col='#fff0c8'):
    q=V((math.sin(az)*math.cos(el),math.cos(az)*math.cos(el),math.sin(el)))*dist; n=-q; disc(None,q*1.01,n,r*1.35,mat('#ffd39c',1,1,False),32); disc(None,q,n,r,mat(col,1.05,1,False),32)
def put(o,f): ANIM.append((o,lambda t:setattr(o,'location',f(t))))
def turn(o,f): ANIM.append((o,lambda t:setattr(o,'rotation_euler',f(t))))
def floor(col=('#33502f','#3b5a34','#2e472b'),size=900,amp=2,z=0): return terrain(size,30,amp,60,col,(0,0,z),3)
def lift(look,v=26,z=42,L=15,pitch=-.16,swing=lambda t:-.3+.05*math.sin(t*1.6),side=lambda t:.06*math.sin(t*1.1+1),x=(-60,60),y=(-60,150),step=7,seed=4,trees=True,hz=(15,22),cols=JGREEN):
    """the helicopter with the man on the cable. The jungle moves, they stay"""
    s=reset(look); H=hh3(); H.location=(0,0,z); p,e,J,cb=hang(H,HOIST,L)
    turn(H,lambda t:(pitch+.012*math.sin(t*1.7),.03*math.sin(t*1.2),0)); turn(p,lambda t:(swing(t)-pitch,side(t),0)); turn(e,lambda t:(0,0,.35*math.sin(t*.8+.5)))
    G=empty('ground'); floor().parent=G
    if trees: canopy(jungle_kit(cols),x,y,step,hz,seed,G)
    put(G,lambda t:(0,-v*t,0)); return s,H,p,e,J,G
# 1. in medias res: he is the big thing, the helicopter is far above him
def s01():
    s,H,p,e,J,G=lift({**RES,'ao':1.2},v=24,swing=lambda t:-.22+.07*math.sin(t*1.5),y=(-70,170))
    tracers([(-40,60,16),(45,75,16),(-30,95,16)],lambda t:(1,0,38),16,1.3,5,3,on=lambda t:True)
    c=lambda t:V((-7.2+.5*t,-9.6+.35*t,20.6+.55*t))
    return lambda t:aim(s.camera,c(t)+shake(t,.12,5),V((1.3,-3.0,27.4)),25.5,.05-.015*t)
def gunpit(look,firing,sweep,helo=None,crew=True):
    s=reset(look); terrain(120,30,.5,9,('#6b5a3c','#5e5236','#77663f'),(0,0,-.2),2); K=jungle_kit(n=5,seed=2); rd=random.Random(4)
    g=aagun((0,0,0),0,firing=firing,sweep=sweep)
    for i in range(34):
        a=rd.uniform(.0,2*pi); q=rd.uniform(7,26); x,y=q*math.cos(a),q*math.sin(a)
        if y<-1 and abs(x)<7: continue
        if y>0 and abs(x)<2.6+y*.10: continue
        inst(rd.choice(K),(x,y,0),(0,0,rd.uniform(0,6)),(9,9,rd.uniform(12,19)))
    for i in range(46):
        a=rd.uniform(0,2*pi); q=rd.uniform(2.6,8); x,y=q*math.cos(a),q*math.sin(a)
        if y<0 and abs(x)<2.4: continue
        k=rd.uniform(.5,1.2); n=6; vs=[(0,0,0)]; fs=[]
        for j in range(n): b=2*pi*j/n+rd.random(); w=b+.28; vs+=[(k*.6*math.cos(b),k*.6*math.sin(b),k*.7),(k*.6*math.cos(w),k*.6*math.sin(w),k*.65),(k*1.15*math.cos(b+.14),k*1.15*math.sin(b+.14),k*.45)]; q0=1+j*3; fs+=[(0,q0,q0+1),(q0,q0+2,q0+1)]
        obj('fern',vs,fs,mat(rd.choice(JGREEN)),None,None,(x,y,-.05))
    for i in range(9): a=pi+pi*i/8*1.0; box((.85,.42,.26),mat(('#a08c62','#8f7d58')[i%2]),None,(2.1*math.cos(a+pi),2.1*math.sin(a+pi),.13),(0,0,a+pi/2)); 
    for i in range(8): a=pi*(i+.5)/8; box((.85,.42,.26),mat(('#a08c62','#8f7d58')[i%2]),None,(2.1*math.cos(a),2.1*math.sin(a),.38),(0,0,a+pi/2))
    if crew:
        for x,y,r in ((-.95,-.75,-.12),(.98,-.55,.14)):
            J=fig('#6f7046','#666841','#c98f68','#1f1712','dish','#6a6d42',loc=(x,y,0),rot=r); pose(J,armL=1.2,armR=1.3,foreL=.5,foreR=.4,body=-.12,head=.35,legL=.15,legR=-.12); ANIM.append((J['body'],lambda t,J=J,x=x:setattr(J['body'],'rotation_euler',(-.12+.03*math.sin(t*2+x*3),0,0))))
    return s
def s02():
    s=gunpit({**RES,'ao':.5,'fogd':120},lambda t:t>.12,lambda t:(.10-.12*t,.95+.02*math.sin(t*3)))
    H=hh3(crew=False); put(H,lambda t:(-9+5*t,42,40)); turn(H,lambda t:(-.12,0,-pi/2)); p,e,J,cb=hang(H,HOIST,15); turn(p,lambda t:(-.25+.12,0,0))
    tracers([(-.16,1.5,3.4),(.16,1.5,3.4)],lambda t:(-5+5*t,42,38),12,1.9,2.2,5,on=lambda t:t>.12)
    return lambda t:aim(s.camera,V((-1.9+.2*t,-5.2+.25*t,1.05))+shake(t,.05,14),V((-.2,3,4.6)),25,.03)
def s02b():
    s,H,p,e,J,G=lift({**RES},v=30,swing=lambda t:-.30-.16*ease(t/1.6),pitch=-.2,seed=9,y=(-60,190))
    tracers([(-34,20,17),(30,40,17),(-26,60,17)],lambda t:(0,-6,38),14,1.3,6,8)
    return lambda t:aim(s.camera,V((26-1.5*t,9+4*t,25+.6*t))+shake(t,.25,5),V((.8,-1.8-.5*t,29.6)),30,-.05)
# 2. who, where, when
def valley(look,seed=1,road=True,green=JGREEN,far=True):
    s=reset(look); terrain(1500,56,26,150,('#4f7a40','#5b8748','#47703a','#669150'),(0,420,-14),6); rd=random.Random(seed)
    for i,(x,y,h,r) in enumerate(((-95,150,120,38),(105,190,150,44),(-150,280,170,56),(170,340,190,60),(-70,420,150,42),(75,520,180,50),(-210,520,210,70),(10,700,170,60),(230,600,230,75))): karst((x,y,-14),h,r,seed*10+i)
    if far: ridge(1500,300,'#93aa96',3); ridge(2000,430,'#aebcae',5)
    return s
def s03():
    s=valley({**HUM,'fogd':1500,'ao':6}); K=jungle_kit(top_only=True); canopy(K,(-55,55),(20,190),9,(10,15),2,None,-8,skip=lambda x,y:abs(x-10*math.sin(y/40))<6)
    strip(lambda y:10*math.sin(y/40),-10,330,8,3.4,-1.5,mat('#8fb4b6'))
    for i in range(5): o=cloud(30+i*6,i,None,(-150+i*75,330+i*50,62+8*(i%2)),mat('#f4efe0'),5,.35); put(o,lambda t,o=o,b=V(o.location):b+V((2.5*t,0,0)))
    return lambda t:aim(s.camera,V((-8+3*t,-70+7*t,96-9*t)),V((4,210,44-1*t)),30,.05-.02*t)
def ramp(look,fogd=200):
    s=reset({**look,'fogd':fogd}); box((400,400,.1),mat('#b8b1a0'),None,(0,120,-.05)); quads([((i*7,120,.012),(.05,0,0),(0,200,0)) for i in range(-12,13)]+[((0,-20+i*7,.012),(200,0,0),(0,.05,0)) for i in range(24)],mat('#9c9686')); return s
def aviator(parent,older=False,helmet=None,mask=False,vest=True,suit=SUIT,hair=HAIR,skin=SKIN,visor_up=True):
    b,h=bust(parent,shirt=suit,tie=None,hair=hair,hat=None,chev=0,skin=skin,older=older); 
    if vest:
        for sx in (1,-1): tube((sx*.17,.20,.16),(sx*.15,.235,-.5),.034,.034,mat('#d2c9a8'),b,4); box((.09,.05,.05),mat('#aeb2b2'),b,(sx*.158,.235,-.12)); box((.14,.07,.17),mat('#7f8054'),b,(sx*.17,.225,-.34))
    if not helmet: crop_hair(h,hair)
    if helmet:
        C=mat(helmet); loft([[(x,y*1.05-.035,z) for x,y,z in ring_z(zz,w,d,12)] for zz,w,d in ((.02,.15,.08),(.10,.19,.13),(.24,.205,.20),(.36,.185,.195),(.45,.12,.13),(.48,.04,.05))],C,None,h)
        for x in (-1,1): tube((x*.17,-.02,.15),(x*.225,-.02,.15),.095,.08,C,h,9)
        z=.35 if visor_up else .20; loft([[(x*1.02,y,z+q) for x,y in ((-.19,.05),(-.13,.165),(0,.205),(.13,.165),(.19,.05),(.13,.08),(-.13,.08))] for q in (-.055,.055)],mat('#2b3138'),None,h)
        for x in (-1,1): tube((x*.155,.05,.10),(x*.09,.12,.0),.014,.014,mat('#4a4f46'),h,4)
    if mask: loft([[(x*q,y+.155,z-.02) for x,z in ((-.075,.02),(.075,.02),(.085,.10),(.045,.175),(-.045,.175),(-.085,.10))] for y,q in ((-.03,1.05),(.05,.85),(.10,.5))],mat('#4d5a4a'),None,h); tube((0,.22,.02),(.12,.20,-.22),.03,.03,mat('#4d5a4a'),h,7)
    return b,h
def s04():
    s=ramp({**HUM,'sun':(.55,.55,.6),'sunp':2.6,'ao':.4,'amb_up':'#b4bfcc','amb_dn':'#9a8c78'}); f=f105(burner=0); f.location=(3.6,-13.5,2.3); f.rotation_euler=(0,0,-.35)   # seen past his shoulder
    for x,y in ((-1.7,-4),(1.7,-4),(0,4.2)): tube((x,y,-.6),(x,y,-2.0),.09,.09,mat('#d8d6cc'),f,5); tube((x-.14,y,-1.95),(x+.14,y,-1.95),.36,.36,mat('#23262a'),f,9)
    K=jungle_kit(seed=6); [inst(K[i%5],(-46+i*8,-62,0),(0,0,i),(13,13,12)) for i in range(13)]
    e=empty('him',None,(0,0,1.12)); b,h=aviator(e); turn(h,lambda t:(.02*math.sin(t*1.3),0,-.46+.50*ease((t-.3)/.9))); put(b,lambda t:(0,0,.006*math.sin(t*2)))
    return lambda t:aim(s.camera,V((.38-.12*t,2.55-.16*t,1.30)),V((0,0,1.33)),43,.01)
def s05():
    s=reset({**HUM,'sun':(-.5,.45,.45),'sunc':'#ffe0b0','fogd':420,'ao':.4,'sky_top':'#6fa0cc','sky_hor':'#fbe2b8','fog':'#f0d9b2'}); terrain(700,30,.6,30,('#8fa05e','#9cab68','#849556'),(0,200,-.45),3); box((900,46,.1),mat('#b7b0a2'),None,(0,52,0)); quads([((-90+i*14,52,.07),(3.5,0,0),(0,.35,0)) for i in range(16)],mat('#f1ecdd'))
    a=airlifter(); a.scale=(.8,)*3; put(a,lambda t:V((-24+17*t,56-1*t,6.6+4.6*t))); turn(a,lambda t:(.16,0,-pi/2))
    F=mat('#8d938f'); 
    for x in range(-4,5): tube((x*2.2,3,0),(x*2.2,3,2.0),.04,.04,F,None,5)
    for z in (.5,1.0,1.5,2.0): tube((-9,3,z),(9,3,z),.014,.014,F,None,3)
    for i in range(3): h=box((15,9,5),mat(('#d8cdb4','#c9b99c')[i%2]),None,(-46+i*34,110,2.5)); loft([[(-8,-5,2.5),(8,-5,2.5),(8,5,2.5),(-8,5,2.5)],[(-8,-.1,5.6),(8,-.1,5.6),(8,.1,5.6),(-8,.1,5.6)]],mat('#9c5a48'),None,h)
    k=fig('#a8523e','#4a5568',SKIN,HAIR,None,loc=(-.15,1.6,0),rot=-.05,h=1.25); pose(k,armL=.1,armR=.1,foreL=.1); ANIM.append((k['head'],lambda t:setattr(k['head'],'rotation_euler',(.30,0,.55-.95*ease(t/2.2))))); ANIM.append((k['armR'],lambda t:reach(k,'R',V((.30,.08,-.10)).lerp(V((.16,.20,.80)),ease((t-.7)/.5)),(1,.1,-.4)))); ANIM.append((k['foreR'],lambda t:None))
    c=box((.62,.24,.42),mat('#8a5a34'),None,(-.95,1.45,.21),(0,0,.2)); box((.64,.26,.05),mat('#5d3a22'),c,(0,0,.06)); box((.16,.05,.05),mat('#3a2418'),c,(0,0,.24))
    return lambda t:aim(s.camera,V((.55-.10*t,-3.4+.22*t,1.0)),V((-.1,6,2.05+.12*t)),32,.02)
def sky(look,seed=4,v=60,n=34,y=(-420,120),z=(-75,-30)):
    s=reset({**look}); rd=random.Random(seed); G=empty('clouds'); Y0,Y1=y
    for i in range(n):
        x=rd.uniform(-170,170); b=rd.uniform(Y0,Y1); o=cloud(rd.uniform(12,26),seed*50+i,None,(x,b,rd.uniform(*z)),mat('#fbf4e4')); put(o,lambda t,o=o,b=b,q=V(o.location):V((q.x,Y0+((b-Y0)-v*t)%(Y1-Y0),q.z)))
    return s
def s06():
    s=sky({**HUM,'sun':(-.6,-.35,.6),'fogd':1200}); terrain(2600,40,60,240,('#4f7a40','#5b8748','#47703a'),(0,300,-300),6); f=f105(burner=1.15); put(f,lambda t:shake(t,.25,.8)); turn(f,lambda t:(.03,.10+.03*math.sin(t*1.4),0))
    return lambda t:aim(s.camera,V((-8.5+1.7*t,-23+2.3*t,3.2+.5*t))+shake(t,.10,4),V((0,-2.5+.4*t,-.2)),32,-.10+.03*t)
def s06b():
    s=sky({**HUM,'sun':(.55,.55,.5),'fogd':1000},7,50,40,(-420,60)); f=f105(burner=1,seed=1,canopy_open=True); put(f,lambda t:shake(t,.12,.8)); turn(f,lambda t:(.02,-.10+.03*math.sin(t*1.4),0))
    J=flyer(parent=f,loc=(0,4.55,-.42),h=None) if False else flyer(parent=f,loc=(0,4.55,-.38)); J['root'].scale=(.92,)*3; J['legL'].scale=J['legR'].scale=(.01,)*3; reach(J,'R',(.1,.36,.12)); reach(J,'L',(-.24,.36,.12)); ANIM.append((J['head'],lambda t:setattr(J['head'],'rotation_euler',(0,0,-.75*ease((t-.35)/.5)))))
    glass(f); return lambda t:aim(s.camera,V((3.7-.7*t,9.0-.6*t,3.5-.2*t))+shake(t,.04,4),V((-.1,4.3,.55)),38,.06)
def glass(f):
    """open canopy frames over a visible pilot"""
    G=mat('#5b6a4a'); 
    for y,w,h in ((5.45,.36,.52),(4.0,.36,.62)):
        P=[(w*math.cos(a)*1.02,y,.78+h*math.sin(a)) for a in [pi*i/6 for i in range(7)]]
        for a,b in zip(P,P[1:]): tube(a,b,.03,.03,G,f,4)
    g=mat('#cfe6ea',.8,.16); g2=loft([[(w*math.cos(a),y,.78+h*math.sin(a)) for a in [pi*i/6 for i in range(7)]] for y,w,h in ((6.15,.05,.05),(5.45,.355,.51),(4.0,.355,.61))],g,None,f); g2.visible_shadow=False
    box((.62,.16,1.0),mat('#2c302b'),f,(0,4.1,.75)); box((.3,.12,.26),mat('#b9402f'),f,(0,4.12,1.32))
def truck(loc,rot=0,parent=None,col='#6d7048'):
    e=empty('truck',parent,loc,(0,0,rot)); O=mat(col); box((2.0,1.9,1.5),O,e,(0,2.0,1.35)); box((1.6,1.2,.9),O,e,(0,3.3,1.05)); box((2.2,4.0,.5),O,e,(0,-1.1,1.0)); loft([[(1.08*math.cos(a),y,1.25+1.35*math.sin(a)) for a in [pi*i/6 for i in range(7)]] for y in (-3.1,.85)],mat('#8d875c'),None,e); quads([((0,2.97,1.7),(.8,0,0),(0,0,.3))],mat('#2c363a'),e)
    for x in (-1,1):
        for y in (-2.2,-.9,2.9): tube((x*.8,y,.45),(x*1.08,y,.45),.46,.46,mat('#26241f'),e,8)
    return e
def pass_road(look,smoke=False,seed=3):
    s=reset(look); xr=lambda y:9*math.sin(y/38); terrain(900,60,5,50,('#5b8748','#4f7a40','#6b9450','#7d8a4e'),(0,300,-3.4),6)
    strip(xr,-60,330,6,4.2,.35,mat('#b98d5c')); K=jungle_kit(top_only=True); canopy(K,(-52,52),(-40,260),8,(8,13),2,None,-4,skip=lambda x,y:abs(x-xr(y))<9 or (abs(x)<24 and 60<y<112))
    quads([((-9,86,.32),(13,0,0),(0,20,0)),((10,88,.31),(10,0,0),(0,16,0))],mat('#a88356')); [truck((-16+(i%3)*7,74+(i//3)*13,.3),.25+.1*(i%2)) for i in range(6)]; [truck((9+(i%2)*7,82+(i//2)*11,.3),-.3) for i in range(4)]; [truck((xr(y),y,.35),-.2) for y in (128,143)]
    for i,(x,y,h,r) in enumerate(((-74,70,95,30),(76,95,120,34),(-86,165,130,40),(84,200,140,42),(-40,300,120,40),(60,330,150,46))): karst((x,y,-5),h,r,seed*10+i)
    return s
def s07():
    s=pass_road({**HUM,'fogd':520,'ao':2.5}); f=f105(burner=.8); 
    P=lambda t:V((-5+3.2*t,-46+33*t,74-15*t)); put(f,P); turn(f,lambda t:(-.42,.35-.2*t,-.04))
    return lambda t:aim(s.camera,P(t)+V((5.0-.8*t,-20+1.0*t,8.2)),P(t)+V((-1.0,24,-10.5)),27,.10-.05*t)
def s08():
    h=HIT1-T['s08'][0]; s=pass_road({**HUM,'fogd':420,'ao':2.5,'fog':'#dcd2b4'}); f=f105(burner=1.2,load=False)
    P=lambda t:V((9-7*t,2+21*t,20+9.0*t)); R=lambda t:(.26,.30-.55*t+(.35*math.exp(-(t-h)*2)*math.sin((t-h)*16) if t>h else 0),.22); put(f,lambda t:P(t)+(shake(t,.9*math.exp(-(t-h)*2),14) if t>h else V())); turn(f,R)
    pixel_fx('explosions/big-explosion',(-9,84,1),1.05,t0=-.1,face=(0,-1),speed=.9,cell=12,heat=170); pixel_fx('explosions/big-explosion',(9,90,1),.9,t0=.22,face=(0,-1),speed=1,cell=12,heat=170)
    for i,(x,y,z,q) in enumerate(((-7,33,33,.05),(13,50,42,.22),(-12,58,46,.42),(5,40,52,.6),(10,66,56,1.0),(-6,74,40,1.2))): airburst((x,y,z),q,2.3,i)
    tracers([(-22,96,3),(18,100,3),(4,112,3)],lambda t:P(t),14,1.5,4,2)
    Trail(f,(.9,-5.5,.3),20,18,.75,24,seed=3,on=lambda t:1 if t>h else 0); q=P(h)+V((1.0,-4,0)); airburst(q,h,2.6,77)
    return lambda t:aim(s.camera,V((-2-1.5*t,-26+13*t,13.5+2*t))+shake(t,1.0*math.exp(-(t-h)*2.6) if t>h else .06,13),P(t)*.72+V((0,16,8.0)),33,.06)
def s09():
    s=valley({**HUM,'fogd':760,'ao':4,'sun':(-.6,-.35,.5)}); K=jungle_kit(top_only=True); G=empty('g'); canopy(K,(-70,70),(-20,250),10,(9,14),5,G,-10); put(G,lambda t:(0,-14*t,0))
    f=f105(burner=.35,load=False); P=lambda t:V((-3.0+4.2*t,33+6*t,43-1.4*t))+shake(t,.7,2.5); put(f,P); turn(f,lambda t:(.05+.03*math.sin(t*3),-.14+.09*math.sin(t*2.2),-.62))
    Trail(f,(.7,-7.2,.5),22,50,.62,26,seed=5,seglen=3.4)
    return lambda t:aim(s.camera,V((2+1.6*t,-3+2*t,37.5))+shake(t,.12,5),V((-1+3.2*t,38+6*t,44.6)),31,-.05)
def s10():   # canopy goes, seat goes
    s=valley({**HUM,'fogd':700,'ao':3,'sun':(-.6,-.35,.5)}); f=f105(burner=0,load=False,canopy_open=True); F=lambda t:V((-8+6*t,30,40-2.5*t)); put(f,F); turn(f,lambda t:(.02-.10*t,-.10+.35*t,-pi/2+.25)); Trail(f,(.9,-5.8,.4),24,30,.9,26,seed=5)
    rt=.42; q=empty('seat'); J=flyer(parent=q,loc=(0,.12,-.75)); pose(J,legL=1.35,legR=1.35,shinL=-1.3,shinR=-1.3,head=-.15); reach(J,'L',(-.13,.22,.72)); reach(J,'R',(.13,.22,.72)); D=mat('#3a4038'); box((.55,.12,1.35),D,q,(0,-.22,.30)); box((.5,.5,.14),D,q,(0,.1,-.05)); box((.32,.12,.22),mat('#b9402f'),q,(0,-.2,1.05))
    fl=obj('jet',[(0,-.1,-2.6),(.24,.05,0),(-.24,.05,0),(0,.3,0),(0,-.25,0)],[(0,1,3),(0,3,2),(0,2,4),(0,4,1),(1,2,3)],mat('#ffd878',1.25),None,q,(0,0,-.15)); ANIM.append((fl,lambda t:setattr(fl,'scale',(1.2,1.2,(1+.3*math.sin(t*70))) if rt<t<rt+.55 else (.0001,)*3)))
    def S(t):
        u=max(0,t-rt); b=F(min(t,rt))+Euler((.02,-.10,-pi/2+.25)).to_matrix()@V((0,4.5,.7)); return b+V((2.6*u,-3.4*u,23*u-9.5*u*u))
    put(q,S); turn(q,lambda t:(-.1-1.5*max(0,t-rt),0,-pi/2+.25)); q.scale=(1.45,)*3
    c=loft([[(w*math.cos(a),y,h*math.sin(a)) for a in [pi*i/6 for i in range(7)]] for y,w,h in ((1.6,.05,.05),(.8,.36,.5),(-.7,.36,.6),(-1.6,.3,.3))],mat('#9fc6cf'),None,None); put(c,lambda t:F(t)+Euler((.02,-.10,-pi/2+.25)).to_matrix()@V((0,4.7,.8))+V((-16,-1,13))*max(0,t-.18)); turn(c,lambda t:(2.5*max(0,t-.18)*3,max(0,t-.18)*4,-pi/2+.25))
    puffs((0,0,0),99,1); 
    for i in range(12):
        o=ico(1,mat(('#efe6d2','#d9cdb6')[i%2]),None,sub=1,jit=.15,seed=i); t1=rt+i*.035; b=S(t1)-V((0,0,1.6)); ANIM.append((o,lambda t,o=o,t1=t1,b=b:(setattr(o,'location',b),setattr(o,'scale',(max(.0001,(.35+.8*out((t-t1)/.5))*(1-ease((t-t1-.3)/.9))) if t>t1 else .0001,)*3))))
    return lambda t:aim(s.camera,V((1,-1+.6*t,35))+shake(t,.35*math.exp(-abs(t-rt)*3),12),V((-1.5+3.0*t,30,42.6+4.0*ease((t-.35)/.8))),34,.04)
def s10b():  # near silence: one canopy over the green
    s=valley({**HUM,'fogd':900,'ao':3}); canopy(jungle_kit(top_only=True),(-60,60),(24,170),9,(9,14),5,None,-9); c=empty('chute'); c9_chute(c); J=flyer(parent=c,loc=(0,0,-1.0)); pose(J,legL=.18,legR=.05,shinL=-.35,shinR=-.2); reach(J,'L',(-.16,.02,.86)); reach(J,'R',(.16,.02,.86)); put(c,lambda t:V((1.5+.6*t,32,47-3.4*t))); turn(c,lambda t:(.05*math.sin(t*1.4),.10*math.sin(t*1.2),.5+.15*t))
    column((-34,170,20),80,7,20,3,lean=(-.3,0))
    return lambda t:aim(s.camera,V((-1+.4*t,3,42.4-.9*t)),V((1.6,32,48.2-2.6*t)),36,0)
def s11():
    s=reset({**HUM,'fogd':900,'ao':2}); floor(); canopy(jungle_kit(top_only=True),(-52,52),(-62,62),6.2,(14,24),6)
    c=empty('chute'); c9_chute(c); J=flyer(parent=c,loc=(0,0,-1)); put(c,lambda t:V((.8*t,.6*t,66-5.5*t))); turn(c,lambda t:(.06*math.sin(t*1.3),.07*math.cos(t*1.1),.2*t))
    tracers([(-26,20,18),(24,-16,18),(18,30,18),(-20,-28,18)],lambda t:(6*math.sin(t),6*math.cos(t),66),12,.9,7,5,L=2.8)
    return lambda t:aim(s.camera,V((-7+1.0*t,-15+1.2*t,108-6*t)),V((1,4,46)),41,.25-.10*t)
def s11b():
    s=gunpit({**HUM,'ao':.5,'fogd':46,'sun':(.45,.5,.6),'sunp':2.3,'fog':'#cfd6b0','amb_up':'#93a894'},None,lambda t:(-.35+.25*t,.55+.22*t))
    for i in range(4):
        J=fig('#6f7046','#666841','#c98f68','#1f1712','dish','#6a6d42',rot=pi/2+.05*i); run_cycle(J,2.4,i*1.7,.6,-.35); put(J['root'],lambda t,i=i:(5.2-i*1.9-2.2*t,5.4+.35*(i%2),0)); tube((.1,.45,.28),(-.1,-.25,.42),.03,.025,mat('#3a2f26'),J['body'],5)
    return lambda t:aim(s.camera,V((1.9-.35*t,-5.6+.25*t,1.5)),V((-.1,3,2.15)),29,-.02)
def under(look,seed=3,hole=4.6):
    """the floor of the jungle: buttressed trunks, one hole in the roof"""
    s=reset(look); terrain(90,34,.7,8,('#4a4a2c','#41462a','#56512f'),(0,0,-.3),4); rd=random.Random(seed); K=jungle_kit(('#2f5230','#3a6236','#467040','#2a4a30'),5,8,top_only=True)
    for i in range(30):
        a=rd.uniform(0,2*pi); q=rd.uniform(3.6,17); x,y=q*math.cos(a),q*math.sin(a)
        if y<0 and abs(x)<2.2: continue
        r=rd.uniform(.18,.42); C=mat(('#7a6a50','#6a5c48','#87775a')[i%3]); tube((x,y,-.3),(x+rd.uniform(-.6,.6),y+rd.uniform(-.6,.6),24),r,r*.55,C,None,7)
        for j in range(4): b=j*pi/2+a; obj('butt',[(x,y,1.6),(x+r*2.6*math.cos(b),y+r*2.6*math.sin(b),-.2),(x+.05,y+.05,-.2)],[(0,1,2)],C)
    for i in range(170):
        a=rd.uniform(0,2*pi); q=hole+3.6+15*rd.random()**.62; x,y=q*math.cos(a),q*math.sin(a); w=rd.uniform(7,11); inst(rd.choice(K),(x*1.06,y*1.06,rd.uniform(2,5)),(0,0,rd.uniform(0,6)),(w,w,20))
    wr=[[(r_*math.cos(2*pi*i/18),r_*math.sin(2*pi*i/18),z) for i in range(18)] for r_,z in ((21,-1),(22,8),(20,19),(13,25))]; obj('wall',[p for q in wr for p in q],[(k*18+i,k*18+(i+1)%18,(k+1)*18+(i+1)%18,(k+1)*18+i) for k in range(3) for i in range(18)],[mat(c) for c in ('#35503a','#3d5a3e','#2f4835')],lambda p:rd.randrange(3))   # the jungle beyond
    for i in range(60):
        a=rd.uniform(0,2*pi); q=rd.uniform(1.8,9); x,y=q*math.cos(a),q*math.sin(a)
        if y<0 and abs(x)<1.3: continue
        k=rd.uniform(.5,1.1); vs=[(0,0,0)]; fs=[]
        for j in range(6): b=2*pi*j/6+rd.random(); w=b+.28; vs+=[(k*.6*math.cos(b),k*.6*math.sin(b),k*.7),(k*.6*math.cos(w),k*.6*math.sin(w),k*.65),(k*1.15*math.cos(b+.14),k*1.15*math.sin(b+.14),k*.45)]; q0=1+j*3; fs+=[(0,q0,q0+1),(q0,q0+2,q0+1)]
        obj('fern',vs,fs,mat(rd.choice(('#3f6a35','#4d7a3a','#5d8a40'))),None,None,(x,y,-.05))
    return s
SHADE=dict(sun=(.06,-.10,1),sunc='#fff0c4',sunp=3.4,amb_up='#a4bd9c',amb_dn='#6d7a58',fog='#9db38a',fogd=260,sky_top='#a9d0de',sky_hor='#e4efdc',sky_bot='#9db38a',ao=.5)
def shaft(col='#fff3c8'):
    for i,(r,a) in enumerate(((1.7,.05),(.9,.06))): o=loft([[(r*1.5*math.cos(b),r*1.5*math.sin(b),24) for b in [2*pi*j/12 for j in range(12)]],[(r*math.cos(b),r*math.sin(b),-.2) for b in [2*pi*j/12 for j in range(12)]]],mat(col,1,a,False)); o.visible_shadow=False
def s12():
    s=under(SHADE); J=flyer(loc=(-.15,.45,.0),rot=pi+.35); pose(J,legL=1.35,legR=1.05,shinL=-1.1,shinR=-.35,body=(.10,0,.1)); J['root'].location=(-.15,.45,-.62); reach(J,'R',(-.12,.20,.16)); reach(J,'L',(-.30,.18,-.10))   # sits against the roots, holding his side
    ANIM.append((J['head'],lambda t:setattr(J['head'],'rotation_euler',(-.25+.75*ease((t-.75)/.6),0,.1)))); tube((-.6,1.35,-.3),(-1.9,2.6,24),.55,.30,mat('#87775a'),None,8)
    for i in range(3): c=obj('silk',[(1.0+i*.5,1.5,2.7-i*.2),(1.55+i*.5,1.45,2.3-i*.3),(1.4+i*.5,1.4,.35),(.9+i*.5,1.5,.5)],[(0,1,2,3)],mat(('#e8e0cc','#c9793a','#c9b88e')[i]))
    k=lambda t:ease((t-.95)/1.15); return lambda t:aim(s.camera,V((.35-.1*t,-3.9+.5*k(t),1.15-.25*k(t))),V((-.1,.6+.1*k(t),.95)).lerp(V((.25,1.7,9.5)),k(t)),25,.02)
def s13():
    fr=lambda t:False; s=gunpit({**RES,'ao':.5,'fogd':130},fr,lambda t:(-.55+.75*ease((t-.2)/1.2),1.05),crew=False); 
    for i,(x,y) in enumerate(((-5.2,6.5),(5.6,9.5))): aagun((x,y,0),0,sweep=lambda t,i=i:(.5-.7*ease((t-.35-.15*i)/1.1),1.0))
    for x,y,r in ((-1.0,-.7,-.1),(1.0,-.5,.12)): J=fig('#6f7046','#666841','#c98f68','#1f1712','dish','#6a6d42',loc=(x,y,0),rot=r); pose(J,armL=1.2,armR=1.3,foreL=.5,foreR=.4,body=-.05,head=.55)
    return lambda t:aim(s.camera,V((.1,-3.9-.25*t,.55+.06*t)),V((0,3.2,4.9)),23,-.03+.03*t)
# 3. the rescue
def s14():
    s=reset({**RES,'fogd':300}); G=empty('g'); floor(size=1200).parent=G; canopy(jungle_kit(),(-60,60),(-330,40),8.5,(14,21),3,G); [setattr(karst((x,y,-3),h,r,40+i),'parent',G) for i,(x,y,h,r) in enumerate(((-78,-120,110,34),(85,-190,140,40),(-95,-280,150,46),(60,-330,120,40)))]; put(G,lambda t:(0,-34*t,0))
    H=hh3(crew=True); put(H,lambda t:V((2.6-1.5*t,-42+13*t,31-1.0*t))+shake(t,.5,1.2)); turn(H,lambda t:(-.13,.18*math.sin(t*1.1+.6),.05)); 
    tracers([(-40,40,16),(36,60,16)],lambda t:(0,-10,30),8,1.2,8,4,on=lambda t:t>1.3)
    return lambda t:aim(s.camera,V((-3.2+.5*t,9,24.4))+shake(t,.10+.10*t,7),V((.2-.75*t,-30+9*t,29.4-.1*t)),32,.05-.03*t)
def smokeline(a,b,t0,dur,n=26,r=3.2,seed=1,col=('#f4efe2','#e6dfcf','#fffaf0'),drift=(.6,0,0)):
    rd=random.Random(seed)
    for i in range(n):
        u=(i+.5)/n; o=ico(1,mat(col[i%3]),None,sub=1,jit=.16,seed=seed*50+i); p=V(a).lerp(V(b),u)+V((rd.uniform(-1,1),rd.uniform(-1,1),0))*r*.4; t1=t0+u*dur; s=r*rd.uniform(.7,1.25); w=rd.uniform(-1,1)
        ANIM.append((o,lambda t,o=o,p=p,t1=t1,s=s,w=w:(setattr(o,'location',p+V(drift)*max(0,t-t1)+V((0,0,s*.35*out((t-t1)/2)))),setattr(o,'scale',(max(.0001,s*(.25+.75*out((t-t1)/1.1))) if t>t1 else .0001,)*3),setattr(o,'rotation_euler',(w*.3*t,w*.2*t,w)))))
def s15():
    s=reset({**RES,'fogd':420,'sun':(.6,-.35,.5)}); floor(); canopy(jungle_kit(),(-80,80),(-30,190),8,(14,21),5); karst((-90,190,-3),120,38,51); karst((95,230,-3),150,46,52)
    for i,(x,y0,z,d) in enumerate(((-13,-20,33,0),(8,-34,37,.2))):
        a=a1e(seed=5+i); P=lambda t,x=x,y0=y0,z=z:V((x+3.5*t,y0+37*t,z-.8*t)); put(a,P); turn(a,lambda t,i=i:(-.02,.10*math.sin(t*1.3+i),-.08)); smokeline((x+1,y0+18,21),(x+9,y0+130,20),d+.1,2.3,46,5.0,3+i)
    smokeline((-34,30,20),(-30,160,20),-2,1.4,24,6,9)
    return lambda t:aim(s.camera,V((-1+1.0*t,-44+13*t,45.5-1.2*t))+shake(t,.15,4),V((3,60+11*t,25)),34,-.05)
def s16():   # straight down the cable
    s=reset({**RES,'fogd':150,'ao':1.6,'sun':(.35,-.3,.85)}); floor(('#2c3f27','#33482c','#273923')); hole=(1.72,3.35); canopy(jungle_kit(),(-42,42),(-42,46),5.6,(18,24),7,skip=lambda x,y:(x-hole[0])**2+(y-hole[1])**2<20)
    z=40; H=empty('H',None,(0,0,z)); box((2.2,1.7,.14),mat('#6d7560'),H,(.05,3.35,-.92)); box((.08,1.7,.3),mat('#5f7244'),H,(1.17,3.35,-1.0)); [box((.13,.34,.14),mat('#2b2118'),H,(1.02,y,-.78),(0,0,pi/2+q)) for y,q in ((3.0,.1),(3.42,-.1))]; p,e,J,cb=hang(H,HOIST,3,rider=False)
    L=lambda t:4.5+13.0*ease(t/2.3); ANIM.append((cb,lambda t:setattr(cb,'scale',(1,1,L(t))))); ANIM.append((e,lambda t:setattr(e,'location',(0,0,-L(t))))); e.scale=(1.5,)*3; turn(p,lambda t:(.03*math.sin(t*1.4),.035*math.cos(t*1.1),0)); turn(e,lambda t:(0,0,1.2*t))
    w=empty('down'); 
    for i in range(16): # rotor wash: leaves
        rd=random.Random(i); o=box((.35,.22,.02),mat(rd.choice(('#8fae58','#6f9a48','#c2b860')))); a,q,b=rd.uniform(0,6.3),rd.uniform(3,9),rd.uniform(0,1); ANIM.append((o,lambda t,o=o,a=a,q=q,b=b:(setattr(o,'location',(hole[0]+(q+2*((t*.8+b)%1))*math.cos(a+1.6*t),hole[1]+(q+2*((t*.8+b)%1))*math.sin(a+1.6*t),24+4*math.sin(t*2+b*6))),setattr(o,'rotation_euler',(t*7+a,t*5,a)))))
    return lambda t:aim(s.camera,V((2.15,2.45,z+1.75))+shake(t,.05,6),V((1.75,3.75,20)),21,.10+.05*t)
def s17():
    h=HIT2-T['s17'][0]; s,H,p,e,J,G=lift({**RES,'ao':1.2},v=0,z=36,L=15,pitch=.02,swing=lambda t:.02*math.sin(t*1.5),y=(-30,90),step=7.5); e.scale=(.0001,)*3
    K=h+1.05; kick=lambda t:sum(.10*math.exp(-(t-q)*4)*math.sin((t-q)*19) for q in (h,K) if t>q); ANIM[:]=[a for a in ANIM if a[0]!=H]; turn(H,lambda t:(.02+kick(t),.05*math.sin(t*1.2)-1.2*kick(t),-.35)); put(H,lambda t:V((0,0,36))+shake(t,.3,1.5))
    rd=random.Random(5)
    for t0,pt in ((h,(1.15,.4,.3)),(K,(1.0,-3.4,.35)),(h+.16,(1.12,1.6,-.4)),(K+.14,(.9,4.6,.6))):
        f=ico(.42,mat('#ffd878',1.3),H,pt,1,.3,seed=3); ANIM.append((f,lambda t,f=f,t0=t0:setattr(f,'scale',(1.0-(t-t0)*6,)*3 if t0<=t<t0+.14 else (.0001,)*3)))
        for i in range(9):
            o=box((.05,.34,.05),mat('#ffcf6a',1.25),H); d=V((rd.uniform(.5,1.4),rd.uniform(-1,1),rd.uniform(-.4,1.2)))*8; o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Y','Z'); ANIM.append((o,lambda t,o=o,d=d,t0=t0,pt=pt:(setattr(o,'location',V(pt)+d*max(0,t-t0)+V((0,0,-7))*max(0,t-t0)**2),setattr(o,'scale',(1,)*3 if t0<t<t0+.42 else (.0001,)*3))))
        for i in range(5): o=ico(.30,mat(('#5a5552','#45403f')[i%2]),H,sub=1,jit=.2,seed=i); w=rd.uniform(-.4,.4); ANIM.append((o,lambda t,o=o,t0=t0,pt=pt,i=i,w=w:(setattr(o,'location',V(pt)+V((.3+.5*(t-t0),w-.9*(t-t0),.2+(.6+.2*i)*(t-t0)))),setattr(o,'scale',(.5+1.6*out((t-t0)/.9))if t0<t<t0+1.3 else .0001 and (.0001,)*3) if False else setattr(o,'scale',((.4+1.2*out((t-t0)/.9))*(1-max(0,(t-t0-.7)/.6)) if t0<t<t0+1.3 else .0001,)*3))))
    tracers([(30,-34,16),(38,-10,16),(24,-40,16)],lambda t:(1.1,1,36.2),20,2.2,1.6,5)
    return lambda t:aim(s.camera,V((14.5-.8*t,-6.5+.8*t,30.5))+shake(t,.10+sum(.7*math.exp(-(t-q)*4) for q in (h,K) if t>q),13),V((.3,.2,36.2)),30,.05)
def s18():   # up through the roof, into the light
    s=reset({**RES,'ao':1.0,'fogd':300}); floor(); K=jungle_kit(('#3f6a35','#4d7a3a','#5d8a40','#6f9a48','#7da552'),sub=2); canopy(K,(-45,45),(-20,95),6.0,(17,21.5),8,skip=lambda x,y:abs(x)<9.5 and y<11)
    P=lambda t:V((0,4.5,13.6+5.9*ease(t/2.2)+.35*t)); e=empty('up'); penetrator(e); J=flyer(parent=e,loc=(0,-.17,-1.62)); pose(J,legL=(1.38,0,.42),legR=(1.38,0,-.42),shinL=-1.25,shinR=-1.12,body=.05); reach(J,'L',(-.02,.20,.55),(-1,-.1,-.6)); reach(J,'R',(.02,.20,.70),(1,-.1,-.6)); tube((0,0,0),(0,0,40),.022,.022,mat('#2e2f2f'),e,4); ANIM.append((J['head'],lambda t:setattr(J['head'],'rotation_euler',(.15+.35*ease((t-1.1)/.7),0,.1))))
    put(e,P); turn(e,lambda t:(.03*math.sin(t*2),.05*math.sin(t*1.6),-2.5+.35*t))
    for i,(x,y,z,w) in enumerate(((-2.3,2.2,15.2,2.0),(2.5,2.6,14.4,2.1),(-1.9,6.5,16.2,1.7),(2.2,6.8,16.4,1.8))): # near leaves he brushes past
        for j in range(4): o=ico(w*.5,mat(JGREEN[(i+j)%5]),None,(x+.7*math.sin(j*2),y+.6*math.cos(j*2.4),z+.5*math.sin(j*3)),1,.2,(1,1,.6),i*7+j)
    for i in range(18):
        rd=random.Random(i+40); o=box((.16,.10,.012),mat(rd.choice(('#8fae58','#6f9a48','#c2b860')))); a,b,q=rd.uniform(-3,3),rd.uniform(1,7),rd.uniform(0,1); ANIM.append((o,lambda t,o=o,a=a,b=b,q=q:(setattr(o,'location',(a+1.2*math.sin(2*t+q*9),b,16+5*((q+.35*t)%1))),setattr(o,'rotation_euler',(6*t+q*9,5*t,a)))))
    return lambda t:aim(s.camera,V((-1.6+.5*t,-4.4,16.2+1.5*ease(t/2.2))),V((0,4.5,16.0+2.7*ease(t/2.0))),30,.03)
def s19():
    s=reset({**RES,'sun':(-.7,.45,.45),'ao':.35,'fogd':160,'amb_dn':'#7c7468'}); G=empty('g'); floor(z=-22).parent=G; canopy(jungle_kit(top_only=True),(-10,95),(-60,140),7,(14,20),6,G,-24); put(G,lambda t:(0,-(3*t+16*max(0,t-.9)**2),0))
    C=empty('cab'); O,D,I=mat('#5f7244'),mat('#23272a'),mat('#59624a'); b,h=aviator(C,helmet='#e9e4d2',skin='#d59c74',hair='#3a2a1c'); tube((-.15,.10,.12),(-.05,.235,.085),.010,.010,D,h,4); ico(.022,D,h,(-.045,.24,.083),1)
    turn(h,lambda t:(-.06*ease((t-1)/.5),0,-.62*(1-ease((t-.45)/.4))+.10)); turn(C,lambda t:(-.13*ease((t-1.0)/.8),.03*math.sin(t*1.5),0))
    for a,q in (((1.0,.9,-.55),(.9,.35,1.0)),((1.05,-.65,-.55),(.95,-.65,1.0)),((1.0,.9,-.55),(1.05,-.65,-.55)),((.9,.35,1.0),(.95,-.65,1.0)),((-.75,1.75,-.5),(-.6,1.1,1.0)),((1.0,.9,-.55),(.1,1.85,-.5)),((.9,.35,1.0),(.05,1.15,1.05)),((.1,1.85,-.5),(.05,1.15,1.05)),((-.75,1.75,-.5),(.1,1.85,-.5))): tube(a,q,.045,.045,O,C,5)
    box((2.2,.5,.55),D,C,(0,1.55,-.80)); [disc(C,(-.6+i*.28,1.28,-.68),(-.3,-1,.5),.09,mat('#cfcab0'),9) for i in range(5)]; box((.75,.14,1.3),I,C,(0,-.36,-.3)); box((.4,.12,.3),I,C,(0,-.36,.52))
    st=empty('stick',C,(0,.62,-1.0)); tube((0,0,0),(0,-.06,.62),.022,.022,D,st,6); box((.06,.08,.14),D,st,(0,-.06,.68)); turn(st,lambda t:(-.09*ease((t-.95)/.4),0,0)); 
    for sx in (1,-1): tube((sx*.42,.14,-.85),(sx*.05,.55,-.38),.075,.055,mat(SUIT),C,7)
    ico(.07,mat('#7c6a48'),st,(0,-.06,.64),1,scale=(.9,1,1.2))
    return lambda t:aim(s.camera,V((-1.75+.10*t,1.62-.10*t,.42))+shake(t,.02+.03*ease((t-1)/.5),9),V((.05,.08,.24)),36,.02)
def s20():
    s,H,p,e,J,G=lift({**RES,'fogd':420},v=0,z=42,L=15,pitch=-.24,y=(-80,260),x=(-75,75),step=7.6,seed=12); D=lambda t:9*t+7.5*t*t
    ANIM[:]=[a for a in ANIM if a[0] not in(H,p,G)]; put(H,lambda t:V((-2-1.6*t,-6+D(t)*.55,41+1.6*t))); turn(H,lambda t:(-.10-.18*ease(t/.9),-.10*ease(t/1.2),.10*ease(t))); turn(p,lambda t:(-.05-.42*ease(t/1.1)+.10*math.sin(max(0,t-.8)*2)+.10+.18*ease(t/.9),.06*math.sin(t*1.3),0)); put(G,lambda t:(0,-D(t)*.45,0))
    tracers([(-30,30,16),(34,50,16),(-18,70,16),(30,10,16)],lambda t:(-2-1.6*t,-10+D(t)*.55,38),20,1.5,6,3); [airburst(q,a,2.0,i+4) for i,(q,a) in enumerate((((10,14,47),.35),((-13,24,40),.8),((9,42,52),1.3),((-8,52,48),1.7)))]
    return lambda t:aim(s.camera,V((-19+3.2*t,-27+3*t+D(t)*.18,27+1.2*t))+shake(t,.18,6),V((-1,-6+D(t)*.53,29.0+1.4*t)),27,-.06+.02*t)
def s20b():  # near silence
    s=valley({**EVE,'fogd':900,'ao':5,'sun':(-.10,.8,.28)}); sun_disc(60,1400,.19,-.06); K=jungle_kit(top_only=True); canopy(K,(-70,70),(-10,200),10,(9,14),5,None,-10)
    H=hh3(crew=False); H.scale=(1.0,)*3; p,e,J,cb=hang(H,HOIST,15); put(H,lambda t:(-3+1.2*t,54+13*t,55+1.2*t)); turn(H,lambda t:(-.12,.03,-.08)); turn(p,lambda t:(-.12+.12+.03*math.sin(t),.05*math.sin(t*1.2),0))
    return lambda t:aim(s.camera,V((2,0,41+1.0*t)),V((-.5,60+4*t,44.8+.6*t)),38,0)
def s21():   # the photograph
    s=ramp({**HUM,'sun':(-.45,-.6,.5),'ao':.45,'sunc':'#ffe6b8','amb_dn':'#94876f'},260); H=hh3(crew=False,spin=0,wheels=True); H.location=(-4.5,3.2,1.68); H.rotation_euler=(0,0,-pi/2+.10)  # right side to the camera
    K=jungle_kit(seed=6); [inst(K[i%5],(-60+i*8,70,0),(0,0,i),(14,14,13)) for i in range(17)]
    H.rotation_euler=(0,0,-pi/2)
    for o in bpy.context.scene.objects:
        if o.name.startswith('blade'): o.visible_shadow=False   # keep the faces in the sun
    # right to left as the caption of the real photo gives them: PJ in the door, flight mechanic, copilot, survivor, pilot
    X=(-2.05,-1.08,-.22,.72,1.55); X=(.75,-.62,-1.36,.0,0)
    P=[]
    for i,(x,y,r,z,h,sk,kw) in enumerate(((-1.15,1.97,pi,.88,1.70,SKIN,{}),(-1.02,-.55,pi-.10,0,1.72,'#c98f68',{}),(-.36,-.25,pi-.04,0,1.78,SKIN,{}),(.32,-.45,pi+.03,0,1.76,SKIN,{}),(1.0,-.28,pi+.12,0,1.80,'#d59c74',{}))):
        J=flyer(helmet=None,loc=(x,y,z),rot=r,skin=sk,hair=('#5a3a22','#2f241c','#4a321f',HAIR,'#3a2a1c')[i],vest=i in(0,1,3),suit=(SUIT,'#6f7850','#5f6a46',SUIT,'#6a744e')[i]); J['root'].scale=(h/1.75,)*3; pose(J,armL=.05,armR=.05,foreL=.15,foreR=.12); P.append(J); ANIM.append((J['body'],lambda t,J=J,i=i:setattr(J['body'],'location',(0,0,.95+.004*math.sin(t*2+i)))))
    reach(P[3],'L',(-.62,-.04,.42),(-.6,-.5,-.6)); reach(P[4],'R',(.62,-.04,.42),(.6,-.5,-.6))  # arms round shoulders
    for J,a in ((P[2],.10),(P[1],-.08),(P[4],.12)): J['head'].rotation_euler=(0,0,a)
    fr=empty('print'); W=mat('#f4efe2',1,1,False); D=4.0
    def cam(t): return V((-.05,-6.7+.12*t,1.45)),V((-.06,0,1.30))
    # white print border, riding on the camera, drops in with the shutter
    for sz,lc in (((.025,.76),(-.2575,.04)),((.025,.76),(.2575,.04)),((.54,.03),(0,.405)),((.54,.09),(0,-.295))): obj('b',[(lc[0]+a*sz[0]/2,lc[1]+b*sz[1]/2,0) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,2,3)],W,None,fr)
    B=mat('#33302e',1,1,False)
    for sz,lc in (((.3,1.6),(-.42,0)),((.3,1.6),(.42,0)),((1.2,.3),(0,.57)),((1.2,.3),(0,-.49))): obj('b',[(lc[0]+a*sz[0]/2,lc[1]+b*sz[1]/2,-.002) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,2,3)],B,None,fr)
    fr.rotation_mode='QUATERNION'
    def fn(t):
        c,g=cam(t); q=(g-c).to_track_quat('-Z','Y'); k=1+1.6*(1-out((t-SHUT)/.25)); fr.rotation_quaternion=q@Euler((0,0,.02*0)).to_quaternion(); fr.location=c+q@V((0,.0,-1.0)); fr.scale=(k,k,1) if t>=SHUT else (.0001,)*3
    ANIM.append((fr,fn))
    return lambda t:aim(s.camera,*cam(t),36,0)
SHUT=1.55
STUDIO=dict(sun=(-.45,-.75,.5),sunc='#ffe6bd',sunp=2.9,amb_up='#6b7f94',amb_dn='#3f4a4c',fog='#1f2f36',fogd=0,sky_top='#1d3340',sky_hor='#2f4c56',sky_bot='#1f2f36',ao=.3)
def motes():
    for i in range(26): rd=random.Random(i); o=ico(.018,mat('#ffe2a4',1),None,sub=1); a,b,c=rd.uniform(-2,2),rd.uniform(-1,2),rd.uniform(-2,3); put(o,lambda t,a=a,b=b,c=c:(a+.1*math.sin(t+c),b,c+.12*t))
def star_(par,r,ri,y0,y1,m,z=0,edge=0):
    P=[((r if i%2==0 else ri)*math.sin(pi*i/5),(r if i%2==0 else ri)*math.cos(pi*i/5)+z) for i in range(10)]; vs=[(0,y1,z)]+[(a,y0+edge,b) for a,b in P]; n=10
    return obj('star',vs+[(a,y0+.08,b) for a,b in P],[(0,i+1,(i+1)%n+1) for i in range(n)]+[(i+1,(i+1)%n+1,n+(i+1)%n+1,n+i+1) for i in range(n)],m,None,par)
def ribbon(par,bands,z0,w=.62,h=1.5):
    x=-w
    for f,c in bands: d=2*w*f; box((d,.05,h),mat(c),par,(x+d/2,0,z0+h/2)); x+=d
def silver_star(par):
    G,S=mat('#e2b04a'),mat('#eef0ee'); star_(par,1.0,.42,-.02,-.20,G); R=[]
    for i in range(16): a=2*pi*i/16; R.append(a); ico(.05,G,par,(.36*math.sin(a),-.13,.36*math.cos(a)),1,scale=(.6,.6,1))
    star_(par,.17,.07,-.17,-.26,S); loft([[(-.24,.03,.90),(.24,.03,.90),(.24,-.05,.90),(-.24,-.05,.90)],[(-.3,.03,1.12),(.3,.03,1.12),(.3,-.05,1.12),(-.3,-.05,1.12)]],G,None,par)
    B,W,R_='#27408c','#f4efe6','#b02a30'; ribbon(par,((.12,B),(.03,W),(.09,B),(.17,W),(.18,R_),(.17,W),(.09,B),(.03,W),(.12,B)),1.10)
def purple_heart(par):
    G,P,G2=mat('#e2b04a'),mat('#5a2a86'),mat('#f6d27a'); n=28; hp=lambda k:[(k*.92*16*math.sin(a)**3/17,k*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))/16) for a in [2*pi*i/n for i in range(n)]]
    loft([[(x,.10,z) for x,z in hp(1.0)],[(x,-.06,z) for x,z in hp(1.0)],[(x,-.11,z) for x,z in hp(.93)]],G,None,par); loft([[(x,-.10,z) for x,z in hp(.84)],[(x,-.135,z) for x,z in hp(.80)]],P,None,par)
    pr=[(-.22,-.52),(.20,-.52),(.24,-.36),(.10,-.26),(.09,-.17),(.18,-.14),(.20,-.06),(.18,-.02),(.21,.02),(.19,.06),(.27,.12),(.19,.21),(.19,.31),(.12,.42),(-.04,.47),(-.18,.40),(-.25,.26),(-.24,.10),(-.30,-.02),(-.33,-.16),(-.24,-.22),(-.16,-.28)]; pr=[(-x*.86,z*.86+.02) for x,z in pr]; loft([[(x,-.12,z) for x,z in pr],[(x*.97,-.19,z*.97) for x,z in pr]],G2,None,par)
    loft([[(-.20,.03,.82),(.20,.03,.82),(.20,-.05,.82),(-.20,-.05,.82)],[(-.27,.03,1.12),(.27,.03,1.12),(.27,-.05,1.12),(-.27,-.05,1.12)]],G,None,par)
    loft([[(-.17,-.10,.98),(.17,-.10,.98),(.17,-.10,.80),(0,-.10,.62),(-.17,-.10,.80)],[(-.16,-.15,.97),(.16,-.15,.97),(.16,-.15,.80),(0,-.15,.64),(-.16,-.15,.80)]],mat('#f4efe6'),None,par); [box((.30,.02,.028),mat('#b02a30'),par,(0,-.155,z)) for z in (.80,.87)]
    ribbon(par,((.08,'#efe6f4'),(.84,'#5a2a86'),(.08,'#efe6f4')),1.12)
def s22():
    s=reset(STUDIO); motes()
    for x,y in ((-.92,0),(.92,.35)): e=empty('ss',None,(x,y,.15)); silver_star(e); turn(e,lambda t,x=x:(0,.03*math.sin(t*2+x),-.45+.38*t))
    return lambda t:aim(s.camera,V((-.3+.15*t,-9.4+.6*t,.7)),(0,0,.42),42)
def s22b():
    s=reset({**STUDIO,'sky_top':'#2a2550','sky_hor':'#4a3a66','sky_bot':'#2a2340','amb_up':'#6f6a94','amb_dn':'#4a3850'}); motes(); e=empty('ph',None,(0,0,0)); purple_heart(e); turn(e,lambda t:(0,.03*math.sin(t*2),.5-.42*t)); return lambda t:aim(s.camera,V((0,-7.2+.5*t,.6)),(0,0,.25),43)
def s24():
    s=valley({**HUM,'fogd':900,'ao':3,'sun':(.6,-.45,.55)},4); a=a10(); P=lambda t:V((-14+9.5*t,46-9.5*t,39+1.0*t)); put(a,P); turn(a,lambda t:(.03,-.30-.30*ease(t/1.6),-2.28)); G=empty()
    return lambda t:aim(s.camera,V((-1+1.2*t,4,33.5))+shake(t,.12,5),P(t)*.9+V((2.6,4,5.0)),32,.06-.03*t)
def s24b():   # on the drawing table: the armoured tub round the pilot
    s=reset({**HUM,'sun':(-.5,-.55,.6),'sunc':'#ffe7c0','fogd':80,'ao':.35,'amb_up':'#a9b6bf','amb_dn':'#8a7c6a','sky_top':'#6d7f86','sky_hor':'#8b9a9a','sky_bot':'#6d7f86','fog':'#8b9a9a'}); box((5,3.2,.12),mat('#9a7248'),None,(0,.4,.9)); box((3.4,2.4,.01),mat('#3b6d94'),None,(0,.35,.966),(0,0,.04)); W=mat('#dbe8ee',.9)
    quads([((-1.6+i*.2,.35,.974),(.004,0,0),(0,1.15,0)) for i in range(17)]+[((0,-.75+i*.2,.974),(1.6,0,0),(0,.004,0)) for i in range(12)],mat('#6f98b6'))
    for i,(x,y,z,r) in enumerate(((-1.5,-.8,1.0,.5),(-1.44,-.7,1.02,.9))): tube((x,y,z),(x+.34*math.cos(r),y+.34*math.sin(r),z),.012,.012,mat('#d9a52c'),None,6)
    a=a10(); a.scale=(.125,)*3; a.location=(0,.35,1.62); tube((0,.35,.97),(0,.35,1.5),.02,.02,mat('#3a4046'),None,6); disc(None,(0,.35,.98),(0,0,1),.16,mat('#3a4046'),12); turn(a,lambda t:(.10,.10,-2.5-.45*t))
    for x,rz,sh in ((-1.25,-.25,'#e6e2d4'),(1.3,.3,'#8fa3b4')):
        J=fig(sh,'#4a4f58','#c98f68' if x>0 else SKIN,HAIR,loc=(x,2.55,0),rot=pi+rz); pose(J,body=-.22,armL=.75,armR=.75,foreL=.25,foreR=.3,head=-.18); box((.05,.02,.32),mat('#6b2f30'),J['body'],(0,.155,.28))
        ANIM.append((J['head'],lambda t,J=J,x=x:setattr(J['head'],'rotation_euler',(-.18,0,.25*x*math.sin(t*1.1)))))
    box((14,.2,8),mat('#aeb7b2'),None,(0,6.5,3)); quads([((-3+i*3,6.38,3.0),(1.1,0,0),(0,0,1.1)) for i in range(3)],mat('#dff0f2',1)); box((14,14,.1),mat('#7f7a70'),None,(0,0,-.05))
    return lambda t:aim(s.camera,V((-.9+.5*t,-3.1+.12*t,2.35)),V((0,.6,1.48)),32,.02)
def s25():
    s=ramp({**EVE,'ao':.4},420); sun_disc(46,900,.13,.10); f=f105(burner=0,load=False); f.location=(5.2,11,2.35); f.rotation_euler=(0,0,.75); [tube((x,y,-.6),(x,y,-2.35),.09,.09,mat('#d8d6cc'),f,5) for x,y in ((-1.7,-4),(1.7,-4),(0,4.2))]
    for x,y in ((-1.7,-4),(1.7,-4),(0,4.2)): tube((x-.14,y,-2.0),(x+.14,y,-2.0),.36,.36,mat('#23262a'),f,9)
    J=fig('#33456b','#2e3e61',SKIN,'#6f6358','service','#33456b',loc=(-.3,0,0),rot=pi+.35); b=J['body']; box((.17,.02,.07),mat('#c0a050'),b,(-.11,.150,.36)); box((.17,.022,.03),mat('#5a2a86'),b,(-.11,.152,.33)); box((.05,.02,.24),mat('#1d2740'),b,(0,.145,.33)); [ico(.018,mat('#e8e4d6'),b,(sx*.19,.03,.50),1) for sx in (1,-1)]
    pose(J,armL=.03,foreL=.08); ANIM.append((J['armR'],lambda t:salute(J,ease((t-.5)/.4)))); ANIM.append((J['foreR'],lambda t:None)); ANIM.append((b,lambda t:setattr(b,'location',(0,0,.95+.004*math.sin(t*2)))))
    return lambda t:aim(s.camera,V((-.75+.14*t,-4.9+.22*t,1.1)),V((0,0,1.62)),33,0)
def s26():   # the same cable, seen the other way: calm, evening, pulling back
    s=valley({**EVE,'fogd':1100,'ao':1.5,'sun':(-.5,.62,.33)}); sun_disc(62,1500,.17,-.20); K=jungle_kit(top_only=True); canopy(K,(-75,75),(20,230),10,(9,14),5,None,-14)
    H=hh3(); p,e,J,cb=hang(H,HOIST,15); z0=52; put(H,lambda t:(-1.72,20,z0+.3*math.sin(t))); turn(H,lambda t:(-.06,.02*math.sin(t),-.5)); turn(p,lambda t:(.03+.03*math.sin(t*1.1),.04*math.sin(t*.9),0)); turn(e,lambda t:(0,0,2.2+.25*t)); 
    A,B=V((-1.5,11.0,38.4)),V((-8.5,-17,37)); k=lambda t:ease(t/3.6); return lambda t:aim(s.camera,A.lerp(B,k(t)),V((-.3,22,37.7)).lerp(V((-.6,22,41.2)),k(t)),34-3*k(t),.02)
COUNT_SHOTS=()
LABELS=[(0,3.7,['TRUE STORY'],285),(8.0,11.2,['MAY 22, 1966','LAOS'],285),(11.5,13.6,['1ST LT. RICHARD H. HACKFORD','469TH TACTICAL FIGHTER SQUADRON'],1465),(37.6,40.2,['JOLLY GREEN 56','HH-3E RESCUE HELICOPTER'],285),(49.8,51.85,['CAPT. JAMES L. BUTERA','HELICOPTER PILOT'],1465),(71.6,75.0,['COL. RICHARD H. HACKFORD JR.','1942 - 2010'],1465)]
SOURCE=(71.9,'SOURCE: NATIONAL PURPLE HEART HONOR MISSION')
HITS=[(HIT1,2),(HIT2,3)]
FLASHES=[(HIT1,.1),(HIT2,.1),(55.7+SHUT,.16)]
INSERTS=[(23.95,26.55,'number',dict(to=15,label='MORE MILES')),(68.2,70.7,'years',dict(points=[[1964,''],[1966,''],[1990,'26 YEARS']],at=2))]
