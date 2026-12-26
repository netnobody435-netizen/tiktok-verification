"""Test reel for the realism layer, never published. Copy its patterns. r1 ruined street, wet, low sun. r2 the same at night. r3 metal, wood, earth by day. r4 woods with sun shafts."""
import random
from lp import *
SLUG='_real'; FPS=30; END=8.0; MIN_LEN=7; PCT=67; REAL=True
VOICE='am_michael'; SPEED=1.08
L=[("r1","This is a test.",.3)]
T={'r1':(0,2.0),'r2':(2.0,4.0),'r3':(4.0,6.0),'r4':(6.0,8.0)}
HITS=[]; INSERTS=[]; COUNT_SHOTS=(); LABELS=[]; SOURCE=(99,''); FLASHES=[]
DUSK=dict(sun=(.22,.90,.30),sunc='#ffb070',sunp=3.4,amb_up='#8f94bc',amb_dn='#6b5a66',fog='#d59a80',fogd=75,sky_top='#58639c',sky_hor='#ffc890',sky_bot='#d59a80',ao=.8,wet=dict(amount=.55,size=5),beams=.4)
NIGHT=dict(sun=(-.45,.35,.70),sunc='#9db8ff',sunp=.55,amb_up='#4a5a86',amb_dn='#2c3248',fog='#26304c',fogd=70,sky_top='#111a34',sky_hor='#33426a',sky_bot='#26304c',ao=.8,wet=dict(amount=.6,size=5),beams=.8)
DAY=dict(sun=(-.55,-.50,.60),sunc='#ffe8c4',sunp=2.9,amb_up='#a4b8dc',amb_dn='#8a745e',fog='#e2d3bd',fogd=260,sky_top='#5b98d2',sky_hor='#f3e4c8',sky_bot='#d9c5a6',ao=.8,wet=dict(amount=.35,size=3.5),beams=.3)
WOOD=dict(sun=(.30,.80,.62),sunc='#ffe0a0',sunp=3.2,amb_up='#8fa8a0',amb_dn='#5d6148',fog='#b9c8a8',fogd=60,sky_top='#9fc0c8',sky_hor='#f0eec8',sky_bot='#b9c8a8',ao=.8,beams=.8,mist=9)
def men(n,y0,gap=2.0,v=1.0):
    for i in range(n):
        J=fig('#6b6a45','#5f5d42',hat='dish',hatcol='#565a3a',loc=(0,0,0)); march(J,lambda t,i=i:((-1.1,1.2)[i%2],y0+i*gap+v*t,0,0),1.0,i*1.7,.42); port(J); rifle(J['body'],(.05,.26,.16),(0,.3,1.0))
def ground(cols=('#6f665e','#7a7068','#645c56'),n=90,a=.05): return terrain(180,n,a,4,cols,(0,60,-.02),3)
def r1():
    s=reset(DUSK); ground(); street(seed=4,ruin=.6); men(4,8)
    return lambda t:aim(s.camera,V((-.7+.15*t,.6+.5*t,1.35)),V((.3,16,3.0)),27)
def r2():
    s=reset(NIGHT); ground(); street(seed=4,ruin=.45,lit=.10); men(3,9)
    lamp((-4.2,17,4.7),'#ffc27a',26,16); ico(.2,mat('#ffd9a0',2.2),None,(-4.2,17,4.7),1); lamp((4.6,24,1.2),'#ff8a3a',40,18,flick=.5,shadow=False); pixel_fx('fire/campfire',(4.6,24,.1),.30,0,(0,-1))
    lamp((1.7,31,1.1),'#fff0cc',60,30,cone=((-.12,-1,-.02),13),shadow=False); ico(.16,mat('#fff4d8',3),None,(1.7,31,1.1),1); box((1.9,3.6,1.7),mat('#4a4f38@metal'),None,(1.0,33.2,1.0))
    return lambda t:aim(s.camera,V((-.7+.15*t,.6+.5*t,1.35)),V((.3,16,3.0)),27)
def r3():
    s=reset(DAY); surface('metal','#6b6a3d'); terrain(200,110,.35,9,('#8a7458','#957e60','#7d694f'),(0,60,-.15),3); litter('stones',2500,(-14,14),(3,40)); litter('tufts',3500,(-16,16),(5,50),skip=lambda x,y:abs(x)<2.6); litter('shells',90,(-2,2),(4,8)); J=sherman()['root']; J.location=(1.0,14,0); J.rotation_euler=(0,0,2.5)
    [box((1.1,.6,.55),mat('#8a6a45@wood'),None,(-2.1+.2*i,8.2+.5*i,.28+.56*i),(0,0,.2*i)) for i in range(2)]; tree((-7,24,0),7,3,('#4b7a3f','#5b8a45')); tree((8,30,0),8,5,('#4b7a3f','#3f6b3a'))
    return lambda t:aim(s.camera,V((-1.6+.4*t,1.5+.3*t,1.5)),V((.3,13,1.5)),32)
def r4():
    s=reset(WOOD); rd=random.Random(5); terrain(160,80,.5,9,('#5f5a3c','#6b6342','#545235'),(0,50,-.3),3); P=[(rd.uniform(-22,22),rd.uniform(6,60)) for _ in range(150)]; P=[p for p in P if abs(p[0])>1.9]
    B=Batch(); [B.tube((x,y,-.3),(x+rd.uniform(-.4,.4),y,12),.22,.10,'#5a4a3c@wood',7) for x,y in P]; B.done(name='trunks'); C=Batch(); [C.blob((x+rd.uniform(-2,2),y+rd.uniform(-2,2),rd.uniform(8,13)),rd.uniform(.7,1.4),rd.choice(('#5a7a3c','#6b8c44','#4a6a36')),rd,.6) for x,y in P for _ in range(7)]; C.done(name='crowns')
    litter('leaves',5000,(-12,12),(2,36),z=lambda x,y:0); litter('tufts',2500,(-16,16),(4,45)); litter('branches',300,(-12,12),(3,30)); men(3,8,2.6)
    return lambda t:aim(s.camera,V((-.6+.3*t,.5+.5*t,1.5)),V((.2,16,3.6)),28)
