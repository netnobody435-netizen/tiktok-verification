"""Capers: the weight. A helicopter that will not lift, three times. New models (h34, marine, jungle) are at the end of engine/lp.py."""
import random
from lp import *
SLUG='capers'; FPS=30; END=73.0; PCT=67
VOICE='am_michael'; SPEED=1.08
SAY={'April 3rd, 1967':'April third, nineteen sixty-seven','Phu Loc':'Foo Loke','June 18th, 2026':'June eighteenth, twenty twenty-six','1967':'nineteen sixty-seven'}
L=[
("s01","This helicopter is too heavy to fly.",0.3),
("s02","So a badly wounded Marine tries to get off.",0.5),
("s03","April 3rd, 1967. Near Phu Loc, Vietnam.",0.3),
("s04","Second Lieutenant James Capers is twenty-nine.",0.25),
("s05","A sharecropper's son from South Carolina.",0.3),
("s06","He leads a nine-man recon team, hunting for an enemy base camp.",0.35),
("s07","It's day four.",0.3),
("s08","Then their dog, King, senses something.",0.6),
("s09","Mines.",1.2),
("s10","Every man on the team is hit.",0.35),
("s11","Capers has shrapnel wounds, bullet wounds, and a broken leg.",0.3),
("s12","He's given morphine. He keeps leading.",0.3),
("s13","He calls in fire, close to his own position.",0.6),
("s14","But how do nine wounded men get out?",0.35),
("s15","They walk. His rifle becomes his crutch.",0.4),
("s16","He puts his men aboard first. King, too.",0.4),
("s17","The helicopter lifts. And drops.",0.45),
("s18","He tries to get off, to save the weight. The crew chief pulls him back.",0.3),
("s19","It lifts again. And drops again.",0.4),
("s20","Again, he goes for the door. Again, they stop him.",0.4),
("s21","Third try.",2.0),
("s22","Every man on that team lived.",0.5),
("s23","The Medal of Honor took fifty-nine years.",0.35),
("s24","He was eighty-eight when it came. And he was there.",0.5),
("s25","That day in 1967, the helicopter was too heavy.",0.25),
("s26","And still, nobody would leave him.",1.2),
]
T={'s01':(0,2.3),'s02':(2.3,5.2),'s03':(5.2,9.4),'s04':(9.4,12.35),'s05':(12.35,14.75),'s06':(14.75,17.05),'s07':(17.05,20.25),'s08':(20.25,22.9),'s09':(22.9,24.75),'s10':(24.75,26.55),'s11':(26.55,30.4),
   's12':(30.4,32.8),'s13':(32.8,36.0),'s14':(36.0,38.25),'s15':(38.25,41.1),'s16':(41.1,43.9),'s17':(43.9,46.25),'s18':(46.25,48.3),'s18b':(48.3,50.35),'s19':(50.35,52.65),'s20':(52.65,55.75),'s21':(55.75,58.65),
   's22':(58.65,60.55),'s23':(60.55,63.0),'s24':(63.0,65.85),'s25':(65.85,69.85),'s26':(69.85,73.0)}
HIT1=23.45; HIT2=45.72; HIT3=52.05
CAP='#7d5038'; SK=('#dca57e','#c98f68','#e0ae88','#b87f5a'); HR=('#3b2a1c','#6b4426','#1f1712','#8a6238')
MORN=dict(sun=(-.55,-.35,.62),sunc='#ffe9b8',sunp=2.9,amb_up='#a3c0c6',amb_dn='#55704a',fog='#cfe0c4',fogd=130,sky_top='#5fa0cf',sky_hor='#f3ecc8',sky_bot='#cfe0c4',ao=.45)
SMOKE=dict(sun=(-.6,-.4,.55),sunc='#ffd9a0',sunp=2.5,amb_up='#a6a9ae',amb_dn='#6c6354',fog='#c6b99c',fogd=42,sky_top='#8c9aa4',sky_hor='#dccba4',sky_bot='#c6b99c',ao=.4)
RAIN=dict(sun=(.55,-.6,.45),sunc='#ffd2a4',sunp=2.5,amb_up='#b0bfd8',amb_dn='#6b7876',fog='#a3b1c1',fogd=95,sky_top='#5a6d8a',sky_hor='#d8b9a4',sky_bot='#a3b1c1',ao=.45)
def sun_disc(r,dist,el,az=0,col='#fff0c8'):
    q=V((math.sin(az)*math.cos(el),math.cos(az)*math.cos(el),math.sin(el)))*dist; n=-q; disc(None,q*1.01,n,r*1.35,mat('#ffd39c',1,1,False),32); disc(None,q,n,r,mat(col,1.05,1,False),32)
def ground(size=260,cols=('#5f7f3e','#6b8b45','#567439','#75904c'),n=40,amp=.25,seed=2,scale=14): return terrain(size,n,amp,scale,cols,(0,0,-amp*.5),seed)
def wall(y,x0,x1,n,seed,h=(8,14),gap=None,rows=2,z=0,dy=5):
    rd=random.Random(seed); S=[]
    for r in range(rows):
        for i in range(n):
            x=x0+(x1-x0)*(i+rd.uniform(.1,.9))/n; q=rd.uniform(*h)
            if gap and gap[0]<x<gap[1]: continue
            S.append((x,y+r*dy+rd.uniform(-1.5,1.5),z,q*(1+.12*r)))
    return S
def hills(seed=3): ridge(520,120,'#7f9aa0',seed,1500,150,z=-10); ridge(330,62,'#6b8a7c',seed+3,1100,110,z=-8)
def capers(hat=None,**k): return marine(CAP,'#1b1411',hat,**k)   # the hat is gone after the mines
def lz(look=RAIN,grass=5200,seed=4,trees=True,near=0):
    """the pickup point: wet grass, tree line, hills behind"""
    s=reset(look); ground(300,('#5c7446','#678050','#536a40','#708855'))
    if trees: jungle(wall(30,-34,34,15,seed,(9,15),rows=2,dy=7),seed,('#3d6242','#476d48','#33563b','#567a50'),under=1); jungle(wall(26,-60,-24,5,seed+1)+wall(26,24,60,5,seed+2),seed+3,('#3d6242','#476d48','#33563b'),under=0)
    hills(); return s
def crew(H,n=5,seed=1,x=-.42,face=-pi/2,skins=SK):
    """men sitting inside, seen through the door"""
    o=[]
    for i in range(n):
        J=marine(SK[(i+seed)%4],HR[i%4],hat=('#59643e',None,'#59643e')[i%3],pack=False,rifle=False,bandage=(('head',),('armR',),('legL',),('armL','legR'))[i%4],parent=H,loc=(x,.55-.62*i,0),rot=face,h=1.55); seat(J,.93); reach(J,'R',(.20,.28,.10)); reach(J,'L',(-.18,.30,.08)); o.append(J)
    return o
def heave(t,t0,up,amp,hold=.25,fall=.22):
    """height of a loaded aircraft that lifts from t0-up-hold and drops onto its wheels at t0"""
    a=t0-fall-hold-up
    if t<a: return .012*math.sin(t*40)*ease((t-a+.8)/.8)
    if t<t0-fall: return amp*ease((t-a)/up)+.03*math.sin(t*17)
    if t<t0: return amp*(1-((t-t0+fall)/fall)**2)
    return -.10*math.exp(-(t-t0)*6)*math.cos((t-t0)*20)
def splash(loc,t0,n=26,seed=1,sp=3.2,col='#b7c4cf'):
    rd=random.Random(seed)
    for i in range(n):
        o=ico(rd.uniform(.02,.06),mat(col),None,sub=1); a=rd.uniform(0,6.28); d=V((math.cos(a)*rd.uniform(.5,1),math.sin(a)*rd.uniform(.5,1),rd.uniform(.5,1.1)))*sp*rd.uniform(.5,1.1)
        ANIM.append((o,lambda t,o=o,d=d:(setattr(o,'location',V(loc)+d*max(0,t-t0)-V((0,0,7*max(0,t-t0)**2))),setattr(o,'scale',(1,)*3 if 0<t-t0<.75 else (.0001,)*3))))
# ---- shots
def s01():
    s=lz(); H=h34(); z=lambda t:.25+.60*ease(t/1.0)+.10*math.sin(t*5)-.80*ease((t-1.75)/.35); crew(H,4)
    J=capers(pack=False,rifle=False,bandage=('armL','legR'),parent=H,loc=(.62,-.62,0),rot=-pi/2,h=1.6); kneel(J,.93,-.45); reach(J,'R',(.55,.24,.50),(1,-.2,-.5)); reach(J,'L',(-.50,.24,.50),(-1,-.2,-.5)); ANIM.append((J['head'],lambda t:setattr(J['head'],'rotation_euler',(.30,0,.35*math.sin(t*1.8)))))
    ANIM.append((H,lambda t:(setattr(H,'location',(0,0,z(t))),setattr(H,'rotation_euler',(.05*math.sin(t*3.1+1),.04*math.sin(t*4.2),-pi/2-.10+.03*math.sin(t*2.3))))))
    tallgrass(4200,-13,13,-12,13,.8,2,('#6d8852','#7b9660','#5d7848','#93a874'),skip=lambda x,y:(x-3)**2+(y+10)**2<7,wash=lambda t:(0,0,1.5)); rain((1,-3.6,3.5),(13,5,9),420); splash((2.6,-1.85,.1),.12,20,1); splash((2.6,-1.85,.1),2.05,30,2); lightning(.55)
    return lambda t:aim(s.camera,V((3.9-.30*t,-10.2+.35*t,1.15))+shake(t,.10,8),V((.25,0,2.5+.1*t)),29,-.03+.015*t)
def lightning(t0,d=.10):
    """far lightning: the sky and the fill light jump for three frames"""
    w=bpy.data.worlds['sky'].node_tree.nodes; bg=[n for n in w if n.type=='BACKGROUND'][0].inputs[1]; ANIM.append((bg,lambda t:setattr(bg,'default_value',1.0+(.55*(1-(t-t0)/d) if 0<=t-t0<d else 0))))
def cabin(look,H=None,tilt=lambda t:0):
    """a roomier H-34 cabin for the inside shots. Camera by the left wall at -X, the open door at +X"""
    s=reset(look); G,I,D,F=mat('#4c573a'),mat('#5b664a'),mat('#363e2a'),mat('#474d3c'); e=empty('cabin')
    box((3.0,6,.1),F,e,(-.5,0,-.05)); box((3.0,6,.1),I,e,(-.5,0,2.02))
    for y,l in ((-2.05,2.3),(2.05,2.3)): box((.10,l,2.02),I,e,(1.0,y,1.0))
    box((.12,1.8,.26),G,e,(1.0,0,1.90)); box((.14,1.8,.05),D,e,(1.0,0,.0))
    for y in (-.92,.92): box((.16,.07,1.8),D,e,(.98,y,.9))
    for y in (-2.6,-1.7,1.7,2.6): box((.10,.06,2),G,e,(.92,y,1))
    for x in (.4,-.4): box((.06,6,.05),G,e,(x,0,1.97))
    for y in (-1.4,1.4): box((.7,.05,.05),D,e,(.6,y,.45)); box((.6,.9,.04),mat('#8f5a42'),e,(.62,1.9*(1 if y>0 else -1),.46))
    box((3,.1,2),I,e,(-.5,2.95,1)); box((3,.1,2),I,e,(-.5,-2.95,1)); return s,e
def outside(z=lambda t:0,roll=lambda t:0):
    """what the door shows: tree line and hills that sink and tilt as the aircraft moves"""
    w=empty('world'); B=wall(0,-40,40,16,7,(8,13),rows=2,dy=6); j=jungle([(38+y,x,-1.2,h) for x,y,_,h in B],7,('#4c7350','#577f58','#406648'),under=0); j.parent=w
    g=terrain(160,24,.4,12,('#66804e','#718b58','#5b7446'),(81,0,-1.25),3,parent=w); tallgrass(1900,1.6,15,-7,7,.8,5,('#6d8852','#7b9660','#93a874'),z=-1.2,wash=lambda t:(0,0,1.4),parent=w)
    r=ridge(0,60,'#7b93a0',5,520,60,z=-6); r.parent=w; r.rotation_euler=(0,0,-pi/2); r.location=(200,0,0)
    ANIM.append((w,lambda t:(setattr(w,'location',(0,0,-z(t))),setattr(w,'rotation_euler',(roll(t),0,0))))); return w
IN=dict(RAIN,sun=(.80,-.32,.42),sunp=3.0,ao=.4,amb_up='#bccbe2',amb_dn='#8d9698')
def lunge(J,t0,pulls,x0=-.15,x1=.42,z=0):
    """the wounded man drags himself to the door on one good leg; at each pull he is brought back"""
    def fn(t):
        k=ease((t-t0)/.9); 
        for p in pulls: k-=.75*ease((t-p)/.45)
        J['root'].location=(x0+(x1-x0)*k,0,z-.42+.10*max(0,k)+.02*math.sin(t*9)); J['root'].rotation_euler=(0,0,-pi/2); pose(J,body=(-.30-.42*k,.10*math.sin(t*3),.08*math.sin(t*2)),legL=1.45-.25*k,shinL=-1.45,legR=-.05-.2*k,shinR=-1.35,head=(.30+.12*k,0,.25*math.sin(t*1.3)))
        reach(J,'R',V((.34,.22,.25)).lerp(V((.52,.62,.50)),max(0,k)),(1,0,-.6)); reach(J,'L',V((-.30,.22,.15)).lerp(V((-.50,.60,.42)),max(0,k)),(-1,0,-.6))
    ANIM.append((J['body'],fn)); still(J)
def s02():
    z=lambda t:.35+.3*math.sin(t*1.7); s,e=cabin(IN); outside(z,lambda t:.05*math.sin(t*2.2)); rain((3.0,0,.6),(7,2.6,7),260,slant=.1).rotation_euler=(0,0,pi/2)
    J=capers(pack=False,rifle=False,bandage=('armL','legR'),h=1.72); lunge(J,.5,(),-.25,.52)
    m=marine(SK[1],HR[1],None,False,False,('head',),loc=(.42,1.12,0),rot=2.5,h=1.7); seat(m,0); reach(m,'L',(-.2,.35,.3)); ANIM.append((m['head'],lambda t:setattr(m['head'],'rotation_euler',(.05,0,.5*ease((t-.9)/.5))))) 
    q=marine(SK[0],HR[0],'#59643e',False,False,('legL',),loc=(.42,-1.12,0),rot=.65,h=1.7); seat(q,0); reach(q,'R',(.2,.32,.1)); ANIM.append((q['armL'],lambda t:reach(q,'L',V((-.25,.25,.1)).lerp(V((-.2,.52,.42)),ease((t-1.4)/.6))))); still(q,'foreL')
    return lambda t:aim(s.camera,V((-1.75+.16*t,-.28+.05*t,1.12))+shake(t,.035,7),V((1.0,.02,.98)),21,.05*math.sin(t*2.2))
def forest(o,n,x0,x1,y0,y1,r,cols,seed=4,flat=.8,lift=.4):
    """tree tops sitting on a terrain object"""
    from mathutils.bvhtree import BVHTree
    T_=BVHTree.FromPolygons([o.matrix_basis@v.co for v in o.data.vertices],[tuple(p.vertices) for p in o.data.polygons]); B=Batch(); rd=random.Random(seed)
    for i in range(n):
        x,y=rd.uniform(x0,x1),y0+(y1-y0)*rd.random()**1.5; h=T_.ray_cast(V((x,y,900)),V((0,0,-1)))[0]
        if h: q=rd.uniform(*r)*(1+.9*(y-y0)/(y1-y0)); B.blob(h+V((0,0,q*lift)),q,rd.choice(cols),rd,flat)
    return B.done(name='forest')
def s03():
    s=reset({**MORN,'fogd':620,'fog':'#d6e4d4','sky_bot':'#d6e4d4','ao':3}); c=('#4c7a40','#58874a','#437038','#649352'); o=terrain(1100,80,75,150,c,(0,470,-62),5); forest(o,3800,-170,170,-40,430,(3.2,6.2),('#4c7a40','#5b8a4b','#3f6b38','#6b9a55','#477540'))
    ridge(1500,300,'#7fa0a8',4,3600,300,z=-40); ridge(1050,190,'#6f957f',9,3000,260,z=-40); rd=random.Random(2)
    for i in range(5): cloud(34+5*(i%3),i,None,(-210+i*100,330+50*(i%2),6+9*(i%3)),mat('#dfe9da'),6,.12)
    for i in range(4): cloud(70,20+i,None,(-420+i*300,1300,330+30*(i%2)),n=5)
    H=h34(); H.scale=(1.5,)*3; ANIM.append((H,lambda t:(setattr(H,'location',(21-7.0*t,40+12*t,14+.6*t)),setattr(H,'rotation_euler',(-.08,-.06,.56)))))
    return lambda t:aim(s.camera,V((-6+3.0*t,-46+5*t,40-2.2*t)),V((2-1*t,130,2+3.0*t)),30,-.02+.008*t)
def portrait(older=False,hat=True,shirt=FIELD[0]):
    e=empty('him',None,(0,0,1.12)); b,h=bust(e,shirt=shirt,tie=None,hair='#1b1411',hat=None,chev=0,skin=CAP); 
    for o in list(h.children):
        for i,m in enumerate(o.data.materials):
            c=m.name[3:10]
            if c=='#d2966e': o.data.materials[i]=mat('#744831')
            if c=='#9c5a48': o.data.materials[i]=mat('#5f3529')
    bush_hat(h,.285,1.1,'#59643e',.235); return b,h
def s04():
    s=reset({**MORN,'fogd':60,'ao':.35,'sun':(-.5,.62,.5),'sunp':3.0,'amb_dn':'#7b8a63','amb_up':'#b0c2c2'}); ground(120); jungle(wall(-9,-9,9,7,3,(6,9),rows=2,dy=-4),3); B=Batch(); rd=random.Random(5)
    for x,y,h in ((-1.6,-1.6,1.9),(1.7,-1.9,2.1),(-2.6,-3,2.4),(2.9,-3.4,2.5),(.6,-3.6,1.8),(-.9,-4.2,2.1)): leafy(B,(x,y,0),h,rd)
    B.done(); b,h=portrait(); W=mat('#434a2f')
    for sx in (1,-1): box((.075,.03,.62),W,b,(sx*.20,.205,-.22),(.06,0,0)); tube((sx*.20,.10,.21),(sx*.2,-.12,.20),.045,.045,W,b,5)
    box((.05,.012,.022),mat('#c9a14a'),b,(-.115,.232,.12),(0,0,.0))   # gold bar of a second lieutenant
    ANIM.append((h,lambda t:setattr(h,'rotation_euler',(-.02+.02*math.sin(t*1.2),0,.55-.52*ease((t-.35)/1.0))))); ANIM.append((b,lambda t:setattr(b,'location',(0,0,.006*math.sin(t*2)))))
    return lambda t:aim(s.camera,V((-.40+.13*t,2.75-.14*t,1.45)),(0,0,1.36),44,.01)
def s05():
    s=reset(dict(sun=(.6,.45,.35),sunc='#ffc98a',sunp=2.7,amb_up='#a59cc0',amb_dn='#8a6852',fog='#f7cfa0',fogd=230,sky_top='#6f8fc0',sky_hor='#ffd9a0',sky_bot='#f7cfa0',ao=.35)); sun_disc(26,700,.13,.22); terrain(420,36,.5,30,('#a5764c','#b08055','#996c45'),(0,0,-.3),3); B=Batch(); rd=random.Random(7)
    for r in range(-9,10):
        for j in range(36):
            x=r*1.15+rd.uniform(-.1,.1); y=-1.5+j*.85+rd.uniform(-.2,.2)
            if abs(r)<1 : continue
            B.tube((x,y,0),(x,y,.62),.018,.01,'#6d5136',3)
            for k in range(3): B.blob((x+rd.uniform(-.2,.2),y+rd.uniform(-.2,.2),rd.uniform(.25,.55)),rd.uniform(.12,.18),rd.choice(('#6d7f43','#7a8c4c')),rd,.7)
            for k in range(3): B.blob((x+rd.uniform(-.25,.25),y+rd.uniform(-.25,.25),rd.uniform(.45,.80)),rd.uniform(.045,.075),'#fff6e6',rd,.9)
    B.done(); c=empty('house',None,(5.6,33,0),(0,0,-.12)); W_=mat('#a48a72'); box((7,5,3),W_,c,(0,0,2.0)); loft([[(-4.1,-4.6,3.35),(4.1,-4.6,3.35),(4.1,3,3.35),(-4.1,3,3.35)],[(-4.0,-.3,5.2),(4.0,-.3,5.2),(4.0,-.1,5.2),(-4.0,-.1,5.2)]],mat('#7d6a62'),None,c); box((7.4,2,.2),mat('#8c745e'),c,(0,-3.5,.5))
    for x in (-3.4,-1.1,1.1,3.4): tube((x,-4.3,0),(x,-4.3,3.4),.08,.08,W_,c,5)
    quads([((-2,-2.53,2.2),(.45,0,0),(0,0,.6)),((2,-2.53,2.2),(.45,0,0),(0,0,.6)),((0,-2.53,1.7),(.45,0,0),(0,0,1.05))],mat('#4d3b36'),c); box((.9,.9,5.8),mat('#8f5a48'),c,(3.3,1,2.9)); tree((-9,36,0),10,3,('#7d8a48','#8a964f','#6d7a40'))
    f=fig('#8d95a5','#4f5a74',CAP,'#1b1411',None,None,loc=(-.42,2.2,0)); bush_hat(f['head'],.06,.94,'#d2b67c',.26); march(f,lambda t:(-.42,2.2+.85*t,0,0),.85,.3,.36)
    m=person('#b8785c','#b8785c',CAP,'#1b1411',1.64,'#8c5a6a',loc=(.42,2.4,0)); ANIM.append((m,lambda t:setattr(m,'location',(.42,2.4+.85*t,.02*abs(math.sin(t*5.3)))))); arm(m,(.22,0,1.38),(.27,.14,1.16),(.08,.26,1.12),mat('#b8785c'),mat(CAP)); arm(m,(-.22,0,1.38),(-.27,.05,1.12),(-.30,.10,.88),mat('#b8785c'),mat(CAP))
    k=empty('small',m,(.14,.13,1.02)); ico(.10,mat(CAP),k,(.06,-.02,.36),2); ico(.105,mat('#1b1411'),k,(.06,-.04,.385),2); loft([ring_z(0,.11,.10),ring_z(.28,.075,.07)],mat('#efe4cc'),None,k)
    return lambda t:aim(s.camera,V((-1.1+.25*t,-3.4+.35*t,1.25+.06*t)),V((.35,8,1.62)),32,.01)
def team(path,n=9,gap=1.7,rate=1.05,who=2,dogat=1,**kw):
    """the file on the trail. path(d)->(x,y,z,yaw) for distance d"""
    o=[]
    for i in range(n):
        J=capers('#59643e') if i==who else marine(SK[i%4],HR[(i*3)%4],('#59643e','#525d39')[i%2]); march(J,lambda t,i=i:path(kw.get('d0',0)+kw.get('sp',.95)*t-gap*i-(.5 if i>dogat else 0)),rate,i*2.1,.36,head=lambda t,i=i:(0,0,.45*math.sin(t*.9+i*1.7))); o.append(J)
    return o
def dogwalk(D,path,rate=1.7):
    def fn(t):
        x,y,z,w=path(t); D['root'].location=(x,y,z+.012*math.sin(t*rate*12.5)); D['root'].rotation_euler=(0,0,w); a=2*pi*rate*t
        for n,p in (('FL',0),('BR',.4),('FR',pi),('BL',pi+.4)): D[n].rotation_euler=(.42*math.sin(a+p),0,0)
        D['tail'].rotation_euler=(0,0,.25*math.sin(a)); D['head'].rotation_euler=(-.10+.05*math.sin(a),0,.25*math.sin(t*1.7))
    ANIM.append((D['root'],fn)); [ANIM.append((D[n],lambda t:None)) for n in ('FL','FR','BL','BR','tail','head')]
def s06():   # beside the file, moving with it, leaves sliding past the lens
    s=reset({**MORN,'fogd':46}); ground(140); path=lambda d:(-d,.12*math.sin(d*.6),0,pi/2); team(path,7,1.75,1.0,1,0,sp=1.0,d0=.6)
    D=dog(); dogwalk(D,lambda t:path(.6+1.0*t-1.05)); jungle(wall(4.5,-13,13,12,5,(6,11),rows=3,dy=4),5); B=Batch(); rd=random.Random(9)
    for i in range(16): leafy(B,(-9+i*1.25+rd.uniform(-.4,.4),1.7+rd.uniform(-.3,1.2),0),rd.uniform(.8,1.7),rd)
    for x in (-7.2,-3.6,1.1,4.9,8.4): leafy(B,(x,-2.75,0),rd.uniform(.55,.8),rd,('#2f5530','#386338'))
    B.done(); tallgrass(1500,-10,10,-3.2,3,.45,3,('#6f9a4a','#7faa55','#5f8a40'),skip=lambda x,y:abs(y)<.55)
    return lambda t:aim(s.camera,V((1.7-1.35*t,-5.6,1.25)),V((1.2-1.15*t,0,1.22)),32,.015)
def s07():   # high in the canopy, looking down on the trail
    s=reset({**MORN,'fogd':70,'sun':(-.35,.55,.72),'sunp':3.2}); ground(140,('#80764e','#6b8b45','#5f7f3e','#75904c')); path=lambda d:(.75*math.sin(d*.30),d,0,-math.atan(.225*math.cos(d*.30))); tr=[path(d*.8) for d in range(-16,45)]; obj('trail',[(q[0]+sx*(.62+.10*math.sin(q[1]*2.3+sx)),q[1],.17) for q in tr for sx in (-1,1)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(tr)-1)],[mat('#a18a5e'),mat('#ab9468')],lambda p:p.index%2); team(path,9,1.6,1.0,2,0,sp=1.0,d0=9.2); D=dog(); dogwalk(D,lambda t:path(9.2+t-1.0))
    S=[(x,y,z,h) for x,y,z,h in wall(-2,-12,12,9,11,(6,9),rows=6,dy=4.6) if abs(x)>3.3]; jungle(S,11); B=Batch(); rd=random.Random(3)
    for i in range(60):
        x=rd.choice((-1,1))*rd.uniform(1.5,3.6); leafy(B,(x+.5,rd.uniform(-4,20),0),rd.uniform(.6,1.3),rd)
    B.done(); return lambda t:aim(s.camera,V((2.4-.5*t,-9.0+1.0*t,8.6-.75*t)),V((.1,6.2+.55*t,.3)),30,-.10+.03*t)
def s08():
    s=reset({**MORN,'fogd':40,'ao':.3,'sun':(-.65,.35,.55)}); ground(100,('#80764e','#6b8b45','#5f7f3e')); D=dog(loc=(.22,.1,0),rot=pi/2+.42); H_=D['head']
    def k(t): return ease((t-.55)/.22)
    ANIM.append((H_,lambda t:setattr(H_,'rotation_euler',(-.10+.26*k(t),0,-.25+.95*k(t)+.02*math.sin(t*23)*k(t))))); ANIM.append((D['root'],lambda t:setattr(D['root'],'location',(.22,.1,-.02*k(t))))); ANIM.append((D['tail'],lambda t:setattr(D['tail'],'rotation_euler',(-.55*k(t),0,.3*math.sin(t*9)*(1-k(t)))))); D['FL'].rotation_euler=(.12,0,0)
    J=marine(SK[2],HR[1],loc=(.62,1.25,0),rot=pi-.05); kneel(J); still(J,'head'); L=mat('#5b4a33'); tube((.50,.88,.95),(.24,.12,.66),.011,.011,L,None,4)
    C=capers('#59643e',loc=(-.72,2.5,0),rot=pi+.12); ANIM.append((C['foreL'],lambda t:reach(C,'L',V((-.17,.36,.05)).lerp(V((-.42,.14,.86)),ease((t-1.35)/.35)),(-1,.1,-.3)))); still(C,'armL'); C['gun'].location=(.16,.24,.10); C['gun'].rotation_quaternion=V((-.25,.6,-.75)).to_track_quat('Y','Z')
    M=marine(SK[1],HR[2],loc=(1.55,4.4,0),rot=pi-.1); jungle(wall(8,-9,9,8,6,(6,9),rows=2,dy=3),6); B=Batch(); rd=random.Random(6)
    for x,y in ((-2.3,.8),(2.3,1.2),(-2.7,3),(2.7,3.4),(-2,5.4),(1.9,5.8),(-3.5,-.3),(3.4,0)): leafy(B,(x,y,0),rd.uniform(.9,1.6),rd)
    B.done(); tallgrass(1300,-4,4,-1.4,6,.35,3,('#6f9a4a','#7faa55','#5f8a40'),skip=lambda x,y:abs(x)<.9)
    return lambda t:aim(s.camera,V((.62-.10*t,-2.55+.20*t,.72)),V((.02,.6,.88)),31,.01)
def mine(loc,t0,size=.42): return pixel_fx('explosions/dirt-explosion',loc,size,t0=t0,face=(0,-1),speed=1.35,cell=12)
def s09():   # the mines, seen from inside the grass
    h=HIT1-T['s09'][0]; s=reset({**MORN,'fogd':60}); ground(140,('#80764e','#6b8b45','#5f7f3e')); jungle([q for q in wall(9,-14,14,12,8,(7,11),rows=3,dy=4)],8); B=Batch(); rd=random.Random(8)
    for i in range(18): leafy(B,(-7+i*.85,3.0+rd.uniform(-.3,1.5),0),rd.uniform(.9,1.7),rd)
    B.done()
    for i,x in enumerate((-2.2,-.5,1.3,3.1)):
        J=capers('#59643e',loc=(x,.8,0),rot=pi/2) if i==1 else marine(SK[i],HR[i],loc=(x,.8,0),rot=pi/2)
        def dn(t,J=J,i=i,x=x):   # they drop to the ground as the ground goes up
            k=ease((t-h-.04)/.28); kneel(J,0,-.15-1.0*k); q=.35*(1-k); pose(J,legL=.25+1.2*k,shinL=-.3-1.2*k,legR=-.25+.2*k,shinR=-.2-1.3*k); J['root'].location=(x-.25*k,.8,-.52*k)
        ANIM.append((J['body'],dn)); still(J,'legL','legR','shinL','shinR','root')
    pixel_fx('explosions/big-explosion',(-3.6,3.2,.3),.40,t0=h,face=(0,-1),speed=1.5,cell=12,heat=170); mine((.3,3.8,.2),h+.10,.40); mine((3.9,3.3,.2),h+.20,.36); puffs((0,4.8,.2),h+.10,100,5.2,3.2,('#c9b78f','#b5a27c','#a08e6c'),4,(1.6,3.0),(.22,.58))
    tallgrass(1900,-6,6,-4.4,0,.7,6,skip=lambda x,y:abs(x)<1.6 and y<-2.5)
    return lambda t:aim(s.camera,V((.2,-6.2,.95))+shake(t,(.75*math.exp(-(t-h)*3)) if t>h else .02,14),V((0,3,1.75)),27,.02+(.05*math.exp(-(t-h)*3) if t>h else 0))
def smoky(seed=8,n=8,y=8):
    s=reset(SMOKE); ground(140,('#8a7c55','#7a8550','#6b7a48')); jungle(wall(y,-13,13,n,seed,(6,10),rows=2,dy=4),seed,('#5a7048','#677c50','#4e6440')); return s
def drift(n=16,seed=3,box_=None,y=9.5,col=('#cdbf9f','#c2b392','#d6caad'),r=(.35,.9)):
    """low smoke behind the men, never between them and the lens"""
    rd=random.Random(seed)
    for i in range(n*4):
        o=ico(1,mat(rd.choice(col)),None,sub=1,jit=.18,seed=seed*9+i); o.visible_shadow=False; a,b,q=rd.uniform(-8,8),y+rd.uniform(-1.5,3),rd.uniform(*r); c=abs(rd.gauss(0,.8)); ANIM.append((o,lambda t,o=o,a=a,b=b,c=c,q=q,i=i:(setattr(o,'location',(a+.35*t,b,c+.20*t)),setattr(o,'scale',(q*(1+.12*t),q*(1+.12*t),q*.7)))))
def flash(J,times):
    f=empty('mf',J['gun'],(0,.68,.05)); o=ico(.09,mat('#ffe48a',1.3),f,sub=1,jit=.3,scale=(.8,2.2,.8)); o.visible_shadow=False; ANIM.append((o,lambda t:setattr(o,'scale',(1,)*3 if any(0<=t-a<.05 for a in times) else (.0001,)*3)))
def shoot_at(J,d=(0,1,.02)):
    loc=(.10,.30,.52); g=J['gun']; g.location=loc; g.rotation_quaternion=V(d).to_track_quat('Y','Z'); reach(J,'R',V(loc)+V((.02,-.02,-.05)),(.8,-.3,-.7)); reach(J,'L',V(loc)+V(d)*.30+V((0,0,-.01)),(-.7,.0,-.8))
def s10():
    s=smoky(); P=((-1.35,.3,-.35,('armR',)),(.15,1.5,.05,('head',)),(1.45,.5,.45,('legL',)))
    for i,(x,y,r,b) in enumerate(P):
        J=marine(SK[i],HR[i],('#59643e',None,'#59643e')[i],bandage=b,loc=(x,y,0),rot=r); kneel(J,0,-.20); shoot_at(J); flash(J,[.25+i*.13+k*.31 for k in range(6)]); ANIM.append((J['head'],lambda t,J=J,i=i:setattr(J['head'],'rotation_euler',(.12,0,-.10+.2*math.sin(t*3+i)))))
    d=marine(SK[3],HR[3],None,False,False,('legR','armL'),loc=(-.45,-.85,0),rot=.5); pose(d,body=.35,legL=1.25,shinL=-1.2,legR=1.48,shinR=-.08,head=-.2); d['root'].location.z=-.80; reach(d,'R',(.32,-.10,-.02)); reach(d,'L',(-.12,.38,.0)); ANIM.append((d['body'],lambda t:setattr(d['body'],'rotation_euler',(.35+.02*math.sin(t*5),0,0)))) 
    drift(12); tallgrass(1200,-5,5,2.4,6,.7,4,('#8d9a5c','#9aa668','#7d8a50')); return lambda t:aim(s.camera,V((-1.9+.55*t,-5.0+.15*t,1.45))+shake(t,.07,8),V((0,.8,1.0)),31,-.03)
def s11():   # against the tree, still giving orders
    s=smoky(9,7,7); tube((.15,.42,-.2),(-.05,.62,7),.42,.30,mat('#6a5846'),None,9); 
    for a in (-.7,.0,.9): tube((.15+.3*math.sin(a),.45-.3*math.cos(a),.35),(.15+1.0*math.sin(a),.45-1.0*math.cos(a),-.1),.12,.06,mat('#6a5846'),None,5)
    J=capers(pack=False,rifle=False,bandage=('armL','legR','legL'),loc=(0,-.05,0),rot=pi); pose(J,body=.18,legL=1.15,shinL=-1.05,legR=1.42,shinR=-.10); J['root'].location.z=-.80; g=m16(J['body'],(.30,.22,.02),(-.55,.55,.10)); reach(J,'R',(.30,.20,-.02)); box((.05,.03,.62),mat('#7a6248'),J['legR'],(.11,.03,-.42)); box((.05,.03,.62),mat('#7a6248'),J['legR'],(-.10,.03,-.42))
    for z in (-.10,-.62): tube((0,0,z),(0,0,z-.05),.122,.122,mat('#efe7d6'),J['legR'],7)
    ANIM.append((J['head'],lambda t:setattr(J['head'],'rotation_euler',(-.10+.10*ease((t-.6)/.4),0,.45-.85*ease((t-.5)/.5)+.9*ease((t-2.3)/.45))))); ANIM.append((J['body'],lambda t:(setattr(J['body'],'rotation_euler',(.18-.12*ease((t-1.9)/.6)+.012*math.sin(t*4.5),0,0)),reach(J,'L',V((-.20,.30,.05)).lerp(V((-.42,.42,.55)),ease((t-2.0)/.45)),(-1,0,-.5))))); still(J,'armL','foreL')
    drift(9,5,None,8.5); B=Batch(); rd=random.Random(2)
    for x,y in ((-1.9,.6),(1.9,.9),(-2.6,1.8),(2.8,2)): leafy(B,(x,y,0),rd.uniform(.9,1.4),rd,('#5a7048','#677c50','#4e6440'))
    B.done(); return lambda t:aim(s.camera,V((-1.35+.38*t,-3.9+.28*t,1.35-.06*t)),V((0,-.25,.78)),34,.02-.01*t)
def s12():
    s=smoky(12,7,7); J=capers(pack=False,rifle=False,bandage=('armL','legR'),loc=(.30,.1,0),rot=pi+.30); pose(J,body=.12,legL=1.2,shinL=-1.1,legR=1.42,shinR=-.10); J['root'].location.z=-.80
    c=marine(SK[0],HR[1],None,True,False,(),loc=(-.62,-.10,0),rot=-1.75); kneel(c,0,-.45); box((.26,.12,.20),mat('#6d744c'),None,(-.62,-.62,.10)); box((.11,.005,.03),mat('#efe7d6'),None,(-.62,-.683,.12)); box((.03,.005,.11),mat('#efe7d6'),None,(-.62,-.683,.12))
    ANIM.append((c['body'],lambda t:(reach(c,'R',V((.16,.44,.22))+V((0,.02*math.sin(t*6),.015*math.sin(t*5)))),reach(c,'L',V((-.10,.46,.16))+V((0,.02*math.cos(t*5),0)))))); still(c,'armL','armR','foreL','foreR'); c['head'].rotation_euler=(-.25,0,0)
    a=marine(SK[2],HR[0],loc=(1.75,1.7,0),rot=pi-.5); kneel(a,0,-.1); e=marine(SK[1],HR[2],None,bandage=('head',),loc=(-1.5,2.6,0),rot=pi+.4); kneel(e,0,-.1)
    def pt(t): k=ease((t-1.1)/.35); reach(J,'L',V((-.22,.28,.02)).lerp(V((-.50,.38,.62)),k),(-1,0,-.4)); reach(J,'R',(.24,.24,-.02)); J['body'].rotation_euler=(.12-.16*k,0,.10*k); J['head'].rotation_euler=(-.05+.08*k,0,.50-.95*k)
    ANIM.append((J['body'],pt)); still(J,'armL','armR','foreL','foreR','head'); drift(8,6,None,8.5); return lambda t:aim(s.camera,V((1.25-.30*t,-3.5+.12*t,1.05)),V((-.05,.1,.80)),33,-.015)
def s13():   # the radio, and his own shells close by
    s=smoky(14,8,13); ground(1); J=capers(pack=False,rifle=False,bandage=('armL','legR'),loc=(-.30,0,0),rot=.35); kneel(J,0,-.12); o=marine(SK[1],HR[0],loc=(.62,-.35,0),rot=.1,rifle=False,pack=False); kneel(o,0,-.30)
    r=empty('radio',o['body'],(0,-.24,.28)); box((.36,.16,.44),mat('#4f5836'),r); box((.34,.10,.08),mat('#3b422a'),r,(0,0,.26)); tube((.12,0,.28),(.20,-.05,1.35),.012,.006,mat('#24261f'),r,4)
    hs=empty('hs',J['head'],(.155,.05,-.03)); box((.035,.06,.20),mat('#24261f'),hs,(0,0,0),(.35,0,0)); box((.04,.07,.05),mat('#24261f'),hs,(0,.03,.10)); box((.04,.07,.05),mat('#24261f'),hs,(0,-.03,-.10)); reach(J,'R',(.185,.10,.64),(1,-.1,-.5)); reach(J,'L',(-.24,.34,.10)); reach(o,'L',(-.2,.3,.1)); reach(o,'R',(.2,.32,.1)); C_=mat('#24261f'); tube((-.02,.12,1.02),(.28,-.10,.80),.010,.010,C_,None,4); tube((.28,-.10,.80),(.55,-.45,.95),.010,.010,C_,None,4)
    for x,y,t0,z_ in ((-4.2,14,.35,.62),(4.4,16,1.05,.62),(.4,13,1.85,.70),(-2.6,17,2.5,.6)): pixel_fx('explosions/dirt-explosion',(x,y,.1),z_,t0=t0,face=(0,-1),speed=1.1,cell=11); 
    puffs((0,14,.2),.45,100,8,3.4,('#c9b78f','#b5a27c','#a08e6c'),4,(2,3.6),(.3,.72)); ANIM.append((J['head'],lambda t:setattr(J['head'],'rotation_euler',(.05,0,.30*math.sin(t*1.2)))))
    def duck(t): d=sum(math.exp(-(t-a)*5)*(t>a) for a in (.38,1.08,1.88,2.53)); J['body'].rotation_euler=(-.12-.16*d,0,0); o['body'].rotation_euler=(-.30-.16*d,0,0)
    ANIM.append((J['body'],duck)); ANIM.append((o['body'],lambda t:None)); tallgrass(1400,-6,6,3,9,.7,4,('#8d9a5c','#9aa668','#7d8a50'))
    return lambda t:aim(s.camera,V((-.75+.12*t,-4.3+.35*t,1.55))+shake(t,.05+.35*sum(math.exp(-(t-a)*4)*(t>a) for a in (.38,1.08,1.88,2.53)),12),V((.12,2.5,1.42)),30,.015)
def s14():   # straight down: nine men, a small ring, a lot of green
    s=reset({**SMOKE,'fogd':170,'fog':'#b9b59a','sun':(-.55,.45,.6)}); ground(160,('#7a8550','#6b7a48','#848a58','#8a7c55'),60); rd=random.Random(5); S=[]
    while len(S)<44:
        x,y=rd.uniform(-22,22),rd.uniform(-26,30)
        if x*x+(y-1)**2>62: S.append((x,y,0,rd.uniform(6,10)))
    jungle(S,5,('#4f6f42','#5c7d4b','#436238','#6a8a55'),under=1)
    for i in range(9):
        a=2*pi*i/9+.2; r=2.3+.35*(i%2); x,y=r*math.cos(a),1+r*math.sin(a); J=capers(pack=False,bandage=('armL','legR'),loc=(.1,1.0,0),rot=.6) if i==4 else marine(SK[i%4],HR[i%4],(None if i%3==1 else '#59643e'),bandage=(('head',),('armR',),('legL',))[i%3],loc=(x,y,0),rot=a-pi/2); kneel(J,0,-.15); ANIM.append((J['head'],lambda t,J=J,i=i:setattr(J['head'],'rotation_euler',(0,0,.6*math.sin(t*1.6+i*2)))))
    tallgrass(2600,-7,7,-6,9,.5,6,('#8d9a5c','#9aa668','#7d8a50'),skip=lambda x,y:x*x+(y-1)**2<10)
    return lambda t:aim(s.camera,V((.3,-1.6+.2*t,9.5+2.6*t)),V((0,1.0,0)),30,.25-.10*t)
def cane(J,ph,rate,limp=1):
    """right hand on the butt of an upended rifle: it plants as the bad leg swings"""
    g=m16(None,(0,0,0),(0,0,-1),'X')
    def fn(t):
        c=math.sin(2*pi*rate*t+ph); reach(J,'R',(.36,.20+.10*c,.02),(.8,-.8,-.2)); bpy.context.view_layer.update(); p=J['foreR'].matrix_world@V((0,0,-.30)); foot=V((p.x+.03,p.y,0))+J['root'].matrix_world.to_3x3()@V((.04,.10-.05*c,0)); foot.z=.02+.05*max(0,-c); d=(foot-p).normalized(); g.location=p+d*.30; g.rotation_quaternion=d.to_track_quat('Y','X')
    ANIM.append((g,fn)); still(J,'armR','foreR')
def s15():
    s=reset({**RAIN,'fogd':38,'fog':'#93a3a6','amb_dn':'#55665a','sky_bot':'#93a3a6'}); ground(120,('#7a7354','#5f7a4a','#6a8553')); jungle(wall(6,-10,10,9,15,(6,10),rows=3,dy=4),15,('#456b48','#517852','#3a5e3e')); B=Batch(); rd=random.Random(4)
    for x,y in ((-2.2,3),(2.2,3.4),(-2.6,.6),(2.7,1.0),(-2.0,5),(2.1,5.4)): leafy(B,(x,y,0),rd.uniform(1,1.6),rd,('#456b48','#517852','#3a5e3e'))
    B.done(); J=capers(pack=False,rifle=False,bandage=('armL','legR'),rot=pi); march(J,lambda t:(.22+.05*math.sin(t*2),1.55-.62*t,0,pi),.62,.6,.34,1,head=lambda t:(-.02+.05*math.sin(t*4),0,.10*math.sin(t*1.1))); reach(J,'L',(-.36,.16,.06)); cane(J,.6,.62)
    a=marine(SK[0],HR[0],pack=False,rifle=False,rot=pi); b=marine(SK[1],HR[1],None,False,False,('head','legL'),rot=pi)
    for K_,x,ph in ((a,-.98,0),(b,-.46,2.2)): march(K_,lambda t,x=x:(x,4.0-.62*t,0,pi),.8,ph,.28)
    reach(a,'L',(-.52,.10,.30),(-.5,-.6,-.6)); reach(a,'R',(.26,.24,.20)); reach(b,'R',(.50,-.02,.50),(.2,-.8,-.4)); reach(b,'L',(-.2,.26,.0))
    c=marine(SK[2],HR[2],bandage=('armR',),rot=pi); march(c,lambda t:(1.05,5.4-.62*t,0,pi),.8,1,.3); tallgrass(1300,-5,5,-2.6,6,.55,3,('#6d8852','#7b9660','#5d7848'),skip=lambda x,y:abs(x)<1.3)
    rain((0,1.6,2.4),(7,5,6),330); return lambda t:aim(s.camera,V((-.55+.10*t,-3.5-.10*t,1.05))+shake(t,.03,3),V((.05,1.0,1.10)),32,.02)
def lz_side(seed=4,look=RAIN,gr=2600,lens=None):
    s=lz(look,seed=seed); H=h34(); tallgrass(gr,-6,9,-11,7,.75,2,('#6d8852','#7b9660','#5d7848','#93a874'),skip=lambda x,y:(x>.7 and x<8.5 and -2.6<y<1.6),wash=lambda t:(0,0,1.2)); return s,H
def s16():   # he stands by the door until the others are in
    s,H=lz_side(); crew(H,3); J=capers(pack=False,rifle=False,bandage=('armL','legR'),loc=(2.05,.62,0),rot=1.9); pose(J,body=(-.10,.10,0),legR=.12,shinR=-.10); g=m16(None,(2.42,.98,.36),(.03,.05,-1),'X'); 
    def wv(t): q=math.sin(t*5.5); reach(J,'L',(-.46,.30+.10*q,.52+.12*q),(-1,0,-.5)); reach(J,'R',(.36,.16,.03),(.8,-.8,-.2)); J['head'].rotation_euler=(0,0,.35-.5*ease((t-1.3)/.5))
    ANIM.append((J['body'],wv)); still(J,'armL','armR','foreL','foreR','head')
    a=marine(SK[0],HR[0],pack=False,rifle=False); b=marine(SK[1],HR[1],None,False,False,('head','legL'))
    for K_,y,ph in ((a,-.98,0),(b,-.48,2.2)): march(K_,lambda t,y=y:(4.9-1.05*t,y-.35,0,pi/2),1.0,ph,.3)
    reach(a,'L',(-.20,.26,.10)); reach(a,'R',(.52,.10,.32),(.5,-.6,-.6)); reach(b,'L',(-.50,-.02,.50),(-.2,-.8,-.4)); reach(b,'R',(.2,.26,.0))
    c=marine(SK[2],HR[2],None,False,False,(),parent=H,loc=(.55,-.35,0),rot=-pi/2,h=1.6); bush=ico(.165,mat('#5b6648'),c['head'],(0,-.01,.045),2,scale=(1,1.06,.95)); kneel(c,.93,-.45); ANIM.append((c['body'],lambda t:(reach(c,'R',(.22,.50+.05*math.sin(t*3),.20)),reach(c,'L',(-.22,.50+.05*math.sin(t*3+1),.20))))); still(c,'armL','armR','foreL','foreR')
    H.rotation_euler=(0,0,0); ANIM.append((H,lambda t:setattr(H,'location',(0,0,.012*math.sin(t*41))))); rain((3.6,-.5,2.6),(8,4,7),330).rotation_euler=(0,0,pi/2)
    return lambda t:aim(s.camera,V((7.9-.25*t,-3.1+.32*t,1.65))+shake(t,.05,8),V((1.2,-.35,1.62)),29,.0)
def s17():   # the wheel, first try
    h=HIT2-T['s17'][0]; s=lz(); H=h34(); z=lambda t:heave(t,h,.75,1.05,.25,.20); ANIM.append((H,lambda t:(setattr(H,'location',(0,0,z(t))),setattr(H,'rotation_euler',(.0,.03*math.sin(t*3)*min(1,z(t)*3),0))))); crew(H,3)
    tallgrass(3600,-3,6,-4,8,.55,2,('#6d8852','#7b9660','#5d7848','#93a874'),skip=lambda x,y:(x-1.85)**2+(y-2.6)**2<.35 or (x>2.6 and -1.5<y<2.2),wash=lambda t:(0,0,1.25)); disc(None,(1.85,2.6,.09),(0,0,1),.62,mat('#6f8296'),9); splash((1.85,2.55,.08),h,40,3,3.4); rain((2.9,1.5,1.6),(6,2.4,6),300,w=.005).rotation_euler=(0,0,pi/2)
    return lambda t:aim(s.camera,V((5.7,.10+.10*t,.62))+shake(t,(.30*math.exp(-(t-h)*5)) if t>h else .035,13),V((1.6,2.05,1.15+.30*max(0,z(t)))),30,.02)
def s18():
    z=lambda t:-.0; s,e=cabin(IN); outside(z,lambda t:.02*math.sin(t*2.6)); rain((3.0,0,.6),(7,2.6,7),260,slant=.1).rotation_euler=(0,0,pi/2); J=capers(pack=False,rifle=False,bandage=('armL','legR'),h=1.72); lunge(J,.05,(),-.05,.72)
    m=marine(SK[1],HR[1],None,False,False,('head',),loc=(.50,1.22,0),rot=2.6,h=1.7); seat(m,0); ANIM.append((m['armR'],lambda t:reach(m,'R',V((.25,.25,.1)).lerp(V((.05,.55,.45)),ease((t-.8)/.5))))); still(m,'foreR'); reach(m,'L',(-.2,.3,.05)); m['head'].rotation_euler=(0,0,-.2)
    return lambda t:aim(s.camera,V((-1.05+.20*t,-1.05+.10*t,1.42))+shake(t,.03,7),V((1.05,.20,.92)),22,-.05)
def doorway(t0,hands=1,z=lambda t:0,men=3,seed=4,again=False):
    """from outside: he leans out of the door, and is brought back in"""
    s,H=lz_side(seed); ANIM.append((H,lambda t:setattr(H,'location',(0,0,z(t)+.010*math.sin(t*41))))); J=capers(pack=False,rifle=False,bandage=('armL','legR'),parent=H,loc=(.50,-.72,0),rot=-pi/2,h=1.60)
    def k(t): return ease((t+.35)/.5)-ease((t-t0-.10)/.55)
    def fn(t):
        q=k(t); J['root'].location=(.42+.50*q,-.72,.93-.40+.05*q); pose(J,body=(-.18-.62*q,.05*math.sin(t*5),.10*math.sin(t*3)),legL=1.45-.2*q,shinL=-1.45,legR=-.05,shinR=-1.35,head=(.35*q+.05,0,.22*math.sin(t*2)-.45*(1-q))); reach(J,'R',V((.10,.42,.06)).lerp(V((.62,.22,.50)),q),(.4+.6*q,-.3,-1)); reach(J,'L',V((-.12,.44,.04)).lerp(V((-.62,.22,.50)),q),(-.4-.6*q,-.3,-1))
    ANIM.append((J['body'],fn)); still(J)
    c=marine(SK[2],HR[2],None,False,False,(),parent=H,loc=(.02,-.62,0),rot=-pi/2,h=1.62); ico(.168,mat('#5b6648'),c['head'],(0,-.01,.045),2,scale=(1,1.06,.95)); box((.06,.09,.11),mat('#30342a'),c['head'],(.13,0,0)); box((.06,.09,.11),mat('#30342a'),c['head'],(-.13,0,0))
    def cf(t):
        q=k(t); u=ease((t-t0+.35)/.3); c['root'].location=(-.02+.22*q,-.50,.93-.06); pose(c,body=(-.30-.25*q*u,0,0),legL=.35,shinL=-.5,legR=-.1,shinR=-.3,head=(.2,0,0)); bpy.context.view_layer.update(); M=c['body'].matrix_world.inverted()@J['body'].matrix_world
        for sd,sx in (('R',1),('L',-1)): reach(c,sd,V((sx*.2,.25,.2)).lerp(M@V((sx*.20,-.02,.46)),u),(sx,0,-.4))
    ANIM.append((c['body'],cf)); still(c)
    if hands>1:
        for i,(y,r,sd) in enumerate(((.10,-pi/2-.6,'R'),(-1.42,-pi/2+.6,'L'))):
            m=marine(SK[(i*3)%4],HR[i+1],None if i else '#59643e',False,False,(('head',),('armR',))[i^1],parent=H,loc=(.28,y,0),rot=r,h=1.55); kneel(m,.93,-.25)
            def gf(t,m=m,sd=sd,i=i):
                u=ease((t-t0+.15-.12*i)/.3); bpy.context.view_layer.update(); M=m['body'].matrix_world.inverted()@J['body'].matrix_world; sx=1 if sd=='R' else -1; reach(m,sd,V((sx*.2,.25,.2)).lerp(M@V((-sx*.27 if False else (-.26 if i==0 else .26),.0,.34)),u),(sx,0,-.5)); o_='L' if sd=='R' else 'R'; reach(m,o_,(-sx*.2,.28,.1))
            ANIM.append((m['body'],gf)); still(m,'armL','armR','foreL','foreR')
    else: crew(H,2,2,-.45)
    return s,H,J
def s18b():
    s,H,J=doorway(.55); rain((1.7,-1,2.4),(6,1.1,6),190,w=.004).rotation_euler=(0,0,pi/2); return lambda t:aim(s.camera,V((5.0-.35*t,-1.95+.2*t,1.75))+shake(t,.05,8),V((.75,-.68,1.80)),41,-.02)
def s19():   # second try, wide and low
    h=HIT3-T['s19'][0]; s=lz(seed=9); H=h34(); z=lambda t:heave(t,h,.95,1.9,.12,.30); crew(H,4); ANIM.append((H,lambda t:(setattr(H,'location',(0,0,z(t))),setattr(H,'rotation_euler',(-.05*min(1,max(0,z(t))),.07*math.sin(t*4.4)*min(1,max(0,z(t))),2.35+.03*math.sin(t*2)))))) 
    tallgrass(4200,-12,12,-14,10,.8,2,('#6d8852','#7b9660','#5d7848','#93a874'),skip=lambda x,y:(x+1)**2+(y+15)**2<10,wash=lambda t:(0,0,1.6)); [splash((x,y,.1),h,26,i,3.6) for i,(x,y) in enumerate(((-3.1,-.6),(-.4,-3.0)))]; rain((0,-9,3.5),(12,6,9),420)
    return lambda t:aim(s.camera,V((-1.2+.5*t,-14.6,1.0))+shake(t,(.60*math.exp(-(t-h)*3.6)) if t>h else .06,12),V((0,0,2.75+.25*max(0,z(t)))),28,.03)
def s20():
    s,H,J=doorway(1.25,2,seed=6); rain((1.7,-1,2.4),(6,1.1,6),190,w=.004,seed=5).rotation_euler=(0,0,pi/2); return lambda t:aim(s.camera,V((4.5-.42*t,-.25-.16*t,1.45+.06*t))+shake(t,.04,8),V((.72,-.68,1.86)),36,.03)
def s21():   # the wheel again. This time it goes
    s=lz(seed=4); H=h34(); z=lambda t:.30*ease((t-.35)/.8)+1.15*max(0,t-1.0)**2.0; ANIM.append((H,lambda t:(setattr(H,'location',(0,.55*max(0,t-1.4)**2,z(t))),setattr(H,'rotation_euler',(-.05*ease((t-1.2)/1),.02*math.sin(t*3),0))))); crew(H,3)
    tallgrass(3600,-3,6,-4,8,.55,2,('#6d8852','#7b9660','#5d7848','#93a874'),skip=lambda x,y:(x-1.85)**2+(y-2.6)**2<.35 or (x>2.6 and -1.5<y<2.2),wash=lambda t:(0,0,1.25*(1-.6*ease((t-1.4)/1.4)))); disc(None,(1.85,2.6,.09),(0,0,1),.62,mat('#6f8296'),9); rain((2.9,1.5,2.4),(7,2.4,8),300,w=.005).rotation_euler=(0,0,pi/2)
    rd=random.Random(2)
    for i in range(9):
        o=ico(.022,mat('#c3d0dc'),None,sub=1); a,ph=rd.uniform(0,6.28),rd.random()*.6; ANIM.append((o,lambda t,o=o,a=a,ph=ph:(lambda u:(setattr(o,'location',(1.85+.35*math.cos(a),2.6+.35*math.sin(a),z(t-u)+.05-4.9*u*u)),setattr(o,'scale',(1,)*3 if z(t-u)+.05-4.9*u*u>.05 and t>.5 else (.0001,)*3)))((t+ph)%.6)))
    return lambda t:aim(s.camera,V((5.7+.25*t,.10+.10*t,.62))+shake(t,.02,9),V((1.6,2.05,1.15+.90*max(0,z(t)))),30,.02)
def away(look=None):
    s=reset({**RAIN,'sun':(.80,.10,.34),'sunc':'#ffc68c','sunp':3.0,'fogd':1100,'fog':'#e2b596','sky_top':'#4d6488','sky_hor':'#ffcf96','sky_bot':'#c9a79c','amb_up':'#b4bcdc','amb_dn':'#9a8c94','ao':1.0}); o=terrain(1100,70,55,150,('#4d6f52','#587b5a','#446349','#64866a'),(0,490,-66),5)
    forest(o,2600,-170,170,-30,420,(3.5,6.5),('#4f7650','#5c855b','#426545'),6)
    ridge(1200,190,'#8a8fae',4,3200,260,z=-40); ridge(820,120,'#74869a',9,2600,220,z=-40); 
    for i in range(6): cloud(34,i,None,(-190+i*75,330+40*(i%3),44+13*(i%3)),mat('#f6cda8'),5,.25)
    return s
def s22():
    s=away(); sun_disc(46,1100,.10,.10); H=h34(); crew(H,4); ANIM.append((H,lambda t:(setattr(H,'location',(-3+3.0*t,16+7*t,2+1.5*t)),setattr(H,'rotation_euler',(-.09,-.07+.02*math.sin(t*2),-.75))))); return lambda t:aim(s.camera,V((2+1.6*t,-8+2*t,3.0+.6*t)),V((-2.0+3.0*t,16+7*t,3.6+1.2*t)),30,-.02)
def s23():
    s=reset(dict(sun=(-.45,-.75,.5),sunc='#ffe2b0',sunp=2.9,amb_up='#6d82a6',amb_dn='#3c4560',fog='#1f2b48',fogd=0,sky_top='#1d2b52',sky_hor='#39517e',sky_bot='#1f2b48',ao=.3)); e=empty('medal'); moh_navy(e); ANIM.append((e,lambda t:setattr(e,'rotation_euler',(.02*math.sin(t*1.6),0,-.50+.36*t)))); 
    for i in range(26): rd=random.Random(i); o=ico(.016,mat('#ffe2a4',1),None,sub=1); a,b,c=rd.uniform(-2,2),rd.uniform(-1,2),rd.uniform(-2,3); ANIM.append((o,lambda t,o=o,a=a,b=b,c=c:setattr(o,'location',(a+.1*math.sin(t+c),b,c+.12*t))))
    return lambda t:aim(s.camera,V((0,-8.0+.45*t,.7)),(0,0,.98),43)
def s24():   # a white room, a standing crowd, and he is in it
    s=reset(dict(sun=(-.45,-.35,.8),sunc='#ffe6c0',sunp=1.9,amb_up='#c9c4cc',amb_dn='#a08c84',fog='#fff0d8',fogd=90,sky_top='#f2ead8',sky_hor='#f2ead8',sky_bot='#f2ead8',ao=.4)); W,G,F=mat('#f4efe2'),mat('#dcb04e'),mat('#a9774e'); box((16,14,.1),F,None,(0,2,-.05)); box((16,.2,7),W,None,(0,6.6,3.5))
    for x in (-3.1,3.1):
        box((1.9,.1,4.6),mat('#dfe9ee',.9),None,(x,6.45,2.9)); 
        for sx in (-1,1):
            for k in range(4): tube((x+sx*(.78+.17*k),6.32,.1),(x+sx*(.60+.17*k),6.32,5.1),.10,.09,G,None,6)
        box((2.9,.2,.5),G,None,(x,6.3,5.2))
    for x in (-6.4,-.95,.95,6.4): box((.5,.12,7),mat('#fbf8ee'),None,(x,6.45,3.5))
    box((16,.14,.3),mat('#fbf8ee'),None,(0,6.4,5.9)); box((6,2.2,.28),mat('#8a3e3a'),None,(0,4.9,.14))
    for x in (-1.75,1.75):
        tube((x,5.8,.28),(x,5.8,3.5),.03,.025,G,None,6); ico(.07,G,None,(x,5.8,3.55),1)
        for k in range(5): c=('#b02a30','#efe6d4','#b02a30','#efe6d4','#26396e')[k] if x<0 else ('#26396e','#2f4682','#26396e','#dcb04e','#26396e')[k]; tube((x+(.10*k-.2),5.72,3.35-.03*abs(k-2)),(x+(.05*k-.10),5.70,1.5),.07,.06,mat(c),None,5)
    J=fig('#2c3550','#262e46',CAP,'#d9d5cf',None,'#2c3550',loc=(0,4.5,.28),rot=pi); B_=mat('#7fb4dc'); box((.10,.02,.34),mat('#f4efe6'),J['body'],(0,.135,.36)); 
    for sx in (1,-1): tube((sx*.10,.10,.55),(0,.15,.30),.020,.020,B_,J['body'],4)
    ico(.052,G,J['body'],(0,.165,.255),1,scale=(1,.4,1)); pose(J,armL=.05,armR=.05,foreL=.12,foreR=.12); ANIM.append((J['head'],lambda t:setattr(J['head'],'rotation_euler',(.02,0,.35*math.cos(t*1.3)))))
    a=fig('#3a3f4a','#30343e',SK[0],HR[0],None,'#3a3f4a',loc=(-.78,4.75,.28),rot=pi-.6); reach(a,'L',(-.10,.44,.12)); reach(a,'R',(.16,.36,.05)); rd=random.Random(3)   # someone at his arm
    for r in range(3):
        for i in range(10):
            x=-3.4+i*.75+(.35 if r%2 else 0)
            if abs(x-.02)<.62-.16*r: continue
            c=rd.choice(('#3c4a6a','#5a4a52','#6d6a5e','#7a4a48','#2f3440','#8a7a62')); p=fig(c,'#2f3038',rd.choice(SK+(CAP,)),rd.choice(HR+('#b9b2a8',)),None,c,loc=(x,2.5-r*1.1,0),rot=0,h=rd.uniform(1.62,1.82))
            def cl(t,p=p,q=rd.uniform(0,6),z_=rd.uniform(.30,.40)): w=.055+.055*math.sin(t*21+q); reach(p,'R',(w,.36,z_),(.8,-.2,-.6)); reach(p,'L',(-w,.36,z_),(-.8,-.2,-.6))
            ANIM.append((p['body'],cl)); still(p,'armL','armR','foreL','foreR')
    return lambda t:aim(s.camera,V((-.30+.18*t,-2.7+.50*t,2.30-.02*t)),V((0,4.6,1.55)),43,0)
def s25():   # the same grass, the same weight, from the place he would have stood
    s=lz(); H=h34(); crew(H,4); z=lambda t:.35+.16*math.sin(t*1.9)+.10*t; ANIM.append((H,lambda t:(setattr(H,'location',(0,0,z(t))),setattr(H,'rotation_euler',(.05*math.sin(t*2.2),.02,-pi/2+.03*math.sin(t*1.7))))))
    J=capers(pack=False,rifle=False,bandage=('armL','legR'),parent=H,loc=(.52,-.55,0),rot=-pi/2,h=1.6); kneel(J,.93,-.15); reach(J,'R',(.30,.28,.15)); reach(J,'L',(-.26,.28,.10))
    for i,(y,r,sd,tx) in enumerate(((.12,-pi/2-.9,'R',-.24),(-1.25,-pi/2+.9,'L',.24))):
        m=marine(SK[(i*3)%4],HR[i+1],None if i else '#59643e',False,False,(('armR',),('head',))[i],parent=H,loc=(.34,y,0),rot=r,h=1.55); kneel(m,.93,-.2); bpy.context.view_layer.update(); M=m['body'].matrix_world.inverted()@J['body'].matrix_world; reach(m,sd,M@V((tx,.0,.46)),(1 if sd=='R' else -1,0,-.5)); reach(m,'L' if sd=='R' else 'R',((-.2 if sd=='R' else .2),.28,.1))
    tallgrass(4600,-11,12,-13,12,.8,2,('#6d8852','#7b9660','#5d7848','#93a874'),skip=lambda x,y:abs(x+.6)<.8+.12*(-y) and y<-3.2,wash=lambda t:(0,0,1.4)); rain((0,-3.0,3),(10,2.6,9),420)
    return lambda t:aim(s.camera,V((-1.5+.20*t,-5.2-.80*t,1.75-.05*t))+shake(t,.05,7),V((-.62+.10*t,0,1.98+.16*t)),33,.015)
def s26():
    s=away(); sun_disc(46,1100,.10,.22); H=h34(); crew(H,3); J=capers(pack=False,rifle=False,bandage=('armL','legR'),parent=H,loc=(.62,-.75,0),rot=-pi/2,h=1.6); seat(J,.80); J['root'].location.z=.93-.80; pose(J,legL=1.5,shinL=-1.35,legR=1.45,shinR=-.9,body=.05); reach(J,'R',(.22,.30,.02)); reach(J,'L',(-.22,.30,.02))
    m=marine(SK[0],HR[1],'#59643e',False,False,('head',),parent=H,loc=(.36,-.22,0),rot=-pi/2-.5,h=1.58); kneel(m,.93,-.1); bpy.context.view_layer.update(); M=m['body'].matrix_world.inverted()@J['body'].matrix_world; reach(m,'R',M@V((-.24,-.03,.47)),(1,0,-.5)); reach(m,'L',(-.2,.28,.1))
    ANIM.append((H,lambda t:(setattr(H,'location',(-1.0+.35*t+.9*max(0,t-.6)**2*.6,7+1.0*t+3.4*max(0,t-.6)**2,2.2+.35*t+.5*max(0,t-.6)**2)),setattr(H,'rotation_euler',(-.05-.03*ease((t-.8)/1),.02*math.sin(t*2)-.02,.10-.30*ease((t-.7)/1.6))))))
    return lambda t:aim(s.camera,V((5.6-.35*t,2.2-.75*t,3.9+.05*t)),V((-.2+.35*t+.5*max(0,t-.6)**2,7.0+1.0*t+2.4*max(0,t-.6)**2,4.05+.35*t+.35*max(0,t-.6)**2)),30,.01)
COUNT_SHOTS=()
LABELS=[(0,2.6,['TRUE STORY'],285),(5.45,9.2,['APRIL 3, 1967','NEAR PHU LOC, VIETNAM'],285),(9.7,12.2,['2ND LT. JAMES CAPERS JR.','3D FORCE RECONNAISSANCE COMPANY'],1465),(63.3,65.7,['JUNE 18, 2026','THE WHITE HOUSE'],285),(70.3,73.0,['MAJ. JAMES CAPERS JR.','MEDAL OF HONOR'],1465)]
SOURCE=(70.6,'SOURCE: NATIONAL PURPLE HEART HONOR MISSION')
HITS=[(HIT1,3),(HIT2,2),(HIT3,2)]
FLASHES=[(HIT1,.12)]
INSERTS=[(60.7,62.98,'years',dict(points=[[1967,''],[2010,''],[2026,'59 YEARS']],at=2))]
def _lean(f):   # same picture, about 40% less render time
    def g(): c=f(); lean(); return c
    return g
for _n in T: globals()[_n]=_lean(globals()[_n])
