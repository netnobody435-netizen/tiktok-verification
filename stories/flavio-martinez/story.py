"""Flavio Martinez: one dirt road, walked again and again. He walked in front. He came home beside them."""
import random
from lp import *
SLUG='flavio-martinez'; FPS=30; END=74.5; PCT=67; REAL=True
VOICE='am_michael'; SPEED=1.2
SAY={'2015':'twenty fifteen','Flavio':'Flah-vee-oh','Bonacasa':'Bonna-cassa','Lemm':'Lem','Bagram':'Bah-grahm'}
L=[
("s01","He walks in front, to meet the danger first.",0.35),
("s02","It comes from behind him.",0.35),
("s03","Twenty feet behind.",0.6),
("s04","Flavio Martinez, New York Air National Guard.",0.35),
("s05","At home, he works for a county corrections department.",0.4),
("s06","December 21, 2015. A few miles from Bagram, Afghanistan.",0.4),
("s07","Thirteen on foot. Martinez is the point man.",0.5),
("s08","They're on the way out, when a motorcycle rides in among them.",1.7),
("s09","The blast throws him, and cuts him off from the rest.",0.45),
("s10","Now he has the whole patrol to protect.",0.5),
("s11","How does one man stand guard, and save them, too?",0.4),
("s12","He reaches a wounded man. Treats him. Then gives him the front to guard.",0.4),
("s13","And he runs in.",0.6),
("s14","He works on the worst wounded. He sets off smoke.",0.35),
("s15","Twelve minutes, and help finds them.",0.5),
("s16","He goes in again. Now, to carry the fallen.",0.6),
("s17","Six airmen are dead. Two are from his own squadron.",0.5),
("s18","Joseph Lemm. Louis Bonacasa.",0.4),
("s19","They are credited with moving to stop the bomber.",0.6),
("s20","The helicopters leave. And he goes in a third time.",0.5),
("s21","There's nobody left to save. So what is he looking for?",0.9),
("s22","Their things.",1.9),
("s23","Then he brings the two of them home.",0.5),
("s24","Later, he receives the Purple Heart.",0.45),
("s25","On that road, he walked in front.",0.45),
("s26","On the way home, he was beside them.",0.9),
]
T={'s01':(0,2.45),'s02':(2.45,3.98),'s03':(3.98,5.55),'s04':(5.55,8.85),'s05':(8.85,11.8),'s06':(11.8,14.2),'s06b':(14.2,16.85),'s07':(16.85,19.95),'s08':(19.95,22.25),'s08b':(22.25,24.95),'s09':(24.95,27.85),'s10':(27.85,30.2),'s11':(30.2,32.9),'s12':(32.9,35.2),'s12b':(35.2,37.05),'s13':(37.05,38.45),
   's14':(38.45,39.95),'s14b':(39.95,41.3),'s15':(41.3,43.4),'s16':(43.4,46.3),'s17':(46.3,49.6),'s18':(49.6,52.0),'s19':(52.0,54.75),'s20':(54.75,56.25),'s20b':(56.25,58.0),'s21':(58.0,61.5),'s22':(61.5,64.35),'s23':(64.35,66.25),'s24':(66.25,68.4),'s25':(68.4,70.45),'s26':(70.45,74.5)}
BLAST=23.80
_reset=reset
def reset(look): s=_reset(look); c=s.cycles; c.use_adaptive_sampling=True; c.adaptive_min_samples=2; c.adaptive_threshold=.02; c.samples=3; LOOK["beam_rays"]=6; return s
import importlib.util as _iu
OCP=('#8f8a66','#727850','#a89f78'); VST='#7b7553'; SK='#cf9a70'; HR='#241a15'     # the 2015 uniform. Face and hair are invented
def lib(n):   # models already built for earlier films
    k='_lib_'+n.replace('-','_')
    if k not in globals():
        sp=_iu.spec_from_file_location(k,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..',n,'story.py')); m=_iu.module_from_spec(sp); sp.loader.exec_module(m); globals()[k]=m
        if n=='stasney': m.ACU,m.VEST,m.SKN,m.HC=OCP,VST,SK,HR
        if n=='pixler': m.ACU,m.VEST=OCP,VST
        if hasattr(m,'lib'): m.lib=lib
    return globals()[k]
def on(o,f): ANIM.append((o,f))
def at(n,x): return x-T[n][0]
def noshade(o): o.visible_shadow=False; return o
def soft(*a,**k):
    if 'cols' in k: k['cols']=(tuple(k['cols'])*4)[:4]
    lib('kaczmarek').soft(*a,**k)
def join(J,fn): lib('leavey').pjoin(J,fn)
def motes(n,b,seed=1,r=(.002,.006),drift=(.03,.01,.02),cols=('#ffe6b0','#ffd694')): lib('leavey').dust(n,b,seed,r,cols,drift)
def over(s,t,x,y,z,lens=30,up=(0,-1,0),lead=0): lib('stasney').look_at(s.camera,V((x,y+lead,z)),V((x,y,0)),up,lens)
# ---------------------------------------------------------------- looks: winter light, then dust, then evening
DAY=dict(sun=(-.62,-.30,.42),sunc='#ffe9c8',sunp=3.0,amb_up='#a6b9dc',amb_dn='#97826a',fog='#dfd6c8',fogd=330,sky_top='#4f8cc8',sky_hor='#f0e6d4',sky_bot='#d8c8ac',ao=.8,beams=.12)
FACE={**DAY,'sun':(-.50,-.62,.48),'sunp':2.8,'ao':.4}
DUST=dict(sun=(-.45,.50,.42),sunc='#ffdca8',sunp=2.0,amb_up='#b3a894',amb_dn='#8f7a5e',fog='#cdb286',fogd=17,sky_top='#b79c72',sky_hor='#d8be92',sky_bot='#c4a87a',ao=.5,beams=.4,mist=30)
THIN={**DUST,'fogd':60,'sunp':2.5,'sky_top':'#9fa8b0','sky_hor':'#e4d0aa','fog':'#d9c298'}
EVE=dict(sun=(-.60,.52,.20),sunc='#ffb070',sunp=2.6,amb_up='#8d8cbc',amb_dn='#8a6660',fog='#e6ae8a',fogd=230,sky_top='#4d5a98',sky_hor='#ffc792',sky_bot='#dca07c',ao=.7,beams=.3)
BAY=dict(sun=(.10,.90,.30),sunc='#fff0d8',sunp=1.5,amb_up='#a9b2c0',amb_dn='#868a94',fog='#b0b8c0',fogd=90,sky_top='#dfe8f0',sky_hor='#fff4e0',sky_bot='#c8d0d8',ao=.4,beams=.45,mist=30,plain=True)
# ---------------------------------------------------------------- the road. It runs along Y. The patrol walks toward -Y, toward us
def peaks(y,h,seed=1,w=3600,n=40,x=0,rock=('#8f93ae','#8288a6','#9a9db6'),snow=('#f1f4fb','#dfe6f4'),line=.42):   # the snow mountains round Bagram
    rd=random.Random(seed); R=[]; K=(0,.18,.40,.62,.82,1,.9); D=(0,.25,.45,.62,.78,1,1.2)
    hs=[h*(.45+.75*abs(noise.fractal(V((i/n*6+seed,seed*1.3,0)),1,2,3))*1.5)*rd.uniform(.82,1.15) for i in range(n+1)]
    vs=[(x+(i/n-.5)*w+rd.uniform(-.3,.3)*w/n,y-420+420*d+rd.uniform(-25,25),-12+hs[i]*k*(1 if k in(0,1) else rd.uniform(.86,1.12))) for k,d in zip(K,D) for i in range(n+1)]; fs=[]
    for j in range(len(K)-1):
        for i in range(n): a=j*(n+1)+i; q=(a,a+1,a+n+2,a+n+1); fs+=[(q[0],q[1],q[2]),(q[0],q[2],q[3])] if (i+j)%2 else [(q[0],q[1],q[3]),(q[1],q[2],q[3])]
    return noshade(obj('peaks',vs,fs,[mat(c,0,1,False) for c in rock+snow],lambda p:(3+rd.randrange(2)) if p.center.z>h*line*(.75+.6*noise.noise(p.center/110)) else rd.randrange(3)))
def road(look=DAY,far=True,mark=False,walls=True,stones=1100,seed=3,trees=True,clear=0):
    s=reset(look); H=lib('leavey'); H.ground(('#b8a37e','#a8926e','#c6b28c'),900,46,.45,seed); rd=random.Random(seed)
    quads([((0,80,.03),(2.3,0,0),(0,160,0))],mat('#c9b58e@earth')); quads([((sx*.85,80,.036),(.24,0,0),(0,160,0)) for sx in (1,-1)],mat('#b29a72@earth'))
    if walls:
        W=('#ad946c@earth','#b89f76@earth','#a48a62@earth')
        for i in range(22):
            y=-22+7.1*i
            if i not in(6,13): h=rd.uniform(1.7,2.3); box((.55,7.0,h),mat(W[i%3]),None,(4.3+rd.uniform(-.06,.06),y,h/2-.08),(0,0,rd.uniform(-.012,.012)),.86)
            if i%5==2: lib('leavey').house(11+rd.uniform(0,4),y+2,8,7,3.6+rd.uniform(0,1.4),i)
        for i in range(8): h=1.2; box((.5,8.0,h),mat(W[(i+1)%3]),None,(-13.5,8+17*i,h/2-.1),(0,0,.05),.85)
    if trees: [lib('fike').bare_tree(x,y,h,i) for i,(x,y,h) in enumerate(((-6.4,15,7),(-7.5,27,8),(7.2,20,8),(-6.8,44,8),(6.6,40,9),(-16,34,9),(-9,62,9)))]
    litter('stones',stones,(-9,9),(-10,40),None,seed,lambda x,y:abs(x)<1.5 or (x*x+(y+clear)**2<4 and clear),1,('#a8967a','#8f7e64','#bba88a')); litter('tufts',420,(-12,3.9),(-8,46),None,seed+1,lambda x,y:abs(x)<2.6,1.0,('#a59a66','#948a58','#b8ab78'))
    if mark:   # where it happened: only dark ground, and things left lying
        M=mat('#75634f@earth'); obj('scar',[(2.1*(1+.25*noise.noise(V((i*1.7,1,1))))*math.cos(2*pi*i/18),6.1+2.5*(1+.25*noise.noise(V((i*1.7,1,1))))*math.sin(2*pi*i/18),.045) for i in range(18)],[tuple(range(18))],M); litter('stones',260,(-2.6,2.6),(3.2,9.4),None,7,None,.9,('#85725b','#927e64','#71604c'))
    if far: peaks(1500,430,5); peaks(1150,210,9,3000,36,0,('#8a86a0','#7e7b96','#938fa6'),('#a5a3b4','#9a98ac'),9); ridge(620,60,'#a0937c',3,2400,200,0,-8)
    return s
MEN=[(0,0),(1.15,2.3),(-1.05,3.7),(1.05,5.4),(-1.2,7.3),(1.15,9.0),(-1.0,10.8),(1.2,12.5),(-1.1,14.3),(1.0,16.0),(-1.15,17.8),(1.1,19.6),(-.9,21.4)]
def man(i,loc=(0,0,0),rot=pi,arms='rifle'):   # 0 is Martinez
    L=lib('leavey'); return L.trooper(OCP,VST,(SK,'#dca57e','#c98f68','#e0ae88','#8a5a3c')[0 if i==0 else 1+i%4],(HR,'#2b2018','#6a4527','#4a321f')[i%4],(1.78,1.82,1.72,1.80,1.75)[i%5],loc,rot,i+3,i==3,True,None if i in(5,9) and arms else arms)
def patrol(v=1.15,n=13,y0=0,skip=(),look=None):
    R=[]
    for i,(x,y) in enumerate(MEN[:n]):
        if i in skip: continue
        J=man(i); R.append(J); march(J,lambda t,x=x,y=y,i=i:(x*.9,y0+y-v*t,0,pi+.04*math.sin(t+i)),.92,i*1.9,.34,head=(lambda t,i=i:(.02,0,.45*math.sin(t*.9+i*2.3))) if i else (lambda t:(0,0,.5*math.sin(t*1.5-.4))))
    return R
def moto(beam=True,rider=True):   # a small motorcycle, nose +Y, wheels on z=0. The rider is only a shape
    e=empty('moto'); K,R,S,D=mat('#1f1e20'),mat('#7c2f2a'),mat('#8b8f94'),mat('#34343a')
    for y in (.62,-.60):
        P=[(0,y+.30*math.cos(a),.33+.30*math.sin(a)) for a in [2*pi*i/14 for i in range(15)]]; [tube(a,b,.045,.045,K,e,6) for a,b in zip(P,P[1:])]; tube((-.05,y,.33),(.05,y,.33),.06,.06,S,e,8); [tube((0,y,.33),p,.008,.008,S,e,3) for p in P[:14:2]]
    [tube((sx*.07,.62,.33),(sx*.07,.40,.98),.022,.022,S,e,5) for sx in (1,-1)]; [tube((sx*.05,-.60,.33),(sx*.06,-.05,.42),.022,.022,S,e,5) for sx in (1,-1)]; box((.20,.42,.30),D,e,(0,-.02,.45)); loft([ring(y,w,h,.82,8) for y,w,h in ((-.05,.10,.09),(.12,.14,.13),(.34,.09,.09))],R,None,e); box((.22,.62,.09),K,e,(0,-.38,.80)); box((.12,.30,.05),R,e,(0,-.72,.68),(.25,0,0)); tube((-.36,.34,1.05),(.36,.34,1.05),.016,.016,K,e,5); tube((.13,-.1,.30),(.14,-.85,.36),.035,.045,S,e,7); tube((0,.44,.90),(0,.56,.90),.085,.10,K,e,10)
    noshade(disc(e,(0,.565,.90),(0,1,0),.088,mat('#fff2cf',3),12))
    if rider:
        J=lib('gerbeth').farmer(0); J['root'].parent=e; J['root'].location=(0,-.34,-.06); pose(J,body=(-.20,0,0),head=(.10,0,0),legL=(1.15,0,.20),legR=(1.15,0,-.20),shinL=-1.25,shinR=-1.25); reach(J,'R',(.33,.56,.18),(1,-.2,-.5)); reach(J,'L',(-.33,.56,.18),(-1,-.2,-.5))
    return e
def face(loc,rot=pi,k=1.0,helm=True,cap=False):
    b,h,P=lib('stasney').face('cole',loc,rot,k,0,helm,False,False)
    [setattr(q,'scale',(.66,.7,.6)) for q in h.children if q.name.startswith('box') and abs(q.location.z-.318)<.004]
    if not helm: [bpy.data.objects.remove(o) for o in list(b.children) if o.name.startswith('vest')]; [bpy.data.objects.remove(o) for o in list(b.children) if o.name.startswith('box') and abs(o.location.y-.26)<.012]
    return b,h,P
def blink(P,*W): [on(o,lambda t,o=o:setattr(o,'hide_render',not any(a<t<b for a,b in W))) for o in P['lids']]
DC=('#c9ae82','#b89b70','#d8c096','#a98c62')
def haze(seed=1,n=7,x=(-5,5),y=(3,14),a=.16,size=(.8,2.2),z=.6): rd=random.Random(seed); [soft((rd.uniform(*x),rd.uniform(*y),z),-3+.35*i,3,3.2,1.4,seed=seed*9+i,life=(5,8),size=size,a=a*.55,cols=DC) for i in range(n)]; c_=bpy.context.scene.cycles; c_.transparent_max_bounces=14; c_.min_transparent_bounces=14
# ---- the same place, three times
SAME=(V((1.05,-5.4,1.50)),V((-.10,6.0,1.50)))
def same(s,t,push=.10): aim(s.camera,SAME[0]+V((-.03*t,push*t,0)),SAME[1],30,.0)
# ---------------------------------------------------------------- the flag over a case, and the inside of the aircraft that carries it
def case_(loc,rot=0):   # length along Y, the blue field at +Y, over the left shoulder
    e=empty('case',None,loc,(0,0,rot)); L,w=2.25,.11; box((.70,2.15,.40),mat('#a9adb0'),e,(0,0,.24)); R,W_,B=mat('#b02a30'),mat('#efe8dc'),mat('#26396e'); hw=3.5*w; zt=.52; sh=3*w
    def P(u):   # across the flag: down one side, over, down the other
        u0=u*w
        return (-hw-.012*(1-u0/sh),zt-sh+u0) if u<=3 else (-hw+(u-3)*w,zt) if u<=10 else (hw+.012*(u-10)/3,zt-(u-10)*w)
    def strip_(a,b,y0,y1,m,d=0):
        p,q=V((P(a)[0],0,P(a)[1])),V((P(b)[0],0,P(b)[1])); n=V((-(q-p).z,0,(q-p).x)).normalized()*d; obj('st',[(p+n)+V((0,y0,0)),(q+n)+V((0,y0,0)),(q+n)+V((0,y1,0)),(p+n)+V((0,y1,0))],[(0,1,2,3)],m,None,e)
    for i in range(13): strip_(i,i+1,-L/2,L/2,R if i%2==0 else W_)
    for a,b in ((0,3),(3,7)): strip_(a,b,L/2-.90,L/2,B,.004)
    st=[]
    for r in range(9):
        for c in range(6 if r%2==0 else 5):
            u=.4+r*.77; y=L/2-.08-(c+(0 if r%2==0 else .5))*.148; x,z=P(u); top=u>3; st.append(((x+(0 if top else -.008),y,z+(.008 if top else 0)),(.017,0,0) if top else (0,.017,0),(0,.017,0) if top else (0,0,.017)))
    quads(st,W_,e)
    for sy in (1,-1):
        for i in range(7): m=B if sy>0 and i<4 else (R if (i+3)%2==0 else W_); x=-hw+(i+.5)*w; quads([((x,sy*(L/2+.006),zt-sh/2),(w/2,0,0),(0,0,sh/2))],m,e)
    return e
def bay(look=BAY,door=True):   # cargo hold of a C-17, ramp open at +Y
    s=reset(look); F,W,R,D=mat('#767d84'),mat('#a9b0b4'),mat('#8b9398'),mat('#5a626a'); box((5.6,40,.1),F,None,(0,10,-.05)); [quads([((x,10,.004),(.02,0,0),(0,20,0))],D) for x in (-2,-1.2,-.4,.4,1.2,2)]; quads([((-2.0+.8*i,y,.006),(.06,0,0),(0,.06,0)) for i in range(6) for y in range(-6,26,2)],D)
    prof=[(-2.8,0),(-2.95,1.2),(-2.7,2.5),(-1.9,3.5),(-.7,3.95),(.7,3.95),(1.9,3.5),(2.7,2.5),(2.95,1.2),(2.8,0)]
    for a,b in zip(prof,prof[1:]): noshade(obj('sk',[(a[0],-8,a[1]),(b[0],-8,b[1]),(b[0],24,b[1]),(a[0],24,a[1])],[(0,1,2,3)],W))
    for y in range(-7,25,2): [noshade(tube((a[0]*.97,y,a[1]*.985),(b[0]*.97,y,b[1]*.985),.06,.06,R,None,4)) for a,b in zip(prof,prof[1:])]
    for sx in (1,-1): box((.42,26,.07),mat('#a04a34'),None,(sx*2.45,9,.46)); box((.06,26,.5),mat('#a04a34'),None,(sx*2.66,9,.86)); [noshade(tube((sx*2.3,-7,z),(sx*2.3,24,z),.03,.03,D,None,5)) for z in (3.05,3.2)]; [tube((sx*2.35,y,0),(sx*2.35,y,.45),.025,.025,D,None,4) for y in range(-5,22,2)]
    noshade(quads([((x,y,3.80),(.35,0,0),(0,.16,0)) for x in (-.9,.9) for y in range(-5,24,4)],mat('#fff4dc',1.1,1,False))); noshade(box((8,.1,7),mat('#fff3dc',1.15,1,False),None,(0,25,2.4))); return s
# ================================================================ the shots
def s01():   # out in front
    s=road({**DAY,'fogd':150}); patrol(1.2); return lambda t:aim(s.camera,V((.55-.12*t,-3.0-1.2*t,1.34+.03*math.sin(t*5.6))),V((-.02,0-1.2*t,1.36)),31,-.01)
def s02():   # low, behind a wheel
    s=road({**DAY,'fogd':120,'sun':(-.60,-.35,.34)}); patrol(1.2,y0=-9); m=moto(); v=8.5; y=lambda t:34-v*t; on(m,lambda t:(setattr(m,'location',(.10+.05*math.sin(t*3),y(t),.015*math.sin(t*37))),setattr(m,'rotation_euler',(0,.03*math.sin(t*3),pi)))); [soft((.1,34.3-v*.1*i,.08),.1*i,6,.7,.7,seed=i+4,life=(.6,1.2),size=(.03,.10),a=.22,cols=DC) for i in range(15)]
    return lambda t:aim(s.camera,V((.62,y(t)+2.5,.60))+shake(t,.05,13),V((-.15,y(t)-7,.95)),27,.05)
def s03():   # the light behind his shoulder
    s=road({**FACE,'fogd':70,'sun':(-.60,-.42,.46)},stones=500); b,h,P=face((-.18,0,1.20),pi,.92); m=moto(); on(m,lambda t:(setattr(m,'location',(.95-.15*t,15.5-6.0*t,0)),setattr(m,'rotation_euler',(0,0,pi)))); g=noshade(ico(.20,mat('#fff0c4',3,1,False),None,sub=2)); on(g,lambda t:(setattr(g,'location',(.95-.15*t,14.85-6.0*t,.92)),setattr(g,'scale',(.7+.5*t,)*3)))
    on(b,lambda t:setattr(b,'location',(-.18,-.9*t,1.20+.018*abs(math.sin(t*5.8))))); on(h,lambda t:setattr(h,'rotation_euler',(.02,0,-.12+.62*ease((t-.75)/.55)))); return lambda t:aim(s.camera,V((.10,-1.95-.9*t,1.70)),V((.03,-.9*t,1.62)),34,.0)
def hangar_row(s):   # Stewart: big grey aircraft on a wet winter ramp
    box((400,400,.1),mat('#8d9298'),None,(0,150,-.05)); quads([((-3+14*i,60,.01),(.12,0,0),(0,90,0)) for i in range(-3,5)],mat('#e0c35a')); F=lib('fike'); [(setattr(c,'location',(x,y,4.9)),setattr(c,'rotation_euler',(0,0,r))) for x,y,r in ((17,62,pi-.5),(-30,105,pi-.5)) for c in [F.c17()]]; loft([[(-70+30*math.cos(a),y,15*math.sin(a)) for a in [pi*k/8 for k in range(9)]] for y in (120,180)],mat('#a2a9ae'),None); ridge(520,70,'#8f9aa8',4,2200,200,0,-5); ridge(800,120,'#a8b2c0',7,2600,200,0,-5)
def s04():   # Martinez
    s=reset({**FACE,'fogd':420,'sky_top':'#6f9cc8','sky_hor':'#e8ecec','fog':'#d8dee2'}); hangar_row(s); b,h,P=face((.02,2.05,.72),pi,1.0,False); lib('fike').crop_hair(h,HR) if 0 else None; on(h,lambda t:setattr(h,'rotation_euler',(.02*math.sin(t*1.5),0,-.42+.44*ease((t-.35)/1.0)))); on(b,lambda t:setattr(b,'location',(.02,2.05,.72+.005*math.sin(t*2)))); blink(P,(1.9,2.02)); return lambda t:aim(s.camera,V((-.32+.10*t,.20+.04*t,1.24)),V((.02,2.05,1.11)),38,.0)
def s05():   # a corridor of doors
    s=reset(dict(sun=(.25,-.55,.70),sunc='#fff0d8',sunp=1.7,amb_up='#98a4b4',amb_dn='#7c8288',fog='#b4bcc2',fogd=45,sky_top='#b4bcc2',sky_hor='#c8d0d4',sky_bot='#a4acb2',ao=.4,beams=.2,plain=True)); W,B,G=mat('#c4c8c2@block'),mat('#4c5a66'),mat('#9aa39e'); box((3.6,40,.1),mat('#8d9290'),None,(0,14,-.05)); noshade(box((3.6,40,.1),mat('#d4d6d0'),None,(0,14,3.1)))
    for sx in (1,-1):
        for i in range(9):
            y=1.0+3.0*i; noshade(box((.15,1.7,3.1),W,None,(sx*1.85,y,1.55))); noshade(box((.15,1.3,.75),W,None,(sx*1.85,y+1.5,2.75))); noshade(box((.10,1.3,2.35),mat('#39434c'),None,(sx*2.3,y+1.5,1.17))); [tube((sx*1.82,y+.90+.15*k,0),(sx*1.82,y+.90+.15*k,2.38),.018,.018,B,None,5) for k in range(9)]; [box((.05,1.3,.06),B,None,(sx*1.82,y+1.5,z)) for z in (.05,1.1,2.33)]; box((.09,.16,.24),G,None,(sx*1.80,y+.98,1.12))
    noshade(quads([((0,2+4*i,3.03),(.55,0,0),(0,.14,0)) for i in range(8)],mat('#fff8e6',1.3))); quads([((sx*1.2,14,.006),(.04,0,0),(0,20,0)) for sx in (1,-1)],mat('#d8b84a'))
    J=fig('#2f4468','#29303f',SK,HR,None,None,h=1.78); ico(.141,mat(HR),J['head'],(0,-.014,.046),2,scale=(.98,1.02,.94)); b=J['body']; loft([ring_z(-.065,.192,.142),ring_z(.0,.192,.142)],mat('#17181b'),None,b); ky=empty('ky',b,(.17,.10,-.05)); P=[(.035*math.cos(a),0,-.03+.035*math.sin(a)) for a in [pi*i/5 for i in range(11)]]; [tube(p,q,.005,.005,mat('#c8ccd0'),ky,4) for p,q in zip(P,P[1:])]; [box((.016,.006,.085),mat('#d8b860' if i%2 else '#c8ccd0'),empty('k',ky,(0,0,-.06),(0,-.35+.35*i,0)),(0,0,-.05)) for i in range(3)]; quads([((-.11,.145,.33),(.028,0,0),(0,.0,.034))],mat('#d8b860'),b); [box((.05,.20,.02),mat('#d8b860'),b,(sx*.19,0,.505)) for sx in (1,-1)]
    v=1.25; join(J,lambda t:(lib('leavey').pwalk(J,t,v),setattr(J['root'],'location',(-.15,6.3-v*t,0)),setattr(J['root'],'rotation_euler',(0,0,pi)),pose(J,head=(0,0,.55*math.sin(t*1.7+.3))))); on(ky,lambda t:setattr(ky,'rotation_euler',(.3*math.sin(t*7),0,0))); return lambda t:aim(s.camera,V((.72-.05*t,2.5-1.0*t,1.42)),V((-.10,6.4-v*t,1.28)),30,.01)
def s06():   # the base under the snow mountains
    s=lib('walsh').bagram({**DAY,'fogd':5200,'ao':0,'beams':0,'sunp':4.2,'fog':'#dcd4cc','amb_up':'#b8c6e2','amb_dn':'#b09a7c'},glow=False); peaks(3900,1250,5,9000,46); return lambda t:aim(s.camera,V((20-3*t,-330+16*t,175-4*t)),V((6,330,62)),29,.02)
def s06b():   # north of it: one road, thirteen people
    s=road({**DAY,'fogd':420},trees=True); patrol(1.2); [lib('leavey').house(x,y,9,8,3.8,i,.1*i) for i,(x,y) in enumerate(((-22,52),(-34,70),(-20,88),(22,78),(30,98),(-48,58)))]; return lambda t:aim(s.camera,V((-9.5+.8*t,-15.0+.4*t,7.8-.35*t)),V((.6,16,3.0)),34,-.01)
def s07():   # from straight above: count them
    s=road({**DAY,'sun':(-.66,-.18,.36),'ao':.6},far=False); patrol(1.2); y=lambda t:10.2-1.2*t-6.2*ease((t-.9)/1.9); z=lambda t:23.5-9.5*ease((t-.9)/1.9); return lambda t:over(s,t,.1,y(t),z(t),30)
def s08():   # one more, and it is not walking
    s=road({**DAY,'sun':(-.66,-.18,.36),'ao':.6},far=False); patrol(1.2,y0=-3.5); m=moto(); Y=lambda t:29-10.6*min(t,2.3); on(m,lambda t:(setattr(m,'location',(-.05+.35*math.sin(Y(t)*.25),Y(t),0)),setattr(m,'rotation_euler',(0,0,pi)))); [soft((-.05+.35*math.sin((29-10.6*.09*i)*.25),29.5-10.6*.09*i,.1),.09*i,7,1.1,.6,seed=i+4,life=(.7,1.5),size=(.14,.5),a=.20,cols=DC) for i in range(25)]; return lambda t:over(s,t,.1,6.0-1.2*t,21.5-.8*t,30)
def s08b():   # he hears it
    b=at('s08b',BLAST); s=road({**DAY,'fogd':60,'sun':(-.60,-.42,.42)},stones=700); J=man(0); v=1.15; m=moto(); q=lambda t:ease((t-b)/.28)
    on(m,lambda t:(setattr(m,'location',(1.0-.15*t,14.5-5.2*min(t,1.52),0 if t<b else -9)),setattr(m,'rotation_euler',(0,0,pi)))); g=noshade(ico(.19,mat('#fff0c4',3,1,False),None,sub=2)); on(g,lambda t:setattr(g,'location',(1.0-.15*t,13.85-5.2*min(t,1.52),.92 if t<b else -9)))
    march(J,lambda t:(-.15,-v*min(t,b)-.55*q(t),.22*math.sin(pi*min(1,q(t))) if t>b else 0,pi+.1),.95,0,.36)
    def f(t):
        if t<b: pose(J,head=(0,0,-.1+.95*ease((t-.75)/.5)))
        else: k=q(t); J['root'].rotation_euler=(-.62*k,-.12*k,pi+.1); pose(J,body=(-.35*k,0,.2*k),head=(.5*k,0,.3),legL=-.2*k,legR=.35*k); reach(J,'R',V((.12,.2,.10)).lerp(V((.45,.45,.55)),k),(1,-.3,-.3)); reach(J,'L',V((-.10,.37,.17)).lerp(V((-.40,.5,.55)),k),(-1,-.3,-.3))
    on(J['body'],f); [soft((x,y,.6),b+dt,70,r,4.5,seed=sd,life=(2,3.4),size=(.35,1.3),a=.50,cols=DC) for x,y,dt,r,sd in ((.6,7.0,0,4.5,3),(.2,4.6,.10,4,4),(-.4,2.2,.20,3.6,5),(.3,-.4,.32,3.4,6))]
    def fill(im,t):   # the dust takes the picture
        import numpy as np; k=ease((t-b-.18)/.45); return im if k<=0 else np.clip(im.astype(np.float32)*(1-k)+np.float32([144,190,216])*k,0,255).astype(np.uint8)
    lib('gerbeth').post(fill)
    return lambda t:aim(s.camera,V((.30,-3.55-v*min(t,b),1.30))+shake(t,.30*math.exp(-max(0,t-b)*4)*(t>=b),14),V((.10,-v*min(t,b),1.38-.35*q(t))),31,.0)
def s09():   # nothing to hear
    s=road({**DUST,'fogd':9},far=False,stones=900,trees=False); haze(2,6,(-4,4),(3,9),.20); J=man(0); k=lambda t:ease((t-1.15)/1.0)
    def f(t):
        lib('gerbeth').prone(J,.60,4.0,-.02,pi-.30); u=k(t); pose(J,body=(.16+.30*u,0,.04*math.sin(t*2)),head=(.15+.70*u+.03*math.sin(t*3),0,.25-.5*ease((t-2.0)/.6))); reach(J,'R',(.30,.22,.70-.25*u),(1,-.1,-.2)); reach(J,'L',(-.30,.24,.72-.27*u),(-1,-.1,-.2))
    for o in J['body'].children:
        if o.name.startswith('rifle'): o.parent=None; o.location=(.78,1.9,.07); o.rotation_euler=(0,1.5,.9)
    join(J,f); lib('gerbeth').post(lambda im,t:(im.astype('float32')*ease(t/.5)+__import__('numpy').float32([144,190,216])*(1-ease(t/.5))).astype('uint8')); motes(90,((-2,2),(-.5,4),(.0,1.8)),5,(.004,.014),(.05,.02,-.10),('#8d7450','#b0936a','#d8c096')); return lambda t:aim(s.camera,V((.35-.06*t,-.35+.05*t,.42)),V((-.02,2.3,.46)),29,.05-.03*t)
def s10():   # alone at the front
    s=road({**THIN,'fogd':17},far=False,stones=900); haze(4,9,(-5,4),(6,13),.34,(1.0,3.0),1.0); J=man(0); u=lambda t:ease((t-.15)/.7)
    def f(t): kneel(J,0,-.55+.37*u(t)); J['root'].location=(-.25,1.2,J['root'].location.z); J['root'].rotation_euler=(0,0,pi+.15+.55*math.sin(t*1.3-.6)); pose(J,head=(.25*(1-u(t)),0,.25*math.sin(t*1.9)))
    join(J,f); lib('pixler').point(J); join(J,f); return lambda t:aim(s.camera,V((1.1-.2*t,-2.5-.35*t,.98+.08*t)),V((-.10,1.4,1.02)),29,.0)
def s11():   # out there, or back there
    s=road({**THIN,'sun':(-.50,-.60,.45),'fogd':13},far=False,stones=500); haze(4,5,(-4,4),(5,11),.26,(1.0,2.6),1.2); b,h,P=face((.02,0,1.05),pi,.96); [noshade(quads([((x,y,z),(r,0,0),(0,0,r*.6))],mat('#a98a62'),h)) for x,y,z,r in ((-.062,.158,.130,.016),(.070,.155,.115,.012),(.02,.168,.262,.018))]; tt=lambda t:-.50+1.05*ease((t-.75)/.45)-.50*ease((t-1.95)/.45)
    on(h,lambda t:setattr(h,'rotation_euler',(.02*math.sin(t*3),0,tt(t)))); on(b,lambda t:setattr(b,'location',(.02,0,1.05+.012*math.sin(t*5)))); blink(P,(.85,.95),(2.05,2.15)); return lambda t:aim(s.camera,V((.12-.05*t,-1.95+.07*t,1.56)),V((.0,0,1.48)),35,.0)
def dressed(J,part,z0=-.12,z1=-.30,r=.082): loft([ring_z(z1,r,r),ring_z(z0,r*1.08,r*1.08)],mat('#efe9dc'),None,J[part],'dressing')
def s12():   # against the wall
    s=road({**THIN,'fogd':36,'sun':(-.62,-.30,.42)},far=False); haze(6,6,(-5,2),(5,11),.26); A=man(1,arms=None); dressed(A,'shinR',-.10,-.30,.092); join(A,lambda t:(lib('pixler').sitting(A,(3.25,2.5,0),pi/2+.25,-.12+.05*math.sin(t*2)),reach(A,'L',(-.34,.05,-.02),(-1,-.3,-.2)),reach(A,'R',(.34,.05,-.02),(1,-.3,-.2)))); J=man(0,arms=None); to=lib('walsh').to
    def f(t): kneel(J,0,-.52-.05*math.sin(t*3.5)); J['root'].location=(1.95,1.75,J['root'].location.z); J['root'].rotation_euler=(0,0,-.62); pose(J,head=(-.10+.35*ease((t-1.5)/.4),0,-.1)); w=math.sin(t*6); to(J,'R',(2.50+.04*w,2.42,.34+.05*abs(w))); to(J,'L',(2.44-.04*w,2.28,.34-.03*w))
    join(J,f); return lambda t:aim(s.camera,V((3.45-.12*t,-1.55+.10*t,1.15)),V((2.55,2.15,.66)),32,.01)
def s12b():   # your post now
    s=road({**THIN,'fogd':36,'sun':(-.62,-.30,.42)},far=False); haze(6,7,(-5,2),(6,12),.26); A=man(1); dressed(A,'shinR',-.10,-.30,.092); join(A,lambda t:(kneel(A,0,-.16),setattr(A['root'],'location',(2.6,.6,A['root'].location.z)),setattr(A['root'],'rotation_euler',(0,0,pi+.10)),pose(A,head=(.02,0,-.30+.35*ease((t-.9)/.5))))); lib('pixler').point(A); J=man(0); to=lib('walsh').to; go=lambda t:ease((t-.95)/.9)
    def f(t):
        g=go(t); J['root'].location=(1.95-.6*g,1.12+3.0*g*g,0); J['root'].rotation_euler=(0,0,-1.9+1.9*ease((t-.85)/.4)); lib('walsh').runp(J,7.5*t,.75*g); pose(J,body=(-.30*(1-g)-.20*g,0,0))
        if t<1.0: to(J,'L' if 0 else 'R',(2.44,.72,1.10)); reach(J,'L',(-.16,.30,.05),(-1,-.3,-.5))
    join(J,f); return lambda t:aim(s.camera,V((.9+.05*t,-2.7+.05*t,1.20)),V((2.1,1.0,1.05)),30,.0)
def s13():   # the same road, the first time
    s=road({**DUST,'fogd':13},far=False,mark=True); haze(8,9,(-4,4),(5,12),.32,(1.0,2.8),1.2); J=man(0); v=4.2; join(J,lambda t:(setattr(J['root'],'location',(-.05,-2.0+v*t,0)),setattr(J['root'],'rotation_euler',(0,0,.02)),lib('walsh').runp(J,9.6*t,1),pose(J,body=(-.38,0,.05*math.sin(9.6*t))),reach(J,'R',(.14,.24,.10),(1,-.3,-.6)),reach(J,'L',(-.10,.38,.20),(-1,-.2,-.6)))); return lambda t:same(s,t,.5)
def s14():   # his hands
    s=road({**DUST,'fogd':10,'sun':(-.50,-.35,.60)},far=False,stones=500,mark=True); haze(5,5,(-3,3),(9,13),.3); H=lib('leavey'); A=man(2,arms=None); A['root'].location=(.15,6.9,.13); A['root'].rotation_euler=(pi/2-.0,0,pi); pose(A,head=(-.2,0,.2)); [bpy.data.objects.remove(o) for o in []]; J=man(0,arms=None); to=lib('walsh').to; tube((1.55,6.25,.17),(.62,6.02,.20),.105,.088,mat(OCP[0]),None,7); tube((.62,6.02,.20),(-.02,5.90,.14),.085,.062,mat(OCP[1]),None,7); box((.11,.13,.27),mat('#b59a70'),None,(-.10,5.89,.18),(0,-.12,.18)); tube((.52,6.0,.195),(.22,5.945,.165),.096,.086,mat('#efe9dc'),None,9); K=man(6,arms=None)
    def f(t): w=abs(math.sin(t*5)); kneel(J,0,-.62-.05*w); J['root'].location=(-.62,5.75,J['root'].location.z); J['root'].rotation_euler=(0,0,-1.25); pose(J,head=(.02,0,0)); to(J,'R',(.34,5.90,.31-.02*w)); to(J,'L',(.28,6.02,.32-.02*w))
    join(J,f); bpy.data.objects.remove(K['root']) if 0 else None; K['root'].location=(1.9,8.6,0); K['root'].rotation_euler=(0,0,1.2); kneel(K,0,-.5); return lambda t:aim(s.camera,V((-1.55+.12*t,3.1+.1*t,1.25)),V((-.28,5.9,.78)),33,.02)
PUR=('#8a5cb8','#a678d0','#7448a4','#bb98dc')
def smokes(p,t0,t1,every=.16,n=5,r=.9,rise=3.2,size=(.25,.8),a=.42,seed=1,life=(1.6,2.8)): i=0; rd=random.Random(seed); [soft((p[0]+.25*(k%3-1),p[1],p[2]),t0+every*k,n,r,rise,seed=seed*60+k,life=life,size=size,a=a,cols=PUR) for k in range(int((t1-t0)/every))]
def s14b():   # so they can be found
    s=road({**THIN,'sun':(-.50,-.40,.52),'fogd':40},far=False,mark=False); c=tube((0,0,-.07),(0,0,.07),.033,.033,mat('#68705a'),None,9); tube((0,0,.07),(0,0,.095),.018,.018,mat('#8a8f90'),c,7); tube((0,0,.01),(0,0,.035),.0345,.0345,mat('#8a5cb8'),c,9); on(c,lambda t:(setattr(c,'location',(.0+.55*min(t,.55),1.3+2.0*min(t,.55),max(.04,.85+1.1*t-4.9*t*t))),setattr(c,'rotation_euler',(pi/2*min(1,t*2)+(6*t if t<.5 else 3),.3,1.0)))); smokes((.30,2.4,.05),.40,1.6,.05,11,.50,2.6,(.06,.26),.36,3,(.7,1.5)); J=man(0,arms=None); join(J,lambda t:(kneel(J,0,-.15-.25*out(t/.3)),setattr(J['root'],'location',(-.75,1.5,J['root'].location.z)),setattr(J['root'],'rotation_euler',(0,0,-.5)),reach(J,'R',V((.35,.1,.75)).lerp(V((.30,.52,.20)),out(t/.25)),(1,-.3,-.2)),reach(J,'L',(-.20,.25,.02)),pose(J,head=(.15,0,-.2)))); return lambda t:aim(s.camera,V((1.3-.1*t,-1.7+.1*t,.95)),V((-.05,2.0,.80+.25*t)),29,.0)
def s15():   # seen from the trucks' side
    s=road({**DAY,'fogd':260,'sun':(-.62,.25,.36)},trees=True); q=set(bpy.data.objects); column((.2,66,.5),19,2.6,40,4,PUR[:3],(.28,.05),.16,fire=False); [o.data.materials.__setitem__(0,mat(PUR[i%4],.9,.42,False)) for i,o in enumerate([o for o in bpy.data.objects if o not in q])]; c_=s.cycles; c_.transparent_max_bounces=48; c_.min_transparent_bounces=48; v=10.5; C=lib('stasney')
    for i,y0 in enumerate((8.5,-4.5)):
        D=C.cougar(dist=lambda t:v*t,gunner=True); C.roll(D,lambda t,y0=y0:(.0,y0+v*t,0,0),v,i) if 0 else on(D['root'],lambda t,D=D,y0=y0,i=i:(setattr(D['root'],'location',(.05,y0+v*t,.02*math.sin(t*19+i))),setattr(D['root'],'rotation_euler',(.008*math.sin(t*13+i),.012*math.sin(t*9+i),0)))); [soft((sx*1.0,y0-2.4+v*.14*k,.1),.14*k,6,1.3,.9,seed=i*50+k+(sx>0)*25,life=(.9,1.7),size=(.2,.7),a=.20,cols=DC) for k in range(-5,15) for sx in (1,-1)]
    return lambda t:aim(s.camera,V((-4.6+.2*t,-8.5+v*t*.85,4.3)),V((.8,40+6*t,4.4)),29,-.02)
def s16():   # the same road, the second time
    s=road({**THIN,'fogd':75},mark=True); P=[(-.34,0,.0),(.34,0,1.1),(-.34,2.1,2.2),(.34,2.1,3.3)]; v=2.3; M=[]; y0=-2.7; Lp=empty('lit'); [tube((sx*.27,-1.15,0),(sx*.27,1.15,0),.022,.022,mat('#6b6f58'),Lp,6) for sx in (1,-1)]; box((.50,1.85,.025),mat('#5c6348@cloth'),Lp,(0,0,-.015))
    for i,(x,y,ph) in enumerate(P):
        J=man((0,4,2,6)[i],arms=None); sx=1 if x>0 else -1; S='L' if sx>0 else 'R'; join(J,lambda t,J=J,x=x,y=y,ph=ph,sx=sx,S=S:(setattr(J['root'],'location',(-.15+x*1.75,y0+y+v*t,0)),setattr(J['root'],'rotation_euler',(0,0,0)),lib('walsh').runp(J,7.4*t+ph,.50),pose(J,body=(-.16,0,0)),reach(J,S,(-sx*.30,.05,-.10),(-sx*.4,-.8,-.3))))
    on(Lp,lambda t:setattr(Lp,'location',(-.15,y0+1.05+v*t,.80))); [( kneel(K,0,-.2), setattr(K['root'],'location',(x,y,K['root'].location.z)), setattr(K['root'],'rotation_euler',(0,0,r))) for i,x,y,r in ((7,-3.9,12,1.5),(8,3.2,14,-1.4)) for K in [man(i)]]
    h=lib('leavey').blackhawk(); on(h,lambda t:(setattr(h,'location',V((-5.5+.3*t,27-.8*t,7.4-1.1*t))+shake(t,.15,1.2)),setattr(h,'rotation_euler',(.05,.03,-.9)))); haze(3,6,(-9,-2),(19,26),.20,(1.0,2.6),.6); motes(60,((-3,3),(-4,8),(.2,3)),5,(.006,.016),(.9,.6,.0),('#b0936a','#d8c096')); return lambda t:same(s,t)
def s17():   # six
    s=reset({**EVE,'sun':(-.60,.48,.36),'sunp':3.4,'fogd':150}); lib('leavey').ground(('#a8906c','#9c8462','#b49b76'),600,40,.015); peaks(1500,420,5); P=lib('pixler'); noshade(disc(None,(-210,1400,60),(0,-1,0),44,mat('#fff0c4',1.05,1,False),28)); [P.crossed(-2.0+.8*i,4.8,pi) for i in range(6)]; P.hesco(-16,17,20); [(pose(J,head=(-.40,0,0)),reach(J,'R',(.08,.24,.0),(1,-.4,-.4)),reach(J,'L',(-.06,.26,.02),(-1,-.4,-.4))) for i,x in enumerate((-2.6,-1.6,-.6,.5,1.5,2.5)) for J in [man(i+1,(x,9.6+.2*(i%2),0),pi,None)]]; k=lambda t:ease(t/3.2); return lambda t:aim(s.camera,V((-1.5+2.6*k(t),1.30-.25*k(t),.98)),V((-.85+1.5*k(t),4.8,.56)),31,.0)
def s18():   # two of them
    s=reset({**EVE,'sun':(-.60,.48,.36),'sunp':3.4,'fogd':110}); lib('leavey').ground(('#a8906c','#9c8462','#b49b76'),600,40,.015); peaks(1500,420,5); P=lib('pixler'); noshade(disc(None,(-60,1400,70),(0,-1,0),44,mat('#fff0c4',1.05,1,False),28)); P.crossed(-.36,3.9,pi); P.crossed(.44,3.9,pi); J=man(0,(.04,6.3,0),pi,None); join(J,lambda t:(pose(J,head=(-.45,0,0),body=(-.04,0,0)),reach(J,'R',(.08,.24,.0),(1,-.4,-.4)),reach(J,'L',(-.06,.26,.02),(-1,-.4,-.4)))); return lambda t:aim(s.camera,V((.04,.95+.12*t,.98)),V((.04,3.9,.80)),32,.0)
def s19():   # two men step toward a light
    s=road({**EVE,'sun':(.10,.80,.22),'fogd':38,'sky_hor':'#ffdca8','sky_top':'#8a7c84','fog':'#e2b98c','sky_bot':'#d8b084','beams':.6},far=False,stones=600); [(join(J,lambda t,J=J,x=x,y=y,ph=ph,r=r:(setattr(J['root'],'location',(x*(1-.10*t),y+.62*t,0)),setattr(J['root'],'rotation_euler',(0,0,r)),lib('walsh').runp(J,2.6*t+ph,.42),pose(J,body=(-.16,0,0)),reach(J,'R',(.14,.24,.10),(1,-.3,-.6)),reach(J,'L',(-.10,.38,.20),(-1,-.2,-.6))))) for i,x,y,ph,r in ((1,-.85,1.1,0,-.10),(2,.80,1.9,1.9,.10)) for J in [man(i+1)]]
    g=noshade(ico(.20,mat('#fff4d0',3,1,False),None,(0,13.5,1.0),2)); lamp((0,13.2,1.0),'#ffe2a8',30,16,beam=.9); on(g,lambda t:setattr(g,'location',(0,13.5-.5*t,1.0))); motes(70,((-2.5,2.5),(0,9),(.1,2.4)),5,(.004,.012),(.05,.0,.02)); return lambda t:aim(s.camera,V((0,-2.6+.20*t,.95)),V((0,6,1.28)),30,.0)
def s20():   # they go
    s=road({**EVE,'fogd':420}); [(on(h,lambda t,h=h,x=x,y=y,z=z,i=i:(setattr(h,'location',V((x-3.0*t,y+9*t,z+2.4*t))+shake(t+i*3,.2,1.2)),setattr(h,'rotation_euler',(-.16,.05*math.sin(t*1.6+i),.30))))) for i,(x,y,z) in enumerate(((1.5,24,6.5),(8,40,10))) for h in [lib('leavey').blackhawk()]]; motes(80,((-4,4),(0,14),(.1,4)),5,(.008,.022),(.8,1.0,.0),('#b0936a','#d8c096')); return lambda t:aim(s.camera,V((-1.2,.5,1.3)),V((.6-1.5*t,24+5*t,7.6+2.0*t)),29,.02)
def left(s):   # what is lying on the road
    L=lib('leavey'); rd=random.Random(5)
    for x,y,r in ((-.9,4.6,.4),(1.3,7.6,2.2)): h=empty('hl',None,(x,y,.06),(.5,.9,r)); L.helmet(h,OCP,.95,0)
    for x,y,r,c in ((.75,4.3,.3,'#7b7553'),(-1.5,7.1,1.2,'#6e6848'),(.3,8.6,2.0,'#7b7553')): box((.34,.26,.18),mat(c+'@cloth'),None,(x,y,.09),(0,.1,r),.85); box((.30,.10,.05),mat('#5d5a40'),None,(x,y-.02,.20),(0,.1,r))
    for x,y,r in ((-.25,5.6,.8),(1.0,5.6,2.4),(-1.2,5.9,2.9)): box((.15,.20,.025),mat('#3f4a3a'),None,(x,y,.06),(0,0,r)); box((.13,.18,.02),mat('#e6dfcc'),None,(x+.01,y,.075),(0,0,r+.12))
    for x,y,r in ((-.6,6.9,.5),(.2,7.3,2.7)): tube((x,y,.07),(x+.22*math.cos(r),y+.22*math.sin(r),.07),.04,.04,mat('#4a4e50'),None,8)
def s20b():   # the same road, the third time
    s=road({**EVE,'fogd':260},mark=True); left(s); J=man(0); v=1.0; join(J,lambda t:(lib('leavey').pwalk(J,t,v,0,arms=False),setattr(J['root'],'location',(-.15,-1.9+v*t,0)),setattr(J['root'],'rotation_euler',(0,0,0)),pose(J,head=(-.20,0,.1)),reach(J,'R',(.14,.24,.06),(1,-.3,-.6)),reach(J,'L',(-.10,.36,.16),(-1,-.2,-.6)))); return lambda t:same(s,t,.08)
def s21():   # slowly, looking down
    s=road({**EVE,'sun':(-.62,.35,.30),'fogd':260,'amb_up':'#9c98c0'},mark=True); left(s); J=man(0); v=.62
    def f(t): lib('leavey').pwalk(J,t,v,0,.24,arms=False); J['root'].location=(.25,8.9-v*t,0); J['root'].rotation_euler=(0,0,pi); pose(J,head=(-.42+.05*math.sin(t),0,.50*math.sin(t*1.15-.5))); reach(J,'R',(.14,.24,.06),(1,-.3,-.6)); reach(J,'L',(-.10,.36,.16),(-1,-.2,-.6))
    join(J,f); return lambda t:aim(s.camera,V((-.75+.10*t,2.35+.12*t,.62+.04*t)),V((.05,7.2-.3*t,.90)),29,.02)
def s22():   # a notebook
    look={**EVE,'sun':(-.55,.35,.42),'sunc':'#ffcf9c','sunp':2.7,'fogd':0,'ao':.25,'beams':0,'amb_up':'#a6a2c4'}; V_=lib('volock'); s=reset(look); so=('#a08e74','#8d7b62','#b09d80'); lib('nadal').ground(6,lambda x,y:.03*noise.noise(V((x*3,y*3,1)))+.02*noise.noise(V((x*9,y*9,1))),so,80,1,(0,0),.3); rd=random.Random(2); B=Batch(); [B.blob((rd.uniform(-.8,.8),rd.uniform(-1.1,1.1),.01),rd.uniform(.006,.030),rd.choice(so+('#7d6a54',)),rd) for _ in range(260)]; B.done(name='grit'); H=lib('leavey')
    n=empty('note',None,(-.05,.20,.035),(0,0,.35)); C,Pg=mat('#4b5a44'),mat('#ece4d0'); box((.150,.210,.007),C,n,(0,0,-.008)); box((.140,.200,.014),Pg,n,(.002,0,.003)); box((.150,.210,.005),C,n,(0,0,.013)); box((.012,.212,.019),mat('#2f3a2c'),n,(-.070,0,.003)); box((.151,.012,.021),mat('#22251f'),n,(0,-.075,.003)); hl=empty('hl',None,(.36,.42,.03),(.35,-.5,.9)); H.helmet(hl,OCP,1.0,0); tube((-.30,-.02,.03),(-.20,.07,.03),.006,.005,mat('#26282c'),None,6)
    R,fr=H.hand(None,(.10,-.5,.2),(0,0,0),'#8a7a58',OCP,1.3); g=lambda t:ease((t-.45)/.75); q=lambda t:ease((t-1.55)/1.0)
    def f(t): R.location=V((.30,-.72,.26)).lerp(V((.055,.055,.085)),g(t))+V((-.02,-.05,.16))*q(t); R.rotation_euler=(-.22,.10,.42-.05*q(t)); H.grip(fr,.15+.20*ease((t-1.1)/.35)); n.location=V((-.05,.20,.035))+V((-.02,-.05,.16))*q(t); n.rotation_euler=(-.10*q(t),.0,.35-.05*q(t))
    on(R,f); on(n,lambda t:None); [on(x,lambda t:None) for z_ in fr for x in z_ if x]; return lambda t:lib('stasney').look_at(s.camera,V((.02,-.30,1.42-.10*t)),V((.02,-.06-.03*t,0)),(0,1,0),33)
def s23():   # west
    s=reset({**EVE,'sun':(-.50,-.55,.34),'fogd':5200,'ao':0,'sky_top':'#4a62a6','beams':0}); peaks(3000,620,5,7600,44); f=lambda x,y:60*noise.fractal(V((x*.0024,y*.0024,2)),1,2,4)-330; lib('nadal').ground(5200,f,('#b0937a','#a0846e','#bfa288'),70,4,(0,1400),.3); c=lib('fike').c17(); on(c,lambda t:(setattr(c,'location',(-10+5*t,84+13*t,-5+1.8*t)),setattr(c,'rotation_euler',(.09,-.06,-.36)))); [cloud(46,i,None,(-420+i*190,760+(i%3)*160,-46+(i%2)*36),mat('#ffe6d0'),5,.32) for i in range(6)]; return lambda t:aim(s.camera,V((-26+2*t,20+6*t,-16)),V((-7+5*t,90+13*t,-15)),31,.02)
def s24():
    s=reset(dict(sun=(-.45,-.62,.55),sunc='#fff0d0',sunp=2.5,amb_up='#a8acc0',amb_dn='#7c7484',fog='#2c3350',fogd=0,sky_top='#241f3c',sky_hor='#3d3560',sky_bot='#241f3c',ao=.3,beams=.15,plain=True)); box((16,.2,14),mat('#3d3560@cloth'),None,(0,1.6,0)); e=empty('m'); lib('fike').medal(e,False,False); on(e,lambda t:setattr(e,'rotation_euler',(0,.02*math.sin(t*3),-.36*math.exp(-t*1.2)*math.cos(t*3.4)))); return lambda t:aim(s.camera,V((-.4+.15*t,-8.3+.5*t,.95)),V((0,0,.30)),35,.0)
def s25():   # before. Only him, and the road
    s=road({**DAY,'sun':(-.60,-.38,.34),'sunc':'#ffdfb4','fogd':200}); J=man(0); v=1.15; march(J,lambda t:(0,1.2-v*t,0,pi),.92,0,.35,head=lambda t:(0,0,.35*math.sin(t*1.5))); return lambda t:aim(s.camera,V((.35,-2.7-v*t*.85,.90)),V((0,1.2-v*t,1.14)),30,.0)
def s26():   # beside them
    s=bay(); case_((-.92,4.7,0)); case_((.34,4.7,0)); lamp((-1.5,3.6,2.6),'#ffe6c0',3.2,5,beam=.1,shadow=False); J=man(0,arms=None); lib('stasney').bare(J); [bpy.data.objects.remove(o) for o in list(J['body'].children) if o.name.startswith('vest') or (o.name.startswith('box') and (abs(o.location.y)>.16 or o.location.z>.48))]; lib('fike').crop_hair(J['head'],HR) if 0 else None
    join(J,lambda t:(seat(J,.08,-.24),setattr(J['root'],'location',(-2.28,4.7,J['root'].location.z)),setattr(J['root'],'rotation_euler',(0,0,-pi/2-.10)),pose(J,head=(-.22-.02*math.sin(t),0,-.12)),reach(J,'R',(.10,.42,-.02),(1,-.3,-.5)),reach(J,'L',(-.06,.44,.0),(-1,-.3,-.5)))); motes(40,((-2,2),(0,9),(.3,3)),3,(.003,.008)); k=lambda t:ease(t/4.0); return lambda t:aim(s.camera,V((.35-.45*k(t),.55-2.7*k(t),1.62+.15*k(t))),V((-.98+.42*k(t),5.0,.80-.1*k(t))),29,.0)
COUNT_SHOTS=()
LABELS=[(0,2.35,['TRUE STORY'],285),(5.75,8.7,['STAFF SGT. FLAVIO MARTINEZ','NEW YORK AIR NATIONAL GUARD'],285),(9.0,11.65,['WESTCHESTER COUNTY, NEW YORK'],285),(12.0,16.7,['DECEMBER 21, 2015','NEAR BAGRAM AIRFIELD, AFGHANISTAN'],285),(46.4,49.5,['ADRIANNA VORDERBRUGGEN','MICHAEL CINCO','PETER TAUB','CHESTER McBRIDE','JOSEPH LEMM','LOUIS BONACASA'],285),(49.7,51.9,['TECH. SGT. JOSEPH LEMM','STAFF SGT. LOUIS BONACASA'],285),(52.1,54.65,['BRONZE STAR WITH VALOR, BOTH MEN'],285)]
SOURCE=(71.2,'SOURCE: NATIONAL PURPLE HEART HONOR MISSION')
HITS=[]
FLASHES=[(BLAST,.16)]
INSERTS=[]
