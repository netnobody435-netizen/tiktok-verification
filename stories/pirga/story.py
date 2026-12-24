"""Pirga: seen from inside the rubble. New models (fig, bust, barracks, val, flag_us) live in engine/lp.py."""
import random
from lp import *
SLUG='pirga'; FPS=30; END=71.9; PCT=67
VOICE='am_michael'; SPEED=1.08
SAY={'December 7th, 1941':'December seventh, nineteen forty-one','1922':'nineteen twenty-two','1957':'nineteen fifty-seven','189':'a hundred and eighty-nine','303':'Three hundred and three','Pirga':'Peerga'}
L=[
("s01","There is a man under this.",0.3),
("s01","And he's still alive.",0.45),
("s02","December 7th, 1941. Hickam Field, Hawaii.",0.2),
("s03","Right next to Pearl Harbor.",0.35),
("s04","Sergeant Michael Pirga is in his barracks.",0.3),
("s05","He was born in Poland, and came to New York as a child.",0.25),
("s06","He's been a soldier since 1922.",0.45),
("s07","Five minutes to eight. Planes.",0.35),
("s08","They bomb the hangars.",0.25),
("s09","They bomb the barracks.",0.3),
("s10","One bomb hits the mess hall. Thirty-five men are killed at breakfast.",0.5),
("s11","Then Pirga's building comes down.",0.2),
("s11","With him inside.",1.7),
("s12","Everything goes dark.",0.7),
("s13","That morning, the bombers came back. Twice.",0.35),
("s14","So who comes for a man nobody can see?",0.7),
("s15","The men he served with.",0.3),
("s16","They dig.",0.45),
("s16","How long he was down there, the records don't say.",0.35),
("s17","Only that his friends dug him out.",1.6),
("s18","At Hickam, 189 people were killed. 303 were wounded.",0.25),
("s18","He was one of them.",0.45),
("s19","He spent eight months in the hospital.",0.35),
("s20","They gave him the Purple Heart.",0.4),
("s21","And then, he stayed in uniform.",0.25),
("s21","Until 1957. Thirty-five years.",0.45),
("s22","At Hickam, they kept the bullet holes in the walls.",0.4),
("s23","A building fell on Michael Pirga.",0.3),
("s24","He served fifteen more years.",1.1),
]
T={'s01':(0,3.1),'s02':(3.1,6.95),'s03':(6.95,8.6),'s04':(8.6,11.4),'s05':(11.4,14.9),'s06':(14.9,17.65),'s07':(17.65,19.8),'s08':(19.8,21.3),'s09':(21.3,22.75),
   's10':(22.75,24.95),'s10b':(24.95,27.2),'s11':(27.2,30.5),'s11b':(30.5,31.8),'s12':(31.8,33.65),'s13':(33.65,36.4),'s14':(36.4,39.2),'s15':(39.2,41.65),'s16':(41.65,44.6),'s17':(44.6,47.9),
   's18':(47.9,50.9),'s18b':(50.9,54.45),'s19':(54.45,56.65),'s20':(56.65,58.55),'s21':(58.55,60.5),'s21b':(60.5,64.0),'s22':(64.0,67.0),'s23':(67.0,69.0),'s24':(69.0,71.9)}
HIT1=24.0; HIT2=28.95
MORN=dict(sun=(-.6,-.45,.5),sunc='#ffe6bd',sunp=2.8,amb_up='#a9c2e8',amb_dn='#8a7a86',fog='#f6d3b0',fogd=900,sky_top='#3f86cf',sky_hor='#fbdcb6',sky_bot='#f3cfae',ao=.9)
SMOKE=dict(sun=(-.6,-.5,.42),sunc='#ffc48c',sunp=2.7,amb_up='#9a93b4',amb_dn='#80595c',fog='#d99a78',fogd=260,sky_top='#5b5f86',sky_hor='#f0a878',sky_bot='#d99a78',ao=.8)
DUSK=dict(sun=(-.35,.75,.22),sunc='#ffb37a',sunp=2.5,amb_up='#8c86c0',amb_dn='#8a5468',fog='#f3a77e',fogd=430,sky_top='#3a3f7e',sky_hor='#ffbf86',sky_bot='#f3a77e',ao=.5)
KH,SK=('#b39a66','#a68e5c'),('#dca57e','#c98f68','#e0ae88','#b87f5a')
def sun_disc(r,dist,el,az=0,col='#fff0c8'):
    q=V((math.sin(az)*math.cos(el),math.cos(az)*math.cos(el),math.sin(el)))*dist; n=-q; disc(None,q*1.01,n,r*1.35,mat('#ffd39c',1,1,False),32); disc(None,q,n,r,mat(col,1.05,1,False),32)
def grass(size=600,cols=('#7d9a52','#89a65a','#93ad62'),n=36,amp=.15,seed=2): return terrain(size,n,amp,20,cols,(0,0,-amp*.8),seed)
def jag(x,y,rd,k=.25): return [x+rd.uniform(-k,k),y+rd.uniform(-k,k)]
def rubble(seed=5,n=170,R=6.5,H=2.9,gap=None,parent=None):
    """heap of broken concrete: slabs, blocks, window frames, bent bars. gap=(x,y,r) stays open"""
    rd=random.Random(seed); C=[mat(c) for c in ('#d8cfb9','#c6bca4','#b5aa93','#e4dcc8','#a89c88')]; e=empty('rubble',parent); ico(1,mat('#a1957f'),e,(0,0,-.25),2,.16,(R*.84,R*.60,H*.62),seed)
    for i in range(n):
        a=rd.uniform(0,2*pi); q=rd.random()**.72; x,y=R*q*math.cos(a),R*.74*q*math.sin(a); z=H*(1-q**1.7)*rd.uniform(.75,1.02)
        if gap and (x-gap[0])**2+(y-gap[1])**2<gap[2]**2: continue
        big=rd.random()<.24; sz=(rd.uniform(1.3,2.4),rd.uniform(.8,1.5),rd.uniform(.18,.3)) if big else [rd.uniform(.3,.85) for _ in range(3)]
        box(sz,rd.choice(C),e,(x,y,z+.08),(rd.uniform(-.7,.7),rd.uniform(-.7,.7),rd.uniform(0,3)),rd.uniform(.8,1))
    D=mat('#4a3a34')
    for i in range(9):
        a=rd.uniform(0,2*pi); q=rd.uniform(.2,.8); p=V((R*q*math.cos(a),R*.7*q*math.sin(a),H*(1-q**1.7)+.1)); m=p+V((rd.uniform(-.4,.4),rd.uniform(-.3,.3),rd.uniform(.4,.8))); tube(p,m,.03,.03,D,e,4); tube(m,m+V((rd.uniform(-.5,.5),rd.uniform(-.3,.3),rd.uniform(-.1,.4))),.03,.022,D,e,4)
    for x,y,z,r in ((-2.6,-2.4,1.75,.5),(3.1,-1.7,1.7,-.7)):   # window frames
        w=empty('frame',e,(x,y,z),(-.5,r,.3)); G=mat('#4f8a86')
        for lc,sz in (((-.6,0,0),(.09,.09,1.5)),((.6,0,0),(.09,.09,1.5)),((0,0,.7),(1.3,.09,.09)),((0,0,-.7),(1.3,.09,.09)),((0,0,0),(1.2,.05,.05))): box(sz,G,w,lc)
    return e
def broken_block(x,y,rot,L=22,cutx=4,seed=1):
    """what still stands beside the heap: a three-storey end with an open, broken side"""
    e=empty('standing',None,(x,y,0),(0,0,rot)); barracks(L,11,3,e); rd=random.Random(seed); C=mat('#cfc5ae')
    for f in range(4):
        for i in range(5): box((rd.uniform(.5,2.2),1.9,.3),C,e,(-L/2-rd.uniform(.2,1.2),-4+i*2,f*3.5+.1),(0,rd.uniform(-.25,.1),0))
    quads([((-L/2-.05,0,z),(0,4.9,0),(0,0,1.5)) for z in (1.9,5.4,8.9)],mat('#4a4240'),e); return e
def hook(look,t0=0,calm=False):
    s=reset(look); grass(500,('#8f8a5a','#9a9462','#857e54')); rubble(); broken_block(15,13,-.15); broken_block(-19,17,pi+.12,20,seed=4)
    if not calm:
        column((-5,17,1),40,4.4,24,3,lean=(.12,0)); column((-26,40,1),52,7,16,8); barracks(30,11,3,None,(-34,52,0),.1)
        for i in range(8): o=ico(.05,mat('#ffb04a',1.1),None,sub=1); ANIM.append((o,lambda t,o=o,i=i:setattr(o,'location',(math.sin(i*7+t)*3+i*.5-2,-3+math.cos(i*3)*2,(i*.7+t*1.3)%6))))
    for i,(x,y) in enumerate(((-11,9),(11.5,6.5),(24,16))): palm((x,y,0),8+i,i)
    return s
def s01():
    s=hook({**SMOKE,'ao':.6}); return lambda t:aim(s.camera,V((-3.4+.5*t,-14.6+1.75*t,9.4-1.95*t))+shake(t,.05,2),V((.1,0,2.35-.18*t)),32,.05-.015*t)
def water(cols=('#3f87a6','#4a93b0','#3a7c9c'),size=1600,loc=(0,0,0),amp=.5,n=60,sc=14): return terrain(size,n,amp,sc,cols,loc,9)
def battleship(loc,rot=0,k=1,tri=True):
    e=empty('ship',None,loc,(0,0,rot)); e.scale=(k,)*3; G,D,L=mat('#6f7b86'),mat('#4c5660'),mat('#8b97a0')
    loft([[(0,92,8),(0,92,8.1),(0,86,0),(0,86,0)],[(-9,60,7),(9,60,7),(6,60,-1),(-6,60,-1)],[(-15,20,6),(15,20,6),(13,20,-1),(-13,20,-1)],[(-15,-40,6),(15,-40,6),(13,-40,-1),(-13,-40,-1)],[(-8,-88,6),(8,-88,6),(5,-84,-1),(-5,-84,-1)]],[G,L],lambda p:1 if p.normal.z>.6 else 0,e,'hull')
    box((17,46,6),G,e,(0,2,9)); box((12,20,7),L,e,(0,10,15)); box((7,8,9),G,e,(0,18,21)); tube((0,-6,10),(0,-6,27),4,3.6,D,e,8)
    for y in (16,-22):
        for a in (0,2.1,4.2): tube((5*math.sin(a),y+5*math.cos(a),10),(1.2*math.sin(a),y+1.2*math.cos(a),37),.55,.4,D,e,4)
        box((7,7,4),G,e,(0,y,38))
    for y,z,sg in ((48,8,1),(34,11.5,1),(-46,8,-1),(-60,7.5,-1)):
        box((11,12,4.5),D,e,(0,y,z+1),taper=.85)
        for x in (-3,0,3): tube((x,y+sg*5,z+1.6),(x,y+sg*18,z+2.6),.6,.5,D,e,5)
    return e
def base(look,ships=True,n=5):
    """Hickam from the south: big barracks, hangar line, harbour behind"""
    s=reset(look); grass(900,('#7d9a52','#89a65a','#93ad62'),44,.6); water(loc=(0,900,.8),size=1200,amp=.8,n=50,sc=30)
    spine=box((9,70,11),mat('#e9e2cf'),None,(0,35,5.5)); box((11,72,.3),mat('#4f8a86'),None,(0,35,11.1)); box((26,26,9),mat('#ded6c0'),None,(0,36,4.5)); loft([[(-14,22,9),(14,22,9),(14,50,9),(-14,50,9)],[(-9,35.9,13.5),(9,35.9,13.5),(9,36.1,13.5),(-9,36.1,13.5)]],mat('#a9604a'))
    for y in (2,21,51,70):
        for sx in (-1,1): barracks(36,10,3,None,(sx*24,y,0),0)
    for i in range(4):
        for r in (0,1):
            hangar((-92+i*4,8+i*42,0),pi/2) if r==0 else None
    for i,(x,y) in enumerate(((-9,-14),(10,-17),(-24,-12),(27,-13),(47,8),(48,40),(-49,30),(-48,60),(18,-34),(-17,-36))): palm((x,y,0),9+(i*7%4),i)
    box((9,300,.1),mat('#a59c8c'),None,(-62,90,.75)); box((170,8,.1),mat('#a59c8c'),None,(0,-24,.75))
    tube((0,-19,0),(0,-19,17),.13,.08,mat('#e8e4da'),None,6); flag_us(None,(.1,-19,13.6),5,2.7)
    if ships:
        for i in range(n): battleship((-120+i*88,470+i*18,1.2),pi/2+.06*i,.62)
        terrain(420,20,7,60,('#7f9a5a','#88a262'),(60,640,-1.5),4)
    ridge(1500,190,'#7f9a86',3); ridge(1950,300,'#8aa3a0',5)
    return s
def hangar(loc,rot,parent=None,k=1):
    e=empty('hangar',parent,loc,(0,0,rot)); e.scale=(k,)*3; W,R,D=mat('#e3dac4'),mat('#7d8a86'),mat('#5b6a6c'); n=9; prof=[(18*math.cos(pi*i/(n-1)),7.5+6.5*math.sin(pi*i/(n-1))) for i in range(n)]
    loft([[(18.6,y,0)]+[(x*1.03,y,z+.1) for x,z in prof]+[(-18.6,y,0)] for y in (-17,17)],[R,W],lambda p:1 if abs(p.normal.y)>.8 else 0,e)
    for s in (-1,1):
        box((31,.3,8.6),D,e,(0,s*17.1,4.3)); quads([((x,s*17.3,4.3),(1.7,0,0),(0,0,3.6)) for x in (-12,-8,-4,0,4,8,12)],mat('#93a3a2'),e)
        for x in (-18,18): box((4,4,13),W,e,(x,s*16,6.5))
    return e
def s02():
    s=base({**MORN,'fogd':1500}); cl=[cloud(40+i*9,i,None,(-380+i*170,1250+60*(i%2),260+45*(i%3)),n=5) for i in range(5)]
    return lambda t:aim(s.camera,V((-30+7*t,-112+6*t,47-3.2*t)),V((3,60,3)),34,-.02)
def s03():
    s=reset({**MORN,'fogd':2600,'sun':(-.5,-.6,.45)}); water(n=90,amp=1.0,sc=16,size=1300,loc=(0,420,-.4))
    for i in range(5): battleship((-104+i*66,250+i*62,0),pi/2+.45,.8)
    terrain(500,20,9,60,('#7f9a5a','#88a262'),(150,640,-3),4)
    ridge(1500,190,'#7f9a86',3); ridge(1950,300,'#8aa3a0',5)
    return lambda t:aim(s.camera,V((-60+11*t,45,15+1.5*t)),V((-22+9*t,330,14)),40,.02)
def bay_room(look):
    s=reset(look); W,F,G=mat('#d9cfb8'),mat('#8a5b41'),mat('#4f8a86'); box((14,9,.1),F,None,(0,-2,-.05)); box((14,9,.2),mat('#cfc6b2'),None,(0,-2,3.5))
    for x in (-5.4,-2.7,0,2.7,5.4): box((1.1,.25,3.5),W,None,(x,-5.6,1.75))
    box((14,.25,.95),W,None,(0,-5.6,.47)); box((14,.25,.7),W,None,(0,-5.6,3.2))
    for x in (-4.05,-1.35,1.35,4.05):
        for lc,sz in (((x-.76,-5.5,1.9),(.08,.1,1.95)),((x+.76,-5.5,1.9),(.08,.1,1.95)),((x,-5.5,.95),(1.65,.2,.08)),((x,-5.5,2.85),(1.6,.1,.08)),((x,-5.55,1.9),(.05,.05,1.9)),((x,-5.55,1.9),(1.5,.05,.05))): box(sz,G,None,lc)
    for x,y in ((-2.4,-4.3),(2.4,-4.3),(-2.5,-2.2),(2.7,-2.2)): bed((x,y,0),pi/2)
    return s
def bed(loc,rot,blanket='#6f7046',parent=None,frame='#5a5e60'):
    e=empty('bed',parent,loc,(0,0,rot)); M=mat(frame)
    for x in (-.42,.42):
        for y,h in ((-.98,.85),(.98,1.1)): tube((x,y,0),(x,y,h),.028,.028,M,e,5)
        tube((x,-.98,.42),(x,.98,.42),.025,.025,M,e,4)
    for y,h in ((-.98,.85),(.98,1.1)):
        for z in (h,h-.3): tube((-.42,y,z),(.42,y,z),.022,.022,M,e,4)
        for x in (-.21,0,.21): tube((x,y,h),(x,y,h-.3),.014,.014,M,e,4)
    box((.84,1.9,.17),mat('#efe8d8'),e,(0,0,.52)); box((.88,1.3,.19),mat(blanket),e,(0,-.3,.53)); box((.6,.36,.13),mat('#f7f2e6'),e,(0,.72,.66),(.12,0,0),.85); return e
def s04():
    s=bay_room({**MORN,'sun':(-.45,.62,.42),'sunp':2.3,'fogd':60,'ao':.35,'amb_up':'#b3b4c0','amb_dn':'#8d776a','fog':'#ffe3bb'}); box((200,.1,60),mat('#bfe0ee',.95),None,(0,-60,10))
    e=empty('him',None,(.05,-.3,1.12)); b,h=bust(e); 
    ANIM.append((h,lambda t:setattr(h,'rotation_euler',(-.02+.02*math.sin(t*1.2),0,.42-.44*ease((t-.35)/.9))))); ANIM.append((b,lambda t:setattr(b,'location',(0,0,.006*math.sin(t*2)))))
    return lambda t:aim(s.camera,V((-.42+.12*t,2.45-.2*t,1.5)),(0,-.3,1.31),44,.01)
def s05():
    s=reset({**DUSK,'sun':(.25,.85,.24),'fogd':700,'ao':.3,'sky_hor':'#ffd09a','fog':'#f6bd90','sky_top':'#6a7fb6'}); sun_disc(34,900,.17,.12); water(('#8f7f9a','#a38b9c','#7d7694'),1700,(0,820,-9),1.1,80,14); rd=random.Random(3)
    sk=empty('skyline')
    for i in range(46): w=rd.uniform(9,20); h=rd.uniform(10,34)+26*math.exp(-((i-29)/6)**2)*rd.random(); box((w,14,h),mat(('#8a6f88','#7c6580','#977a8c')[i%3]),sk,(-330+i*14.5+rd.uniform(-3,3),640+rd.uniform(-20,20),h/2-9))
    ANIM.append((sk,lambda t:setattr(sk,'location',(-5*t,-14*t,0)))); D,R=mat('#a7825c'),mat('#e9e2d2')
    box((12,5,.12),D,None,(0,-.6,-.06)); quads([((0,y,.012),(6,0,0),(0,.012,0)) for y in (-2,-1.6,-1.2,-.8,-.4,0,.4,.8,1.2)],mat('#7c5c40'))
    for z,q in ((1.12,.045),(.75,.025),(.4,.025)): tube((-6,1.6,z),(6,1.6,z),q,q,R if z<1 else mat('#8a5a34'),None,5)
    for x in range(-5,6): tube((x*1.1,1.6,0),(x*1.1,1.6,1.12),.035,.035,R,None,5)
    f=fig('#4b4652','#3d3844',SK[0],'#3b2a1c','fedora','#4a4038',loc=(-.62,1.05,0),rot=-.06); pose(f,armL=.5,armR=.25,foreL=1.2,foreR=.5)
    m=person('#6a4f5e','#6a4f5e',SK[2],'#5a3a22',1.64,'#6a4f5e',loc=(.62,1.05,0),rot=.08); ico(.165,mat('#c9a86a'),m,(0,-.02,1.70),2,scale=(1,1.02,1.02)); arm(m,(-.22,0,1.38),(-.33,.06,1.14),(-.4,.12,.95),mat('#6a4f5e'),mat(SK[2])); arm(m,(.22,0,1.38),(.27,.2,1.16),(.2,.45,1.16),mat('#6a4f5e'),mat(SK[2]))
    k=fig('#5a7a94','#4a4a52',SK[0],'#6b4426',None,loc=(-.02,1.12,.0),rot=0,h=1.12); pose(k,armL=1.0,armR=1.1,foreL=1.5,foreR=.4); ANIM.append((k['head'],lambda t:setattr(k['head'],'rotation_euler',(.12,0,.5-.8*ease((t-1.1)/1.0)))))
    ANIM.append((k['armR'],lambda t:setattr(k['armR'],'rotation_euler',(1.1+.65*ease((t-1.9)/.5),0,0)))); 
    for i in range(4):
        g=empty('gull'); W=mat('#fff5e6'); a=obj('w',[(0,.2,0),(0,-.2,0),(.9,-.1,.25)],[(0,1,2)],W,None,g); b=obj('w',[(0,.2,0),(0,-.2,0),(-.9,-.1,.25)],[(0,1,2)],W,None,g)
        ANIM.append((g,lambda t,g=g,i=i:setattr(g,'location',(-7+i*4+1.5*t,16+i*5,4.4+i*1.1+.4*math.sin(t*1.5+i))))); ANIM.append((a,lambda t,a=a,i=i:setattr(a,'rotation_euler',(0,.5*math.sin(t*9+i),0)))); ANIM.append((b,lambda t,b=b,i=i:setattr(b,'rotation_euler',(0,-.5*math.sin(t*9+i),0))))
    return lambda t:aim(s.camera,V((.5-.12*t,-4.3+.3*t,1.55)),V((0,1.2,1.12+.02*t)),38,.012*math.sin(t*1.4))
def s06():
    s=reset({**MORN,'sun':(-.5,-.6,.42),'fogd':240,'ao':.35,'sky_top':'#6f9fd0','sky_hor':'#ffe0b0'}); grass(500,('#a59a62','#b0a56c','#9b8f58'),30,.1); rd=random.Random(1)
    for i in range(5): hut=empty('tent',None,(-9+i*4.6,17,0)); loft([[(-1.8,-2.4,0),(1.8,-2.4,0),(1.8,-2.4,1.3),(0,-2.4,2.9),(-1.8,-2.4,1.3)],[(-1.8,2.4,0),(1.8,2.4,0),(1.8,2.4,1.3),(0,2.4,2.9),(-1.8,2.4,1.3)]],mat(('#d8c79c','#cdbb8e')[i%2]),None,hut); obj('door',[(-.5,-2.43,0),(.5,-2.43,0),(0,-2.43,2.0)],[(0,1,2)],mat('#6d5e44'),None,hut)
    F=[]
    for i,x in enumerate((-1.05,0,1.05)):
        J=fig('#8f7f4e','#8a7a4c',SK[(i*2)%4 if i!=1 else 0],'#4a321f','campaign',loc=(x,.25*abs(i-1)*0,0),rot=pi+.0); F.append(J); pose(J,armL=.03,foreL=.08); J['armL'].rotation_euler=(0,.06,0)
        for sx in (1,-1): tube((sx*.108,0,.5),(sx*.108,0,.1),.082,.07,mat('#c3b183'),J['root'],6)
        def sal(t,J=J,i=i):
            salute(J,ease((t-.75)/.3)); J['body'].location=(0,0,.95+.004*math.sin(t*2+i))
        ANIM.append((J['armR'],sal)); ANIM.append((J['foreR'],lambda t:None)); ANIM.append((J['body'],lambda t:None))
    tube((2.0,3,0),(2.0,3,7),.05,.035,mat('#e8e4da'),None,6); flag_us(None,(2.0,3,3.0),1.9,1.05,rot=pi); 
    return lambda t:aim(s.camera,V((-1.3+.28*t,-5.3+.35*t,1.05)),V((.1,0,1.38)),37,.0)
def s07():
    s=reset({**MORN,'fogd':1500,'sun':(.35,-.6,.55)}); terrain(1500,50,170,260,('#5f8a4c','#6d9855','#557d46'),(0,900,-60),6); grass(700,('#7d9a52','#89a65a','#93ad62'),30,.5)
    for i,(x,y) in enumerate(((-13,26),(14,30),(-20,44),(22,50))): palm((x,y,0),11,i)
    rd=random.Random(2)
    for i,(x,y,z) in enumerate(((0,0,0),(-15,17,4),(15,19,3),(-30,36,8),(31,38,8),(1,44,12))):
        p=val(); p.rotation_euler=(-.10,0,pi); ANIM.append((p,lambda t,p=p,x=x,y=y,z=z,i=i:(setattr(p,'location',V((x*.8,122-51*t+y,31-7.4*t+z))+shake(t+i,.4,1.5)),setattr(p,'rotation_euler',(-.14,.07*math.sin(t*1.5+i),pi)))))
    return lambda t:aim(s.camera,V((-1.5,-6,2.0))+shake(t,.05+.10*t,9),V((0,60,19+3*t)),30,.03)
def blast(loc,t0,size=.45,face=(0,-1),speed=1.3): return pixel_fx('explosions/big-explosion',loc,size,t0=t0,face=face,speed=speed,cell=12,heat=170)
def chunks(loc,t0,seed,n=14,sp=12,sz=.6,cols=('#d8cfb9','#c6bca4','#7d8a86')):
    rd=random.Random(seed)
    for i in range(n):
        o=box((sz*rd.uniform(.5,1.6),sz*rd.uniform(.4,1),sz*rd.uniform(.15,.5)),mat(rd.choice(cols)),None); a=rd.uniform(0,2*pi); d=V((math.cos(a)*rd.uniform(.3,1),math.sin(a)*rd.uniform(.3,1),rd.uniform(.6,1.5)))*sp; w=rd.uniform(3,9)
        ANIM.append((o,lambda t,o=o,d=d,w=w:(setattr(o,'location',V(loc)+d*max(0,t-t0)+V((0,0,-9.8))*max(0,t-t0)**2*.9),setattr(o,'rotation_euler',(w*t,w*.6*t,0)),setattr(o,'scale',(1,1,1) if t>t0 else (.0001,)*3))))
def s08():
    s=reset({**MORN,'fogd':480}); grass(700,('#a39d86','#aca690','#9a947e'),30,.05); 
    for i in range(3): hangar((-6+i*7,30+i*46,0),.12)
    blast((1,8,1),.30,1.7,(-.1,-1),1.2); blast((13,56,12),.75,1.6,(-.1,-1),1.2); chunks((2,14,12),.30,3,16,15,1.2); column((16,72,10),60,8,16,4)
    z=val(); ANIM.append((z,lambda t:(setattr(z,'location',V((-13+13*t,-22+46*t,18+9*t))),setattr(z,'rotation_euler',(.18,.5-.2*t,-.25)))))
    return lambda t:aim(s.camera,V((-12,-52,2.6))+shake(t,.9*math.exp(-(t-.3)*2.6) if t>.3 else .05,13),V((0,14,14)),33,.03)
def s09():
    s=reset({**MORN,'fogd':420}); grass(500); barracks(34,11,3,None,(6,14,0),-.22); barracks(34,11,3,None,(8,40,0),-.22)
    for i,(x,y) in enumerate(((-9,1),(19,-3),(-15,20))): palm((x,y,0),9.5+i,i)
    blast((-1,9.6,8.2),.42,.72,(-.2,-1),1.25); chunks((-1,8.6,9),.42,5,18,10,.9); column((13,40,10),46,5,14,6)
    z=zero(top='#b4b6a4',bot='#c2c4b4'); ANIM.append((z,lambda t:(setattr(z,'location',V((22-26*t,-8+34*t,19+5*t))),setattr(z,'rotation_euler',(.12,-.75,.62)))))
    return lambda t:aim(s.camera,V((-11+.6*t,-17,2.0))+shake(t,.7*math.exp(-(t-.42)*2.6) if t>.42 else .04,13),V((1.5,12,8.2)),30,-.03)
def mess(look):
    s=reset(look); W,F,G=mat('#dfd6c0'),mat('#9a6a4c'),mat('#4f8a86'); T_=mat('#c9b48c'); box((26,34,.1),F,None,(0,10,-.05)); box((26,.3,6),W,None,(0,27,3))
    for y in range(-2,28,5):
        for x in (-11.8,11.8): box((.5,1.6,6),W,None,(x,y,3))
    for x in (-11.8,11.8): box((.4,34,1.3),W,None,(x,10,.65)); box((.4,34,1.1),W,None,(x,10,5.4))
    for x in (-4.6,4.6):
        for y in (4,12,20): box((.5,.5,6),mat('#e9e2cf'),None,(x,y,3))
    for y in (1.6,5.2,8.8,12.4,16):
        for x in (-2.3,2.3,-7.6,7.6):
            box((3.6,1.0,.07),T_,None,(x,y,.78)); 
            for q in (-1.5,1.5): box((.1,.8,.75),mat('#6d5a42'),None,(x+q,y,.38))
            for s_ in (-1,1): box((3.4,.32,.06),T_,None,(x,y+s_*.85,.46)); box((3.0,.08,.42),mat('#6d5a42'),None,(x,y+s_*.85,.22))
    return s
def tray(x,y,seed,tip=0):
    e=empty('tray',None,(x,y,.83)); box((.42,.3,.02),mat('#b9c0c2'),e); tube((.12,.03,.01),(.12,.03,.11),.042,.046,mat('#f3ecdc'),e,7); disc(e,(-.06,0,.03),(0,0,1),.11,mat('#f3ecdc'),9); ico(.045,mat('#e0a23c'),e,(-.06,.01,.045),1,scale=(1,1,.5)); return e
def s10():   # mess hall roof from outside; the bomb lands on HIT1
    h=HIT1-T['s10'][0]; s=reset({**MORN,'fogd':420}); grass(500); W=mat('#e9e2cf'); box((26,24,7.5),W,None,(3,18,3.75)); box((28.4,26.4,.3),mat('#4f8a86'),None,(3,18,7.6)); quads([((3+x,5.95,4),(1.1,0,0),(0,0,2.3)) for x in (-10.5,-7.5,-4.5,-1.5,1.5,4.5,7.5,10.5)]+[((-10.05,18+y,4),(0,1.1,0),(0,0,2.3)) for y in (-9,-6,-3,0,3,6,9)],mat('#33474c'))
    loft([[(-11.3,4.7,7.75),(17.3,4.7,7.75),(17.3,31.3,7.75),(-11.3,31.3,7.75)],[(-2,17.9,12.6),(8,17.9,12.6),(8,18.1,12.6),(-2,18.1,12.6)]],mat('#a9604a')); barracks(30,10,3,None,(-30,30,0),.1); barracks(30,10,3,None,(33,32,0),-.1)
    b=empty('bomb'); D=mat('#3a3f42'); loft([ring(.9,.05,.05,0,6),ring(.5,.24,.24,0,6),ring(-.4,.24,.24,0,6),ring(-1.0,.1,.1,0,6)],D,None,b); [box((.5 if i else .04,.35,.04 if i else .5),D,b,(0,-1.0,0)) for i in (0,1)]
    a,c=V((-6,-14,38)),V((2,11,10)); b.rotation_mode='QUATERNION'; b.rotation_quaternion=(c-a).to_track_quat('Y','Z'); b.scale=(1.7,)*3; ANIM.append((b,lambda t:(setattr(b,'location',a.lerp(c,min(1,t/h)**1.25)),setattr(b,'scale',(1.7,)*3 if t<h else (.0001,)*3))))
    blast((2,10,8.6),h,1.0,(-.1,-1),1.25); chunks((2,11,11),h,8,30,13,1.1,('#a9604a','#d8cfb9','#8f4f3e')); puffs((2,8,8),h,30,12,3,seed=3,size=(.6,1.4))
    for i,(x,y) in enumerate(((-13,3),(20,1))): palm((x,y,0),9+i,i)
    return lambda t:aim(s.camera,V((-9+.5*t,-20,2.2))+shake(t,1.0*math.exp(-(t-h)*2.4) if t>h else .03,13),V((1.5,12,10.5)),29,.04)
def s10b():
    s=mess({**SMOKE,'sun':(-.18,.38,.9),'sunp':2.6,'sunc':'#ffd9a4','fogd':120,'fog':'#c99a7c','amb_up':'#7f7488','amb_dn':'#5d4648','ao':.4}); C=mat('#cfc5ae'); rd=random.Random(6)
    for sz,lc in (((9,34,.3),(-8.5,10,6)),((9,34,.3),(8.5,10,6)),((8,9,.3),(0,-2.4,6)),((8,14,.3),(0,20,6))): box(sz,C,None,lc)
    for i in range(16):
        a=2*pi*i/16; box((rd.uniform(.8,1.7),rd.uniform(.5,1),.25),C,None,(3.9*math.cos(a),7.6+5.6*math.sin(a),5.9-rd.uniform(0,.3)),(rd.uniform(-.4,.4),rd.uniform(-.4,.4),a))
    for i in range(34): x,y=rd.gauss(0,2.6),7.6+rd.gauss(0,3); box([rd.uniform(.2,.8) for _ in range(3)],rd.choice((C,mat('#a9604a'),mat('#b5aa93'))),None,(x,y,.12),(rd.random(),rd.random(),rd.random()*3))
    for i,(x,y) in enumerate(((-.42,1.12),(.98,1.45),(-1.25,1.4),(1.5,1.0),(-2.2,5.2),(2.0,5.1))): tray(x,y,i)
    m=empty('mug',None,(.30,1.05,.82)); W=mat('#f7f1e2'); tube((0,0,0),(0,0,.16),.06,.068,W,m,9); tube((.065,0,.05),(.11,0,.08),.012,.012,W,m,4); tube((.11,0,.08),(.065,0,.12),.012,.012,W,m,4); box((3.6,1,.07),mat('#c9b48c'),None,(1.0,1.2,.78))
    ANIM.append((m,lambda t:setattr(m,'rotation_euler',(.20*math.exp(-t*1.3)*math.sin(t*13),.24*math.exp(-t*1.3)*math.cos(t*13),t*1.2*math.exp(-t*.9)))))
    for i in range(46): o=ico(.022,mat('#ffe9c0',1),None,sub=1); a,b,c,q=rd.uniform(-2.5,3),rd.uniform(1.5,8),rd.uniform(0,5),rd.uniform(.15,.5); ANIM.append((o,lambda t,o=o,a=a,b=b,c=c,q=q:setattr(o,'location',(a+.2*math.sin(t+c*3),b,(c-q*t)%5+.4))))
    return lambda t:aim(s.camera,V((.05+.10*t,-1.5+.18*t,1.85)),V((.30,3.0,1.25)),34,.02)
def fall_building(look,t0):
    """three storeys of loose panels (Rapier). The bomb goes off low, the floors come down one on the other"""
    s=reset(look); rd=random.Random(8); B=[]; W=[mat(c) for c in ('#e9e2cf','#e2dac4','#efe8d6')]; WIN,EV,RF,FL=mat('#33474c'),mat('#4f8a86'),mat('#a9604a'),mat('#b5aa93'); w,h,g=2.1,1.62,.014
    def panel(x,y,z,ax,win,fl):
        o=box((w,.34,h) if ax else (.34,w,h),rd.choice(W),None,(x,y,z)); 
        if win:
            sg=-1 if ax else (-1 if x<0 else 1); quads([((0,sg*.18,0) if ax else (sg*.18,0,0),(.72,0,0) if ax else (0,.72,0),(0,0,.66))],WIN,o); quads([((0,sg*.2,-.72) if ax else (sg*.2,0,-.72),(.85,0,0) if ax else (0,.85,0),(0,0,.07))],mat('#cfc7b0'),o)
        B.append(rigid(o,((w/2,.17,h/2) if ax else (.17,w/2,h/2)),hold=9 if False else t0+.02+.05*fl+rd.uniform(0,.12),bounce=.05,friction=.9))
    n,m=6,3; X=(n*(w+g))/2; Y=(m*(w+g))/2; z=0
    for f in range(3):
        for r_ in range(2):
            zz=z+h/2
            for i in range(n):
                panel(-X+(i+.5)*(w+g),-Y-.19,zz,True,r_==1 or f==0 and i%2,f)
                if f==2 or i%2: panel(-X+(i+.5)*(w+g),Y+.19,zz,True,False,f)
            for j in range(m):
                panel(-X-.19-.17+.17,-Y+(j+.5)*(w+g),zz,False,r_==1,f); panel(X+.19,-Y+(j+.5)*(w+g),zz,False,r_==1,f)
            z+=h+g
        for i in range(3):
            o=box((2*X/3-.03,2*Y+.62,.26),FL,None,(-X+(i+.5)*2*X/3,0,z+.13)); B.append(rigid(o,(X/3-.015,Y+.31,.13),hold=t0+.05+.05*f+rd.uniform(0,.1),bounce=.03,density=1.3))
        z+=.26+g
    for i in range(6):
        for sg in (-1,1): o=box((2*X/6+.32,Y+1.0,.16),RF,None,(-X+(i+.5)*2*X/6*1.12-X*.12*.9,sg*(Y*.5+.42),z+.62),(sg*.27,0,0)); quads([((0,sg*(Y+1.0)/2+sg*.01,0),(X/6+.16,0,0),(0,0,.09))],EV,o); B.append(rigid(o,(X/6+.14,Y/2+.48,.08),hold=t0+.12+rd.uniform(0,.08),bounce=.05,density=.7))
    simulate(B,5,0,[dict(t=t0,pos=(1.2,-2.2,.9),radius=8.5,speed=17),dict(t=t0+.10,pos=(-3.2,1.2,1.2),radius=6,speed=15),dict(t=t0+.16,pos=(3.6,1.6,1.2),radius=6,speed=13),dict(t=t0+.42,pos=(-1,0,4.2),radius=4.2,speed=7)],gravity=-15); return s,z
def s11():
    h=HIT2-T['s11'][0]; s,z=fall_building({**SMOKE,'sun':(-.55,-.6,.5),'sunp':2.9,'sunc':'#ffd9a4','fogd':300,'sky_top':'#5c7cae','sky_hor':'#fbc692','fog':'#f0b88c','amb_up':'#a5aacb','ao':.8},h); grass(500,('#8b9458','#959e60','#7f884f'))
    blast((1.2,-4.6,.4),h,1.0,(-.1,-1),1.2); puffs((0,-1,.3),h+.45,80,13,2.2,seed=7,size=(.5,1.35),life=(2.2,3.6)); column((-16,24,2),44,6,16,5); barracks(26,10,3,None,(22,28,0),-.2)
    for i,(x,y) in enumerate(((-10.5,4),(11.5,3))): palm((x,y,0),10+i,i)
    return lambda t:aim(s.camera,V((-7.5+.45*t,-25.5+.8*t,1.9))+shake(t,(.95*math.exp(-(t-h)*1.5)) if t>h else .035,13),V((0,0,6.3-1.5*ease((t-h)/1.2))),30,-.03)
def s11b():
    s=hook({**SMOKE,'fogd':75,'fog':'#dcb592','sky_hor':'#e6b48c','ao':.6}); puffs((0,0,.2),-1.0,95,14,3.4,seed=9,size=(.6,1.5),life=(3.0,5.5)); rd=random.Random(4)
    for i in range(22): o=box((.16,.11,.01),mat('#f3ead6'),None); a,b,c=rd.uniform(-5,5),rd.uniform(-5,2),rd.uniform(1,8); ANIM.append((o,lambda t,o=o,a=a,b=b,c=c:(setattr(o,'location',(a+.6*math.sin(t*1.6+c),b,c-.8*t)),setattr(o,'rotation_euler',(t*2+c,t*1.5,c)))))
    return lambda t:aim(s.camera,V((1.5,-19.5+.5*t,4.6-.25*t)),V((0,0,3.2)),31,-.02)
# ---- under the rubble: camera on the floor looking up (screen up = +Y, screen right = -X)
def under(t_open,seed=3,sky='#f4c48a',motes=30):
    """t_open(k) -> second at which piece k is lifted, or None. Piece 0 lies over the first crack. Pieces are broken concrete."""
    s=reset(dict(sun=(.25,.3,.9),sunc='#ffe2b4',sunp=2.6,amb_up='#8a7470',amb_dn='#4d3e3f',fog='#1d1719',fogd=0,sky_top=sky,sky_hor=sky,sky_bot='#1d1719',ao=.35)); rd=random.Random(seed); C=[mat(c) for c in ('#a89c88','#8d8374','#b8ab95','#7d7365')]; H=2.6; I=[]
    for j in range(-5,7):
        for i in range(-4,5): I.append((i*.66+rd.uniform(-.06,.06)+(.33 if j%2 else 0),j*.60+rd.uniform(-.06,.06)+.25))
    I.sort(key=lambda p:p[0]**2+((p[1]-.62)*.8)**2)
    for k,(x,y) in enumerate(I):
        z=H+rd.uniform(-.10,.14); w,d,h=rd.uniform(.62,.86),rd.uniform(.56,.78),rd.uniform(.16,.42); vs=[(sx*w/2*rd.uniform(.72,1.08),sy*d/2*rd.uniform(.72,1.08),sz*h/2) for sz in (-1,1) for sx,sy in ((-1,-1),(0,-1.12),(1,-1),(1.05,.1),(1,1),(-.1,1.1),(-1,1))]
        o=obj('slab',vs,[tuple(range(7)),tuple(range(7,14))]+[(i,(i+1)%7,7+(i+1)%7,7+i) for i in range(7)],rd.choice(C)); o.location=(x,y,z); r=(rd.uniform(-.28,.28),rd.uniform(-.28,.28),rd.uniform(-.35,.35)); o.rotation_euler=r; t1=t_open(k)
        if k==0: o.location=(x+.10,y+.07,z)
        if t1 is None: continue
        q=rd.uniform(-1,1); D=V((1 if x>-.0 else -1,rd.uniform(-.2,.5),0)); p0=V(o.location)
        def fn(t,o=o,t1=t1,D=D,p0=p0,r=r,q=q):
            u=(t-t1)/.55; k1=ease(u*1.5); k2=ease((u-.25)/.9); o.location=p0+V((0,0,.45*k1+1.0*k2))+D*2.8*k2+(V((math.sin(t*37),math.cos(t*31),0))*.012 if -.3<u<.1 else V()); o.rotation_euler=(r[0]+q*k2*1.5,r[1]+D.x*k2*1.4,r[2])
        ANIM.append((o,fn))
        for _ in range(7):
            g=ico(.012+.016*rd.random(),mat('#8d8374'),None,sub=1); gx,gy,gd=x+rd.uniform(-.3,.3),y+rd.uniform(-.3,.3),rd.uniform(0,.4)
            ANIM.append((g,lambda t,g=g,gx=gx,gy=gy,gd=gd,t1=t1:(setattr(g,'location',(gx,gy,H-.3-4.9*max(0,t-t1-gd)**2)),setattr(g,'scale',(1,)*3 if 0<t-t1-gd<.52 else (.0001,)*3))))
    M=mat('#6f6256')   # the beam and slab that kept this pocket open
    for sz,lc,r in (((.5,9,.5),(-1.5,0,1.7),(0,.5,.12)),((.45,9,.5),(1.55,0,1.6),(0,-.45,-.1)),((4,.55,.4),(0,-1.75,1.6),(-.3,0,-.06))): box(sz,M,None,lc,r)
    for i in range(3): tube((-1.3+i*.35,2.3-i*.3,2.15),(1.2-i*.2,1.75+i*.3,2.3),.016,.016,mat('#3a2f30'),None,5)
    for i in range(motes):
        o=ico(.0025+.0035*rd.random(),mat('#ffe4b8',.9,1,False),None,sub=1); a,b,c=rd.gauss(0,.22),.35+rd.gauss(0,.3),rd.uniform(0,1.1); ANIM.append((o,lambda t,o=o,a=a,b=b,c=c:setattr(o,'location',(a+.05*math.sin(t*.8+c*9),b+.05*math.cos(t*.7+c*5),1.0+(c-.10*t)%1.1))))
    return s
def updown(cam,loc,tgt,lens,roll=0):   # looking up: keep +Y as screen up
    d=(V(tgt)-V(loc)).normalized(); z=-d; y=(V((0,1,0))-z*V((0,1,0)).dot(z)).normalized(); x=y.cross(z); cam.location=loc; cam.rotation_mode='QUATERNION'; cam.rotation_quaternion=Matrix((x,y,z)).transposed().to_quaternion()@Euler((0,0,roll)).to_quaternion(); cam.data.lens=lens
def s12():
    s=under(lambda k:None,sky='#ffcf86'); return lambda t:updown(s.camera,V((.02*t,-.15,-.05))+shake(t,.02,1.2),(0,.38,2.6),30,.05+.02*t)
OPEN=[.55,1.05,1.5,1.85,2.15,2.4,2.6]
def reach_arm(m,skin,L=.95):
    """a forearm and open hand along +Z, hand at the origin"""
    e=empty('hand'); S=mat(skin); tube((0,0,-L),(0,0,-.30),.082,.062,mat(m),e,7); tube((0,0,-.31),(0,0,-.07),.046,.04,S,e,7); box((.10,.042,.12),S,e,(0,0,-.02))
    for i in range(4): box((.021,.025,.11),S,e,(-.038+i*.0255,.006,.085),(-.3,0,(i-1.5)*-.05))
    box((.026,.03,.09),S,e,(.072,.01,.0),(0,.6,0)); return e
def leaner(x,y,z,hat,shirt,skin,hair,arms=(1,-1)):
    """a friend leaning over the hole, seen from below: face toward the lens, upright on screen"""
    e=empty('friend',None,(x,y,z),(-pi/2+.10,0,0)); b,h=bust(e,shirt=shirt,tie=None,hair=hair,hat=hat,chev=0,skin=skin,arms=arms); return e,h
def s16():
    s=under(lambda k:OPEN[k] if k<7 else None)
    for k,(x,y,sg,t1) in enumerate(((.50,.75,1,.20),(-.55,.55,-1,.72),(.62,.35,1,1.15),(-.62,.95,-1,1.5),(.6,1.0,1,1.85))):   # hands take hold of an edge and pull, against the light
        h=reach_arm(('#e6dcc6',KH[0])[k%2],SK[k%4],1.4)
        def fn(t,h=h,x=x,y=y,sg=sg,t1=t1):
            a=ease((t-t1)/.22); b=ease((t-t1-.42)/.4); h.location=(x-sg*.34*a+sg*1.7*b,y,2.42+.55*b); h.rotation_euler=(0,-sg*(1.75-.2*a),0); h.scale=(1.45,)*3 if t>t1-.05 and b<1 else (.0001,)*3
        ANIM.append((h,fn))
    return lambda t:updown(s.camera,V((.02*t,-.15,-.05+.06*t))+shake(t,.02,1.2),(0,.40,2.6),30,.05)
def s17():
    s=under(lambda k:-2 if k<12 else None); e,h=leaner(0,0,3.75,'dish','#b39a66',SK[1],'#3b2a1c',arms=(1,)); e2,h2=leaner(.62,.42,4.5,None,'#e6dcc6',SK[2],'#6b4426')
    y0=lambda t:.42*ease((t+.1)/.7); lift=lambda t:ease((t-2.1)/1.1)
    ANIM.append((e,lambda t:setattr(e,'location',V((.10,-.25+y0(t),3.35-.25*ease((t+.1)/.7)+.2*lift(t)))))); ANIM.append((e2,lambda t:setattr(e2,'location',V((1.05,.1,4.6)).lerp(V((.72,.55,4.4)),ease((t-.3)/.8)))))
    d=reach_arm(KH[0],SK[1],1.2); u=reach_arm('#b7a684',SK[0],.8); d.rotation_mode=u.rotation_mode='QUATERNION'
    def dn(t): k=ease((t-.45)/.9); hnd=V((-.42,.40,2.9)).lerp(V((-.30,.33,2.0)),k)+V((.03,.05,.5))*lift(t)+shake(t,.010,2); sh=V((-.25,-.25+y0(t)+.07,3.18+.2*lift(t))); d.location=hnd; d.rotation_quaternion=(hnd-sh).to_track_quat('Z','Y')
    def up(t): k=ease((t-.8)/.85); hnd=V((-.55,-.45,1.0)).lerp(V((-.295,.29,1.90)),k)+V((.03,.05,.5))*lift(t)+shake(t+4,.02*(1-k)+.005,3); el=V((-.62,-.62,.95))+V((0,.1,.3))*lift(t); u.location=hnd; u.rotation_quaternion=(hnd-el).to_track_quat('Z','Y')
    ANIM.append((d,dn)); ANIM.append((u,up))
    return lambda t:updown(s.camera,V((0,-.18,-.05+.50*lift(t)))+shake(t,.012,1.2),(-.0,.46,2.6),32,.03)
def s13():
    s=reset({**SMOKE,'fogd':620}); grass(900,('#8b8a56','#97955e','#7f7e4e'),40,.4)
    for x,y,r in ((-30,70,.1),(24,86,-.15),(0,130,0)): barracks(34,11,3,None,(x,y,0),r)
    column((-20,74,9),80,9,20,2); column((26,92,9),90,11,20,5); column((4,150,5),110,14,16,7)
    for i,(x,y) in enumerate(((-9,34),(12,30),(20,44))): palm((x,y,0),10+i,i)
    for w,(t0,sg,off) in enumerate(((-.15,1,0),(1.35,-1,6))):   # two passes, as the words say
        for i,(a,b,c) in enumerate(((0,0,0),(-13,9,4),(12,11,5))):
            p=val() if w==0 else zero(top='#b4b6a4',bot='#c2c4b4'); ANIM.append((p,lambda t,p=p,a=a,b=b,c=c,t0=t0,sg=sg,off=off,i=i:(setattr(p,'location',V((sg*(-34+44*(t-t0))+a*.6-b*sg,27+off+a*.5,18+c+2*math.sin(t+i)-1.5*(t-t0)))),setattr(p,'rotation_euler',(0,.16,-sg*pi/2)),setattr(p,'scale',(1,)*3 if t>t0 else (.0001,)*3))))
    return lambda t:aim(s.camera,V((0,-13,1.9))+shake(t,.07,6),V((-6+12*ease(t/2.75),44,18.5)),29,.02)
def s14():
    s=hook({**SMOKE,'fogd':200,'ao':.6}); J=[]
    return lambda t:aim(s.camera,V((1.5-.4*t,-11+1.6*t,19-1.6*t)),V((0,.6,.6)),30,-.10+.05*t)
def digger(loc,rot,seed,hat=None,shirt=None,block=True,ph=0,rate=1.25):
    J=fig(shirt or KH[0],KH[1],SK[seed%4],('#3b2a1c','#6b4426','#1f1712')[seed%3],hat,loc=loc,rot=rot); b=box((.42,.3,.24),mat('#c6bca4'),None) if block else None
    def fn(t):
        k=.5-.5*math.cos(2*pi*(t/rate+ph)); f=ease(k); pose(J,body=(-1.02+.72*f,0,.35*f),armL=.95+.15*f,armR=.95+.15*f,foreL=.45+.5*f,foreR=.45+.5*f,legL=.45-.2*f,legR=-.1+.05*f,shinL=-.75+.45*f,shinR=-.55+.35*f,head=.35)
        J['root'].location=V(loc)+V((0,0,-.13+.09*f))
        if b: bpy.context.view_layer.update(); p=(J['foreL'].matrix_world@V((0,0,-.33))+J['foreR'].matrix_world@V((0,0,-.33)))/2; b.location=p; b.rotation_euler=(0,0,rot+.35*f)
    ANIM.append((J['body'],fn)); [ANIM.append((J[n],lambda t:None)) for n in ('armL','armR','foreL','foreR','legL','legR','shinL','shinR','root')]; return J
def s15():
    s=reset({**SMOKE,'sun':(.45,.7,.35),'sunp':3.0,'fogd':120,'ao':.4,'sky_hor':'#ffbd86'}); grass(500,('#8f8a5a','#9a9462','#857e54')); rubble(11,70,5.5,2.1).location=(0,7.5,0); broken_block(15,24,-.15); column((-9,26,2),36,6,22,3)
    for i,(x,y,sp,h) in enumerate(((-.95,-3.4,3.2,None),(.75,-4.4,3.35,'dish'),(-2.4,-5.6,3.3,'dish'),(2.2,-6.6,3.5,None),(.0,-7.6,3.6,None))):
        J=fig('#e6dcc6' if i in (0,3) else KH[0],KH[1],SK[i%4],'#3b2a1c',h); run_cycle(J,2.9,i*1.9); ANIM.append((J['root'],lambda t,J=J,x=x,y=y,sp=sp:setattr(J['root'],'location',(x,y+sp*t,0))))
    digger((-1.3,4.2,.35),0,2,'dish',ph=.2); digger((1.9,4.0,.3),.3,1,None,'#e6dcc6',ph=.65)
    return lambda t:aim(s.camera,V((1.1-.15*t,-9.6+2.3*t,1.15))+shake(t,.09,7),V((0,4,1.75)),32,.02)
def s18():
    s=reset({**DUSK,'fogd':520}); sun_disc(120,2400,.15,-.12); grass(900,('#8a6f6a','#957a72','#7d6462'),36,.4)
    for x,y,r in ((-40,90,.1),(32,110,-.15)): barracks(36,11,3,None,(x,y,0),r)
    column((-34,96,9),95,9,18,2,('#5b4756','#6b5361','#7a5f68'),fire=False); column((36,120,9),110,12,18,5,('#5b4756','#6b5361','#7a5f68'),fire=False)
    tube((-1.6,0,0),(-1.6,0,15.6),.1,.06,mat('#e9dfcf'),None,6); ico(.14,mat('#e0b048'),None,(-1.6,0,15.7),1); flag_us(None,(-1.52,0,12.4),4.6,2.6,tatter=.75,seed=5)
    return lambda t:aim(s.camera,V((-3.6+.35*t,-15.5+.5*t,6.2+.75*t)),V((.2,0,12.0)),34,.0)
def s18b():
    s=reset({**DUSK,'sun':(-.55,.62,.30),'fogd':260,'ao':.4}); sun_disc(42,600,.16,-.35); grass(500,('#8a6f6a','#957a72','#7d6462'),30,.12); barracks(36,11,3,None,(-22,52,0),.15); column((-20,58,9),60,7,16,2,('#5b4756','#6b5361','#7a5f68'),fire=False)
    a=empty('ambulance',None,(3.1,4.6,0),(0,0,.0)); O=mat('#6b6a3d'); box((2.1,3.4,1.75),O,a,(0,.4,1.55)); box((1.9,1.5,1.0),O,a,(0,2.6,1.1)); quads([((0,-1.32,1.5),(.82,0,0),(0,0,.72))],mat('#241f22'),a)
    for x in (-1,1): 
        box((.75,.05,1.45),O,a,(x*1.28,-1.61,1.5),(0,0,-x*.9)); 
        for y in (-.6,2.5): tube((x*.95,y,.42),(x*1.15,y,.42),.42,.42,mat('#241f22'),a,10)
        for z,y,sz in ((1.7,.4,(.03,.95,.95)),): box(sz,mat('#f3ead6'),a,(x*1.06,y,z)); box((.05,.7,.2),mat('#c0302c'),a,(x*1.07,y,z)); box((.05,.2,.7),mat('#c0302c'),a,(x*1.07,y,z))
    G=empty('party'); path=lambda t:V((-1.9+1.05*t,.2+.42*t,0)); d=V((1.05,.42,0)); yaw=math.atan2(-d.x,d.y)
    ANIM.append((G,lambda t:(setattr(G,'location',path(t)),setattr(G,'rotation_euler',(0,0,yaw)))))
    for y,i in ((1.35,0),(-1.35,1)):
        J=fig(KH[0],KH[1],SK[i],'#3b2a1c','dish',parent=G,loc=(0,y,0)); pose(J,armL=.12,armR=.12,foreL=.12,foreR=.12)
        def w(t,J=J,i=i):
            q=math.sin(t*5.2+i*1.3); pose(J,legL=.38*q,legR=-.38*q,shinL=-.15-.4*max(0,-math.cos(t*5.2+i*1.3)),shinR=-.15-.4*max(0,math.cos(t*5.2+i*1.3)))
        ANIM.append((J['legL'],w)); [ANIM.append((J[n],lambda t:None)) for n in ('legR','shinL','shinR')]
    st=empty('stretcher',G,(0,0,.82))
    for x in (-.29,.29): tube((x,-1.5,0),(x,1.5,0),.025,.025,mat('#8a6a44'),st,5)
    box((.56,1.95,.04),mat('#b7a684'),st); loft([[(-.24,-.95,.03),(.24,-.95,.03),(.2,-.95,.24),(-.2,-.95,.24)],[(-.25,-.1,.03),(.25,-.1,.03),(.2,-.1,.2),(-.2,-.1,.2)],[(-.27,.45,.03),(.27,.45,.03),(.2,.45,.27),(-.2,.45,.27)]],mat('#6f7046'),None,st); ico(.13,mat(SK[0]),st,(0,.72,.17),2,scale=(.9,1.1,1)); ico(.137,mat('#4a321f'),st,(0,.77,.17),2,scale=(.95,1,1)); tube((.24,.42,.2),(.13,.1,.28),.05,.045,mat(KH[0]),st,6); ico(.05,mat(SK[0]),st,(.08,.04,.29),1)
    return lambda t:aim(s.camera,V((-1.9+.55*t,-8.8+.2*t,1.5)),V((-1.1+.72*t,1.0,1.75)),36,.0)
def s19():
    s=reset(dict(sun=(-.5,.7,.6),sunc='#ffe3b8',sunp=2.4,amb_up='#c0bccb',amb_dn='#9a8a86',fog='#ffe9cc',fogd=90,sky_top='#a9d2ee',sky_hor='#e8f0ea',sky_bot='#e8f0ea',ao=.35)); W=mat('#d6e0d4'); box((16,9,.1),mat('#b9a58c'),None,(0,-.5,-.05)); 
    for sz,lc in (((16,.25,1.0),(0,3.2,.5)),((16,.25,3.0),(0,3.2,4.6))): box(sz,W,None,lc)
    for i in range(-3,4): box((1.1,.25,3.4),W,None,(i*2.5+1.25,3.2,1.7))
    F=mat('#f6f1e4')
    for i in range(-3,4):
        x=i*2.5
        for lc,sz in (((x-.7,3.1,2.05),(.08,.12,2.15)),((x+.7,3.1,2.05),(.08,.12,2.15)),((x,3.1,1.02),(1.6,.25,.08)),((x,3.1,3.08),(1.5,.1,.08)),((x,3.12,2.05),(.05,.05,2.1)),((x,3.12,2.05),(1.4,.05,.05))): box(sz,F,None,lc)
    for i in range(-3,4): bed((i*2.5+(1.25),1.95,0),0,'#8fa7b4',frame='#e6e2d6')
    e=empty('pt',None,(-1.25+.0,1.95,0)); loft([[(-.3,-.85,.6),(.3,-.85,.6),(.22,-.85,.78),(-.22,-.85,.78)],[(-.3,.3,.6),(.3,.3,.6),(.2,.3,.86),(-.2,.3,.86)]],mat('#8fa7b4'),None,e); ico(.13,mat(SK[0]),e,(0,.66,.86),2,scale=(.92,1.05,1)); ico(.137,mat('#4a321f'),e,(0,.72,.88),2,scale=(.96,1,1))
    # wall calendar: eight leaves come off
    c=empty('cal',None,(-1.25,2.95,2.15)); box((.8,.05,.24),mat('#8c3a34'),c,(0,0,.60)); box((.8,.03,1.0),mat('#fbf5e6'),c,(0,.02,0)); G=mat('#8f8878')
    for k in range(8):
        p=empty('leaf',c,(0,-.02-.004*(8-k),.5)); box((.78,.004,.98),mat('#fbf5e6' if k%2 else '#f4ecd8'),p,(0,0,-.49)); quads([((-.29+.097*i,-.004,-.28-.14*j),(.032,0,0),(0,0,.035)) for i in range(7) for j in range(5) if (i+j*7)<30],G,p); box((.5,.006,.09),mat(('#b0483e','#3e6a8c')[k%2]),p,(0,-.002,-.12)); t1=.12+k*.23
        ANIM.append((p,lambda t,p=p,t1=t1,k=k:(setattr(p,'location',V((0,-.02-.004*(8-k),.5))+V((1.6*(1 if k%2 else -1)*max(0,t-t1),-1.1*max(0,t-t1),.55*max(0,t-t1)-2.4*max(0,t-t1)**2))),setattr(p,'rotation_euler',(-1.6*ease((t-t1)/.3),0,1.2*(1 if k%2 else -1)*max(0,t-t1))))))
    so=bpy.data.objects['sun']; ANIM.append((so,lambda t:setattr(so,'rotation_quaternion',V((-1.1+2.2*((t*1.35+.2)%1),.85,.75)).to_track_quat('Z','Y'))))
    return lambda t:aim(s.camera,V((-2.3+.42*t,-3.6+.12*t,1.95)),V((-1.2+.04*t,2.4,1.62)),32,.01)
def star5(par,loc,r,m):
    st=[((r if i%2==0 else r*.42)*math.sin(pi*i/5),(r if i%2==0 else r*.42)*math.cos(pi*i/5)) for i in range(10)]; return obj('star',[loc]+[(loc[0]+a,loc[1],loc[2]+b) for a,b in st],[(0,i+1,(i+1)%10+1) for i in range(10)],m,None,par)
def purple_heart(par):
    G,P,W,G2=mat('#e2b04a'),mat('#5a2a86'),mat('#efe6f4'),mat('#f6d27a'); n=28
    def hp(k): return [(k*.92*16*math.sin(a)**3/17,k*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))/16) for a in [2*pi*i/n for i in range(n)]]
    loft([[(x,.10,z) for x,z in hp(1.0)],[(x,-.06,z) for x,z in hp(1.0)],[(x,-.11,z) for x,z in hp(.93)]],G,None,par); loft([[(x,-.10,z) for x,z in hp(.84)],[(x,-.135,z) for x,z in hp(.80)]],P,None,par)
    pr=[(-.22,-.52),(.20,-.52),(.24,-.36),(.10,-.26),(.09,-.17),(.18,-.14),(.20,-.06),(.18,-.02),(.21,.02),(.19,.06),(.27,.12),(.19,.21),(.19,.31),(.12,.42),(-.04,.47),(-.18,.40),(-.25,.26),(-.24,.10),(-.30,-.02),(-.33,-.16),(-.24,-.22),(-.16,-.28)]   # generic colonial profile
    pr=[(-x*.86,z*.86+.02) for x,z in pr]; loft([[(x,-.12,z) for x,z in pr],[(x*.97,-.19,z*.97) for x,z in pr]],G2,None,par)
    loft([[(-.20,.03,.82),(.20,.03,.82),(.20,-.05,.82),(-.20,-.05,.82)],[(-.27,.03,1.12),(.27,.03,1.12),(.27,-.05,1.12),(-.27,-.05,1.12)]],G,None,par)
    loft([[(-.17,-.10,.98),(.17,-.10,.98),(.17,-.10,.80),(0,-.10,.62),(-.17,-.10,.80)],[(-.16,-.15,.97),(.16,-.15,.97),(.16,-.15,.80),(0,-.15,.64),(-.16,-.15,.80)]],mat('#f4efe6'),None,par)
    for z in (.80,.87): box((.30,.02,.028),mat('#b02a30'),par,(0,-.155,z))
    for x in (-.09,0,.09): star5(par,(x,-.157,.935),.03,mat('#b02a30'))
    for sx in (1,-1):
        for a in (0,1): obj('leaf',[(sx*.19,-.1,.84+a*.07),(sx*.29,-.13,.90+a*.09),(sx*.40,-.1,.84+a*.13),(sx*.29,-.09,.80+a*.07)],[(0,1,2,3)],mat('#3f7a45'),None,par)
    q=.62; box((2*q,.05,1.5),P,par,(0,0,1.88)); 
    for sx in (1,-1): box((.10,.06,1.5),W,par,(sx*(q-.05),0,1.88))
def s20():
    s=reset(dict(sun=(-.45,-.75,.5),sunc='#ffe2b0',sunp=2.9,amb_up='#6f6a94',amb_dn='#4a3850',fog='#2a2340',fogd=0,sky_top='#2a2550',sky_hor='#4a3a66',sky_bot='#2a2340',ao=.3)); e=empty('medal'); purple_heart(e); ANIM.append((e,lambda t:setattr(e,'rotation_euler',(0,.03*math.sin(t*2),-.55+.42*t+.0*t))))
    for i in range(26): rd=random.Random(i); o=ico(.018,mat('#ffe2a4',1),None,sub=1); a,b,c=rd.uniform(-2,2),rd.uniform(-1,2),rd.uniform(-2,3); ANIM.append((o,lambda t,o=o,a=a,b=b,c=c:setattr(o,'location',(a+.1*math.sin(t+c),b,c+.12*t))))
    return lambda t:aim(s.camera,V((0,-7.6+.55*t,.6)),(0,0,.12),44)
def s21():
    s=reset({**MORN,'sun':(-.55,.55,.45),'fogd':240,'ao':.35}); grass(500); barracks(34,11,3,None,(-6,-34,0),.12); barracks(34,11,3,None,(24,-52,0),.12)
    for i,(x,y) in enumerate(((-5,-14),(6.5,-18),(10,-26))): palm((x,y,0),8+i,i)
    e=empty('him',None,(0,0,1.12)); b,h=bust(e,older=True,hair='#6b5a4c'); ANIM.append((h,lambda t:setattr(h,'rotation_euler',(.03,0,-.34+.30*ease((t-.2)/1.0))))); ANIM.append((b,lambda t:setattr(b,'location',(0,0,.006*math.sin(t*2)))))
    return lambda t:aim(s.camera,V((.55-.12*t,2.7-.12*t,1.38)),(0,0,1.33),44,-.01)
def s21b():
    s=reset({**DUSK,'fogd':900}); sun_disc(130,2400,.13,.05); grass(1600,('#7d6a72','#88747a','#71606a'),40,.4); box((60,900,.1),mat('#a08a86'),None,(0,420,.35)); quads([((0,20+i*34,.45),(.7,0,0),(0,8,0)) for i in range(18)],mat('#efdcc4'))
    for i in range(3): hangar((-78,70+i*60,0),pi/2); 
    for i in range(2): barracks(36,11,3,None,(74,80+i*50,0),pi/2)
    for i,(x,y,z) in enumerate(((0,0,0),(-26,-24,4),(27,-26,3))): p,_=b24(); ANIM.append((p,lambda t,p=p,x=x,y=y,z=z,i=i:(setattr(p,'location',V((x*.9,-26+30*t+y,27+3.2*t+z))+shake(t+i,.3,1)),setattr(p,'rotation_euler',(.05,.03*math.sin(t+i),0)))))
    J=fig(KH[0],KH[1],SK[0],'#6b5a4c','garrison',loc=(-1.3,-6,0)); q=1.0
    def w(t): a=math.sin(t*4.4); c=math.cos(t*4.4); pose(J,legL=.42*a,legR=-.42*a,shinL=-.12-.45*max(0,c),shinR=-.12-.45*max(0,-c),armL=-.35*a,armR=.35*a,foreL=.2,foreR=.2); J['root'].location=(-1.3,-6+1.35*t,.38)
    ANIM.append((J['root'],w)); [ANIM.append((J[n],lambda t:None)) for n in ('legL','legR','shinL','shinR','armL','armR','foreL','foreR')]
    return lambda t:aim(s.camera,V((.6,-13.5+1.0*t,1.55)),V((-.5,20,6.6)),32,0)
def s22():
    s=reset({**MORN,'sun':(-.75,-.35,.5),'sunp':2.9,'fogd':500,'ao':.35}); W=mat('#e6decb'); grass(300); rd=random.Random(12); G=mat('#4f8a86')
    for i in range(-2,7):
        x=i*3.0; box((1.5,.6,7),W,None,(x+1.5,0,3.5))
    box((40,.61,1.0),W,None,(6,0,.5)); box((40,.61,1.5),W,None,(6,0,3.75)); box((40,.61,1.0),W,None,(6,0,7.4)); box((40,2.4,.2),G,None,(6,-.6,8.0)); quads([((i*3.0,.12,2.0),(.76,0,0),(0,0,1.02)) for i in range(-2,7)]+[((i*3.0,.12,5.7),(.76,0,0),(0,0,1.25)) for i in range(-2,7)],mat('#3c5a62'))
    for i in range(-2,7):
        for z,h in ((2.0,1.0),(5.7,1.2)):
            for lc,sz in (((i*3.0,-.02,z),(.06,.1,2*h)),((i*3.0,-.02,z),(1.5,.1,.06)),((i*3.0,-.25,z-h),(1.7,.35,.1))): box(sz,G,None,lc)
    for i in range(64):   # strafing scars: chipped rim, dark pit, rows that climb
        k=i%16; row=i//16; x=-4+k*.92+rd.uniform(-.25,.25)+row*.4; z=(1.2,2.7,3.4,4.3)[row]+k*.05+rd.uniform(-.22,.22); 
        if abs(((x+1.5)%3)-1.5)<.95 and not(3.1<z<4.4 or z<.9): x+=1.15 if ((x+1.5)%3)>1.5 else -1.15
        r=rd.uniform(.055,.13); a0=rd.uniform(0,6); P=[(x+r*rd.uniform(1.25,2.1)*math.cos(a0+2*pi*j/8),-.306,z+r*rd.uniform(1.2,1.9)*math.sin(a0+2*pi*j/8)) for j in range(8)]; obj('chip',P,[tuple(range(8))],mat('#b9ad95'),None,None); disc(None,(x,-.312,z),(0,-1,0),r,mat('#4a4038'),7)
    for i,(x,y) in enumerate(((-6.5,-4.6),(-1.2,-6.2))): palm((x,y,0),7.5+i,i,sway=.09)
    return lambda t:aim(s.camera,V((.2+.75*t,-9.0+.3*t,2.0)),V((1.7+.62*t,0,3.7)),33,.0)
def s23():
    s=hook({**SMOKE,'ao':.6,'sun':(-.6,-.45,.5)}); return lambda t:aim(s.camera,V((-1.9-.35*t,-9.4-1.2*t,5.6+.5*t)),V((.1,0,1.95)),32,.0)
def s24():
    s=reset({**DUSK,'sun':(.45,.7,.26),'fogd':420,'ao':.35}); sun_disc(52,800,.155,.10); grass(700,('#84706a','#907b72','#786560'),34,.12); barracks(36,11,3,None,(-34,70,0),.12)
    for i,(x,y) in enumerate(((-13,38),(16,44),(21,52))): palm((x,y,0),11+i,i)
    J=fig('#3a4668','#333e5c',SK[0],'#8d8074','service','#333e5c',loc=(-.15,0,0),rot=-.35); pose(J,armL=(0,.05,0),foreL=.06); salute(J)
    ANIM.append((J['body'],lambda t:setattr(J['body'],'location',(0,0,.95+.004*math.sin(t*2)))))
    tube((1.15,5,0),(1.15,5,9),.06,.04,mat('#e9dfcf'),None,6); flag_us(None,(1.12,5,3.6),2.6,1.4,rot=pi)
    return lambda t:aim(s.camera,V((.75-.10*t,-3.6-.75*t,1.25+.05*t)),V((-.05,0,1.42+.05*t)),37,0)
COUNT_SHOTS=()
LABELS=[(0,3.0,['TRUE STORY'],285),(3.25,8.5,['DECEMBER 7, 1941','HICKAM FIELD, HAWAII'],285),(8.85,11.3,['SGT. MICHAEL J. PIRGA','4TH RECONNAISSANCE SQUADRON'],1465),(17.8,19.7,['7:55 A.M.'],285),(56.8,58.45,['PURPLE HEART'],285),(69.15,71.9,['STAFF SGT. MICHAEL J. PIRGA','1901 - 1963'],1465)]
SOURCE=(69.6,'SOURCE: NATIONAL PURPLE HEART HONOR MISSION')
HITS=[(HIT1,2),(HIT2,3)]
FLASHES=[(HIT1,.1),(HIT2,.12)]
INSERTS=[(60.75,63.95,'years',dict(points=[[1922,''],[1941,''],[1957,'35 YEARS']],at=2))]
