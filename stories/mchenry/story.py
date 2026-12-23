"""McHenry: the reference story. Copy this file's structure for a new one."""
import random
from lp import *
SLUG='mchenry'; FPS=30; END=50.4
MIN_LEN=45  # older, shorter story: leave this line out of new ones
VOICE='am_michael'; SPEED=1.08
# (shot, text, gap_after)
L=[
("s01","This bomber is about to lose its wing.",0.12),
("s01","And the pilot won't let go.",0.45),
("s02","October, 1943. Seven American bombers cross into Burma.",0.25),
("s03","Flying one of them: Lieutenant William McHenry.",0.2),
("s04","Back home in New York, his wife is eight months pregnant.",0.4),
("s05","Then, he's hit.",0.55),
("s05","He drops out of formation. Losing altitude. Alone.",0.2),
("s06","And the enemy fighters turn on him.",0.45),
("s07","The plane is burning. But McHenry holds it steady.",0.25),
("s07","Because every second he holds on, somebody gets out.",0.35),
("s08","One.",0.32),("s08","Two.",0.32),("s08","Three.",0.32),("s08","Four.",0.32),("s08","Five.",0.36),("s08","Six.",0.6),
("s09","Then, the wing tears off.",1.9),
("s10","McHenry, and two of his crew, never made it out.",0.6),
("s11","His daughter was born after he died.",0.25),
("s11","She never met him. But she was handed his medals.",0.5),
("s12","Six men got out of that plane.",0.2),
("s12","Because one man wouldn't let go.",0.5),
]
# shot: (abs start, abs end)
T={'s01':(0,3.9),'s02':(3.9,6.6),'s02b':(6.6,9.2),'s03':(9.2,12.07),'s04':(12.07,15.6),'s05':(15.6,17.3),'s05b':(17.3,20.6),'s06':(20.6,22.7),
   's07':(22.7,26.0),'s07b':(26.0,29.3),'s08':(29.3,34.5),'s09':(34.5,37.6),'s10':(37.6,40.8),'s11':(40.8,42.9),'s11b':(42.9,46.2),'s12':(46.2,48.1),'s12b':(48.1,50.4)}
DAY=dict(sun=(.55,.35,.75),sunc='#fff0d2',sunp=2.7,amb_up='#a9c2e8',amb_dn='#8a7a86',fog='#f3cfae',fogd=900,sky_top='#3f86cf',sky_hor='#fbdcb6',sky_bot='#f3cfae')
FIRE=dict(sun=(.7,-.25,.45),sunc='#ffbd88',sunp=3.4,amb_up='#a09ac8',amb_dn='#8a5160',fog='#e8855a',fogd=520,sky_top='#2c3566',sky_hor='#f2925a',sky_bot='#d9684a')
def cloudfield(par,seed,n,x,y,z,r,m=None,gap=0):
    rd=random.Random(seed); L=[]
    for i in range(n):
        px=rd.uniform(*x); 
        if gap and abs(px)<gap: px=math.copysign(gap+rd.uniform(0,40),px or 1)
        L.append(cloud(rd.uniform(*r),seed*50+i,par,(px,rd.uniform(*y),rd.uniform(*z)),m))
    return L
def drift(L,speed,y0,y1):
    B=[Vector_y.location.y for Vector_y in L]
    far=y0 if abs(y0)>abs(y1) else y1
    def fn(t,c,b): c.location.y=y=y0+((b-y0)-speed*t)%(y1-y0); c.scale=(max(.001,min(1,abs(y-far)/70)),)*3
    for c,b in zip(L,B): ANIM.append((c,lambda t,c=c,b=b:fn(t,c,b)))
def mv(o,sp): y=o.location.y; ANIM.append((o,lambda t:setattr(o.location,'y',y-sp*t)))
def bob(o,base=(0,0,0),a=.25,seed=0,rot=.02,yaw=0):
    ANIM.append((o,lambda t:(setattr(o,'location',V(base)+shake(t+seed*7,a,.6)),setattr(o,'rotation_euler',(noise.noise(V((t*.7,seed,1)))*rot,noise.noise(V((t*.6,seed,5)))*rot*2,yaw)))))
def chase_burning(cam,t):  # shared framing of the hook and the loop
    aim(cam,V((-13.5+t*.8,38-t*2.6,3.4-t*.5))+shake(t,.4),V((-2.2,0,-2.6))+shake(t+3,.3),36,-.16+.03*t)
def burning(seed=3,rough=1.0,size=1.0,left=(-3.6,-.2,.4)):
    r,w=b24(); Trail(w['L'],left,26,40,1.0*size,27,seed=seed); Trail(w['L'],(-7.4,-.2,.5),12,16,.55*size,27,seed=seed+4)
    ANIM.append((w['L'],lambda t:setattr(w['L'],'rotation_euler',(0,.035*rough*math.sin(t*19)+.02*math.sin(t*31),0)))); return r,w
def s01():
    s=reset(FIRE); r,w=burning(); bob(r,a=.5,rot=.06)
    drift(cloudfield(None,2,30,(-150,150),(-260,60),(-60,22),(9,20),mat('#ffd9b8'),45),75,-280,70)
    mv(terrain(1400,34,34,150,('#f0a878','#e89a72','#f7bb8c'),(0,-300,-85),3),45)
    return lambda t:chase_burning(s.camera,t)
def s02():
    s=reset({**DAY,'sun':(-.6,.35,.6),'fogd':2400}); riv=lambda y:55*math.sin(y/170)+25*math.sin(y/61)
    ter=terrain(1700,84,60,190,('#3f6b3a','#4b7a3f','#5b8a45','#38603a','#5fa3b5'),(0,0,-170),5,riv)
    ANIM.append((ter,lambda t:setattr(ter.location,'y',250-70*t)))
    for i,(x,y) in enumerate(((0,0),(-21,-17),(21,-17),(-42,-34),(42,-34),(-12,-46),(14,-60))):
        p,_=b24(); bob(p,(x*.72,y,i%3*2-2),.5,i)
    drift(cloudfield(None,9,18,(-190,190),(-250,800),(-105,-60),(9,18)),70,-260,810)
    return lambda t:aim(s.camera,(6,-92+3*t,64-2*t),(0,-20+3*t,-14),36,.10-.03*t)
def s02b():
    s=reset({**DAY,'sun':(.7,.5,.5)})
    for i,(x,y,z) in enumerate(((0,0,0),(17,-19,1.5),(-19,-21,2.5),(33,-40,3),(-37,-44,5),(8,-58,7),(-14,-74,9))):
        p,_=b24(); bob(p,(x,y,z),.35,i)
    drift(cloudfield(None,4,40,(-150,150),(-420,60),(-62,-24),(10,24),None,30),60,-430,60)
    return lambda t:aim(s.camera,V((17-1.6*t,43-2.2*t,14-.8*t))+shake(t,.12,2),(-1.0,-9,-3.5),36,.06)
def cockpit(look,fire=False,calm=False):
    s=reset(look); plane=empty('plane'); OD,IN,DK,LE,SK=mat('#5d5c36'),mat('#4b5540'),mat('#26282a'),mat('#6b4424'),mat('#dca57e')
    if True: # pilot, facing +Y
        p=empty('McHenry',plane,(0,0,0)); body=empty('body',p)
        loft([ring_z(-.75,.30,.2),ring_z(-.2,.35,.22),ring_z(.12,.38,.2),ring_z(.24,.24,.15)],LE,None,body)
        loft([ring_z(.13,.2,.17,9),ring_z(.25,.22,.2,9),ring_z(.33,.15,.14,9)],mat('#d9c39a'),None,body)
        box((.13,.02,.5),mat('#f0dfae'),body,(0,.205,-.12)); 
        for x in (-.19,.19): box((.07,.02,.62),mat('#cfc49c'),body,(x,.2,-.16),(0,-x*.4,0))
        hd=empty('head',body,(0,.02,.33)); tube((0,0,-.12),(0,.01,.06),.085,.08,SK,hd,7)
        loft([ring_z(-.02,.07,.09,10),ring_z(.05,.125,.14,10),ring_z(.16,.15,.165,10),ring_z(.28,.15,.165,10),ring_z(.36,.12,.14,10)],SK,None,hd)
        # leather helmet, headset, goggles
        loft([[(x*1.12,y*1.1-.03 if y>0 else y*1.12-.02,z) for x,y,z in ring_z(zz,w,d,10)] for zz,w,d in ((.255,.152,.16),(.34,.148,.158),(.42,.11,.12),(.455,.04,.05))],mat('#59371d'),None,hd)
        for x in (-1,1):
            box((.05,.17,.27),mat('#59371d'),hd,(x*.148,-.045,.16)); tube((x*.15,-.02,.17),(x*.205,-.02,.17),.062,.055,DK,hd,8)
            box((.115,.035,.075),mat('#9a7b44'),hd,(x*.066,.168,.325),(.25,0,-x*.22)); box((.085,.036,.05),mat('#bfe0e6'),hd,(x*.066,.174,.325),(.25,0,-x*.22))
            box((.046,.012,.024),mat('#f4efe6'),hd,(x*.058,.158,.192),(0,0,-x*.25)); box((.021,.014,.024),mat('#2b2018'),hd,(x*.056,.161,.192),(0,0,-x*.25))
            brow=box((.062,.02,.015),mat('#3d2817'),hd,(x*.06,.163,.226),(0,(0 if calm else x*.28),-x*.25))
        box((.036,.06,.075),mat('#d2966e'),hd,(0,.17,.145),(.3,0,0),.6); box((.07,.012,.013),mat('#9c5a48'),hd,(0,.153,.078))
        tube((-.13,.03,.05),(.13,.03,.05),.012,.012,mat('#3e2613'),hd,4)
    yk=empty('yoke',plane,(0,.52,-.27)); tube((0,.1,-.55),(0,.0,0),.035,.035,DK,yk,6)
    pts=[(-.2,0,.17),(-.235,0,.05),(-.15,0,-.07),(0,0,-.02),(.15,0,-.07),(.235,0,.05),(.2,0,.17)]
    for a,b in zip(pts,pts[1:]): tube(a,b,.024,.024,DK,yk,6)
    ico(.05,mat('#8d8f86'),yk,(0,.01,-.02),1)
    for x in (-1,1):
        tube((x*.36,0,.08),(x*.43,.24,-.24),.105,.085,LE,plane,7); ico(.09,LE,plane,(x*.43,.24,-.24),1); tube((x*.43,.24,-.24),(x*.24,.49,-.17),.082,.058,LE,plane,7)
        for k in range(4): box((.05,.09,.033),mat('#7c5632'),plane,(x*.228,.545,-.215+k*.034),(0,0,x*.15))
        box((.075,.08,.13),mat('#7c5632'),plane,(x*.235,.50,-.165))
    # seat, bulkhead, side windows (sky shows through)
    box((.7,.12,1.1),mat('#3c4433'),plane,(0,-.3,-.3)); box((.34,.1,.2),mat('#3c4433'),plane,(0,-.3,.38))
    box((4.5,.1,2.3),IN,plane,(0,-1.5,-1.25)); box((4.5,4,.1),DK,plane,(0,-.3,-1.3)); box((3.2,.1,.5),IN,plane,(0,-1.5,1.02)); 
    for x in (-1.25,-.45,.45,1.25): box((.12,.1,1.2),IN,plane,(x,-1.5,.3))
    for x in (-1,1):
        box((.1,3,1.5),IN,plane,(x*1.0,-.2,-1.0)); box((.1,3,.14),IN,plane,(x*.86,-.2,.86))
        for y in (-1.3,-.35,.75): tube((x*1.0,y,-.3),(x*.86,y,.86),.045,.045,IN,plane,4)
    box((2,3,.08),IN,plane,(0,-.2,.95))
    # windshield frame in the foreground
    for x in (-.62,.62): tube((x*1.18,1.15,-.42),(x*.95,.95,.9),.04,.04,OD,plane,4)
    box((2.2,.35,.1),DK,plane,(0,1.05,-.56),(.35,0,0)); 
    for i in range(5): disc(plane,(-.5+i*.25,1.22,-.5),(0,1,.5),.05,mat('#c9c3a4'),8)
    if fire:
        so=rim_socket(); ANIM.append((so,lambda t:setattr(so,'default_value',.85+.5*noise.noise(V((t*9,0,0)))+.18*math.sin(t*23))))
    return s,plane,body,hd,yk
def s03():
    s,pl,b,h,y=cockpit({**DAY,'sun':(-.55,.85,.12),'fogd':300,'sunp':2.7,'amb_up':'#a9bcdc','amb_dn':'#7b6f78'},calm=True)
    drift(cloudfield(None,8,16,(-90,90),(-160,-20),(-26,12),(8,16)),26,-170,-14)
    ANIM.append((h,lambda t:setattr(h,'rotation_euler',(.03*math.sin(t*1.3),0,.42-.5*ease((t-.7)/1.0)))))
    ANIM.append((y,lambda t:setattr(y,'rotation_euler',(0,.05*math.sin(t*1.7),0))))
    return lambda t:aim(s.camera,V((-.50+.13*t,2.45-.17*t,.30))+shake(t,.012,2),(0,0,.12),44,.03)
def s07():
    s,pl,b,h,y=cockpit({**FIRE,'sun':(-.45,.85,.12),'sunc':'#ffc79a','sunp':1.7,'fogd':200,'amb_up':'#6d6a94','amb_dn':'#54303a','rim':dict(dir=(.95,.3,.05),col='#ff6a1c')},fire=True)
    drift(cloudfield(None,8,16,(-90,90),(-160,-20),(-30,14),(8,16),mat('#e8a07c')),50,-170,-14)
    for i,x in enumerate((3.4,4.4)): Trail(None,(x,1,-.1),22,16,.6,16,seed=11+i)
    ANIM.append((h,lambda t:(setattr(h,'rotation_euler',(-.06+.05*noise.noise(V((t*5,0,0))),.05*noise.noise(V((t*4,3,0))),-.55*ease((t-.35)/.35)*(1-ease((t-1.25)/.4)))))))
    ANIM.append((y,lambda t:setattr(y,'rotation_euler',(0,.12*math.sin(t*6)+.05*math.sin(t*17),0))))
    ANIM.append((pl,lambda t:setattr(pl,'rotation_euler',(0,.05*noise.noise(V((t*2,0,5))),0))))
    return lambda t:aim(s.camera,V((.40-.10*t,2.42-.15*t,.24))+shake(t,.06,11),V((0,0,.13))+shake(t+5,.03,11),44,-.06)
def s12b():
    s,pl,b,h,y=cockpit({**FIRE,'sun':(.5,.85,.10),'sunc':'#ffcf96','sunp':2.9,'fogd':260,'sky_hor':'#ffc07a','sky_top':'#6a6aa6','fog':'#ffb87a','amb_up':'#8f86b0','amb_dn':'#6b4450'},calm=False)
    drift(cloudfield(None,18,16,(-90,90),(-160,-20),(-30,14),(8,16),mat('#ffd2a4')),24,-170,-14)
    ANIM.append((h,lambda t:setattr(h,'rotation_euler',(-.05+.02*math.sin(t*2),0,.04*math.sin(t)))))
    return lambda t:aim(s.camera,(.05,2.35-.30*t,.05+.05*t),(0,.1,-.03+.09*t),44,0)
NIGHT=dict(sun=(-.5,-.6,.6),sunc='#8fa8e0',sunp=.8,amb_up='#3b4a86',amb_dn='#1d2140',fog='#28335f',fogd=70,sky_top='#0d1433',sky_hor='#3b4680',sky_bot='#28335f')
def star5(par,loc,r,m,axis='y'):
    st=[((r if i%2==0 else r*.42)*math.sin(pi*i/5),(r if i%2==0 else r*.42)*math.cos(pi*i/5)) for i in range(10)]
    vs=[loc]+[(loc[0]+a,loc[1],loc[2]+b) for a,b in st]; return obj('star',vs,[(0,i+1,(i+1)%10+1) for i in range(10)],m,None,par)
def flag_service(par,loc,col,k=1):
    x,y,z=loc; q=lambda w,h,dy,m:obj('banner',[(x-w,y+dy,z-h),(x+w,y+dy,z-h),(x+w,y+dy,z+h),(x-w,y+dy,z+h)],[(0,1,2,3)],m,None,par)
    q(.17*k,.27*k,0,mat('#a02025',.75)); q(.11*k,.2*k,-.01,mat('#ded6c2',.95)); star5(par,(x,y-.02,z),.085*k,mat(col,.9))
def s04():
    s=reset({**NIGHT,'rim':dict(dir=(-.8,-.35,.5),col='#ffb45e',p=1.0,only=('#5b3b58','#c98f68','#4a2a1c'))}); W,W2,R=mat('#8f9ac0'),mat('#c6cde6'),mat('#4b3a4a'); G=mat('#ffcf7a',1.05)
    terrain(80,30,.5,14,('#3c4f3f','#46573f','#5a5338'),(0,0,-.25),2)
    # wall with window opening x[-1.05,1.05] z[1.0,3.3] at y=0 ; camera on -Y side
    for sz,lc in (((3.0,.3,4.6),(-2.55,0,2.3)),((3.0,.3,4.6),(2.55,0,2.3)),((2.1,.3,1.0),(0,0,.5)),((2.1,.3,1.3),(0,0,3.95))): box(sz,W,None,lc)
    for z in [i*.38+.2 for i in range(12)]:
        for x0,x1 in ((-4.05,-1.2),(1.2,4.05)): box((x1-x0,.05,.05),mat('#7a86b0'),None,((x0+x1)/2,-.17,z))
    loft([[(-4.6,-.9,4.45),(4.6,-.9,4.45),(4.6,5,4.45),(-4.6,5,4.45)],[(-3.8,1.8,7),(3.8,1.8,7),(3.8,2.2,7),(-3.8,2.2,7)]],R)
    box((.9,.9,2.6),mat('#7d4a45'),None,(2.6,2.4,6.9))
    for lc,sz in (((-1.13,-.18,2.15),(.16,.12,2.5)),((1.13,-.18,2.15),(.16,.12,2.5)),((0,-.18,.93),(2.5,.24,.14)),((0,-.18,3.37),(2.42,.12,.16)),((0,-.05,2.55),(2.1,.06,.06)),((0,-.05,2.15),(.05,.06,2.3))): box(sz,W2,None,lc)
    box((6,.1,5),mat('#e8b063',.9),None,(0,3,2.4)); box((6,3,.1),mat('#a8703a',.6),None,(0,1.5,.6))
    box((.7,.05,.9),mat('#6b4326',.6),None,(-.75,2.9,2.5)); box((.56,.05,.76),mat('#d9c9a0',.8),None,(-.75,2.86,2.5))
    p=person('#5b3b58','#5b3b58','#c98f68','#4a2a1c',1.66,'#5b3b58',True,loc=(.25,1.0,.72),rot=1.35)
    arm(p,(-.22,0,1.38),(-.27,.05,1.14),(-.1,.27,1.05),mat('#5b3b58'),mat('#c98f68')); arm(p,(.22,0,1.38),(.28,.05,1.14),(.1,.27,1.12),mat('#5b3b58'),mat('#c98f68'))
    ANIM.append((p,lambda t:setattr(p,'rotation_euler',(.02*math.sin(t*1.2),0,1.35))))
    flag_service(None,(-.62,-.09,1.75),'#2447a8',1.35)
    tree((-4.6,-1.5,0),6.5,4,('#a4552a','#c06a2c','#8a4326')); tree((5.4,3,0),8,6,('#8a4326','#a4552a'))
    for i,x in enumerate((-3,-2.2,-1.5,1.6,2.4,3.1)): ico(.5,mat('#33503c'),None,(x,-.7,.28),1,.15,seed=i)
    rd=random.Random(1)
    for i in range(14):
        lf=box((.13,.09,.01),mat(rd.choice(('#d9782f','#c65a26','#e09a3c'))),None); a,b,c=rd.uniform(-2.8,2.8),rd.uniform(-3,-.8),rd.random()
        ANIM.append((lf,lambda t,lf=lf,a=a,b=b,c=c:(setattr(lf,'location',(a+.5*math.sin(t*1.5+c*9)-.3*t,b,5-((t*.16+c)%1)*5)),setattr(lf,'rotation_euler',(t*2+c*5,t*1.4,c*6)))))
    for i in range(40): a=rd.uniform(-1.3,1.3); e=rd.uniform(.18,.8); ico(.35,mat('#cfd8ff',.9,1,False),None,(300*math.sin(a)*math.cos(e),300*math.cos(a)*math.cos(e),300*math.sin(e)),1)
    return lambda t:aim(s.camera,(-.8+.16*t,-8.0+.85*t,1.75),(0.0,0,1.95-.03*t),42)
def burst(loc,t0,r,seed,par=None,cols=('#fff2b0','#ffb52e','#ff6a1a'),n=9):
    rd=random.Random(seed)
    for i in range(n):
        dr=V((rd.gauss(0,1),rd.gauss(0,1),rd.gauss(0,1))).normalized(); m=mat(rd.choice(cols),1.15) if i<n*.6 else mat('#3a3436'); o=ico(1,m,par,sub=1,jit=.2,seed=i+seed*7); f=i<n*.6; o.visible_shadow=False
        def fn(t,o=o,dr=dr,f=f,q=rd.uniform(.7,1.2)):
            a=(t-t0)/(.42 if f else 1.0)
            if a<0 or a>1: o.scale=(.0001,)*3; return
            o.location=V(loc)+dr*r*out(a)*q*(1 if f else 1.5)+(V((0,-26*(t-t0),3*(t-t0))) if par and not f else V()); o.scale=(r*(.62 if f else .30)*(math.sin(pi*min(1,.25+a*.75))),)*3
        ANIM.append((o,fn))
def debris(par,loc,t0,seed,n=10,sp=14,back=22,sz=.5):
    rd=random.Random(seed)
    for i in range(n):
        o=box((sz*rd.uniform(.5,1.6),sz*rd.uniform(.4,1),.06),mat(rd.choice(('#6b6a3d','#8f969b','#3a3c30'))),par); d=V((rd.uniform(-1,1),rd.uniform(-1,.3),rd.uniform(-.3,1)))*sp; w=rd.uniform(5,14)
        ANIM.append((o,lambda t,o=o,d=d,w=w:(setattr(o,'location',V(loc)+(d+V((0,-back,0)))*max(0,t-t0)+V((0,0,-5))*max(0,t-t0)**2),setattr(o,'rotation_euler',(w*t,w*.6*t,0)),setattr(o,'scale',(1,1,1) if t>t0 else (.0001,)*3))))
def tracers(a,b,t0,t1,n,seed,spread=2,ln=5,speed=150):
    rd=random.Random(seed)
    for i in range(n):
        ts=t0+(t1-t0)*i/n; A=V(a(ts)) if callable(a) else V(a); B=V(b)+V([rd.uniform(-spread,spread) for _ in range(3)]); d=(B-A); L=d.length; d.normalize()
        o=box((.13,ln,.13),mat('#ffe27a',1.2),None); o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Y','Z'); o.visible_shadow=False
        ANIM.append((o,lambda t,o=o,A=A,d=d,L=L,ts=ts:(setattr(o,'location',A+d*speed*max(0,t-ts)),setattr(o,'scale',(1,1,1) if 0<(t-ts)*speed<L*1.5 else (.0001,)*3))))
def s05():
    s=reset({**DAY,'sun':(-.55,.4,.6)}); r,w=b24(); h=.95
    ANIM.append((r,lambda t:(setattr(r,'location',V((0,0,-2.6*out((t-h)/.9) if t>h else 0))+(shake(t,1.2,8)*math.exp(-(t-h)*1.5) if t>h else V())),setattr(r,'rotation_euler',(.0,-.34*out((t-h)/.8) if t>h else 0,0)))))
    burst((-4.6,2.6,1.6),h,3.4,5,r,n=15); debris(r,(-4.6,2,1.6),h,4,16); Trail(w['L'],(-3.6,-.2,.4),22,30,.9,27,seed=6,on=lambda t:ease((t-h)/.25))
    burst((9,-9,6),.12,2.4,8,None,('#5a5254','#ffb52e'),8); burst((-15,-22,8),.5,3,9,None,('#5a5254','#ffb52e'),8)
    for i,(x,y,z) in enumerate(((19,-20,3),(-24,-32,6),(36,-44,6))): p,_=b24(); bob(p,(x,y,z),.3,i)
    drift(cloudfield(None,4,24,(-150,150),(-420,60),(-52,-18),(10,24)),70,-430,60)
    return lambda t:aim(s.camera,V((-11,23-1.0*t,4.5))+shake(t,1.7*math.exp(-(t-h)*2.6) if t>h else .08,14),V((-2,0,.4)),34,-.05-.1*ease((t-h)/.4))
def s05b():
    s=reset({**FIRE,'sun':(-.6,.45,.55),'sunp':2.8,'sunc':'#ffd3a0','fog':'#f0a878','sky_hor':'#f8c08c','sky_top':'#4a5f9c','fogd':420})
    r,w=burning(6,size=.85); ANIM.append((r,lambda t:(setattr(r,'location',V((-1.0*t,-3.5*t,-1.7*t-.5*t*t))+shake(t,.5,3)),setattr(r,'rotation_euler',(-.05-.02*t,-.10-.035*t,0)))))
    for i,(x,y,z) in enumerate(((10,16,13),(27,1,15),(-9,-2,16),(42,-16,17),(-27,-18,18),(20,-32,19))):
        p,_=b24(); ANIM.append((p,lambda t,p=p,x=x,y=y,z=z:setattr(p,'location',(x+.4*t,y+8*t,z+1.0*t))))
    drift(cloudfield(None,14,34,(-150,170),(-120,420),(-62,-26),(10,24),mat('#ffdcbc')),50,-130,430)
    mv(terrain(1500,34,30,150,('#e8a585','#dd987c','#f2b893'),(0,250,-95),3),45)
    return lambda t:aim(s.camera,V((15,-39-1.0*t,10))+shake(t,.2,3),(1.5-1.1*t,0,3.6-1.9*t),35,-.04)
def s06():
    s=reset({**FIRE,'fogd':600}); r,w=burning(9,size=1.0); bob(r,(3,72,-1),.6,rot=.08); r.rotation_euler=(0,-.12,0)
    pos=[(lambda t:V((-2.6+.8*t,6+5*t,.6-.8*t)),.75),(lambda t:V((5.5-.8*t,7+13*t,5.2-1.6*t)),-1.0),(lambda t:V((-8.5+1.6*t,12+15*t,8.6-1.8*t)),.9)]
    for i,(p,b0) in enumerate(pos):
        z=zero(f'Zero{i}'); ANIM.append((z,lambda t,z=z,p=p,b0=b0,i=i:(setattr(z,'location',p(t)+shake(t+i*3,.25,2)),setattr(z,'rotation_euler',(-.05,b0*(1-ease(t/1.1)),0)))))
        for k in (-1,1): tracers(lambda ts,p=p,k=k:p(ts)+V((k*2,3,-.2)),(3,72,-1),.55+i*.18,2.3,9,i*2+k+5,5,4,190)
    drift(cloudfield(None,21,30,(-130,130),(-40,420),(-56,-14),(9,22),mat('#ffd0aa')),95,-50,430)
    mv(terrain(1500,34,30,150,('#e8a585','#dd987c','#f2b893'),(0,250,-95),3),45)
    return lambda t:aim(s.camera,V((-1.0,-17+1.5*t,5.6))+shake(t,.35,5),(1.5,40,.2),33,.10-.12*ease(t/1.5))
def s07b():
    s=reset(FIRE); r,w=burning(12,size=1.15); bob(r,(0,0,0),.5,rot=.05)
    z=zero(); ANIM.append((z,lambda t:(setattr(z,'location',V((26-20*t,-46+44*t,13-5.0*t))),setattr(z,'rotation_euler',(-.08,-.9+.5*t,.36)))))
    tracers(lambda ts:V((26-20*ts,-46+44*ts,13-5*ts)),(-6,2,1),.1,1.1,9,3,3,4,150)
    # hatch open in the belly, first man going at the end
    box((1.3,3.2,.1),mat('#17150f'),r,(0,-1.5,-1.56)); 
    for x in (-1,1): box((.08,3.2,1.0),mat('#8f969b'),r,(x*.95,-1.5,-1.75),(0,x*.5,0))
    j,c=chute(); c.scale=(.001,)*3; ANIM.append((j,lambda t:(setattr(j,'location',V((0,-1.5,-1.0))+V((-.4,-9,-7.0))*max(0,t-2.45)*1.4 if t>2.45 else V((0,-1.5,-.2))),setattr(j,'rotation_euler',(-.9*max(0,t-2.4)*2,0,.3)))))
    drift(cloudfield(None,33,28,(-130,150),(-60,330),(-30,60),(9,22),mat('#ffd9b8'),45),75,-70,340)
    return lambda t:aim(s.camera,V((6.5-1.1*t,-17.5+1.0*t,-10.5+.3*t))+shake(t,.4),V((-2,0,-.3)),31,.12-.03*t)
CT=[29.40,30.17,30.96,31.80,32.64,33.52]
def s08():
    s=reset({**FIRE,'fogd':700}); r,w=burning(15,size=1.1); st=T['s08'][0]
    path=lambda t:V((-7-1.1*t,26+3.0*t,17+.5*t)); ANIM.append((r,lambda t:(setattr(r,'location',path(t)+shake(t,.5,2)),setattr(r,'rotation_euler',(0,-.10+.05*math.sin(t*2),.1)))))
    end=[(-1.0,8,-10.5),(7.0,12,-6.5),(-9.2,14,-6.0),(3.6,18,-.5),(-6.5,20,3.6),(9.0,22,6.2)]
    for i,(c0,e) in enumerate(zip(CT,end)):
        j,c=chute(); t0=c0-st-.08; a=path(t0)+V((0,-2,-1.6)); e=V(e); j.rotation_euler=(0,0,i*1.1)
        def fn(t,j=j,c=c,t0=t0,a=a,e=e,i=i):
            u=t-t0
            if u<0: j.scale=(.0001,)*3; return
            j.scale=(1.12,)*3; k=out(u/.55); q=u-.55
            j.location=a.lerp(e,k)+V((.5*math.sin(t*1.1+i),0,-.75*max(0,q)))
            p=max(0,min(1,(u-.16)/.3)); ov=1+.22*math.sin(p*pi) if p<1 else 1
            c.scale=(max(.02,p**1.5)*ov,max(.02,p**1.5)*ov,.4+.6*p); j.rotation_euler=(.1*math.sin(t*1.7+i),.12*math.sin(t*1.4+i*2),i*1.1)
        ANIM.append((j,fn)); ANIM.append((c,lambda t:None))
    drift(cloudfield(None,41,30,(-130,130),(70,360),(-70,75),(9,24),mat('#ffd9b8')),14,60,370)
    return lambda t:aim(s.camera,V((0,-32,-1.5))+shake(t,.18,2),(0,10,1.0),37,0)
def s09():
    s=reset({**FIRE,'fogd':420}); r,w=burning(18,size=1.25,rough=1.6); h=1.36; L=w['L']; base=V(L.location)
    slow=lambda t:min(t,h)+max(0,t-h)*.8 
    ANIM.append((L,lambda t:(setattr(L,'location',base+V((-3.2,-15,7.5))*max(0,slow(t)-h)*1.1),setattr(L,'rotation_euler',(1.1*max(0,slow(t)-h)*2,1.5*out((slow(t)-h)/1.3) if t>h else .05*math.sin(t*25),.8*max(0,slow(t)-h))))))
    ANIM.append((r,lambda t:(setattr(r,'location',V((-1.0,1.5,0))*max(0,slow(t)-h)+V((0,0,-8))*max(0,slow(t)-h)**2+shake(t,.4 if t<h else .15)),setattr(r,'rotation_euler',(-.42*ease((slow(t)-h)/1.2) if t>h else 0,-1.0*ease((slow(t)-h)/1.3) if t>h else 0,0)))))
    burst((-1.6,1.4,1.3),h,4.4,3,r,n=18); debris(r,(-1.6,1.4,1.3),h,7,18,9,14)
    drift(cloudfield(None,52,30,(-130,110),(-330,40),(-60,-16),(11,24),mat('#ffd9b8')),34,-340,50); mv(terrain(1400,34,30,150,('#e8a07a','#dd9270','#f2b48a'),(0,-300,-80),3),45)
    return lambda t:aim(s.camera,V((-13.5-.9*t,27+.4*t,6.0))+shake(t,1.6*math.exp(-(t-h)*3) if t>h else .3,13),V((-1.8,0,.4))+V(r.location)*.82,34,.04)
DUSK=dict(sun=(-.05,.9,.16),sunc='#ffb37a',sunp=2.4,amb_up='#8c86c0',amb_dn='#8a5468',fog='#f3a77e',fogd=430,sky_top='#3a3f7e',sky_hor='#ffbf86',sky_bot='#f3a77e')
def sun_disc(r,dist,el,col='#fff0c8'): tilt=V((0,math.cos(el),math.sin(el)))*dist; disc(None,tilt*1.01,(0,-1,0),r*1.35,mat('#ffd39c',1,1,False),32); return disc(None,tilt,(0,-1,0),r,mat(col,1.05,1,False),32)
def sixchutes(P,k=1.0,vz=-.5,yaw0=0):
    for i,p in enumerate(P):
        j,c=chute(); j.scale=(k,)*3; ANIM.append((j,lambda t,j=j,p=p,i=i:(setattr(j,'location',V(p)+V((.4*math.sin(t*.8+i),0,vz*t))),setattr(j,'rotation_euler',(.08*math.sin(t*1.3+i),.1*math.sin(t*1.1+i*2),i)))))
def s10():
    s=reset(DUSK); sun_disc(260,4200,.10); terrain(3000,60,34,140,('#e9a58a','#dc9580','#f4bd9c','#cf8a80'),(0,900,-75),3)
    cloudfield(None,61,26,(-190,190),(60,620),(-66,-36),(14,34),mat('#f6c4a4'))
    m1,m2=mat('#a9807c'),mat('#b98d84'); rd=random.Random(4)
    for i in range(30):
        a=i/29; o=ico(1,(m1,m2)[i%2],None,sub=1,jit=.18,seed=i); p=V((10+24*a**1.5+rd.uniform(-1,1)*(2+4*a),170+10*a,-52+a*112)); q=(2.4+6.5*a)*rd.uniform(.65,1.25)
        ANIM.append((o,lambda t,o=o,p=p,q=q,a=a:(setattr(o,'location',p+V((1.6*t*a,0,.8*t))),setattr(o,'scale',(q*(1+.05*t),)*3))))
    sixchutes([(-17,86,3),(-10,96,18),(-23,110,24),(-3,120,8),(-15,130,-7),(2,140,27)],1.0)
    return lambda t:aim(s.camera,(0,-14+1.3*t,3),(0,100,7),38)
def s12():
    s=reset({**DUSK,'sky_hor':'#ffd08e','sunc':'#ffcf96'}); sun_disc(430,3000,.085,'#fff4d2'); terrain(3000,60,30,140,('#f0b48c','#e4a27f','#f8caa0'),(0,900,-62),8)
    cloudfield(None,71,22,(-190,190),(120,620),(-58,-36),(14,30),mat('#f9cfa6'))
    sixchutes([(-8.5,46,1),(1,54,9.5),(9.5,50,3),(-3.5,62,-6.5),(-11,66,14),(8.5,70,18)],1.0,-.9)
    return lambda t:aim(s.camera,(0,-10+1.0*t,1),(0,60,5.5),38)
def s11():
    s=reset(dict(sun=(.5,-.6,.65),sunc='#ffe3b8',sunp=1.5,amb_up='#a98f86',amb_dn='#6a4c50',fog='#caa58c',fogd=0,sky_top='#8fb4dd',sky_hor='#ffe2b4',sky_bot='#ffe2b4'))
    WL=mat('#b98f7c'); 
    for sz,lc in (((3.2,.2,6),(-2.55,2,3)),((3.2,.2,6),(2.55,2,3)),((1.9,.2,1.35),(0,2,.675)),((1.9,.2,3),(0,2,4.5))): box(sz,WL,None,lc)
    box((9,6,.1),mat('#7d5239'),None,(0,0,-.05)); W=mat('#f1e6d2')
    for lc,sz in (((-1,1.88,2.18),(.12,.1,1.8)),((1,1.88,2.18),(.12,.1,1.8)),((0,1.84,1.32),(2.2,.25,.1)),((0,1.88,3.05),(2.2,.1,.12)),((0,1.95,2.2),(.05,.05,1.7)),((0,1.95,2.2),(1.9,.05,.05))): box(sz,W,None,lc)
    for sx in (1,-1): 
        for k in range(4): box((.13,.1,2.1),mat(('#7f9a9c','#6d888b')[k%2]),None,(sx*(1.08+k*.12),1.76-(k%2)*.05,2.1))
    flag_service(None,(-.48,1.8,2.45),'#f0b51f',1.15)
    cr=empty('crib',None,(.05,.75,0),(0,0,.18)); C=mat('#e9dcc2')
    for x in (-.8,.8):
        for y in (-.36,.36): box((.07,.07,1.12),C,cr,(x,y,.56))
    for y in (-.36,.36):
        for z in (.38,1.0): box((1.6,.05,.06),C,cr,(0,y,z))
        for i in range(9): box((.03,.03,.62),C,cr,(-.64+i*.16,y,.69))
    box((1.55,.7,.14),mat('#f6efe0'),cr,(0,0,.5)); ico(.17,mat('#dca57e'),cr,(-.42,0,.72),2,scale=(1,.9,.95)); ico(.175,mat('#6b4426'),cr,(-.46,0,.76),2,scale=(.95,.95,.85))
    bl=ico(.34,mat('#e6a6a4'),cr,(.12,0,.64),2,.05,(1.5,.85,.55)); ANIM.append((bl,lambda t:setattr(bl,'scale',(1,1,1+.06*math.sin(t*3)))))
    box((.6,.5,.95),mat('#6b4326'),None,(1.32,1.5,.47)); f=empty('photo',None,(1.24,1.35,1.22),(-.18,0,-.32)); box((.42,.04,.52),mat('#c99a3f'),f); box((.33,.045,.43),mat('#d8cba8'),f,(0,-.005,0))
    box((.2,.02,.13),mat('#5c452c'),f,(0,-.035,-.13),taper=.7); ico(.075,mat('#c79a76'),f,(0,-.035,.02),1,scale=(.9,.3,1.1)); box((.17,.02,.05),mat('#4a3a26'),f,(0,-.045,.105)); 
    return lambda t:aim(s.camera,(-.5+.16*t,-4.9+.45*t,1.8),(.22,1.2,1.30),37)
def s11b():
    s=reset({**DUSK,'sun':(-.55,.55,.42),'sunp':2.6,'fogd':160,'sunc':'#ffc792'}); sun_disc(46,600,.10)
    terrain(700,40,.0,40,('#8f7f86','#988891','#8a7a82'),(0,250,0),1); terrain(900,40,45,120,('#8a6a86','#7c6080','#99758c'),(0,560,-22),4)
    # soldier kneeling, facing the girl
    g=person('#3f6fa3','#3f6fa3','#dca57e','#6b4426',1.12,'#3f6fa3',loc=(-.36,0,0),rot=-pi/2); G=mat('#3f6fa3'); K=mat('#dca57e')
    arm(g,(-.22,0,1.38),(-.25,.16,1.2),(-.12,.42,1.24),G,K); arm(g,(.22,0,1.38),(.25,.16,1.2),(.12,.42,1.24),G,K)
    for sx in (1,-1): ico(.075,mat('#6b4426'),g,(sx*.15,-.06,1.6),1,scale=(.8,.8,1.7))
    o=empty('officer',None,(.52,0,0),(0,0,pi/2)); C,P,S,D=mat('#6a6238'),mat('#a8946a'),mat('#cf9a74'),mat('#2b211c')
    loft([ring_z(.44,.2,.15),ring_z(.75,.2,.15),ring_z(1.0,.25,.14),ring_z(1.09,.1,.08)],C,None,o); tube((0,0,1.05),(0,.01,1.17),.06,.06,S,o); hd=empty('h',o,(0,.02,1.26),(-.14,0,0)); ico(.135,S,hd,(0,0,0),2,scale=(.9,1,1.12)); ico(.142,mat('#4a321f'),hd,(0,-.03,.03),2)
    loft([ring_z(.07,.16,.17),ring_z(.12,.2,.21),ring_z(.18,.17,.18)],C,None,hd); box((.2,.12,.015),D,hd,(0,.19,.075),(-.2,0,0))
    tube((.12,0,.46),(.13,.42,.48),.1,.08,P,o); tube((.13,.42,.48),(.13,.42,.08),.075,.06,P,o); box((.11,.27,.09),D,o,(.13,.47,.045)); tube((-.12,0,.46),(-.13,.08,.08),.1,.08,P,o); tube((-.13,.08,.08),(-.13,-.36,.08),.07,.06,P,o)
    arm(o,(.24,0,.95),(.28,.14,.76),(.1,.38,.80),C,S); arm(o,(-.24,0,.95),(-.28,.14,.76),(-.1,.38,.80),C,S)
    b=empty('case',None,(.085,0,.835)); box((.17,.24,.05),mat('#1f2f57'),b); box((.15,.22,.01),mat('#f3ead2'),b,(0,0,.03)); lid=box((.17,.24,.02),mat('#1f2f57'),b,(.10,0,.09),(0,-1.25,0))
    box((.045,.05,.01),mat('#2f4f9a',.8),b,(.03,0,.04)); box((.06,.018,.014),mat('#ffd45e',1.1),b,(-.03,0,.042)); box((.018,.07,.014),mat('#ffd45e',1.1),b,(-.03,0,.043))
    # mother behind, transport plane far
    m=person('#4b3550','#4b3550','#dca57e','#5a3422',1.66,'#4b3550',loc=(-.92,.45,0),rot=-pi/2-.25); arm(m,(.22,0,1.38),(.24,.1,1.12),(.05,.17,1.0),mat('#4b3550'),K); arm(m,(-.22,0,1.38),(-.24,.1,1.12),(-.05,.17,1.0),mat('#4b3550'),K); box((.2,.2,.07),mat('#6d4f73'),m,(.02,-.03,1.86),(0,.12,0),.75)
    tube((.98,3.2,0),(.98,3.2,4.1),.035,.025,mat('#d9d2c4'),None,6); fl=[]
    for i in range(7):
        st=empty('fl',None,(1.55,3.2,4.3)); fl.append(st)
    N=10
    for k in range(7):
        for c in range(N):
            col='#2b3f78' if (k>=3 and c<4) else ('#b93034' if k%2==0 else '#f3ead8'); q=box((.11,.02,.098),mat(col),None)
            ANIM.append((q,lambda t,q=q,c=c,k=k:(setattr(q,'location',(1.02+c*.105,3.2+.10*math.sin(t*4-c*.75)*(c/N+.2),3.32+k*.098-.012*c+.03*math.sin(t*4-c*.75)*(c/N))),setattr(q,'rotation_euler',(0,0,.35*math.cos(t*4-c*.75)*(c/N+.2))))))
    ANIM.append((g,lambda t:setattr(g,'rotation_euler',(-.03+.03*math.sin(t*1.1),0,-pi/2))))
    return lambda t:aim(s.camera,(-.25+.12*t,-5.6+.36*t,1.15),(.13,.1,.98+.02*t),41)

# captions: lines in these shots show as a big running count instead of words
COUNT_SHOTS=('s08',)
# (start, end, [white line, gold line], y)
LABELS=[(0,3.8,['TRUE STORY'],285),(4.05,9.1,['OCTOBER 18, 1943','BURMA'],285),(9.35,12.0,['2ND LT. WILLIAM McHENRY JR.','PILOT, B-24 LIBERATOR'],1465),
(43.6,46.15,['DISTINGUISHED SERVICE CROSS','PURPLE HEART'],285),(46.35,50.4,['2ND LT. WILLIAM S. McHENRY JR.','KILLED IN ACTION 1943'],1465)]
SOURCE=(48.3,'SOURCE: NATIONAL PURPLE HEART HONOR MISSION')
FLASHES=[(16.55,.13),(35.86,.16)]
