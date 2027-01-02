"""Justin Burdette: a man drives a truck that is meant for somebody else."""
import random
from lp import *
SLUG='burdette'; FPS=30; END=75.0; PCT=67; REAL=True
VOICE='am_michael'; SPEED=1.2
SAY={'2006':'two thousand six','2013':'twenty thirteen','2017':'twenty seventeen','7,800':'seventy-eight hundred','Burdette':'Bur-dett','Wardak':'War-dack','Spokane':'Spo-can'}
L=[
("s01","This truck is a gift for a wounded veteran.",0.2),
("s02","The man driving it has lost both legs.",0.35),
("s03","And it isn't for him.",0.5),
("s04","Justin Burdette, from Melbourne, Florida.",0.25),
("s05","He joins the Army in 2006. Iraq. Then Afghanistan.",0.35),
("s06","2013. His third tour. On foot, on a mountain in Wardak.",0.35),
("s07","They come under fire.",0.4),
("s08","A rocket goes through his left leg, and explodes behind him.",1.35),
("s09","His medic stops the bleeding.",0.25),
("s10","They get him off the mountain, to a helicopter.",0.4),
("s11","At home, his wife is making breakfast.",0.3),
("s12","The phone rings. It's him.",0.5),
("s13","He's alive. Both legs are gone, below the knee.",0.5),
("s14","So how do you start again?",0.5),
("s15","First day out of the hospital, he goes shopping. He buys a hunting bow.",0.4),
("s16","After 18 months of treatment, he leaves the Army.",0.3),
("s17","He becomes a boat captain. He takes other veterans fishing.",0.4),
("s18","In 2017, he volunteers to drive a truck they're giving away.",0.35),
("s19","It has hand controls. No feet needed.",0.35),
("s20","Would he like one? He'd love it, he says.",0.3),
("s21","But not if someone who needs it more goes without.",0.5),
("s22","Next summer, a new truck. 7,800 miles.",0.35),
("s23","This time, they've already picked who gets it.",0.35),
("s24","And for two weeks, he's the one at the wheel.",0.4),
("s25","In Spokane, they hand over the keys.",0.7),
("s26","To him.",0.85),
("s27","This truck is a gift for a wounded veteran.",0.25),
("s28","And the man driving it gets to keep it.",0.8),
]
T={'s01':(0,2.3),'s02':(2.3,4.7),'s03':(4.7,6.2),'s04':(6.2,8.55),'s05':(8.55,10.8),'s05b':(10.8,12.75),'s06':(12.75,14.75),'s06b':(14.75,16.7),'s07':(16.7,18.1),'s08':(18.1,20.0),'s08b':(20.0,22.8),'s09':(22.8,24.45),'s10':(24.45,27.0),
   's11':(27.0,29.35),'s12':(29.35,31.1),'s13':(31.1,34.15),'s14':(34.15,35.85),'s15':(35.85,38.15),'s15b':(38.15,39.9),'s16':(39.9,43.05),'s17':(43.05,44.75),'s17b':(44.75,46.45),'s18':(46.45,48.55),'s18b':(48.55,50.65),'s19':(50.65,53.15),
   's20':(53.15,55.4),'s21':(55.4,58.15),'s22':(58.15,59.65),'s22b':(59.65,61.5),'s23':(61.5,63.65),'s24':(63.65,66.05),'s25':(66.05,68.6),'s26':(68.6,70.1),'s27':(70.1,72.5),'s28':(72.5,75.0)}
B1,KEY=21.72,68.20
_reset=reset
def reset(look): s=_reset(look); c=s.cycles; c.use_adaptive_sampling=True; c.adaptive_min_samples=2; c.adaptive_threshold=.02; c.samples=3; LOOK["beam_rays"]=6; return s
import importlib.util as _iu
SK,HR='#dba27c','#5b3e29'                                  # face, hair and clothes are invented
OCP=('#8f8a66','#727850','#a89f78'); VST='#7b7553'; TS,SHO,CAP='#3c7488','#80705a','#484c58'
PUR,PUR2,PUR3='#6440a0','#7650b4','#4c3080'
def lib(n):   # models already built for earlier films
    k='_lib_'+n.replace('-','_')
    if k not in globals():
        sp=_iu.spec_from_file_location(k,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..',n,'story.py')); m=_iu.module_from_spec(sp); sp.loader.exec_module(m); globals()[k]=m
        if n=='stasney': m.ACU,m.VEST,m.HC,m.SKN=OCP,VST,HR,SK
        if n in('pixler','fike'): m.ACU=OCP
        if n=='gerbeth': m.HR=HR
        if n=='martino': m.SK=SK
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
GOLD_=dict(sun=(-.62,-.50,.42),sunc='#ffdca8',sunp=3.3,amb_up='#9fb2dc',amb_dn='#8c7c6c',fog='#ecd9bc',fogd=300,sky_top='#4a88cc',sky_hor='#fbe4bc',sky_bot='#dcc8a4',ao=.9,beams=.15)
HOME=dict(sun=(-.50,-.50,.55),sunc='#fff0cc',sunp=3.0,amb_up='#a8c4ec',amb_dn='#87906c',fog='#dce8e4',fogd=420,sky_top='#3f8ad4',sky_hor='#eef2dc',sky_bot='#c8d4b4',ao=.7,beams=.12)
MTN=dict(sun=(-.62,-.38,.52),sunc='#ffe7c2',sunp=3.3,amb_up='#a4b6dc',amb_dn='#94806a',fog='#d8d2cc',fogd=900,sky_top='#3f80c4',sky_hor='#ece4d8',sky_bot='#cfc0a8',ao=.8,beams=.10)
INDOOR=dict(sun=(-.45,-.50,.65),sunc='#fff0d4',sunp=2.1,amb_up='#aab4c4',amb_dn='#8c8a8c',fog='#c8ccd0',fogd=0,sky_top='#9fb0c0',sky_hor='#dfe4e4',sky_bot='#b0b4b8',ao=.4,beams=.15,mist=20,plain=True)
SET=dict(sun=(.52,.50,.24),sunc='#ffb070',sunp=3.0,amb_up='#9a98c8',amb_dn='#8a6a68',fog='#f0b890',fogd=260,sky_top='#50609c',sky_hor='#ffd09c',sky_bot='#dca07c',ao=.7,beams=.25)
DC=('#c9ae82','#b89b70','#d8c096','#a98c62')
# ---------------------------------------------------------------- the truck. No maker's name on it
def heart(par,loc,nrm,k=.16,cols=('#d9b04a','#5b3a94')):   # gold edge, purple field
    n=V(nrm); u=V((0,0,1)); r=u.cross(n).normalized(); P=[(16*math.sin(a)**3,13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a)) for a in [2*pi*i/26 for i in range(26)]]
    for s,c,d in ((1,cols[0],.0),(.74,cols[1],.006)): noshade(obj('heart',[V(loc)+n*d+r*(x/16*k*s)+u*((y+2)/16*k*s) for x,y in P],[tuple(range(26))],mat(c),None,par))
def pickup(loc=(0,0,0),rot=0,dist=lambda t:0,driver=True,lights=True,col=PUR,open_=0):
    """purple pickup, nose +Y, wheels on z=0, the driver sits at x -.42"""
    e=empty('pickup',None,loc,(0,0,rot)); C,C2,C3,K,S,G=mat(col),mat(PUR2),mat(PUR3),mat('#1d1d22'),mat('#c6cad0'),mat('#6f8a9a',1,.42,True); R=lambda y,w,z0,z1:[(-w*.97,y,z0),(-w,y,(z0+z1)*.5),(-w*.96,y,z1),(w*.96,y,z1),(w,y,(z0+z1)*.5),(w*.97,y,z0)]
    loft([R(-2.95,.97,.56,1.17),R(-2.85,1.0,.50,1.19),R(1.20,1.0,.50,1.18),R(2.70,.99,.50,1.10),R(2.92,.93,.58,1.02)],[C,C2],lambda p:1 if p.normal.z>.6 else 0,e,'body'); loft([R(1.18,.90,1.0,1.27),R(2.55,.86,1.0,1.20),R(2.80,.80,1.0,1.08)],[C,C2],lambda p:1 if p.normal.z>.6 else 0,e,'hood'); [box((.05,1.3,.03),C3,e,(sx*.42,1.9,1.245),(-.05,0,0)) for sx in (1,-1)]
    box((1.66,1.62,.03),mat('#26232c'),e,(0,-2.02,1.205)); q=.80; B=[(1.20,.92),(-.02,.94),(-1.14,.94)]; U=[(.42,.74),(-.06,.76),(-.92,.75)]   # cab: base and roof, y and half width
    for sx in (1,-1):
        [tube((sx*w0,y0,1.16),(sx*w1,y1,1.90),.050,.045,C if i!=1 else K,e,6) for i,((y0,w0),(y1,w1)) in enumerate(zip(B,U))]; tube((sx*.74,.44,1.90),(sx*.75,-.94,1.90),.05,.05,C,e,6)
        for (a0,a1) in ((0,1),(1,2)): noshade(obj('glass',[(sx*B[a0][1],B[a0][0],1.19),(sx*B[a1][1],B[a1][0],1.19),(sx*U[a1][1],U[a1][0],1.88),(sx*U[a0][1],U[a0][0],1.88)],[(0,1,2,3)],G,None,e))
        box((.16,.10,.20),K,e,(sx*1.10,1.02,1.28)); box((.14,.02,.05),S,e,(sx*1.0,-.02,1.05)); quads([((sx*1.004,-.02,.84),(0,.006,0),(0,0,.32)),((sx*1.004,-1.14,.84),(0,.006,0),(0,0,.32)),((sx*1.004,1.16,.84),(0,.006,0),(0,0,.32))],K,e); box((.14,2.3,.06),K,e,(sx*.98,.05,.44))
        for y in (1.98,-1.98): disc(e,(sx*1.006,y,.52),(sx,0,0),.53,K,18); _wheel(e,sx*.90,y,.42,.42,.28,S,mat('#8a8f98'),dist,16)
        box((.34,.08,.20),mat('#fff3d0',2.0 if lights else .9),e,(sx*.74,2.90,.90)); box((.10,.06,.36),mat('#c23a30',.9),e,(sx*.90,-2.95,.98)); heart(e,(sx*1.008,.56,.80),(sx,0,0),.20)
    noshade(obj('glass',[(-.90,1.20,1.20),(.90,1.20,1.20),(.73,.44,1.88),(-.73,.44,1.88)],[(0,1,2,3)],G,None,e)); noshade(obj('glass',[(-.90,-1.14,1.20),(.90,-1.14,1.20),(.73,-.92,1.88),(-.73,-.92,1.88)],[(0,1,2,3)],G,None,e)); box((1.60,1.44,.07),C2,e,(0,-.24,1.93),(0,0,0),.92); tube((-.74,.43,1.90),(.74,.43,1.90),.05,.05,C,e,6)
    box((1.16,.10,.40),K,e,(0,2.90,.86)); [box((1.16,.04,.045),S,e,(0,2.955,z)) for z in (.76,.88,1.0)]; box((1.96,.22,.20),S,e,(0,2.94,.56),(0,0,0),.96); box((1.90,.18,.20),S,e,(0,-3.0,.56)); box((1.5,.02,.05),K,e,(0,-2.955,1.06)); heart(e,(0,-2.962,.84),(0,-1,0),.17)
    box((1.7,.40,.30),K,e,(0,.98,1.10)); [box((.50,.16,.66),mat('#3a3640'),e,(x,-.36,1.28),(-.15,0,0)) for x in (-.42,.42)]; J=None
    if driver:
        J=jus((-.42,-.14,.52),0,par=e,legs=False); seat(J,.44,-.02,1.35); W=empty('w',e,(-.42,.48,1.18),(-.5,0,0)); P=[(.19*math.cos(a),0,.19*math.sin(a)) for a in [2*pi*i/14 for i in range(15)]]; [tube(a,b,.016,.016,K,W,5) for a,b in zip(P,P[1:])]; reach(J,'R',(.15,.50,.24),(1,-.2,-.6)); reach(J,'L',(-.15,.50,.20),(-1,-.2,-.6))
    return dict(root=e,J=J)
# ---------------------------------------------------------------- Justin
def shins(J,kind='metal',pants=SHO):
    for s in 'LR':
        q=J['shin'+s]; [bpy.data.objects.remove(o) for o in list(q.children)]
        if kind=='none': tube((0,0,.02),(0,0,-.13),.078,.060,mat(pants),q,7); continue
        tube((0,0,.05),(0,0,-.17),.080,.058,mat('#2c2e36'),q,9); tube((0,0,.055),(0,0,.02),.086,.086,mat('#4a4e58'),q,9); tube((0,0,-.17),(0,0,-.44),.021,.021,mat('#c2c8d0'),q,8); tube((0,0,-.17),(0,0,-.20),.034,.030,mat('#8f96a0'),q,8); lib('walsh').sneaker(q,(0,.03,-.522),(0,0,0),1.08,a='#4a5060',b='#f0ece4',c='#8a68c8')
def jus(loc=(0,0,0),rot=0,kind='vet',legs=True,par=None,shirt=TS,cap=True,h=1.80):
    J=fig(shirt,SHO if kind=='vet' else '#5f6c7c',SK,HR,None,None,parent=par,loc=loc,rot=rot,h=h); hd=J['head']
    if cap: lib('walsh').cap(hd,1.0,.050,CAP)
    if kind=='vet': box((.15,.10,.065),mat(HR),hd,(0,.062,-.098),(0,0,0),.96)
    if legs is not None: shins(J,'metal' if legs else 'none')
    return J
def face(kind='vet'):   # portrait, facing +Y
    sh={'vet':TS,'young':'#d0694a','army':OCP[0]}[kind]
    if kind=='army': F=lib('fike'); F.SKF,F.HRF=SK,HR; b,h=F.fikebust(OCP,True); P={}; F.HRF=HR
    else:
        b,h,P=lib('gerbeth').face((0,0,0),0,1.0,False,True)
        for o in h.children_recursive+b.children_recursive:
            if o.type=='MESH':
                for i,m in enumerate(o.data.materials):
                    if m in(mat('#8fa3a8'),mat('#ab9568')): o.data.materials[i]=mat(sh)
    if kind=='vet':
        H=mat(HR); rg=lambda z,w,d,y=0:[(x,q*1.0+y,z) for x,q,_ in ring_z(0,w,d,14)]; loft([rg(-.035,.070,.092,.012),rg(.0,.112,.136,.010),rg(.045,.137,.150,.004),rg(.10,.156,.146,-.006),rg(.165,.157,.120,-.022)],[H,mat('#664631')],lambda p:int(abs(p.center.x*37+p.center.z*19))%3==0,h,'beard')
        c=mat(CAP); r=lambda zz,w,d,y=-.008:[(x,q+y,zz) for x,q,_ in ring_z(0,w,d,12)]; loft([r(.262,.166,.186),r(.33,.166,.186),r(.40,.135,.155),r(.445,.06,.07)],c,None,h,'cap'); obj('peak',[(x*.155,.165-.02*abs(x)+y_,.268+z) for x,y_,z in ((-1,-.02,0),(-.6,.0,0),(.6,0,0),(1,-.02,0),(.75,.125,-.030),(.3,.165,-.036),(-.3,.165,-.036),(-.75,.125,-.030))],[(0,1,2,3,4,5,6,7)],mat('#3c404c'),None,h); heart(h,(0,.182,.345),(0,1,0),.034)
    return b,h,P
def blink(P,*W): [on(o,lambda t,o=o:setattr(o,'hide_render',not any(a<t<b for a,b in W))) for o in P.get('lids',())]
def chair_(loc=(0,0,0),rot=0,roll=lambda t:0):   # wheelchair, faces +Y
    e=empty('chair',None,loc,(0,0,rot)); K,S=mat('#26282e'),mat('#b4bac2'); box((.46,.44,.05),K,e,(0,.0,.46)); box((.44,.04,.42),K,e,(0,-.23,.74),(.12,0,0))
    for sx in (1,-1):
        w=empty('w',e,(sx*.29,-.10,.30)); P=[(0,.30*math.cos(a),.30*math.sin(a)) for a in [2*pi*i/20 for i in range(21)]]; [tube(a,b,.020,.020,K,w,5) for a,b in zip(P,P[1:])]; [tube(a*.0+V((sx*.045,a.y*.9,a.z*.9)),V((sx*.045,b.y*.9,b.z*.9)),.008,.008,S,w,4) for a,b in zip([V(p) for p in P],[V(p) for p in P][1:])]; [tube((0,0,0),(0,.29*math.cos(a),.29*math.sin(a)),.004,.004,S,w,3) for a in [2*pi*i/10 for i in range(10)]]; on(w,lambda t,w=w:setattr(w,'rotation_euler',(-roll(t)/.30,0,0)))
        tube((sx*.21,.26,.08),(sx*.21,.30,.08),.07,.07,K,e,8) if 0 else tube((sx*.20,.28,.07),(sx*.23,.28,.07),.07,.07,K,e,10); tube((sx*.215,.28,.07),(sx*.215,.20,.46),.014,.014,S,e,6); tube((sx*.22,-.24,.44),(sx*.22,-.29,.98),.014,.014,S,e,6); tube((sx*.22,-.29,.98),(sx*.22,-.40,1.0),.018,.018,K,e,6); tube((sx*.215,.20,.46),(sx*.215,-.24,.46),.014,.014,S,e,6); box((.05,.28,.03),K,e,(sx*.25,.02,.66))
    return e
def rider(ch,**k):
    J=jus((0,-.08,0),0,par=ch,legs=False,**k); seat(J,.12,.02,1.45); J['root'].location.y=-.10; return J
# ---------------------------------------------------------------- roads
def hw(look,pines=False,hills_=True,seed=5,skip=None,dens=130):   # a highway along Y
    s=reset(look); terrain(700,40,.25,20,('#7f9f58','#8aa65c','#98ae66') if not pines else ('#9a9a5c','#a8a466','#8c9056'),(0,220,-.22),3); box((9.6,620,.08),mat('#74747c'),None,(0,200,-.02)); quads([((0,-60+8*i,.03),(.07,0,0),(0,1.5,0)) for i in range(60)],mat('#efd98a')); quads([((sx*4.3,200,.03),(.07,0,0),(0,300,0)) for sx in (1,-1)],mat('#efe9d8')); rd=random.Random(seed); K_=[]
    for c,h,r in (('#5f8a48',6.5,2.5),('#6f9a50',7.5,2.9),('#4f7a40',5.6,2.2)):
        if pines: K_.append(merge([tube((0,0,0),(0,0,h*.4),.18,.14,mat('#6a5240'),None,5)]+[tube((0,0,h*(.18+.24*j)),(0,0,h*(.55+.26*j)),r*(.72-.18*j),.03,mat(('#3f6a4c','#4a7856','#376044')[(j+len(K_))%3]),None,7) for j in range(3)]))
        else: K_.append(merge([tube((0,0,0),(0,0,h*.5),.20,.14,mat('#6a5240'),None,5),ico(r,mat(c),None,(0,0,h*.72),2,.28,(1,1,.95),3),ico(r*.62,mat(c),None,(r*.7,.3,h*.55),1,.25,(1,1,.9),5)]))
    P=[(rd.randrange(3),(sx*rd.uniform(9,46),rd.uniform(6,330),-.2),(0,0,rd.uniform(0,6)),rd.uniform(.8,1.5)) for sx in (1,-1) for _ in range(dens)]; scatter(kit(*K_),[p for p in P if not(skip and skip(p[1][0],p[1][1]))],'woods')
    litter('tufts',1100,(-13,13),(-4,70),None,3,lambda x,y:abs(x)<5.2,1.0,('#8fae5c','#7fa050','#a0b868') if not pines else ('#b0a868','#9a985c','#c0b478'))
    if hills_: ridge(900,80 if not pines else 190,'#8fa6bc' if not pines else '#8496b8',seed,3000,260,0,-10); ridge(620,34 if not pines else 90,'#86a090' if not pines else '#7488a0',seed+2,2400,200,0,-8)
    return s
def go(Y): return lambda t:-Y(t)
def s01():   # a purple truck comes at us
    s=hw(GOLD_); Y=lambda t:41-14.2*t; C=pickup(dist=go(Y)); on(C['root'],lambda t:(setattr(C['root'],'location',(-2.1,Y(t),.012*math.sin(t*17))),setattr(C['root'],'rotation_euler',(.004*math.sin(t*9),.005*math.sin(t*7),pi)))); return lambda t:aim(s.camera,V((-.15,.2,.72))+shake(t,.012+.02*ease((t-1.4)/.9),9),V((-1.95,Y(t),1.05+.30*ease(1-t/2.3))),38,.0)
def well(f,brk):   # under the wheel: two metal legs that rest, a hand that works. f(t): lever 0..1
    s=reset({**INDOOR,'sun':(.62,-.40,.62),'sunc':'#ffe6bc','sunp':2.0,'amb_up':'#a0a6bc','amb_dn':'#7a7480'}); D,K,S,Cx=mat('#54525c'),mat('#26262c'),mat('#c4cad2'),mat('#3c3a44'); box((1.5,1.7,.06),mat('#4a4650@cloth'),None,(0,.1,-.03)); box((1.5,.08,.9),D,None,(0,1.06,.40),(-.28,0,0)); box((1.6,.55,.42),Cx,None,(0,.92,.92)); box((.44,.03,.12),mat('#6a6872'),None,(0,.64,.98)); box((.05,1.6,1.0),mat('#5e5a68'),None,(-.52,.1,.42)); box((.03,.7,.05),S,None,(-.49,.1,.66)); box((.56,.62,.20),mat('#3a3640'),None,(0,-.40,.34))
    col=tube((0,.86,.62),(0,.40,.80),.045,.040,K,None,9); w=empty('wheel',None,(0,.36,.815),(-.40,0,0)); P=[(.19*math.cos(a),0,.19*math.sin(a)) for a in [2*pi*i/24 for i in range(25)]]; [tube(a,b,.016,.016,K,w,7) for a,b in zip(P,P[1:])]; tube((0,.02,0),(0,-.02,0),.06,.05,K,w,10); [tube((0,0,0),(.18*math.cos(a),0,.18*math.sin(a)),.015,.012,K,w,5) for a in (-pi/2,.1,pi-.1)]; on(w,lambda t:setattr(w,'rotation_euler',(-.40,.06*math.sin(t*1.7),0)))
    def ped(x,z,a,b): e=empty('ped',None,(x,.90,z+.24)); tube((0,0,0),(0,-.10,-.20),.013,.013,S,e,6); box((a,.03,b),K,e,(0,-.115,-.235),(-.5,0,0)); [box((a*.8,.012,.010),S,e,(0,-.132,-.235+q),(-.5,0,0)) for q in (-.03,0,.03)]; return e
    br,ga=ped(.02,.10,.15,.09),ped(.27,.06,.09,.16)
    lv=empty('lever',None,(-.05,.56,.735)); tube((0,0,0),(-.30,-.10,.02),.011,.011,S,lv,7); ico(.026,K,lv,(-.31,-.105,.02),2); box((.07,.08,.07),mat('#8f96a0'),lv); rod=noshade(tube((0,0,0),(0,0,1),.008,.008,S,None,6)); L=lib('leavey'); hd_,fs=L.hand(None,(0,0,0),(0,0,0),SK,TS,1.0); hd_.scale=(-1,1,1); L.grip(fs,.72)
    def fn(t):
        q=f(t); lv.location=(-.05,.56+.05*q,.735-.008*q); lv.rotation_euler=(0,0,-.12*q); p=lv.location+Euler(lv.rotation_euler).to_matrix()@V((-.27,-.09,.02)); hd_.location=p+V((-.02,-.045,.028)); hd_.rotation_euler=(-.12,.15,-.10); b=q if brk else 0; br.rotation_euler=(.34*b,0,0); a=V(br.location)+Euler(br.rotation_euler).to_matrix()@V((0,-.05,-.10)); c=V(lv.location)+V((.0,0,-.02)); d=c-a; rod.location=a; rod.rotation_mode='QUATERNION'; rod.rotation_quaternion=d.to_track_quat('Z','Y'); rod.scale=(1,1,d.length)
    on(hd_,fn); [on(o,lambda t:None) for o in (lv,br,rod)]; on(ga,lambda t:setattr(ga,'rotation_euler',(.10+.03*math.sin(t*2),0,0)))
    for sx in (1,-1):   # thigh, socket, pylon, shoe: at rest
        kx=.155*sx-.02; ico(.083,mat(SHO),None,(kx,.20,.545),2); tube((kx*.8,-.32,.46),(kx,.19,.545),.105,.082,mat(SHO),None,9); a,b=V((kx,.22,.50)),V((kx,.50,.13)); q=lambda u:a.lerp(b,u); tube(q(-.02),q(.46),.074,.052,mat('#2c2e36'),None,10); tube(q(.02),q(.08),.078,.077,mat('#7650b4'),None,10); tube(q(.46),q(.54),.034,.030,mat('#8f96a0'),None,8); tube(q(.5),q(1),.020,.020,S,None,8); lib('walsh').sneaker(None,(kx,.55,.005),(.0,0,-.10*sx),1.12,a='#4a5060',b='#f0ece4',c='#8a68c8')
    lamp((.55,-.15,1.15),'#ffe2b4',2.6,2.4,beam=.1,shadow=False); lamp((.35,.35,.45),'#b8c8ff',.9,1.4,beam=0,shadow=False); return s
def s02():   # from the feet up to the hand
    s=well(lambda t:.25+.25*math.sin(t*2.0),False); k=lambda t:ease((t-.95)/1.0); return lambda t:aim(s.camera,V((.66,-.10,.56)).lerp(V((.50,-.34,.98)),k(t))+shake(t,.006,8),V((.02,.52,.13)).lerp(V((-.10,.50,.56)),k(t)),25,.0)
def cabin(look,v=13,pines=False):   # the driver seen from the dashboard; the country slides away behind him
    s=reset({**look,'ao':.3,'plain':True}); D=mat('#3a3640'); box((.60,.18,.95),D,None,(0,.72,.72)); box((.32,.14,.25),mat('#45404c'),None,(0,.70,1.40)); box((.60,.18,.80),D,None,(.86,.72,.66)); [tube((x,1.35,.95),(x*.86,1.2,1.85),.05,.05,mat(PUR3),None,6) for x in (-.72,1.6)]; box((2.6,1.6,.07),mat('#d8d2c8'),None,(.4,.6,1.90)); box((2.6,.10,.28),mat(PUR3),None,(.4,1.30,.98)); tube((-.66,.10,.96),(-.56,.06,1.9),.05,.05,mat(PUR3),None,6); box((.10,1.4,.16),mat(PUR),None,(-.70,.65,.94))
    terrain(500,24,.2,20,('#7f9f58','#8aa65c','#98ae66'),(0,240,-1.1),3); box((9.6,400,.05),mat('#74747c'),None,(1.8,200,-.95)); rd=random.Random(4); cs=('#5f8a48','#6f9a50','#4f7a40')
    K=kit(*[merge([tube((0,0,0),(0,0,3.4),.20,.14,mat('#6a5240'),None,5),ico(2.6,mat(c),None,(0,0,4.9),2,.28,(1,1,.95),i)]) for i,c in enumerate(cs)]); o=scatter(K,[(rd.randrange(3),(sx*rd.uniform(8,30)+1.8,-40+rd.uniform(0,170),-1.1),(0,0,rd.uniform(0,6)),rd.uniform(.8,1.4)) for sx in (1,-1) for _ in range(75)],'woods'); on(o,lambda t:setattr(o,'location',(0,v*t,0))); q=quads([((1.8,-40+8*i,-.9),(.07,0,0),(0,1.5,0)) for i in range(40)],mat('#efd98a')); on(q,lambda t:setattr(q,'location',(0,v*t,0))); return s
def s03():
    s=cabin({**GOLD_,'sun':(-.34,-.78,.42),'fogd':260}); b,h,P=face(); b.rotation_euler=(0,0,pi); b.location=(0,.42,.66); box((.05,.02,.75),mat('#26282c'),b,(.10,.225,-.10),(0,-.55,0)); on(h,lambda t:setattr(h,'rotation_euler',(-.04,0,.16-.34*ease((t-.35)/.6)))); on(b,lambda t:setattr(b,'location',(0,.42,.66+.004*math.sin(t*13)))); blink(P,(.42,.53)); return lambda t:aim(s.camera,V((-.16+.03*t,-.66+.05*t,1.13)),V((0,.42,1.09)),36,.0)
def s04():   # Florida
    M=lib('patton'); M.LAKE={**M.LAKE,'sun':(-.55,-.62,.55),'sunp':3.0,'fog':'#dcecec','fogd':500}; s=M.lakeside(); [palm((x,y,-.1),h,i) for i,(x,y,h) in enumerate(((-2.6,9.5,6.5),(-4.2,13,8),(9.5,19,8)))]; litter('tufts',500,(-5,5),(3.2,11.5),None,3,None,1,('#7fa050','#8fae5c','#6f9246')); b,h,P=face('young'); b.rotation_euler=(0,0,pi); b.location=(.03,2.05,.74); blink(P,(1.35,1.47)); on(h,lambda t:setattr(h,'rotation_euler',(.02*math.sin(t*1.5),0,-.50+.50*ease((t-.3)/.9)))); return lambda t:aim(s.camera,V((-.30+.10*t,.24+.05*t,1.24)),V((.0,2.05,1.10)),39,-.01)
def s05():   # Army
    s=reset({**HOME,'sun':(.50,-.62,.50),'fogd':260}); terrain(300,30,.05,20,('#8fa462','#86995a','#9aae6c'),(0,120,-.06),3); [barracks(30,10,2,None,(x,y,0)) if 0 else box((26,9,6),mat('#c9b08a@brick'),None,(x,y,3)) for x,y in ((-15,40),(17,46))]; [quads([((x-10+4*i,y-4.53,z),(.7,0,0),(0,0,.85)) for i in range(6) for z in (1.7,4.5)],mat('#4c5c6c')) for x,y in ((-15,40),(17,46))]; [loft([[(x-13.6,y-5.2,6),(x+13.6,y-5.2,6),(x+13.6,y+5.2,6),(x-13.6,y+5.2,6)],[(x-12,y-.2,8.4),(x+12,y-.2,8.4),(x+12,y+.2,8.4),(x-12,y+.2,8.4)]],mat('#6a5a58')) for x,y in ((-15,40),(17,46))]; tube((-1.5,20,0),(-1.5,20,11),.08,.05,mat('#d0d2d4'),None,7); flag_us(None,(-1.4,20,9.0)); [tree((x,y,0),7,i,('#5f9148','#6fa052','#528440')) for i,(x,y) in enumerate(((-7,28),(8,31),(1.5,52)))]
    for j in range(2):
        for i in range(5): J=lib('leavey').trooper(OCP,VST,('#dca57e','#8a5a3c','#c98f68','#e0ae88','#d9a27c')[(i+j)%5],'#2b2018',1.72+.03*((i*7+j)%5),(-3.4+1.5*i+.2*j,8.2+1.5*j,0),pi,i+j*5,False,False,None); lib('leavey').cover8(J['head'],OCP,.045,.9); pose(J,armL=.02,armR=.02,foreL=.05,foreR=.05)
    b,h,P=face('army'); b.rotation_euler=(0,0,pi); b.location=(.0,2.05,.74); on(h,lambda t:setattr(h,'rotation_euler',(.06-.10*ease((t-.3)/.7),0,.10-.10*ease((t-.3)/.7)))); return lambda t:aim(s.camera,V((.34-.10*t,.18+.06*t,1.14)),V((.0,2.05,1.12)),38,.01)
def s05b():   # one desert, then the next
    s=reset({**SET,'sun':(-.05,.95,.16),'sunp':2.6,'sky_top':'#6a5a8c','sky_hor':'#ffb878','fog':'#f0a070','fogd':130,'amb_up':'#6a5a88','amb_dn':'#5a4454','beams':.4}); f=lambda x,y:1.1*math.exp(-((y-11)/5)**2)+.12*noise.noise(V((x*.2,y*.3,2)))-.0; lib('stasney').land(f,[-60+2.5*i for i in range(49)],[1+1.3*i for i in range(40)],('#a8765a','#9a6a52','#b68262'),4); lib('leavey').ground(('#a8765a','#9a6a52','#b68262'),900,40,.02,3,(0,300,-.1)); noshade(disc(None,(4,800,92),(0,-1,0),78,mat('#ffe8b0',1.15,1,False),36)); ridge(620,70,'#a8688a',4,2400,200,0,-8)
    for i in range(6):
        J=lib('leavey').trooper(OCP,VST,SK,HR,1.72+.03*(i%4),(0,0,0),-pi/2,i+3,False,True,'rifle'); x0=-4.2-1.75*i+.3*(i%2); march(J,lambda t,x0=x0,i=i:(x0+5.6+1.1*t,11,f(x0+5.6+1.1*t,11)+.02,-pi/2),.9,i*1.7,.36)
    [(lambda r,i:(on(r,lambda t:(setattr(r,'location',(-9+7*i+9*t,70+12*i,16+3*i)),setattr(r,'rotation_euler',(-.10,0,-pi/2-.15))))))(lib('pixler').hawk(),i) for i in range(2)]; motes(40,((-3,3),(3,9),(.2,2.5)),3,(.004,.012),(.25,0,.02),('#ffc890','#ffb070')); return lambda t:aim(s.camera,V((.5+.2*t,2.0,1.15)),V((.4+.3*t,11,2.55)),32,.0)

COUNT_SHOTS=()
LABELS=[]
SOURCE=(72.7,'SOURCE: NATIONAL PURPLE HEART HONOR MISSION')
HITS=[];FLASHES=[];INSERTS=[]
