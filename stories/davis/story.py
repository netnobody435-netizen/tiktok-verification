"""Davis: there and back on the same ship, with one road in between."""
import random
import lp
from lp import *
_reset=lp.reset
def reset(look): s=_reset(look); s.cycles.samples=3; return s   # 3 samples look the same as 4 here and save a quarter of the time
lp.reset=reset
SLUG='davis'; FPS=30; END=74.9; PCT=67
VOICE='am_michael'; SPEED=1.11
SAY={'June 7th, 1944':'June seventh, nineteen forty-four','October 7th, 1945':'October seventh, nineteen forty-five','February, 1942':'February, nineteen forty-two','October 27th':'October twenty-seventh','31st':'thirty-first'}
L=[
("s01","At dawn, this tank rolls out in Holland.",0.15),
("s02","Before the day ends, it's burning.",0.3),
("s03","Ralph Davis is in its crew.",0.45),
("s04","He joined the Army in February, 1942. He was twenty-two.",0.3),
("s05","June 7th, 1944. The day after D-Day.",0.25),
("s06","His division sails for Europe, on the Queen Mary.",0.3),
("s06","Remember that ship.",0.5),
("s07","By October, they've fought across France, into Holland.",0.3),
("s08","It's swampland. Tanks can only use the roads.",0.4),
("s09","October 27th. The Germans attack, and bridge a canal.",0.35),
("s10","Next morning, Company C is sent to destroy that bridge.",0.25),
("s11","There's one road in.",0.5),
("s12","Shellfire slows the infantry. The tanks keep going.",0.3),
("s13","Now they're out there alone.",0.55),
("s14","Around noon, German guns open up.",0.35),
("s15","Davis's tank is hit.",0.55),
("s15","It catches fire.",1.7),
("s16","So how did he get out?",0.35),
("s17","The records we found don't say.",0.3),
("s18","Only that he was burned. And alive.",0.9),
("s19","After dark, his company pulled back. It had lost heavily.",0.4),
("s20","In a Paris hospital, his burns cost him a kidney.",0.35),
("s21","He was awarded the Purple Heart.",0.45),
("s22","In the fall of 1945, he sailed for home.",0.3),
("s23","His ship? The Queen Mary.",0.6),
("s24","She'd carried his division to war.",0.2),
("s24","Now, she was carrying him back.",0.5),
("s25","The tank burned on a road in Holland.",0.3),
("s26","Ralph Davis came home.",0.8),
]
SAY['1945']='nineteen forty-five'
T={'s01':(0,2.17),'s02':(2.17,3.95),'s03':(3.95,6.0),'s04':(6.0,8.75),'s04b':(8.75,10.5),'s05':(10.5,14.25),'s06':(14.25,17.2),'s06b':(17.2,18.6),'s07':(18.6,21.65),
   's08':(21.65,25.0),'s09':(25.0,28.9),'s10':(28.9,32.5),'s11':(32.5,34.05),'s12':(34.05,37.35),'s13':(37.35,39.1),'s14':(39.1,41.4),'s15':(41.4,43.25),'s15b':(43.25,47.4),
   's17':(47.4,49.2),'s18':(49.2,52.2),'s19':(52.2,55.9),'s20':(55.9,59.2),'s21':(59.2,61.2),'s22':(61.2,64.75),'s23':(64.75,66.7),'s24':(66.7,68.65),'s24b':(68.65,70.4),'s25':(70.4,72.55),'s26':(72.55,74.9)}
HIT1=42.87; GUN1,GUN2=40.05,40.75
DAWN=dict(sun=(-.62,.55,.26),sunc='#ffd2a0',sunp=2.7,amb_up='#a3a9c6',amb_dn='#7d6a72',fog='#f2cfae',fogd=130,sky_top='#7f9cc4',sky_hor='#ffd6ac',sky_bot='#f2cfae',ao=.8)
NOON=dict(sun=(-.55,-.5,.62),sunc='#ffe8c4',sunp=2.7,amb_up='#a9bbd4',amb_dn='#857468',fog='#ead7b8',fogd=210,sky_top='#6f9ac2',sky_hor='#f6e2c0',sky_bot='#ead7b8',ao=.8)
FIRE=dict(sun=(-.6,-.5,.40),sunc='#ffbf86',sunp=2.7,amb_up='#9a93b4',amb_dn='#80595c',fog='#d99a78',fogd=170,sky_top='#565b86',sky_hor='#f2a678',sky_bot='#d99a78',ao=.8)
NIGHT=dict(sun=(.45,.55,.55),sunc='#a9c0ff',sunp=2.0,amb_up='#7787ba',amb_dn='#4c4c6e',fog='#3b4066',fogd=150,sky_top='#141a3a',sky_hor='#4d4a72',sky_bot='#3b4066',ao=.8)
SEA=dict(sun=(-.55,-.5,.55),sunc='#fff0d2',sunp=2.7,amb_up='#a9c2e8',amb_dn='#7f8696',fog='#f0d9c0',fogd=3600,sky_top='#3f86cf',sky_hor='#fbdfc0',sky_bot='#f0d9c0')
DUSK=dict(sun=(.55,.6,.20),sunc='#ffb37a',sunp=2.7,amb_up='#8c86c0',amb_dn='#8a5468',fog='#f3a77e',fogd=3000,sky_top='#3a3f7e',sky_hor='#ffbf86',sky_bot='#f3a77e')
OD,PT=('#77714a','#6a6442'),('#6a5f42','#5f563c'); SK=('#dca57e','#c98f68','#e0ae88','#b87f5a'); HR=('#4a321f','#2b2018','#6b4426')
WATER=('#3f7f9e','#4a8baa','#3a7494')
def sun_disc(r,dist,el,az=0,col='#fff0c8'):
    q=V((math.sin(az)*math.cos(el),math.cos(az)*math.cos(el),math.sin(el)))*dist; n=-q; disc(None,q*1.01,n,r*1.35,mat('#ffd39c',1,1,False),32); disc(None,q,n,r,mat(col,1.05,1,False),32)
def put(J,x,y,yaw=0,v=0,seed=0,rock=.012):
    """park or drive a tank: v m/s along its own nose"""
    r=J['root']; r.rotation_euler=(0,0,yaw); d=V((-math.sin(yaw),math.cos(yaw),0)); r.location=(x,y,0)
    if v: ANIM.append((r,lambda t:setattr(r,'location',V((x,y,0))+d*v*t))); h=J['hull']; ANIM.append((h,lambda t:(setattr(h,'rotation_euler',(noise.noise(V((t*2.2,seed,1)))*rock*2,noise.noise(V((t*1.8,seed,5)))*rock,0)),setattr(h,'location',(0,0,.02*noise.noise(V((t*5,seed,9))))))))
    return J
def tank(x,y,yaw=0,v=0,seed=0,**k): return put(sherman((lambda t:v*t) if v else (lambda t:0),**k),x,y,yaw,v,seed)
def soldier(loc,rot=0,i=0,hat='m1',gun=True):
    c=OD[i%2]; J=fig(c,PT[i%2],SK[i%4],HR[i%3],loc=loc,rot=rot,hatcol=c); 
    if hat: helmet(J['head'],hat)
    if gun: J['gun']=rifle(J['body'],(.02,.24,.22),(.1,-.5,1.1)); reach(J,'R',(.16,.2,.14)); reach(J,'L',(-.12,.24,.30),wrist=.29)
    return J
def march(J,path,rate=4.6,ph=0,arms=True,amp=.40):
    def w(t):
        a=math.sin(t*rate+ph); c=math.cos(t*rate+ph); pose(J,legL=amp*a,legR=-amp*a,shinL=-.12-.45*max(0,c),shinR=-.12-.45*max(0,-c)); J['root'].location=path(t); J['body'].location=(0,0,.95+.02*abs(c))
        if arms: pose(J,armL=-.35*a,armR=.35*a,foreL=.2,foreR=.2)
    ANIM.append((J['root'],w)); [ANIM.append((J[n],lambda t:None)) for n in ('legL','legR','shinL','shinR','body')+(('armL','armR','foreL','foreR') if arms else ())]
def flames(loc,w,h,n=34,seed=1,t0=-9,parent=None,grow=1.2):
    rd=random.Random(seed); F=[mat('#ffe58a',1.15),mat('#ffb52e',1.1),mat('#ff7a1a',1.05),mat('#e2401a',1.0)]; n=int(n*1.7)
    for i in range(n):
        o=ico(1,F[min(3,int(i*4/n))],parent,sub=1,jit=.2,seed=seed*70+i); o.visible_shadow=False; L=rd.uniform(.35,.7); ph=rd.random(); ox,oy=rd.gauss(0,.45),rd.gauss(0,.45); q=rd.uniform(.7,1.2)
        def fn(t,o=o,L=L,ph=ph,ox=ox,oy=oy,q=q):
            g=ease((t-t0)/grow) if t>t0 else 0; k=(t/L+ph)%1; s=w*.33*q*math.sin(pi*min(1,k*.85+.15))*g; o.location=V(loc)+V((ox*w*(1-.6*k)+.12*w*math.sin(t*7+ph*9),oy*w*(1-.6*k),h*k*q*g)); o.scale=(max(.0001,s*.8),max(.0001,s*.8),max(.0001,s*1.25)); o.rotation_euler=(k*2,ox,k*3)
        ANIM.append((o,fn))
def dirt(loc,t0,size=.32,face=(0,-1)): pixel_fx('explosions/dirt-explosion',loc,size,t0=t0,face=face,speed=1.2)
def skyline(y,seed=3,n=46,cols=('#8a8fa6','#7c839c','#989bb0'),x0=-560,w=1120,tall=1.0,tower=0):
    rd=random.Random(seed); sk=empty('skyline')
    for i in range(n):
        ww=rd.uniform(14,28); h=(rd.uniform(24,70)+90*math.exp(-((i/n-.52)/.16)**2)*rd.random())*tall; x=x0+w*i/n+rd.uniform(-5,5); m=mat(cols[i%3]); box((ww,24,h),m,sk,(x,y+rd.uniform(-30,30),h/2)); 
        if i%3==0: box((ww*.6,16,h*.25),m,sk,(x,y,h*1.12))
    m=mat(cols[1]); e=empty('tower',sk,(tower,y-40,0))      # one stepped tower with a mast, as in 1944
    for ww,h0,h in ((52,0,45),(40,45,150),(28,195,45),(16,240,24)): box((ww,ww*.8,h*tall),m,e,(0,0,(h0+h/2)*tall))
    tube((0,0,262*tall),(0,0,310*tall),4,1.0,m,e,6); return sk
def sea(size=5200,n=90,amp=1.7,sc=26,cols=WATER,loc=(0,900,-1.2)): return terrain(size,n,amp,sc,cols,loc,9)
def wake(parent,L=420):
    W=mat('#dfeaec'); rd=random.Random(5)
    for sx in (1,-1): quads([((sx*(20+max(0,95-y)*.12+rd.uniform(-1,1)),y,.9),(rd.uniform(.8,2.4),0,0),(sx*rd.uniform(-1,1),rd.uniform(4,8),0)) for y in range(-155-L,128,13)],W,parent)
    quads([((rd.uniform(-9,9),y,.8),(rd.uniform(2,5),0,0),(0,rd.uniform(3,7),0)) for y in range(-155-L,-150,8) for _ in (0,1)],W,parent); loft([[(-.3,157,-1),(.3,157,-1),(0,155,5)],[(-13,112,-1),(13,112,-1),(0,118,2)]],W,None,parent)
def ship(x,y,yaw,v,men=500,w=True):
    e=liner(men=men); d=V((-math.sin(yaw),math.cos(yaw),0)); e.rotation_euler=(0,0,yaw); wake(e) if w else None; ANIM.append((e,lambda t:(setattr(e,'location',V((x,y,0))+d*v*t),setattr(e,'rotation_euler',(.004*math.sin(t*.9),.010*math.sin(t*.7),yaw))))); return e
def gulls(c,n=5,seed=1,sp=(3,0,0)):
    W=mat('#fff5e6')
    for i in range(n):
        g=empty('gull'); a=obj('w',[(0,.2,0),(0,-.2,0),(.9,-.1,.25)],[(0,1,2)],W,None,g); b=obj('w',[(0,.2,0),(0,-.2,0),(-.9,-.1,.25)],[(0,1,2)],W,None,g); p=V(c)+V((i*3.7-7,i*2.3%5,(i*1.9)%4))
        ANIM.append((g,lambda t,g=g,i=i,p=p:setattr(g,'location',p+V(sp)*t+V((0,0,.5*math.sin(t*1.5+i)))))); ANIM.append((a,lambda t,a=a,i=i:setattr(a,'rotation_euler',(0,.5*math.sin(t*9+i),0)))); ANIM.append((b,lambda t,b=b,i=i:setattr(b,'rotation_euler',(0,-.5*math.sin(t*9+i),0))))
# ---- the match cut: one framing, dawn then fire
def road_cam(s,t): aim(s.camera,V((-3.9+.10*t,-10.2+.30*t,1.55)),V((-.15,0,1.95)),33,.0)
def s01():
    s=peel(DAWN,3,clear=(-4,4,0,60)); sun_disc(7,140,.10,-.42); tank(0,7.0,pi,3.23); puffs((0,16,.0),.0,10,2.5,.5,seed=4,size=(.4,.9),cols=('#c9ab84','#b89a74')); return lambda t:road_cam(s,t)
def wreck_fire(s,k=1.0,t0=-9):
    flames((.35,-.05,2.6),1.0*k,2.6*k,40,2,t0); flames((0,1.9,1.9),1.5*k,2.4*k,44,3,t0+.1); flames((-.9,-1.6,1.3),.6*k,1.3*k,16,5,t0+.3)
def s02():
    s=peel(FIRE,3,clear=(-4,4,0,60)); J=tank(0,0,pi,col='#4d4832',hatch=True,stow=False); wreck_fire(s); column((.2,1.2,3.0),30,2.6,30,4,lean=(.25,.1),speed=.16,fire=False)
    for i in range(12): o=ico(.05,mat('#ffb04a',1.1),None,sub=1); ANIM.append((o,lambda t,o=o,i=i:setattr(o,'location',(math.sin(i*7+t)*1.6+i*.2-1,-1+math.cos(i*3)*1.6,2+(i*.7+t*2.3)%5))))
    return lambda t:road_cam(s,t+2.17)
def s03():
    s=peel({**DAWN,'sun':(.55,.62,.42),'fogd':90,'ao':.35},5,trees=0); 
    for i,(x,y) in enumerate(((-9,-26),(8,-34),(-15,-40),(13,-22),(-6,-52),(19,-46))): tree((x,y,-.4),7+i%3,i+3,('#b9853f','#a56f35','#c79a4a'))
    tank(-2.0,-6.4,.55); e=empty('him',None,(.12,0,1.12)); b,h=bust(e,shirt='#8a7b4e',tie=None,hat=None,chev=0,skin=SK[0],hair=HR[0]); helmet(h,'tanker',.285,1.12); box((.02,.03,.62),mat('#b9a878'),b,(0,.215,-.18))
    ANIM.append((h,lambda t:setattr(h,'rotation_euler',(-.02+.02*math.sin(t*1.2),0,-.40+.40*ease((t-.25)/.8))))); ANIM.append((b,lambda t:setattr(b,'location',(0,0,.006*math.sin(t*2)))))
    return lambda t:aim(s.camera,V((-.40+.13*t,2.55-.16*t,1.48)),(0,0,1.37),42,.01)
def wood_barracks(loc,rot=0,L=24):
    e=empty('hut',None,loc,(0,0,rot)); box((L,8,6),mat('#e6dcc2'),e,(0,0,3)); loft([[(-L/2-.4,-4.6,6),(-L/2-.4,4.6,6),(-L/2-.4,0,8.6)],[(L/2+.4,-4.6,6),(L/2+.4,4.6,6),(L/2+.4,0,8.6)]],mat('#6d6a5e'),None,e); quads([((x,-4.04,z),(.5,0,0),(0,0,.75)) for x in range(-int(L/2)+2,int(L/2),3) for z in (1.8,4.7)],mat('#4b5a62'),e); box((L+.4,1.4,.12),mat('#6d6a5e'),e,(0,-4.5,3.3),(.25,0,0)); return e
def s04():
    s=reset({**NOON,'sun':(-.5,.45,.55),'fogd':240,'ao':.35,'sky_top':'#6f9fd0'}); terrain(400,30,.1,20,('#a59a62','#b0a56c','#9b8f58'),(0,0,-.08),2); wood_barracks((-3,-17,0),pi,30)
    for i,(x,y) in enumerate(((-17,-12),(15,-20),(20,-14),(-22,-24))): tree((x,y,0),12+i,i+2,('#4c6b3a','#587843','#43603a'),cone=True)
    C=(('#6d5a48','#4a4540'),('#5b7288','#4a4a52'),('#8a7a5a','#54483c'),('#7a4f45','#45413f'))
    for i,(x,y) in enumerate(((-1.45,-.7),(0.02,0),(1.25,-.8),(-.72,-1.9),(-2.1,-2.6))):
        a,b=C[(i+1)%4 if i else 1]; J=fig(a,b,SK[0] if i==1 else SK[(i+1)%4],HR[0] if i==1 else HR[i%3],loc=(x,y,0),hatcol=a,h=1.72+.03*(i%3)); J['armL'].rotation_euler=(0,.05,0)
        def up(t,J=J,i=i): reach(J,'R',V((.30,.06,-.12)).lerp(V((.37,.20,.74)),ease((t-.15-.06*i)/.45)),(.7,.0,-1)); J['body'].location=(0,0,.95+.004*math.sin(t*2+i))
        ANIM.append((J['armR'],up)); ANIM.append((J['foreR'],lambda t:None)); ANIM.append((J['body'],lambda t:None))
    tube((2.5,-4,0),(2.5,-4,8),.05,.035,mat('#e8e4da'),None,6); flag_us(None,(2.5,-4,3.0),2.0,1.1,rot=pi)
    return lambda t:aim(s.camera,V((-1.0+.30*t,5.0-.25*t,1.25)),V((.05,0,1.42)),36,.0)
def s04b():
    s=reset({**NOON,'sun':(-.6,-.5,.45),'fogd':200,'ao':.4}); terrain(400,30,.15,20,('#a08a5e','#ac966a','#967f55'),(0,0,-.1),2)
    for i in range(16): tree((-34+i*4.6+(i%3),26+(i*7%11),0),11+i%4,i,('#4c6b3a','#587843','#43603a'),cone=True)
    wood_barracks((14,17,0),0,20); tank(-5.5,8.5,-pi/2,3.0)
    for i in range(6):
        J=soldier((0,0,0),-pi/2,i,gun=False); x=-4.2+i*1.35; march(J,lambda t,x=x:V((x+1.25*t,1.2,0)),5.2,0)
    return lambda t:aim(s.camera,V((-1.2+1.0*t,-6.2,1.15)),V((-.2+1.15*t,3,1.75)),32,.015)
def s05():   # the ship leaves Manhattan
    s=reset({**SEA,'fogd':1150,'sun':(-.7,-.35,.45),'sky_hor':'#ffe0b8'}); sea(2600,80,.9,16,loc=(0,700,-1)); skyline(900,3,cols=('#a9a6b4','#9d9bad','#b6b1ba'),tower=-60)
    ship(40,560,pi+.62,34,700); gulls((-10,40,14),5)
    e=empty('tug',None,(0,0,0)); box((7,20,4),mat('#4a3f3c'),e,(0,0,1)); box((5,8,4),mat('#d9c7a2'),e,(0,2,5)); tube((0,-3,5),(0,-3.6,12),1.3,1.2,mat('#a8452f'),e,8); ANIM.append((e,lambda t:(setattr(e,'location',(4+14*t,190,0)),setattr(e,'rotation_euler',(0,.02*math.sin(t*2),-pi/2)))))
    return lambda t:aim(s.camera,V((-20+4*t,-20,9+1.2*t)),V((30+25*t,400,52)),41,.01)
def sail_cam(s,t,m=1): aim(s.camera,V((-40+14*t,-420+16*t,170-7*t)),V((2+4*t,40,34)),33.5,.0)
def s06():
    s=reset(SEA); sea(); ship(-6,20,-.80,18,700)
    for i in range(6): cloud(120+i*22,i,None,(-1500+i*620,3000+150*(i%2),330+70*(i%3)),n=5)
    return lambda t:sail_cam(s,t)
def s06b():
    s=reset({**SEA,'sun':(-.5,-.6,.5)}); sea(3200,110,1.8,24,loc=(0,700,-1)); e=ship(6,420,pi-.16,34,500); return lambda t:aim(s.camera,V((-34,-10,5.5+.8*t))+shake(t,.5,1.2),V((2,300,27+2*t)),58,-.02)
def house(loc,rot,sz=(8,7,4.6),wall='#e3d3b2',roof='#a65a3e',seed=0):
    e=empty('house',None,loc,(0,0,rot)); w,d,h=sz; box(sz,mat(wall),e,(0,0,h/2)); loft([[(-w/2-.3,-d/2-.4,h),(-w/2-.3,d/2+.4,h),(-w/2-.3,0,h+d*.48)],[(w/2+.3,-d/2-.4,h),(w/2+.3,d/2+.4,h),(w/2+.3,0,h+d*.48)]],mat(roof),None,e); box((.8,.8,2),mat('#9a6a52'),e,(w*.3,0,h+d*.42)); quads([((x,s_*(d/2+.03),h*.55),(.45,0,0),(0,0,.65)) for x in (-w*.3,w*.3) for s_ in (1,-1)]+[((s_*(w/2+.03),y,h*.55),(0,.45,0),(0,0,.65)) for y in (-d*.25,d*.25) for s_ in (1,-1)],mat('#4a5a60'),e); quads([((0,s_*(d/2+.03),1.1),(.5,0,0),(0,0,1.1)) for s_ in (1,-1)],mat('#5a7a6a'),e); return e
def s07():   # through a French village
    s=reset({**NOON,'fogd':330,'sun':(-.65,-.35,.5)}); terrain(700,50,1.2,60,('#a7a457','#b8ae5f','#8f9a4e','#c4b266'),(0,200,-1.1),4); quads([((0,150,.0),(3.6,0,0),(0,260,0))],mat('#c9b592'))
    for i,(x,y,r) in enumerate(((-11,10,.05),(-11.5,21,-.05),(11,14,.1),(12,27,0),(-12,34,.1),(11.5,41,-.1),(-11,47,0),(12,55,0))): house((x,y,0),pi/2+r,(8+i%3,7,4.6+(i%2)*1.6),('#e3d3b2','#d8c4a0','#ebdec2')[i%3],('#a65a3e','#8f4f3c','#6f6a66')[i%3])
    e=empty('church',None,(-15,72,0)); box((9,22,10),mat('#d9cbae'),e,(0,8,5)); box((7,7,20),mat('#e3d6ba'),e,(0,-5,10)); loft([[(-4,-9,20),(4,-9,20),(4,-1,20),(-4,-1,20)],[(-.1,-5.1,33),(.1,-5.1,33),(.1,-4.9,33),(-.1,-4.9,33)]],mat('#5f6470'),None,e); loft([[(-5,-2,10),(5,-2,10),(0,-2,15)],[(-5,19,10),(5,19,10),(0,19,15)]],mat('#6f6a66'),None,e); quads([((0,-8.55,15.5),(1,0,0),(0,0,1.8))],mat('#3d3a3c'),e)
    for i in range(4): tank(0,17+i*13,pi,5.2,i,stow=i%2==0)
    puffs((0,24,.1),-.6,30,3.4,.6,seed=2,size=(.25,.6),cols=('#d9c6a2','#cbb68f')); puffs((0,14,.1),.7,30,3.4,.6,seed=5,size=(.25,.6),cols=('#d9c6a2','#cbb68f'))
    return lambda t:aim(s.camera,V((3.9,-11.5+.4*t,1.5+1.35*t)),V((-.9,14,3.4)),30,.015)
def s08():   # straight down: water both sides, one strip that will hold a tank
    s=peel({**DAWN,'sun':(-.6,.4,.55),'fogd':900,'fog':'#e6cfae'},7,trees=34,pools=60); [tank(0,y,0,4.0,i) for i,y in enumerate((26,40,54))]
    def c(t): p=V((6-1.6*t,30+2.2*t,30+5.5*t)); aim(s.camera,p,V((1.5-.6*t,47+3.2*t,0)),30,.20-.06*t)
    return c
def s09():   # the canal, and the German bridge
    s=reset({**DAWN,'fogd':105,'sun':(-.6,-.35,.36),'fog':'#ecd2b8','sky_hor':'#f7dcbc','sky_bot':'#ecd2b8','sky_top':'#8c9fc4'}); W=mat('#7f98a8'); quads([((0,16,-1.2),(200,0,0),(0,9.5,0))],W); quads([((x*3.1-40,16+((x*37)%15-7),-1.17),(1.5,0,0),(0,.05,0)) for x in range(27)],mat('#c3cdd0'))
    G=mat('#8a8052'); G2=mat('#776c48')
    for y0,y1,a,b in ((-40,6,0,.0),(26,120,0,0)): box((400,y1-y0,1),G,None,(0,(y0+y1)/2,-.55)); 
    for sg,y in ((1,6.6),(-1,25.4)): obj('bank',[(-200,y-sg*.6,-.05),(200,y-sg*.6,-.05),(200,y+sg*1.6,-1.4),(-200,y+sg*1.6,-1.4)],[(0,1,2,3)],G2)
    D,B=mat('#7a5f42'),mat('#5c6048')
    for i in range(40): box((4.4,.46,.14),D,None,(0,5.6+i*.54,.06),(0,.0,.02*math.sin(i*3)))
    for y in (8.6,12.6,16.6,20.6,24): loft([[(-3.6,y-.8,-1.3),(-3.6,y+.8,-1.3),(-3.6,y+.6,-.1),(-3.6,y-.6,-.1)],[(3.6,y-.8,-1.3),(3.6,y+.8,-1.3),(3.6,y+.6,-.1),(3.6,y-.6,-.1)]],B)
    for x in (-2.1,2.1): box((.14,22,.16),D,None,(x,16,.22))
    P=panther(lambda t:2.6*t); put(P,0,17.5,pi,2.6); 
    for i,(x,y) in enumerate(((4.6,8.0),(3.6,4.6),(-4.8,9.5),(5.8,5.6))):
        J=fig('#5e6358','#565a50',SK[i%4],HR[i%3],loc=(x,y,0),rot=pi,hatcol='#5e6358'); helmet(J['head'],'stahl'); rifle(J['body'],(.02,.24,.22),(.1,-.5,1.1)); reach(J,'R',(.16,.2,.14)); reach(J,'L',(-.12,.24,.30),wrist=.29); march(J,lambda t,x=x,y=y:V((x,y-1.25*t,.0)),5.0,i*1.7,False)
    P2=panther(lambda t:2.6*t); put(P2,0,33,pi,2.6)
    for i,(x,y,h) in enumerate(((-12,30,9),(-17,36,8),(13,31,10),(19,38,8),(-24,29,7),(9,44,9),(-7,46,9))): tree((x,y,0),h,i,('#8f7d5a','#7f7252','#9a8558'))
    return lambda t:aim(s.camera,V((-5.0+.45*t,-7.5+.25*t,2.5+.15*t)),V((.5,10,1.9)),30,-.015)
def s10():   # Company C mounts up
    s=peel({**DAWN,'fogd':150,'sun':(-.6,-.42,.34)},9,road=60,trees=0,mud='#91805c'); 
    for i in range(12): tree((-44+i*8+(i%3),44+(i*5%13),0),8+i%4,i,('#b9853f','#a56f35','#8a7440'))
    for i in range(4):
        J=tank(-1.5+i*5.2,8+i*1.6,pi-.28,0,i,stow=i!=2,hatch=i%2==0); J['turret'].rotation_euler=(0,0,0); tr=J['turret']; ANIM.append((tr,lambda t,tr=tr,i=i:setattr(tr,'rotation_euler',(0,0,(-.22+.22*ease((t-.6-.2*i)/1.6))*(1 if i%2 else -1))))); puffs((-1.5+i*5.2-.9,12.4+i*1.6,.9),.3+.25*i,9,1.6,1.1,seed=i,size=(.3,.75),cols=('#9a9288','#857d76'),life=(1.2,2.2))
    for i,(x,y,tx,ty) in enumerate(((-4.4,-1.2,-3.0,5.4),(-2.2,-2.6,-.6,4.8),(1.4,-.6,2.4,6.4),(4.6,-1.8,4.4,6.0),(7.4,.4,7.6,8.4))):
        J=soldier((x,y,0),0,i,'tanker',False); d=V((tx-x,ty-y,0)); J['root'].rotation_euler=(0,0,math.atan2(-d.x,d.y)); run_cycle(J,2.7,i*1.7); L=d.length; ANIM.append((J['root'],lambda t,J=J,x=x,y=y,d=d,L=L:setattr(J['root'],'location',V((x,y,0))+d*min(1,2.05*t/L))))
    return lambda t:aim(s.camera,V((-5.4+1.25*t,-7.6,1.55+.1*t)),V((-1.2+1.35*t,8,1.75)),31,.0)
def s11():   # over the gun, down the only road
    s=peel({**DAWN,'fogd':85,'sun':(-.45,.7,.26)},3,clear=(-5,5,-10,400),trees=44); sun_disc(6,150,.12,-.10); J=tank(0,-8,0,4.6); J2=tank(0,18,0,4.6,3)
    return lambda t:aim(s.camera,V((.95,-8+4.6*t-5.2,3.95+.3*t))+shake(t,.05,5),V((-.1,16+4.6*t,2.3)),29,.01)
def s12():
    s=peel({**NOON,'fogd':120},4,clear=(-5,5,0,80)); tank(.1,17,pi,5.0,1); tank(-.1,31,pi,5.0,2)
    for i,(x,y,t1) in enumerate(((-2.75,7.5,.55),(2.75,9.6,.62),(-2.8,12.5,.72),(2.8,15.5,.95),(-2.75,19,1.0),(2.8,4.6,.95))):
        J=soldier((x,y,0),pi,i); q=V((x,y,0))
        def fn(t,J=J,i=i,q=q,t1=t1):
            k=ease((t-t1)/.42); a=math.sin(t*7+i*2)*(1-k); c=math.cos(t*7+i*2); pose(J,legL=.4*a+.0*k,legR=-.4*a+.5*k,shinL=(-.12-.45*max(0,c))*(1-k)-.25*k,shinR=(-.12-.45*max(0,-c))*(1-k)-1.0*k,body=(-.12*(1-k)-.02*k),head=(.45*k,0,0))
            J['root'].location=q+V((math.copysign(.95,q.x)*k,-1.8*min(t,t1+.2),-.24*k+.0)); J['root'].rotation_euler=(-1.36*k,0,pi); J['root'].rotation_mode='ZXY' if False else 'XYZ'; J['body'].location=(0,0,.95)
        ANIM.append((J['root'],fn)); [ANIM.append((J[n],lambda t:None)) for n in ('legL','legR','shinL','shinR','body','head')]
    dirt((-8.5,14,-.4),.50,.42); dirt((9.5,22,-.4),1.05,.46); dirt((-10.5,30,-.4),1.75,.46); dirt((8.0,9,-.4),2.35,.36)
    return lambda t:aim(s.camera,V((1.7,-7.2-.35*t,1.35+.1*t))+shake(t,.05+.35*sum(math.exp(-(t-a)*4) for a in (.5,1.05,1.75,2.35) if t>a),11),V((-.2,10,2.2)),30,.0)
def s13():   # the gap: infantry pinned near, tanks far up the road
    s=peel({**NOON,'fogd':300},6,clear=(-6,6,0,140),trees=40,pools=44); [tank(0,y,0,4.6,i) for i,y in enumerate((33,45,58))]
    for i,(x,y) in enumerate(((-3.4,4),(3.5,6.5),(-3.6,9),(3.4,12),(-3.5,14.5),(3.6,1.5))): J=soldier((x,y,.16),0,i); J['root'].rotation_euler=(-1.42,0,.1*(i%3-1)); pose(J,legL=.1,legR=.3,shinR=-.7,head=.6)
    return lambda t:aim(s.camera,V((-1.6,-10+.5*t,8.5+3.4*t)),V((0,30,2.5-1.0*t)),32,.0)
def muzzle(par,loc,t0,k=1.0):
    o=loft([[(.05,0,.05),(-.05,0,.05),(-.05,0,-.05),(.05,0,-.05)],[(.55,1.0,.5),(-.5,.9,.6),(-.55,1.1,-.5),(.5,.95,-.55)],[(.06,2.9,.0),(-.06,2.9,.06),(-.05,2.9,-.06),(.05,2.9,-.05)]],mat('#ffe9a0',1.25),None,par,loc=loc); p=ico(.8,mat('#ff9a2e',1.1),par,loc,1,.3,(1.1,.8,.9)); 
    for q in (o,p): q.visible_shadow=False; ANIM.append((q,lambda t,q=q:setattr(q,'scale',(k*(1+3*(t-t0)),)*3 if 0<=t-t0<.10 else (.0001,)*3)))
def s14():   # the guns at the edge of the trees
    a0=T['s14'][0]; g1,g2=GUN1-a0,GUN2-a0; s=peel({**NOON,'fogd':170},8,road=6,trees=0,pools=20,clear=None); 
    G=mat('#8a7f4e')
    for i,(x,y,r,tt) in enumerate(((-7.4,2,-.17,g1),(-3.6,8.5,-.10,g2))):
        box((5.4,1.0,.8),mat('#7a6a4a'),None,(x+.25,y+1.9,-.1),(.0,0,r),.7); e,g=at_gun(); e.location=(x,y,-.15); e.rotation_euler=(0,0,r); ANIM.append((g,lambda t,g=g,tt=tt:setattr(g,'location',(0,.2-(.55*math.exp(-(t-tt)*7) if t>tt else 0),.98)))); muzzle(g,(0,3.05,0),tt); puffs((x+.55,y+3.4,.6),tt,26,2.4,.5,seed=i+3,size=(.18,.5),cols=('#d8cbb2','#c6b799'),life=(1.0,2.2))
        for k,(dx,dy) in enumerate(((-.9,-.9),(.85,-1.15))):
            J=fig('#5e6358','#565a50',SK[k],HR[k],loc=(x+dx,y+dy,-.62),rot=r,hatcol='#5e6358'); helmet(J['head'],'stahl'); pose(J,legL=1.25,shinL=-1.5,legR=.1,shinR=-1.5,body=-.30,armL=1.0,armR=1.1,foreL=.7,foreR=.6)
    for i in range(9): tree((-17+i*4.4+(i%2),-1.5+(i*3%5)*1.2-(3 if i in (3,4) else 0),-.4),6.5+i%3,i,('#a56f35','#8a7440','#b9853f')) if i not in (0,1,2,3,4) else None
    [tank(0,y,pi,3.0,i) for i,y in enumerate((62,78,95))]
    return lambda t:aim(s.camera,V((-12.6+.25*t,-4.6+.2*t,2.3))+shake(t,.05+sum(.45*math.exp(-(t-a)*6) for a in (g1,g2) if t>a),13),V((-6.4,6,1.75)),28,.01)
def hit_cam(t): return V((-6.6+.25*t,-8.6+.15*t,1.75))
def s15():
    h=HIT1-T['s15'][0]; s=peel({**NOON,'fogd':150},3,clear=(-4,4,0,60)); J=tank(0,0,pi,0,stow=False); J['turret'].rotation_euler=(0,0,0); tr=J['turret']; ANIM.append((tr,lambda t:setattr(tr,'rotation_euler',(0,0,.30-.62*ease(t/1.3))))); hu=J['hull']; ANIM.append((hu,lambda t:setattr(hu,'rotation_euler',(0,(.10*math.exp(-(t-h)*5)*math.cos((t-h)*16)) if t>h else 0,0)))); B=[]; rd=random.Random(3)
    for sz,lc,cl in (((.95,.36,.30),(.35,2.40,2.10),'#8c8459'),((.5,.34,.34),(-.50,2.38,2.12),'#7a5c3a'),((.2,.38,.44),(-1.0,2.30,2.18),'#55592f'),((.2,.38,.44),(1.04,2.2,2.18),'#55592f'),((.7,.28,.26),(-.35,1.90,2.09),'#a09770'),((.45,.4,.3),(.2,1.95,2.11),'#7a5c3a'),((.34,.34,.3),(-1.0,1.8,2.12),'#8c8459')): o=box(sz,mat(cl),None,lc); B.append(rigid(o,[q/2 for q in sz],hold=9))
    for i in range(26): a=rd.uniform(.05,.17); o=box((a*2,a*1.4,a*.5),mat(('#5c5b35','#3b3431','#6b6a3d')[i%3]),None,(-1.42-.02*(i%3),-.55+.22*(i%6),1.15+.16*(i//6))); B.append(rigid(o,(a,a*.7,a*.25),hold=9))
    for o in [b['o'] for b in B[7:]]: ANIM.append((o,lambda t,o=o:setattr(o,'scale',(1,)*3 if t>h else (.0001,)*3)))
    fl=box((5.2,8.0,.3),mat('#5c5b35'),None,(0,0,1.78)); fl.hide_render=True; B.append(rigid(fl,(1.28,2.7,.12),fixed=True))
    simulate(B,2.2,-.0,[dict(t=h,pos=(-.55,.3,1.0),radius=4.2,speed=13)])
    pixel_fx('explosions/small-explosion',(-1.6,-.2,1.2),.34,t0=h,face=(-.6,-1),speed=1.25); 
    f=ico(1.2,mat('#fff0a0',1.3),None,(-1.5,-.2,1.5),1,.3); f.visible_shadow=False; ANIM.append((f,lambda t:setattr(f,'scale',(.8+3*(t-h),)*3 if 0<=t-h<.07 else (.0001,)*3))); puffs((-1.4,0,.6),h+.05,40,3.4,1.8,seed=8,size=(.2,.6),cols=('#5a5048','#776a5c','#8f8068'),life=(1.2,2.4))
    return lambda t:aim(s.camera,hit_cam(t)+shake(t,.7*math.exp(-(t-h)*3.2) if t>h else .03,14),V((-.55,.2,1.95)),32,.02)
def s15b():  # it takes hold. Nobody speaks for a while
    s=peel({**FIRE,'fogd':150,'sky_top':'#6a7698','sky_hor':'#efb48a'},3,clear=(-4,4,0,60)); J=tank(0,0,pi,0,stow=False,hatch=True,col='#5c5a38'); J['turret'].rotation_euler=(0,0,-.32)
    flames((.34,-.02,2.55),.85,2.3,40,2,.0,grow=1.5); flames((0,1.9,1.9),1.4,2.2,44,3,-.6,grow=1.8); flames((-1.35,-.2,1.2),.6,1.2,18,5,-.8,grow=.8)
    column((.2,1.4,2.8),30,2.3,34,4,lean=(.3,.1),speed=.15,fire=False); rd=random.Random(9)
    for i in range(16): o=ico(.035,mat('#ffb04a',1.1),None,sub=1); ANIM.append((o,lambda t,o=o,i=i:setattr(o,'location',(math.sin(i*7+t)*1.7+i*.15-1,-1.4+math.cos(i*3)*1.5,2+(i*.7+t*1.9)%5))))
    return lambda t:aim(s.camera,V((-6.0,-8.0,1.8)).lerp(V((-3.0,-5.4,3.7)),ease(t/4.6))+shake(t,.02,1.5),V((0,.2,1.95)).lerp(V((.2,.0,2.75)),ease(t/4.6)),33,.02)
def s17():   # the paperwork: one line that is not there
    s=reset(dict(sun=(-.6,.35,.55),sunc='#ffd9a0',sunp=2.7,amb_up='#8f86a0',amb_dn='#6a5450',fog='#2a2030',fogd=0,sky_top='#2a2433',sky_hor='#4a3a40',sky_bot='#2a2030',ao=.08)); W=mat('#7a4f34'); 
    for i in range(9): box((.42,6,.1),mat(('#7a4f34','#83563a','#724a31')[i%3]),None,(-1.7+i*.425,0,-.05))
    P,P2,G=mat('#f4ecd6'),mat('#e9dfc4'),mat('#5f584e'); rd=random.Random(4)
    for x,y,r,z in ((-.42,.38,.16,.004),(.5,.30,-.12,.010),(0,0,.03,.018)):
        e=empty('sheet',None,(x,y,z),(0,0,r)); box((.78,1.06,.006),P if z>.015 else P2,e); Q=[]
        for j in range(17):
            yy=.44-j*.054; xx=-.31
            if j==1 : continue
            if z>.015 and j in (8,9,10): continue
            while xx<.27: w=rd.uniform(.012,.045); (Q.append(((xx+w,yy,.0045),(w,0,0),(0,.0085,0))) if xx+2*w<.32 else None); xx+=2*w+.016
        quads(Q,G,e)
    tube((.24,-.16,.045),(.52,.02,.045),.016,.016,mat('#c9973a'),None,6); tube((.24,-.16,.045),(.215,-.176,.045),.016,.003,mat('#e6cda0'),None,6)
    d=empty('tags',None,(-.40,-.36,.03)); [disc(d,(k*.05,-.02*k,.006*k),(0,.0,1),.052,mat('#b9bcc0'),12) for k in (0,1)]; 
    for i in range(18): a=2*pi*i/18; ico(.0085,mat('#a4a7ab'),d,(-.13+.13*math.cos(a),.10*math.sin(a),.0),1)
    return lambda t:aim(s.camera,V((.05-.03*t,-.62+.10*t,1.15-.16*t)),V((0,.10-.045*t,0)),36,.03)
def ambulance(col='#6b6a3d'):
    a=empty('ambulance'); O,K=mat(col),mat('#241f22'); box((2.0,3.1,1.65),O,a,(0,-.55,1.62)); box((1.9,1.25,.9),O,a,(0,1.35,1.55),(0,0,0),.9); box((1.45,1.3,.75),O,a,(0,2.2,1.12),(0,0,0),.88); quads([((sx*.44,1.99,1.72),(.36,0,0),(0,-.03,.24)) for sx in (1,-1)],K,a); quads([((x*.2,2.88,1.08),(.05,0,0),(0,-.03,.27)) for x in range(-2,3)],K,a); box((1.8,.12,.18),O,a,(0,3.0,.62))
    for sx in (1,-1):
        ico(.12,mat('#f4e6c0'),a,(sx*.72,2.86,1.18),1); box((.42,.9,.1),O,a,(sx*.86,2.2,1.0)); quads([((sx*1.005,-.55,1.7),(0,.62,0),(0,0,.62))],mat('#f3ead6'),a); quads([((sx*1.012,-.55,1.7),(0,.46,0),(0,0,.14)),((sx*1.012,-.55,1.7),(0,.14,0),(0,0,.46))],mat('#c0302c'),a)
        for y in (-1.3,2.2): w=empty('w',a,(sx*.9,y,.42)); tube((-.13,0,0),(.13,0,0),.42,.42,K,w,11); tube((sx*.12,0,0),(sx*.15,0,0),.22,.2,O,w,7); ANIM.append((w,lambda t,w=w:setattr(w,'rotation_euler',(-t*6.5/.42,0,0))))
    quads([((0,1.38,2.04),(.42,0,0),(0,.42,0))],mat('#f3ead6'),a); quads([((0,1.38,2.05),(.32,0,0),(0,.1,0)),((0,1.38,2.05),(.1,0,0),(0,.32,0))],mat('#c0302c'),a); return a
def s18():
    s=peel({**FIRE,'fogd':200,'sun':(-.55,-.55,.42),'sky_hor':'#f6b58a','sky_top':'#6f78a4'},4,clear=(-6,6,0,120)); J=tank(1.2,62,pi,0,stow=False,col='#4d4832'); flames((1.2,62,2.6),1.6,3,30,2); column((1.4,63,3),70,6,30,4,lean=(.22,0),fire=False)
    a=ambulance(); a.rotation_euler=(0,0,pi); ANIM.append((a,lambda t:(setattr(a,'location',V((-.35,27-6.5*t,0))+V((0,0,.03*noise.noise(V((t*5,2,1)))))),setattr(a,'rotation_euler',(.012*math.sin(t*7),.015*math.sin(t*5),pi)))))
    puffs((-.3,24,.1),.3,18,2.4,.8,seed=2,size=(.4,1.0),cols=('#c9a98a','#b89878')); puffs((-.3,17,.1),1.5,18,2.4,.8,seed=6,size=(.4,1.0),cols=('#c9a98a','#b89878'))
    return lambda t:aim(s.camera,V((-3.5,-3.2,1.3+.15*t)),V((.1,16-1.2*t,2.7)),31,.0)
def s19():
    s=peel(NIGHT,5,clear=(-6,6,0,120),trees=34); disc(None,(-22,190,60),(.18,-1,-.33),6.2,mat('#f3efdc',1.0,1,False),28)
    for i,(x,h) in enumerate(((-28,34),(9,44),(34,30))): column((x,150,-2),h,7,16,i+3,cols=('#2a2a44','#34324e','#3f3854'),lean=(.2,0),fire=True)
    for i in range(3): J=tank((-.1,.15,0)[i],14+i*14,pi,3.2,i); J['turret'].rotation_euler=(0,0,pi-.12*(i-1))
    for i,(x,t0) in enumerate(((-40,.35),(22,1.1),(-12,1.9),(44,2.6))): o=ico(9,mat('#ffb45c',1.0),None,(x,175,3),1,.2); o.visible_shadow=False; ANIM.append((o,lambda t,o=o,t0=t0:setattr(o,'scale',(1,1,.7) if 0<=t-t0<.10 or .16<t-t0<.20 else (.0001,)*3)))
    return lambda t:aim(s.camera,V((-3.4,-6.4-.25*t,1.5)),V((-.2,14,3.0)),30,.0)
def eiffel(loc,k=1.0,col='#8a6f6a'):
    e=empty('eiffel',None,loc); e.scale=(k,)*3; M=mat(col)
    P=[(0,62),(57,34),(115,19),(200,8.5),(276,4)]
    for sx in (1,-1):
        for sy in (1,-1):
            for (z0,w0),(z1,w1) in zip(P,P[1:]): tube((sx*w0,sy*w0,z0),(sx*w1,sy*w1,z1),(9.5 if z0<100 else 4.5)*(1-.25*(z0>0)),(7 if z0<57 else 4 if z0<200 else 2.5),M,e,4)
    for z,w in ((57,40),(115,23),(276,6.5)): box((2*w,2*w,7),M,e,(0,0,z))
    for i in range(4):
        a=i*pi/2; pts=[(46*math.cos(pi*j/8),44*math.sin(pi*j/8)+6) for j in range(9)]
        for (x0,z0),(x1,z1) in zip(pts,pts[1:]): R_=Matrix.Rotation(a,3,'Z'); tube(R_@V((x0,-46,z0)),R_@V((x1,-46,z1)),2,2,M,e,4)
    for z in (140,165,190,220,250): w=19-(z-115)*.092; box((2*w,2*w,2),M,e,(0,0,z))
    tube((0,0,276),(0,0,318),3,.8,M,e,5); return e
def s20():   # Paris, one lit window
    s=reset({**DUSK,'sun':(-.55,.5,.24),'fogd':900,'ao':1.0,'sky_top':'#4a5490','sky_hor':'#ffc48e'}); sun_disc(46,1500,.115,-.20); terrain(2400,20,1,60,('#7a6470','#84707a'),(0,900,-2),3); eiffel((60,760,0),.9); rd=random.Random(5); W=[mat(c) for c in ('#e0c8ac','#d3b79c','#e9d6ba','#c9ad96')]; Z=mat('#6d7390'); ZD=mat('#5a6080'); lit=[];dark=[]
    for r in range(9):
        x=-120-r*22
        while x<130+r*22:
            w=rd.uniform(13,22); y=52+r*46+rd.uniform(-3,3); h=rd.uniform(17,22)+(0 if r else -2); box((w-.3,14,h),rd.choice(W),None,(x+w/2,y,h/2)); loft([[(x+.1,y-7,h),(x+w-.4,y-7,h),(x+w-.4,y+7,h),(x+.1,y+7,h)],[(x+1.2,y-4.6,h+4.6),(x+w-1.5,y-4.6,h+4.6),(x+w-1.5,y+4.6,h+4.6),(x+1.2,y+4.6,h+4.6)]],Z if rd.random()<.6 else ZD)
            box((1,4,2.6),mat('#a9705c'),None,(x+rd.uniform(2,w-2),y,h+5.6))
            if r<4:
                for f in range(5):
                    for q in range(int(w/3)): (lit if rd.random()<.12 else dark).append(((x+1.8+q*3,y-7.06,2.6+f*3.6),(.62,0,0),(0,0,1.05)))
            x+=w+.0+(6 if rd.random()<.12 else 0)
    quads(dark,mat('#5d5a72')); quads(lit,mat('#ffd98a',1.05))
    # the hospital front, near: stone, big windows, a red cross flag
    H=mat('#ecd9bd'); box((46,14,20),H,None,(2,32,8)); box((47.4,15.2,.8),mat('#d6bd9f'),None,(2,32,18)); loft([[(-21,25,18.2),(25,25,18.2),(25,39,18.2),(-21,39,18.2)],[(-19,28,23),(23,28,23),(23,36,23),(-19,36,23)]],Z)
    D=[((-18+q*4.0,24.93,z),(.85,0,0),(0,0,1.45)) for q in range(11) for z in (3.2,8.4,13.8)]; L=D.pop(3*5+1); D2=[d for i,d in enumerate(D) if i%7==2]; quads([d for i,d in enumerate(D) if i%7!=2],mat('#5d5a72')); quads([L]+D2,mat('#ffd98a',1.08)); quads([(V(d[0])+V((0,-.06,-1.6)),(1.1,0,0),(0,0,.14)) for d in D+[L]],mat('#d6bd9f')); quads([(V(d[0])+V((0,-.05,0)),(.05,0,0),(0,0,1.45)) for d in D+[L]]+[(V(d[0])+V((0,-.05,.35)),(.85,0,0),(0,0,.05)) for d in D+[L]],mat('#f1e4cc'))
    tube((9.5,24.6,11.2),(9.5,21.2,13.2),.09,.06,mat('#8a7a68'),None,5); f=empty('fl',None,(9.5,21.6,11.9)); quads([((0,-.0,0),(1.5,0,0),(0,0,1.05))],mat('#f7efe0'),f); quads([((0,-.02,0),(.85,0,0),(0,0,.24)),((0,-.02,0),(.24,0,0),(0,0,.85))],mat('#c0302c'),f); ANIM.append((f,lambda t:setattr(f,'rotation_euler',(.10*math.sin(t*2.2),0,.12*math.sin(t*1.7)))))
    return lambda t:aim(s.camera,V((-9+1.6*t,-30+5.5*t,24-2.6*t)),V((5.2-.5*t,30,15.2-1.05*t)),31,.0)
def star5(par,loc,r,m):
    st=[((r if i%2==0 else r*.42)*math.sin(pi*i/5),(r if i%2==0 else r*.42)*math.cos(pi*i/5)) for i in range(10)]; return obj('star',[loc]+[(loc[0]+a,loc[1],loc[2]+b) for a,b in st],[(0,i+1,(i+1)%10+1) for i in range(10)],m,None,par)
def purple_heart(par):
    G,P,W,G2=mat('#e2b04a'),mat('#5a2a86'),mat('#efe6f4'),mat('#f6d27a'); n=28
    def hp(k): return [(k*.92*16*math.sin(a)**3/17,k*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))/16) for a in [2*pi*i/n for i in range(n)]]
    loft([[(x,.10,z) for x,z in hp(1.0)],[(x,-.06,z) for x,z in hp(1.0)],[(x,-.11,z) for x,z in hp(.93)]],G,None,par); loft([[(x,-.10,z) for x,z in hp(.84)],[(x,-.135,z) for x,z in hp(.80)]],P,None,par)
    pr=[(-.22,-.52),(.20,-.52),(.24,-.36),(.10,-.26),(.09,-.17),(.18,-.14),(.20,-.06),(.18,-.02),(.21,.02),(.19,.06),(.27,.12),(.19,.21),(.19,.31),(.12,.42),(-.04,.47),(-.18,.40),(-.25,.26),(-.24,.10),(-.30,-.02),(-.33,-.16),(-.24,-.22),(-.16,-.28)]
    pr=[(-x*.86,z*.86+.02) for x,z in pr]; loft([[(x,-.12,z) for x,z in pr],[(x*.97,-.19,z*.97) for x,z in pr]],G2,None,par)
    loft([[(-.20,.03,.82),(.20,.03,.82),(.20,-.05,.82),(-.20,-.05,.82)],[(-.27,.03,1.12),(.27,.03,1.12),(.27,-.05,1.12),(-.27,-.05,1.12)]],G,None,par); loft([[(-.17,-.10,.98),(.17,-.10,.98),(.17,-.10,.80),(0,-.10,.62),(-.17,-.10,.80)],[(-.16,-.15,.97),(.16,-.15,.97),(.16,-.15,.80),(0,-.15,.64),(-.16,-.15,.80)]],mat('#f4efe6'),None,par)
    for z in (.80,.87): box((.30,.02,.028),mat('#b02a30'),par,(0,-.155,z))
    for x in (-.09,0,.09): star5(par,(x,-.157,.935),.03,mat('#b02a30'))
    q=.62; box((2*q,.05,1.1),P,par,(0,0,1.68)); [box((.10,.06,1.1),W,par,(sx*(q-.05),0,1.68)) for sx in (1,-1)]
def s21():   # in its case, on a hospital blanket; the window light crosses it
    s=reset(dict(sun=(-.55,-.70,.60),sunc='#ffdca6',sunp=2.9,amb_up='#a39ab4',amb_dn='#7a6468',fog='#8fa7b4',fogd=0,sky_top='#8fa7b4',sky_hor='#8fa7b4',sky_bot='#8fa7b4',ao=.4)); vs=terrain(14,26,.22,2.2,('#8297a4','#8fa3af','#778c99'),(0,.0,0),4); vs.rotation_euler=(pi/2,0,0); vs.location=(0,.55,.6)
    c=empty('case',None,(0,0,0),(0,.10,0)); K,Y=mat('#2f2438'),mat('#e9d9a8'); box((2.9,.5,4.5),K,c,(0,.32,.66)); box((2.62,.06,4.2),Y,c,(0,.08,.66)); 
    for lc,sz in (((-1.38,-.02,.66),(.14,.5,4.5)),((1.38,-.02,.66),(.14,.5,4.5)),((0,-.02,-1.52),(2.9,.5,.14)),((0,-.02,2.84),(2.9,.5,.14))): box(sz,K,c,lc)
    purple_heart(c)
    g=empty('win',None,(-3.2,-4.0,3.6)); 
    for i in range(-4,5): b=box((.16,.02,12),mat('#ffffff'),g,(i*1.5,0,0)); b.visible_camera=False
    ANIM.append((g,lambda t:setattr(g,'location',(-3.9+.75*t,-4.0,4.2))))
    return lambda t:aim(s.camera,V((-1.5+.42*t,-8.6+.45*t,1.6-.15*t)),(0,0,-.22),46,-.03)
def pier(s,yaw=0):
    box((44,420,6),mat('#a59684'),None,(-41,120,0)); quads([((-41,y,3.02),(21,0,0),(0,.08,0)) for y in range(-60,300,5)],mat('#8c7e6e'))
    for y in range(-20,220,24): tube((-21.5,y,3),(-21.5,y,4.1),.45,.38,mat('#3a3636'),None,8)
def gangway(a,b,w=2.2):
    a,b=V(a),V(b); d=b-a; n=int(d.length/1.0); L=d.length; e=empty('gw',None,a); e.rotation_mode='QUATERNION'; e.rotation_quaternion=d.to_track_quat('Y','Z'); box((w,L,.18),mat('#c9b48c'),e,(0,L/2,-.1)); [box((w,.07,.05),mat('#8a6f4c'),e,(0,i*.9,.02)) for i in range(int(L/.9))]
    for sx in (1,-1): tube((sx*w/2,0,1.05),(sx*w/2,L,1.05),.04,.04,mat('#e6dcc6'),e,4); [tube((sx*w/2,i*1.6,0),(sx*w/2,i*1.6,1.05),.03,.03,mat('#e6dcc6'),e,4) for i in range(int(L/1.6)+1)]
    return a,b
def boarder(i,hat='garrison'):
    J=fig(OD[i%2],PT[i%2],SK[i%4],HR[i%3],hat,hatcol=OD[i%2]); b=J['body']; o=tube((.30,-.42,.10),(.05,-.02,.86),.17,.16,mat(('#6e7050','#7d7d58')[i%2]),b,8); return J
def s22():   # up the gangway
    s=reset({**DUSK,'sun':(-.7,.25,.42),'fogd':1200,'ao':.5,'sunp':2.9,'amb_up':'#a7a2c8','sky_hor':'#ffcf9c'}); sea(2600,40,.8,30,loc=(0,900,-3)); liner(men=300); pier(s); a,b=gangway((-31,24,3.05),(-17.9,48,14.2)); d=(b-a); L=d.length; d=d/L
    for i in range(9):
        J=boarder(i); yaw=math.atan2(-d.x,d.y); s0=-9+i*3.0
        def path(t,s0=s0): q=s0+1.25*t; return a+d*q if q>0 else a+V((d.x*q*.55,d.y*q,0))
        march(J,path,4.6,i*1.9); J['root'].rotation_euler=(0,0,yaw); pose(J,armR=(1.9,0,-.2)); 
        def hold(t,J=J): pose(J,armR=(.9,0,.1),foreR=1.9)
        ANIM.append((J['armR'],hold))
    for i,(x,y) in enumerate(((-37,18),(-36,21.5),(-40,24),(-38.6,15))): J=boarder(i+2); J['root'].location=(x,y,3); J['root'].rotation_euler=(0,0,-.9+.3*i); 
    gulls((-34,60,24),4,sp=(-1.5,2,0)); return lambda t:aim(s.camera,V((-36.5+.35*t,9.5+.9*t,4.6+.25*t)),V((-23.5,40,10.6+.5*t)),30,.0)
def s23():   # tilt up the side: three funnels
    s=reset({**DUSK,'sun':(-.75,.10,.40),'fogd':1500,'ao':1.2,'sunp':2.9,'amb_up':'#a7a2c8','sky_hor':'#ffcf9c'}); sea(2600,40,.8,30,loc=(0,900,-3)); liner(men=600); pier(s); gulls((-30,66,34),5,sp=(2,1,.4)); k=lambda t:ease((t+.1)/2.3)
    for i in range(7): J=boarder(i); J['root'].location=(-47+i*2.6+(i%2),128+(i*5%7),3); J['root'].rotation_euler=(0,0,-2.2+.2*(i%3)); pose(J,head=.35)
    return lambda t:aim(s.camera,V((-60,158-3*t,5+3*k(t))),V((-34,80,2)).lerp(V((-6,30,40)),k(t)),25,.0)
def s24(): s=reset(SEA); sea(); ship(-6,20,-.80,18,700); [cloud(120+i*22,i,None,(-1500+i*620,3000+150*(i%2),330+70*(i%3)),n=5) for i in range(6)]; return lambda t:sail_cam(s,t+.4)
def s24b():  # same framing, turned round
    s=reset({**DUSK,'sun':(.55,-.35,.34),'amb_up':'#b0a4cc','sky_top':'#5a5a96','fogd':5200}); sea(cols=('#7a7aa0','#8a85a8','#706f98')); sun_disc(210,4200,.085,.16); ship(16,44,pi-.80,18,1100); [cloud(120+i*22,i,None,(-1500+i*620,3200+150*(i%2),430+70*(i%3)),mat('#f2a184'),n=5) for i in range(6)]; return lambda t:sail_cam(s,t+.4)
def s25():
    s=peel({**DAWN,'fogd':170,'sun':(-.55,-.45,.34),'sky_top':'#8a93bd','sky_hor':'#ffd3a6'},3,clear=(-4,4,0,60)); J=sherman(burnt=True,stow=False,hatch=True); put(J,0,0,pi); J['turret'].rotation_euler=(0,0,-.32); J['gun'].rotation_euler=(-.10,0,0); quads([((0,0,.015),(2.1,0,0),(0,3.6,0))],mat('#3f3833'));
    return lambda t:aim(s.camera,V((-3.9-.35*t,-10.2-1.1*t,1.55+.4*t)),V((-.15,0,1.95)),33,.0)
def s26():
    s=reset({**SEA,'sun':(.55,.62,.42),'sunc':'#ffd9a2','fogd':1900,'ao':.35,'sky_top':'#5f93cc','sky_hor':'#ffd9ac','fog':'#f6cfa6'}); sea(2600,60,1.0,18,loc=(0,-900,-24)); sk=skyline(0,3,cols=('#b0a3ae','#a599a8','#bcadb2'),tower=70); sk.location=(0,-760,-24); sk.rotation_euler=(0,0,pi); ANIM.append((sk,lambda t:setattr(sk,'location',(-6*t,-760+22*t,-24))))
    e=empty('him',None,(.10,0,1.12)); b,h=bust(e,shirt='#a89868',tie='#5a5236',coat='#6d6540',hat=None,chev=0,skin=SK[0],hair=HR[0]); helmet(h,'overseas',.285,1.12,'#6d6540'); ANIM.append((h,lambda t:setattr(h,'rotation_euler',(.02,0,.95-.95*ease((t-.15)/1.0))))); ANIM.append((b,lambda t:setattr(b,'location',(0,0,.006*math.sin(t*2)))))
    for z,r in ((.98,.05),(.62,.025),(.3,.025)): tube((-6,-.75,z),(6,-.75,z),r,r,mat('#8a5a34') if z>.9 else mat('#d9d4c8'),None,6)
    for x in range(-5,6): tube((x*1.3+.4,-.75,0),(x*1.3+.4,-.75,.98),.035,.035,mat('#d9d4c8'),None,5)
    gulls((-4,-22,3.2),4,sp=(1.6,0,.1)); return lambda t:aim(s.camera,V((.42-.10*t,2.75-.10*t,1.45)),(0,0,1.37),42,-.01)
COUNT_SHOTS=()
LABELS=[(0,2.1,['TRUE STORY'],285),(4.25,6.0,['RALPH LESTER DAVIS','CO. C, 31ST TANK BATTALION'],1465),(18.75,20.7,['7TH ARMORED DIVISION','AUGUST TO OCTOBER 1944'],285),(29.1,32.4,['OCTOBER 28, 1944','NEAR LIESSEL, HOLLAND'],285),(72.75,74.9,['RALPH LESTER DAVIS','U.S. ARMY, 1942 - 1945'],1465)]
SOURCE=(72.9,'SOURCE: NATIONAL PURPLE HEART HONOR MISSION')
HITS=[(HIT1,3)]
FLASHES=[(HIT1,.1)]
INSERTS=[(14.75,17.15,'number',dict(to=11993,label='SOLDIERS ON BOARD'))]
