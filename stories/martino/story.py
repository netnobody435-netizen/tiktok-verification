"""Amanda Martino: a wireman. Her work was to let other voices through. Then she had to send her own."""
import random
from lp import *
SLUG='martino'; FPS=30; END=75.0; PCT=67; REAL=True
VOICE='am_michael'; SPEED=1.2
SAY={'2008':'two thousand eight','2013':'twenty thirteen','Martino':'Mar-teeno','Lobraico':'Lo-bray-co','TJ':'T. J.',"I'm OK":"I'm okay","she's OK":"she's okay"}
L=[
("s01","I'm OK. She says it about a hundred times.",0.35),
("s02","She can't feel her left side.",0.55),
("s03","Amanda Martino, from Long Island, New York.",0.3),
("s04","She leaves college to join the Marines.",0.35),
("s05","They make her a wireman. Phones. Switchboards.",0.35),
("s06","Iraq, 2008. At night, she helps wire a whole building.",0.25),
("s07","So that other people's voices can get through.",0.45),
("s08","She finishes college, runs two gyms, then joins the Air National Guard.",0.4),
("s10","Afghanistan, 2013. She's a gunner.",0.4),
("s11","August 10. They're parked beside a road.",1.45),
("s12","She remembers the blast, and the smoke.",0.35),
("s13","I'm OK, she says. I'm OK.",0.4),
("s14","Now she has to call home. What do you tell your father?",0.45),
("s15","He's at the movies.",0.5),
("s16","She's OK, she says. But she has to go to the hospital.",0.35),
("s17","A brain injury. A week of rest. She wants her crew.",0.4),
("s18","In September, they lose one of their own. TJ Lobraico.",0.55),
("s20","October 18. A motorcycle rides up and down the road.",0.35),
("s20b","Then, it drives into the truck called Charlie.",1.35),
("s21","Six are hurt. She is one. Again.",0.45),
("s22","Home again. Two Purple Hearts.",0.35),
("s23","Then, on a parkway, something shines by the road.",1.2),
("s24","And she's back there.",0.7),
("s25","Even a child's balloon can do it.",0.7),
("s26","She lands her dream job, in pro basketball.",0.35),
("s27","Now she has something new to tell herself.",0.4),
("s28","Not that she's OK. That she's home.",0.75),
]
T={'s01':(0,2.85),'s02':(2.85,4.6),'s03':(4.6,7.5),'s04':(7.5,9.9),'s05':(9.9,12.65),'s06':(12.65,16.3),'s07':(16.3,18.85),'s08':(18.85,21.15),'s08b':(21.15,23.3),'s10':(23.3,26.0),'s11':(26.0,29.6),'s12':(29.6,31.75),'s13':(31.75,33.7),'s14':(33.7,35.2),'s14b':(35.2,36.85),'s15':(36.85,38.3),
   's16':(38.3,40.0),'s16b':(40.0,41.7),'s17':(41.7,44.75),'s18':(44.75,48.6),'s20':(48.6,52.3),'s20b':(52.3,55.85),'s21':(55.85,58.05),'s22':(58.05,59.95),'s23':(59.95,62.65),'s23b':(62.65,63.65),'s24':(63.65,65.25),'s25':(65.25,67.55),'s26':(67.55,70.35),'s27':(70.35,72.55),'s28':(72.55,75.0)}
B1,B2,POP=28.75,54.85,67.14
_reset=reset
def reset(look): s=_reset(look); c=s.cycles; c.use_adaptive_sampling=True; c.adaptive_min_samples=2; c.adaptive_threshold=.02; c.samples=3; LOOK["beam_rays"]=6; return s
import importlib.util as _iu
SK,HR='#dba582','#33211a'                                  # face, hair and clothes are invented
DES=('#c9b084','#a98c62','#d9c49c'); OCP=('#8f8a66','#727850','#a89f78'); VST='#7b7553'; ABU=('#9aa08f','#858c7c','#b0b3a2')
def lib(n):   # models already built for earlier films
    k='_lib_'+n.replace('-','_')
    if k not in globals():
        sp=_iu.spec_from_file_location(k,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..',n,'story.py')); m=_iu.module_from_spec(sp); sp.loader.exec_module(m); globals()[k]=m
        if n=='leavey': m.HAIR,m.SKN=HR,SK
        if n=='stasney': m.ACU,m.VEST=OCP,VST
        if n=='pixler': m.ACU,m.VEST=OCP,VST
        if hasattr(m,'lib'): m.lib=lib
    return globals()[k]
def on(o,f): ANIM.append((o,f))
def at(n,x): return x-T[n][0]
def noshade(o): o.visible_shadow=False; return o
def soft(*a,**k):
    if 'cols' in k: k['cols']=(tuple(k['cols'])*4)[:4]
    lib('kaczmarek').soft(*a,**k); c=bpy.context.scene.cycles; c.transparent_max_bounces=14; c.min_transparent_bounces=14
def join(J,fn): lib('leavey').pjoin(J,fn)
def to(*a): lib('walsh').to(*a)
def dn(s,loc,tgt,lens=30,up=(0,1,0)): lib('stasney').look_at(s.camera,V(loc),V(tgt),up,lens)
def motes(n,b,seed=1,r=(.002,.006),drift=(.03,.01,.02),cols=('#ffe6b0','#ffd694')): lib('leavey').dust(n,b,seed,r,cols,drift)
# ---------------------------------------------------------------- looks
NIGHT=dict(sun=(-.45,.45,.60),sunc='#a8bcf2',sunp=1.5,amb_up='#6676ae',amb_dn='#485078',fog='#2f3f70',fogd=110,sky_top='#0d1838',sky_hor='#43558e',sky_bot='#2f3f70',ao=.4,beams=.35,mist=5)
CABN=dict(sun=(.3,-.5,.8),sunc='#b8c8f0',sunp=.5,amb_up='#8088a6',amb_dn='#6b6878',fog='#3a4160',fogd=0,sky_top='#1a2444',sky_hor='#26335c',sky_bot='#1a2444',ao=.3,beams=.15,mist=20,plain=True)
DAY=dict(sun=(-.60,-.34,.46),sunc='#ffe9c8',sunp=3.1,amb_up='#a6b9dc',amb_dn='#97826a',fog='#dfd6c8',fogd=330,sky_top='#4f8cc8',sky_hor='#f0e6d4',sky_bot='#d8c8ac',ao=.8,beams=.12)
HOME=dict(sun=(-.50,-.50,.55),sunc='#fff0cc',sunp=3.0,amb_up='#a8c4ec',amb_dn='#87906c',fog='#dce8e4',fogd=420,sky_top='#3f8ad4',sky_hor='#eef2dc',sky_bot='#c8d4b4',ao=.7,beams=.12)
EVE=dict(sun=(-.60,.52,.22),sunc='#ffb070',sunp=2.8,amb_up='#908ebc',amb_dn='#8a6660',fog='#e6ae8a',fogd=230,sky_top='#4d5a98',sky_hor='#ffc792',sky_bot='#dca07c',ao=.6,beams=.3)
INDOOR=dict(sun=(-.45,-.50,.65),sunc='#fff0d4',sunp=2.1,amb_up='#aab4c4',amb_dn='#8c8a8c',fog='#c8ccd0',fogd=0,sky_top='#9fb0c0',sky_hor='#dfe4e4',sky_bot='#b0b4b8',ao=.4,beams=.15,mist=20,plain=True)
DARKROOM=dict(sun=(0,.9,.35),sunc='#a8bcf0',sunp=.35,amb_up='#4c587e',amb_dn='#3a4262',fog='#1c2440',fogd=0,sky_top='#141b34',sky_hor='#1c2440',sky_bot='#141b34',ao=.3,beams=.3,mist=30,plain=True)
DC=('#c9ae82','#b89b70','#d8c096','#a98c62')
# ---------------------------------------------------------------- Amanda
def amy(cols=OCP,loc=(0,0,0),rot=0,arms=None,gear=True): return lib('leavey').trooper(cols,VST if cols is not DES else '#8a734c',SK,HR,1.66,loc,rot,5,True,gear,arms)
def mate(i,loc=(0,0,0),rot=0,arms='rifle',gear=True,cols=OCP): return lib('leavey').trooper(cols,VST if cols is not DES else '#8a734c',('#dca57e','#c98f68','#e0ae88','#8a5a3c','#d9a27c')[i%5],('#6a4527','#2b2018','#4a321f','#1d1512','#7a5a34')[i%5],(1.78,1.82,1.75,1.80,1.74)[i%5],loc,rot,i+3,False,gear,arms)
def hair_(h,loose=False):   # a hairline, a part, tied back; loose: spread round the head
    M=[mat(HR),mat('#402b22')]; n=18; sm=lambda q:max(0,min(1,q))**2*(3-2*max(0,min(1,q))); A=[2*pi*i/n for i in range(n)]
    rg=lambda w,d,z,y0=-.006:[(w*math.cos(a),d*math.sin(a)+y0,z) for a in A]; low=[(.166*math.cos(a),.182*math.sin(a)-.006,(.12+.195*sm((math.sin(a)+.05)/.95)) if math.sin(a)>-.05 else .10) for a in A]
    loft([low,rg(.164,.180,.335),rg(.140,.156,.395),rg(.090,.105,.432),rg(.015,.02,.443)],M,lambda p:int(abs(p.center.x*41+p.center.z*17))%3==0,h,'hair')
    if loose:
        rd=random.Random(3)
        for i in range(46): a=-.45+4.05*i/45; L=rd.uniform(.16,.30); c,q=math.cos(a),math.sin(a); tube((.12*c,-.13,.22+.14*q),((.12+L)*c+rd.uniform(-.04,.04),-.15,.22+(.14+L*.8)*q+rd.uniform(-.04,.04)),.030,.006,M[i%2],h,4)
def face(shirt=OCP,civil=False,cap=False,helm=False,vest=False,mouth=False,loose=False):
    """portrait. P: lids, mouth (open)"""
    L=lib('leavey'); b,h=L.megan_bust(cap,shirt if not civil else (shirt,)*3,civil); P={}
    if vest: loft([ring_z(-.9,.37,.26),ring_z(-.2,.385,.262),ring_z(.03,.32,.232),ring_z(.10,.24,.215)],mat(VST),None,b,'vest'); [box((.17,.05,.20),mat('#6b6748'),b,(x,.262,-.42)) for x in (-.2,0,.2)]
    if helm: L.helmet(h,shirt,1.12,.30); [tube((sx*.150,.05,.20),(sx*.06,.12,0),.010,.010,mat('#6b705e'),h,4) for sx in (1,-1)]
    if not(cap or helm): hair_(h,loose)
    [setattr(o,'scale',(1,1,.5)) for o in h.children if o.type=='MESH' and abs(o.location.z-.23)<.004]; [setattr(o,'scale',(1.06,1,1.16)) for o in h.children if o.type=='MESH' and abs(o.location.z-.192)<.003]
    if civil:
        for o in list(b.children):
            if o.name.startswith('collar') or (o.name.startswith('box') and abs(abs(o.location.x)-.19)<.02): bpy.data.objects.remove(o)
            elif o.name.startswith('tee'): o.data.materials[0]=mat(SK); o.scale=(1.25,1.02,1)
    P['lids']=[box((.060,.022,.042),mat(SK),h,(x*.058,.161,.194),(0,0,-x*.25)) for x in (-1,1)]; [setattr(o,'hide_render',True) for o in P['lids']]
    P['mouth']=noshade(box((.050,.012,.030),mat('#5a2420'),h,(0,.1585,.076))); P['mouth'].hide_render=not mouth; return b,h,P
def blink(P,*W): [on(o,lambda t,o=o:setattr(o,'hide_render',not any(a<t<b for a,b in W))) for o in P['lids']]
def talk(P,f): m=P['mouth']; m.hide_render=False; on(m,lambda t:setattr(m,'scale',(1-.25*f(t),1,max(.05,f(t)))))
def flat(b,loc):   # lying on her back, top of the head toward +Y
    b.rotation_euler=Matrix(((-1,0,0),(0,0,1),(0,1,0))).to_euler(); b.location=loc
def smudge(h): [noshade(quads([((x,y,z),(r,0,0),(0,0,r*.6))],mat('#a98a62'),h)) for x,y,z,r in ((-.066,.158,.128,.015),(.072,.154,.112,.012),(.03,.166,.268,.016))]
def litter_(w=.27): G=mat('#5f6a48@cloth'); box((2*w,2.3,.04),G,None,(0,-.25,-.03)); [tube((sx*(w+.02),-1.5,-.02),(sx*(w+.02),.98,-.02),.024,.024,mat('#3c4034'),None,7) for sx in (1,-1)]
def truck(gun=True,**k):   # the gun on the roof is aimed from a seat inside
    C=lib('stasney').cougar(gunner=False,**k); t=C['turret']; [bpy.data.objects.remove(o) for o in list(t.children)]
    K,M,D=mat('#2a2826'),mat('#a8926a'),mat('#d9c69c'); tube((0,0,-.02),(0,0,.16),.34,.28,M,t,10); box((.16,.26,.34),M,t,(0,0,.32)); box((.20,.62,.20),D,t,(.0,.10,.56)); tube((0,.40,.58),(0,1.45,.58),.030,.024,K,t,6); box((.20,.24,.26),M,t,(-.25,.05,.58)); box((.24,.24,.24),K,t,(.26,.10,.60)); noshade(disc(t,(.26,.225,.62),(0,1,0),.07,mat('#5f8fa0'),10)); return C
def park(C,x,y,r=0): C['root'].location=(x,y,0); C['root'].rotation_euler=(0,0,r); return C
def beams_(C,y=3.2,on_=True):   # lit headlights
    [noshade(ico(.11,mat('#fff1c8',3),C['root'],(sx*.70,3.16,1.15),1)) for sx in (1,-1)]
# ---------------------------------------------------------------- the back of the truck, at night
def back(seed=1):
    s=reset(CABN); box((2.3,4.6,.08),mat('#565a5e'),None,(0,0,-.62)); W,L=mat('#8d8a78'),mat('#a39e88')
    for sx in (1,-1):
        box((.10,4.6,2.0),W,None,(sx*1.10,0,.30)); box((.46,4.4,.10),mat('#4c5440'),None,(sx*.82,0,-.16)); [box((.05,.07,1.9),L,None,(sx*1.03,y,.3)) for y in (-1.9,-.9,.2,1.3)]
    return s
def s01():   # from straight above
    s=back(); litter_(); b,h,P=face(mouth=True); flat(b,(0,0,0)); smudge(h); lamp((.55,.55,1.15),'#ffcf94',3.0,3.2,beam=.2,shadow=False); lamp((-.9,-1.2,1.0),'#8fb0ff',2.2,3.0,beam=0,shadow=False,on=lambda t:.3+.7*max(0,math.sin(t*3.4)))
    talk(P,lambda t:.55*max(0,math.sin((t-.02)*9))*(t<.72)+.85*max(0,math.sin((t-.95)*8.2))*(t>.95 and t<2.6)); blink(P,(.84,.95),(2.02,2.12)); on(h,lambda t:setattr(h,'rotation_euler',(.03*math.sin(t*4),0,.10*math.sin(t*2.1)))); [box((.20,.22,.46),mat(OCP[0]),None,(sx*.72,y,-.02),(0,0,.1*sx)) for sx,y in ((1,-.35),(-1,-.60),(1,.35))]; [box((.13,.34,.12),mat(OCP[1]),None,(sx*.50,y,.22)) for sx,y in ((1,-.35),(-1,-.60))]
    return lambda t:dn(s,V((.05-.04*t,-.30+.03*t,2.05-.16*t))+shake(t,.022,5),(.0,.06,.05),31,(.10-.06*t,1,0))
def s02():   # the hand that does not answer
    s=back(); litter_(); L=lib('leavey'); lamp((.35,.5,1.0),'#ffcf94',3.0,3.0,beam=.2,shadow=False)
    a,fa=L.hand(None,(-.02,-.10,.035),(0,0,.25),SK,OCP,1.35); a.scale=(-1.35,1.35,1.35); a.rotation_euler=(pi,0,.0); a.rotation_euler=(0,pi,-.12); L.grip(fa,.16)
    c,fc=L.hand(None,(.30,-.3,.3),(0,0,0),'#5c6152',OCP,1.5); k=lambda t:ease((t-.12)/.55); on(c,lambda t:(setattr(c,'location',V((.42,-.34,.34)).lerp(V((.13,-.10,.115)),k(t))+V((0,0,-.008*max(0,math.sin(t*11))*(t>.8)))),setattr(c,'rotation_euler',(-.10,.25,1.05-.15*k(t))),L.grip(fc,.20+.38*ease((t-.6)/.35)))); [on(x,lambda t:None) for z_ in fc for x in z_ if x]
    return lambda t:dn(s,V((-.10,-.42+.02*t,.98-.06*t))+shake(t,.010,5),(.02,-.06,.0),31,(.0,1,0))
def town(look=HOME): return lib('gerbeth').town(look)
def s03():
    s=town({**HOME,'sun':(.16,-.84,.40),'fogd':260}); b,h,P=face('#4f8a94',True); b.location=(.02,2.05,.74); b.rotation_euler=(0,0,pi); blink(P,(1.7,1.82)); on(h,lambda t:setattr(h,'rotation_euler',(.02*math.sin(t*1.5),0,.50-.55*ease((t-.3)/.9)))); on(b,lambda t:setattr(b,'location',(.02,2.05,.74+.005*math.sin(t*2)))); return lambda t:aim(s.camera,V((.34-.10*t,.24+.05*t,1.26)),V((.02,2.05,1.10)),39,.01)
def s04():   # away from the house, with a bag
    s=town({**HOME,'sun':(-.58,-.42,.45)}); G=lib('patton').guest; G(0,(-5.9,15.6,0),pi-.5,1.72); G(1,(-4.9,15.9,0),pi-.4,1.60,True); J=lib('leavey').civ((0,0,0),pi,'#4f8a94',h=1.66); tube((0,-.06,-.30),(0,.02,.34),.135,.13,mat('#56603f'),J['body'],9).location=(.36,-.08,.12); v=1.35
    join(J,lambda t:(setattr(J['root'],'location',(-.30+.25*t,7.6-v*t,.04)),setattr(J['root'],'rotation_euler',(0,0,pi+.12)),lib('leavey').pwalk(J,t,v,0,arms=False),reach(J,'R',(.34,.18,.42),(1,.2,-.8)),reach(J,'L',(-.30,.05-.16*math.sin(5.9*t),-.12),(-1,-.6,-.2)),pose(J,head=(.02,0,-.55*ease((t-.2)/.4)+.55*ease((t-1.1)/.5))))); return lambda t:aim(s.camera,V((1.0-.1*t,1.2-.35*t,1.15)),V((-.55,7.6-v*t,1.30)),30,.0)
# ---------------------------------------------------------------- wire
CC=('#d9483a','#e8b23a','#3f8fb8','#5f9a54','#e8e0d0','#c8743a')
def cable(a,b,sag,col,r=.011,par=None,n=10):
    P=[V(a).lerp(V(b),i/n)+V((0,-.10*math.sin(pi*i/n),-sag*4*(i/n)*(1-i/n))) for i in range(n+1)]; [noshade(tube(p,q,r,r,mat(col),par,5)) for p,q in zip(P,P[1:])]
def s05():
    s=reset({**INDOOR,'sun':(-.55,-.60,.50),'sunp':1.6,'amb_up':'#8e96a8','amb_dn':'#757078'}); box((3,.1,3),mat('#5f6a5c'),None,(0,.12,1.2)); box((1.46,.10,1.75),mat('#3a3f3c'),None,(0,.04,1.30)); rd=random.Random(4); X=lambda i:-.60+.15*i; Z=lambda j:.72+.17*j
    for i in range(9):
        for j in range(8): tube((X(i),-.012,Z(j)),(X(i),-.028,Z(j)),.030,.026,mat('#b9a05a'),None,9); disc(None,(X(i),-.030,Z(j)),(0,-1,0),.014,mat('#121212'),8); box((.07,.004,.022),mat('#e6e0cc'),None,(X(i),-.013,Z(j)+.055))
    for k in range(13):
        i,j,p,q=rd.randrange(9),rd.randrange(1,8),rd.randrange(9),rd.randrange(1,8)
        if (i,j)==(5,4) or (p,q)==(5,4) or abs(i-p)<2: continue
        cable((X(i),-.07,Z(j)),(X(p),-.07,Z(q)),.10+.02*abs(i-p),CC[k%6]); [tube((x,-.03,z),(x,-.085,z),.015,.013,mat('#22262a'),None,7) for x,z in ((X(i),Z(j)),(X(p),Z(q)))]
    L=lib('leavey'); e,fs=L.hand(None,(0,0,0),(0,0,0),SK,DES,1.15); L.grip(fs,.52); t1=at('s05',11.42); k=lambda t:ease((t-.30)/(t1-.30)); pl=tube((0,0,0),(0,.075,0),.016,.013,mat('#22262a'),None,8); tube((0,.075,0),(0,.115,0),.009,.007,mat('#d8c070'),pl,7); N=10; segs=[noshade(tube((0,0,0),(0,1,0),.011,.011,mat('#e8b23a'),None,5)) for _ in range(N)]
    def f(t):
        p=V((X(5)+.16,-.55,Z(4)-.20)).lerp(V((X(5),-.105,Z(4))),k(t)); pl.location=p; r=ease((t-t1-.25)/.5); e.location=p+V((.035,-.115,-.035))+V((.16,-.30,-.16))*r; e.rotation_euler=(.12,.5,.10)
        Q=[p.lerp(V((.75,-.30,.45)),i/N)+V((0,-.06*math.sin(pi*i/N),-.30*4*(i/N)*(1-i/N))) for i in range(N+1)]
        for o,a,b in zip(segs,Q,Q[1:]): d=b-a; o.location=a; o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Y','Z'); o.scale=(1,d.length,1)
    on(e,f); on(pl,lambda t:None); [on(o,lambda t:None) for o in segs]; g=noshade(ico(.026,mat('#7dffa0',2.4),None,(X(5),-.03,Z(4)+.10),1)); on(g,lambda t:setattr(g,'hide_render',t<t1+.03)); [noshade(ico(.018,mat('#ffb84a',1.6),None,(X(i),-.02,2.11),1)) for i in (1,2,6)]; lamp((X(5),-.22,Z(4)+.10),'#8affb0',.35,1.0,on=lambda t:1.0*(t>t1+.03),beam=0,shadow=False)
    return lambda t:aim(s.camera,V((-.42+.05*t,-1.55+.09*t,1.46)),V((.06,0,1.26)),33,.01)
def s06():   # a building with no light in it yet
    s=reset({**NIGHT,'plain':True,'fogd':70}); C=('#9a968c@block','#8f8b82@block'); box((7,16,.1),mat('#7c7a76'),None,(0,4,-.05)); box((7,.25,3.4),mat(C[0]),None,(0,9,1.7)); [box((.25,5.2,3.4),mat(C[1]),None,(-3.2,y,1.7)) for y in (.0,6.9)]; box((.25,16,3.4),mat(C[1]),None,(3.2,4,1.7)); box((.25,16,1.0),mat(C[1]),None,(-3.2,4,2.9)); box((.25,16,.9),mat(C[1]),None,(-3.2,4,.45)); [box((7,.18,.22),mat('#6d5a45@wood'),None,(0,y,3.30)) for y in (1,3.2,5.4,7.6)]
    [lib('leavey').house(-16-i*7,2+i*8,7,7,4,i) for i in range(3)]; palm((-9,5,0),8,2); G=mat('#b8bec4'); tube((3.02,-3,2.45),(3.02,4.6,2.45),.030,.030,G,None,7); tube((3.02,4.6,2.45),(3.02,4.6,.9),.030,.030,G,None,7); box((.12,.28,.36),mat('#7c868e'),None,(3.02,4.6,.85)); [cable((3.0,5.0+.02*i,2.45),(2.9,8.6,2.2-.25*i),.18,CC[i],.014) for i in range(4)]
    for sx in (1,-1): tube((2.25,3.9+sx*.34,0),(2.45,3.9+sx*.26,1.25),.025,.025,mat('#c8a23a'),None,6)
    [box((.10,.66,.03),mat('#c8a23a'),None,(2.28+.055*i,3.9,.30+.30*i)) for i in range(4)]; box((.34,.62,.04),mat('#c8a23a'),None,(2.34,3.9,1.27)); J=amy(DES,gear=False); L=lib('leavey'); L.cover8(J['head'],DES,.045,.9)
    join(J,lambda t:(setattr(J['root'],'location',(2.32,3.95,1.27)),setattr(J['root'],'rotation_euler',(0,0,-pi/2+.25)),pose(J,body=(-.04,0,0),head=(.38,0,.05)),to(J,'R',(2.96,4.02+.05*math.sin(t*4),2.44)),to(J,'L',(2.94,4.36,2.42))))
    tube((.9,3.0,0),(.9,3.0,1.15),.025,.025,mat('#3a3e44'),None,6); box((.34,.16,.24),mat('#3a3e44'),None,(.9,3.05,1.25),(0,0,-.9)); noshade(quads([((.99,3.12,1.25),(.10,-.12,0),(0,0,.09))],mat('#fff0c8',2.6))); lamp((1.1,3.2,1.35),'#ffdca0',15,9,beam=.35); K=mate(3,(-.9,6.4,0),-pi/2,None,False,DES); join(K,lambda t:(kneel(K,0,-.3),setattr(K['root'],'location',(.9,7.4,K['root'].location.z)),to(K,'R',(1.5,7.45,.5)),to(K,'L',(1.45,7.3,.45))))
    d=tube((-.20,0,0),(.20,0,0),.26,.26,mat('#8a5f3e'),None,12); d.location=(-.6,4.6,.27); tube((-.14,0,0),(.14,0,0),.29,.29,mat('#e8b23a'),d,12); motes(40,((-2,3),(1,7),(.3,3)),4,(.003,.008)); return lambda t:aim(s.camera,V((-1.75+.25*t,-1.3+.35*t,1.35)),V((1.55,4.6,1.52)),29,.0)
def wire(look,speed=26,y0=6,lit=None,seed=4):   # one bead of light on a wire, across the dark land
    s=reset({**look,'bloom':.38}); L=lib('leavey'); L.ground(('#6a6a78','#5f6070','#757484') if look['sunp']<2 else ('#a08a66','#8f7c5e','#b09a74'),900,46,.5,seed); L.poles(0,-26,24); lib('pixler').heavens(260,seed,False,1.1); ridge(700,80,'#26335e',5,2600,200,0,-6); W=mat('#8e98b8'); [noshade(quads([((dx,-26+(i+.5)*26,6.88),(.02,0,0),(0,13,0)) for i in range(23)],W)) for dx in (-.65,.65)]
    Y=lambda t:y0+speed*t; g=noshade(ico(.085,mat('#ffe9a8',3),None,sub=2)); tr=[noshade(tube((0,0,0),(0,-.55,0),.034-.005*i,.030-.005*i,mat('#ffc860',1.7-.25*i),None,6)) for i in range(6)]; on(g,lambda t:setattr(g,'location',(.65,Y(t),6.90))); [on(o,lambda t,o=o,i=i:setattr(o,'location',(.65,Y(t)-.5*i,6.90))) for i,o in enumerate(tr)]; litter('tufts',700,(-14,14),(-10,110),None,3,None,1.3,('#4f5a6c','#465064','#5b6678')); return s,Y
def s07():
    s,Y=wire({**NIGHT,'fogd':190}); H=lib('leavey'); [H.house(x,y,9,8,4,i) for i,(x,y) in enumerate(((-16,62),(18,84),(-24,100),(14,118)))]; [noshade(quads([((x,y,2.2),(.5,0,0),(0,0,.5))],mat('#ffc673',1.6))) for x,y in ((-17.5,57.9),(-14.8,57.9),(16.5,79.9),(19.2,79.9),(12.6,113.9),(-25,95.9))]; return lambda t:aim(s.camera,V((2.7-.2*t,Y(t)-8.0+.6*t,7.8)),V((-.3,Y(t)+9,6.15)),30,-.04+.02*t)
# ---------------------------------------------------------------- home, then again
def s08():   # a gym
    s=reset({**INDOOR,'sun':(.55,-.40,.62)}); box((9,14,.1),mat('#4a4c54'),None,(0,4,-.05)); box((9,.1,3.6),mat('#d8d2c4'),None,(0,8.2,1.8)); box((9,.06,.5),mat('#c8553a'),None,(0,8.14,2.75)); [box((.1,14,3.6),mat('#cdc8bc'),None,(sx*4.2,4,1.8)) for sx in (1,-1)]; K,S=mat('#26282c'),mat('#9aa2a8')
    noshade(box((9,14,.1),mat('#b8b4ac'),None,(0,4,3.62))); [noshade(box((1.6,.3,.06),mat('#fff6e0',1.5),None,(x,y,3.54))) for x in (-2,2) for y in (3,6)]
    for j,z in enumerate((.45,.95,1.45)):
        box((6.4,.42,.05),mat('#5a6068'),None,(0,7.5,z),(.25,0,0))
        for i in range(11): r=.13-.02*j; x=-2.9+.58*i; tube((x,7.3,z+.14),(x,7.62,z+.20),.018,.018,S,None,5); [tube((x,y-.05,z+.15+.1*(y-7.4)),(x,y+.05,z+.15+.1*(y-7.4)),r,r,K,None,8) for y in (7.32,7.62)]
    [tube((sx*3.25,7.5,0),(sx*3.25,7.5,1.7),.04,.04,mat('#5a6068'),None,6) for sx in (1,-1)]
    for x,y in ((-1.9,4.6),(2.0,5.2)): box((.34,1.3,.10),mat('#8a3a32'),None,(x,y,.50)); [tube((x+sx*.5,y+.55,0),(x+sx*.5,y+.55,1.25),.035,.035,S,None,6) for sx in (1,-1)]; tube((x-.95,y+.55,1.22),(x+.95,y+.55,1.22),.018,.018,S,None,6); [tube((x+sx*.72,y+.55,1.22),(x+sx*.84,y+.55,1.22),.23,.23,K,None,12) for sx in (1,-1)]
    J=lib('leavey').civ((0,0,0),pi,'#c8553a',h=1.66); box((.24,.02,.32),mat('#8a6238'),J['body'],(-.02,.34,.20),(-.55,0,0)); box((.21,.01,.28),mat('#f4efe2'),J['body'],(-.02,.326,.215),(-.55,0,0)); v=1.0; join(J,lambda t:(setattr(J['root'],'location',(-.25+.15*t,4.7-v*t,0)),setattr(J['root'],'rotation_euler',(0,0,pi+.05)),lib('leavey').pwalk(J,t,v,0,arms=False),reach(J,'L',(-.14,.33,.10),(-1,-.3,-.5)),reach(J,'R',(.06+.03*math.sin(t*9),.34,.22),(1,-.3,-.5)),pose(J,head=(-.28+.25*ease((t-1.0)/.4),0,-.5*ease((t-1.0)/.4)))))
    return lambda t:aim(s.camera,V((.75-.1*t,-.1-.25*t,1.30)),V((.02,4.7-v*t,1.16)),30,.0)
def s08b():   # Stewart
    s=reset({**DAY,'sun':(-.50,-.55,.50),'fogd':420,'sky_top':'#6f9cc8','sky_hor':'#e8ecec','fog':'#d8dee2','plain':True}); lib('flavio-martinez').hangar_row(s); J=amy(ABU,gear=False); L=lib('leavey'); L.cover8(J['head'],ABU,.045,.9); v=1.25; tube((0,-.02,0),(0,-.02,-.62),.14,.145,mat('#6f7664'),J['foreL'],9).location=(-.12,0,-.30); join(J,lambda t:(setattr(J['root'],'location',(-.2+.2*t,2.6+v*t,0)),setattr(J['root'],'rotation_euler',(0,0,-.20)),L.pwalk(J,t,v,0),pose(J,armL=(.05,-.10,0),foreL=.05))); return lambda t:aim(s.camera,V((-.95,-1.2+.55*t,1.15)),V((.45,4.5+v*t,1.55)),29,.0)
# ---------------------------------------------------------------- Afghanistan
def s10():   # four trucks, hers is the last
    F=lib('flavio-martinez'); s=F.road({**DAY,'fogd':420},trees=False,walls=False); C=lib('stasney'); v=8.5
    for i in range(4):
        D=truck(dist=lambda t:v*t); D['turret'].rotation_euler=(0,0,(.15,.8,-.7,.35)[i]); on(D['root'],lambda t,D=D,i=i:(setattr(D['root'],'location',(0,21+13.5*i-v*t,.02*math.sin(t*17+i))),setattr(D['root'],'rotation_euler',(.006*math.sin(t*13+i),.010*math.sin(t*9+i),pi)))); [soft((sx*1.0,24+13.5*i-v*.22*k,.1),.22*k-.5,5,1.2,.9,seed=i*50+k+(sx>0)*25,life=(1.0,1.8),size=(.2,.7),a=.10,cols=DC) for k in range(0,15) for sx in (1,-1)]
    return lambda t:aim(s.camera,V((-4.7+.1*t,-2.6+.2*t,1.35))+shake(t,.04,8),V((.2,12-1.0*t,2.15)),29,.01)
WN={**NIGHT,'sunp':2.0,'fogd':120,'amb_up':'#7181b8'}
def halt(look=WN,n=3,y0=5.0,gap=10.5,ang=.06):
    F=lib('flavio-martinez'); s=F.road(look,far=False,stones=900,trees=False); lib('pixler').heavens(200,4,False,1.1); ridge(620,110,'#2b3a6c',5,2400,200,0,-8); return s,[park(truck(),1.15,y0+gap*i,pi+ang*(-1)**i) for i in range(n)]
def s11():   # parked
    b=at('s11',B1); s,C=halt(); [beams_(c) for c in C[:1]]; lamp((1.15,1.4,1.2),'#ffe2ae',9,11,((-.05,-1,-.10),40),beam=.5,shadow=False); M=[mate(i+1,(x,y,0),r) for i,(x,y,r) in enumerate(((-2.7,14,1.3),))]; [pose(m,head=(0,0,.3)) for m in M]; on(C[0]['turret'],lambda t:setattr(C[0]['turret'],'rotation_euler',(0,0,.5*math.sin(t*.9)))); on(C[0]['body'],lambda t:setattr(C[0]['body'],'rotation_euler',(-.10*math.exp(-max(0,t-b)*3)*math.sin(max(0,t-b)*13)*(t>b),.16*math.exp(-max(0,t-b)*2.6)*math.cos(max(0,t-b)*11)*(t>b),0)))
    p=(3.15,5.6,.1); lib('volock').flare(p,b-.03,4.0,(0,-.1,1),34,2,.14); lamp((2.9,4.4,1.5),'#ffb060',70,20,on=lambda t:max(0,math.exp(-(t-b)*5.5))*(t>=b-.03),beam=.5,shadow=False); [soft((p[0],p[1]-.2*q,.1+.9*q),b+.03*q,26,2.3+.4*q,2.2+.9*q,seed=60+q,life=(1.4,2.8),size=(.25,1.0),a=.20,cols=('#8a7868','#9c8a76','#6f6058','#b09a80')) for q in range(4)]; lib('stasney').chunks(40,(3.1,5.4,0),1.2,b,zf=0,sp=11)
    return lambda t:aim(s.camera,V((-3.3+.16*t,-3.6+.28*t,1.25))+shake(t,.45*math.exp(-max(0,t-b)*3.2)*(t>=b),14),V((.95,5.0,1.62)),29,.03*math.sin(t*9)*math.exp(-max(0,t-b)*3)*(t>b))
def s12():   # in her seat. Ringing
    s=reset({**CABN,'sun':(.7,-.2,.45),'sunc':'#ffd8a0','sunp':.9,'fogd':7,'fog':'#6d665e','beams':.5,'mist':60}); box((.10,4,2.4),mat('#8d8a78'),None,(-.95,.5,.9)); box((3,.1,2.4),mat('#7f7c6c'),None,(0,1.15,.9)); [box((.05,.07,2.2),mat('#a39e88'),None,(-.88,y,.9)) for y in (-.6,.2,.9)]; box((.62,.16,1.1),mat('#4c5440'),None,(0,.62,.75)); box((.34,.30,.30),mat('#33322f'),None,(-.68,.75,1.35)); box((.30,.06,.26),mat('#33322f'),None,(.62,-.30,1.02),(0,0,-.7)); sc=noshade(quads([((.60,-.33,1.02),(.10,.085,0),(0,0,.10))],mat('#a8c8b0',1.2)))
    on(sc,lambda t:setattr(sc,'hide_render',math.sin(t*41)+math.sin(t*23)>0.2)); b,h,P=face(OCP,helm=True,vest=True); b.rotation_euler=(0,0,pi); b.location=(0,.35,.62); smudge(h); lamp((.35,-.6,1.5),'#ffd8a4',2.6,2.8,beam=.25,shadow=False); blink(P,(0,.55),(.9,1.05),(1.75,1.95)); u=lambda t:ease((t-.25)/.9); on(h,lambda t:setattr(h,'rotation_euler',(-.42+.42*u(t)+.05*math.sin(t*3),.16*(1-u(t)),.30*(1-u(t))+.14*math.sin(t*2.2)))); on(b,lambda t:setattr(b,'location',(.02*math.sin(t*2),.35-.06*(1-u(t)),.62)))
    motes(110,((-1,1),(-1.1,.8),(.5,2.0)),5,(.002,.007),(.05,.02,-.12),('#c8ac80','#a8906c','#e0c8a0')); G=lib('gerbeth'); G.post(lambda im,t:G.dazed(im,5.5*math.exp(-t*1.5)+.5,.85*math.exp(-t*5)+.10*math.exp(-t*.8),.030*math.exp(-t*.9)*math.cos(t*4),1.0)); return lambda t:aim(s.camera,V((.14-.06*t,-1.15+.05*t,1.18)),V((.0,.35,1.06)),33,.08*math.exp(-t)+.02*math.sin(t*2))
def s13():   # four men run with her
    s,C=halt(n=1,y0=9.2); C=C[0]; C['root'].rotation_euler=(0,0,0); C['doorL'].rotation_euler=(0,0,-1.8); C['doorR'].rotation_euler=(0,0,1.8); noshade(box((1.35,.05,1.3),mat('#d8b070',.72),None,(1.15,6.28,1.72))); lamp((1.15,4.6,2.1),'#ffd9a0',5,10,beam=.4,shadow=False); Lp=empty('lit'); v=2.4; y0=-.7; [tube((sx*.27,-1.15,0),(sx*.27,1.15,0),.022,.022,mat('#3c4034'),Lp,6) for sx in (1,-1)]; box((.50,2.1,.03),mat('#5f6a48@cloth'),Lp,(0,0,-.015)); A=amy(OCP,gear=False); A['root'].parent=Lp; A['root'].location=(0,-.95,.12); A['root'].rotation_euler=(-pi/2,0,pi); A['root'].rotation_euler=(-pi/2,0,0); pose(A,legL=.04,legR=.02,armL=.05,armR=.1)
    for i,(x,y,ph) in enumerate(((-.34,-.95,0),(.34,-.95,1.1),(-.34,1.15,2.2),(.34,1.15,3.3))):
        J=mate(i+1,arms=None); sx=1 if x>0 else -1; S='L' if sx>0 else 'R'; join(J,lambda t,J=J,x=x,y=y,ph=ph,sx=sx,S=S:(setattr(J['root'],'location',(.75+x*1.75+.12*t,y0+y+v*t,0)),lib('walsh').runp(J,7.6*t+ph,.52),pose(J,body=(-.16,0,0)),reach(J,S,(-sx*.30,.05,-.10),(-sx*.4,-.8,-.3))))
    on(Lp,lambda t:setattr(Lp,'location',(.75+.12*t,y0+v*t,.80+.02*math.sin(t*15)))); soft((3,11,.1),-1,18,3,3,seed=4,life=(3,5),size=(.4,1.3),a=.10,cols=('#8a8090','#7a7284','#9a90a0')); return lambda t:aim(s.camera,V((-1.25+.1*t,-3.3+1.5*t,2.95))+shake(t,.05,7),V((.85,1.3+1.8*t,.75)),29,.02)
def phone(par,loc=(0,0,0),rot=(0,0,0),k=1.0): e=empty('ph',par,loc,rot); e.scale=(k,)*3; box((.062,.022,.15),mat('#2c3036'),e); noshade(quads([((0,-.012,.030),(.025,0,0),(0,0,.032))],mat('#bfe8ff',1.3),e)); quads([((-.018+.018*i,-.012,-.015-.016*j),(.006,0,0),(0,0,.005)) for i in range(3) for j in range(4)],mat('#8f98a2'),e); tube((.022,0,.075),(.022,0,.155),.009,.008,mat('#2c3036'),e,6); return e
def s14():   # somebody holds out a phone
    s=back(); lamp((.45,.0,1.45),'#ffd9a4',4.0,3.6,beam=.2,shadow=False); box((3,.1,3),mat('#7f7c6c'),None,(0,2.3,.5)); J=mate(1,(.16,1.30,-.58),pi,None); ph=phone(None,k=1.25); k=lambda t:ease((t-.02)/.5); H=lambda t:V((-.02,.95,.50)).lerp(V((-.03,.76,.66)),k(t))+V((0,0,.005*math.sin(t*7)))
    def f(t): pose(J,body=-.16-.06*k(t),head=(-.10,0,.10)); J['root'].location=(.16,1.30,-.58); to(J,'R',H(t),(.6,-.5,-.6)); reach(J,'L',(-.20,.22,.02),(-1,-.3,-.5)); ph.location=H(t)+V((-.005,-.055,.045)); ph.rotation_euler=(-.20,0,.12)
    join(J,f); on(ph,lambda t:None); return lambda t:aim(s.camera,V((-.06+.02*t,-.10+.05*t,.74))+shake(t,.008,4),V((.02,1.1,.70)),30,.02)
def s14b():   # the same wire, the other way round the world
    s,Y=wire({**NIGHT,'fogd':240,'sky_hor':'#e8a888','sky_top':'#2c3c78','fog':'#6a6090','sun':(-.3,.8,.25),'sunc':'#ffb890','sunp':1.6},34,20,seed=7); return lambda t:aim(s.camera,V((-1.9+.2*t,Y(t)-7.0+.5*t,7.7)),V((1.5,Y(t)+9,6.0)),30,.05-.02*t)
def s15():   # one light in the dark
    s=reset(DARKROOM); box((16,26,.1),mat('#2c2436'),None,(0,8,-.6)); box((16,.2,9),mat('#2a2440'),None,(0,19.2,3)); Sx=noshade(quads([((0,19.0,4.4),(6.2,0,0),(0,0,2.5))],mat('#a8c0e8',1.02))); q=mat('#5f78b4',1); noshade(obj('hills',[(-6.2,18.95,1.9),(6.2,18.95,1.9),(6.2,18.95,4.0),(2.5,18.95,3.3),(-1.2,18.95,4.9),(-4.2,18.95,3.2),(-6.2,18.95,4.1)],[(0,1,2,3,4,5,6)],q)); noshade(disc(None,(3.2,18.96,5.5),(0,-1,0),.6,mat('#fff2d0',1.1),18))
    R=mat('#7a2f3a'); P=mat('#8a3a44'); rd=random.Random(6); row=[box((.60,.16,.78),R,None),box((.10,.55,.10),mat('#3a3040'),None)]; Q=[]; H=[]
    for j in range(7):
        for i in range(15):
            x=-5.6+.8*i; y=2.2+1.75*j; z=-.05-.10*j; Q+=[(0,(x,y,z),(0,0,0),1),(1,(x+.40,y+.15,z+.05),(0,0,0),1)]
            if rd.random()<.40 and not(j==1 and i==7) and not(j==0 and 5<i<10): H.append((0,(x,y+.22,z+.62),(0,0,0),rd.uniform(.92,1.08)))
    scatter(kit(*row),Q,'seats'); hd=merge([ico(.155,mat('#2a2f4c'),None,(0,0,0),2),loft([ring_z(-.55,.25,.15),ring_z(-.26,.25,.14),ring_z(-.12,.07,.07)],mat('#323858'),None)]); scatter(kit(hd),H,'heads')
    man=merge([ico(.16,mat('#6d7390'),None,(0,0,0),2),loft([ring_z(-.55,.27,.16),ring_z(-.26,.27,.15),ring_z(-.12,.07,.07)],mat('#5a6488'),None)]); man.location=(0,4.15,.50); t1=at('s15',37.30); ph=noshade(quads([((.17,4.44,.36),(.045,0,.01),(0,.05,.065))],mat('#e0f4ff',2.6))); on(ph,lambda t:setattr(ph,'hide_render',t<t1)); g=noshade(ico(.07,mat('#e0f4ff',3),None,(.26,4.30,.44),1)); on(g,lambda t:(setattr(g,'hide_render',t<t1),setattr(g,'scale',(1,1,1)))); on(man,lambda t:setattr(man,'rotation_euler',(-.16*ease((t-t1-.15)/.35),0,-.25*ease((t-t1-.15)/.35)))); lamp((.24,4.48,.55),'#cfeaff',1.7,2.4,on=lambda t:1.0*(t>=t1),beam=.5,shadow=False); lamp((0,17.5,4.4),'#a8c4f4',30,20,flick=.5,beam=.3,shadow=False)
    return lambda t:aim(s.camera,V((-.75+.08*t,.55+.25*t,1.62)),V((.16,6.2,.30)),30,.0)
def s16():   # the phone at her ear
    s=back(); box((3,.1,3),mat('#7f7c6c'),None,(0,1.4,.5)); b,h,P=face(mouth=True); b.rotation_euler=(.12,0,pi); b.location=(0,.45,.0); smudge(h); loft([[(x*1.02,y*1.05,z) for x,y,z in ring_z(zz,w,d,12)] for zz,w,d in ((-.9,.44,.32),(-.30,.47,.33),(-.12,.45,.30))],mat('#8a8f94@cloth'),None,b); L=lib('leavey'); ph=phone(h,(.192,.03,.14),(.12,-.10,pi/2+.25),1.2); e,fs=L.hand(None,(0,0,0),(0,0,0),SK,OCP,1.02); e.parent=h; e.location=(.250,.02,.05); e.rotation_euler=(pi/2+.10,.16,pi/2); L.grip(fs,.42); lamp((.5,-.35,.95),'#ffd9a4',2.6,2.6,beam=.2,shadow=False); lamp((-.7,-.9,.8),'#8fb0ff',1.6,2.6,beam=0,shadow=False,on=lambda t:.3+.7*max(0,math.sin(t*3.1+1)))
    talk(P,lambda t:.75*max(0,math.sin(t*9))*(t<1.25)); blink(P,(.72,.84),(1.3,1.55)); on(h,lambda t:setattr(h,'rotation_euler',(-.06+.02*math.sin(t*3),.05,.14+.05*math.sin(t*2)))); motes(20,((-.6,.6),(-.5,.6),(.0,1.2)),5,(.001,.003)); return lambda t:aim(s.camera,V((.20-.05*t,-1.12+.03*t,.62))+shake(t,.012,5),V((-.02,.45,.37)),34,.01)
def s16b():   # in, fast
    s=lib('walsh').lane_({**NIGHT,'amb_up':'#7181b8'},2,sp=12,first=9); v=12; C=truck(dist=lambda t:v*t); beams_(C); on(C['root'],lambda t:(setattr(C['root'],'location',(.5,31-v*t,.03+.02*math.sin(t*19))),setattr(C['root'],'rotation_euler',(.008*math.sin(t*13),.012*math.sin(t*9),pi)))); lamp((.5,15,1.2),'#ffe6b8',14,22,((0,-1,-.06),35),beam=.6,shadow=False); [soft((.5+sx,34-v*.12*k,.1),.12*k-.2,5,1.1,.8,seed=k+(sx>0)*30,life=(.8,1.5),size=(.15,.5),a=.10,cols=('#8a8ca8','#7a7c98','#9a9cb4')) for k in range(15) for sx in (1,-1)]; return lambda t:aim(s.camera,V((-2.6,2.2+.3*t,.85))+shake(t,.03+.05*t,10),V((.45,14-3*t,1.55)),30,-.02)
def s17():   # a quiet room. Outside they drive
    P_=lib('pixler'); s,b,bag=P_.ward(); J=lib('leavey').trooper(('#cfe0de',)*3,VST,SK,HR,1.66,(0,0,0),0,5,True,False,None); [o.data.materials.__setitem__(0,mat(SK)) for S in 'LR' for o in J['shin'+S].children if o.name.startswith('box')]; noshade(quads([((-1.35,2.872,1.62),(.68,0,0),(0,0,.25))],mat('#c9a878',1)))
    join(J,lambda t:(seat(J,.20,-.06,1.45),setattr(J['root'],'location',(-.62,1.42,J['root'].location.z)),setattr(J['root'],'rotation_euler',(0,0,.62)),pose(J,head=(.04,0,.30*ease((t-.5)/.9))),reach(J,'R',(.10,.36,-.02),(1,-.3,-.5)),reach(J,'L',(-.10,.36,-.02),(-1,-.3,-.5))))
    for i in range(4):
        e=empty('tr',None); D=mat('#4a4438',1); [noshade(quads([((x,0,z),(a,0,0),(0,0,c))],D,e)) for x,z,a,c in ((0,.10,.115,.055),(.135,.075,.04,.03),(-.01,.17,.03,.02),(.03,.195,.05,.006))]; [noshade(disc(e,(x,-.002,.035),(0,-1,0),.035,mat('#2a2620',1),12)) for x in (-.07,.11)]; on(e,lambda t,e=e,i=i:(setattr(e,'location',(-2.25+.62*t-.42*i+.25,2.868,1.60+.003*math.sin(t*20+i))),setattr(e,'hide_render',False),[setattr(c,'hide_render',not(-1.90<e.location.x<-.80)) for c in e.children])); [on(c,lambda t:None) for c in e.children]
    [box((.05,.05,1.3),mat('#efeee6'),None,(x,2.84,1.95)) for x in (-2.07,-.63)]; motes(22,((-2,1),(.2,2.4),(.8,2.2)),2,(.003,.007)); return lambda t:aim(s.camera,V((.50-.10*t,-1.75+.16*t,1.50)),V((-.82,2.0,1.28)),33,.0)
def s18():
    F=lib('flavio-martinez'); s=reset({**EVE,'sun':(-.60,.48,.36),'sunp':3.4,'fogd':150}); lib('leavey').ground(('#a8906c','#9c8462','#b49b76'),600,40,.015); F.peaks(1500,420,5); P=lib('pixler'); noshade(disc(None,(-150,1400,60),(0,-1,0),44,mat('#fff0c4',1.05,1,False),28)); P.crossed(0,3.9,pi); P.hesco(-16,20,20)
    for i,x in enumerate((-1.9,-1.15,-.38,.42,1.2,1.95)):
        J=amy(OCP) if i==3 else mate(i,arms=None); J['root'].location=(x,6.9+.12*(i%2),0); J['root'].rotation_euler=(0,0,pi); pose(J,head=(-.45,0,0),body=(-.03,0,0)); reach(J,'R',(.08,.24,.0),(1,-.4,-.4)); reach(J,'L',(-.06,.26,.02),(-1,-.4,-.4))
    motes(24,((-2,2),(1.5,6),(.1,2)),3,(.004,.010),(.10,.02,.02)); k=lambda t:ease(t/3.9); return lambda t:aim(s.camera,V((.75-.75*k(t),1.05-.15*k(t),.95)),V((.02,3.9,.84)),31,.0)
# ---------------------------------------------------------------- what the gunner sees: black and white, and never a face
def sight(im,t,imp=99,n0=0):
    import cv2,numpy as np
    h,w=im.shape[:2]; r=np.random.default_rng(int(round(t*30))+n0*997); f=im.astype(np.float32); g=f[:,:,0]*.15+f[:,:,1]*.45+f[:,:,2]*.40; g=np.clip((g-118)*1.35+112,8,240); n=cv2.resize(r.normal(0,1,(h//3,w//3)).astype(np.float32),(w,h)); g=g+n*6; g*=1-.13*((np.arange(h)//max(2,h//320))%2)[:,None]
    if t>=imp:
        u=t-imp; st=cv2.resize(r.uniform(0,1,(h//8,w//8)).astype(np.float32),(w,h),interpolation=cv2.INTER_NEAREST); band=(.5+.5*np.sin(np.arange(h)/h*9-u*13))[:,None]; z=60+120*st*(.45+.55*band); k=min(1,max(0,(u-.05)/.12)); g=255*(1-k)+z*k; g*=.92*math.exp(-u*.75)+.10
    c=int(.40*h); x=w//2; a=max(1,w//260); col=235 if t<imp+.05 else 150; v=w//9; o=np.clip(g,0,255).astype(np.uint8)
    for p,q in (((x-3*v,c),(x-v,c)),((x+v,c),(x+3*v,c)),((x,c-2*v),(x,c-v)),((x,c+v),(x,c+2*v))): cv2.line(o,p,q,col,a,cv2.LINE_AA)
    cv2.circle(o,(x,c),a*2,col,-1,cv2.LINE_AA); R=int(.43*w); m=int(.10*w)
    for sx in (1,-1):
        for sy in (1,-1): cv2.line(o,(x+sx*R,c+sy*R),(x+sx*(R-m),c+sy*R),col,a*2,cv2.LINE_AA); cv2.line(o,(x+sx*R,c+sy*R),(x+sx*R,c+sy*(R-m)),col,a*2,cv2.LINE_AA)
    y,xx=np.mgrid[0:h,0:w].astype(np.float32); d=np.hypot((xx/w-.5)*1.0,(y/h-.42)*1.25); return (np.dstack([o*.98,o,o*.96])*np.clip(1.22-d*.95,.2,1)[:,:,None]).astype(np.uint8)
def view(): F=lib('flavio-martinez'); return F.road({**DAY,'sun':(.45,-.45,.55),'fogd':300},far=False,trees=False,stones=900)
def s20():   # past, and back again
    s=view(); m=lib('flavio-martinez').moto(); r=7.6; Y=lambda t:3+r*t if t<1.75 else 3+r*1.75+1.2*math.sin(min(1,(t-1.75)/.45)*pi)-r*max(0,t-2.2)
    on(m,lambda t:(setattr(m,'location',(.05+.9*math.sin(pi*ease((t-1.75)/.45)),Y(t),0)),setattr(m,'rotation_euler',(0,0,-pi*ease((t-1.75)/.45))))); [soft((.05,Y(.13*i)-.6*(1 if .13*i<1.8 else -1),.1),.13*i,4,1.0,.6,seed=i+4,life=(.6,1.2),size=(.12,.42),a=.12,cols=DC) for i in range(28)]; lib('gerbeth').post(lambda im,t:sight(im,t)); q=lambda t:Y(max(0,t-.10)); return lambda t:aim(s.camera,V((-13.0,9.5,2.9))+shake(t,.02,3),V((0,q(t),.20)),58,.0)
def s20b():   # toward the truck
    b=at('s20b',B2); s=view(); C=truck(); park(C,1.3,16.5,0); m=lib('flavio-martinez').moto(); Y=lambda t:(-2.5+15.4*(min(t,b)/b)**1.25); on(m,lambda t:(setattr(m,'location',(-.9+1.9*ease(t/b)**2,Y(t),0)),setattr(m,'rotation_euler',(0,0,-.12)))); [soft((-.9+1.9*ease(.13*i/b)**2,Y(.13*i)-.7,.1),.13*i,4,1.0,.6,seed=i+4,life=(.6,1.2),size=(.12,.42),a=.12,cols=DC) for i in range(18)]; lib('gerbeth').post(lambda im,t:sight(im,t,b,3)); q=lambda t:min(t,b); return lambda t:aim(s.camera,V((-13.0,9.5,2.9))+shake(t,.02,3),V((.4,Y(q(t))*(1-.45*ease(1.3*q(t)/b))+5.9*ease(1.3*q(t)/b),.55)),50-20*ease(1.3*q(t)/b),.0)
def s21():   # six in a row
    F=lib('flavio-martinez'); s=F.road({**DAY,'sun':(-.55,-.50,.42),'fogd':55,'fog':'#d9c298','sky_top':'#9fa8b0','sky_hor':'#e4d0aa'},far=False,trees=False); P=lib('pixler'); soft((-6,17,.3),-2,26,5,5,seed=5,life=(4,6),size=(.5,1.6),a=.08,cols=DC)
    for i in range(6):
        J=amy(OCP) if i==5 else mate(i+1,arms=None); x,y=3.45,13.0-1.55*i; S=(.0,.10,-.06,.05,-.03,0)[i]; join(J,lambda t,J=J,x=x,y=y,i=i,S=S:(P.sitting(J,(x+S,y,0),pi/2+.35+S,-.30+.05*math.sin(t*1.6+i)),pose(J,head=(-.32+.30*ease((t-1.25)/.5)*(i==5),0,(.2*math.sin(i*2.2)) if i<5 else .55*ease((t-1.25)/.5))),(reach(J,'L',(-.10,.20,.62),(-1,-.1,-.3)) if i in(1,4) else None)))
    M=mate(8,arms=None); join(M,lambda t:(kneel(M,0,-.35),setattr(M['root'],'location',(2.55,10.2,M['root'].location.z)),setattr(M['root'],'rotation_euler',(0,0,-1.3)),to(M,'R',(3.1,10.15,.75)),to(M,'L',(3.1,9.95,.65)))); k=lambda t:ease(t/1.7); return lambda t:aim(s.camera,V((.1+.35*k(t),7.3-4.6*k(t),1.35-.22*k(t))),V((3.25,11.2-5.6*k(t),.72)),29,.0)
def s22():
    s=reset(dict(sun=(-.45,-.62,.55),sunc='#fff0d0',sunp=2.5,amb_up='#a8acc0',amb_dn='#7c7484',fog='#2c3350',fogd=0,sky_top='#1f2f3c',sky_hor='#2f4858',sky_bot='#1f2f3c',ao=.3,beams=.15,plain=True)); box((24,.2,20),mat('#2f4858@cloth'),None,(0,1.6,0))
    for i,x in enumerate((-.98,.98)): e=empty('m',None,(x,0,0)); lib('fike').medal(e,False,False); t0=.62*i; on(e,lambda t,e=e,x=x,t0=t0:(setattr(e,'location',(x,0,2.6*(1-out((t-t0+.05)/.35)) if t0 else 0)),setattr(e,'rotation_euler',(0,.02*math.sin(t*3),-.30*math.exp(-max(0,t-t0)*1.6)*math.cos(t*3.4)))))
    return lambda t:aim(s.camera,V((-.3+.15*t,-10.2+.5*t,.60)),V((0,0,.02)),34,.0)
# ---------------------------------------------------------------- one windshield, two roads
def dash(v,night=False):   # everything that rides with her. Returns the rig; the camera sits in it
    c=empty('rig'); D,K,T_=mat('#3a3c44' if not night else '#34343c'),mat('#1f2026'),mat('#5a5c64' if not night else '#4a4a54'); box((2.3,.62,.30),D,c,(0,.98,.70)); box((2.3,.34,.06),T_,c,(0,.80,.865)); box((.50,.10,.16),K,c,(-.42,.72,.88)); [box((.09,.09,1.1),D,c,(sx*1.02,1.0,1.28),(-.45,0,-sx*.10)) for sx in (1,-1)]; box((2.3,.5,.08),D,c,(0,.55,1.95)); box((.30,.03,.085),K,c,(.10,.80,1.66)); noshade(quads([((.10,.783,1.66),(.135,0,0),(0,0,.032))],mat('#9ab0c4' if not night else '#8a7c70'),c))
    w=empty('wheel',c,(-.42,.50,.86),(-.50,0,0)); P=[(.195*math.cos(a),0,.195*math.sin(a)) for a in [2*pi*i/22 for i in range(23)]]; [tube(a,b,.017,.017,K,w,7) for a,b in zip(P,P[1:])]; tube((0,.0,0),(0,-.03,0),.060,.050,K,w,10); [tube((0,0,0),(.18*math.cos(a),0,.18*math.sin(a)),.016,.013,K,w,5) for a in (-pi/2,.15,pi-.15)]; L=lib('leavey'); H=[]
    for sx in (1,-1): e,fs=L.hand(w,(sx*.205,-.045,.055),(0,0,0),SK,'#5f86a0',1.0); e.scale=(sx,1,1); e.rotation_euler=(.35,-sx*.55,sx*.16); L.grip(fs,.80); H.append(fs)
    on(c,lambda t:setattr(c,'location',(0,v(t),.012*math.sin(t*11)))); return c,w,H
def rig(s,v,lens=26): return lambda t:aim(s.camera,V((-.34,v(t)-.34,1.335+.012*math.sin(t*11))),V((-.10,v(t)+6,1.30)),lens,.0)
GL=(3.05,52.0)   # the thing by the road, the same place on both roads
def shine(z=.10,t0=0,k=1.0): o=[noshade(quads([((0,0,0),(a,0,0),(0,0,b))],mat('#fffbe8',3.0))) for a,b in ((.34*k,.012),(.012,.34*k))]; g=noshade(ico(.075*k,mat('#fffbe8',4),None,sub=1)); [on(x,lambda t,x=x:(setattr(x,'location',(GL[0],GL[1],z+.05)),setattr(x,'scale',((.35+.65*abs(math.sin(t*5.2)))*ease((t-t0)/.25)+.001,)*3),setattr(x,'rotation_euler',(0,.3,0)))) for x in o+[g]]
def s23():
    s=reset({**HOME,'sun':(.42,.40,.48),'sunc':'#fff0cc','fogd':260,'beams':.15}); terrain(700,40,.25,20,('#7f9f58','#739450','#8dac62'),(0,220,-.22),3); box((10.6,520,.08),mat('#76767c'),None,(-3.6,200,-.02)); quads([((x,-20+7*i,.03),(.06,0,0),(0,1.3,0)) for i in range(60) for x in (-2.0,-5.5)],mat('#efe9d8')); quads([((1.55,200,.03),(.07,0,0),(0,240,0))],mat('#efe9d8')); rd=random.Random(5); K=[]
    for c,h,r in (('#5f8a48',6.5,2.5),('#6f9a50',7.5,2.9),('#4f7a40',5.6,2.2)): K.append(merge([tube((0,0,0),(0,0,h*.5),.20,.14,mat('#6a5240'),None,5),ico(r,mat(c),None,(0,0,h*.72),2,.28,(1,1,.95),3),ico(r*.62,mat(c),None,(r*.7,.3,h*.55),1,.25,(1,1,.9),5)]))
    scatter(kit(*K),[(rd.randrange(3),(sx*rd.uniform(a,b)-(3.6 if sx<0 else 0),rd.uniform(8,300),-.2),(0,0,rd.uniform(0,6)),rd.uniform(.8,1.5)) for sx,a,b in ((1,8.5,26),(-1,9.5,28)) for _ in range(120)],'woods'); W=mat('#9a7a58@wood'); [box((.20,3.9,.28),W,None,(5.6,2+4*i,.62)) for i in range(75)]; [box((.16,.16,.8),W,None,(5.75,2+4*i,.35)) for i in range(75)]
    B=mat('#a89c88@block'); box((26,7,1.5),B,None,(-3.6,150,6.2)); [box((3.5,7,6),B,None,(x,150,2.6)) for x in (6.6,-13.8)]; v=lambda t:16*t-1.3*max(0,t-1.3)**2; [lib('leavey').car((x,y,0),0,c) for x,y,c in ((-3.7,58,'#b0503e'),(-7.3,80,'#d8d4c8'))]; litter('tufts',700,(2.2,8),(4,90),None,3,None,1.0,('#8fae5c','#7fa050','#a0b868')); dash(v); shine(.16,.7,2.4); return rig(s,v)
def s23b():   # her eyes
    s=reset({**HOME,'sun':(-.10,-.86,.38),'sunp':2.5,'ao':.3,'plain':True}); box((3,.1,2),mat('#4a4c56'),None,(0,1.3,1.2)); box((.55,.20,.9),mat('#5a5c68'),None,(0,.72,.85)); box((.30,.14,.24),mat('#62646f'),None,(0,.68,1.44)); b,h,P=face('#5f86a0',True); b.rotation_euler=(0,0,pi); b.location=(0,.40,.66); box((.05,.02,.75),mat('#26282c'),b,(.10,.225,-.10),(0,-.55,0)); noshade(quads([((-1.3,.9,1.35),(0,.5,0),(0,0,.28))],mat('#a8c890',1))); on(h,lambda t:setattr(h,'rotation_euler',(0,0,-.30*ease(t/.35)))); [setattr(o,'scale',(1,1,1.25)) for o in h.children if 0]
    x=noshade(quads([((0,0,0),(2,0,0),(0,0,2))],mat('#2c4030',1,.10,False))) if 0 else None; return lambda t:aim(s.camera,V((-.10,-.62+.16*t,1.14)),V((0,.40,1.135)),39,.0)
def s24():   # the same seat
    F=lib('flavio-martinez'); q={**EVE,'sun':(.42,.40,.30),'sunc':'#ffc890','fogd':75,'fog':'#d8ac80','sky_top':'#94806c','sky_hor':'#ecc08c','sky_bot':'#d0a070','beams':.4}; s=F.road(q,far=False,trees=False,stones=1100); v=lambda t:34+6*t; box((60,160,.02),mat('#b39a72@earth'),None,(0,90,-.1)); [lib('leavey').house(x,y,9,8,4,i) for i,(x,y) in enumerate(((-15,60),(-20,84),(12,98)))]; C=park(truck(),-.9,66,0); soft((-1,58,.2),-2,20,3.5,2.5,seed=3,life=(3,5),size=(.3,1.0),a=.05,cols=DC); dash(v,True); shine(.16,0,2.2); motes(40,((-1,1),(33,48),(.9,2)),3,(.004,.01),(.1,-1,.0)); return rig(s,v)
def s25():
    p=at('s25',POP)-.03; s=reset({**HOME,'sun':(-.55,-.50,.50),'fogd':300}); terrain(300,40,.05,20,('#86aa5c','#7a9e54','#94b468'),(0,100,-.06),3); lib('volock').farmhouse(5.5,19,-.25); [tree((x,y,0),q,i,('#5f9148','#6fa052','#528440')) for i,(x,y,q) in enumerate(((-7,15,8),(-3.2,24,9),(13,24,9),(-13,26,10)))]; [box((.09,.05,1.15),mat('#f4f4ee'),None,(-9+.36*i,12.5,.55)) for i in range(25)]; litter('tufts',1500,(-5,5),(1.5,11),None,3,None,.5,('#7fa050','#8fae5c','#6f9246')); W=mat('#f4efe4'); box((2.2,1.0,.05),W,None,(-1.0,4.3,.78)); box((2.24,1.04,.20),mat('#e8d8c8'),None,(-1.0,4.3,.68)); [tube((-1.0+a*.95,4.3+b*.4,0),(-1.0+a*.95,4.3+b*.4,.75),.03,.03,mat('#9aa0a6'),None,5) for a in (1,-1) for b in (1,-1)]; tube((-1.35,4.25,.80),(-1.35,4.25,.94),.17,.17,mat('#f8f0dc'),None,12); tube((-1.35,4.25,.94),(-1.35,4.25,1.02),.12,.12,mat('#e89aa8'),None,12); [tube((-.75+.28*i,4.1,.80),(-.75+.28*i,4.1,.92),.045,.055,mat(('#3f8fb8','#e8b23a','#5f9a54')[i%3]),None,8) for i in range(4)]
    for i,(x,z,c) in enumerate(((-.98,1.95,'#e8b23a'),(-.62,2.38,'#3f8fb8'),(.05,1.90,'#d9483a'))):
        e=empty('bal',None,(x,3.6 if i==2 else 4.4,z)); o=ico(.215,mat(c),e,(0,0,0),3,scale=(1,1,1.22)); k_=tube((0,0,-.27),(0,0,-.245),.03,.008,mat(c),e,6); st=noshade(tube((0,0,-.27),(0,0,-1.05),.004,.004,mat('#e6e0d0'),e,4)); hi=noshade(ico(.035,mat('#ffffff',1),e,(-.09,-.165,.11),1)); on(e,lambda t,e=e,x=x,z=z,i=i:(setattr(e,'location',(x+.03*math.sin(t*1.4+i),3.6 if i==2 else 4.4,z+.025*math.sin(t*1.9+i))),setattr(e,'rotation_euler',(.05*math.sin(t*1.3+i),.07*math.sin(t*1.6+i),0))))
        if i==2: [on(q,lambda t,q=q:setattr(q,'hide_render',t>=p)) for q in (o,k_,hi)]; on(st,lambda t:(setattr(st,'location',(0,0,-1.6*max(0,t-p)**1.3)),setattr(st,'rotation_euler',(1.5*max(0,t-p),0,0))))
    rd=random.Random(3); R=mat('#d9483a')
    for i in range(22): a=V((rd.gauss(0,1),rd.gauss(0,1),rd.gauss(0,1))).normalized(); a=V((-abs(a.x)-.15,a.y,a.z)); q=rd.uniform(.03,.065); o=obj('bit',[(-q,0,0),(q*.8,0,q*.4),(.2*q,0,-q)],[(0,1,2)],R); w=rd.uniform(2,4.6); on(o,lambda t,o=o,a=a,w=w,i=i:(setattr(o,'location',V((.05,3.6,1.92))+a*(.17+w*.16*(1-math.exp(-6*max(0,t-p))))+V((0,0,-2.6*max(0,t-p)**2))),setattr(o,'rotation_euler',(9*t+i,7*t,i)),setattr(o,'hide_render',t<p)))
    J=lib('leavey').civ((1.0,5.6,0),pi+.25,'#5f86a0',h=1.66); u=lambda t:ease((t-p-.03)/.10); join(J,lambda t:(pose(J,body=(-.02-.20*u(t),0,0),head=(-.05-.30*u(t),0,.45-.45*u(t)),legL=.04+.22*u(t),legR=.02+.22*u(t),shinL=-.06-.42*u(t),shinR=-.06-.42*u(t)),setattr(J['root'],'location',(1.0,5.6+.12*u(t),.04-.05*u(t))),reach(J,'R',V((.16,.30,.10)).lerp(V((.16,.20,.72)),u(t)),(1,-.3,-.4)),reach(J,'L',V((-.14,.30,.12)).lerp(V((-.16,.20,.70)),u(t)),(-1,-.3,-.4)))); return lambda t:aim(s.camera,V((-.15+.06*t,.15+.12*t,1.62)),V((.18,4.6,1.32)),31,.0)
def s26():   # a basketball arena, no name on it
    s=reset({**INDOOR,'sun':(-.35,-.40,.85),'sunc':'#fff4dc','sunp':2.6,'amb_up':'#8c94ac','amb_dn':'#7c7068','fog':'#2c3148','fogd':70,'sky_top':'#1c2136','sky_hor':'#2c3148','sky_bot':'#1c2136','beams':.25}); box((40,60,.1),mat('#3c4258'),None,(0,10,-.10)); box((15.2,30,.1),mat('#d0995c@wood'),None,(0,6,-.04)); Lw=mat('#f4efe4'); Q=[((sx*7.3,6,.016),(.04,0,0),(0,14,0)) for sx in (1,-1)]+[((0,y,.016),(7.3,0,0),(0,.04,0)) for y in (-3,15)]; quads(Q,Lw); quads([((0,12.4,.014),(2.4,0,0),(0,2.6,0))],mat('#3f6f8a')); P=[(1.8*math.cos(a),9.8+1.8*math.sin(a),.018) for a in [pi+pi*i/14 for i in range(15)]]; quads([((V(a)+V(b))/2,(V(b)-V(a))/2,(V(b)-V(a)).normalized().cross(V((0,0,1)))*.04) for a,b in zip(P,P[1:])],Lw); quads([((sx*2.4,12.4,.018),(.04,0,0),(0,2.6,0)) for sx in (1,-1)],Lw)
    rd=random.Random(7); st=box((.46,.44,.44),mat('#4f6f92'),None); sb=box((.46,.44,.44),mat('#5f82a6'),None); Q=[]
    for j in range(13):
        box((40,1.0,.5),mat('#4a5068'),None,(0,18+1.0*j,.1+.48*j)); Q+=[(rd.randrange(2),(-15+.56*i,18+1.0*j,.60+.48*j),(0,0,0),1) for i in range(54) if i%14]
        [box((1.0,34,.5),mat('#4a5068'),None,(sx*(10.5+1.0*j),3,.1+.48*j)) for sx in (1,-1)]; Q+=[(rd.randrange(2),(sx*(10.5+1.0*j),-8+.56*i,.60+.48*j),(0,0,0),1) for sx in (1,-1) for i in range(44) if i%14]
    scatter(kit(st,sb),Q,'seats'); [noshade(box((2.6,.5,.12),mat('#fff6e0',2.2),None,(-9+6*i,y,10.5))) for i in range(4) for y in (4,10,16)]; H=(0,13.6,3.05); tube((0,16.4,0),(0,16.0,2.6),.14,.12,mat('#3a3e48'),None,8); tube((0,16.0,2.6),(0,14.3,3.5),.10,.08,mat('#3a3e48'),None,8); box((1.8,.05,1.05),mat('#e8eef2'),None,(0,14.2,3.45)); [box((a,.02,b),mat('#d9483a'),None,(x,14.165,z)) for a,b,x,z in ((.6,.05,0,3.66),(.6,.05,0,3.24),(.05,.46,.3,3.45),(.05,.46,-.3,3.45))]; R=[(H[0]+.23*math.cos(a),H[1]+.23*math.sin(a),H[2]) for a in [2*pi*i/16 for i in range(17)]]; [tube(a,b,.014,.014,mat('#e8642a'),None,5) for a,b in zip(R,R[1:])]; tube((0,13.85,3.05),(0,14.2,3.05),.03,.03,mat('#e8642a'),None,5); N=mat('#f4f4f0'); [noshade(tube(R[i],(H[0]+.13*math.cos(2*pi*(i+.8*q)/16),H[1]+.13*math.sin(2*pi*(i+.8*q)/16),2.62),.006,.006,N,None,3)) for i in range(0,16,2) for q in (1,-1)]
    b=ico(.15,mat('#e8803a'),None,sub=3); t1=1.35; A=V((-3.9,5.2,2.1)); 
    def f(t): u=t/t1; b.location=(A.lerp(V(H),u)+V((0,0,2.6*4*u*(1-u)))) if t<t1 else V((H[0]+.1*(t-t1),H[1]-.25*(t-t1),max(.13,H[2]-1.2*(t-t1)-4.9*(t-t1)**2))) if t<t1+.68 else V((.07,13.4-.6*(t-t1-.68),.13+abs(1.0*math.sin((t-t1-.68)*3.6)))); b.rotation_euler=(-5*t,1,0)
    on(b,f); J=lib('leavey').civ((0,0,0),-.55,'#2f3a56',h=1.66); [o.data.materials.__setitem__(0,mat('#2f3a56')) for o in J['root'].children_recursive if o.type=='MESH' and o.data.materials[0]==mat('#4a5c78')]; box((.24,.03,.32),mat('#e8dcc0'),J['body'],(-.16,.24,.10),(.1,.1,.2)); join(J,lambda t:(setattr(J['root'],'location',(.98,8.0,0)),pose(J,head=(.18+.10*math.sin(min(pi,t/t1*pi)),0,.9-.75*ease(t/t1)),legL=.03,legR=-.03),reach(J,'L',(-.12,.24,.02),(-1,-.3,-.5)),reach(J,'R',(.26,.04,-.10),(1,-.4,-.3)))); k=lambda t:ease(t/2.8); return lambda t:aim(s.camera,V((-.60+.25*k(t),3.7+.6*k(t),1.20)),V((.42-.05*k(t),11.5,2.05)),31,.0)
def s27():   # the same bead, over her own street
    s=town({**EVE,'fogd':300,'sun':(-.50,.60,.24)}); L=lib('leavey'); L.poles(-2.9,-14,8,18,6.6); W=mat('#4d443c'); [noshade(quads([((-2.9+dx,-14+(i+.5)*18,6.0),(.018,0,0),(0,9,0)) for i in range(7)],W)) for dx in (-.65,.65)]; h=lib('volock').farmhouse(-13,31,pi/2-.25,True); J=L.civ((0,0,0),0,'#4f8a94',h=1.66); sb=box((.10,.26,.24),mat('#6a4a3a'),J['body'],(.27,-.02,-.02)); tube((.24,0,.10),(-.05,0,.52),.012,.012,mat('#6a4a3a'),J['body'],4); v=1.15; join(J,lambda t:(setattr(J['root'],'location',(-1.5,3.6+v*t,.04)),setattr(J['root'],'rotation_euler',(0,0,.06)),L.pwalk(J,t,v,0),pose(J,head=(.10,0,.10))))
    Y=lambda t:2+7.5*t; g=noshade(ico(.085,mat('#ffe9a8',4),None,sub=2)); on(g,lambda t:setattr(g,'location',(-2.25,Y(t),6.02))); tr=[noshade(tube((0,0,0),(0,-.55,0),.040-.005*i,.036-.005*i,mat('#ffc860',2.2-.3*i),None,6)) for i in range(6)]; [on(o,lambda t,o=o,i=i:setattr(o,'location',(-2.25,Y(t)-.5*i,6.02))) for i,o in enumerate(tr)]; return lambda t:aim(s.camera,V((-.55,-.9+.5*t,1.05)),V((-1.75,8+1.2*t,2.55)),27,.0)
def s28():   # from straight above, again
    s=reset({**HOME,'sun':(-.50,.35,.62),'sunc':'#ffe8bc','fogd':0,'ao':.35}); G=('#7fa852','#6f9a48','#8db85e','#9cc46a'); lib('nadal').ground(7,lambda x,y:.02*noise.noise(V((x*3,y*3,1))),G[:3],60,1,(0,0),.3); b,h,P=face('#4f8a94',True,loose=True); flat(b,(0,0,.22)); inside=lambda x,y:abs(x)<.40-.10*(y>.12)-.10*(y>.20) and y<.86
    litter('tufts',5200,(-1.4,1.4),(-1.7,1.9),None,3,inside,.55,G); litter('tufts',150,(-.50,.50),(-1.2,.9),None,5,lambda x,y:abs(x)<.42-.13*(y>.15),.6,G); rd=random.Random(4); dz=[merge([disc(None,(.030*math.cos(a),.030*math.sin(a),.16),(0,0,1),.018,mat('#fbfaf2'),6) for a in [2*pi*i/6 for i in range(6)]]+[disc(None,(0,0,.165),(0,0,1),.017,mat('#f0c040'),8)])]; scatter(kit(*dz),[(0,(x,y,0),(0,0,rd.uniform(0,6)),rd.uniform(.9,1.3)) for x,y in [(rd.uniform(-1.2,1.2),rd.uniform(-1.3,1.6)) for _ in range(90)] if not inside(x*.85,y-.05)],'daisies')
    blink(P,(0,.28),(1.30,1.42)); on(h,lambda t:setattr(h,'rotation_euler',(.0,0,-.12+.12*ease((t-.2)/.9)))); m=[o for o in h.children if o.type=='MESH' and abs(o.location.z-.078)<.003]; [setattr(o,'scale',(1.18,1,.9)) for o in m]; [noshade(box((.016,.010,.012),mat('#b5655a'),h,(sx*.040,.152,.084),(0,-sx*.5,0))) for sx in (1,-1)]; return lambda t:dn(s,V((.02,-.18,1.80+.22*ease(t/2.45))),(.0,.06,.1),31,(-.05+.03*t,1,0))
COUNT_SHOTS=()
LABELS=[(0,2.75,['TRUE STORY'],285),(4.8,7.4,['AMANDA MARTINO','U.S. MARINE, THEN AIR NATIONAL GUARD'],285),(12.85,16.1,['IRAQ, 2008'],285),(21.3,23.2,['STEWART, NEW YORK'],285),(23.5,25.9,['BAGRAM, AFGHANISTAN, 2013'],285),(36.95,38.2,['NEW YORK'],285),(44.95,48.5,['STAFF SGT. TODD "TJ" LOBRAICO JR.','KILLED IN ACTION, SEPTEMBER 2013'],285),(48.8,52.2,['OCTOBER 18, 2013'],175)]
SOURCE=(72.7,'SOURCE: NATIONAL PURPLE HEART HONOR MISSION')
HITS=[(B1,2),(POP,1)]
FLASHES=[(B1,.12)]
INSERTS=[]
