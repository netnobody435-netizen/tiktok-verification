"""Megan Leavey and Rex: the film follows a leash. Dog, leash and desert models are in this file."""
import random
from lp import *
SLUG='leavey'; FPS=30; END=74.8; PCT=67
VOICE='am_michael'; SPEED=1.08
SAY={'Leavey':'Leevy','2005':'two thousand five','2006':'two thousand six','2007':'two thousand seven','2012':'twenty twelve','September 4th':'September fourth','April 6th':'April sixth','20,000':'twenty thousand','Ramadi':'Ramahdee'}
L=[
("s01","A bomb just knocked her out.",0.2),
("s01","She comes to, and pulls on the leash.",0.25),
("s01","Is her dog still there?",0.4),
("s02","His name is Rex.",0.25),
("s03","Hers is Megan Leavey, a Marine from New York.",0.3),
("s04","Rex finds bombs. By smell.",0.25),
("s05","So they walk in front of everyone.",0.3),
("s07","Two tours in Iraq. More than a hundred missions.",0.35),
("s08","She keeps his leash clipped to her vest.",0.4),
("s09","September 4th, 2006. A farm road outside Ramadi.",0.3),
("s10","On a roof, someone is watching.",0.25),
("s11","That white boulder marks the spot.",1.35),
("s12","It throws them both through the air.",1.1),
("s13","She wakes up. She pulls.",1.4),
("s13","And he's there.",0.6),
("s14","They're the only dog team out there. So they keep working.",0.3),
("s15","Then she's flown to a hospital. Rex stays behind.",0.3),
("s16","Back in California, they heal together.",0.35),
("s17","In 2007, she leaves the Marines. She asks to take Rex home.",0.25),
("s18","The answer is no.",0.3),
("s18","He can still work.",0.4),
("s19","Four years go by.",0.5),
("s20","Then his face is paralyzed. His working days are over.",0.3),
("s21","She asks again. More than 20,000 people sign for her.",0.4),
("s22","April 6th, 2012.",1.0),
("s23","He's hers.",0.7),
("s24","In New York, Rex sees snow for the first time.",0.35),
("s25","They had eight months.",0.5),
("s26","A bomb. A rule. Four years.",0.3),
("s26","And he was still on the other end.",1.2),
]
T={'s01':(0,1.6),'s01b':(1.6,5.4),'s02':(5.4,6.8),'s03':(6.8,9.75),'s04':(9.75,11.75),'s05':(11.75,13.7),'s07':(13.7,16.95),'s08':(16.95,19.15),'s09':(19.15,21.65),'s09b':(21.65,23.75),'s10':(23.75,25.6),
   's11':(25.6,28.7),'s12':(28.7,31.35),'s13':(31.35,35.5),'s14':(35.5,39.1),'s15':(39.1,42.3),'s16':(42.3,44.85),'s17':(44.85,47.05),'s17b':(47.05,49.45),'s18':(49.45,51.2),'s18b':(51.2,52.25),'s19':(52.25,54.0),
   's20':(54.0,57.55),'s21':(57.55,61.5),'s22':(61.5,64.0),'s23':(64.0,65.45),'s24':(65.45,68.4),'s25':(68.4,70.0),'s26':(70.0,74.8)}
HIT1=27.85; HIT2=50.62; CLICK=63.45
_reset=reset
def reset(look):   # contact shadow only in the two wide shots: at small render size it is grain on faces and fur, and a third of the time
    s=_reset({**look,'ao':look.get('ao',0) if look.get('ao',0)>.5 else 0}); c=s.cycles; c.use_adaptive_sampling=True; c.adaptive_min_samples=2; c.adaptive_threshold=.02; return s   # flat facets stop after 2 rays, edges get 4
# ---------------------------------------------------------------- the dog
BK,TN,LT,MZ='#2e2724','#b9854c','#d6ae7a','#221d1c'
def _th(d): return math.atan2(d[0],-d[1])   # angle about X that turns local -Z to (dy,dz)
def _knee(H,W,a,b,sg):
    d=V((W[0]-H[0],W[1]-H[1])); L=max(.02,min(a+b-.001,d.length)); n=d.normalized(); q=(a*a-b*b+L*L)/(2*L); h=math.sqrt(max(0,a*a-q*q)); return V((H[0],H[1]))+n*q+V((-n.y,n.x))*h*sg
def dog(parent=None,loc=(0,0,0),rot=0,collar='#d8842c',old=False,k=1.0):
    """German shepherd facing +Y, standing on z=0. Origin on the ground under the hips; shoulders at y .5. Pose with dpose(), walk with gait()."""
    D={}; r=D['root']=empty('dog',parent,loc,(0,0,rot)); r.scale=(k,)*3; B,T_,L_,M,=mat(BK),mat(TN),mat(LT),mat(MZ if not old else '#8f8478')
    b=D['body']=empty('dbody',r,(0,0,.52))
    def coat(p): return 0 if p.normal.z>.12 and p.center.y<.6 else (2 if p.normal.z<-.55 or p.center.y>.6 else 1)
    loft([ring(*s,10) for s in ((-.15,.05,.06,.03),(-.09,.1,.12,.0),(.04,.118,.15,-.01),(.2,.108,.125,.0),(.36,.125,.17,-.03),(.5,.122,.185,-.035),(.61,.09,.14,-.01),(.66,.045,.07,.0))],[B,T_,L_],coat,b,'trunk')
    n=D['neck']=empty('neck',b,(0,.53,.05)); loft([ring(-.05,.11,.135,-.01,10),ring(.1,.102,.118,-.004,10),ring(.27,.076,.084,0,10)],[B,T_,L_],lambda p:0 if p.normal.z>.25 else (2 if p.normal.z<-.5 else 1),n,'neckm')
    loft([ring(.145,.104,.118,0,10),ring(.18,.10,.113,0,10)],mat(collar),None,n,'collar'); D['ring']=empty('ring',n,(0,.16,.124)); ico(.016,mat('#d9d3c4'),D['ring'],(0,0,0),1)
    h=D['head']=empty('dhead',n,(0,.27,.015))
    loft([ring(*s,10) for s in ((-.075,.045,.05,.005),(-.03,.08,.08,.01),(.05,.084,.082,.012),(.098,.066,.066,.0),(.125,.047,.05,-.014),(.235,.036,.036,-.02),(.262,.02,.02,-.018))],[B,T_,M],lambda p:2 if p.center.y>.118 else (0 if p.normal.z>.75 and p.center.y<.05 else 1),h,'skull')
    j=D['jaw']=empty('jaw',h,(0,.09,-.05)); loft([ring(-.02,.036,.016,0,6),ring(.13,.02,.012,0,6)],M,None,j); obj('tongue',[(-.016,.02,.012),(.016,.02,.012),(.017,.14,.014),(-.017,.14,.014),(.012,.165,-.02),(-.012,.165,-.02)],[(0,1,2,3),(3,2,4,5)],mat('#d9727a'),None,j)
    ico(.019,mat('#0f0d0d'),h,(0,.265,-.004),1,scale=(1.15,.8,.85))
    for sx in (1,-1):
        box((.034,.014,.026),mat('#241712'),h,(sx*.046,.106,.030),(-.45,sx*.15,-sx*.55)); box((.019,.016,.018),mat('#8a5526'),h,(sx*.046,.1075,.030),(-.45,sx*.15,-sx*.55)); box((.010,.018,.012),mat('#0c0908'),h,(sx*.046,.108,.030),(-.45,sx*.15,-sx*.55)); box((.0045,.019,.0045),mat('#ffffff',1),h,(sx*.049,.1085,.0355),(-.45,0,-sx*.55)); box((.030,.016,.011),mat('#3a2a20'),h,(sx*.044,.092,.053),(-.6,sx*.3,-sx*.5))
        e=D['ear'+('R' if sx>0 else 'L')]=empty('ear',h,(sx*.05,-.022,.07),(0,sx*.16,0)); w=.036
        obj('ear',[(-w,.012,0),(w,.012,0),(0,-.03,0),(sx*.004,-.004,.13)],[(0,1,3),(1,2,3),(2,0,3)],[mat('#a8705a'),B],[0,1,1],e)
    p=b; tl=(.12,.12,.12,.10); rr=(.034,.05,.052,.036,.008)
    for i in range(4):
        q=D[f'tail{i}']=empty('tail',p,(0,-.125,.05) if i==0 else (0,-tl[i-1],0)); loft([ring(.015,rr[i],rr[i],0,6),ring(-tl[i],rr[i+1],rr[i+1],0,6)],[B,T_],lambda p_:0 if p_.normal.z>-.35 else 1,q); p=q
    for nm,sx,f in (('LF',-1,1),('RF',1,1),('LH',-1,0),('RH',1,0)):
        u,v,w=[empty(nm+c,r) for c in 'abc']; D[nm]=(u,v,w,sx*(.075 if f else .08),f); t2=T_ 
        if f: loft([[(x,y,z) for x,y,z in ring_z(zz,a,c,8)] for zz,a,c in ((.03,.05,.075),(-.10,.043,.06),(-.19,.034,.04))],T_,None,u); loft([ring_z(.01,.034,.04,7),ring_z(-.2,.024,.027,7)],T_,None,v); loft([ring_z(.01,.026,.029,7),ring_z(-.075,.022,.026,7)],LTm(),None,w); paw=(0,.018,-.075)
        else: loft([ring_z(.05,.055,.095,8),ring_z(-.08,.052,.085,8),ring_z(-.215,.036,.05,8)],T_,None,u); loft([ring_z(.015,.036,.047,7),ring_z(-.11,.028,.036,7),ring_z(-.215,.02,.026,7)],T_,None,v); loft([ring_z(.015,.022,.032,7),ring_z(-.13,.02,.024,7)],LTm(),None,w); paw=(0,.02,-.13)
        loft([[(-.03,-.035+paw[1],paw[2]-.022),(.03,-.035+paw[1],paw[2]-.022),(.03,-.035+paw[1],paw[2]+.018),(-.03,-.035+paw[1],paw[2]+.018)],[(-.035,.05+paw[1],paw[2]-.022),(.035,.05+paw[1],paw[2]-.022),(.028,.03+paw[1],paw[2]+.02),(-.028,.03+paw[1],paw[2]+.02)]],LTm(),None,w,'paw')
    dpose(D); return D
def LTm(): return mat('#c99a62')
FEET=dict(LF=(.52,0,0),RF=(.52,0,0),LH=(-.05,0,0),RH=(-.05,0,0))
def dpose(D,hz=.52,pitch=0,feet=None,neck=.75,yaw=0,head=(-.7,0,0),tail=(-1.05,-.12,.12,.3),wag=0,jaw=0,hock=.36,ears=0,roll=0):
    """feet: (y, height, tilt) per paw in root space. neck/head: + looks up. hock: how far the hind foot leans (0 upright, 1.4 flat on the ground)"""
    F={**FEET,**(feet or {})}; b=D['body']; b.location=(0,0,hz); b.rotation_euler=(pitch,roll,0); D['neck'].rotation_euler=(neck,0,yaw); D['head'].rotation_euler=head; D['jaw'].rotation_euler=(-jaw,0,0)
    for i in range(4): D[f'tail{i}'].rotation_euler=(-tail[i],0,wag*(.5+.35*i))   # tail runs along -Y: a negative value droops
    for s in 'LR': D['ear'+s].rotation_euler=(ears,(-1 if s=='L' else 1)*(.16+.3*abs(ears)),0)
    c,s=math.cos(pitch),math.sin(pitch)
    for nm in ('LF','RF','LH','RH'):
        u,v,w,x,f=D[nm]; y,z,tl=F[nm]; q=(.50,-.06) if f else (0,-.02); H=V((q[0]*c-q[1]*s,hz+q[0]*s+q[1]*c))
        if f: a,bb,m,an=.19,.20,.095,tl-.12
        else: a,bb,m,an=.215,.215,.152,tl+hock
        W=V((y,z))+V((-math.sin(an)*m,math.cos(an)*m)); 
        if (W-H).length>a+bb-.003: W=H+(W-H).normalized()*(a+bb-.003)
        K=_knee(H,W,a,bb,-1 if f else 1)
        for e,o,d in ((u,H,K-H),(v,K,W-K)): e.location=(x,o[0],o[1]); e.rotation_euler=(_th(d),0,0)
        w.location=(x*1.0,W[0],W[1]); w.rotation_euler=(an,0,0)
def sit(D,**k): dpose(D,**{**dict(hz=.20,pitch=.70,feet=dict(LF=(.40,0,0),RF=(.40,0,0),LH=(.22,0,.0),RH=(.22,0,0)),hock=1.25,neck=.35,head=(-1.1,0,0),tail=(-.75,.5,.2,.1)),**k})
def lie(D,**k): dpose(D,**{**dict(hz=.17,pitch=.0,feet=dict(LF=(.78,.0,-1.2),RF=(.78,0,-1.2),LH=(.22,0,0),RH=(.22,0,0)),hock=1.35,neck=.35,head=(-.35,0,0),tail=(-.35,.2,.1,.1)),**k})
def gait(D,t,v=1.2,kind='walk',ph=0,**k):
    """feet stay planted while the body passes over them. v = metres a second; move root yourself at the same speed"""
    S,du,P=(.74,.62,dict(LH=0,LF=.25,RH=.5,RF=.75)) if kind=='walk' else (.84,.47,dict(LH=0,RF=.0,RH=.5,LF=.5)); f=v/S; F={}
    for nm,p0 in P.items():
        u=(t*f+ph+p0)%1; tr=S*du; y0=FEET[nm][0]
        if u<du: F[nm]=(y0+(.5-u/du)*tr,0,0)
        else: q=(u-du)/(1-du); F[nm]=(y0+(-.5+ease(q))*tr,(.075 if kind=='walk' else .10)*math.sin(pi*q),(-1.0 if nm[1]=='F' else .55)*math.sin(pi*q)*(1 if q<.7 else (1-q)/.3))
    a=2*pi*(t*f+ph); bob=math.cos(2*a+.6)*(.008 if kind=='walk' else .018); kk=dict(hz=.505+bob,pitch=.012*math.sin(2*a),feet=F,roll=.03*math.sin(a),wag=.12*math.sin(a)); kk.update(k); dpose(D,**kk)
def dog_anim(D,fn):
    """fn(t) poses and moves the dog; registers every joint for the .blend export"""
    es=[D['root'],D['body'],D['neck'],D['head'],D['jaw'],D['earL'],D['earR']]+[D[f'tail{i}'] for i in range(4)]+[e for n in ('LF','RF','LH','RH') for e in D[n][:3]]
    for i,e in enumerate(es): ANIM.append((e,fn if i==0 else (lambda t:None)))
def wp(e,p=(0,0,0)): return e.matrix_world@V(p)
def leash(a,b,length,r=.011,col='#e08a32',n=22,floor=None,wig=.0,flat=1.0):
    """a(t), b(t) -> world ends (called after the joints moved). Longer than the gap: it hangs, and lies on the floor when it reaches it"""
    m=4; o=obj('leash',[(0,0,i*.01+j*.001) for i in range(n+1) for j in range(m)],[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n) for j in range(m)],mat(col)); me=o.data
    def fn(t):
        bpy.context.view_layer.update(); A,B=V(a(t)),V(b(t)); L=length(t) if callable(length) else length; d=(B-A).length; ex=max(0,L-d); sg=math.sqrt(max(0,3*ex*max(d,.05)/8)); s=(B-A).cross(V((0,0,1))); s=s.normalized() if s.length>1e-5 else V((1,0,0)); P=[]
        for i in range(n+1):
            u=i/n; p=A.lerp(B,u); p.z-=4*sg*u*(1-u); 
            if floor is not None and p.z<floor+r: p+=s*min(.5,(floor+r-p.z))*wig*math.sin(u*9+1); p.z=floor+r
            P.append(p)
        for i,p in enumerate(P):
            tg=(P[min(n,i+1)]-P[max(0,i-1)]); q=tg.to_track_quat('Z','Y') if tg.length>1e-6 else Matrix.Identity(3).to_quaternion()
            for j in range(m): me.vertices[i*m+j].co=p+q@V((r*math.cos(pi/2*j+.785),r*flat*math.sin(pi/2*j+.785),0))
        me.update()
    ANIM.append((o,fn)); return o
def lab():
    s=reset(dict(sun=(-.5,-.6,.6),sunc='#ffe8c4',sunp=2.8,amb_up='#a9c2e8',amb_dn='#a08a76',fog='#f0d9b0',fogd=200,sky_top='#6fa6d6',sky_hor='#f6e2bd',sky_bot='#e8cfa0',ao=.3)); box((20,20,.1),mat('#cdb083'),None,(0,0,-.05))
    A=dog(loc=(-.7,.2,0)); dog_anim(A,lambda t:(gait(A,t,1.1,'walk',neck=.15,head=(-.55,0,0)),setattr(A['root'],'rotation_euler',(0,0,-pi/2))))
    B=dog(loc=(-.7,1.6,0),rot=-pi/2); dog_anim(B,lambda t:gait(B,t,2.3,'trot',jaw=.35))
    C=dog(loc=(-.9,-1.2,0),rot=-pi/2-.3); dog_anim(C,lambda t:sit(C,jaw=.3))
    E_=dog(loc=(.55,-1.3,0),rot=-pi+.4); dog_anim(E_,lambda t:dpose(E_))
    G=dog(loc=(-.6,-2.4,0),rot=-pi/2); dog_anim(G,lambda t:lie(G))
    return lambda t:aim(s.camera,(0,-9,2.6),(0,0,.6),42)
def labbase():
    s=reset(dict(sun=(-.5,-.6,.6),sunc='#ffe8c4',sunp=2.8,amb_up='#a9c2e8',amb_dn='#a08a76',fog='#f0d9b0',fogd=200,sky_top='#6fa6d6',sky_hor='#f6e2bd',sky_bot='#e8cfa0',ao=.3)); box((20,20,.1),mat('#cdb083'),None,(0,0,-.05)); return s
def lab2():
    s=labbase(); A=dog(); dog_anim(A,lambda t:(gait(A,t,1.1,'walk',neck=.15,head=(-.55,0,0)),setattr(A['root'],'rotation_euler',(0,0,-pi/2)))); 
    B=dog(); dog_anim(B,lambda t:(gait(B,t,2.3,'trot',jaw=.35),setattr(B['root'],'location',(0,0,.8)),setattr(B['root'],'rotation_euler',(0,0,-pi/2))))
    return lambda t:aim(s.camera,(.25,-4.2,.9),(.25,0,.75),50)
def lab3():
    s=labbase(); A=dog(); dog_anim(A,lambda t:sit(A,jaw=.3 if t<1 else 0)); 
    return lambda t:aim(s.camera,(.9 if t<1 else 0,1.9,.95),(0,.35,.72),50)
# ---------------------------------------------------------------- people, 2005-2012
DES=('#bfa57c','#a98c62','#d0b98f'); ACU=('#9aa08f','#858c7c','#b0b3a2'); COY,HAIR,SKN='#8d7650','#6a4527','#e0ab86'
def camo(J,cols,seed=1,share=.45):
    """breaks the plain cloth into patches of three colours"""
    rd=random.Random(seed); base=mat(cols[0])
    for o in J['root'].children_recursive:
        if o.type=='MESH' and o.data.materials and o.data.materials[0]==base:
            o.data.materials.append(mat(cols[1])); o.data.materials.append(mat(cols[2]))
            for p in o.data.polygons:
                if rd.random()<share: p.material_index=rd.choice((1,2))
def helmet(hd,cols,k=1.0,z=0,seed=2):
    rd=random.Random(seed); r=lambda zz,w,d,y=0:[(x*k,y_*k+y,z+zz*k) for x,y_,_ in ring_z(0,w,d,10)]
    o=loft([r(-.03,.168,.192,-.01),r(.05,.172,.196,-.008),r(.12,.15,.17,-.008),r(.175,.085,.1,-.008)],[mat(c) for c in cols],lambda p:rd.choice((0,0,1,2)),hd,'helmet'); box((.25*k,.05*k,.014*k),mat(cols[1]),hd,(0,.185*k,z-.012*k),(-.25,0,0)); return o
def rifle(par,loc,rot):
    e=empty('rifle',par,loc,rot); D=mat('#2c2c2e'); box((.045,.34,.08),D,e); tube((0,.16,.015),(0,.52,.015),.014,.012,D,e,5); box((.04,.17,.05),D,e,(0,.27,.015)); box((.04,.2,.09),D,e,(0,-.26,-.015),taper=.8); box((.03,.07,.17),D,e,(0,.05,-.11),(.2,0,0)); box((.03,.12,.03),D,e,(0,.0,.065)); return e
def trooper(cols=DES,vest=COY,skin=SKN,hair=HAIR,h=1.75,loc=(0,0,0),rot=0,seed=1,bun=False,gear=True,arms='rifle',parent=None):
    J=fig(cols[0],cols[0],skin,hair,None,cols[0],parent=parent,loc=loc,rot=rot,h=h); camo(J,cols,seed); b,hd=J['body'],J['head']
    for s in 'LR':   # sand boots
        for o in J['shin'+s].children:
            if o.name.startswith('box'): o.data.materials[0]=mat('#b59a70')
    if gear:
        C=mat(vest); loft([ring_z(.0,.212,.168),ring_z(.28,.235,.185),ring_z(.44,.2,.155)],C,None,b,'vest'); box((.12,.05,.1),C,b,(0,.0,.5))
        for x in (-.14,0,.14): box((.115,.06,.15),mat('#7b6643'),b,(x,.175,.10)); box((.12,.065,.03),C,b,(x,.178,.175))
        box((.2,.03,.09),mat('#7b6643'),b,(0,.17,.33)); box((.3,.07,.26),mat('#7b6643'),b,(0,-.185,.2)); helmet(hd,(cols[0],cols[1],cols[2]),.95,.078,seed)
    if bun: ico(.062,mat(hair),hd,(0,-.155,-.045),1,scale=(1.1,.8,.9))
    if arms=='rifle': rifle(b,(.02,.27,.17),(-.35,0,.55)); reach(J,'R',(.12,.2,.10),(1,-.3,-.6)); reach(J,'L',(-.10,.37,.17),(-1,-.2,-.6))
    J['clip']=empty('clip',b,(-.12,.225,.20)); return J
def civ(loc=(0,0,0),rot=0,top='#8c3b44',parent=None,h=1.68):
    J=fig(top,'#4a5c78',SKN,HAIR,None,top,parent=parent,loc=loc,rot=rot,h=h); hd=J['head']; ico(.05,mat(HAIR),hd,(0,-.16,.02),1); tube((0,-.165,.02),(0,-.2,-.2),.045,.02,mat(HAIR),hd,6); loft([ring_z(.44,.13,.115),ring_z(.55,.1,.1)],mat(top),None,J['body']); J['clip']=empty('clip',J['body'],(-.12,.2,.1)); return J
def pwalk(J,t,v=1.2,ph=0,amp=None,arms=True,lean=-.03):
    w=2*pi*v/1.42; a=math.sin(w*t+ph); c=math.cos(w*t+ph); A=amp or .36*min(1.25,v/1.25)
    pose(J,body=(lean,0,.05*a),legL=A*a+.03,legR=-A*a+.03,shinL=-.10-.62*A/.36*max(0,c),shinR=-.10-.62*A/.36*max(0,-c)); J['body'].location=(0,0,.93+.018*abs(c)); J['legL'].location.z=J['legR'].location.z=.915+.018*abs(c)-.01
    if arms:
        for n,s in (('L',-1),('R',1)):
            J['arm'+n].rotation_mode='XYZ'; J['fore'+n].rotation_mode='XYZ'; pose(J,**{'arm'+n:.38*a*s,'fore'+n:.35})
def pjoin(J,fn):
    es=[J[n] for n in ('root','body','head','armL','armR','foreL','foreR','legL','legR','shinL','shinR')]
    for i,e in enumerate(es): ANIM.append((e,fn if i==0 else (lambda t:None)))
def handler(loc_fn,yaw,v=1.2,side=.55,ahead=1.25,kind='walk',cols=DES,gear=True,sniff=True,ph=0,slack=.35,person=None,dogkw=None,col='#e08a32',lr=.013,neck=.0,jaw=.0):
    """Megan and Rex moving along together. loc_fn(t) -> her ground position; the dog is ahead of her on her left"""
    J=person or trooper(cols,bun=True,arms=None,h=1.68,gear=gear); D=dog(**(dogkw or {})); f=V((-math.sin(yaw),math.cos(yaw),0)); l=V((-f.y,f.x,0))
    def pf(t):
        J['root'].location=V(loc_fn(t)); J['root'].rotation_euler=(0,0,yaw); pwalk(J,t,v,ph,arms=False); reach(J,'L',(-.24,.33+.02*math.sin(5*t),.10),(-1,-.6,-.6)); q=math.sin(2*pi*v/1.42*t+ph); reach(J,'R',(.30,.12+.16*q,-.10),(.6,-1,-.2)); pose(J,head=(-.12,0,.12))
    pjoin(J,pf)
    def df(t):
        D['root'].location=V(loc_fn(t))+f*(ahead+.05*math.sin(1.3*t))+l*side; D['root'].rotation_euler=(0,0,yaw+.05*math.sin(1.1*t)); s=math.sin(2.6*t); gait(D,t,v,kind,ph,neck=(neck+.10*s if sniff else .55),yaw=.22*math.sin(1.9*t) if sniff else 0,head=(-.62+.08*math.sin(5*t),0,0) if sniff else (-.6,0,0),jaw=jaw)
    dog_anim(D,df); hand=lambda t:wp(J['foreL'],(0,0,-.31)); leash(hand,lambda t:wp(D['ring']),lambda t:ahead+slack+.15,lr,col); leash(lambda t:wp(J['clip']),hand,.42,lr,col,10); return J,D
# ---------------------------------------------------------------- places
IRAQ=dict(sun=(-.55,-.35,.62),sunc='#ffe7bd',sunp=2.9,amb_up='#b9c0cf',amb_dn='#a88c6c',fog='#ecd3a6',fogd=170,sky_top='#8fb0c4',sky_hor='#f3ddb2',sky_bot='#e6cb9c',ao=.45)
DUSK=dict(sun=(-.45,.7,.26),sunc='#ffb473',sunp=2.7,amb_up='#8e86ba',amb_dn='#8a5a5c',fog='#f0a878',fogd=130,sky_top='#434a86',sky_hor='#ffc088',sky_bot='#f0a878',ao=.4)
CALI=dict(sun=(-.5,-.55,.55),sunc='#ffeccb',sunp=2.8,amb_up='#a9c6ea',amb_dn='#a08f78',fog='#dfe6e0',fogd=420,sky_top='#4f95d8',sky_hor='#f2ead0',sky_bot='#dfe0cc',ao=.35)
FOGY=dict(sun=(-.3,.5,.75),sunc='#ffdca4',sunp=2.5,amb_up='#c3a883',amb_dn='#8f7354',fog='#c9a676',fogd=5.2,sky_top='#b8935f',sky_hor='#d3b184',sky_bot='#c9a676',ao=.25)
def ground(cols=('#cbb083','#c3a677','#d2b98d'),size=700,n=40,amp=.12,seed=2,loc=(0,0,0)): return terrain(size,n,amp,18,cols,(loc[0],loc[1],-amp*.8+loc[2]),seed)
def house(x,y,w,d,h,seed=1,rot=0,cols=('#cfb48a','#c2a57a','#d9c29b')):
    """flat-roofed mud brick or plaster house with a parapet"""
    rd=random.Random(seed); e=empty('house',None,(x,y,0),(0,0,rot)); c=mat(cols[seed%3]); box((w,d,h),c,e,(0,0,h/2)); K=mat('#5b4634')
    for sx,sy,lx,ly in ((0,-1,w,.2),(0,1,w,.2),(-1,0,.2,d),(1,0,.2,d)): box((lx+.1,ly+.1,.75),c,e,(sx*(w/2-.08),sy*(d/2-.08),h+.35))
    Q=[]
    for s in (-1,1):
        for i in range(max(1,int(w/2.6))): 
            x0=(i-(max(1,int(w/2.6))-1)/2)*2.5; Q.append(((x0,s*(d/2+.03),h*.58),(.42,0,0),(0,0,.5)))
        for i in range(max(1,int(d/3))): Q.append(((s*(w/2+.03),(i-(max(1,int(d/3))-1)/2)*2.8,h*.58),(0,.42,0),(0,0,.5)))
    Q.append(((w*.28,-d/2-.05,1.0),(.5,0,0),(0,0,1.0))); quads(Q,K,e); box((.9,.9,.8),mat('#9aa3a0'),e,(w*.25,d*.2,h+.5)); return e
def humvee(loc=(0,0,0),rot=0,col='#c2a878',parent=None):
    e=empty('humvee',parent,loc,(0,0,rot)); C,D,G,L=mat(col),mat('#2a2826'),mat('#46555a'),mat('#a88e60'); box((2.1,4.5,.5),L,e,(0,0,.85)); box((2.0,1.55,.42),C,e,(0,1.5,1.25),taper=.93); box((2.05,2.0,.95),C,e,(0,-.25,1.55),taper=.88); box((2.05,1.1,.6),C,e,(0,-1.7,1.35),taper=.95)
    quads([((-.45,.80,1.68),(.38,0,0),(0,-.05,.24)),((.45,.80,1.68),(.38,0,0),(0,-.05,.24))],G,e); quads([((s*1.0,y,1.7),(0,.34,0),(-s*.045,0,.22)) for s in (-1,1) for y in (.2,-.7)],G,e)
    box((1.6,.06,.34),D,e,(0,2.28,1.2)); quads([((x,2.32,1.2),(.05,0,0),(0,0,.14)) for x in [-.5+.2*i for i in range(6)]],mat('#77705c'),e); [disc(e,(s*.8,2.33,1.25),(0,1,0),.11,mat('#fff1c8',.9),8) for s in (-1,1)]; box((2.2,.2,.22),D,e,(0,2.36,.78))
    tube((0,-.25,2.02),(0,-.25,2.2),.5,.5,L,e,9); box((.9,.06,.4),C,e,(0,.25,2.35),(-.1,0,0)); tube((0,.2,2.42),(0,1.35,2.45),.035,.03,D,e,5)
    for sx in (-1,1):
        for y in (1.45,-1.45): tube((sx*.8,y,.48),(sx*1.12,y,.48),.48,.48,D,e,11); tube((sx*1.1,y,.48),(sx*1.14,y,.48),.2,.2,L,e,7)
    return e
def farm(look=IRAQ,yb=60,trees=True,houses=True,dense=1):
    """a dirt road along Y through farmland"""
    s=reset(look); ground(size=600,n=36); box((5.2,420,.1),mat('#dcc49a'),None,(0,140,-.01)); quads([((s_*1.05,140,.047),(.28,0,0),(0,210,0)) for s_ in (-1,1)],mat('#cbb087')); rd=random.Random(5); G=('#8f9a58','#7f8c4e','#a2a566','#97894f','#b3a468')
    for i in range(9):
        for sx in (-1,1): w=rd.uniform(15,22); q=mat(G[(i*2+(sx>0))%5]); y=-22+i*22; box((w,19.5,.16),q,None,(sx*(5.2+w/2),y,.05)); quads([((sx*(5.2+w/2),y-8+3.2*j,.15),(w/2-.6,0,0),(0,.35,0)) for j in range(6)],mat('#6f7c46' if (i+sx)%2 else '#8a8048'),None)
    box((1.6,420,.12),mat('#7fa09a'),None,(-4.3,140,.02)); [box((.7,420,.42),mat('#bda276'),None,(x,140,.1)) for x in (-3.2,-5.35)]
    if houses:
        for i,(x,y,w,d,h) in enumerate(((13,yb,8,7,3.4),(23,yb+9,7,8,5.8),(-15,yb+14,9,7,3.6),(-26,yb+30,8,8,6),(12,yb+34,9,8,3.5),(34,yb+36,8,8,3.4))): house(x,y,w,d,h,i,rd.uniform(-.12,.12))
    if trees:
        for i in range(int(11*dense)): palm((rd.choice((-1,1))*rd.uniform(8.5,34),yb+rd.uniform(-24,55),0),rd.uniform(6,9.5),i,sway=.03)
    return s
def boulder(x,y,r=.55): o=ico(r,mat('#f4efe4'),None,(x,y,r*.55),1,.14,(1.15,1,.85),7); return o
def poles(xs,y0,n,step=26,h=7.5):
    W=mat('#6d5a45')
    for i in range(n): y=y0+i*step; tube((xs,y,0),(xs,y,h),.1,.07,W,None,5); box((1.5,.09,.09),W,None,(xs,y,h-.5))
    for dx in (-.65,.65): quads([((xs+dx,y0+(i+.5)*step,h-.62),(.012,0,0),(0,step/2,0)) for i in range(n-1)],mat('#4d443c'))
def hand(parent=None,loc=(0,0,0),rot=(0,0,0),glove='#8a734c',sleeve=DES,k=1.0):
    """right hand, palm down, fingers along +Y. Returns root and a list of finger joints: curl them with grip()"""
    e=empty('hand',parent,loc,rot); e.scale=(k,)*3; G,G2=mat(glove),mat('#6f5c3c' if glove!=SKN else '#d29a78'); loft([[(-.036,-.055,-.016),(.036,-.055,-.016),(.034,-.055,.016),(-.034,-.055,.016)],[(-.046,.0,-.017),(.046,.0,-.017),(.042,.0,.018),(-.042,.0,.018)],[(-.046,.045,-.014),(.046,.045,-.014),(.042,.045,.014),(-.042,.045,.014)]],G,None,e)
    fs=[]
    for i,(x,L) in enumerate(((-.034,.040),(-.0115,.046),(.0115,.044),(.034,.035))):
        a=empty('f1',e,(x,.045,0)); tube((0,-.004,0),(0,L,0),.0122,.0112,G,a,6); b=empty('f2',a,(0,L,0)); tube((0,-.002,0),(0,L*.8,0),.0115,.0102,G2 if i%2 else G,b,6); c=empty('f3',b,(0,L*.8,0)); tube((0,-.002,0),(0,L*.55,0),.0104,.008,G,c,6); fs.append((a,b,c))
    th=empty('th',e,(-.040,-.028,-.006),(0,0,.75)); tube((0,0,0),(0,.05,0),.0145,.0125,G,th,6); t2=empty('t2',th,(0,.05,0),(0,0,-.5)); tube((0,-.002,0),(0,.036,0),.0125,.009,G,t2,6); fs.append((th,t2,None))
    rd=random.Random(3); S=[mat(c) for c in sleeve] if not isinstance(sleeve,str) else [mat(sleeve)]; loft([[(x,-.05,z) for x,z in [(w*math.cos(q),w*.8*math.sin(q)) for q in [2*pi*(j+.5)/8 for j in range(8)]]] if 0 else [(w*math.cos(2*pi*(j+.5)/8),y,.85*w*math.sin(2*pi*(j+.5)/8)) for j in range(8)] for y,w in ((-.055,.047),(-.13,.05),(-.22,.054),(-.32,.06),(-.45,.066))],S,lambda p:rd.randrange(len(S)),e,'sleeve'); tube((0,-.05,0),(0,-.075,0),.049,.05,mat('#5e4e34') if glove!=SKN else S[0],e,8); return e,fs
def grip(fs,k):
    for a,b,c in fs[:4]: a.rotation_euler=(-.25-1.05*k,0,0); b.rotation_euler=(-.25-1.35*k,0,0); c.rotation_euler=(-.15-.85*k,0,0)
    th,t2,_=fs[4]; th.rotation_euler=(-.75*k,.0,.75-.35*k); t2.rotation_euler=(-.3*k,0,-.5-.3*k)
def dust(n,box_,seed=1,r=(.004,.016),cols=('#e8cda0','#a88a60'),drift=(.15,.05,.04),fall=0):
    rd=random.Random(seed); (x0,x1),(y0,y1),(z0,z1)=box_
    for i in range(n):
        o=ico(rd.uniform(*r),mat(cols[i%len(cols)]),None,sub=1); a,b,c,q=rd.uniform(x0,x1),rd.uniform(y0,y1),rd.uniform(z0,z1),rd.uniform(.5,1.5); H=z1-z0
        ANIM.append((o,lambda t,o=o,a=a,b=b,c=c,q=q:setattr(o,'location',(a+drift[0]*q*t+.04*math.sin(t*2+c*9),b+drift[1]*q*t,z0+((c-z0+drift[2]*q*t-fall*q*t)%H)))))
def plume(loc,t0=-1,seed=3): puffs(loc,t0,34,7,5,('#d8bf94','#c2a578','#a98d64'),seed,(3.2,5.5),(1.0,2.4),.5); column((loc[0],loc[1],.5),15,2.6,18,seed,('#8d755a','#a68b69','#c0a47b'),(.25,.05),.10,fire=False)
def text3(s_,size,m,parent=None,loc=(0,0,0),rot=(0,0,0),align='CENTER'):
    c=bpy.data.curves.new('txt','FONT'); c.body=s_; c.size=size; c.align_x=align; c.align_y='CENTER'; import glob
    p=glob.glob('/usr/share/fonts/**/Anton-Regular.ttf',recursive=True)
    if p: c.font=bpy.data.fonts.load(p[0],check_existing=True)
    c.materials.append(m); o=bpy.data.objects.new('txt',c); bpy.context.scene.collection.objects.link(o); o.parent=parent; o.location=loc; o.rotation_euler=rot; return o
def fence(x0,x1,y,h=2.3,z=0,gate=None,col='#8f9698',step=.17,r=.006):
    """chain link: posts, rails, diagonal wires. gate=(a,b) stays open"""
    M=mat(col); Q=[]; n=int((x1-x0)/step)
    for i in range(-int(h/step),n+1):
        for sg in (1,-1):
            a=x0+i*step; za,zb=0,h
            xa,xb=(a,a+h) if sg>0 else (a+h,a); lo=max(x0,min(xa,xb)); hi=min(x1,max(xa,xb))
            if hi-lo<.05: continue
            f=lambda x:(x-a) if sg>0 else (a+h-x); p,q=V((lo,y,z+f(lo))),V((hi,y,z+f(hi))); m=(p+q)/2; d=(q-p)/2; w=V((d.z,0,-d.x)).normalized()*r; Q.append((m,d,w))
    quads(Q,M)
    for i in range(int((x1-x0)/2.4)+1): tube((x0+i*2.4,y,z),(x0+i*2.4,y,z+h+.05),.035,.035,M,None,6)
    tube((x0,y,z+h),(x1,y,z+h),.028,.028,M,None,5)
def pendleton(look=CALI,back=False):
    s=reset(look); ground(('#c2ae79','#b6a46f','#cbb886'),600,34,.15)
    if back: ridge(-120,26,'#a9a268',3,700,-80,0,-3,24); ridge(-240,56,'#8f9a78',6,1100,-120,-40,-4,24); ridge(-420,85,'#9fb0a6',9,1800,-160,60,-4,24); return s
    ridge(170,30,'#a9a268',3,900,120,0,-3,24); ridge(300,62,'#8f9a78',6,1300,160,40,-4,24); ridge(520,95,'#9fb0a6',9,2200,200,-60,-4,24); return s
def kennels(y=9,x=0,back=False):
    e=empty('kennels',None,(x,-y if back else y,0),(0,0,pi if back else 0)); W,R_=mat('#e6dcc2'),mat('#a65b42'); box((22,5,2.9),W,e,(0,2.5,1.45)); box((23.4,6.6,.25),R_,e,(0,2.4,3.0)); quads([((-9.5+i*2.4,-.03,1.0),(.45,0,0),(0,0,.95)) for i in range(9)],mat('#4f5f66'),e); quads([((-8.3+i*2.4,-.03,2.1),(.35,0,0),(0,0,.25)) for i in range(8)],mat('#7fa3b4'),e)
# ---------------------------------------------------------------- shots
def s01():
    s=farm({**IRAQ,'fogd':120,'ao':.8},52); boulder(3.0,1,.5); plume((1.5,1.5,0),-1.0); humvee((-.3,-24,0)); humvee((.2,-34,0)); poles(7.5,-40,7)
    return lambda t:aim(s.camera,V((-9+.8*t,-31+4.5*t,8.5-.9*t))+shake(t,.12,5),V((.6,2,4.2)),33,.03)
def ground_pov(look=FOGY,pebbles=True,cols=('#b89a6b','#ad8f61','#c2a577')):
    s=reset(look); ground(cols,60,30,.05,4); rd=random.Random(8)
    if pebbles:
        for i in range(60): x,y=rd.uniform(-1.6,1.6),rd.uniform(.0,7); ico(rd.uniform(.012,.06),mat(rd.choice(('#8f7450','#d2b88c','#a4875c'))),None,(x,y,.01),1,.2,seed=i) if abs(x)>.09 else None
    return s
def megahand(t0,t1,pull=.10,glove='#8a734c',sleeve=DES,z=.055,y=.62):
    """hand from the right that closes on the leash at t0..t1 and pulls it back. Returns fist position function"""
    e,fs=hand(None,(0,0,0),(0,0,1.15),glove,sleeve,1.0); L=lambda t:V((.045,y-pull*ease((t-t1)/.35)+.006*math.sin(t*3),z+.012+.035*ease((t-t1)/.4)))
    def fn(t): k=ease((t-t0)/(t1-t0)); e.location=L(t)+V((.03,-.012,.028+.02*(1-k))); e.rotation_euler=(-.10+.10*k,.12,1.15); grip(fs,.12+.85*k)
    ANIM.append((e,fn)); [ANIM.append((j,lambda t:None)) for f in fs for j in f if j]; return L
def s01b():
    s=ground_pov({**FOGY,'fogd':4.2}); L=megahand(1.0,1.55,.12)
    leash(lambda t:(.32,.12,.02),L,.60,.0085,n=14,floor=.0,wig=.6); leash(L,lambda t:(-.06,6.3,.05),lambda t:5.95-.12*ease((t-1.55)/.35),.0085,n=46,floor=.0,wig=.55*1)
    dust(60,((-.8,.8),(.3,3),(.02,1.3)),2)
    return lambda t:aim(s.camera,V((.02+.02*t,-.30+.13*t,.40-.012*t))+shake(t,.012,3),V((.05,1.7+.15*t,.17)),31,.05-.02*t)
def rexhead(D,t,k): sit(D,jaw=.28*(.6+.4*math.sin(t*9)),yaw=.5-.42*k,head=(-.98-.05*k,0,.06*math.sin(t*2)),ears=-.12*(1-k))
def s02():
    s=pendleton({**CALI,'sun':(.55,.6,.5)},True); kennels(9,1,True); fence(-8,8,-6.4,step=.24); D=dog(loc=(0,-.35,0)); dog_anim(D,lambda t:rexhead(D,t,ease((t-.1)/.55)))
    return lambda t:aim(s.camera,V((.34-.10*t,1.55-.10*t,1.0)),V((.0,.05,.80)),45,-.02)
def cover8(hd,cols,z=.285,k=1.1):
    rd=random.Random(4); r=lambda zz,w,d:[(x*k,y*k-.01,z+zz*k) for x,y,_ in ring_z(0,w,d,8)]; M=[mat(c) for c in cols]; loft([r(-.02,.156,.176),r(.05,.158,.178)],M,lambda p:rd.choice((0,0,1,2)),hd); loft([r(.05,.166,.188),r(.10,.172,.192),r(.112,.10,.12)],M,lambda p:rd.choice((0,1,2)),hd); box((.25*k,.13*k,.014),M[1],hd,(0,.205*k,z-.018*k),(-.28,0,0))
def megan_bust(cap=True,shirt=DES,civil=False):
    b,h=bust(None,shirt=shirt[0],tie=None,hair=HAIR,hat=None,chev=0,skin=SKN); b.scale=(.9,.93,.95); h.scale=(.94,.95,.98); rd=random.Random(6); base=mat(shirt[0])
    for o in b.children_recursive:
        if o.type=='MESH' and o.data.materials[0]==base and len(o.data.polygons)>5 and not civil:
            o.data.materials.append(mat(shirt[1])); o.data.materials.append(mat(shirt[2])); import bmesh
            bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=2,use_grid_fill=True); bm.to_mesh(o.data); bm.free()
            for p in o.data.polygons:
                if rd.random()<.45: p.material_index=rd.choice((1,2))
    for o in h.children:
        if o.type=='MESH' and o.data.materials[0]==mat(HAIR) and abs(o.location.z-.23)<.004: o.rotation_euler=(0,.01 if o.location.x>0 else -.01,o.rotation_euler.z); o.scale=(1,.9,.7)
    obj('tee',[(-.07,.2,.235),(.07,.2,.235),(.0,.215,.10)],[(0,1,2)],mat('#6d7046'),None,b); H=mat(HAIR)
    for sx in (1,-1): loft([[(sx*.148,.055,.29),(sx*.165,-.02,.29),(sx*.160,-.02,.29),(sx*.13,.075,.29)],[(sx*.155,.035,.10),(sx*.168,-.05,.10),(sx*.15,-.05,.10),(sx*.14,.04,.10)]],H,None,h); box((.056,.006,.007),mat('#3d2718'),h,(sx*.060,.165,.2055),(0,-sx*.06,-sx*.25))
    ico(.085,H,h,(0,-.19,.16),1,scale=(1.1,.8,1)); box((.066,.013,.018),mat('#b5655a'),h,(0,.154,.078)); 
    if cap: cover8(h,shirt)
    return b,h
def s03():
    s=pendleton({**CALI,'sun':(.55,.6,.5)},True); kennels(9,1,True); fence(-8,8,-6.4,step=.24); b,h=megan_bust(); b.location=(-.24,-.2,.62); D=dog(loc=(.44,-.42,0),rot=.12); dog_anim(D,lambda t:rexhead(D,t+2,1-.75*ease((t-1.5)/.6)))
    ANIM.append((h,lambda t:setattr(h,'rotation_euler',(.02*math.sin(t*1.6),0,-.38+.36*ease((t-.25)/.7))))); ANIM.append((b,lambda t:setattr(b,'location',(-.24,-.2,.62+.005*math.sin(t*2)))))
    return lambda t:aim(s.camera,V((.10-.09*t,2.75-.13*t,1.12)),V((.0,-.2,.96)),40,.01)
def s04():
    s=pendleton({**CALI,'fogd':260}); kennels(13,2); fence(-10,12,9.5); C=[mat(c) for c in ('#8a8f5a','#a08a5c','#6f7a58')]
    for i,(x,y) in enumerate(((-1.2,1.0),(.2,1.05),(1.6,1.0),(3.0,1.1),(4.4,1.0))): box((.85,.55,.5),C[i%3],None,(x,y,.25),(0,0,.08*(i%3-1))); box((.89,.59,.06),C[(i+1)%3],None,(x,y,.52),(0,0,.08*(i%3-1))); quads([((x,y-.30,.3),(.16,0,0),(0,0,.05))],mat('#e8dcb0'))
    D=dog(loc=(0,.25,0)); v=1.15; x=lambda t:-1.3+v*t if t<1.35 else -1.3+v*1.35
    def df(t):
        k=ease((t-1.3)/.35); D['root'].location=(x(t),.28,0); D['root'].rotation_euler=(0,0,-pi/2+.18*math.sin(t*1.7)+.55*k)
        if t<1.35: gait(D,t,v,'walk',0,neck=-.42+.08*math.sin(t*6),head=(-.38+.06*math.sin(t*17),0,0),yaw=.22*math.sin(t*3.1),jaw=0)
        else: kk=ease((t-1.35)/.45); dpose(D,hz=.505-.30*kk,pitch=.70*kk,feet=dict(LF=(.52-.12*kk,0,0),RF=(.52-.12*kk,0,0),LH=(-.05+.27*kk,0,0),RH=(-.05+.27*kk,0,0)),hock=.36+.89*kk,neck=-.42+.55*kk,head=(-.38-.35*kk,0,0),tail=(-1.05+.3*kk,-.12+.6*kk,.12,.3))
    dog_anim(D,df); leash(lambda t:(x(t)-1.9,-.1,1.35),lambda t:wp(D['ring']),2.5,.011)
    for i in range(22):
        rd=random.Random(i); o=ico(.012,mat('#ffb04a',1),None,sub=1); q=rd.random(); ANIM.append((o,lambda t,o=o,q=q,i=i:(setattr(o,'location',(1.75-1.9*((q+t*.45)%1)+.05*math.sin(i),.68-.35*((q+t*.45)%1),.32-.2*((q+t*.45)%1)+.05*math.sin(t*4+i))),setattr(o,'scale',(math.sin(pi*((q+t*.45)%1)),)*3))))
    return lambda t:aim(s.camera,V((x(t)*.95+.55,-3.1,.68)),V((x(t)*.95+.30,.5,.62)),36,.0)
def s05():
    s=farm({**IRAQ,'sun':(-.5,-.6,.6)},70,dense=.8); v=1.15; handler(lambda t:(.35,9-v*t,0),pi,v,side=-.62,ahead=1.35,neck=.1); 
    for i,(x,y) in enumerate(((-1.5,13.5),(1.7,15),(-1.7,18))): J=trooper(ACU,'#7f8577',('#c98f68','#e0ae88','#a86f4a')[i],'#2b2018',1.8,seed=i+3); pjoin(J,lambda t,J=J,x=x,y=y,i=i:(setattr(J['root'],'location',(x,y-v*t,0)),setattr(J['root'],'rotation_euler',(0,0,pi)),pwalk(J,t,v,i*1.7,arms=False)))
    for y,x in ((23,.1),(33,-.2)): h=humvee(rot=pi); ANIM.append((h,lambda t,h=h,x=x,y=y:setattr(h,'location',(x,y-v*t,.01*math.sin(t*14)))))
    return lambda t:aim(s.camera,V((-.75,4.3-1.10*t,.72)),V((.18,9-v*t,.50)),33,.015)
def street(look):
    s=reset(look); ground(('#bfa074','#b4956a','#c8aa7e'),240,24,.05); 
    for i in range(7):
        house(-7.6-(i%2)*.7,2+i*9,7,8.2,(4,6.6,3.6,7,4.2,6.4,5)[i],i,0); house(7.6+(i%3)*.4,-1+i*9,7,8.2,(6.4,3.8,6.8,4,7.2,4,6)[i],i+1,0)
    m=empty('tower',None,(4,66,0)); W=mat('#d8c39c'); tube((0,0,0),(0,0,17),1.5,1.2,W,m,10); tube((0,0,17),(0,0,17.8),1.9,1.9,W,m,10); tube((0,0,17.8),(0,0,21),1.0,.9,W,m,10); ico(1.25,mat('#5f9a94'),m,(0,0,21.6),2,scale=(1,1,1.25)); d=ico(5,mat('#5f9a94'),None,(-6,72,7),2,scale=(1,1,.85))
    for i in range(6): quads([((0,4+i*8,5.2+.3*(i%2)),(4.6,0,.12*(-1)**i),(0,.013,0))],mat('#3a3030'))
    return s
def car(loc,rot,col='#b8b2a4'):
    e=empty('car',None,loc,(0,0,rot)); C,D=mat(col),mat('#2a2826'); box((1.65,4.2,.55),C,e,(0,0,.62),taper=.96); box((1.5,2.1,.55),mat('#47545a'),e,(0,-.2,1.15),taper=.8); box((1.22,1.6,.05),C,e,(0,-.2,1.44))
    for x in (-.78,.78):
        for y in (-1.3,1.35): tube((x-.08,y,.33),(x+.08,y,.33),.33,.33,D,e,10)
    for x in (-.55,.55): box((.3,.05,.14),mat('#f0e6c8'),e,(x,2.1,.68)); box((.3,.05,.14),mat('#a8382e'),e,(x,-2.1,.68))
    return e
def s07():
    s=street({**DUSK,'sun':(-.18,.8,.30),'fogd':85}); disc(None,(-6,240,48),(0,-1,0),13,mat('#fff0c4',1.05,1,False),28).visible_shadow=False; v=1.05; car((2.6,13,0),.06,'#b8a890'); handler(lambda t:(-.35,5.2+v*t,0),0,v,side=.75,ahead=1.25,neck=-.1,lr=.015)
    for i,(x,y) in enumerate(((-2.7,3.0),(2.2,1.6))): J=trooper(DES,COY,'#c98f68','#2b2018',1.8,seed=i+3); pjoin(J,lambda t,J=J,x=x,y=y,i=i:(setattr(J['root'],'location',(x,y+4+v*t,0)),pwalk(J,t,v,i*2,arms=False)))
    return lambda t:aim(s.camera,V((-1.0+.10*t,.6+.85*t,.95)),V((-.45,12,2.75)),31,.01)
def s08():
    s=reset({**IRAQ,'sun':(-.6,-.5,.55),'ao':.2,'fogd':60}); ground(); house(-6,-9,8,6,4.5,2); palm((3,-12,0),7,1); J=trooper(DES,bun=True,arms=None,h=1.68); D=dog(loc=(-.50,.02,0),rot=-.5); G=mat('#8a734c')
    for sd_ in 'LR': ico(.056,G,J['fore'+sd_],(0,0,-.29),1,scale=(.85,1.05,1.35))
    k=lambda t:ease((t-.25)/.55)
    def pf(t): reach(J,'R',V((.22,.26,.02)).lerp(V((-.02,.29,.205)),k(t)),(1,-.2,-.6)); reach(J,'L',(-.27,.27,.0),(-1,-.5,-.6)); pose(J,head=(-.30,0,.34),body=(-.05,0,0)); J['body'].location=(0,0,.95+.004*math.sin(t*2))
    pjoin(J,pf); dog_anim(D,lambda t:sit(D,yaw=-.35-.1*math.sin(t),neck=.62,head=(-.55,0,.12),jaw=.22)); J['clip'].location=(-.05,.225,.20); tube((-.06,.21,.215),(-.04,.25,.19),.014,.014,mat('#d9d3c4'),J['body'],6)
    leash(lambda t:wp(J['foreR'],(0,.0,-.33)).lerp(wp(J['clip'],(0,.04,0)),ease((t-.55)/.3)),lambda t:wp(D['ring']),1.12,.0115,n=26)
    return lambda t:aim(s.camera,V((-1.15+.10*t,2.05-.10*t,1.32)),V((-.17,.1,1.0)),38,.02)
def s09():
    s=farm({**IRAQ,'fogd':210,'ao':1.0},64); boulder(3.1,34); poles(7.5,-30,8); v=1.2; handler(lambda t:(.4,6+v*t,0),0,v,side=.6,ahead=1.6,lr=.03)
    for i,(x,y) in enumerate(((-1.6,0),(1.7,-2),(-1.7,-4.5),(1.5,-6))): J=trooper(ACU,'#7f8577','#c98f68','#2b2018',1.8,seed=i+3); pjoin(J,lambda t,J=J,x=x,y=y,i=i:(setattr(J['root'],'location',(x,y+v*t,0)),pwalk(J,t,v,i*1.7,arms=False)))
    for y,x in ((-13,.1),(-24,-.2)): h=humvee(); ANIM.append((h,lambda t,h=h,x=x,y=y:setattr(h,'location',(x,y+v*t,0))))
    return lambda t:aim(s.camera,V((-11+.9*t,-22+2.2*t,14.5-1.3*t)),V((2.0,14+t,1.0)),33,-.02)
def s09b():
    s=farm({**IRAQ,'sun':(.45,-.6,.62)},60,dense=.8); v=1.15; handler(lambda t:(.55,v*t,0),0,v,side=.62,ahead=1.45,neck=-.38,lr=.012,ph=.3); h=humvee(); ANIM.append((h,lambda t:setattr(h,'location',(0,-13+v*t,0))))
    return lambda t:aim(s.camera,V((-1.45,3.75+v*t,.42))+shake(t,.012,4),V((.12,1.35+v*t,.36)),33,-.02)
def s10():
    s=farm({**IRAQ,'sun':(.6,.45,.5),'fogd':150},60,houses=False); boulder(-1.9,11,.65); K=mat('#7a5e44'); W=mat('#8d6f50')
    e=empty('roof',None,(17,-19,0)); e.rotation_euler=(0,0,.62); box((16,9,5.6),W,e,(0,-3.4,2.8)); box((16,.35,1.0),W,e,(0,1.0,6.05)); [box((1.0,.4,.18),W,e,(-7+2.0*i,1.0,6.62)) for i in range(8)]
    for i,(x,c) in enumerate(((-.75,'#4d4440'),(.62,'#5a4a3e'))):
        J=fig(c,'#3d3632','#8a5f45','#1f1816',None,c,parent=e,loc=(x,.25,5.15),rot=.12*(1-2*i)); pose(J,body=-.35,head=.28,armL=.9,armR=1.0,foreL=.7,foreR=.8,legL=1.0,legR=.1,shinL=-1.6,shinR=-1.7); ANIM.append((J['head'],lambda t,J=J,i=i:setattr(J['head'],'rotation_euler',(.25,0,.10*math.sin(t*1.4+i)))))
    v=1.2; handler(lambda t:(.4,2.2+v*t,0),0,v,side=.6,ahead=1.6,lr=.035)
    for i,(x,y) in enumerate(((-1.6,-2.5),(1.7,-4))): J=trooper(ACU,'#7f8577','#c98f68','#2b2018',1.8,seed=i+3); pjoin(J,lambda t,J=J,x=x,y=y,i=i:(setattr(J['root'],'location',(x,y+v*t,0)),pwalk(J,t,v,i*1.7,arms=False)))
    h=humvee(); ANIM.append((h,lambda t:setattr(h,'location',(0,-10+v*t,0))))
    return lambda t:aim(s.camera,V((19.3-.15*t,-22.2+.2*t,8.35)),V((3.9,-1.0,2.9)),35,.02)
def s11():
    h=HIT1-T['s11'][0]; s=farm({**IRAQ,'sun':(-.55,-.5,.6)},75,dense=.8); boulder(-1.75,1.6,.42); v=1.1; J,D=handler(lambda t:(.75,7.2-v*t,0),pi,v,side=-.55,ahead=1.5,neck=-.25,lr=.016); hv=humvee(rot=pi); ANIM.append((hv,lambda t:setattr(hv,'location',(0,25-v*t,0))))
    for i,(x,y) in enumerate(((-1.5,17),(1.7,18.5))): M=trooper(ACU,'#7f8577','#c98f68','#2b2018',1.8,seed=i+3); pjoin(M,lambda t,M=M,x=x,y=y,i=i:(setattr(M['root'],'location',(x,y-v*min(t,h),0)),setattr(M['root'],'rotation_euler',(0,0,pi)),pwalk(M,min(t,h),v,i*1.7,arms=False)))
    vis=[o for e in (J['root'],D['root']) for o in e.children_recursive]+[o for o in bpy.data.objects if o.name.startswith('leash')]; g=empty('gate'); ANIM.append((g,lambda t:[setattr(o,'hide_render',t>h+.09) for o in vis]))
    pixel_fx('explosions/dirt-explosion',(-.8,3.6,.2),.42,t0=h,face=(0,-1),speed=1.1,cell=12,heat=300); pixel_fx('explosions/big-explosion',(-.9,3.2,.4),.42,t0=h,face=(0,-1),speed=1.3,cell=12,heat=170); puffs((-.4,4.6,.2),h+.03,95,4.6,3.6,('#d8bf94','#c2a578','#a98d64','#8f7450'),5,(1.8,3.2),(.35,.85),.5)
    rd=random.Random(3)
    for i in range(30):
        o=ico(rd.uniform(.04,.16),mat(rd.choice(('#8f7450','#6f583c','#c2a578'))),None,sub=1,jit=.25,seed=i); d=V((rd.uniform(-1,1),rd.uniform(-1,.8),rd.uniform(.7,1.8)))*rd.uniform(3,9); ANIM.append((o,lambda t,o=o,d=d:(setattr(o,'location',V((-1.2,2.2,.2))+d*max(0,t-h)+V((0,0,-4.9))*max(0,t-h)**2),setattr(o,'scale',(1,)*3 if t>h else (.0001,)*3))))
    return lambda t:aim(s.camera,V((-2.7+.25*t,-4.6+.3*t,.80))+shake(t,.55*math.exp(-(t-h)*2.4) if t>h else .012,13),V((-.45,5,1.25+.9*ease((t-h)/.5))),37,.02)
def s12():
    s=reset({**FOGY,'fogd':7,'sun':(.4,.6,.7),'sky_top':'#8f7048','sky_hor':'#c9a070','sky_bot':'#6d5538','fog':'#a98659','amb_up':'#a58a6a','amb_dn':'#6a5038'}); rd=random.Random(5)
    for i in range(80):
        o=ico(rd.uniform(.02,.17)*(1 if i%5 else 1.7),mat(rd.choice(('#7d6242','#a4865c','#5e4830','#c5a678'))),None,sub=1,jit=.28,seed=i); p=V((rd.uniform(-2.2,2.2),rd.uniform(.6,7),rd.uniform(-2.4,3.4))); d=V((rd.uniform(-.25,.25),rd.uniform(-.2,.2),rd.uniform(.05,.55)))*1.3; w=rd.uniform(-1.4,1.4)
        ANIM.append((o,lambda t,o=o,p=p,d=d,w=w:(setattr(o,'location',p+d*t*1.0-V((0,0,.12))*t*t),setattr(o,'rotation_euler',(w*t,w*.7*t+1,w)))))
    # the leash, thrown: a slow curl with a loose clip at one end and her glove strap at the other
    n=54; m=4; o=obj('fly',[(0,i*.01,j*.001) for i in range(n+1) for j in range(m)],[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n) for j in range(m)],mat('#f59a35',.55)); me=o.data; tip=empty('tip'); tube((0,0,0),(0,0,.10),.022,.018,mat('#d9d3c4'),tip,6); a=empty('hook',tip,(0,0,.12)); [tube((.035*math.cos(q),0,.045*math.sin(q)),(.035*math.cos(q+.7),0,.045*math.sin(q+.7)),.009,.009,mat('#d9d3c4'),a,5) for q in [i*.7-1.2 for i in range(8)]]
    P=lambda u,t:V((-.95+1.9*u+.22*math.sin(3.0*u*2+t*1.1),2.3+.45*math.cos(5*u+t*.7),.05+.75*math.sin(4.6*u+.4+t*.85)*(1-.25*u)+.22*t-.05*t*t))
    def fn(t):
        for i in range(n+1):
            u=i/n; p=P(u,t); q=(P(min(1,u+.01),t)-P(max(0,u-.01),t)).to_track_quat('Z','Y')
            for j in range(m): me.vertices[i*m+j].co=p+q@V((.030*math.cos(pi/2*j+.785),.030*math.sin(pi/2*j+.785),0))
        me.update(); tip.rotation_mode='QUATERNION'; tip.location=P(1,t); tip.rotation_quaternion=(P(1,t)-P(.98,t)).to_track_quat('Z','Y')
    ANIM.append((o,fn)); ANIM.append((tip,lambda t:None))
    return lambda t:aim(s.camera,V((.05*t,-1.3+.12*t,.25)),V((0,3,.42)),33,-.22+.13*t)
def s13():
    s=ground_pov({**FOGY,'fogd':3.9}); D=dog(loc=(-.35,5.75,0),rot=pi+.55); L=megahand(.25,.75,.10); g0=1.55; Y=lambda t:3.72*ease((t-g0)/1.35)
    def df(t):
        k=ease((t-2.35)/.75); a=ease((t-1.75)/.55); w=math.sin(t*34)*.35*max(0,1-abs(t-3.45)/.32); lo=dict(hz=.17,neck=-.35,head=-.2,hock=1.35); F=dict(LF=(.78-.26*k,0,-1.2*(1-k)),RF=(.78-.26*k,0,-1.2*(1-k)),LH=(.22-.27*k,0,0),RH=(.22-.27*k,0,0))
        dpose(D,hz=.17+.335*k,feet=F,neck=-.35+.75*a+.30*k,head=(-.2-.38*a-.1*k,w*1.2,.15*a),yaw=w*.6,roll=w*.25,hock=1.35-.99*k,ears=-.5*(1-a),tail=(-.35-.7*k,.2-.3*k,.1,.2),wag=.5*math.sin(t*9)*ease((t-3.2)/.4))
    dog_anim(D,df); leash(lambda t:(.32,.12,.02),L,.60,.0085,n=14,floor=.0,wig=.6); leash(L,lambda t:wp(D['ring']),lambda t:5.65-.42*ease((t-.8)/.45),.0095,n=46,floor=.0,wig=.5)
    dust(60,((-1,.9),(.3,5),(.02,1.4)),2)
    return lambda t:aim(s.camera,V((.0+.36*ease((t-g0)/1.5),-.26+Y(t)*1.04,.36+.18*ease((t-g0)/1.4)))+shake(t,.010,3),V((-.02-.30*ease((t-2.0)/.9),1.75+Y(t)*1.06,.10+.36*ease((t-2.1)/.9))),30,.03)
def s14():
    s=farm({**IRAQ,'sun':(.55,.35,.55),'fogd':95,'sky_top':'#8c9aa0','sunc':'#ffd9a0'},24,dense=.9); v=1.2; handler(lambda t:(.5,v*t,0),0,v,side=.75,ahead=1.35,neck=.0,lr=.014); column((-13,40,1),22,3,16,4,('#6a5a4c','#7f6c58','#98836a'),(.3,0),.10,fire=False)
    for i,(x,y) in enumerate(((-1.9,1.6),(2.2,.6),(-2.0,-1.8))): J=trooper(ACU,'#7f8577','#c98f68','#2b2018',1.8,seed=i+3); pjoin(J,lambda t,J=J,x=x,y=y,i=i:(setattr(J['root'],'location',(x,y+v*t,0)),pwalk(J,t,v,i*1.7,arms=False,lean=-.12)))
    return lambda t:aim(s.camera,V((-.35+.08*t,-3.1+v*t*.93,.92))+shake(t,.02,4),V((.05,3+v*t,1.42)),32,.0)
def blackhawk(par=None):
    r=empty('hawk',par); C,G,D=mat('#4b5340'),mat('#6f8790'),mat('#23241f'); loft([ring(*q,10) for q in ((3.9,.35,.35,-.35),(3.2,.85,.75,-.1),(1.8,1.12,1.0,.1),(-2.2,1.12,1.0,.1),(-3.4,.55,.6,.45),(-8.4,.22,.28,.75))],[C,G],lambda p:1 if (p.center.y>2.0 and p.normal.z>.12 and p.center.z>.05) else 0,r); box((1.5,4.4,.75),C,r,(0,-.2,1.35),taper=.75)
    obj('fin',[(0,-7.6,.7),(0,-8.8,.7),(0,-9.7,3.0),(0,-8.8,3.0),(.12,-8.3,1.0)],[(0,1,2,3),(0,4,3)],C,None,r); box((4.2,.9,.08),C,r,(0,-8.6,.8))
    for sx in (1,-1): box((.05,1.7,1.35),D,r,(sx*1.12,-.6,.05)); box((.03,.8,.8),mat('#f1ead8'),r,(sx*1.15,1.0,.1)); box((.04,.62,.2),mat('#b8322c'),r,(sx*1.16,1.0,.1)); box((.04,.2,.62),mat('#b8322c'),r,(sx*1.16,1.0,.1)); tube((sx*.9,1.3,-.6),(sx*1.35,1.3,-1.35),.06,.06,D,r,5); tube((sx*1.25,1.3,-1.4),(sx*1.45,1.3,-1.4),.32,.32,D,r,9)
    tube((0,-8.2,.4),(0,-8.4,-.7),.05,.05,D,r,5); m=empty('rotor',r,(0,0,2.05)); tube((0,0,-.4),(0,0,.1),.16,.16,D,m,6)
    for i in range(4): q=empty('bl',m,(0,0,0),(0,0,i*pi/2)); box((8.0,.42,.05),D,q,(4.1,0,.05))
    ANIM.append((m,lambda t:setattr(m,'rotation_euler',(0,.02,t*23)))); tr=empty('trot',r,(.2,-9.3,2.8)); [box((.04,.2,1.5),D,empty('b',tr,(0,0,0),(i*pi/2,0,0)),(0,0,.75)) for i in range(4)]; ANIM.append((tr,lambda t:setattr(tr,'rotation_euler',(t*41,0,0)))); return r
def s15():
    s=reset({**DUSK,'fogd':210,'sun':(-.6,.45,.30)}); ground(('#a8845f','#9c7a57','#b48f68'),500,30,.12); disc(None,(-60,420,55),(0,-1,0),24,mat('#fff0c4',1.05,1,False),28).visible_shadow=False; h=blackhawk(); ANIM.append((h,lambda t:(setattr(h,'location',V((.6+1.4*t*t*.35,15+.9*t*t,3.6+1.5*t+.45*t*t))+shake(t,.05,4)),setattr(h,'rotation_euler',(-.05-.04*t,.05*math.sin(t*1.5),-.95-.05*t)))))
    [box((2.4,.8,.9),mat('#9c8259'),None,(x,30,.45)) for x in range(-20,21,3)]; house(-19,36,8,7,4,1); house(20,42,9,7,3.6,2)
    J=trooper(ACU,None or '#7f8577','#c98f68','#2b2018',1.8,loc=(.72,3.0,0),gear=False,arms=None); D=dog(loc=(-.30,2.95,0),rot=-.12); pjoin(J,lambda t:(reach(J,'L',(-.30,.16,.02),(-1,-.6,-.5)),reach(J,'R',(.30,.02,-.12),(1,-.5,-.2)),pose(J,head=(.12+.09*t,0,.05)))); dog_anim(D,lambda t:sit(D,neck=.55+.06*t,head=(-.85+.04*t,0,0),ears=-.12+.05*math.sin(t*11),wag=.1*math.sin(t*2)))
    leash(lambda t:wp(J['foreL'],(0,0,-.31)),lambda t:wp(D['ring']),.95,.013); dust(40,((-4,4),(3,14),(.05,2.6)),7,(.012,.05),('#d9b080','#b98c62'),(-1.8,-1.4,.1))
    return lambda t:aim(s.camera,V((-.05,-1.5-.28*t,1.02+.10*t))+shake(t,.015,5),V((.25,8,1.75+.50*t)),30,.0)
def s16():
    s=reset({**CALI,'sun':(.45,-.6,.5),'fogd':620,'sky_hor':'#fdeccb'}); terrain(1600,50,.8,16,('#3f87a6','#4a93b0','#3a7c9c'),(0,840,-7),9); terrain(500,40,.10,22,('#c2ae79','#b6a46f','#a9a565'),(0,-235,-.07),2); box((400,3.2,.06),mat('#e3d2a8'),None,(0,.1,.03)); ridge(900,60,'#8fa3b2',4,1500,160,420,-8); rd=random.Random(3)
    for i in range(18): ico(rd.uniform(.25,.7),mat(rd.choice(('#7f8f52','#94995c','#6d7f4a'))),None,(-9+i*1.7,rd.uniform(3,9),.1),1,.18,(1.2,1,.8),i)
    v=.95; J=trooper(DES,bun=True,gear=False,arms=None,h=1.68); cover8(J['head'],DES,.045,.9); handler(lambda t:(-1.9+v*t,.3,0),-pi/2,v,side=-.02,ahead=.95,neck=.45,sniff=False,person=J,lr=.013,slack=.25,jaw=.2)
    return lambda t:aim(s.camera,V((-.75+v*t*.85,-4.3,1.15)),V((-1.05+v*t*.95,.3,1.12)),35,.0)
def s17():
    s=pendleton({**CALI,'sun':(.45,.55,.45),'fogd':300}); fence(-8.6,8,2.3,2.3,step=.21); box((60,3.4,.06),mat('#9a948a'),None,(0,8,.02)); D=dog(loc=(-.42,.55,0),rot=-.2); dog_anim(D,lambda t:sit(D,neck=.5,head=(-.95,0,.1*math.sin(t*1.5)),yaw=-.10-.14*t,ears=.0,wag=.35*math.sin(t*5)*max(0,1-t)))
    J=civ((.35,5.0,0),-.15); sb=empty('bag',J['body'],(.24,-.12,.42)); loft([ring_z(-.42,.13,.13),ring_z(.42,.13,.13)],mat('#6d7046'),None,sb); sb.rotation_euler=(.25,.3,0); v=.95
    pjoin(J,lambda t:(setattr(J['root'],'location',(.42+.16*t,3.5+v*t,0)),pwalk(J,t,v,0,arms=False),reach(J,'R',(.26,.14,.44),(1,.4,-.8)),reach(J,'L',(-.30,.05-.15*math.sin(4*t),-.12),(-1,-.6,-.2)),pose(J,head=(0,0,1.0*ease((t-.7)/.5)))))
    return lambda t:aim(s.camera,V((.02+.06*t,-1.9+.12*t,1.05)),V((.02,3.4,1.12)),35,.0)
def desk(look=None):
    s=reset(look or dict(sun=(-.45,.35,.8),sunc='#ffe7c2',sunp=2.5,amb_up='#a7a6ae',amb_dn='#75655a',fog='#5a4a40',fogd=0,sky_top='#5a4a40',sky_hor='#5a4a40',sky_bot='#3a302a',ao=.2)); box((4,3,.1),mat('#7a5638'),None,(0,0,-.05)); quads([((0,-1.4+.35*i,.002),(2,0,0),(0,.006,0)) for i in range(9)],mat('#694930')); return s
def dogphoto(par,loc,k=1):
    e=empty('photo',par,loc); e.scale=(k,)*3; box((.36,.44,.006),mat('#fbf6e8'),e); box((.31,.33,.007),mat('#8fb4cf'),e,(0,.03,.001)); z=.007; T_,B,M=mat(TN),mat(BK),mat(MZ)
    def f(ps,m,dz=0): obj('ph',[(x,y+.03,z+dz) for x,y in ps],[tuple(range(len(ps)))],m,None,e)
    f([(-.12,-.165),(.12,-.165),(.09,-.03),(-.09,-.03)],T_); f([(-.085,.02),(.085,.02),(.06,-.08),(0,-.10),(-.06,-.08)],T_,.001); f([(-.085,.02),(-.05,.07),(.05,.07),(.085,.02)],B,.001); f([(-.085,.03),(-.075,.145),(-.03,.065)],B,.0012); f([(.085,.03),(.075,.145),(.03,.065)],B,.0012); f([(-.035,.0),(.035,.0),(.032,-.075),(0,-.092),(-.032,-.075)],M,.002); [disc(e,(s_*.043,.045,z+.0025),(0,0,1),.011,mat('#1a100b'),7) for s_ in (1,-1)]; disc(e,(0,-.012,z+.003),(0,0,1),.013,mat('#000000'),6)
def form(par=None):
    e=empty('form',par); box((1.0,1.36,.008),mat('#f7f0de'),e); I=mat('#4a4650'); text3('REQUEST TO ADOPT',.105,I,e,(0,.55,.006)); text3('MILITARY WORKING DOG: REX',.062,I,e,(0,.44,.006)); box((.86,.008,.002),I,e,(0,.38,.006)); rd=random.Random(2)
    quads([((-.42+L/2,y,.006),(L/2,0,0),(0,.009,0)) for y,L in [(.30-.075*i,rd.uniform(.30,.42)) for i in range(5)]]+[((0-.43+w/2,y,.006),(w/2,0,0),(0,.009,0)) for y,w in [(-.24-.075*i,rd.uniform(.6,.86)) for i in range(4)]],mat('#a59f96'),e); dogphoto(e,(.24,.10,.006),.85); box((.42,.006,.002),I,e,(-.2,-.60,.006)); return e
def s17b():
    s=desk(); e=form(); f,fs=hand(None,(0,0,0),(0,0,-.35),SKN,'#8c3b44',2.0); box((.5,.34,.05),mat('#3f5a70'),None,(-1.0,.55,.025),(0,0,.3)); tube((.95,.55,0),(.95,.55,.24),.11,.12,mat('#e8e0d0'),None,10); disc(None,(.95,.55,.235),(0,0,1),.10,mat('#4a2f20'),10)
    k=lambda t:out(t/1.5)
    def fn(t): e.location=(.25-.25*k(t),-1.35+1.30*k(t),.006); e.rotation_euler=(0,0,.28-.22*k(t)); q=ease((t-1.55)/.5); f.location=V((.52-.22*k(t),-1.70+1.2*k(t)-1.7*q,.075+.12*q)); grip(fs,.10)
    ANIM.append((e,fn)); ANIM.append((f,lambda t:None)); return lambda t:aim(s.camera,V((.15-.05*t,-1.75,2.35)),V((0,-.02,0)),36,-.03)
def s18():
    h=HIT2-T['s18'][0]; s=desk(); e=form(); e.location=(0,-.05,.006); e.rotation_euler=(0,0,.06); st=empty('stamp'); box((.62,.24,.10),mat('#3c2a20'),st,(0,0,.06)); tube((0,0,.1),(0,0,.42),.07,.055,mat('#6b4327'),st,8); ico(.10,mat('#6b4327'),st,(0,0,.46),2); f,fs=hand(st,(.02,-.06,.46),(.25,0,.15),SKN,'#8b9a86',2.0); grip(fs,.55)
    ink=empty('ink',e,(-.12,-.12,.008),(0,0,.22)); R_=mat('#c02a24'); [box(q,R_,ink,l) for q,l in (((.74,.02,.003),(0,.115,0)),((.74,.02,.003),(0,-.115,0)),((.02,.25,.003),(.36,0,0)),((.02,.25,.003),(-.36,0,0)))]; text3('DENIED',.215,R_,ink,(0,-.004,.002)); every=[o for o in ink.children]
    def fn(t):
        a=ease((t-h+.42)/.26); d=ease((t-h+.12)/.12); u=ease((t-h-.10)/.38); z=2.0-1.0*a-1.0*d+1.3*u; st.location=(-.12+.9*u,-.17-.2*u,.012+max(0,z)); st.rotation_euler=(0,0,.28)
        for o in every: o.hide_render=t<h
    ANIM.append((st,fn)); return lambda t:aim(s.camera,V((.05,-1.45+.05*t,2.05-.10*t))+shake(t,.05*math.exp(-(t-h)*5) if t>h else 0,14),V((-.02,-.08,.05)),36,-.03+.015*t)
def s18b():
    s=pendleton({**CALI,'fogd':260}); box((9,200,.06),mat('#8f8a82'),None,(1.5,40,.02)); [quads([((1.5,i*5,.056),(.07,0,0),(0,1.2,0))],mat('#efe6c8')) for i in range(-2,14)]; car((.1,1.6,.05),0,'#a8483c'); car((.1,8.6,.05),0,'#5f7f96'); g=empty('booth',None,(5.6,9,0)); box((2,2.4,2.5),mat('#e6dcc2'),g,(0,0,1.25)); box((2.6,3,.2),mat('#a65b42'),g,(0,0,2.6)); quads([((0,-1.23,1.6),(.7,0,0),(0,0,.45))],mat('#47545a'),g)
    v=1.0; J=trooper(DES,COY,'#c98f68','#2b2018',1.8,gear=False,arms=None); cover8(J['head'],DES,.045,.9); handler(lambda t:(-1.75,-1.7+v*t,0),0,v,side=-.05,ahead=1.35,neck=.35,person=J,col='#3a3a3e',dogkw=dict(collar='#3a3a3e'),lr=.011)
    return lambda t:aim(s.camera,V((-4.9,-2.9+.5*t,1.05)),V((-1.45,-.45+.8*t,1.05)),34,.0)
def s19():
    s=reset(dict(sun=(-.6,-.75,.5),sunc='#ffdca8',sunp=2.7,amb_up='#8088a4',amb_dn='#5c5258',fog='#4a4450',fogd=0,sky_top='#4a4450',sky_hor='#4a4450',sky_bot='#4a4450',ao=.25)); W=mat('#b9b09a'); box((6,.2,5),W,None,(0,.1,1.5)); quads([((0,-.004,z),(3,0,0),(0,0,.006)) for z in (.2,.9,1.6,2.3,3.0)],mat('#a59c86')); box((4,.05,.16),mat('#6b4a30'),None,(0,-.03,2.05))
    H=mat('#c9c2b2')
    for x in (-.62,-.31,0,.31,.62): tube((x,-.05,2.07),(x,-.14,2.03),.014,.014,H,None,5); tube((x,-.14,2.03),(x,-.15,2.09),.014,.01,H,None,5)
    M=mat('#e08a32'); n=44; P=[V((.0+.085*math.sin(2*pi*i/n*3)*(1+.35*math.sin(i)*.3)+.015*(i%3),-.135-.012*(i%4),1.55+.5*math.cos(2*pi*i/n*3))) for i in range(n+1)]; [tube(P[i],P[i+1],.013,.013,M,None,5) for i in range(n)]
    e=empty('end',None,(.07,-.15,1.98)); tube((0,0,.02),(0,0,-.62),.013,.013,M,e,5); tube((0,0,-.62),(0,0,-.72),.022,.018,H,e,6); [tube((.032*math.cos(q),0,-.76+.04*math.sin(q)),(.032*math.cos(q+.7),0,-.76+.04*math.sin(q+.7)),.008,.008,H,e,5) for q in [i*.7 for i in range(9)]]; ANIM.append((e,lambda t:setattr(e,'rotation_euler',(0,.05*math.sin(t*2.2),0))))
    B=mat('#30303a')   # window bars that throw the moving light
    for x in (-3.1,1.0): box((2.0,.06,6),B,None,(x-.4,-2.6,3.0))
    for z,h_ in ((.5,2.2),(4.9,2.0)): box((8,.06,h_),B,None,(-.4,-2.6,z))
    so=bpy.data.objects['sun']; ANIM.append((so,lambda t:setattr(so,'rotation_quaternion',V((-1.3+2.6*((t*1.35+.15)%1),-.95,.62+.25*math.sin(pi*((t*1.35+.15)%1)))).to_track_quat('Z','Y'))))
    return lambda t:aim(s.camera,V((-.12+.05*t,-2.15+.10*t,1.72)),V((.0,0,1.78)),36,.0)
def s20():
    s=reset(dict(sun=(.55,-.45,.55),sunc='#ffdca8',sunp=2.5,amb_up='#97a0ba',amb_dn='#7b6c66',fog='#b9b09a',fogd=60,sky_top='#b8c8d4',sky_hor='#d8d4c4',sky_bot='#b9b09a',ao=.3)); box((8,8,.1),mat('#a49c90'),None,(0,1,-.05)); box((8,.2,3),mat('#c9c0aa'),None,(0,2.4,1.5)); box((8,.21,.9),mat('#8fa09a'),None,(0,2.39,.45)); box((.2,8,3),mat('#c0b7a2'),None,(-2.0,0,1.5)); box((1.7,1.0,.1),mat('#5f7080'),None,(.1,.9,.05)); tube((-1.2,1.6,0),(-1.2,1.6,.12),.17,.2,mat('#c9c9c4'),None,10)
    D=dog(loc=(.62,1.0,.10),rot=pi/2+.42,old=True); 
    def df(t): b=.006*math.sin(t*2.1); a=ease((t-.5)/.6)*(1-ease((t-2.0)/.9)); lie(D,hz=.17+b,neck=.0+.42*a,head=(-.12-.32*a,0,.12),yaw=-.42*a,jaw=.0); D['earL'].rotation_euler=(-.75,-.75,0)
    dog_anim(D,df); fence(-3.1,3,-.55,2.4,col='#7d8486',r=.0035,step=.27)
    return lambda t:aim(s.camera,V((-.62+.05*t,-1.9+.24*t,.92-.05*t)),V((.12,.9,.40)),37,.0)
def s21():
    s=desk(dict(sun=(-.5,-.45,.65),sunc='#ffe7c2',sunp=2.7,amb_up='#a9b0c8',amb_dn='#80706a',fog='#6d7f98',fogd=0,sky_top='#54688a',sky_hor='#8b97a8',sky_bot='#54688a',ao=.3)); rd=random.Random(9); P=[mat(c) for c in ('#fbf5e6','#f2ead6','#e9e0ca')]; I=mat('#4b5470'); D_=3.95
    def sheet(par=None,seed=0):
        r=random.Random(seed); e=empty('sh',par); box((.62,.84,.006),P[seed%3],e); Q=[]
        for k in range(9): x=-.25; y=.33-.075*k; L=r.uniform(.2,.34); Q.append(((x+L/2,y,.005),(L/2,0,0),(0,.0035,0)))
        quads(Q,mat('#b5ae9f'),e); vs=[];fs=[]
        for k in range(9):   # signatures: little zigzags
            x=.03; y=.345-.075*k
            for j in range(r.randint(5,9)): x2=x+r.uniform(.018,.034); a,b=y+r.uniform(-.016,.016),y+r.uniform(-.016,.016); q=len(vs); vs+=[(x,a-.003,.005),(x2,b-.003,.005),(x2,b+.003,.005),(x,a+.003,.005)]; fs.append((q,q+1,q+2,q+3)); x=x2
        obj('sig',vs,fs,I,None,e); return e
    N=54; H=1.25
    for i in range(N):
        e=sheet(None,i) if i%3==0 or i>N-9 else empty('sh'); 
        if not e.children: box((.62,.84,.02),P[i%3],e)
        t1=.05+3.1*(i/N)**.75; q=V((rd.uniform(-1.8,1.8),rd.uniform(-1.6,.5),rd.uniform(2.0,3.2))); z=.012+H*i/N; j=(rd.uniform(-.05,.05),rd.uniform(-.05,.05),rd.uniform(-.16,.16)); w=rd.uniform(-2,2)
        def fn(t,e=e,t1=t1,q=q,z=z,j=j,w=w): k=(t-t1)/.55; kk=out(k); e.location=q.lerp(V((j[0],j[1],z)),kk); e.rotation_euler=(w*(1-kk),w*.7*(1-kk),j[2]+w*(1-kk)); e.scale=(1,)*3 if k>0 else (.0001,)*3
        ANIM.append((e,fn))
    for z in range(0): pass
    return lambda t:aim(s.camera,V((.75-.25*t,-2.7+.1*t,1.35+.42*t)),V((0,0,.55+.18*t)),33,.0)
def s22():
    h=CLICK-T['s22'][0]; s=reset(dict(sun=(-.5,-.55,.65),sunc='#ffe2b0',sunp=2.9,amb_up='#8f98b4',amb_dn='#6f5a50',fog='#caa77a',fogd=0,sky_top='#e2c79c',sky_hor='#d9b98a',sky_bot='#a9865c',ao=.1)); k=5; B,T_=mat(BK),mat(TN)
    # neck and collar, large; ring; snap hook
    nk=empty('nk',None,(0,1.2,-.2),(0,0,0)); rd=random.Random(2); loft([[(x*q,y*q,z+rd.uniform(-.07,.07)) for x,y,z in ring_z(zz,w,w*.92,22) for q in [rd.uniform(.965,1.01) if abs(zz)>.3 else .97]] for zz,w in [(-1.9+.31*i,1.10-.02*i) for i in range(13)]],[B,T_,mat('#a87a42'),mat(LT)],lambda p:(0 if p.center.x>.45+.12*rd.random() else rd.choice((1,1,1,2))),nk); loft([ring_z(-.24,1.03,.955,18),ring_z(.24,.985,.915,18)],mat('#d8842c'),None,nk); [disc(nk,(1.02*math.sin(a),-.99*math.cos(a)+.03,0),(math.sin(a),-math.cos(a),0),.05,mat('#e9e2cf'),8) for a in (-.75,-.5,.5,.75)]
    S_,S2=mat('#d8d6d0'),mat('#a8a6a4'); rg=empty('dring',None,(0,.12,-.26)); 
    for i in range(14): a=2*pi*i/14; b=2*pi*(i+1)/14; tube((.26*math.sin(a),0,-.24+.26*math.cos(a)),(.26*math.sin(b),0,-.24+.26*math.cos(b)),.04,.04,S_,rg,7)
    box((.26,.10,.13),mat('#c0742a'),None,(0,.17,-.24)); hk=empty('hook'); Q=[2*pi*i/14 for i in range(12)]
    for i in range(10): a,b=Q[i]+.9,Q[i+1]+.9; tube((.19*math.sin(a),0,.19*math.cos(a)),(.19*math.sin(b),0,.19*math.cos(b)),.045,.045,S2,hk,7)
    gt=empty('gate',hk,(.15,0,.12)); tube((0,0,0),(-.19,0,.10),.036,.036,S_,gt,6); tube((0,0,-.19),(0,0,-.48),.075,.065,S2,hk,8); ico(.05,S_,hk,(.0,-.07,-.34),1); tube((0,0,-.46),(0,0,-.52),.11,.11,S2,hk,8); le=box((.16,.06,2.4),mat('#e08a32'),hk,(0,0,-1.70)); f,fs=hand(hk,(.36,-.12,-.62),(.25,-.35,.62),SKN,'#8c3b44',4.2); grip(fs,.55)
    rgz=V((0,.12,-.68))
    def fn(t): k=ease((t-.2)/(h-.35)); j=ease((t-h+.10)/.10); hk.location=V((.95,-.75,-1.55)).lerp(V((.03,.10,-.80)),k)+V((0,0,.055))*j+V((0,0,-.02))*math.exp(-max(0,t-h)*9)*math.sin(max(0,t-h)*40); hk.rotation_euler=(0,.35*(1-k),0); gt.rotation_euler=(0,(1.0 if t<h-.05 else 1.0*max(0,1-(t-h+.05)/.05)),0); rg.rotation_euler=(.12*math.exp(-max(0,t-h)*5)*math.sin(max(0,t-h)*30) if t>h else 0,0,0)
    ANIM.append((hk,fn)); ANIM.append((gt,lambda t:None)); ANIM.append((rg,lambda t:None)); dust(26,((-1.6,1.6),(-1.2,.4),(-1.6,1.4)),4,(.006,.016),('#fff0cc','#ffe2ae'),(.05,.02,.05)); return lambda t:aim(s.camera,V((-.35+.09*t,-3.6+.30*t,-.10)),V((.05,.1,-.42)),40,.03)
def s23():
    s=pendleton({**CALI,'sun':(.5,-.5,.42),'sunc':'#ffe0b0','fogd':300}); kennels(8,1); D=dog(loc=(-.62,.05,0),rot=-pi/2+.25,old=True); J=civ((.55,.12,0),pi/2+.15)
    def pf(t): pose(J,body=(-.42,0,0),head=(-.05,0,.12),legL=1.35,shinL=-1.45,legR=.05,shinR=-1.62); J['root'].location=(.62,.10,-.40); reach(J,'L',(-.20,.44,.22),(-1,-.2,-.5)); reach(J,'R',(.20,.50,.12),(1,-.2,-.6))
    pjoin(J,pf); dog_anim(D,lambda t:(dpose(D,neck=.95,head=(-.75,.25,.0),yaw=-.12,wag=.75*math.sin(t*15),tail=(-.55,.1,.15,.2),jaw=.25,roll=.03*math.sin(t*15),ears=-.45),setattr(D['root'],'location',(-.62+.10*ease(t/.5),.05,0)))); leash(lambda t:wp(J['foreR'],(0,0,-.31)),lambda t:wp(D['ring']),.95,.012,floor=0)
    return lambda t:aim(s.camera,V((-.30+.12*t,-3.35+.18*t,1.0)),V((-.12,.1,.84)),36,.01)
def home(look):
    s=reset(look); terrain(300,40,.35,14,('#eef3fb','#e3ebf7','#f7fafe'),(0,0,-.3),3); W,R_,T_=mat('#c9d3cf'),mat('#f4f8fd'),mat('#8a5f49'); h=empty('home',None,(-3.0,13,0),(0,0,.12)); box((9,6,3.4),W,h,(0,0,1.6)); loft([[(-5,-3.6,3.3),(5,-3.6,3.3),(5,3.6,3.3),(-5,3.6,3.3)],[(-5,-.05,5.9),(5,-.05,5.9),(5,.05,5.9),(-5,.05,5.9)]],R_,None,h); box((.8,.8,2),T_,h,(2.6,.8,5.6)); quads([((x,-3.03,1.9),(.62,0,0),(0,0,.62)) for x in (-3,2.8)],mat('#ffc766',1.05),h); quads([((0,-3.04,1.2),(.55,0,0),(0,0,1.15))],T_,h); quads([((x,-3.05,1.9),(.03,0,0),(0,0,.62)) for x in (-3,2.8)]+[((x,-3.05,1.9),(.62,0,0),(0,0,.03)) for x in (-3,2.8)],mat('#f4f8fd'),h); box((2.2,1.5,.35),mat('#dfe7f0'),h,(0,-3.7,.15))
    for i,(x,y,q) in enumerate(((-11,17,8),(6.5,16,9),(10,20,10),(-15,25,10),(3.5,24,11),(15,28,11))): tree((x,y,-.2),q,i,('#4f6f62','#6d8a80','#e9f1f8'),None,True)
    [box((.08,.05,.95),mat('#f4f8fd'),None,(-12+i*.42,8.6,.4)) for i in range(16)]; [box((.08,.05,.95),mat('#f4f8fd'),None,(4.6+i*.42,8.6,.4)) for i in range(18)]; return s
SNOW=dict(sun=(-.5,-.5,.42),sunc='#ffe9cf',sunp=1.9,amb_up='#a9bfe6',amb_dn='#93a3c6',fog='#d5e0f0',fogd=90,sky_top='#8ea9d4',sky_hor='#f3e6e0',sky_bot='#d5e0f0',ao=.35)
def bound(D,t,v=3.4,ph=0,**k):
    """gallop: gathers, springs, lands"""
    f=v/1.75; a=2*pi*(t*f+ph); c,s=math.cos(a),math.sin(a); up=max(0,s)*.20; F={}
    for nm,d in (('LF',.0),('RF',.10),('LH',.0),('RH',-.10)):
        if nm[1]=='F': q=a+.55-d*2; F[nm]=(.52+.34*math.cos(q),max(0,.05+up+.20*math.sin(q)),-1.0*max(0,math.sin(q)))
        else: q=a+pi+.2-d*2; F[nm]=(-.05-.10+.36*math.cos(q),max(0,.05+up+.14*math.sin(q)),.6*max(0,math.sin(q)))
    dpose(D,**{**dict(hz=.50+up,pitch=.20*math.sin(a+.9),feet=F,neck=.55-.15*s,head=(-.62,0,0),tail=(-.35-.3*s,.1,.1,.1),wag=.2*s,jaw=.5,ears=-.45),**k})
def snowfall(n,bx,seed=1): dust(n,bx,seed,(.010,.028),('#ffffff','#f1f6ff'),(-.25,.05,0),1.1)
def s24():
    s=home(SNOW); D=dog(old=True); v=3.1; path=lambda t:V((-1.4+.62*t,6.6-2.0*t*.95,0)); d=path(1)-path(0); yaw=math.atan2(-d.x,d.y); vv=d.length
    dog_anim(D,lambda t:(setattr(D['root'],'location',path(t)),setattr(D['root'],'rotation_euler',(0,0,yaw)),bound(D,t,2.9)))
    for i,(x,y,k,rt) in enumerate(((1.55,5.6,.72,2.3),(-1.7,7.2,.60,-2.2))):
        C=dog(k=k,collar=('#4f7fae','#a8485a')[i],loc=(x,y,0),rot=rt); dog_anim(C,lambda t,C=C,i=i,y=y:(dpose(C,hz=.40+.10*abs(math.sin(t*5+i)),pitch=-.18+.1*math.sin(t*5+i),neck=.9,head=(-.55,0,.2*math.sin(t*3)),wag=.7*math.sin(t*14),tail=(.3,.2,.1,.1),jaw=.35,feet=dict(LF=(.6,0,0),RF=(.56,0,0),LH=(-.05,0,0),RH=(-.05,0,0)))))
    f=2.9/1.75
    for i in range(46):
        rd=random.Random(i); o=ico(rd.uniform(.02,.055),mat('#ffffff'),None,sub=1); t0=(i//8)/f+.02; p=path(t0); q=V((rd.uniform(-1,1),rd.uniform(-1,1),rd.uniform(1.2,2.8))); ANIM.append((o,lambda t,o=o,t0=t0,p=p,q=q:(setattr(o,'location',p+V((d.x/vv*.3,d.y/vv*.3,0))+q*max(0,t-t0)+V((0,0,-4.9))*max(0,t-t0)**2),setattr(o,'scale',(1,)*3 if 0<t-t0<.65 else (.0001,)*3))))
    snowfall(120,((-3.5,3.5),(-1,10),(0,4.5))); return lambda t:aim(s.camera,V((.55,-1.75-.10*t,.72)),V((.05+.08*t,5,.72)),38,.0)
GOLDEN=dict(sun=(-.18,.85,.24),sunc='#ffb87a',sunp=2.7,amb_up='#a08fc0',amb_dn='#8f6468',fog='#f6b888',fogd=170,sky_top='#5b62a4',sky_hor='#ffcf98',sky_bot='#f6b888',ao=.35)
def hill(look=GOLDEN):
    s=reset(look); rd=random.Random(4); tf=[]
    for i in range(90):
        x,y=rd.uniform(-7,7),rd.uniform(1.8,24)
        if abs(x)<.75 and y<6: continue
        for j in range(3): a=rd.uniform(0,6); q=rd.uniform(.02,.05); hh=rd.uniform(.14,.34); bx,by=x+rd.uniform(-.1,.1),y+rd.uniform(-.1,.1); tf+=[(bx-q*math.cos(a)*.5,by-q*math.sin(a)*.5,-.12),(bx+q*math.cos(a)*.5,by+q*math.sin(a)*.5,-.12),(bx+rd.uniform(-.12,.12),by,hh-.08)]
    obj('tufts',tf,[(i,i+1,i+2) for i in range(0,len(tf),3)],mat('#c2a467')).visible_shadow=False; terrain(400,46,.5,16,('#8f7f5a','#9c8a60','#857552'),(0,0,-.42),4); ridge(150,18,'#8a6f86',3,700,90,0,-5); ridge(260,34,'#9c7c93',6,1000,120,0,-5); q=V((-.04,1,.105)); disc(None,q*620,-q,46,mat('#ffd39c',1,1,False),32).visible_shadow=False; disc(None,q*610,-q,34,mat('#fff0c8',1.05,1,False),32).visible_shadow=False; return s
def s25():
    s=hill(); J=civ((.45,2.95,-.55),.05); D=dog(loc=(-.45,2.65,0),rot=-.08,old=True)
    def pf(t): pose(J,body=(-.12,0,0),head=(.02,.0,.22+.05*math.sin(t)),legL=1.55,legR=1.5,shinL=-1.75,shinR=-1.7); J['body'].location=(0,0,.95); reach(J,'L',(-.52,.10,.18),(-.6,-.6,-.6)); reach(J,'R',(.2,.4,.02),(1,0,-.6))
    pjoin(J,pf); dog_anim(D,lambda t:sit(D,neck=.45,head=(-1.0,0,0),yaw=-.18,wag=.25*math.sin(t*4))); leash(lambda t:wp(J['foreR'],(0,0,-.3)),lambda t:wp(D['ring']),1.5,.012,floor=.02,wig=.3)
    tube((-.05,2.96,.13),(1.35,2.90,.13),.17,.15,mat('#6d4c38'),None,8); [disc(None,(-.055,2.965,.13),(-1,0,0),.12,mat('#b98a62'),8)]
    return lambda t:aim(s.camera,V((-.05,-1.0-.15*t,.95)),V((.02,5,1.12)),34,.0)
def s26():
    s=hill(); D=dog(loc=(-.30,4.7,0),rot=.35); g0=.4; L=megahand(-1,-.5,.06,SKN,'#8c3b44',.40,.80); k=lambda t:ease((t-g0)/3.0)
    dog_anim(D,lambda t:dpose(D,neck=.75,yaw=.10+1.0*ease((t-2.2)/.7),head=(-.65,.12*ease((t-2.4)/.6),.25*ease((t-2.3)/.7)),wag=.45*math.sin(t*7)*ease((t-2.6)/.5),jaw=.25*ease((t-2.9)/.4),ears=.06*math.sin(t*5)))
    leash(lambda t:(.42,.05,.12),L,.62,.0085,n=14); leash(L,lambda t:wp(D['ring']),lambda t:4.25,.0105,n=40); dust(34,((-1.4,1.4),(.8,6),(.1,1.8)),3,(.005,.014),('#ffe6b0','#ffd694'),(.06,.02,.05))
    return lambda t:aim(s.camera,V((-.02+.40*k(t),-.15+2.05*k(t),.74-.02*k(t))),V((.0-.17*k(t),2.0+2.6*k(t),.50+.34*k(t))),31,.0)
COUNT_SHOTS=()
LABELS=[(0,3.0,['TRUE STORY'],285),(7.1,9.7,['CPL. MEGAN LEAVEY','U.S. MARINE CORPS'],1465),(19.3,23.6,['SEPTEMBER 4, 2006','OUTSIDE RAMADI, IRAQ'],285),(42.45,44.75,['CAMP PENDLETON','CALIFORNIA'],285),(61.6,63.9,['APRIL 6, 2012'],285),(71.3,74.8,['CPL. MEGAN LEAVEY','AND SGT. REX'],1465)]
SOURCE=(70.6,'SOURCE: NATIONAL PURPLE HEART HONOR MISSION')
HITS=[(HIT1,3),(HIT2,2)]
FLASHES=[(HIT1,.12)]
INSERTS=[(15.0,16.9,'number',dict(to=100,label='MISSIONS AND COUNTING')),(58.6,61.4,'number',dict(to=20000,label='SIGNATURES AND MORE'))]
def _lean(f):   # same picture, less render time
    def g(): c=f(); lean(); return c
    return g
for _n in T: globals()[_n]=_lean(globals()[_n])
