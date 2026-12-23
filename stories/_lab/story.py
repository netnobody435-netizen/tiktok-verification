"""Test reel for the toolkit, never published. Copy its patterns. l01: physics + pixelfx blast. l02: data card over a quiet scene."""
import random
from lp import *
SLUG='_lab'; FPS=30; END=6.0; MIN_LEN=5
VOICE='am_michael'; SPEED=1.08
L=[("l01","Then, the roof comes down.",1.3),("l02","Ten men. Three never came home.",.3)]
T={'l01':(0,3.0),'l02':(3.0,6.0)}
HITS=[(1.0,2)]                                   # (time of contact, strength 1 to 3)
INSERTS=[(3.3,5.9,'men',dict(total=10,lost=3,label='CREW OF TEN'))]
COUNT_SHOTS=(); LABELS=[]; SOURCE=(99,''); FLASHES=[(1.0,.1)]
DAY=dict(sun=(-.55,-.5,.6),sunc='#ffe2b8',sunp=2.8,amb_up='#a9c2e8',amb_dn='#8a7a86',fog='#f3cfae',fogd=160,sky_top='#3f86cf',sky_hor='#fbdcb6',sky_bot='#f3cfae',ao=.9)
def l01():
    s=reset(DAY); rd=random.Random(4); terrain(160,40,.12,14,('#b89a6a','#c4a676','#ae9062'),(0,0,-.08),2); B=[]
    W=[mat(c) for c in ('#d8c7a2','#cbb88f','#e0d2b2')]; R=mat('#7a4a35'); w,h=.96,.5
    for k in range(6):                            # block walls, laid like bricks
        z=h/2+k*(h+.012)
        for sx in (-3,3):
            for j in range(5): o=box((.3,w,h),rd.choice(W),None,(sx,-1.96+j*(w+.02),z)); B.append(rigid(o,(.15,w/2,h/2),hold=9))
        for sy in (-2.65,2.65):
            for j in range(6):
                if sy<0 and k<4 and j in (2,3): continue
                o=box((w,.3,h),rd.choice(W),None,(-2.45+j*(w+.02),sy,z)); B.append(rigid(o,(w/2,.15,h/2),hold=9))
    for j in range(7): o=box((6.9,.8,.12),R,None,(0,-2.6+j*.86,6*(h+.012)+.08)); B.append(rigid(o,(3.45,.4,.06),hold=9,density=.6))
    simulate(B,3.0,0,[dict(t=1.0,pos=(1.2,.4,.6),radius=7.5,speed=10)])
    pixel_fx('explosions/big-explosion',(1.2,-.6,.3),.42,t0=1.0,face=(.25,-1),speed=1.35)
    for i,(x,y) in enumerate(((-9,9),(8,12),(12,7),(-13,14))): tree((x,y,0),4.5+i*.4,i,('#4b7a3f','#5b8a45','#3f6b3a'))
    return lambda t:aim(s.camera,V((-3.2+.5*t,-13.5+.4*t,2.4))+shake(t,.55*math.exp(-(t-1)*2.6) if t>1 else .01,13),(0,0,2.9),30,.01)
def l02():
    s=reset({**DAY,'sun':(.6,.3,.35),'sunc':'#ffbd88','sky_top':'#5a5f9c','sky_hor':'#f8b98c','fog':'#eaa985','ao':.35}); terrain(120,40,.15,12,('#8a7a58','#93835f','#7f7050'),(0,0,-.1),5)
    for i in range(5):
        x=-2+i*1.0; box((.09,.09,1.1),mat('#5a4030'),None,(x,0,.55),(0,.03*(i-2),0)); ico(.2,mat('#6b6a3d'),None,(x,0,1.14),2,scale=(1.1,1.2,.75)); ico(.16,mat('#5b5a34'),None,(x,.02,.06),1,.2,seed=i)
    return lambda t:aim(s.camera,(-.6+.25*t,-6.6+.2*t,1.1),(0,0,1.35),34)
