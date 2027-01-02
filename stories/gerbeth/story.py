"""Richard Gerbeth Jr.: a man under dark water, a light nobody sees, a wound nobody sees, names nobody sees."""
import random
from lp import *
SLUG='gerbeth'; FPS=30; END=75.0; PCT=67; REAL=True
VOICE='am_michael'; SPEED=1.2
SAY={'2004':'two thousand four','Gerbeth':'Gurbeth','Segun':'Shay-goon','Akintade':'Ah-kin-tah-day','18.':'eighteenth.'}
L=[
("s01","In the dark, under fire, his lieutenant falls into a canal.",0.35),
("s02","Seven feet of water.",0.6),
("s03","The man who goes after him drives a delivery truck.",0.45),
("s04","Richard Gerbeth, from Lake Carmel, New York.",0.35),
("s05","At eighteen, he was a radioman in the Navy.",0.35),
("s06","Now the National Guard sends him to Iraq. And again, he has the radio.",0.45),
("s07","September 18. Snipers spot men planting bombs.",0.35),
("s08","His squad creeps up in the dark. Forty meters.",0.6),
("s09","They open fire. Fire comes back.",0.35),
("s10","His weapon jams. He clears it.",0.35),
("s11","Then, the canal.",0.7),
("s12","He crosses the road, under fire. They pull the lieutenant out.",0.4),
("s13","But how do you find an enemy in the dark?",0.4),
("s14","He gets on the radio, and calls for light. Infrared.",0.5),
("s15","Without goggles, you see this.",1.0),
("s16","With them, you see this.",1.1),
("s17","Two men are captured.",0.55),
("s18","Six weeks later, a bomb kills his friend, Segun Akintade.",0.6),
("s19","November. A mortar lands right behind him.",1.9),
("s20","He can't see. He can't hear.",0.6),
("s21","Then, a hand, in slow motion. His first sergeant's.",0.6),
("s22","It's a brain injury. Nobody can see it.",0.35),
("s23","For weeks, he can't walk straight.",0.4),
("s24","The Purple Heart takes more than seven years.",0.4),
("s25","The medal for the canal, almost twelve.",0.45),
("s26","He says there should be more names on the back. Not just his.",0.5),
("s27","The men who were with him, in the dark.",0.95),
]
T={'s01':(0,3.42),'s02':(3.42,5.05),'s03':(5.05,6.45),'s03b':(6.45,8.2),'s04':(8.2,10.65),'s05':(10.65,13.2),'s06':(13.2,15.4),'s06b':(15.4,17.6),'s07':(17.6,19.55),'s07b':(19.55,21.3),'s08':(21.3,24.4),'s09':(24.4,26.8),'s10':(26.8,28.8),'s11':(28.8,30.3),
   's12':(30.3,32.2),'s12b':(32.2,33.8),'s13':(33.8,35.9),'s14':(35.9,39.1),'s15':(39.1,43.85),'s17':(43.85,45.35),'s18':(45.35,47.2),'s18b':(47.2,49.5),'s19':(49.5,52.75),'s20':(52.75,55.7),'s21':(55.7,59.3),'s22':(59.3,62.0),'s23':(62.0,63.75),'s24':(63.75,66.2),'s25':(66.2,68.45),'s26':(68.45,72.15),'s27':(72.15,75.0)}
HIT1,HIT2,GOG=3.20,52.35,41.50
_reset=reset
def reset(look): s=_reset(look); c=s.cycles; c.use_adaptive_sampling=True; c.adaptive_min_samples=2; c.adaptive_threshold=.02; c.samples=3; LOOK["beam_rays"]=6; return s
import importlib.util as _iu
DES=('#bfa57c','#a98c62','#d0b98f'); COY='#8d7650'; SK='#d9a07a'; HR='#33241a'     # desert uniform of 2004. Skin and hair of the man are invented
def lib(n):   # models already built for earlier films
    k='_lib_'+n.replace('-','_')
    if k not in globals():
        sp=_iu.spec_from_file_location(k,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..',n,'story.py')); m=_iu.module_from_spec(sp); sp.loader.exec_module(m); globals()[k]=m
        if n=='stasney': m.ACU,m.VEST,m.SKN,m.HC=DES,COY,SK,HR
        if n=='pixler': m.ACU,m.VEST=DES,COY
    return globals()[k]
def on(o,f): ANIM.append((o,f))
def at(n,x): return x-T[n][0]
def noshade(o): o.visible_shadow=False; return o
def soft(*a,**k):
    if 'cols' in k: k['cols']=(tuple(k['cols'])*4)[:4]
    lib('kaczmarek').soft(*a,**k)
def flare(*a,**k):
    q=set(bpy.data.objects); lib('kaczmarek').flare(*a,**k); [setattr(o,'scale',(.3,.3,.3)) for o in bpy.data.objects if o not in q and o.name.startswith('ico')]
def join(J,fn): lib('leavey').pjoin(J,fn)
def motes(n,b,seed=1,r=(.002,.006),drift=(.03,.01,.02),cols=('#ffe6b0','#ffd694')): lib('leavey').dust(n,b,seed,r,cols,drift)
# ---------------------------------------------------------------- how the picture sees: night goggles, a rifle scope, eyes that do not work
def post(f):   # f(picture, t) -> picture, after the frame is finished
    e=empty('clock_'); q=[0]; on(e,lambda t:q.__setitem__(0,t)); LOOK['post']=lambda im:f(im,q[0])
def _np(): import cv2,numpy as np; return cv2,np
def tubemask(h,w,r=.60,cy=.415,dy=0,soft_=.05):
    cv2,np=_np(); y,x=np.mgrid[0:h,0:w].astype(np.float32); d=np.hypot(x-w/2,y-(cy+dy)*h)/w; return np.clip((r-d)/soft_,0,1),d
def nvg(im,t,gain=1.5,dy=0,grain=7,seed=1):
    cv2,np=_np(); h,w=im.shape[:2]; f_=im.astype(np.float32)/255; g=f_[:,:,0]*.10+f_[:,:,1]*.45+f_[:,:,2]*.45; hot=np.clip(g-.72,0,1); g=1-np.exp(-g*gain*1.35); g=g+cv2.GaussianBlur(hot,(0,0),w/55)*1.3+cv2.GaussianBlur(hot,(0,0),w/14)*1.1
    r=np.random.default_rng(int(t*30)+seed*1000); n=cv2.resize(r.normal(0,1,(h//2,w//2)).astype(np.float32),(w,h)); g=np.clip(g+n*grain/255*(1.1-np.clip(g,0,1)),0,1.25); m,d=tubemask(h,w,dy=dy)
    c=np.dstack([g*.50+np.clip(g-.9,0,1)*1.2,g*1.02+.030,g*.46+np.clip(g-.85,0,1)*1.4]); c=c*(1-.38*np.clip(d/.6,0,1)**2)[:,:,None]*m[:,:,None]; rim=np.exp(-((d-.598)/.010)**2)*.10; c+=np.dstack([rim*.5,rim,rim*.5]); return np.clip(c*255,0,255).astype(np.uint8)
def scope(im,t):
    cv2,np=_np(); h,w=im.shape[:2]; m,d=tubemask(h,w,.47,.40,0,.02); o=im.astype(np.float32)*1.15*(1-.35*np.clip(d/.47,0,1)**2)[:,:,None]*m[:,:,None]; o=o.astype(np.uint8); cx,cy=w//2,int(.40*h); R=int(.465*w); a=max(1,w//360)
    for p,q in (((cx-R,cy),(cx-R//3,cy)),((cx+R//3,cy),(cx+R,cy)),((cx,cy+R//3),(cx,cy+R))): cv2.line(o,p,q,(8,8,10),a*4,cv2.LINE_AA)
    cv2.line(o,(cx-R,cy),(cx+R,cy),(8,8,10),a,cv2.LINE_AA); cv2.line(o,(cx,cy-R),(cx,cy+R),(8,8,10),a,cv2.LINE_AA); return o
def dazed(im,sig,white,dbl,bright=1.0):   # blur, washed out, seen twice
    cv2,np=_np(); h,w=im.shape[:2]; f=im.astype(np.float32)
    if dbl: M=np.float32([[1,0,dbl*w],[0,1,dbl*w*.25]]); f=.55*f+.45*cv2.warpAffine(f,M,(w,h),borderMode=cv2.BORDER_REPLICATE)
    if sig>.3: f=cv2.GaussianBlur(f,(0,0),sig*w/720)
    y,x=np.mgrid[0:h,0:w].astype(np.float32); d=np.clip(np.hypot((x/w-.5)*1.1,(y/h-.42)*1.5)*1.7,0,1); k=np.clip(white+(1-white)*d**2*.75*min(1,white*2+.25),0,1)[:,:,None]; return np.clip(f*bright*(1-k)+np.float32([226,240,250])*k,0,255).astype(np.uint8)
# ---------------------------------------------------------------- looks
WAT='#1e2f52'
NITE=dict(sun=(-.50,.50,.52),sunc='#b8ccff',sunp=2.5,amb_up='#6b82ca',amb_dn='#424f82',fog='#33457c',fogd=120,sky_top='#0c1538',sky_hor='#40538f',sky_bot='#26355f',ao=.4,beams=.35,mist=5,plain=True)
NSIDE={**NITE,'sun':(-.55,-.45,.55)}
DAY=dict(sun=(-.55,-.42,.56),sunc='#ffecc6',sunp=3.1,amb_up='#a8b8d4',amb_dn='#a08a68',fog='#ecd9b6',fogd=300,sky_top='#5f97c4',sky_hor='#f6e8cc',sky_bot='#e2cfa8',ao=.8,beams=.15)
HOME=dict(sun=(-.50,-.50,.55),sunc='#fff0cc',sunp=3.0,amb_up='#a8c4ec',amb_dn='#87906c',fog='#dce8e4',fogd=420,sky_top='#3f8ad4',sky_hor='#eef2dc',sky_bot='#c8d4b4',ao=.7,beams=.12)
STEEL=dict(sun=(.45,-.60,.62),sunc='#ffe2b8',sunp=1.5,amb_up='#7c86a0',amb_dn='#6a6470',fog='#3a4050',fogd=0,sky_top='#3a4050',sky_hor='#3a4050',sky_bot='#3a4050',ao=.35,beams=.2,mist=20,plain=True)
DEEP=dict(sun=(.18,.20,.95),sunc='#a8e4ea',sunp=1.6,amb_up='#3f8a9c',amb_dn='#153848',fog='#123c4c',fogd=5.2,sky_top='#1f6476',sky_hor='#123c4c',sky_bot='#081c28',ao=0,beams=.9,mist=60,plain=True)
EVE=dict(sun=(-.55,.55,.24),sunc='#ffb473',sunp=2.7,amb_up='#8e8aba',amb_dn='#8a5f5c',fog='#eeb088',fogd=190,sky_top='#4f5c98',sky_hor='#ffc890',sky_bot='#e8a880',ao=.6,beams=.3)
LATE=dict(sun=(-.58,.30,.40),sunc='#ffd29a',sunp=3.0,amb_up='#a2a8c4',amb_dn='#96785c',fog='#e6c49a',fogd=150,sky_top='#8fa0b8',sky_hor='#f4d8a8',sky_bot='#dcbc90',ao=.7,beams=.35)
WARD=dict(sun=(-.45,-.55,.62),sunc='#fff0d4',sunp=2.0,amb_up='#a9b8c8',amb_dn='#8f9698',fog='#cfd8d8',fogd=90,sky_top='#9fb8c8',sky_hor='#dfe8e4',sky_bot='#b9c4c4',ao=.4,beams=.2,plain=True)
# ---------------------------------------------------------------- people
def sol(i,loc=(0,0,0),rot=0,arms='rifle',radio=False,gog='up'):
    J=lib('stasney').gi(i,loc,rot,arms,True); gog and goggles(J['head'],gog=='up')
    if radio: pack(J['body'])
    return J
def goggles(hd,up=True,k=1.0,z=.0):   # night-vision goggles on the front of a helmet
    e=empty('nv',hd,(0,.150*k,.085*k+z),(1.15 if up else 0,0,0)); K,G=mat('#2b2d2a'),mat('#39443a'); box((.035*k,.05*k,.05*k),K,e,(0,.005*k,.0)); box((.11*k,.05*k,.045*k),K,e,(0,.035*k,-.055*k)); [tube((sx*.032*k,.05*k,-.06*k),(sx*.032*k,.115*k,-.06*k),.022*k,.025*k,G,e,9) for sx in (1,-1)]; [disc(e,(sx*.032*k,.117*k,-.06*k),(0,1,0),.019*k,mat('#5c7a6a'),9) for sx in (1,-1)]; return e
def pack(b,cord_=True):   # the radio on his back
    G,K=mat('#6f7150'),mat('#2b2d2a'); box((.34,.17,.42),mat('#9c8458'),b,(0,-.27,.20),(0,0,0),.92); box((.27,.06,.10),G,b,(0,-.27,.455)); [tube((x,-.27,.49),(x,-.27,.53),.016,.016,K,b,7) for x in (-.08,0,.07)]; tube((-.11,-.27,.48),(-.13,-.31,1.55),.010,.004,K,b,5)
    cord_ and lib('nadal').cord([(.10,-.24,.48),(.20,-.16,.44),(.25,-.02,.52),(.20,.14,.40),(.17,.20,.26)],b,.009)
def farmer(i,loc=(0,0,0),rot=0):   # the men at the road: dark clothes, scarf round the face
    c,p=(('#5d6470','#3e434e'),('#6e6252','#45413c'))[i%2]; J=fig(c,p,'#b98258','#1d1612',None,c,loc=loc,rot=rot,h=1.74); loft([ring_z(-.42,.225,.175),ring_z(-.05,.215,.165),ring_z(.42,.235,.150)],mat(c),None,J['body']); S=mat(('#a89c88','#7f8a94')[i%2]); loft([ring_z(-.13,.135,.140),ring_z(-.02,.150,.158)],S,None,J['head']); loft([ring_z(.03,.152,.166),ring_z(.13,.130,.145),ring_z(.17,.06,.07)],S,None,J['head']); return J
def creep(J,path,rate=.95,ph=0,low=1.0,head=None):   # bent low, step by step
    def fn(t):
        a=2*pi*rate*t+ph; s,c=math.sin(a),math.cos(a); x,y,z,yaw=path(t); pose(J,legL=.72*low+.30*s,legR=.72*low-.30*s,shinL=-1.05*low-.30*max(0,c),shinR=-1.05*low-.30*max(0,-c),body=(-.62*low,0,.04*s),head=head(t) if head else (.42*low,0,.12*math.sin(t*1.7+ph))); J['root'].location=(x,y,z-.17*low-.02*abs(s)); J['root'].rotation_euler=(0,0,yaw)
    join(J,fn)
def prone(J,x,y,z,yaw=0):   # flat on his stomach, head forward along his yaw
    J['root'].rotation_euler=(-pi/2+.10,0,yaw); J['root'].location=(x,y,z+.17); pose(J,body=(.16,0,0),head=(.95,0,0),legL=(0,.12,0),legR=(0,-.18,0),shinL=0,shinR=0); reach(J,'R',(.14,.16,.78),(1,.2,-.2)); reach(J,'L',(-.10,.20,.92),(-1,.2,-.2))
def run_(J,ph,k=1,head=(.10,0,0)): lib('walsh').runp(J,ph,k,head); 
def carry(J): reach(J,'R',(.14,.24,.10),(1,-.3,-.6)); reach(J,'L',(-.10,.38,.20),(-1,-.2,-.6))
def face(loc,rot=pi,k=1.0,helm=True,plain=False,up=True,wetc=False):
    b,h,P=lib('stasney').face('cole',loc,rot,k,0,helm,False,plain)
    if plain: lib('fike').crop_hair(h,HR)
    [setattr(q,'scale',(.66,.7,.6)) for q in h.children if q.name.startswith('box') and abs(q.location.z-.318)<.004]
    if helm: goggles(h,up,1.12,.235)
    return b,h,P
# ---------------------------------------------------------------- the canal. It runs along X. Water z=0; the road side is +Y, the vineyards are on the far side
def cz(x,y):
    n=.10*noise.noise(V((x*.35,y*.35,3)))+.05*noise.noise(V((x*1.1,y*1.1,7)))
    if y>4.2: return -.5+1.65*ease((y-4.2)/2.0)+n*ease((y-4.6)/2)
    if y<-4.2: return -.5+1.2*ease((-y-4.2)/2.0)+(n+.5*noise.noise(V((x*.03,y*.03,1))))*ease((-y-4.6)/2)
    return -2.2+1.7*ease((abs(y)-2.8)/1.4)
def canal(look=NITE,stars=True,vines=True,seed=3,ripple=.018,palms=True,near=1.3,houses=True,farc=0,fsz=2.6):
    s=reset({**look,'wet':dict(amount=1.55,size=9,cols=(WAT,),ripple=ripple)}); xs=[-400,-250,-160,-110,-80]+[-60+2.4*i for i in range(51)]+[80,110,160,250,400]; ys=[-500,-300,-200,-140,-100,-80,-66,-54,-45,-38,-32,-27,-23,-19,-16,-13.5,-11.5,-10,-8.8,-7.8,-7.0,-6.4,-5.8,-5.3,-4.8,-4.3,-3.6,-2.8,0,2.8,3.6,4.3,4.8,5.3,5.8,6.4,7.0,7.8,8.8,10,11.5,13,15,18,22,27,34,44,60,90,140,220,400]
    lib('stasney').land(lambda x,y:cz(x,y),xs,ys,('#9a8a6c','#8b7c60','#a89878','#7f7358'),seed); quads([((0,0,0),(400,0,0),(0,5.0,0))],mat(WAT)); box((800,3.9,.10),mat('#b3a284'),None,(0,10.4,1.13)); [quads([((0,10.4+d,1.19),(400,0,0),(0,.28,0))],mat('#9c8c70')) for d in (-.85,.85)]
    litter('tufts',700,(-16,16),(4.5,6.6),cz,seed,lambda x,y:abs(x)<near,2.1,('#7c8a54','#6a7848','#93985e')); litter('tufts',700,(-26,26),(-7.4,-4.5),cz,seed+1,lambda x,y:abs(x)<farc,fsz,('#7c8a54','#6a7848','#93985e')); litter('stones',350,(-10,10),(4.6,14),cz,seed,None,.8,('#9c9078','#857a64','#b0a48a'))
    if vines:
        rd=random.Random(seed); P=[]
        for q in range(3):
            B=Batch(); B.tube((0,0,0),(0,0,1.25),.03,.03,'#6a5844',4)
            for i in range(9): B.blob((rd.uniform(-.55,.55),rd.uniform(-.25,.25),rd.uniform(.55,1.25)),rd.uniform(.16,.30),('#5f7a44','#6f8a4c','#4f6a3c')[i%3],rd)
            P.append(B.done(name='vine'))
        Q=[(rd.randrange(3),(x+rd.uniform(-.2,.2),y,cz(x,y)-.05),(0,0,rd.choice((0,pi))+rd.uniform(-.1,.1)),rd.uniform(.85,1.2)) for j,y in enumerate([-16-3.1*i for i in range(20)]) for x in [-46+1.15*i for i in range(81)] if rd.random()<.93]; Q+=[(rd.randrange(3),(x,y,cz(x,y)-.05),(0,0,0),rd.uniform(.85,1.2)) for y in (17,20,23,26,30) for x in [-34+1.2*i for i in range(57)]]; scatter(kit(*P),Q,'vines')
    if palms: [palm((x,y,cz(x,y)),h,i) for i,(x,y,h) in enumerate(((-15,-13,8),(13,-12,9),(24,-30,9),(-27,-40,10),(5,-62,9),(-9,-66,10),(-19,22,9),(11,25,8),(22,20,10),(-6,33,9)))]
    if houses: H=lib('leavey'); [H.house(x,y,w,d,h,i) for i,(x,y,w,d,h) in enumerate(((-34,-74,11,9,3.6),(30,-84,12,10,4),(4,-96,10,9,3.4),(-22,46,11,9,3.6),(19,52,12,9,3.8)))]
    if stars: lib('pixler').heavens(260,4,False,1.1)
    ridge(700,50,'#26345f',6,2600,200,0,-5); return s
def splash(x,y,t0,k=1,seed=1):
    rd=random.Random(seed); cs=('#c6d6f4','#a9bfe6','#e4ecfb')
    for i in range(int(150*k)):
        o=noshade(ico(rd.uniform(.015,.060)*k**.5,mat(cs[i%3]),None,sub=1,jit=.25,seed=i)); a=rd.uniform(0,6.28); v=rd.uniform(.5,2.7)*k**.5; up=rd.uniform(2.0,6.2)*k**.5; r0=rd.uniform(.1,.55)*k
        on(o,lambda t,o=o,a=a,v=v,up=up,r0=r0:(lambda u:setattr(o,'location',(x+(r0+v*u)*math.cos(a),y+(r0*.7+v*u*.8)*math.sin(a),max(-.3,up*u-4.9*u*u)) if u>=0 else (0,0,-9)))(t-t0))
    for j in range(3):   # the crown, then rings
        zt=.022 if j else .42; q=noshade(obj('ringw',[((1+d)*math.cos(2*pi*i/20),(1+d)*math.sin(2*pi*i/20),z*(.55+.9*((i*7)%5)/4 if j==0 else 1)) for d,z in ((0,0),(.03 if j else .16,zt)) for i in range(20)],[(i,(i+1)%20,20+(i+1)%20,20+i) for i in range(20)],mat(('#a9bfe6','#8098d4','#6f88c8')[j]))); on(q,lambda t,q=q,j=j:(lambda u:(setattr(q,'hide_render',not 0<u<1),setattr(q,'location',(x,y,.01 if 0<u<1 else -9)),setattr(q,'scale',((.20+(.55 if j==0 else 2.2)*k*out(u)),)*2+(max(.01,(1-u)*(k if j==0 else .5)*math.sin(pi*min(1,u*1.3+.12))),))))((t-t0-.16*j)/(.55 if j==0 else 1.5)))
# ================================================================ the shots
def s01():   # the bank, the slip, the black water
    h=at('s01',HIT1); s=canal({**NITE,'fogd':90},near=1.9); F=sol(1,gog=None); G=sol(3,(4.6,8.4,1.1),pi/2+.3); k=lambda t:ease((t-1.85)/(h-1.85)); q=lambda t:ease((t-1.55)/.45)
    def f(t):
        u=max(0,(t-1.85)/(h-1.85)); x=2.5-1.5*min(t,1.7)-.35*min(1,u); F['root'].location=(x,6.15-.45*q(t)-3.0*min(1,u)**1.3,cz(x,6.15)+.02-.25*q(t)-(1.55*min(1,u)**2)); F['root'].rotation_euler=(.25*q(t),-.35*q(t)-1.15*min(1,u)**1.2,pi/2)
        if t<1.65: run_(F,9*t,.8); pose(F,body=(-.45,0,.05)); carry(F)
        else: w=math.sin(t*13); pose(F,body=(-.20+.3*q(t),.2*q(t),0),head=(.25,0,-.3),legL=.9*q(t),shinL=-.7,legR=-.35*q(t),shinR=-.5); reach(F,'R',(.50,.10+.1*w,.62),(1,0,.3)); reach(F,'L',(-.52,.05,.50+.12*w),(-1,0,.3))
    join(F,f); join(G,lambda t:(kneel(G,1.12,-.2),setattr(G['root'],'location',(4.6,8.4,.72)))); [flare((3.9,8.75,2.05),.25+.16*i,.5,(-1,.2,0),9,i,.05) for i in (0,1,2,5,6,9,10,11)]; tracers(((-60,30,4),(-48,42,3)),lambda t:(8,4,1.6),12,2.1,3.2,3,'#9dff9a',2.6,.035); splash(-.55,2.75,h-.03,1.5,4)
    return lambda t:aim(s.camera,V((.75-.25*t,-2.1+.12*t,.52+.04*t))+shake(t,.02+.10*math.exp(-max(0,t-h)*5)*(t>=h),9),V((1.0-.75*ease(t/2.0),6.0,1.55-.75*k(t))),27,.02)
def s02():   # down
    s=reset(DEEP); rd=random.Random(2); vs=[(x+rd.uniform(-.1,.1),y+rd.uniform(-.1,.1),2.1+.10*noise.noise(V((x,y,1)))) for y in [-3+.5*j for j in range(20)] for x in [-4+.5*i for i in range(17)]]; fs=[(j*17+i,j*17+i+1,j*17+i+18,j*17+i+17) for j in range(19) for i in range(16)]; sf_=noshade(obj('surf',vs,fs,[mat('#5fb4c0',.8),mat('#3f92a4',.7),mat('#a8e4e6',.95)],lambda p:rd.choice((0,1,1,0,1,2)))); on(sf_,lambda t:[setattr(v.co,'z',2.1+.12*noise.noise(V((v.co.x,v.co.y,1+t*.8)))) for v in sf_.data.vertices])
    terrain(30,24,.2,3,('#2a3c38','#22332f','#33463f'),(0,4,-1.1),3); F=sol(1,gog=None); hm=[o for o in F['head'].children if o.name.startswith('helmet')]
    def f(t): w=math.sin(t*2.6); F['root'].location=(-.05,3.6,-.25-.36*t); F['root'].rotation_euler=(.38-.05*t,.10*math.sin(t*1.2),pi+.45); pose(F,body=(.16,0,.05*w),head=(.55,0,.1*w),legL=.45+.35*w,legR=.25-.35*w,shinL=-.5-.2*w,shinR=-.6+.2*w); reach(F,'R',(.34+.05*w,.22,1.02+.05*w),(1,0,.2)); reach(F,'L',(-.40,.26-.05*w,.94-.06*w),(-1,0,.2))
    join(F,f); B=mat('#d6f4f4',.9)
    for i in range(60):
        o=noshade(ico(rd.uniform(.010,.045),B,None,sub=1)); x,y,z,v=rd.gauss(0,.32),3.5+rd.gauss(0,.25),rd.uniform(-1.2,1.0),rd.uniform(.7,1.8); on(o,lambda t,o=o,x=x,y=y,z=z,v=v,i=i:setattr(o,'location',(x+.05*math.sin(t*6+i),y,min(2.0,z+v*t))))
    motes(60,((-1.6,1.6),(1.2,5),(-.8,1.9)),3,(.003,.009),(.02,.0,-.03),('#7fc4c8','#4f98a4')); return lambda t:aim(s.camera,V((.35-.12*t,.55,-.20-.10*t)),V((-.02,3.6,.72-.22*t)),27,.10-.06*t)
def s03():   # somebody is running toward it
    s=canal({**NITE,'fogd':80,'sun':(.25,.70,.42)}); G=sol(0,rot=pi,radio=True); v=3.9; join(G,lambda t:(setattr(G['root'],'location',(.25,11.9-v*t,1.16)),setattr(G['root'],'rotation_euler',(0,0,pi)),run_(G,9.4*t),pose(G,body=(-.42,0,.05*math.sin(9.4*t))),carry(G))); tracers(((-60,14,3),(-55,11,2.2)),lambda t:(14,10.5,1.9),14,2.3,2.2,5,'#9dff9a',2.6,.035); [flare((5.2,16.5,2.1),.1+.14*i,.5,(-1,0,0),8,i+3,.05) for i in range(8)]
    return lambda t:aim(s.camera,V((.55-.1*t,4.9+.1*t,1.42))+shake(t,.03,9),V((.1,12,1.95)),28,-.02)
def van(loc=(0,0,0),rot=0,c='#2f7f86'):   # a plain delivery van, no name on it
    e=empty('van',None,loc,(0,0,rot)); C,W,K,G,D=mat(c),mat('#eceadf'),mat('#26272a'),mat('#4c5f6a'),mat('#22595f'); box((2.15,4.6,2.25),C,e,(0,-.55,1.72)); box((2.19,4.64,.22),W,e,(0,-.55,1.62)); box((2.05,4.5,.25),K,e,(0,-.5,.52)); loft([[(x,1.75,.60),(x,2.75,.62),(x,2.75,1.35),(x,2.10,2.75),(x,1.75,2.80)] for x in (-1.05,1.05)],C,None,e); quads([((0,2.44,2.05),(.88,0,0),(0,-.30,.62))],G,e); [quads([((sx*1.06,2.08,1.95),(0,.22,0),(0,0,.42))],G,e) for sx in (1,-1)]; box((1.7,.06,.30),K,e,(0,2.77,1.02)); [disc(e,(sx*.82,2.79,1.02),(0,1,0),.14,mat('#fff1c8',.9),10) for sx in (1,-1)]; box((2.1,.16,.20),K,e,(0,2.82,.60))
    box((.05,1.0,1.95),K,e,(1.085,1.15,1.55)); [(tube((sx*.80,y,.42),(sx*1.08,y,.42),.42,.42,K,e,13),tube((sx*1.07,y,.42),(sx*1.10,y,.42),.20,.20,mat('#a8acb0'),e,8)) for sx in (1,-1) for y in (1.85,-1.95)]; box((1.9,.05,1.9),D,e,(0,-2.87,1.65)); [box((.18,.04,.12),mat('#b8342c'),e,(sx*.9,-2.88,2.6)) for sx in (1,-1)]; return e
def town(look=HOME,lake=False):
    s=reset(look); terrain(700,40,.1,20,('#86aa5c','#7a9e54','#94b468'),(0,200,-.12),3); box((7.2,400,.08),mat('#7c7c82'),None,(1.2,150,0)); [box((.3,400,.2),mat('#c9c6bc'),None,(x,150,.04)) for x in (-2.5,4.9)]; quads([((1.2,2+6*i,.05),(.07,0,0),(0,1.4,0)) for i in range(30)],mat('#efd98a'))
    for i,(x,y,r) in enumerate(((-13,17,pi/2),(-14,38,pi/2),(16,26,-pi/2),(16,48,-pi/2))): h=lib('volock').farmhouse(x,y,r)
    [tree((x,y,0),h,i,('#5f9148','#6fa052','#528440') if i%3 else ('#b0743a','#c48a42','#9a6434')) for i,(x,y,h) in enumerate(((-7,11,7),(-6.5,27,8),(8.5,15,8),(9,35,9),(-8,48,9),(8,58,9),(-20,26,10),(24,36,11)))]; ridge(420,55,'#7f9c94',5,1500,140,0,-6); litter('tufts',500,(-9,-3),(2,24),None,3,None,1,('#7fa050','#8fae5c','#6f9246')); return s
def s03b():   # at home he jumps out with a parcel
    s=town(); v=van((1.35,9.6,0),pi+.12); J=fig('#3f5f86','#3a4252',SK,HR,None,None,h=1.80); hat_on(J['head'],'cap',.06,.94,'#2f4a6c') if 0 else lib('volock').cap_(J['head'],'#2f4a6c'); box((.46,.34,.30),mat('#c89a62'),J['body'],(0,.38,.18)); box((.06,.345,.305),mat('#e0c08c'),J['body'],(0,.38,.18)); X=lambda t:(-.35-.75*min(1,t/.5)+.0,6.9-1.35*max(0,t-.15))
    def f(t): a=math.sin(8.2*t); u=ease(t/.35); J['root'].location=(*X(t),.45*(1-u)**1.0*(t<.35)); J['root'].rotation_euler=(0,0,pi-.18); lib('leavey').pwalk(J,t,1.9,0,arms=False); pose(J,body=(-.06,0,.04*a)); reach(J,'R',(.25,.36,.08),(1,-.5,-.5)); reach(J,'L',(-.25,.36,.08),(-1,-.5,-.5))
    join(J,f); return lambda t:aim(s.camera,V((-1.9+.15*t,.7+.15*t,1.45)),V((-.15,8.5,1.45)),29,.0)
def s04():   # Gerbeth
    s=town({**HOME,'sun':(.50,-.60,.52),'fogd':260}); van((2.3,7.6,0),pi-.5); b,h,P=face((.02,2.05,.72),pi,1.0,False,True); [o.data.materials.__setitem__(0,mat('#3f5f86')) for o in b.children_recursive if o.type=='MESH' and o.data.materials[0]==mat('#8fa3a8')]; on(h,lambda t:setattr(h,'rotation_euler',(.02*math.sin(t*1.5),0,.50-.55*ease((t-.3)/.9)))); on(b,lambda t:setattr(b,'location',(.02,2.05,.72+.005*math.sin(t*2)))); return lambda t:aim(s.camera,V((.34-.10*t,.18+.05*t,1.26)),V((.02,2.05,1.12)),39,.01)
def s05():   # the radio room of a ship
    s=reset(STEEL); box((6,8,.1),mat('#5a6270'),None,(0,2,-.05)); W=mat('#a8b0b4'); box((6,.1,4),W,None,(0,4.2,2)); [noshade(box((.1,8,4),W,None,(sx*2.5,2,2))) for sx in (1,-1)]; [tube((-2.5,4.0,z),(2.5,4.0,z),.06,.06,mat(c),None,7) for z,c in ((2.75,'#b8bcbc'),(2.95,'#9a5a4a'),(3.12,'#b8bcbc'))]; rd=random.Random(3)
    for i,x in enumerate((-1.55,-.52,.52,1.55)):   # racks
        box((.98,.55,2.35),mat('#6f7880'),None,(x,3.8,1.25))
        for j,z in enumerate((.95,1.32,1.72,2.10)):
            box((.90,.05,.33),mat(('#4a525a','#59626a')[(i+j)%2]),None,(x,3.50,z)); [disc(None,(x-.33+.16*k,3.468,z+.07),(0,-1,0),.030,mat(rd.choice(('#ffb84a','#7dffa0','#ffb84a','#c8d0d4')),1.3 if rd.random()<.6 else .6),8) for k in range(5)]; [tube((x-.28+.28*k,3.47,z-.07),(x-.28+.28*k,3.42,z-.07),.035,.030,mat('#22262a'),None,8) for k in range(3)]
    box((3.4,.75,.06),mat('#8c949a'),None,(0,2.95,.80)); J=fig('#8fa8c8','#2f3a56',SK,HR,None,None,loc=(.05,2.25,0),rot=.0,h=1.80); seat(J,.07,-.14); tube((-.0,2.18,0),(0,2.18,.42),.06,.06,mat('#4a4e54'),None,7); box((.42,.42,.06),mat('#3a3e44'),None,(0.05,2.22,.44)); hd=J['head']; [tube((sx*.118,-.0,.0),(sx*.160,.0,.0),.055,.055,mat('#26282c'),hd,9) for sx in (1,-1)]; A=[(.15*math.cos(a),0,.165*math.sin(a)+.01) for a in [pi*i/8 for i in range(9)]]; [tube(a,b,.012,.012,mat('#26282c'),hd,5) for a,b in zip(A,A[1:])]
    pd=box((.30,.22,.02),mat('#f2ead4'),None,(-.16,2.80,.845),(0,0,.1)); box((.16,.14,.07),mat('#2c3036'),None,(.42,2.78,.86)); kn=tube((.42,2.72,.905),(.42,2.72,.925),.028,.028,mat('#15171a'),None,9); lamp((-.75,2.9,1.55),'#ffd08a',3.2,3.4,beam=.2,shadow=False); tube((-.95,3.1,.82),(-.80,2.95,1.60),.015,.015,mat('#3a3e44'),None,5)
    join(J,lambda t:(pose(J,legL=1.35,legR=1.35,shinL=-1.3,shinR=-1.3,body=-.20,head=(-.08+.03*math.sin(t*2),0,-.75+.25*ease((t-.8)/.8))),reach(J,'R',(.34,.46,.36+.012*(math.sin(t*19)>0)),(1,-.4,-.4)),reach(J,'L',(-.18,.48+.01*math.sin(t*9),.36),(-1,-.4,-.4)))); e=box((6.2,.1,4),W,None,(0,-3,2)); return lambda t:aim(s.camera,V((1.75-.25*t,.35+.05*t,1.55)),V((-.05,2.75,1.15)),31,.03*math.sin(t*1.3))
def s06():   # Iraq
    L=lib('leavey'); s=L.farm({**DAY,'fogd':260},52,dense=.9); L.poles(7.5,-30,8)
    for i in range(4):
        h=L.humvee(); on(h,lambda t,h=h,i=i:setattr(h,'location',(0,7-11*i+6.2*t,.02*math.sin(t*15+i)))); [soft((sx*.8,4.2-11*i+6.2*.35*k,.1),.35*k-.7,7,.8,.8,seed=i*9+k+(sx>0)*40,life=(.9,1.6),size=(.10,.42),a=.13,cols=('#e2c99c','#d6ba8a','#ecd8b0','#cbb07e')) for k in range(8) for sx in (1,-1)]
    return lambda t:aim(s.camera,V((-3.9+.2*t,-5.5+5.6*t,3.0-.3*t)),V((.6,9+6.2*t,.9)),29,-.02)
def s06b():   # again the radio
    L=lib('leavey'); s=L.farm({**DAY,'sun':(-.60,-.30,.50),'fogd':170},60,dense=.9); J=sol(0,radio=True); v=1.25; march(J,lambda t:(.15,4.2+v*t,.05,-.03),.95,0,.36); join(J,lambda t:carry(J)); [march(K,lambda t,x=x,y=y:(x,y+v*t,.05,0),.95,i*1.7,.34) for i,(x,y) in enumerate(((-1.9,8.8),(1.8,11.5),(-1.7,15))) for K in [sol(i+1)]]; return lambda t:aim(s.camera,V((-1.25+.25*t,1.55+1.15*t,1.75)),V((.20,5.6+v*t,1.30)),31,.01)
def sniper_rifle(par,loc,rot=(0,0,0)):
    e=empty('sr',par,loc,rot); K,G=mat('#3a3c36'),mat('#6a6448'); box((.06,.55,.09),G,e,(0,-.18,0)); box((.05,.25,.12),G,e,(0,-.48,-.02)); tube((0,.05,.02),(0,.85,.02),.017,.014,K,e,7); tube((0,-.18,.10),(0,.14,.10),.026,.026,K,e,9); tube((0,.14,.10),(0,.21,.10),.026,.036,K,e,9); [tube((0,.45,0),(sx*.10,.50,-.17),.008,.008,K,e,4) for sx in (1,-1)]; return e
def s07():   # two men nobody has seen
    s=canal({**NSIDE,'fogd':130}); z=1.32
    for i,(x,y) in enumerate(((-.42,7.6),(.55,7.9))): J=sol(i+2,arms=None,gog=None); prone(J,x,y,z,pi-.06+.12*i); sniper_rifle(None,(x+(.05 if i else -.02),y-1.75,z+.25),(-.03,0,pi-.06+.12*i)) if i==0 else tube((x-.05,y-1.68,z+.26),(x-.05,y-1.95,z+.25),.035,.045,mat('#3a3c36'),None,9); on(J['head'],lambda t,J=J,i=i:setattr(J['head'],'rotation_euler',(.95+.02*math.sin(t*2+i),0,(.25*ease((t-.7)/.5) if i else 0))))
    litter('tufts',34,(-2.2,2.2),(4.9,6.0),cz,9,None,1.5,('#7c8a54','#6a7848','#93985e')); return lambda t:aim(s.camera,V((1.55-.2*t,10.6-.2*t,2.55-.1*t)),V((-.15,4.0,1.45)),30,.02)
def s07b():   # through the glass
    s=canal({**NSIDE,'fogd':230,'sunp':2.9,'amb_up':'#7c92d6'},stars=False,vines=True,farc=2.2); z=cz(0,-9.5)+.05; box((60,3.2,.12),mat('#b3a284'),None,(0,-11,z)); A=farmer(0,(-.55,-10.2,z),-.9); B=farmer(1,(.75,-10.3,z),1.0); ico(.55,mat('#6a5c46'),None,(.05,-10.1,z-.18),2,.12,(1.2,.9,.6),4); disc(None,(.05,-9.95,z+.14),(0,.4,1),.30,mat('#1c1a1c'),12); sh=tube((.02,-9.75,z+.10),(.14,-9.72,z+.52),.085,.085,mat('#6a7048'),None,10)
    sp=empty('spade',None); tube((0,0,0),(0,0,1.15),.020,.020,mat('#8a6a44'),sp,6); box((.20,.03,.28),mat('#6c7078'),sp,(0,0,-.12))
    def fa(t): k=.5+.5*math.sin(t*4.2); pose(A,body=(-.75-.18*k,0,-.1),head=(.3,0,.1),legL=.35,legR=-.15,shinL=-.45,shinR=-.3); reach(A,'R',(.10,.52,.34-.10*k),(1,-.2,-.4)); reach(A,'L',(-.06,.50,.10-.12*k),(-1,-.2,-.4)); sp.location=(-.22,-9.98,z+.18+.22*(1-k)); sp.rotation_euler=(-.25,-.42+.15*k,0)
    join(A,fa); join(B,lambda t:(kneel(B,z,-.55-.06*math.sin(t*3)),pose(B,head=(.15,0,.9*ease((t-.9)/.4)-.2)),reach(B,'R',(.12,.50,.08)),reach(B,'L',(-.10,.52,.10)))); post(scope); return lambda t:aim(s.camera,V((.25,9.5,2.1))+shake(t,.05,1.3),V((.06,-10.2,z+.45)),122,.0)
def s08():   # five men, bent low
    s=canal({**NITE,'sun':(-.60,.25,.50),'fogd':70,'beams':.5}); v=.72
    for i,(x,y) in enumerate(((1.9,12.9),(3.5,13.25),(5.3,12.8),(7.1,13.3),(9.0,12.9))): J=sol(i,radio=i==1,gog='down'); creep(J,lambda t,x=x,y=y:(x-v*t,y,cz(x-v*t,y)+.04,pi/2),.85,i*1.9)
    litter('tufts',150,(-6,10),(11.7,12.3),cz,5,None,1.0,('#7c8a54','#6a7848','#93985e')); return lambda t:aim(s.camera,V((-1.55-.45*t,10.2+.10*t,1.66)),V((3.4-.80*t,13.3,1.75)),28,.01)
def s09():   # both sides of the night
    s=canal({**NITE,'fogd':110}); M=[sol(1,arms='rifle',gog='down'),sol(0,radio=True,gog='down'),sol(4,gog='down')]; P=((-1.0,7.9,pi-.05),(.15,8.4,pi+.05),(1.30,7.8,pi+.1))
    for i,(J,(x,y,r)) in enumerate(zip(M,P)):
        z=cz(x,y); J['root'].rotation_euler=(0,0,r); J['root'].location=(x,y,0); S=[.35+.11*i+.17*j for j in range(11) if (j+i)%4!=3]; rec=lambda t,S=S:sum(math.exp(-(t-h)*26) for h in S if t>=h)
        for o in J['body'].children:
            if o.name.startswith('rifle'): o.location=(.08,.38,.40); o.rotation_euler=(0,0,.02)
        join(J,lambda t,J=J,z=z,rec=rec:(kneel(J,z,-.22+.05*rec(t)),pose(J,head=(.10,0,-.12)),reach(J,'R',(.12,.26,.32),(1,-.3,-.7)),reach(J,'L',(.05,.56,.36),(-1,-.3,-.8)))); kneel(J,z,-.22); bpy.context.view_layer.update(); mz=J['body'].matrix_world@V((.08,.98,.42)); [flare(tuple(mz),h,.55,(0,-1,0),10,int(h*100),.045) for h in S]
    tracers([(p[0],p[1]-1,1.9) for p in P],lambda t:(3,-60,2.2),16,2.6,3.0,2,'#ff8a6a',2.8,.035); tracers(((-9,-46,1.6),(6,-52,1.8),(13,-44,1.5)),lambda t:(.2,12,2.6),16,2.2,1.9,7,'#9dff9a',2.8,.032,on=lambda t:t>1.15); [flare((x,y,1.5),1.1+.13*i,1.3,(0,1,0),8,i,.05) for i,(x,y) in enumerate(((-9,-46),(6,-52),(13,-44),(-9,-46),(6,-52),(13,-44),(-9,-46),(6,-52)))]
    return lambda t:aim(s.camera,V((-.45+.15*t,12.3-.15*t,2.55))+shake(t,.035,10),V((.25,-4,1.45)),29,.02)
def carbine(par=None):   # big enough to be looked at: muzzle +Y
    e=empty('gun',par); K,K2,G=mat('#4a4f58'),mat('#5c626c'),mat('#8a919c'); box((.040,.20,.062),K2,e,(0,0,0)); box((.036,.165,.040),K,e,(0,-.005,.045)); tube((0,.10,.022),(0,.33,.022),.030,.027,K,e,9); [tube((0,.12+.03*i,.022),(0,.135+.03*i,.022),.033,.033,K2,e,9) for i in range(6)]; tube((0,.33,.022),(0,.52,.022),.010,.010,K,e,7); box((.030,.060,.17),K,e,(0,.045,-.10),(.16,0,0)); box((.032,.045,.11),K,e,(0,-.085,-.075),(-.35,0,0)); tube((0,-.10,.012),(0,-.27,.012),.017,.017,K,e,8); box((.036,.10,.12),K,e,(0,-.30,-.008)); box((.020,.13,.014),K,e,(0,-.005,.105)); [box((.016,.016,.04),K,e,(0,y,.078)) for y in (.055,-.065)]
    box((.004,.060,.026),mat('#15171a'),e,(.0205,.012,.010)); b=box((.006,.052,.020),mat('#9aa2aa'),e,(.0200,.012,.010)); c=empty('ch',e,(0,-.085,.060)); box((.060,.016,.010),G,c,(0,0,0)); box((.014,.05,.008),G,c,(0,.03,0)); return e,c,b
def s10():   # nothing happens. He pulls the handle
    s=reset({**NSIDE,'fogd':30,'amb_up':'#8094d4','amb_dn':'#56639a','beams':0,'sunp':2.9}); gz=terrain(30,30,.05,2,('#6f6a62','#625e58','#7c766c'),(0,3,-.75),3); e,c,b=carbine(); e.scale=(1.7,)*3; H=lib('leavey'); r,fr=H.hand(None,(0,0,0),(0,0,0),'#8d7650',DES,1.35); l,fl=H.hand(None,(0,0,0),(0,0,0),'#8d7650',DES,1.35); H.grip(fl,.72); q=lambda t:ease((t-.55)/.22)*(1-ease((t-.92)/.07)); R=lambda t:ease((t-.15)/.35); tg=.64; rd=box((.011,.045,.011),mat('#d8a848'),None,(0,0,-9))
    E=Matrix.Rotation(.35,3,'X'); B0=V((.0,1.05,.10))
    def f(t):
        k=.006*noise.noise(V((t*4,1,1))); rc=.02*(t>.99)*math.exp(-max(0,t-.99)*14); e.location=B0+V((k,-rc,k)); e.rotation_euler=(.12,.28,.55+.01*math.sin(t*3)); c.location=(0,-.085-.062*q(t),.060); b.location=(.0200,.012-.040*q(t),.010); bpy.context.view_layer.update(); p=e.matrix_world@V((.012,-.118-.062*q(t),.078)); far=V((.42,.55,.10)); r.location=far.lerp(p,R(t)) if t<1.0 else p.lerp(e.matrix_world@V((.05,-.12,-.06)),ease((t-1.02)/.35)); r.rotation_euler=(-.55,.25,.72); H.grip(fr,.35+.45*ease((t-.35)/.2)-.25*ease((t-1.0)/.2)); g=e.matrix_world@V((-.022,.20,-.045)); l.location=g; l.rotation_euler=(.2,-2.0,.15)
        u=t-.70; rd.location=(e.matrix_world@V((.03,.012,.01)))+V((.9*u,.10*u,1.1*u-4.9*u*u)) if u>0 else (0,0,-9); rd.rotation_euler=(9*u,5*u,2)
    on(e,f); [on(o,lambda t:None) for o in (c,b,r,l,rd)]; [on(x,lambda t:None) for z_ in (*fr,*fl) for x in z_ if x]; lamp((.5,.3,.9),'#aebcf0',1.2,2.4,beam=0,shadow=False); return lambda t:aim(s.camera,V((.34-.04*t,.12+.03*t,.74)),V((.01,1.06,.06)),37,.0)
def s11():   # a helmet, a hand
    s=canal({**NITE,'fogd':70},ripple=.05); H=lib('leavey'); hp=empty('hp',None,(.45,2.4,.02)); lib('leavey').helmet(hp,DES,1.05,.0); on(hp,lambda t:(setattr(hp,'location',(.50+.05*t,2.5,.03+.03*math.sin(t*3))),setattr(hp,'rotation_euler',(2.7+.10*math.sin(t*2.1),.25*math.sin(t*1.7),.4*t)))); a=empty('ar',None,(-.28,2.2,-.5)); tube((0,0,-.1),(0,0,.48),.062,.050,mat(DES[0]),a,8); h,fs=H.hand(a,(0,0,.53),(pi/2,0,pi),SK,DES,1.25); u=lambda t:ease((t-.30)/.35)
    on(a,lambda t:(setattr(a,'location',(-.28,2.2,-1.15+.95*u(t)-.22*ease((t-1.05)/.4))),setattr(a,'rotation_euler',(.18*math.sin(t*6),.22*math.sin(t*5),0)),H.grip(fs,.12+.35*ease((t-.75)/.3)))); [on(x,lambda t:None) for z_ in fs for x in z_ if x]; splash(-.28,2.2,.36,.28,7); [lib('patton').wade(x,y,t0,3,k,'#8fa8dc') for x,y,t0,k in ((.5,2.5,-.5,.9),(-.28,2.2,.35,.9))]; [setattr(o,'location',o.location) for o in ()]
    return lambda t:aim(s.camera,V((.22-.05*t,.15+.06*t,.62)),V((.02,2.7,.20)),31,.03)
def s12():   # across the road
    s=canal({**NITE,'fogd':85,'sun':(.45,.42,.50)}); G=sol(0,radio=True); v=3.6; y=lambda t:13.4-v*t; join(G,lambda t:(setattr(G['root'],'location',(.2,y(t),cz(.2,y(t)) if y(t)<8.3 else 1.19)),setattr(G['root'],'rotation_euler',(0,0,pi)),run_(G,9.2*t+1),pose(G,body=(-.50,0,.05*math.sin(9.2*t+1)),head=(.3,0,.3)),carry(G)))
    for i,(x,yy,r) in enumerate(((4.6,13.1,pi-.5),(7.5,12.9,pi-.2))): K=sol(i+2,gog='down'); K['root'].rotation_euler=(0,0,r); kneel(K,cz(x,yy),-.2); K['root'].location=(x,yy,cz(x,yy)-.42)
    tracers(((6,-55,1.6),(-6,-50,1.8),(14,-46,1.6)),lambda t:(1.0,16,2.0),22,2.4,2.0,4,'#9dff9a',2.8,.032); rd=random.Random(5)
    for i in range(7): t0=.1+.24*i; x,yy=rd.uniform(-1.6,1.6),y(t0)+rd.uniform(-1.6,1.2); flare((x,yy,1.22),t0,.35,(0,0,1),7,i,.04); soft((x,yy,1.2),t0,7,.35,.7,seed=i+30,life=(.4,.8),size=(.03,.11),a=.30,cols=('#8a8a9c','#74768c','#9c9cb0','#666a84'))
    return lambda t:aim(s.camera,V((-4.6+.1*t,y(t)*.55+3.4,1.75))+shake(t,.035,10),V((.5,y(t)*.80+1.2,1.72)),30,-.03)
def s12b():   # two pairs of hands
    s=canal({**NITE,'fogd':60,'sun':(-.35,-.50,.62)},ripple=.05); M=sol(1,arms=None,gog=None); [bpy.data.objects.remove(o) for o in list(M['head'].children) if o.name.startswith('helmet') or (o.name.startswith('box') and o.location.y>.15)]; G=sol(0,gog='up',arms=None,radio=True); K=sol(3,gog='up',arms=None); k=lambda t:ease((t-.25)/1.25); to=lib('walsh').to
    def f(t):
        u=k(t); M['root'].location=(-.05,3.75+.55*u,-1.12+.62*u); M['root'].rotation_euler=(-.22*u,0,.08*math.sin(t*5)); pose(M,head=(.45,0,.1*math.sin(t*4)),body=(-.05,0,0),legL=.3+.5*max(0,math.sin(t*5)),shinL=-.8,legR=.1,shinR=-.3); A,B=V((.26,4.22+.50*u,.66+.58*u)),V((-.36,4.24+.50*u,.64+.58*u)); reach(M,'R',(.30,.34,1.0),(1,0,0)); reach(M,'L',(-.30,.34,1.0),(-1,0,0)); to(M,'R',A); to(M,'L',B)
        for J,x,sx,H_ in ((G,.62,1,A),(K,-.78,-1,B)): J['root'].location=(x*.72,5.30+.45*u,cz(x,5.30+.45*u)-.42); J['root'].rotation_euler=(0,0,pi); pose(J,legL=1.45,shinL=-1.45,legR=-.05,shinR=-1.5,body=(-1.20+.30*u,0,0),head=(.75,0,0)); to(J,'L' if sx>0 else 'R',H_+V((0,.03,.03))); to(J,'R' if sx>0 else 'L',H_+V((sx*.05,.18,.05)))
    join(M,f); [on(J[n],lambda t:None) for J in (G,K) for n in ('root','body','head','armL','armR','foreL','foreR','legL','legR','shinL','shinR')]; splash(-.05,3.1,.28,.35,5); rd=random.Random(3)
    for i in range(26): o=noshade(ico(.012,mat('#c6d6f4'),None,sub=1)); x,y,t0=rd.uniform(-.35,.3),rd.uniform(3.3,4.2),rd.uniform(.2,1.3); on(o,lambda t,o=o,x=x,y=y,t0=t0:setattr(o,'location',(x,y,.75-4.9*(t-t0)**2) if 0<t-t0<.42 else (0,0,-9)))
    return lambda t:aim(s.camera,V((.75-.15*t,.55+.1*t,.72))+shake(t,.02,8),V((-.05,5.0,1.12)),29,.03)
def s13():   # he looks out. There is nothing to look at
    s=canal({**NSIDE,'fogd':45,'sun':(.55,.45,.50),'sky_hor':'#1f2b56','sky_top':'#0a1130','sky_bot':'#141d40'},stars=False,vines=False,houses=False); b,h,P=face((0,8.2,1.62),0,1.0); lamp((.75,9.4,2.5),'#8fa6ec',1.5,3.4,beam=0,shadow=False); on(h,lambda t:setattr(h,'rotation_euler',(.02*math.sin(t*3),0,.42-.84*ease((t-.35)/1.2)))); on(b,lambda t:setattr(b,'location',(0,8.2,1.62+.008*math.sin(t*5)))); return lambda t:aim(s.camera,V((-.18+.10*t,10.15-.07*t,2.10)),V((0,8.2,2.02)),35,.0)
def s14():   # the handset
    s=canal({**NSIDE,'fogd':45,'sun':(.55,.45,.50),'sky_hor':'#1f2b56','sky_top':'#0a1130','sky_bot':'#141d40'},stars=False,vines=False,houses=False); b,h,P=face((0,8.2,1.62),0,1.0); lamp((.85,9.2,2.4),'#8fa6ec',1.5,3.2,beam=0,shadow=False); H=lib('leavey'); q=empty('q',h,(.172,.085,.145),(0,0,0)); hs=lib('nadal').handset(q,(0,0,0),(.55,.0,-.15),1.55); g,fs=H.hand(q,(0,0,0),(0,0,0),'#8d7650',DES,1.45); H.grip(fs,.80); g.location=(.075,-.02,-.02); g.rotation_euler=(.35,-1.45,.5); lib('nadal').cord([(.17,.20,-.02),(.24,.16,-.14),(.20,.24,-.30),(.26,.14,-.50)],h,.011)
    m=P['mouth']; m.hide_render=False; on(m,lambda t:setattr(m,'scale',(1,1,.12+.55*abs(math.sin(t*8.5))*(.25<t<2.6)))); on(h,lambda t:setattr(h,'rotation_euler',(.03*math.sin(t*2)+.16*ease((t-2.5)/.5),0,-.35+.08*math.sin(t*1.3)))); return lambda t:aim(s.camera,V((.62-.10*t,9.95-.10*t,2.06)),V((.06,8.2,2.00)),35,.0)
def parachute_flare(x,y,z,t1,pw=2600):
    e=empty('ill',None,(x,y,z)); M=mat('#f4fff4',3,1,False); o=noshade(ico(.55,M,e,(0,0,0),1)); c=noshade(loft([ring_z(3.6,1.6,1.6,10),ring_z(4.4,1.2,1.2,10),ring_z(4.8,.3,.3,10)],mat('#dfe8df',.9,1,False),None,e)); [noshade(tube((0,0,.4),(1.5*math.cos(a),1.5*math.sin(a),3.6),.03,.03,mat('#dfe8df',.7,1,False),e,3)) for a in (0,1.57,3.14,4.71)]; [on(q,lambda t,q=q:setattr(q,'hide_render',t<t1)) for q in e.children]; on(e,lambda t:setattr(e,'location',(x+.35*t+.3*math.sin(t*1.5),y,z-.9*t))); return lamp((x+.9,y,z-3),'#ffffff',pw,260,on=lambda t:1 if t>=t1 else 0,beam=.25,shadow=True)
def lasers(P,tg,t1=0):   # aiming lights that only goggles show
    for i,(a,b) in enumerate(zip(P,tg)): a=V(a); b=b if callable(b) else (lambda t,b=V(b):b); o=noshade(tube((0,0,0),(0,0,1),.010,.010,mat('#eaffea',1.2,.55,False),None,4)); o.rotation_mode='QUATERNION'; d=noshade(ico(.06,mat('#ffffff',2,1,False),None,(0,0,0),1)); on(o,lambda t,o=o,a=a,b=b,i=i:(lambda e:(setattr(o,'location',a),setattr(o,'rotation_quaternion',(e-a).to_track_quat('Z','Y')),setattr(o,'scale',(1,1,(e-a).length)),setattr(o,'hide_render',t<t1)))(b(t)+V((.25*noise.noise(V((t*1.3,i,0))),0,.18*noise.noise(V((t*1.3,i,5))))))); on(d,lambda t,d=d,b=b,i=i:(setattr(d,'location',b(t)+V((.25*noise.noise(V((t*1.3,i,0))),.1,.18*noise.noise(V((t*1.3,i,5)))))),setattr(d,'hide_render',t<t1)))
def s15():   # one picture, twice: bare eyes, then goggles
    t1=at('s15',GOG); s=canal({**NITE,'sunp':.5,'amb_up':'#2c3a66','amb_dn':'#18203c','fog':'#1c2747','fogd':260,'sun':(-.45,-.4,.6),'beams':.12,'bloom':.5},stars=True,farc=7,near=2.6); parachute_flare(-4,-58,23,t1,4200)
    A=sol(0,(-1.15,8.0,cz(-1.15,8)),pi,radio=True,gog='down'); B=sol(3,(1.35,7.6,cz(1.35,7.6)),pi+.08,gog='down')
    for J,y in ((A,8.0),(B,7.6)):
        x=J['root'].location.x
        for o in J['body'].children:
            if o.name.startswith('rifle'): o.location=(.08,.36,.36); o.rotation_euler=(0,0,.02)
        join(J,lambda t,J=J,x=x,y=y:(kneel(J,cz(x,y),-.15),pose(J,head=(.02,0,.05*math.sin(t+x))),reach(J,'R',(.12,.26,.30),(1,-.3,-.7)),reach(J,'L',(.05,.54,.33),(-1,-.3,-.8))))
    M=[(farmer(0),-3.1,-11.2,1.0),(farmer(1),.7,-12.6,.9)]
    for i,(J,x,y,v) in enumerate(M): join(J,lambda t,J=J,x=x,y=y,v=v,i=i:(run_(J,7.5*t+i*2,.72 if t>t1 else .1),pose(J,body=(-.55,0,0)),setattr(J['root'],'location',(x+v*max(0,t-t1),y,cz(x,y))),setattr(J['root'],'rotation_euler',(0,0,-pi/2))))
    lasers(((-1.05,6.9,1.85),(1.35,6.5,1.85)),(lambda t:V((-3.0+max(0,t-t1),-11.0,1.85)),lambda t:V((.8+.9*max(0,t-t1),-12.4,1.85))),t1+.7)
    def see(im,t):
        cv2,np=_np(); d=np.clip(im.astype(np.float32)*.75,0,255).astype(np.uint8)
        if t<t1-.22: return d
        u=min(1,(t-t1+.22)/.22)
        if t<t1: h=im.shape[0]; y=int(h*ease(u)); o=d.copy(); o[:y]=(o[:y]*.0).astype(np.uint8); return o
        q=nvg(im,t,2.2); b=math.exp(-(t-t1)*7); return np.clip(q.astype(np.float32)*(1+1.2*b)+np.float32([30,70,26])*b*1.2,0,255).astype(np.uint8)
    post(see); k=lambda t:ease((t-t1)/2.3); return lambda t:aim(s.camera,V((-.10+.10*t,11.7-.06*t,2.75+.35*k(t))),V((-.2,-10,1.05+.55*k(t))),27+7*k(t),.0)
def s17():   # two men with their hands up
    s=canal({**NITE,'sunp':.6,'amb_up':'#3c4a78','amb_dn':'#222c4c','fog':'#26335a','fogd':120,'sun':(-.45,.4,.6),'beams':.12},vines=True); lamp((-9,-30,24),'#ffffff',1900,160,beam=.2); z=lambda x,y:cz(x,y)
    for i,(x,y) in enumerate(((-.55,-13.0),(.55,-13.3))): J=farmer(i,(x,y,z(x,y)),.08-.16*i); join(J,lambda t,J=J,x=x,y=y,i=i:(kneel(J,z(x,y),.02),pose(J,legL=(1.45,0,0),head=(-.25,0,.1*math.sin(t*2+i))),reach(J,'R',(.30,.10,.98),(1,-.2,-.2)),reach(J,'L',(-.30,.10,.98),(-1,-.2,-.2))))
    for i,(x,y,r) in enumerate(((-2.35,-10.3,pi+.38),(2.4,-10.4,pi-.40),(3.0,-12.8,pi/2+.4))): K=sol(i+2,(x,y,z(x,y)),r,gog='down'); join(K,lambda t,K=K:lib('pixler').point(K)); 
    lasers(((-2.05,-11.2,2.0),(2.1,-11.3,2.0)),((-.5,-12.85,1.55),(.52,-13.15,1.55))); post(lambda im,t:nvg(im,t,2.1,seed=2)); return lambda t:aim(s.camera,V((.35-.15*t,-6.6-.25*t,1.95)),V((0,-13.2,1.28)),33,.02)
def s18():   # October. The road
    L=lib('leavey'); s=L.farm({**EVE,'fogd':170},52,dense=.9); L.poles(7.5,-20,7); [L.humvee((0,y,0),.0) for y in (8.5,21)]; q=set(bpy.data.objects); column((1.5,70,.5),30,2.6,34,4,('#3f3833','#54493f','#6b5c4c'),(.30,.05),.10,fire=False); [o.data.materials.__setitem__(0,mat(('#3a3434','#544a46','#6a5e56')[i%3],.9,.45,False)) for i,o in enumerate([o for o in bpy.data.objects if o not in q])]; c_=s.cycles; c_.transparent_max_bounces=48; c_.min_transparent_bounces=48
    J=sol(0,radio=True,gog=None); v=3.2; join(J,lambda t:(setattr(J['root'],'location',(-1.75,7.2+v*t,.05)),setattr(J['root'],'rotation_euler',(0,0,-.04)),run_(J,8.6*t),pose(J,body=(-.34,0,.05*math.sin(8.6*t))),carry(J))); return lambda t:aim(s.camera,V((-2.3+.1*t,2.3+1.4*t,1.55))+shake(t,.02,7),V((-.5,22,2.1)),31,.01)
def s18b():   # Segun Akintade
    s=reset({**EVE,'fogd':80}); lib('leavey').ground(('#a8845f','#9c7a57','#b48f68'),300,40,.10); noshade(disc(None,(-34,260,30),(0,-1,0),13,mat('#fff0c4',1.05,1,False),28)); P=lib('pixler'); P.crossed(0,4.6,pi); P.hesco(-14,24,18); J=sol(0,(-1.25,7.4,0),pi-.15,None,gog=None); join(J,lambda t:(pose(J,head=(-.45,0,0),body=(-.05,0,0)),reach(J,'R',(.08,.24,.02),(1,-.4,-.4)),reach(J,'L',(-.06,.26,.04),(-1,-.4,-.4)))); return lambda t:aim(s.camera,V((-.20+.08*t,1.55+.12*t,.95)),V((-.04,4.6,.72)),33,.0)
def refinery(x,y):
    e=empty('ref',None,(x,y,0)); A,B,C=mat('#7f7c80'),mat('#9a949a'),mat('#68666e'); [tube((a,b,0),(a,b,h),r,r,(A,B,C)[i%3],e,10) for i,(a,b,h,r) in enumerate(((-34,0,26,2.2),(-26,6,34,1.8),(-14,0,22,3.0),(0,4,40,1.6),(10,0,28,2.4),(22,6,20,3.4)))]; [tube((a,0,0),(a,0,9),8,8,B,e,14) for a in (40,60,-58)]; [box((70,1.2,1.2),C,e,(-4,-2,z)) for z in (7,12)]; tube((36,10,0),(36,10,52),.9,.7,C,e,7); fl=[noshade(ico(1,mat(('#ff8a2a','#ffc24a','#ffe08a')[i%3],1.3),e,(36,10,54),1,.2,seed=i)) for i in range(5)]; [on(o,lambda t,o=o,i=i:(setattr(o,'location',(36+1.6*i*.8+.5*math.sin(t*9+i),10,54+1.3*i+.6*math.sin(t*11+i*2))),setattr(o,'scale',((2.6-.38*i)*(1+.15*math.sin(t*13+i)),)*3))) for i,o in enumerate(fl)]; return e
def post_set(look=LATE,smoke=True):   # the checkpoint
    s=reset(look); lib('leavey').ground(('#cdb384','#bfa373','#d9c296'),700,44,.25); box((8,300,.08),mat('#8f8a86'),None,(0,110,.0)); quads([((0,1+5*i,.05),(.07,0,0),(0,1.2,0)) for i in range(30)],mat('#e6dfcc')); refinery(-6,190); litter('stones',260,(-14,14),(2,40),None,3,lambda x,y:abs(x)<4.2,1.2,('#b8a27a','#a08a66','#cbb68e'))
    for i,(x,y,r) in enumerate(((-3.0,15,.25),(1.0,17.5,-.2),(4.6,15,.1))): loft([[(x-1.3,y-.30,0),(x+1.3,y-.30,0),(x+1.3,y+.30,0),(x-1.3,y+.30,0)],[(x-1.25,y-.12,.5),(x+1.25,y-.12,.5),(x+1.25,y+.12,.5),(x-1.25,y+.12,.5)],[(x-1.2,y-.09,1.0),(x+1.2,y-.09,1.0),(x+1.2,y+.09,1.0),(x-1.2,y+.09,1.0)]],mat('#c4beb0'),None)
    for x,y in ((-1.7,9.5),(-1.9,12.2),(2.2,13.2)): tube((x,y,.04),(x,y,.72),.17,.04,mat('#e8702a'),None,9); tube((x,y,.34),(x,y,.48),.118,.092,mat('#f4ece0'),None,9); box((.42,.42,.04),mat('#c85a20'),None,(x,y,.05))
    if smoke: q=set(bpy.data.objects); column((14,186,30),44,7,26,5,('#3f3833','#54493f','#6b5c4c'),(.30,.05),.08,fire=False); [o.data.materials.__setitem__(0,mat(('#4a4240','#64584f','#7a6c60')[i%3],.9,.40)) for i,o in enumerate([o for o in bpy.data.objects if o not in q])]; c_=s.cycles; c_.transparent_max_bounces=48; c_.min_transparent_bounces=48
    return s
def s19():   # he turns toward the truck
    h=at('s19',HIT2); s=post_set(); H=lib('leavey').humvee((-2.9,7.2,0),pi+.45); J=sol(0,radio=True,gog=None); v=1.55; y=lambda t:11.7-v*min(t,h)-.8*out((t-h)/.4)*(t>h); K=sol(2,gog=None); join(K,lambda t:(run_(K,7*t+2,.35 if t<h else .1),setattr(K['root'],'location',(-1.55,7.9-.5*t,.05)),setattr(K['root'],'rotation_euler',(0,0,pi-.35)),pose(K,body=(-.2-.5*ease((t-h)/.2),0,0)),carry(K)))
    def f(t):
        q=ease((t-h)/.25); J['root'].location=(.55,y(t),.05-.15*q); J['root'].rotation_euler=(-.55*q,0,pi+.10); run_(J,6.6*min(t,h),.45*(1-q)); pose(J,body=(-.16-.35*q,0,0),head=(.10+.4*q,0,.15*(1-q)))
        if t<h: carry(J)
        else: reach(J,'R',V((.14,.24,.10)).lerp(V((.45,.40,.45)),q)); reach(J,'L',V((-.10,.38,.20)).lerp(V((-.42,.45,.40)),q))
    join(J,f); p=(1.1,13.0,0); flare((p[0],p[1],.2),h-.02,3.6,(0,0,1),30,2,.10); soft(p,h,70,4.5,5.2,seed=5,life=(1.0,2.4),size=(.2,.8),a=.34,cols=('#a88a5e','#8f7450','#c0a070','#7a6244')); lib('nadal').chunks((p[0],p[1],.2),h,5,20,8,.10,('#9a8260','#7a6244','#b09870'))
    return lambda t:aim(s.camera,V((1.35-.18*t,2.1+.12*t,1.50))+shake(t,.012+.35*math.exp(-max(0,t-h)*5)*(t>=h),14),V((.30,11,1.72)),30,.0)
def daze_set():   # lying against the wheel, looking up at them
    s=post_set({**LATE,'fogd':60,'sun':(-.35,.55,.55),'beams':.5,'amb_up':'#b8b4c0'},smoke=False); lib('leavey').humvee((3.3,6.2,0),.35); dst=[soft((rx,7+ry,.3),-2+.4*i,10,3,1.4,seed=i+7,life=(3,5),size=(.3,1.0),a=.14,cols=('#dcc194','#cfb285','#e6cfa4','#c4a678')) for i,(rx,ry) in enumerate(((-2,0),(1,2),(-1,4),(2,5)))]; return s
def s20():   # white. Nothing. Then shapes
    s=daze_set(); J=sol(2,gog=None,arms=None); join(J,lambda t:(run_(J,2.2*t,.25),setattr(J['root'],'location',(-.5+.25*t,7.2-.75*t,.05)),setattr(J['root'],'rotation_euler',(0,0,pi))))
    post(lambda im,t:dazed(im,34-8*ease((t-1.0)/1.7),1-.46*ease((t-.7)/1.9),.03*ease((t-1)/1))); return lambda t:aim(s.camera,V((.05*math.sin(t*.9),1.0,.95)),V((.10*math.sin(t*.7),6,1.45)),28,.10*math.sin(t*.8))
def s21():   # one hand
    s=daze_set(); J=sol(4,gog=None,arms=None); H=lib('leavey'); [bpy.data.objects.remove(o) for o in list(J['foreR'].children) if o.name.startswith('ico')]; g,fs=H.hand(J['foreR'],(0,0,-.25),(-pi/2,0,pi),'#a8714c',DES,1.18); H.grip(fs,.03); w=lambda t:math.sin(t*1.75-.5)
    def f(t):
        pose(J,body=(-.34,.05*w(t),0),head=(-.08,0,.06*w(t)),legL=1.45,shinL=-1.45,legR=-.05,shinR=-1.50); J['root'].location=(.16,2.62,-.38); J['root'].rotation_euler=(0,0,pi+.08); reach(J,'L',(-.28,.40,.10),(-1,-.3,-.4)); reach(J,'R',(.50+.17*w(t),.34,.80-.05*w(t)**2),(1,-.2,-.5))
    join(J,f); lamp((-.5,1.2,1.9),'#ffe6c0',1.2,3.5,beam=0,shadow=False)
    def see(im,t):
        cv2,np=_np(); k=ease(t/2.3); return dazed(im,20*(1-k)+2.0,.50-.42*k,.040*(1-.6*k)*math.cos(t*1.1))
    post(see); return lambda t:aim(s.camera,V((.05*math.sin(t*.9),.35,1.06)),V((-.06,2.7,1.14)),27,.09*math.sin(t*.8+.6))
def tent(look=WARD):
    s=reset(look); box((9,12,.1),mat('#a8a294'),None,(0,2,-.05)); C=mat('#c9bea0@cloth'); loft([[(-3,y,0),(-3,y,2.0),(0,y,3.1),(3,y,2.0),(3,y,0)] for y in (5.0,5.1)],C,None); [noshade(quads([((sx*3,2,1.0),(0,6,0),(0,0,1.0)),((sx*1.5,2,2.55),(0,6,0),(1.5*sx,0,-.55))],C)) for sx in (1,-1)]; [tube((x,4.9,0),(x,4.9,h),.04,.04,mat('#8a8c90'),None,6) for x,h in ((-1.5,2.55),(0,3.1),(1.5,2.55))]; P=lib('pirga'); P.bed((-1.5,3.4,0),pi/2,'#8a9a80',None,'#c9ccc8'); box((.9,.5,.8),mat('#8f9a7c'),None,(1.7,4.1,.4)); box((.5,.35,.25),mat('#d8d8d0'),None,(1.6,4.05,.92)); [tube((1.95+.1*i,4.05,.80),(1.95+.1*i,4.05,.98),.035,.035,mat(c),None,8) for i,c in enumerate(('#e8f0f0','#c88a4a'))]; return s
def s22():   # not a scratch
    s=tent(); b,h,P=face((0,2.3,.58),pi,1.0,False); on(b,lambda t:(setattr(b,'rotation_euler',(0,.035*math.sin(t*1.5),pi)),setattr(b,'location',(.02*math.sin(t*1.5),2.3,.58)))); on(h,lambda t:setattr(h,'rotation_euler',(-.10*ease(t/1.2)+.02*math.sin(t*3),.10*math.sin(t*1.5+.5),.18-.30*ease((t-.6)/1.1)))); shut_=P['lids']; [on(o,lambda t,o=o:setattr(o,'hide_render',not(.95<t<1.12 or 1.95<t<2.25))) for o in shut_]; motes(30,((-1.5,1.5),(.8,3.6),(.6,2.2)),3); return lambda t:aim(s.camera,V((-.30+.10*t,.42+.06*t,1.16)),V((0,2.3,.96)),35,.0)
def s23():   # the floor will not stay level
    s=reset({**WARD,'sun':(.15,.80,.45),'sunc':'#ffe6c0','sunp':2.6,'amb_up':'#9aa6b8','amb_dn':'#85858c'}); W=mat('#b9c4c2'); box((3.0,18,.1),mat('#9a9c98'),None,(0,6,-.05)); [box((.1,18,2.9),W,None,(sx*1.5,6,1.45)) for sx in (1,-1)]; [box((.04,18,.95),mat('#8fa4a4'),None,(sx*1.44,6,.48)) for sx in (1,-1)]; noshade(box((3.1,18,.1),mat('#d4d8d2'),None,(0,6,2.95))); noshade(box((3,.1,2.9),mat('#fff4d8',1.0),None,(0,15,1.45))); [box((.10,1.0,2.15),mat('#7f8f94'),None,(sx*1.46,y,1.08)) for sx,y in ((-1,4),(1,6.5),(-1,8.5),(1,11))]; [noshade(box((.9,.30,.05),mat('#fff8e8',1.2),None,(0,y,2.88))) for y in (3.5,7,10.5)]; quads([((0,.5*i,.004),(1.4,0,0),(0,.012,0)) for i in range(28)],mat('#888a88'))
    J=sol(0,gog=None,arms=None); J2=J; [bpy.data.objects.remove(o) for o in list(J['head'].children) if o.name.startswith('helmet') or (o.name.startswith('box') and o.location.y>.15)]; [bpy.data.objects.remove(o) for o in list(J['body'].children) if o.name.startswith('vest') or (o.type=='MESH' and o.name.startswith('box'))]; v=.62; x=lambda t:.80+.16*math.sin(t*2.4); join(J,lambda t:(lib('leavey').pwalk(J,t,.95,0,arms=False),pose(J,body=(-.10,.16*math.sin(t*2.4+.5),0),head=(-.22,.10*math.sin(t*2.4),0)),setattr(J['root'],'location',(x(t),3.9+v*t,0)),setattr(J['root'],'rotation_euler',(0,0,.12*math.sin(t*2.2))),reach(J,'L',(-.46,.16+.08*math.sin(t*5),.20),(-1,-.3,-.2)),lib('walsh').to(J,'R',(1.42,4.15+v*t+.10*math.sin(t*3),1.18))))
    return lambda t:aim(s.camera,V((-.25+.12*math.sin(t*1.9),.75+.30*t,1.45)),V((.35,6.5+.4*t,1.20)),29,.15*math.sin(t*1.9+.3))
MEDL=dict(sun=(-.45,-.62,.55),sunc='#fff0d0',sunp=2.5,amb_up='#a8acc0',amb_dn='#7c7484',fog='#2c3350',fogd=0,sky_top='#1e2440',sky_hor='#343d62',sky_bot='#1e2440',ao=.3,beams=.15,plain=True)
def s24():
    s=reset(MEDL); box((16,.2,14),mat('#33406a@cloth'),None,(0,1.6,0)); e=empty('m'); lib('fike').medal(e,False,False); on(e,lambda t:setattr(e,'rotation_euler',(0,.02*math.sin(t*3),.30*math.exp(-t*1.2)*math.cos(t*3.4)))); motes(26,((-2,2),(-3,0),(-1,3.4)),3,(.006,.014)); return lambda t:aim(s.camera,V((.4-.15*t,-8.4+.45*t,1.9)),V((0,0,1.10)),35,.0)
def arcom(par):   # Army Commendation Medal. Front faces -Y, back +Y: an empty panel between the words
    G,G2,G3=mat('#c8964a'),mat('#e4b768'),mat('#a87a38'); hx=lambda r,y:[(r*math.sin(pi*i/3),y,r*math.cos(pi*i/3)) for i in range(6)]; loft([hx(.96,.08),hx(1.0,.05),hx(1.0,-.05),hx(.96,-.08)],G,None,par); loft([hx(.86,-.081),hx(.84,-.05)],G3,None,par) if 0 else None
    e=empty('eagle',par,(0,-.085,0)); body=[(-.10,-.36),(.10,-.36),(.14,-.02),(.08,.26),(-.08,.26),(-.14,-.02)]; loft([[(x,0,z) for x,z in body],[(x*.7,-.07,z*.9) for x,z in body]],G2,None,e); [loft([[(sx*x,0,z) for x,z in ((.10,.16),(.34,.44),(.62,.40),(.58,.10),(.40,-.12),(.12,-.06))],[(sx*x*.94,-.045,z*.94) for x,z in ((.10,.16),(.34,.44),(.62,.40),(.58,.10),(.40,-.12),(.12,-.06))]],G2,None,e) for sx in (1,-1)]; ico(.10,G2,e,(.03,-.04,.36),1); loft([[(x,-.07,z) for x,z in ((-.13,.10),(.13,.10),(.13,-.06),(0,-.20),(-.13,-.06))],[(x*.9,-.11,z*.9) for x,z in ((-.13,.10),(.13,.10),(.13,-.06),(0,-.20),(-.13,-.06))]],G,None,e); [quads([((sx*(.20+.10*j),-.048,.30-.06*j),(.012,0,0),(0,0,.13))],G3,e) for sx in (1,-1) for j in range(4)]; [tube((x,-.03,-.46),(x*1.6,-.03,-.56),.02,.008,G2,e,5) for x in (-.24,-.12,0,.12,.24)]
    bk=empty('back',par,(0,.082,0),(0,0,pi)); letters('FOR MILITARY',.17,G3,bk,(0,-.006,.34)); letters('MERIT',.17,G3,bk,(0,-.006,-.52)); loft([[(x,0,z) for x,z in ((-.66,-.19),(.66,-.19),(.66,.19),(-.66,.19))],[(x*.97,-.02,z*.9) for x,z in ((-.66,-.19),(.66,-.19),(.66,.19),(-.66,.19))]],G2,None,bk); [tube((sx*(.10+.11*i),-.015,-.72+.035*i),(sx*(.20+.11*i),-.015,-.64+.035*i),.022,.006,G2,bk,4) for sx in (1,-1) for i in range(4)]
    loft([[(-.16,.03,.95),(.16,.03,.95),(.16,-.03,.95),(-.16,-.03,.95)],[(-.30,.03,1.16),(.30,.03,1.16),(.30,-.03,1.16),(-.30,-.03,1.16)]],G,None,par); x=-.62; GR,WH_=mat('#2f6b45'),mat('#f0ede2')
    for w,c in ((.06,WH_),(.34,GR),(.035,WH_),(.06,GR),(.035,WH_),(.06,GR),(.06,WH_),(.06,GR),(.035,WH_),(.06,GR),(.035,WH_),(.34,GR),(.06,WH_)): box((w,.05,1.5),c,par,(x+w/2,0,1.90)); x+=w
    v=empty('v',par,(0,-.04,1.86)); [loft([[(sx*.02,0,-.17),(sx*.02+.0,0,-.07),(sx*.15,0,.17),(sx*.25,0,.17)],[(sx*.02,-.035,-.16),(sx*.02,-.035,-.07),(sx*.16,-.035,.16),(sx*.24,-.035,.16)]],G2,None,v) for sx in (1,-1)]
def s25():
    s=reset({**MEDL,'sky_hor':'#3a5a50','sky_top':'#1c3430','sky_bot':'#1c3430'}); box((16,.2,14),mat('#3a4a48@cloth'),None,(0,1.9,0)); e=empty('m'); arcom(e); on(e,lambda t:setattr(e,'rotation_euler',(0,.02*math.sin(t*3),.42*math.exp(-t*1.3)*math.cos(t*3.6)))); motes(26,((-2,2),(-3,0),(-1,3.4)),3,(.006,.014)); return lambda t:aim(s.camera,V((.5-.2*t,-8.0+.6*t,1.25)),V((0,0,.72)),35,.0)
def s26():   # it turns over
    s=reset({**MEDL,'sky_hor':'#3a5a50','sky_top':'#1c3430','sky_bot':'#1c3430'}); box((16,.2,14),mat('#3a4a48@cloth'),None,(0,2.4,0)); e=empty('m'); arcom(e); on(e,lambda t:setattr(e,'rotation_euler',(0,.015*math.sin(t*2.4),pi*ease((t-.15)/1.15)+.05*math.sin(t*2)*(t>1.3)))); motes(26,((-2,2),(-3,0),(-1,3.4)),3,(.006,.014)); k=lambda t:ease((t-1.0)/2.3); return lambda t:aim(s.camera,V((.15,-6.8+3.0*k(t),.85-.62*k(t))),V((0,0,.48-.52*k(t))),35,.0)
def s27():   # the bank again. All of them
    s=canal({**NITE,'sun':(.10,.80,.30),'sunp':2.7,'fogd':150,'beams':.5,'sky_hor':'#5a70b4','fog':'#3c5090'},ripple=.010,near=3.4); noshade(disc(None,(60,900,250),(0,-1,-.2),34,mat('#eef4ff',1.15,1,False),30)); R=random.Random(4)
    for i,x in enumerate((-2.55,-1.55,-.55,.45,1.45,2.5)): y=6.75+.12*(i%3); J=sol(i,(x,y,cz(x,y)),pi+.10*(i%3-1),'rifle' if i in(0,3,5) else None,radio=i==2,gog='up'); join(J,lambda t,J=J,i=i:(pose(J,head=(-.06+.02*math.sin(t*1.5+i),0,.10*math.sin(t*.9+i*2)),body=(-.02+.008*math.sin(t*2+i),0,0),legL=(.03,.05,0),legR=(-.03,-.05,0)),i not in(0,3,5) and (reach(J,'R',(.31,.10,-.10),(.7,-.8,-.3)),reach(J,'L',(-.31,.10,-.10),(-.7,-.8,-.3)))))
    k=lambda t:ease(t/2.85); return lambda t:aim(s.camera,V((.15,.6-3.2*k(t),.95+.25*k(t))),V((0,7,1.35)),29,.0)
COUNT_SHOTS=()
LABELS=[(0,3.3,['TRUE STORY'],285),(8.4,10.55,['RICHARD GERBETH JR.','LAKE CARMEL, NEW YORK'],285),(10.9,13.1,['U.S. NAVY, 1991'],285),(13.4,15.3,['IRAQ, 2004'],285),(17.9,19.5,['SEPTEMBER 18, 2004','SALAH AD DIN PROVINCE, IRAQ'],285),(47.4,49.4,['SPC. SEGUN AKINTADE','OCTOBER 28, 2004'],285),(49.7,51.8,['NOVEMBER 16, 2004'],285),(66.5,68.4,['MAY 2016'],285)]
SOURCE=(72.0,'SOURCE: NATIONAL PURPLE HEART HONOR MISSION')
HITS=[(HIT1,2),(HIT2,3)]
FLASHES=[(HIT2,.14)]
INSERTS=[(63.95,66.1,'number',dict(to=7,label='YEARS, AND MORE'))]
