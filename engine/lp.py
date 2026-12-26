"""Low-poly toolkit for Blender (works headless via bpy, or inside Blender / Blender MCP)."""
import bpy, math, random
from mathutils import Vector as V, Matrix, Euler, noise
pi=math.pi
def hexc(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)
LOOK={}; MATS={}; ANIM=[]; _REAL=[0]   # underscore: must not reach the stories through import *. _REAL[0]=1: the realism layer in real.py, set by run.py for stories with REAL=True
def reset(look):
    """look: sun(dir), sunc, sunp, amb_up, amb_dn, fog, fogd, sky_top, sky_hor, sky_bot"""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    LOOK.clear(); LOOK.update(look); MATS.clear(); ANIM.clear()
    s=bpy.context.scene; r=s.render
    r.engine='CYCLES'; c=s.cycles; c.samples=4; c.use_denoising=False; c.use_adaptive_sampling=False
    c.max_bounces=0; c.transparent_max_bounces=6; c.pixel_filter_type='BLACKMAN_HARRIS'
    r.resolution_x=1080; r.resolution_y=1920; r.fps=30; r.use_persistent_data=True
    s.view_settings.view_transform='Standard'
    r.image_settings.file_format='JPEG'; r.image_settings.quality=96; r.dither_intensity=0
    w=bpy.data.worlds.new('sky'); s.world=w; w.use_nodes=True; n=w.node_tree.nodes; l=w.node_tree.links; n.clear()
    o=n.new('ShaderNodeOutputWorld'); bg=n.new('ShaderNodeBackground'); g=n.new('ShaderNodeTexCoord'); sp=n.new('ShaderNodeSeparateXYZ'); cr=n.new('ShaderNodeValToRGB'); mp=n.new('ShaderNodeMapRange')
    mp.inputs[1].default_value=-.6; mp.inputs[2].default_value=.55
    e=cr.color_ramp.elements; e[0].position=0; e[0].color=(*hexc(look['sky_bot']),1); e[1].position=1; e[1].color=(*hexc(look['sky_top']),1)
    m=e.new(.52); m.color=(*hexc(look['sky_hor']),1)
    l.new(g.outputs['Generated'],sp.inputs[0]); l.new(sp.outputs[2],mp.inputs[0]); l.new(mp.outputs[0],cr.inputs[0]); l.new(cr.outputs[0],bg.inputs[0]); l.new(bg.outputs[0],o.inputs[0])
    w.cycles.sampling_method='NONE'
    for a in ('diffuse','glossy','transmission','scatter'): setattr(w.cycles_visibility,a,False)
    d=bpy.data.lights.new('sun','SUN'); d.energy=look.get('sunp',3.2); d.color=hexc(look['sunc']); d.angle=0
    so=bpy.data.objects.new('sun',d); s.collection.objects.link(so); so.rotation_mode='QUATERNION'
    so.rotation_quaternion=V(look['sun']).to_track_quat('Z','Y')
    cd=bpy.data.cameras.new('cam'); co=bpy.data.objects.new('cam',cd); s.collection.objects.link(co); s.camera=co; cd.clip_end=20000; cd.clip_start=.05
    return s
def rim_group():
    g=bpy.data.node_groups.get('rim')
    if not g:
        g=bpy.data.node_groups.new('rim','ShaderNodeTree'); g.interface.new_socket('v',in_out='OUTPUT',socket_type='NodeSocketFloat')
        v=g.nodes.new('ShaderNodeValue'); v.outputs[0].default_value=LOOK['rim'].get('p',1); o=g.nodes.new('NodeGroupOutput'); g.links.new(v.outputs[0],o.inputs[0])
    return g
def rim_socket(): return [n for n in rim_group().nodes if n.type=='VALUE'][0].outputs[0]
def mat(col,emit=0,alpha=1,fog=True):
    k=(col,emit,alpha,fog)
    if k in MATS: return MATS[k]
    m=bpy.data.materials.new(f'lp_{col}'); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; n.clear()
    m.diffuse_color=(*hexc(col),1)
    out=n.new('ShaderNodeOutputMaterial'); c=hexc(col)
    if emit:
        e=n.new('ShaderNodeEmission'); e.inputs[0].default_value=(*c,1); e.inputs[1].default_value=emit; sh=e
    else:
        d=n.new('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value=(*c,1)
        g=n.new('ShaderNodeNewGeometry'); s=n.new('ShaderNodeSeparateXYZ'); mr=n.new('ShaderNodeMapRange'); mr.inputs[1].default_value=-1
        up,dn=hexc(LOOK['amb_up']),hexc(LOOK['amb_dn'])
        mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'
        mx.inputs[6].default_value=(*[a*b for a,b in zip(dn,c)],1); mx.inputs[7].default_value=(*[a*b for a,b in zip(up,c)],1)
        e=n.new('ShaderNodeEmission'); ad=n.new('ShaderNodeAddShader')
        l.new(g.outputs['Normal'],s.inputs[0]); l.new(s.outputs[2],mr.inputs[0]); l.new(mr.outputs[0],mx.inputs[0]); l.new(mx.outputs[2],e.inputs[0])
        l.new(d.outputs[0],ad.inputs[0]); l.new(e.outputs[0],ad.inputs[1]); sh=ad
        if LOOK.get('ao'):   # soft contact shadow in the ambient light. LOOK['ao'] = reach in metres
            ao=n.new('ShaderNodeAmbientOcclusion'); ao.samples=4; ao.inputs['Distance'].default_value=LOOK['ao']
            am=n.new('ShaderNodeMapRange'); am.inputs[3].default_value=LOOK.get('ao_dark',.35); l.new(ao.outputs['AO'],am.inputs[0]); l.new(am.outputs[0],e.inputs[1])
        rim=LOOK.get('rim')
        if rim and (not rim.get('only') or col in rim['only']):
            vm=n.new('ShaderNodeVectorMath'); vm.operation='DOT_PRODUCT'; vm.inputs[1].default_value=V(rim['dir']).normalized(); l.new(g.outputs['Normal'],vm.inputs[0])
            gr=n.new('ShaderNodeGroup'); gr.node_tree=rim_group(); mm=n.new('ShaderNodeMath'); mm.operation='MULTIPLY'; mm.use_clamp=False
            cl=n.new('ShaderNodeMath'); cl.operation='MAXIMUM'; cl.inputs[1].default_value=0; l.new(vm.outputs['Value'],cl.inputs[0]); l.new(cl.outputs[0],mm.inputs[0]); l.new(gr.outputs[0],mm.inputs[1])
            re=n.new('ShaderNodeEmission'); re.inputs[0].default_value=(*[x*y for x,y in zip(c,hexc(rim['col']))],1); l.new(mm.outputs[0],re.inputs[1])
            a2=n.new('ShaderNodeAddShader'); l.new(sh.outputs[0],a2.inputs[0]); l.new(re.outputs[0],a2.inputs[1]); sh=a2
    last=sh
    if fog and LOOK.get('fogd'):
        cam=n.new('ShaderNodeCameraData'); a=n.new('ShaderNodeMath'); a.operation='DIVIDE'; a.inputs[1].default_value=-LOOK['fogd']*(3 if emit else 1)
        x=n.new('ShaderNodeMath'); x.operation='EXPONENT'; f=n.new('ShaderNodeEmission'); f.inputs[0].default_value=(*hexc(LOOK['fog']),1); mi=n.new('ShaderNodeMixShader')
        l.new(cam.outputs['View Distance'],a.inputs[0]); l.new(a.outputs[0],x.inputs[0]); l.new(x.outputs[0],mi.inputs[0]); l.new(f.outputs[0],mi.inputs[1]); l.new(last.outputs[0],mi.inputs[2]); last=mi
    if alpha<1:
        t=n.new('ShaderNodeBsdfTransparent'); mi=n.new('ShaderNodeMixShader'); mi.inputs[0].default_value=alpha
        l.new(t.outputs[0],mi.inputs[1]); l.new(last.outputs[0],mi.inputs[2]); last=mi
    l.new(last.outputs[0],out.inputs[0]); m.cycles.emission_sampling='NONE'; MATS[k]=m; return m
def obj(name,vs,fs,mats,mi=None,parent=None,loc=(0,0,0),rot=(0,0,0)):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in vs],[],fs); 
    if not isinstance(mats,(list,tuple)): mats=[mats]
    for m in mats: me.materials.append(m)
    me.update()
    import bmesh; b=bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(me); b.free()
    if callable(mi):
        for p in me.polygons: p.material_index=mi(p)
    elif mi: 
        for p,i in zip(me.polygons,mi): p.material_index=i
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); o.parent=parent; o.location=loc; o.rotation_euler=rot; return o
def empty(name='e',parent=None,loc=(0,0,0),rot=(0,0,0)):
    o=bpy.data.objects.new(name,None); bpy.context.scene.collection.objects.link(o); o.parent=parent; o.location=loc; o.rotation_euler=rot; o.empty_display_size=.5; return o
def box(sz,m,parent=None,loc=(0,0,0),rot=(0,0,0),taper=1,name='box'):
    x,y,z=[a/2 for a in sz]; t=taper
    vs=[(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x*t,-y*t,z),(x*t,-y*t,z),(x*t,y*t,z),(-x*t,y*t,z)]
    return obj(name,vs,[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,None,parent,loc,rot)
def tube(a,b,r0,r1,m,parent=None,n=6,name='tube'):
    a,b=V(a),V(b); q=(b-a).to_track_quat('Z','Y'); vs=[]
    for p,r in ((a,r0),(b,r1)):
        for i in range(n): vs.append(p+q@V((r*math.cos(2*pi*i/n),r*math.sin(2*pi*i/n),0)))
    fs=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n)),tuple(range(n,2*n))]
    return obj(name,vs,fs,m,None,parent)
def ico(r,m,parent=None,loc=(0,0,0),sub=1,jit=0,scale=(1,1,1),seed=0,name='ico',mi=None):
    import bmesh; b=bmesh.new(); bmesh.ops.create_icosphere(b,subdivisions=sub,radius=r); rd=random.Random(seed)
    b.verts.ensure_lookup_table()
    vs=[V([c*s for c,s in zip(v.co*(1+rd.uniform(-jit,jit)),scale)]) for v in b.verts]; fs=[tuple(v.index for v in f.verts) for f in b.faces]; b.free()
    return obj(name,vs,fs,m,mi,parent,loc)
def loft(rings,m,mi=None,parent=None,name='loft',loc=(0,0,0)):
    n=len(rings[0]); vs=[p for r in rings for p in r]; fs=[]
    for k in range(len(rings)-1):
        for i in range(n): fs.append((k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i))
    fs+= [tuple(range(n)),tuple(range((len(rings)-1)*n,len(rings)*n))]
    return obj(name,vs,fs,m,mi,parent,loc)
def ring(y,w,h,zc=0,n=8):
    return [(w*math.copysign(abs(math.cos(a))**.75,math.cos(a)),y,zc+h*math.copysign(abs(math.sin(a))**.75,math.sin(a))) for a in [2*pi*(i+.5)/n for i in range(n)]]
def roundel_us(parent,loc,nrm,r,upv=(0,1,0)):
    e=empty('insignia',parent,loc); z=V(nrm).normalized(); y=(V(upv)-z*V(upv).dot(z)).normalized(); x=y.cross(z)
    e.rotation_euler=Matrix((x,y,z)).transposed().to_euler()
    B,W=mat('#1d3158'),mat('#f2efe4')
    def poly(p,zz,m): obj('ins',[(a,b,zz) for a,b in p],[tuple(range(len(p)))],m,None,e)
    poly([(-2.0*r,-.33*r),(2.0*r,-.33*r),(2.0*r,.33*r),(-2.0*r,.33*r)],.0,B)
    poly([(-1.88*r,-.22*r),(1.88*r,-.22*r),(1.88*r,.22*r),(-1.88*r,.22*r)],.012,W)
    poly([(r*math.cos(2*pi*i/16),r*math.sin(2*pi*i/16)) for i in range(16)],.024,B)
    st=[((r*.95 if i%2==0 else r*.38)*math.sin(pi*i/5),(r*.95 if i%2==0 else r*.38)*math.cos(pi*i/5)) for i in range(10)]
    vs=[(0,0,.036)]+[(a,b,.036) for a,b in st]; obj('star',vs,[(0,i+1,(i+1)%10+1) for i in range(10)],W,None,e)
def disc(parent,loc,nrm,r,m,n=12):
    q=V(nrm).to_track_quat('Z','Y'); return obj('disc',[V(loc)+q@V((r*math.cos(2*pi*i/n),r*math.sin(2*pi*i/n),0)) for i in range(n)],[tuple(range(n))],m,None,parent)
def wing(sx,x0,x1,c0,c1,y0,y1,z0,z1,t0,t1,mats,parent):
    def sec(x,c,yc,z,t): return [(x,yc+c*.5,z),(x,yc+c*.2,z+t*.6),(x,yc-c*.5,z+.02),(x,yc+c*.2,z-t*.4)]
    return loft([sec(sx*x0,c0,y0,z0,t0),sec(sx*(x0+x1)/2,(c0+c1)/2,(y0+y1)/2,(z0+z1)/2,(t0+t1)/2),sec(sx*x1,c1,y1,z1,t1)],mats,lambda p:0 if p.normal.z>-.1 else 1,parent,'wing')
def prop(parent,loc,r,blades=3):
    e=empty('prop',parent,loc); D=mat('#24262a'); 
    for i in range(blades):
        a=2*pi*i/blades; c,s=math.cos(a),math.sin(a)
        w=.17*r
        obj('blade',[(-w*s,0,w*c),(w*s,.05,-w*c),(r*c+w*.6*s,.05,r*s-w*.6*c),(r*c-w*.6*s,0,r*s+w*.6*c)],[(0,1,2,3)],D,None,e)
    obj('hub',[(.12*r*math.cos(a),0,.12*r*math.sin(a)) for a in [i*pi/3 for i in range(6)]]+[(0,.3*r,0)],[(i,(i+1)%6,6) for i in range(6)],D,None,e)
    ph=random.random()*6
    ANIM.append((e,lambda t:setattr(e,'rotation_euler',(0,ph+t*47,0)))); return e
def b24(name='B24',detail=True):
    root=empty(name); OD,GR,DK=mat('#6b6a3d'),mat('#8f969b'),mat('#3a3c30'); GL=mat('#9fc6d8'); 
    st=[(10.4,.45,.5,-.1),(9.7,.95,1.05,-.05),(8.0,1.12,1.45,0),(6.6,1.15,1.55,.05),(2,1.2,1.6,0),(-3.5,1.15,1.55,0),(-7.2,.85,1.15,.25),(-9.6,.6,.85,.45),(-10.6,.35,.5,.5)]
    def fm(p):
        if p.center.y>8.0 and p.center.z>-.6 and p.center.y<10.35: return 2
        if p.center.y<-9.7: return 2
        return 0 if p.normal.z>-.45 else 1
    loft([ring(*s) for s in st],[OD,GR,GL],fm,root,'fuselage')
    # cockpit greenhouse
    loft([[(-.95,7.6,1.25),(.95,7.6,1.25),(.75,7.5,1.3),(-.75,7.5,1.3)],[(-1.0,6.9,1.3),(1.0,6.9,1.3),(.7,6.7,2.05),(-.7,6.7,2.05)],[(-1.0,5.3,1.4),(1.0,5.3,1.4),(.7,5.5,2.05),(-.7,5.5,2.05)]],[GL,OD],lambda p:1 if p.normal.z>.8 or p.normal.y<-.3 else 0,root,'cockpit')
    ico(.62,GL,root,(0,4.3,1.75),1); tube((0,4.6,2.1),(0,6,2.25),.05,.05,DK,root,4)
    wings={}
    for sx,nm in ((1,'R'),(-1,'L')):
        w=empty('wing_'+nm,root,(sx*1.0,1.6,1.25)); wings[nm]=w
        wing(sx,-.4,15.8,4.4,1.7,0,-.1,0,.55,.75,.22,[OD,GR],w)
        for x in (3.6,7.6):
            z=.02+x*.03
            loft([[(sx*x+a,y,z+b) for a,_,b in ring(0,rr,rr)] for y,rr in ((3.1,.45),(3.0,.72),(1.6,.72),(-.6,.3))],[OD,GR,DK],lambda p:2 if p.normal.y>.9 else (0 if p.normal.z>-.3 else 1),w,'nacelle')
            prop(w,(sx*x,3.2,z),1.8)
        if nm=='L': roundel_us(w,(-11.6,-.1,.62),(-.03,.1,1),1.0)
        if nm=='R': roundel_us(w,(11.6,-.1,.25),(0,-.05,-1),1.0)
    # tail
    for sx in (1,-1):
        wing(sx,0,3.9,2.5,2.0,-9.0,-9.0,.95,1.0,.3,.2,[OD,GR],root)
        o=[(sx*3.95+d,-9.1+1.45*math.cos(a),1.15+1.95*math.sin(a)) for d in (-.09,.09) for a in [2*pi*(i+.5)/8 for i in range(8)]]
        loft([o[:8],o[8:]],OD,None,root,'fin')
        W=mat('#e9e4d2'); obj('finmark',[(sx*4.05,-9.1+a,1.15+b) for a,b in ((-.95,-.25),(.95,-.25),(.95,.35),(-.95,.35))],[(0,1,2,3)],W,None,root)
        roundel_us(root,(sx*1.13,-4.4,.15),(sx,0,.0),.72,(0,0,1))
        box((.08,1.5,.7),DK,root,(sx*1.12,-1.6,.35))
        tube((sx*1.1,-1.6,.4),(sx*2.3,-2.2,.3),.05,.05,DK,root,4)
    for x in (-.25,.25): tube((x,-10.5,.6),(x,-12,.75),.05,.05,DK,root,4)
    root['L']=0; return root,wings
def zero(name='Zero',top='#4d6b4b',bot='#b9bdb0'):   # 1941 carrier Zeros were pale grey all over: zero(top='#b4b6a4',bot='#c2c4b4')
    r=empty(name); G,L,R,D,GL=mat(top),mat(bot),mat('#c0241c'),mat('#22252a'),mat('#a9cfdd')
    loft([ring(*s) for s in ((3.3,.5,.5),(3.0,.66,.66),(1.4,.62,.7),(-1.5,.42,.55,.05),(-4.8,.12,.18,.2))],[G,L,D],lambda p:2 if p.center.y>1.9 else (0 if p.normal.z>-.3 else 1),r)
    loft([ring(1.2,.2,.05,.68,6),ring(.5,.36,.35,.8,6),ring(-.9,.34,.32,.75,6),ring(-2,.1,.05,.6,6)],GL,None,r)
    for sx in (1,-1):
        w=wing(sx,.2,5.9,2.5,1.1,.7,.45,-.35,.1,.3,.1,[G,L],r); disc(r,(sx*4.1,.5,.13),(-.07*sx,.06,1),.62,R); disc(r,(sx*4.1,.5,-.17),(0,0,-1),.62,R)
        wing(sx,0,1.9,1.1,.6,-4.2,-4.3,.25,.3,.12,.06,[G,L],r); disc(r,(sx*.44,-1.7,.1),(sx,-.1,0),.33,R)
    obj('fin',[(0,-3.6,.4),(0,-5,.3),(0,-5.1,1.5),(0,-4.5,1.6),(.06,-4.3,.4)],[(0,1,2,3),(0,4,2,3)],G,None,r)
    prop(r,(0,3.4,0),1.45); return r
class Trail:
    """fire+smoke as recycled faceted puffs, in the parent's space."""
    def __init__(s,parent,loc,n_f=22,n_s=34,size=1,speed=26,dirv=(0,-1,.12),seed=1,on=lambda t:1,smoke='#2d2a2c',seglen=1.6):
        rd=random.Random(seed); s.p=[]; F=[mat('#fff0a0',1.15),mat('#ffb52e',1.1),mat('#ff7a1a',1.05),mat('#e2401a',1.0)]; S=[mat(smoke),mat('#48423f')]
        for i in range(n_f+n_s):
            f=i<n_f; life=(rd.uniform(.22,.42) if f else rd.uniform(.9,1.5)*seglen/1.6); m=F[min(3,int(rd.random()*4))] if f else S[i%2]
            o=ico(1,m,parent,sub=1,jit=.18,seed=i+seed*99,name='fire' if f else 'smoke'); o.visible_shadow=False
            ph=rd.random(); off=V((rd.uniform(-1,1),0,rd.uniform(-1,1))); sp=rd.uniform(.8,1.2); rr=rd.uniform(-4,4)
            def fn(t,o=o,f=f,life=life,ph=ph,off=off,sp=sp,rr=rr):
                k=on(t); a=((t/life+ph)%1); age=a*life
                p=V(loc)+V(dirv)*speed*sp*age+off*size*(.25+ (1.0 if f else 2.6)*a)
                if f: sc=size*(.35+1.1*math.sin(pi*min(1,a*1.15+.12)))*.72
                else: sc=size*(.5+2.3*a)*(1 if a<.75 else (1-a)/.25)
                o.location=p; o.scale=[max(.001,sc*k)]*3; o.rotation_euler=(rr*age,rr*age*.7,0)
            ANIM.append((o,fn))
def cloud(r,seed,parent=None,loc=(0,0,0),m=None,n=6,flat=.6):
    rd=random.Random(seed); e=empty('cloud',parent,loc); m=m or mat('#fff7ee')
    for i in range(n):
        a=rd.uniform(-1,1); ico(r*rd.uniform(.38,.62)*(1.1-.5*abs(a)),m,e,(a*r*1.1,rd.uniform(-.4,.4)*r,rd.uniform(-.08,.28)*r),2,.07,(1.15,1,flat+.15),seed*31+i)
    return e
def terrain(size,n,amp,scale,cols,loc=(0,0,0),seed=0,river=None,parent=None,name='terrain'):
    vs=[];fs=[];rd=random.Random(seed)
    for j in range(n+1):
        for i in range(n+1):
            x=(i/n-.5)*size+rd.uniform(-.3,.3)*size/n; y=(j/n-.5)*size+rd.uniform(-.3,.3)*size/n
            z=amp*(noise.fractal(V((x/scale+seed,y/scale,seed*.7)),1,2,3))
            if river: d=abs(x-river(y)); z=(z+amp*.35)*min(1,(d/(size*.07)))**.8 if d<size*.07 else z+amp*.35; z=max(z,0) if d<size*.016 else z
            vs.append((x,y,z))
    for j in range(n):
        for i in range(n):
            a=j*(n+1)+i; q=(a,a+1,a+n+2,a+n+1); fs+= [(q[0],q[1],q[2]),(q[0],q[2],q[3])] if (i+j)%2 else [(q[0],q[1],q[3]),(q[1],q[2],q[3])]
    ms=[mat(c) for c in cols]
    def mi(p):
        if river and abs(p.center.x-river(p.center.y))<size*.017: return len(ms)-1
        k=len(ms)-(2 if river else 1); return max(0,min(k,int((noise.noise(p.center/scale*3)+.5+rd.uniform(-.25,.25))*(k+1))))
    return obj(name,vs,fs,ms,mi,parent,loc)
def chute(parent=None):
    """returns (root, canopy_empty). figure at origin, canopy above."""
    r=empty('jumper',parent); c=empty('canopy',r,(0,0,.6)); W1,W2=mat('#f6f1e2'),mat('#d9cfb6'); n=10; R=3.1
    prof=[(0,2.05+3.6),(.55*R,1.65+3.6),(.88*R,.9+3.6),(R,0+3.6)]
    vs=[(0,0,prof[0][1])]; fs=[];mi=[]
    for k in range(1,4):
        for i in range(n): a=2*pi*i/n; vs.append((prof[k][0]*math.cos(a),prof[k][0]*math.sin(a),prof[k][1]))
    for i in range(n): fs.append((0,1+i,1+(i+1)%n)); mi.append(i%2)
    for k in range(2):
        for i in range(n): b=1+k*n; fs.append((b+i,b+n+i,b+n+(i+1)%n,b+(i+1)%n)); mi.append(i%2)
    obj('canopy',vs,fs,[W1,W2],mi,c)
    for i in range(0,n): a=2*pi*i/n; tube((0,0,.1),(R*math.cos(a),R*math.sin(a),3.6),.022,.022,mat('#8b8169'),c,3)
    J,P,S=mat('#6e4a2c'),mat('#7d7750'),mat('#d9a27c')
    box((.55,.35,.8),J,r,(0,0,.1),taper=1.15); ico(.24,S,r,(0,0,.72),1); ico(.26,mat('#4a321f'),r,(0,-.03,.79),1,scale=(1,1,.8))
    for sx in (1,-1):
        tube((sx*.17,0,-.3),(sx*.22,.12,-.85),.15,.12,P,r,5); tube((sx*.22,.12,-.85),(sx*.22,-.05,-1.35),.12,.1,P,r,5); tube((sx*.33,0,.42),(sx*.2,.0,1.0),.1,.08,J,r,5)
    return r,c
def person(coat,pants,skin,hair,h=1.75,skirt=None,preg=False,cap=None,parent=None,loc=(0,0,0),rot=0):
    """standing figure facing +Y"""
    r=empty('person',parent,loc,(0,0,rot)); k=h/1.75; r.scale=(k,k,k); C,P,S,H=mat(coat),mat(pants),mat(skin),mat(hair)
    if skirt:
        loft([ring_z(.62,.27,.24),ring_z(1.0,.19,.15)],mat(skirt),None,r); 
        for sx in (1,-1): tube((sx*.1,0,.65),(sx*.1,0,.06),.065,.05,S,r,5)
    else:
        for sx in (1,-1): tube((sx*.11,0,.95),(sx*.12,0,.06),.11,.08,P,r,6)
    for sx in (1,-1): box((.11,.26,.09),mat('#2b211c'),r,(sx*.12,.05,.045))
    loft([ring_z(.92,.2,.14),ring_z(1.2,.2,.15),ring_z(1.42,.24,.13),ring_z(1.5,.1,.08)],C,None,r)
    if preg: ico(.21,mat(skirt or coat),r,(0,.13,1.06),2,scale=(.95,.95,1))
    tube((0,0,1.46),(0,.01,1.58),.06,.06,S,r,6); ico(.135,S,r,(0,.015,1.66),2,scale=(.9,1,1.1)); ico(.15,H,r,(0,-.025,1.71),2,scale=(.98,1,1))
    if cap: loft([ring_z(1.73,.16,.17),ring_z(1.78,.19,.2),ring_z(1.84,.17,.18)],mat(cap),None,r); box((.2,.12,.015),mat('#1c1a18'),r,(0,.19,1.735),(-.2,0,0))
    return r
def ring_z(z,w,d,n=8): return [(w*math.cos(2*pi*(i+.5)/n),d*math.sin(2*pi*(i+.5)/n),z) for i in range(n)]
def arm(r,a,b,c,m,skin): tube(a,b,.06,.052,m,r,6); tube(b,c,.052,.042,m,r,6); ico(.05,skin,r,c,1)
def tree(loc,h,seed,cols,parent=None,cone=False):
    rd=random.Random(seed); e=empty('tree',parent,loc); tube((0,0,0),(0,0,h*.5),h*.045,h*.03,mat('#4a3526'),e,5)
    for i in range(3 if cone else 5):
        if cone: loft([ring_z(h*(.25+.22*i),h*(.24-.055*i),h*(.24-.055*i),7),ring_z(h*(.6+.2*i),.01,.01,7)],mat(cols[i%len(cols)]),None,e)
        else: ico(h*rd.uniform(.17,.26),mat(rd.choice(cols)),e,(rd.uniform(-.2,.2)*h,rd.uniform(-.2,.2)*h,h*rd.uniform(.5,.85)),1,.12,seed=seed+i)
    return e
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def out(x): x=max(0,min(1,x)); return 1-(1-x)**3
def lerp(a,b,k): return V(a)*(1-k)+V(b)*k
def shake(t,a,f=9): return V((noise.noise(V((t*f,1.3,0))),noise.noise(V((t*f,7.7,3))),noise.noise(V((t*f,4.1,9)))))*a
def aim(cam,loc,tgt,lens=35,roll=0):
    cam.location=loc; q=(V(tgt)-V(loc)).to_track_quat('-Z','Y'); cam.rotation_mode='QUATERNION'
    cam.rotation_quaternion=q@Euler((0,0,roll)).to_quaternion(); cam.data.lens=lens

# ---- bakes: react-three-rapier's physics engine and pixelfx's hand-timed effects, played back as facets
import subprocess,json,hashlib,os
_E=os.path.dirname(os.path.abspath(__file__)); _C=os.path.join(os.path.dirname(_E),'work','bakes')
def _bake(script,args=(),stdin=''):
    k=hashlib.sha1((script+repr(args)+stdin).encode()+open(f'{_E}/{script}','rb').read()).hexdigest()[:16]; p=f'{_C}/{k}.json'
    if not os.path.exists(p):
        os.makedirs(_C,exist_ok=True); r=subprocess.run(['node',f'{_E}/{script}',*map(str,args)],input=stdin,capture_output=True,text=True)
        if r.returncode: raise RuntimeError(f'{script}: {r.stderr[-600:]}  (run engine/setup.sh first?)')
        open(p+f'.{os.getpid()}','w').write(r.stdout); os.replace(p+f'.{os.getpid()}',p)
    return json.load(open(p))
def rigid(o,half,vel=(0,0,0),spin=(0,0,0),hold=0,fixed=False,density=1,bounce=.15,friction=.8,drag=.05,ball=False):
    """describe one object for simulate(). half = half sizes of its box. hold = seconds it stays put unless a blast hits it"""
    return dict(o=o,half=list(half),vel=list(vel),spin=list(spin),hold=hold,fixed=fixed,density=density,bounce=bounce,friction=friction,drag=drag,ball=ball)
def simulate(bodies,dur,ground=0,blasts=(),gravity=-9.8,fps=60):
    """real collisions: things fall, stack, knock each other over. blasts=[dict(t,pos,radius,speed)]. Objects need no parent.
    Pieces that overlap at the start fly apart: leave 1 to 2 cm between them."""
    B=[]
    for b in bodies:
        o=b['o']; q=o.rotation_quaternion if o.rotation_mode=='QUATERNION' else o.rotation_euler.to_quaternion(); B.append({**{k:v for k,v in b.items() if k!='o'},'pos':[round(x,5) for x in o.location],'rot':[round(x,6) for x in q]})
    from mathutils import Quaternion as Q
    F=_bake('phys_bake.mjs',(),json.dumps(dict(fps=fps,frames=int(dur*fps)+2,gravity=gravity,ground=ground,bodies=B,blasts=[dict(b,pos=list(b['pos'])) for b in blasts])))
    for i,b in enumerate(bodies):
        if b['fixed']: continue
        o=b['o']; o.rotation_mode='QUATERNION'
        def fn(t,o=o,i=i):
            x=max(0,min(len(F)-1.001,t*fps)); k=int(x); u=x-k; a,c=F[k][i],F[k+1][i]; o.location=V(a[:3]).lerp(V(c[:3]),u); o.rotation_quaternion=Q(a[3:]).slerp(Q(c[3:]),u)
        ANIM.append((o,fn))
def pixel_fx(name,loc,size,t0=0,face=(0,-1),cell=11,speed=1,cols=7,glow=1.1,depth=.5,parent=None,opts=None,heat=260):
    """a pixelfx effect rebuilt as faceted puffs. name like 'explosions/big-explosion' (list: node ~/.warstory/pixelfx/tools/list.mjs <word>).
    size = metres per cell. face = ground direction toward the camera. Only fire, smoke, dirt, water and weather: no game magic or UI."""
    D=_bake('fx_bake.mjs',(name,cell,30,cols,json.dumps(opts or {}))); fy=V((face[0],face[1],0)).normalized(); rt=V((-fy.y,fy.x,0)); pools=[]
    def rgb(c): return [int(c[i:i+2],16) for i in (1,3,5)]
    def hot(c): r,g,b=rgb(c); return r>120 and r-b>48
    fire=('#e2401a','#ff7a1a','#ffb52e','#fff0a0')   # the averaged cells come out muddy: put fire back on this look's own ramp
    for k,c in enumerate(D['palette']):
        n=max(sum(q[2]==k for q in f) for f in D['frames']); h=hot(c)
        if h: c=fire[min(3,max(0,int((sum(rgb(c))-heat)/75)))]
        m=mat(c,glow) if h else mat(c); P=[]
        for i in range(n):
            o=ico(1,m,parent,sub=1,jit=.2,seed=i*13+k); o.visible_shadow=not h; P.append(o)
        pools.append(P)
    st={}
    def fn(t):
        i=int((t-t0)*30*speed); 
        if st.get('i')==i: return
        st['i']=i; use=[0]*len(pools); f=D['frames'][i] if 0<=i<len(D['frames']) else []
        for x,z,k,cv in f:
            o=pools[k][use[k]]; use[k]+=1; h=V((x*.73,z*.61,k)); a,b,c=noise.noise(h),noise.noise(h+V((9,2,4))),noise.noise(h+V((3,8,1)))
            o.location=V(loc)+rt*(x+a*.5)*size+V((0,0,(z+b*.5)*size))+fy*(c*2*depth*size*3); o.scale=(size*(.5+.42*cv+.2*a),)*3; o.rotation_euler=(a*6,b*6,c*6)
        for P,u in zip(pools,use):
            for o in P[u:]: o.scale=(.0001,)*3
    every=[o for P in pools for o in P]
    for j,o in enumerate(every): ANIM.append((o,fn if j==0 else (lambda t:None)))

# ---- added with Pirga: people with joints, a portrait bust, 1941 barracks, dive bomber, waving flag
def quads(Q,m,parent=None,name='quads'):
    """many flat rectangles as one mesh. Q=[(centre, half vector a, half vector b)]"""
    vs=[];fs=[]
    for c,a,b in Q:
        c,a,b=V(c),V(a),V(b); k=len(vs); vs+=[c-a-b,c+a-b,c+a+b,c-a+b]; fs.append((k,k+1,k+2,k+3))
    return obj(name,vs,fs,m,None,parent)
def hat_on(hd,kind,z=0,k=1.0,col=None):
    """kind: dish (M1917 helmet), campaign, garrison, service. hd = head empty, z = crown line height, k = head half width / .135"""
    r=lambda zz,w,d,n=10:[(x*k,y*k,z+zz*k) for x,y,_ in ring_z(0,w,d,n)]
    if kind=='dish': loft([r(-.02,.27,.3,12),r(.02,.24,.27,12),r(.045,.165,.185,12),r(.12,.13,.15,12),r(.16,.06,.07,12)],mat(col or '#565a3a'),None,hd)
    if kind=='campaign': c=mat(col or '#8a7448'); loft([r(-.012,.29,.31,12),r(.008,.29,.31,12)],c,None,hd); loft([r(.0,.15,.17),r(.1,.135,.155),r(.24,.03,.04)],c,None,hd); loft([r(.005,.156,.176),r(.035,.153,.173)],mat('#4a3a22'),None,hd)
    if kind=='garrison':
        c=mat(col or '#b39a66'); vs=[(-.142,-.17,0),(.142,-.17,0),(.142,.17,0),(-.142,.17,0),(0,-.18,.115),(0,.175,.095)]
        obj('cap',[(x*k,y*k,z+zz*k) for x,y,zz in vs],[(0,1,2,3),(0,1,4),(2,3,5),(1,2,5,4),(3,0,4,5)],c,None,hd)
        for sx in (1,-1): obj('fold',[(x*k,y*k,z+zz*k) for x,y,zz in ((sx*.15,-.175,-.012),(sx*.15,.178,-.012),(sx*.118,.178,.07),(sx*.118,-.178,.095))],[(0,1,2,3)],mat('#9c8452' if not col else col),None,hd)
    if kind=='fedora': c=mat(col or '#4a4038'); loft([r(-.012,.235,.26,12),r(.006,.235,.26,12)],c,None,hd); loft([r(.0,.15,.17),r(.09,.14,.16),r(.13,.09,.12)],c,None,hd); loft([r(.002,.155,.175),r(.03,.153,.173)],mat('#221d1c'),None,hd)
    if kind=='service':
        c=mat(col or '#6a6238'); loft([r(-.01,.152,.17),r(.05,.156,.174)],c,None,hd); loft([r(.05,.158,.176),r(.09,.2,.22),r(.13,.19,.205),r(.145,.1,.11)],c,None,hd)
        box((.24*k,.13*k,.014),mat('#15131a'),hd,(0,.2*k,z-.01*k),(-.3,0,0)); ico(.028*k,mat('#e0b048',.7),hd,(0,.187*k,z+.075*k),1)
def fig(shirt='#b39a66',pants='#a68e5c',skin='#d9a27c',hair='#3b2a1c',hat=None,hatcol=None,parent=None,loc=(0,0,0),rot=0,h=1.75):
    """jointed person facing +Y. Returns joints: root body head armL armR foreL foreR legL legR shinL shinR (empties: rotate about X).
    + swings a limb forward, forearms bend with +, shins bend with -, the body leans forward with -."""
    J={}; k=h/1.75; r=J['root']=empty('fig',parent,loc,(0,0,rot)); r.scale=(k,)*3; C,P,S,H,B=mat(shirt),mat(pants),mat(skin),mat(hair),mat('#3a2a1e')
    b=J['body']=empty('body',r,(0,0,.95)); loft([ring_z(-.04,.18,.13),ring_z(.25,.2,.14),ring_z(.47,.24,.13),ring_z(.55,.1,.08)],C,None,b); loft([ring_z(-.05,.186,.136),ring_z(-.01,.186,.136)],B,None,b); tube((0,0,.5),(0,.01,.62),.058,.055,S,b,6)
    hd=J['head']=empty('head',b,(0,.015,.7)); ico(.135,S,hd,(0,0,0),2,scale=(.9,1,1.12)); ico(.144,H,hd,(0,-.03,.03),2,scale=(.96,.98,1)); box((.03,.04,.05),S,hd,(0,.14,-.01),taper=.6)
    for sx in (1,-1): box((.026,.02,.024),mat('#2b2018'),hd,(sx*.047,.122,.012))
    if hat: hat_on(hd,hat,.06,.94,hatcol)
    for n,sx in (('L',-1),('R',1)):
        a=J['arm'+n]=empty('arm',b,(sx*.27,0,.43)); tube((0,0,.03),(0,0,-.29),.068,.055,C,a,6); f=J['fore'+n]=empty('fore',a,(0,0,-.29)); tube((0,0,0),(0,0,-.24),.054,.042,S if shirt!=hatcol else C,f,6); ico(.052,S,f,(0,0,-.29),1,scale=(.8,1,1.3))
        l=J['leg'+n]=empty('leg',r,(sx*.105,0,.93)); tube((0,0,.03),(0,0,-.43),.105,.08,P,l,6); q=J['shin'+n]=empty('shin',l,(0,0,-.43)); tube((0,0,0),(0,0,-.42),.078,.058,P,q,6); box((.1,.27,.09),B,q,(0,.05,-.45))
    return J
def pose(J,**k):
    for n,a in k.items(): J[n].rotation_euler=a if isinstance(a,(tuple,list)) else (a,0,0)
def run_cycle(J,rate=2.6,ph=0,amp=.85,lean=-.22):
    def fn(t):
        a=2*pi*rate*t/2+ph; s,c=math.sin(a),math.cos(a)
        pose(J,body=lean,legL=amp*s+.15,legR=-amp*s+.15,shinL=-.35-.75*max(0,c),shinR=-.35-.75*max(0,-c),armL=-.75*s,armR=.75*s,foreL=1.45,foreR=1.45); J['body'].location=(0,0,.95+.035*abs(c))
    ANIM.append((J['body'],fn)); [ANIM.append((J[n],lambda t:None)) for n in ('legL','legR','shinL','shinR','armL','armR','foreL','foreR')]
def bust(parent=None,shirt='#b39a66',tie='#2a2622',hair='#4a321f',hat='garrison',hatcol=None,chev=3,skin='#dca57e',chevcol='#e8e0c8',older=False,coat=None,arms=(1,-1)):
    """portrait, facing +Y, chin about z .33, eyes z .52. Returns (body, head)"""
    b=empty('bust',parent); C,SK,HR=mat(shirt),mat(skin),mat(hair)
    loft([ring_z(-.9,.31,.2),ring_z(-.35,.34,.21),ring_z(-.02,.37,.2),ring_z(.12,.34,.18),ring_z(.23,.13,.12)],mat(coat) if coat else C,None,b)
    for sx in arms:
        tube((sx*.37,-.01,.08),(sx*.45,.03,-.42),.115,.095,mat(coat) if coat else C,b,7); tube((sx*.45,.02,-.36),(sx*.42,.14,-.9),.1,.08,mat(coat) if coat else C,b,7)
    for sx in (1,-1):
        obj('collar',[(sx*.02,.215,.12),(sx*.13,.17,.24),(sx*.17,.165,.12),(sx*.10,.225,.03)],[(0,1,2,3)],mat(shirt),None,b)
        if coat: obj('lapel',[(sx*.05,.222,-.32),(sx*.10,.215,.10),(sx*.2,.185,.12),(sx*.2,.212,-.02)],[(0,1,2,3)],mat(coat),None,b)
        else: box((.13,.02,.13),mat(shirt),b,(sx*.19,.2,-.2)); box((.14,.025,.04),mat(shirt),b,(sx*.19,.205,-.14))
        for k in range(chev if sx in arms else 0):   # chevrons, points up
            z=-.12-k*.045; y=lambda zz:.118
            obj('chev',[(sx*.405-.07,.112,z-.05),(sx*.405,.126,z),(sx*.405+.07,.10,z-.05),(sx*.405+.07,.10,z-.075),(sx*.405,.126,z-.025),(sx*.405-.07,.112,z-.075)],[(0,1,4,5),(1,2,3,4)],mat(chevcol,.8),None,b)
    if tie: loft([[(-.03,.2,.17),(.03,.2,.17),(.03,.24,.17),(-.03,.24,.17)],[(-.035,.21,.02),(.035,.21,.02),(.035,.245,.02),(-.035,.245,.02)],[(-.045,.215,-.3),(.045,.215,-.3),(.045,.235,-.3),(-.045,.235,-.3)]],mat(tie),None,b)
    tube((0,0,.17),(0,.01,.37),.085,.08,SK,b,7); hd=empty('head',b,(0,.02,.33))
    loft([ring_z(-.02,.07,.09,10),ring_z(.05,.125,.14,10),ring_z(.16,.15,.165,10),ring_z(.28,.15,.165,10),ring_z(.36,.12,.14,10),ring_z(.4,.05,.06,10)],SK,None,hd)
    loft([[(x*1.07,y*.98-.045 if y>0 else y*1.12-.02,z) for x,y,z in ring_z(zz,w,d,10)] for zz,w,d in ((.12,.146,.12),(.26,.15,.15),(.37,.13,.145),(.425,.05,.06))],HR,None,hd)
    for x in (-1,1):
        box((.03,.05,.085),SK,hd,(x*.157,.0,.17)); box((.046,.012,.024),mat('#f4efe6'),hd,(x*.058,.158,.192),(0,0,-x*.25)); box((.021,.014,.024),mat('#2b2018'),hd,(x*.056,.161,.192),(0,0,-x*.25)); box((.062,.02,.016),HR,hd,(x*.06,.163,.23),(0,x*.1,-x*.25))
        if older: box((.045,.006,.005),mat('#c08d6c'),hd,(x*.058,.160,.168),(0,0,-x*.25))
    box((.036,.06,.075),mat('#d2966e'),hd,(0,.17,.145),(.3,0,0),.6); box((.07,.012,.013),mat('#9c5a48'),hd,(0,.153,.078))
    if hat: hat_on(hd,hat,.285,1.1,hatcol)
    return b,hd
def barracks(L=34,W=11,floors=3,parent=None,loc=(0,0,0),rot=0,wall='#e9e2cf',eave='#4f8a86',roof='#a9604a',win='#33474c',bay=2.6,ends=True):
    """long three-storey concrete block, length along X, front faces -Y"""
    e=empty('barracks',parent,loc,(0,0,rot)); H=floors*3.5+.6; box((L,W,H),mat(wall),e,(0,0,H/2)); box((L+2.4,W+2.4,.25),mat(eave),e,(0,0,H+.12)); a,b=L/2+1.25,W/2+1.25
    loft([[(-a,-b,H+.25),(a,-b,H+.25),(a,b,H+.25),(-a,b,H+.25)],[(-a+b,-.05,H+2.9),(a-b,-.05,H+2.9),(a-b,.05,H+2.9),(-a+b,.05,H+2.9)]],mat(roof),None,e); Q=[];S=[]
    n=int((L-2)/bay)
    for f in range(floors):
        z=f*3.5+2.35
        for i in range(n):
            x=(i-(n-1)/2)*bay
            for s in (-1,1): Q.append(((x,s*(W/2+.03),z),(.85,0,0),(0,0,.95))); S.append(((x,s*(W/2+.05),z-1.02),(.95,0,0),(0,0,.07)))
        if ends:
            for i in range(int((W-2)/bay)):
                y=(i-(int((W-2)/bay)-1)/2)*bay
                for s in (-1,1): Q.append(((s*(L/2+.03),y,z),(0,.85,0),(0,0,.95)))
        if f: 
            for s in (-1,1): S.append(((0,s*(W/2+.04),f*3.5+.45),(L/2,0,0),(0,0,.09)))
    quads(Q,mat(win),e); quads(S,mat('#cfc7b0'),e); return e
def palm(loc,h,seed,parent=None,sway=.06):
    rd=random.Random(seed); e=empty('palm',parent,loc); b=V((rd.uniform(-.12,.12)*h,rd.uniform(-.12,.12)*h,h)); m=V((b.x*.25,b.y*.25,h*.5)); T1=mat('#8a6e50'); tube((0,0,0),m,h*.028,h*.02,T1,e,5); tube(m,b,h*.02,h*.015,T1,e,5); c=empty('crown',e,b)
    for i in range(9):
        a=2*pi*i/9+rd.uniform(-.2,.2); L=h*rd.uniform(.34,.42); d=V((math.cos(a),math.sin(a),0)); s=V((-d.y,d.x,0))*h*.035; p1=d*L*.5+V((0,0,h*.09)); p2=d*L+V((0,0,-h*.10))
        obj('frond',[(0,0,0),p1+s,p1-s,p2],[(0,1,2),(1,3,2)],mat(('#4f7f3d','#5f8f45','#43703a')[i%3]),None,c)
    ANIM.append((c,lambda t:setattr(c,'rotation_euler',(sway*math.sin(t*1.7+seed),sway*math.sin(t*1.3+seed*2),0)))); return e
def val(name='Val'):
    """1941 carrier dive bomber: fixed spatted wheels, long greenhouse, pale grey-green"""
    r=empty(name); G,L,R,D,GL=mat('#a7ab96'),mat('#bfc2b2'),mat('#c0241c'),mat('#22252a'),mat('#a9cfdd')
    loft([ring(*s) for s in ((3.6,.52,.52),(3.3,.72,.72),(1.6,.68,.78),(-1.5,.5,.65,.05),(-5.2,.14,.2,.2))],[G,L,D],lambda p:2 if p.center.y>2.2 else (0 if p.normal.z>-.3 else 1),r)
    loft([ring(1.5,.2,.05,.72,6),ring(.8,.4,.42,.85,6),ring(-1.6,.36,.38,.8,6),ring(-2.4,.12,.06,.62,6)],GL,None,r)
    for sx in (1,-1):
        wing(sx,.2,4.6,2.9,2.3,.6,.55,-.35,-.05,.34,.2,[G,L],r); wing(sx,4.55,7.0,2.3,.8,.55,.4,-.05,.2,.2,.08,[G,L],r); disc(r,(sx*4.9,.5,.2),(-.08*sx,.06,1),.72,R); disc(r,(sx*4.9,.5,-.22),(0,0,-1),.72,R)
        wing(sx,0,2.3,1.3,.7,-4.6,-4.7,.25,.3,.13,.06,[G,L],r); disc(r,(sx*.5,-1.9,.12),(sx,-.1,0),.36,R)
        loft([[(sx*1.9+a,.9+b,-.35) for a,b in ((-.12,-.5),(.12,-.5),(.12,.5),(-.12,.5))],[(sx*1.9+a,1.0+b,-1.7) for a,b in ((-.17,-.62),(.17,-.62),(.17,.55),(-.17,.55))]],L,None,r); tube((sx*1.9-.1,1.05,-1.75),(sx*1.9+.1,1.05,-1.75),.3,.3,D,r,8)
    obj('fin',[(0,-3.7,.4),(0,-5.5,.3),(0,-5.5,1.6),(0,-4.8,1.75),(.07,-4.6,.4)],[(0,1,2,3),(0,4,2,3)],G,None,r); tube((0,1.6,-.85),(0,-.4,-.85),.17,.12,D,r,6)
    prop(r,(0,3.6,0),1.6); return r
def flag_us(parent=None,loc=(0,0,0),w=1.9,h=1.0,tatter=0,seed=1,wind=1,nx=16,rot=0):
    """waving 1941 flag (48 stars). hoist edge at loc, flies toward +X, faces -Y. tatter 0..1 eats the fly end"""
    e=empty('flag',parent,loc,(0,0,rot)); rd=random.Random(seed); nz=13; cut=[nx-int(rd.random()*tatter*nx*.45+ (tatter>0)) for _ in range(nz)]; vs=[(i/nx*w,0,k/nz*h) for k in range(nz+1) for i in range(nx+1)]; fs=[];mi=[]; cx=round(nx*.4)
    for k in range(nz):
        for i in range(cut[k]):
            a=k*(nx+1)+i; fs.append((a,a+1,a+nx+2,a+nx+1)); mi.append(2 if (k>=6 and i<cx) else k%2)
    base=[V(v) for v in vs]
    for r_ in range(6):
        for c in range(8):
            for off in (-.012,.012):
                p=V(((c+.7)/8.4*cx/nx*w,off*h,h*(6.35/13+(r_+.45)/6*6.6/13))); s=.017*h; q=len(base); base+=[p+V((-s,0,0)),p+V((0,0,-s)),p+V((s,0,0)),p+V((0,0,s))]; fs.append((q,q+1,q+2,q+3)); mi.append(1)
    o=obj('flag',base,fs,[mat('#b02a30'),mat('#efe6d4'),mat('#26396e')],mi,e); me=o.data
    def fn(t):
        for i,b in enumerate(base):
            u=b.x/w; ph=t*5.2*wind-u*6.5; me.vertices[i].co=(b.x*(1-.05*u),b.y+.13*w*u*math.sin(ph)*(.5+.5*u),b.z-.13*h*u*u+.05*h*u*math.sin(ph*.8+1))
        me.update()
    ANIM.append((o,fn)); return e
def puffs(loc,t0,n=26,r=3,rise=1.2,cols=('#d9c6a2','#c9b38d','#b9a27e'),seed=1,life=(1.6,3.2),size=(.6,1.5),flat=.35,parent=None):
    """rolling dust: spreads along the ground from loc, then thins"""
    rd=random.Random(seed)
    for i in range(n):
        o=ico(1,mat(rd.choice(cols)),parent,sub=1,jit=.16,seed=seed*50+i); a=rd.uniform(0,2*pi); d=V((math.cos(a),math.sin(a),0))*r*rd.uniform(.35,1); L=rd.uniform(*life); s=rd.uniform(*size); u=rd.uniform(.2,1)*rise; w=rd.uniform(-1,1); t1=t0+rd.uniform(0,.18)
        def fn(t,o=o,d=d,L=L,s=s,u=u,w=w,t1=t1):
            k=(t-t1)/L
            if k<=0 or k>=1: o.scale=(.0001,)*3; return
            o.location=V(loc)+d*out(k*1.3)+V((0,0,s*flat+u*k*2)); o.scale=[s*(.3+1.1*out(k*2))*(1 if k<.6 else (1-k)/.4)]*3; o.rotation_euler=(w*k*2,w*k,w)
        ANIM.append((o,fn))
def column(loc,h,w,n=26,seed=1,cols=('#2f2b2d','#3f3a3a','#544b48'),lean=(.35,0),speed=.12,parent=None,fire=True):
    """standing smoke column that keeps rising"""
    rd=random.Random(seed)
    for i in range(n):
        f=fire and i%7==0; o=ico(1,mat('#ff8a2a',1.05) if f else mat(cols[i%len(cols)]),parent,sub=1,jit=.18,seed=seed*31+i); o.visible_shadow=False; ph=i/n; ox,oy=rd.uniform(-1,1),rd.uniform(-1,1); q=rd.uniform(.75,1.25)
        def fn(t,o=o,ph=ph,ox=ox,oy=oy,q=q,f=f):
            k=(ph+t*speed)%1
            if f: k*=.16
            s=w*(.28+.95*k**.8)*q*(1 if k<.8 else (1-k)/.2)*(.6 if f else 1); o.location=V(loc)+V((lean[0]*h*k**1.5+ox*w*(.25+.7*k),lean[1]*h*k**1.5+oy*w*(.25+.7*k),h*k)); o.scale=(max(.001,s),)*3; o.rotation_euler=(k*3+ox,k*2+oy,ox*3)
        ANIM.append((o,fn))

def reach(J,side,hand,bend=(0,-.3,-1),wrist=.31):
    """two-bone arm: puts the hand at a point in body space. bend = where the elbow points. side 'L' or 'R'"""
    sx=1 if side=='R' else -1; S=V((sx*.27,0,.43)); a,b=.29,wrist; T=V(hand)-S; d=max(.05,min(a+b-.002,T.length)); n=T.normalized(); q=(a*a-b*b+d*d)/(2*d); h=math.sqrt(max(0,a*a-q*q)); w=V(bend); w=(w-n*w.dot(n)).normalized(); E=n*q+w*h
    A,F=J['arm'+side],J['fore'+side]; A.rotation_mode=F.rotation_mode='QUATERNION'; qa=E.to_track_quat('-Z','Y'); A.rotation_quaternion=qa; F.rotation_quaternion=qa.inverted()@((n*d-E).to_track_quat('-Z','Y'))
def salute(J,k=1): reach(J,'R',V((.30,.06,-.12)).lerp(V((.135,.175,.775)),k),(1,-.1,-.35))
def ridge(y,h,col,seed=1,w=3400,depth=260,x=0,z=-8,n=26):
    """a mountain line far away; stays a strip, never covers the foreground"""
    rd=random.Random(seed); vs=[];fs=[]
    for i in range(n+1):
        u=i/n; px=x+(u-.5)*w; q=h*(.35+.65*abs(noise.fractal(V((u*5+seed,seed*1.7,0)),1,2,3))*1.6)*rd.uniform(.8,1.1); vs+=[(px,y-depth*rd.uniform(.35,.5),z),(px+rd.uniform(-20,20),y-depth*.2,z+q*rd.uniform(.35,.55)),(px+rd.uniform(-30,30),y,z+q),(px,y+depth*.4,z)]
    for i in range(n):
        for k in range(3): a=i*4+k; b=a+4; fs+=[(a,b,b+1),(a,b+1,a+1)] if (i+k)%2 else [(a,b,a+1),(b,b+1,a+1)]
    return obj('ridge',vs,fs,mat(col))

# ---- added with Hackford: Vietnam-era aircraft, rescue hoist, limestone country, dense jungle
def merge(objs,name='merged',keep=False):
    """several unparented objects -> one mesh (cheap to instance)"""
    vs=[];fs=[];mi=[];ms=[]; bpy.context.view_layer.update()
    for o in objs:
        k=len(vs); vs+=[o.matrix_world@v.co for v in o.data.vertices]; idx=[]
        for m in o.data.materials:
            if m not in ms: ms.append(m)
            idx.append(ms.index(m))
        for p in o.data.polygons: fs.append(tuple(k+i for i in p.vertices)); mi.append(idx[p.material_index])
        bpy.data.objects.remove(o)
    return obj(name,vs,fs,ms,mi)
def inst(src,loc,rot=(0,0,0),scale=1,parent=None):
    o=bpy.data.objects.new(src.name+'_i',src.data); bpy.context.scene.collection.objects.link(o); o.parent=parent; o.location=loc; o.rotation_euler=rot; o.scale=(scale,)*3 if isinstance(scale,(int,float)) else scale; return o
JGREEN=('#3f6a35','#4d7a3a','#5d8a40','#356040','#6f9a48')
def jungle_kit(cols=JGREEN,n=5,seed=0,trunk='#7a6650',sub=1,top_only=False):
    """n broadleaf trees 1 unit tall, hidden far below the scene; place them with inst()"""
    K=[]
    for q in range(n):
        rd=random.Random(seed*100+q); P=[]
        if not top_only: P.append(tube((0,0,0),(rd.uniform(-.04,.04),0,.72),.026,.016,mat(trunk),None,5))
        for i in range(6):
            a=2*pi*i/5; r=0 if i==5 else rd.uniform(.13,.22); P.append(ico(rd.uniform(.13,.2),mat(rd.choice(cols)),None,(r*math.cos(a),r*math.sin(a),rd.uniform(.72,.84)+(.08 if i==5 else 0)),sub,.13,(1.1,1.1,.62),seed*17+q*7+i))
        o=merge(P,'jt'); o.location=(0,0,-9000); K.append(o)
    return K
def canopy(K,x,y,step,h=(16,24),seed=0,parent=None,z=0,skip=None,cut=None):
    """a jungle roof: one tree per step metres in the box x=(x0,x1) y=(y0,y1). skip(x,y)->True leaves a gap. z may be a function"""
    rd=random.Random(seed); e=empty('jungle',parent); a=x[0]
    while a<x[1]:
        b=y[0]
        while b<y[1]:
            px,py=a+rd.uniform(-.42,.42)*step,b+rd.uniform(-.42,.42)*step; b+=step
            if skip and skip(px,py): continue
            q=rd.uniform(*h); w=step*rd.uniform(2.0,2.7); inst(rd.choice(K),(px,py,z(px,py) if callable(z) else z),(0,0,rd.uniform(0,6.3)),(w,w,q),e)
        a+=step
    return e
def karst(loc,h,r,seed=1,parent=None,rock=('#a9a08e','#bdb39e','#8f8878'),green=('#4f7a3e','#5f8a45','#446d3a')):
    """limestone tower: steep pale walls, green cap and ledges"""
    rd=random.Random(seed); n=11; R=[]; L=(0,.12,.3,.5,.68,.82,.93,1.0); W=(1.28,1.02,.94,.88,.78,.62,.40,.12); b=[rd.uniform(.72,1.25) for _ in range(n)]
    for l,w in zip(L,W): R.append([(r*w*b[i]*rd.uniform(.9,1.1)*math.cos(2*pi*i/n+l*.3),r*w*b[i]*rd.uniform(.9,1.1)*math.sin(2*pi*i/n+l*.3),h*l*rd.uniform(.97,1.03)) for i in range(n)])
    ms=[mat(c) for c in rock+green]
    def mi(p):
        c=p.center; g=p.normal.z>.42 or c.z<h*.13 or (.55<c.z/h<.9 and noise.noise(V((c.x/r+seed,c.y/r,c.z/r)))>.22); return 3+rd.randrange(3) if g else rd.randrange(3)
    o=loft(R,ms,mi,parent,'karst',loc); return o
def camo_mi(seed=0,sc=2.6,belly=-.4):
    """material picker for [tan, green, dark green, belly]"""
    def f(p):
        if p.normal.z<belly: return 3
        c=p.center; v=noise.noise(V((c.x/sc+seed,c.y/sc,c.z/sc+seed*2))); return 0 if v>.12 else (1 if v>-.16 else 2)
    return f
SEA=('#a58a5e','#5f7244','#3d4f36','#c9c6b4')
def _dense(st,k=2):   # more stations, so the paint pattern has facets to live on
    o=[]
    for a,b in zip(st,st[1:]): o+=[tuple(x+(y-x)*i/k for x,y in zip(a,b)) for i in range(k)]
    return o+[st[-1]]
def _rg(s,n): return ring(*(tuple(s)+(0,))[:4],n)   # ring() from a (y, w, h[, centre z]) station
def _panel(pts,t,m,parent,mi=None,seed=0):
    """flat swept surface from 4 corners (root front, root back, tip back, tip front), split so paint shows. t = thickness vector"""
    a,b,c,d=[V(p) for p in pts]; n,k=4,3; vs=[];fs=[]; T=V(t)
    for s in (1,-1):
        for j in range(n+1):
            for i in range(k+1):
                u,v=j/n,i/k; p=(a.lerp(d,u)).lerp(b.lerp(c,u),v); e=0 if i in (0,k) else 1; vs.append(p+T*s*e*(1-.55*u))
    q=(n+1)*(k+1)
    for s in (0,1):
        for j in range(n):
            for i in range(k): f=[j*(k+1)+i,j*(k+1)+i+1,(j+1)*(k+1)+i+1,(j+1)*(k+1)+i]; fs.append(tuple(x+s*q for x in f))
    ring_=[n*(k+1)+i for i in range(k+1)]; fs.append(tuple(ring_+[q+i for i in reversed(ring_[1:-1])]))
    return obj('panel',vs,fs,m,mi,parent)
def f105(name='F105',cols=SEA,burner=1,load=True,seed=1,canopy_open=False,parent=None):
    """Republic F-105D, single seat, facing +Y, real size in metres (19.6 long, 10.7 span). Tail codes came later: none here"""
    r=empty(name,parent); M=[mat(c) for c in cols]; mi=camo_mi(seed); D,GL,ST=mat('#23262a'),mat('#8fb9c6'),mat('#8c8a84')
    st=_dense([(7.7,.42,.44,-.1),(6.6,.55,.62,-.02),(5.2,.66,.80,.08),(3.4,.74,.92,.12),(1,.80,.92,.12),(-2,.84,.92,.12),(-5,.84,.9,.14),(-7.4,.78,.80,.14),(-8.7,.68,.70,.14)],2)
    loft([ring(*s,10) for s in st],M,mi,r,'fuselage'); loft([ring(9.95,.03,.03,-.18,10),ring(8.9,.24,.25,-.14,10),ring(7.7,.425,.445,-.1,10)],D,None,r,'radome'); tube((0,9.9,-.18),(0,10.9,-.18),.025,.015,ST,r,4)
    if not canopy_open: loft([ring(6.15,.12,.04,.68,8),ring(5.5,.36,.34,.86,8),ring(4.7,.38,.44,.94,8),ring(4.0,.36,.40,.94,8)],GL,None,r,'canopy')
    box((.80,.05,.62),D,r,(0,5.02,1.02),(.25,0,0)) if not canopy_open else box((.7,1.5,.1),D,r,(0,4.9,.82))
    loft([ring(4.0,.37,.41,.94,8),ring(1.5,.34,.34,.96,8),ring(-2,.26,.28,.96,8),ring(-5,.16,.2,.94,8)],M,mi,r,'spine')
    for sx in (1,-1):
        _panel([(sx*.6,2.5,0),(sx*.6,-1.9,0),(sx*5.32,-4.1,-.12),(sx*5.32,-2.25,-.12)],(0,0,.13),M,r,mi)
        _panel([(sx*.5,-6.5,-.2),(sx*.5,-8.7,-.2),(sx*2.7,-9.8,-.3),(sx*2.7,-8.7,-.3)],(0,0,.07),M,r,mi)
        # forward-swept intakes in the wing roots
        P=lambda y,x0,x1,h,dy=0:[(sx*x0,y,-h),(sx*x1,y+dy,-h*.8),(sx*x1,y+dy,h*.8),(sx*x0,y,h)]
        loft([P(2.6,.70,1.5,.34,1.0),P(1.6,.70,1.42,.36,.5),P(-.6,.7,1.15,.2)],M,mi,r,'intake'); obj('mouth',[V(p)+V((0,.02,0)) for p in P(2.62,.74,1.44,.27,.92)],[(0,1,2,3)],D,None,r)
        if load:
            loft([[(sx*2.55+a,y,-.72+b) for a,_,b in ring(0,q,q,0,8)] for y,q in ((3.4,.03),(2.4,.27),(.3,.33),(-1.8,.27),(-2.9,.05))],M[3],None,r,'tank'); box((.09,1.5,.5),M[3],r,(sx*2.55,-.2,-.32))
        roundel_us(r,(sx*.815,-3.9,.2),(sx,0,0),.36,(0,0,1))
        disc(r,(sx*.80,-8.5,.14),(sx,0,0),.1,D,6)
    roundel_us(r,(-3.7,-1.55,.10),(0,0,1),.55); 
    _panel([(0,-4.4,.85),(0,-8.7,.75),(0,-10.0,4.0),(0,-8.4,4.0)],(.08,0,0),M,r,mi); obj('vent',[(0,-6.3,-.6),(0,-8.4,-.55),(0,-8.5,-1.25),(0,-7.4,-1.25)],[(0,1,2,3)],M[2],None,r)
    if load:
        for y in (1.6,-1.0):
            for x,z in ((-.33,-1.18),(.33,-1.18),(0,-1.42)): loft([[(x+a,yy,z+b) for a,_,b in ring(0,q,q,0,6)] for yy,q in ((y+1.1,.03),(y+.7,.17),(y-.5,.17),(y-1.0,.06))],mat('#56603f'),None,r,'bomb'); box((.36,.3,.03),mat('#56603f'),r,(x,y-.95,z))
        box((.22,4.2,.35),D,r,(0,.2,-.95))
    for a in range(4): b=pi/4+a*pi/2; loft([[(math.cos(b+q)*w,y,.14+math.sin(b+q)*w) for q in (-.62,0,.62)]+[(math.cos(b)*w*.8,y,.14+math.sin(b)*w*.8)] for y,w in ((-8.6,.72),(-9.6,.62))],ST,None,r,'petal')
    disc(r,(0,-8.9,.14),(0,-1,0),.52,D,10)
    if burner:
        disc(r,(0,-9.0,.14),(0,-1,0),.47,mat('#ffb54a',1.2),10); f=empty('flame',r,(0,-9.0,.14)); loft([[(a,0,b) for a,_,b in ring(0,.42,.42,0,8)],[(a,-1.7,b) for a,_,b in ring(0,.32,.32,0,8)],[(a,-4.2,b) for a,_,b in ring(0,.03,.03,0,8)]],mat('#ffa23c',1.1,.62),None,f); loft([[(a,0,b) for a,_,b in ring(0,.24,.24,0,8)],[(a,-2.4,b) for a,_,b in ring(0,.02,.02,0,8)]],mat('#fff0b8',1.25),None,f)
        ANIM.append((f,lambda t:setattr(f,'scale',(1,burner*(.86+.22*math.sin(t*61)+.1*math.sin(t*37)),1))))
    return r
def _rotor(parent,loc,rad,blades,axis,w,chord,disc_a=.13,ph=0,droop=.0):
    m=empty('mast',parent,loc); m.rotation_euler=(0,pi/2,0) if axis=='X' else (0,0,0); e=empty('rotor',m); D=mat('#2b2d2c'); tube((0,0,-.25),(0,0,.14),rad*.03,rad*.026,D,e,7)
    for i in range(blades):
        a=2*pi*i/blades; c,s=math.cos(a),math.sin(a); q=lambda r_,h,z:(r_*c-h*s,r_*s+h*c,z)
        obj('blade',[q(rad*.06,-chord*.3,0),q(rad*.06,chord*.3,0),q(rad*.55,chord*.5,-droop*.4),q(rad,chord*.5,-droop),q(rad,-chord*.5,-droop),q(rad*.55,-chord*.5,-droop*.4)],[(0,1,2,5),(5,2,3,4)],D,None,e)
    d=disc(e,(0,0,.02),(0,0,1),rad*.99,mat('#c9cfc0',.9,disc_a),24); d.visible_shadow=False
    ANIM.append((e,lambda t:setattr(e,'rotation_euler',(0,0,ph+w*t)))); return e
HOIST=(1.72,3.35,1.32)
def hh3(name='Jolly',cols=SEA,seed=3,parent=None,spin=1,crew=True,wheels=False):
    """Sikorsky HH-3E: boat hull, side sponsons, five-blade rotor, tail rotor on its left, hoist over the right front door. Faces +Y, real size"""
    r=empty(name,parent); M=[mat(c) for c in cols]; mi=camo_mi(seed,3.2,-.55); D,GL,ST=mat('#1f2326'),mat('#87aebc'),mat('#6f706a')
    st=[(6.75,.30,.34,-.5),(6.3,.78,.72,-.32),(5.7,1.0,1.0,-.1),(4.7,1.08,1.14,.02),(3.2,1.1,1.16,.02),(1.2,1.1,1.16,.02),(-1,1.1,1.16,.02),(-3,1.08,1.12,.06),(-4.8,.88,.86,.32),(-6.6,.56,.58,.68),(-8.4,.36,.42,.92),(-9.6,.26,.36,1.05)]
    def fm(p):
        c=p.center
        if c.y>4.75 and c.z>-.28 and p.normal.z<.93: return 4
        return mi(p)
    loft([ring(*s,12) for s in st],M+[GL],fm,r,'hull')
    Z=[[V((x*1.015,y+.01,zz*1.01)) for x,y,zz in ring(*q,12)] for q in st[1:4]]   # window frames follow the hull
    for a,b in zip(Z,Z[1:]):
        for i in range(12):
            if a[i].z>-.5 and b[i].z>-.3: tube(a[i],b[i],.035,.035,M[1],r,4)
    for q in Z[:2]:
        for i in range(12):
            if q[i].z>-.45 and q[(i+1)%12].z>-.45: tube(q[i],q[(i+1)%12],.035,.035,M[1],r,4)
    # engine and gearbox hump
    loft([ring(4.2,.55,.30,1.38,10),ring(3.9,.78,.46,1.45,10),ring(1.8,.82,.56,1.5,10),ring(-.6,.70,.55,1.45,10),ring(-3.2,.35,.25,1.25,10)],M,mi,r,'hump'); 
    for sx in (1,-1): disc(r,(sx*.36,4.24,1.42),(0,1,0),.23,D,9); tube((sx*.7,-.2,1.55),(sx*1.08,-.5,1.62),.2,.22,D,r,7)
    tube((0,1.0,1.9),(0,1.0,2.55),.22,.12,ST,r,7); _rotor(r,(0,1.0,2.62),9.45,5,'Z',21.3*spin,.52,.10 if spin else .001,.4,.1 if spin else 1.0)
    _panel([(0,-8.0,1.2),(0,-9.7,.85),(0,-10.7,3.1),(0,-9.6,3.2)],(.1,0,0),M,r,mi); _panel([(.05,-9.7,2.85),(.05,-10.5,2.8),(2.0,-10.55,2.85),(2.0,-9.95,2.9)],(0,0,.05),M,r,mi); _rotor(r,(-.28,-10.05,2.75),1.55,5,'X',47*spin,.2,.12 if spin else .001)
    for sx in (1,-1):
        loft([[(sx*1.72+a*.62,y,-.72+b) for a,_,b in ring(0,q,q*.72,0,8)] for y,q in ((-.6,.15),(-1.2,.55),(-3.4,.62),(-4.2,.3))],M,mi,r,'sponson'); box((.9,1.6,.16),M[1],r,(sx*1.2,-2.2,-.55)); tube((sx*1.95-.12,-2.4,-1.32 if wheels else -1.18),(sx*1.95+.12,-2.4,-1.32 if wheels else -1.18),.34,.34,D,r,9)
        for y in (1.6,.1,-1.4): box((.03,.5,.5),D,r,(sx*1.115,y,.38))
        roundel_us(r,(sx*.80,-5.5,.55),(sx*.97,-.22,0),.34,(0,0,1))
    if wheels: tube((0,4.9,-1.1),(0,4.9,-1.45),.06,.06,ST,r,5); tube((-.2,4.9,-1.45),(.2,4.9,-1.45),.24,.24,D,r,8)
    box((.05,1.35,1.75),D,r,(1.09,3.35,.05)); box((.07,1.5,.08),M[2],r,(1.11,3.35,.96)); box((.07,1.35,1.7),M[1],r,(1.14,1.92,.05))
    hx,hy,hz=HOIST; tube((1.0,hy,hz+.12),(hx,hy,hz+.14),.07,.06,ST,r,5); box((.26,.5,.28),mat('#b8b4a4'),r,(hx,hy,hz+.18)); 
    if crew: # the flight mechanic in the door, one hand on the cable
        J=fig('#66704a','#66704a','#dca57e','#3b2a1c',parent=r,loc=(1.02,3.45,-.80),rot=-pi/2,h=1.55); fly_helmet(J['head']); pose(J,body=-.28,legL=.1,legR=-.05); reach(J,'R',(.18,.52,.62)); reach(J,'L',(-.38,.18,.40)); r['crew']=1
    return r
def fly_helmet(hd,col='#e9e4d2',visor='#2a3036',k=1.0,up=False):
    """1960s flight helmet on a fig() head"""
    ico(.188*k,mat(col),hd,(0,-.028*k,.038*k),2,scale=(.95,1.04,1.02)); 
    for sx in (1,-1): tube((sx*.14*k,-.01*k,-.03*k),(sx*.185*k,-.01*k,-.03*k),.075*k,.06*k,mat(col),hd,8)
    z=.105*k if up else .03*k; loft([[(x*k,y*k,z+q*k) for x,y in ((-.155,.06),(-.10,.155),(0,.185),(.10,.155),(.155,.06),(.1,.08),(-.1,.08))] for q in (-.036,.052)],mat(visor),None,hd)
def flyer(suit='#66704a',skin='#dca57e',hair='#4a321f',helmet='#e9e4d2',parent=None,loc=(0,0,0),rot=0,vest=True,up=False):
    """airman in flight suit, survival vest, harness, helmet (helmet=None: bare head). fig() joints"""
    J=fig(suit,suit,skin,hair,parent=parent,loc=loc,rot=rot); b=J['body']
    if helmet: fly_helmet(J['head'],helmet,up=up)
    if vest:
        loft([ring_z(.02,.205,.155),ring_z(.25,.222,.162),ring_z(.45,.245,.15)],mat('#7f8054'),None,b)
        for sx in (1,-1): box((.045,.02,.46),mat('#cfc6a4'),b,(sx*.12,.158,.24),(0,-sx*.14,0)); box((.1,.05,.1),mat('#8d8c5e'),b,(sx*.12,.165,.09)); box((.05,.05,.03),mat('#b9bcbc'),b,(sx*.13,.17,.36))
        for n in ('legL','legR'): tube((0,0,-.10),(0,0,-.14),.112,.112,mat('#cfc6a4'),J[n],6)
    return J
def penetrator(parent=None,loc=(0,0,0),col='#d9a52c',out_=1):
    """jungle penetrator: a yellow bullet with fold-down seats. hangs from its top"""
    e=empty('pen',parent,loc); Y=mat(col); D=mat('#6d6a5e'); tube((0,0,0),(0,0,-.12),.03,.05,D,e,6); loft([ring_z(-.12,.05,.05),ring_z(-.2,.085,.085),ring_z(-.78,.085,.085),ring_z(-.98,.02,.02)],Y,None,e)
    for i in range(3):
        a=2*pi*i/3+pi/2; c,s=math.cos(a),math.sin(a)
        if out_: box((.26,.10,.028),Y,e,(.20*c,.20*s,-.76),(0,0,a))
        else: box((.03,.10,.34),Y,e,(.10*c,.10*s,-.6),(0,0,a))
    return e
def hang(parent,loc,L=15,rider=True,**kw):
    """cable of length L from loc with a man on the penetrator. Returns (pend, end, J): rotate pend to swing, end to twist. Set end.location.z and end['L'] yourself for a moving hoist"""
    p=empty('pend',parent,loc); cb=tube((0,0,0),(0,0,-1),.022,.022,mat('#2e2f2f'),p,4,'cable'); cb.scale=(1,1,L); e=empty('end',p,(0,0,-L)); penetrator(e); J=None
    if rider:
        J=flyer(parent=e,loc=(0,-.17,-1.62),**kw); pose(J,legL=(1.38,0,.42),legR=(1.38,0,-.42),shinL=(-1.25,0,0),shinR=(-1.12,0,0),body=.05,head=.12)
        reach(J,'L',(-.02,.20,.55),(-1,-.1,-.6)); reach(J,'R',(.02,.20,.70),(1,-.1,-.6))
    return p,e,J,cb
def a1e(name='Spad',cols=SEA,seed=5,parent=None,load=True):
    """Douglas A-1E: big round nose, wide side-by-side cockpit, straight wings full of pylons"""
    r=empty(name,parent); M=[mat(c) for c in cols]; mi=camo_mi(seed); D,GL=mat('#23262a'),mat('#8fb9c6')
    loft([_rg(s,10) for s in _dense([(4.6,.72,.72,0),(3.2,.80,.84,0),(1.2,.78,.95,.05),(-1.6,.66,.85,.1),(-4.2,.38,.5,.25),(-6.3,.12,.2,.4)],2)],M,mi,r); disc(r,(0,4.62,0),(0,1,0),.62,D,10); loft([ring(2.6,.55,.1,.9,8),ring(1.9,.68,.5,1.1,8),ring(-.1,.66,.55,1.12,8),ring(-1.8,.5,.35,.95,8),ring(-3.2,.2,.1,.75,8)],[GL,M[1]],lambda p:1 if p.center.y<-1 or p.normal.z>.93 else 0,r)
    for sx in (1,-1):
        _panel([(sx*.5,2.1,-.45),(sx*.5,-1.2,-.45),(sx*7.6,-.35,.3),(sx*7.6,1.25,.3)],(0,0,.2),M,r,mi); _panel([(sx*.1,-4.6,.4),(sx*.1,-6.2,.4),(sx*2.6,-6.2,.45),(sx*2.6,-5.0,.45)],(0,0,.08),M,r,mi)
        if load:
            for x in (1.9,3.4,4.3,5.2): tube((sx*x,1.4,-.75),(sx*x,-.5,-.75),.17,.12,M[3] if x<2 else mat('#56603f'),r,6); box((.06,.5,.4),M[3],r,(sx*x,.5,-.5))
        roundel_us(r,(sx*.60,-2.2,.2),(sx,-.12,0),.4,(0,0,1))
    _panel([(0,-4.1,.7),(0,-6.4,.5),(0,-6.6,2.9),(0,-5.4,3.0)],(.08,0,0),M,r,mi); prop(r,(0,4.7,0),2.05,4); return r
def a10(name='A10',cols=('#8f979c','#747e86','#a4abae','#b9bfbf'),seed=2,parent=None):
    """Fairchild Republic A-10: straight wings, twin tails, engines up on the back"""
    r=empty(name,parent); M=[mat(c) for c in cols]; mi=camo_mi(seed,2.4,-.6); D,GL=mat('#23262a'),mat('#8fc0d2')
    loft([ring(*s,10) for s in _dense([(8.0,.12,.12,-.2),(7.4,.42,.45,-.15),(6,.60,.70,-.02),(3,.66,.85,.02),(-1,.66,.85,.05),(-5,.5,.6,.2),(-7.9,.22,.25,.3)],2)],M,mi,r); loft([ring(6.3,.12,.05,.62,8),ring(5.6,.42,.42,.8,8),ring(4.6,.45,.5,.88,8),ring(3.6,.28,.2,.8,8)],GL,None,r); tube((-.12,7.7,-.48),(-.12,8.45,-.48),.13,.13,D,r,7)
    for sx in (1,-1):
        _panel([(sx*.5,2.0,-.45),(sx*.5,-1.2,-.45),(sx*3.6,-1.2,-.45),(sx*3.6,2.0,-.45)],(0,0,.2),M,r,mi); _panel([(sx*3.6,2.0,-.45),(sx*3.6,-1.2,-.45),(sx*8.7,-.75,.35),(sx*8.7,1.2,.35)],(0,0,.18),M,r,mi)
        loft([[(sx*3.0+a,y,-.75+b) for a,_,b in ring(0,q,q,0,7)] for y,q in ((3.3,.06),(2.5,.24),(-.5,.24),(-1.2,.05))],M[1],None,r)
        loft([[(sx*1.45+a,y,1.15+b) for a,_,b in ring(0,q,q,0,10)] for y,q in ((-2.0,.66),(-2.6,.74),(-4.2,.68),(-5.4,.45))],M,mi,r); disc(r,(sx*1.45,-1.98,1.15),(0,1,0),.56,D,12); ico(.16,M[2],r,(sx*1.45,-1.95,1.15),1); disc(r,(sx*1.45,-5.42,1.15),(0,-1,0),.4,D,10); box((.9,1.6,.2),M[1],r,(sx*.8,-3.4,.85))
        _panel([(0,-6.4,.35),(0,-8.2,.35),(sx*2.9,-8.2,.35),(sx*2.9,-6.4,.35)],(0,0,.1),M,r,mi); _panel([(sx*2.9,-6.2,-.3),(sx*2.9,-8.4,-.3),(sx*2.95,-8.8,2.6),(sx*2.95,-7.3,2.6)],(.07,0,0),M,r,mi); roundel_us(r,(sx*.62,-1.9,.1),(sx,-.05,0),.3,(0,0,1))
    return r
def airlifter(parent=None):
    """generic silver four-engine transport of the 1950s"""
    r=empty('airlifter',parent); S,W,D,B=mat('#c9cfd2'),mat('#eceae2'),mat('#3a4046'),mat('#4a6a8a')
    loft([_rg(s,10) for s in ((13.2,.3,.3,-.3),(12.4,.95,.95,-.15),(10.5,1.4,1.45),(4,1.45,1.5),(-5,1.4,1.45),(-10,.8,.9,.4),(-13.4,.2,.3,.8))],[S,W],lambda p:1 if p.normal.z>.35 else 0,r); quads([((sx*1.455,7.5-i*1.5,.35),(0,.28,0),(0,0,.3)) for i in range(9) for sx in (1,-1)],D,r); quads([((sx*1.1,11.5,.62),(0,.5,0),(0,0,.26)) for sx in (1,-1)],D,r)
    for sx in (1,-1):
        wing(sx,1.0,17.5,4.6,1.7,2.0,1.4,-.9,.5,.7,.2,[S,S],r); wing(sx,0,5.6,2.4,1.3,-11.6,-11.8,.8,1.0,.25,.1,[S,S],r)
        for x in (4.9,9.6): z=-.72+x*.055; loft([[(sx*x+a,y,z+b) for a,_,b in ring(0,q,q)] for y,q in ((6.0,.5),(5.6,.72),(4.0,.70),(1.5,.3))],[S,D],lambda p:1 if p.normal.y>.9 else 0,r); prop(r,(sx*x,6.1,z),2.0)
        roundel_us(r,(sx*1.36,-7.4,.2),(sx,-.14,0),.6,(0,0,1))
    _panel([(0,-9.2,1.0),(0,-13.4,.8),(0,-13.7,6.3),(0,-11.8,6.4)],(.14,0,0),[S],r); return r
def aagun(loc,rot=0,parent=None,twin=True,firing=None,elev=.7,sweep=None,seed=1):
    """generic light anti-aircraft gun. firing(t)->bool shows muzzle flashes. sweep(t)->(yaw,elev)"""
    e=empty('gun',parent,loc,(0,0,rot)); G,D,S=mat('#59624a'),mat('#2c302b'),mat('#6f7358'); 
    for a in (0,2.1,4.2): tube((0,0,.35),(1.35*math.sin(a),1.35*math.cos(a),.05),.09,.06,G,e,5); box((.3,.3,.05),G,e,(1.35*math.sin(a),1.35*math.cos(a),.03))
    tube((0,0,.2),(0,0,.75),.2,.16,G,e,7); y=empty('yaw',e,(0,0,.75)); box((.8,.45,.16),G,y,(0,-.1,.05)); [box((.07,.4,.55),G,y,(sx*.36,0,.3)) for sx in (1,-1)]; b=empty('elev',y,(0,0,.48)); B=[]
    for x in ((-.16,.16) if twin else (0,)):
        box((.16,1.0,.2),D,b,(x,-.15,0)); tube((x,.3,0),(x,2.3,0),.045,.035,D,b,6); tube((x,2.2,0),(x,2.45,0),.06,.075,D,b,6); f=empty('mf',b,(x,2.5,0)); obj('flash',[(0,1.3,0),(.22,.2,0),(-.22,.2,0),(0,.2,.22),(0,.2,-.22),(0,0,0)],[(0,1,3),(0,3,2),(0,2,4),(0,4,1),(5,3,1),(5,2,3),(5,4,2),(5,1,4)],mat('#ffd878',1.25),None,f); B.append(f)
    disc(y,(0,.25,.95),(0,1,0),.14,D,8); box((.35,.35,.06),S,y,(0,-.75,.1)); b.rotation_euler=(elev,0,0)
    for i,f in enumerate(B): ANIM.append((f,lambda t,f=f,i=i:setattr(f,'scale',(1,)*3 if firing and firing(t) and (int(t*22)+i)%2==0 else (.0001,)*3)))
    if sweep: ANIM.append((y,lambda t:setattr(y,'rotation_euler',(0,0,sweep(t)[0])))); ANIM.append((b,lambda t:setattr(b,'rotation_euler',(sweep(t)[1],0,0))))
    return e,y,b
def tracers(src,dst,n=14,rate=1.6,spread=3,seed=1,col='#c8ff9a',L=2.2,r=.05,on=None,reach_=1.35,parent=None):
    """streams of tracer from src (list of points) toward dst(t)"""
    rd=random.Random(seed)
    for i in range(n):
        o=box((r*2,L,r*2),mat(col,1.25),parent,name='tracer'); o.visible_shadow=False; o.rotation_mode='QUATERNION'; a=V(src[i%len(src)]); ph=rd.random(); q=V((rd.gauss(0,1),rd.gauss(0,1),rd.gauss(0,1)))*spread
        def fn(t,o=o,a=a,ph=ph,q=q):
            x=t*rate+ph; k=x%1; t0=t-k/rate; d=V(dst(max(0,t0)))+q-a; o.location=a+d*k*reach_; o.rotation_quaternion=d.to_track_quat('Y','Z'); o.scale=(1,)*3 if .02<k<.97 and (not on or on(t0)) else (.0001,)*3
        ANIM.append((o,fn))
def airburst(loc,t0,r=2.2,seed=1,drift=(0,0,0),parent=None,cols=('#3b3838','#4b4644','#2c2a2c')):
    """a flak shell bursting: a blink of fire, then a dark puff that hangs"""
    rd=random.Random(seed)
    for i in range(12):
        f=i<4; o=ico(1,mat('#ffc04a',1.2) if f else mat(cols[i%3]),parent,sub=1,jit=.2,seed=seed*31+i); o.visible_shadow=False; d=V((rd.gauss(0,1),rd.gauss(0,1),rd.gauss(0,1))).normalized()*rd.uniform(.4,1); s=rd.uniform(.42,.7)
        def fn(t,o=o,f=f,d=d,s=s):
            a=t-t0
            if a<0 or (f and a>.13): o.scale=(.0001,)*3; return
            k=out(a/.35); o.location=V(loc)+d*r*(.3+.7*k)+V(drift)*a+V((0,0,.3*a)); o.scale=(r*s*(1.2 if f else (.35+.65*k)*(1 if a<2.2 else max(0,1-(a-2.2)/1.2))),)*3
        ANIM.append((o,fn))
def c9_chute(parent=None,R=4.2,cols=('#e8e0cc','#c9793a','#c9b88e','#6f7f52')):
    """round ejection-seat canopy in four colours, harness point at the origin"""
    c=empty('c9',parent); n=16; H=6.2; pr=[(0,H+2.5),(.45*R,H+2.25),(.8*R,H+1.35),(R,H)]; vs=[(0,0,pr[0][1])]; fs=[];mi=[]
    for k in range(1,4):
        for i in range(n): a=2*pi*i/n; w=1-.06*(i%2)*(k==3); vs.append((pr[k][0]*w*math.cos(a),pr[k][0]*w*math.sin(a),pr[k][1]))
    for i in range(n):
        g=(i//2)%4; fs.append((0,1+i,1+(i+1)%n)); mi.append(g)
        for k in range(2): b=1+k*n; fs.append((b+i,b+n+i,b+n+(i+1)%n,b+(i+1)%n)); mi.append(g)
    obj('canopy',vs,fs,[mat(q) for q in cols],mi,c)
    for i in range(0,n,2): a=2*pi*i/n; tube((.14*math.copysign(1,math.cos(a)),0,1.4),(R*math.cos(a),R*math.sin(a),H),.014,.014,mat('#d9d2be'),c,3)
    for sx in (1,-1): tube((sx*.16,0,.45),(sx*.14,0,1.4),.02,.02,mat('#cfc6a4'),c,4)
    return c
def strip(f,y0,y1,step,w,z,m,parent=None):
    """a road or river: one ribbon whose centre is x=f(y)"""
    n=int((y1-y0)/step); vs=[]
    for i in range(n+1): y=y0+i*step; vs+=[(f(y)-w,y,z),(f(y)+w,y,z)]
    return obj('strip',vs,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)],m,None,parent)
def crop_hair(hd,col):
    """short hair for a bare-headed bust()"""
    H=mat(col); loft([[(x,y-.022,z) for x,y,z in ring_z(zz,w,d,12)] for zz,w,d in ((.295,.160,.176),(.36,.154,.178),(.42,.105,.125),(.445,.04,.05))],H,None,hd); box((.25,.05,.05),H,hd,(0,.142,.318),(-.25,0,0))
# ---- added with Davis: 1944 medium tank, German tank and gun, ocean liner, bogland road, 1944 helmets
def helmet(hd,kind='m1',z=.06,k=.94,col=None):
    """kind: m1 (US steel helmet, 1941 on), overseas (US soft cap), tanker (US leather-and-fibre crash helmet), stahl (German). hd = head empty"""
    r=lambda zz,w,d,oy=0,n=12:[(x*k,y*k+oy,z+zz*k) for x,y,_ in ring_z(0,w,d,n)]
    if kind=='m1': c=mat(col or '#5b5f3b'); loft([r(-.035,.185,.215),r(-.01,.178,.205),r(.07,.172,.192),r(.14,.135,.15),r(.175,.06,.07)],c,None,hd); tube((-.13*k,.06,z-.03),(-.07,.10,z-.17),.008,.008,mat('#b3a16c'),hd,4); tube((.13*k,.06,z-.03),(.07,.10,z-.17),.008,.008,mat('#b3a16c'),hd,4)
    if kind=='overseas': c=mat(col or '#6d6540'); loft([r(-.01,.160,.190),r(.07,.140,.186),r(.135,.022,.165)],c,None,hd); loft([r(-.02,.170,.200),r(.062,.158,.196)],c,None,hd)   # soft folding cap
    if kind=='stahl': c=mat(col or '#4c5148'); loft([r(-.085,.20,.215,-.012),r(-.03,.185,.20),r(.06,.168,.185),r(.135,.13,.145),r(.165,.06,.07)],c,None,hd)
    if kind=='tanker':
        c=mat(col or '#5a5138'); d=mat('#2f2822'); loft([r(.0,.166,.19),r(.06,.166,.186),r(.13,.13,.146),r(.17,.06,.07)],c,None,hd); loft([r(-.012,.171,.196),r(.018,.171,.196)],d,None,hd)
        for sx in (1,-1): box((.035*k,.15*k,.21*k),c,hd,(sx*.158*k,-.01,z-.09*k),(0,0,0),.8); tube((sx*.17*k,-.01,z-.08*k),(sx*.19*k,-.01,z-.08*k),.05*k,.045*k,d,hd,8)
        box((.05*k,.34*k,.02*k),d,hd,(0,-.0,z+.165*k)); 
def rifle(parent,loc=(0,0,0),rot=(0,0,0)):
    e=empty('rifle',parent,loc,rot); W=mat('#6d4a2c'); box((.045,.80,.07),W,e,(0,-.02,0)); box((.05,.28,.12),W,e,(0,-.50,-.05),(.18,0,0)); tube((0,.36,.02),(0,.62,.02),.014,.012,mat('#2b2b2c'),e,5); return e
def _belt(path,x,w,cols,parent,dist,pitch=.17,th=.05):
    """a tank track: links round a closed (y,z) path, moved by dist(t) metres"""
    P=[V((0,a,b)) for a,b in path]; S=[(P[(i+1)%len(P)]-P[i]).length for i in range(len(P))]; tot=sum(S); n=int(tot/pitch); p=tot/n
    def at(s):
        s%=tot
        for i,l in enumerate(S):
            if s<=l: d=(P[(i+1)%len(P)]-P[i])/l; return P[i]+d*s,d
            s-=l
        return P[0],(P[1]-P[0]).normalized()
    fs=[]
    for i in range(n): k=i*8; fs+=[(k,k+1,k+2,k+3),(k+4,k+5,k+6,k+7),(k,k+1,k+5,k+4),(k+1,k+2,k+6,k+5),(k+2,k+3,k+7,k+6),(k+3,k,k+4,k+7)]
    def verts(o):
        vs=[]
        for i in range(n):
            c,d=at(i*p+o); u=V((0,-d.z,d.y)); h=p*.43; t2=th*(1.25 if i%2 else 1)
            for q in (u*0,-u*t2): 
                for a,b in ((-1,-1),(1,-1),(1,1),(-1,1)): v=c+q+d*h*b; vs.append((x+a*w/2,v.y,v.z))
        return vs
    ob=obj('belt',verts(0),fs,[mat(c) for c in cols],lambda q:(q.index//6)%len(cols),parent); st={}
    def fn(t):
        o=dist(t)%(2*p)
        if st.get('o')==o: return
        st['o']=o; me=ob.data; me.vertices.foreach_set('co',[c for v in verts(-o) for c in v]); me.update()
    ANIM.append((ob,fn)); return ob
def _wheel(par,x,y,z,r,w,m,m2,dist,n=10):
    e=empty('wheel',par,(x,y,z)); tube((-w/2,0,0),(w/2,0,0),r,r,mat('#2a2826'),e,n); s=1 if x>0 else -1; tube((s*w*.3,0,0),(s*w*.56,0,0),r*.78,r*.7,m,e,n); quads([((s*w*.58,math.cos(a)*r*.42,math.sin(a)*r*.42),(0,math.cos(a)*r*.22,math.sin(a)*r*.22),(0,-math.sin(a)*r*.07,math.cos(a)*r*.07)) for a in [2*pi*i/5 for i in range(5)]],m2,e)
    ANIM.append((e,lambda t:setattr(e,'rotation_euler',(-dist(t)/r,0,0)))); return e
def sherman(dist=lambda t:0,col='#6b6a3d',star=True,stow=True,burnt=False,hatch=False,parent=None):
    """US M4 medium tank, 75 mm gun, facing +Y, tracks on z=0. dist(t) = metres rolled (turns tracks and wheels; move J['root'] yourself).
    Returns root, hull (rock this), turret (turn about Z), gun (raise about X), deck (list of loose stowage boxes)"""
    c1,c2,c3=(col,'#5c5b35','#7a784a') if not burnt else ('#3b3431','#2c2827','#4c403a'); M,D,L,K,W=mat(c1),mat(c2),mat(c3),mat('#262424'),mat('#efeadb' if not burnt else '#5a504a'); J={}; r=J['root']=empty('sherman',parent); h=J['hull']=empty('hull',r)
    box((1.72,5.0,.85),D,h,(0,-.05,.86)); pr=[(2.80,1.02),(1.86,1.86),(-2.35,1.93),(-2.80,1.72),(-2.72,1.12)]; loft([[(x,y,z) for y,z in pr] for x in (-1.31,1.31)],[M,L],lambda p:1 if p.normal.z>.35 and p.normal.y>.3 else 0,h)
    loft([[(x,y,z) for y,z in ((2.42,.50),(2.72,.55),(2.90,.78),(2.86,1.04),(2.40,1.10))] for x in (-.88,.88)],M,None,h)     # final drive cover
    for sx in (1,-1):
        g=J['trk'+('R' if sx>0 else 'L')]=empty('track',r); path=[(-1.80,.05),(1.78,.05),(2.32,.42),(2.66,.66),(2.70,.88),(2.52,1.10),(2.24,1.14),(-2.30,1.04),(-2.62,.92),(-2.70,.70),(-2.55,.48)]
        _belt(path,sx*1.10,.42,('#38332f','#4a433c'),g,dist)
        for y in (-1.86,-1.36,-.38,.12,1.10,1.60): _wheel(g,sx*1.10,y,.34,.255,.24,M,D,dist)
        for y in (-1.61,-.13,1.35): box((.20,.26,.42),D,g,(sx*1.13,y,.66),(0,0,0),.6); box((.24,.62,.10),M,g,(sx*1.13,y,.50)); tube((sx*1.02,y-.12,.93),(sx*1.2,y-.12,.93),.075,.075,K,g,7)
        _wheel(g,sx*1.10,2.32,.80,.33,.26,M,D,dist,9); _wheel(g,sx*1.10,-2.34,.72,.28,.24,M,D,dist)
        box((.46,.62,.05),M,h,(sx*1.10,2.42,1.24),(-.34,0,0)); box((.10,.30,.02),L,h,(sx*.55,1.99,1.80),(-.10,0,0)); tube((sx*.92,2.35,1.44),(sx*.92,2.44,1.44),.075,.075,W,h,7)
        disc(h,(sx*.52,1.80,1.935),(0,.1,1),.27,D,10)
    tube((.55,2.18,1.52),(.55,2.62,1.50),.045,.03,K,h,6); ico(.13,M,h,(.55,2.20,1.52),1)   # bow gun
    quads([((x,-2.05,1.945),(.32,0,0),(0,.03,0)) for x in (-.5,.5)]+[((x,-1.5+.16*i,1.94),(.34,0,0),(0,.02,0)) for x in (-.5,.5) for i in range(-2,3)],K,h)
    t=J['turret']=empty('turret',h,(0,.18,1.90)); R=lambda z,w,f,b,n=12:[(w*math.cos(a),(f if math.sin(a)>0 else b)*math.sin(a),z) for a in [2*pi*(i+.5)/n for i in range(n)]]
    loft([R(0,.86,.98,1.0),R(.08,1.0,1.06,1.42),R(.40,.96,.98,1.40),R(.66,.80,.76,1.12),R(.74,.55,.52,.8)],[M,L],lambda p:1 if p.normal.z>.6 else 0,t)
    g=J['gun']=empty('gun',t,(0,.92,.36)); box((.92,.26,.50),M,g,(0,.10,0),(0,0,0),.92); tube((0,.18,0),(0,.62,0),.13,.10,M,g,8); tube((0,.6,0),(0,2.42,0),.068,.058,M,g,8); tube((0,2.38,0),(0,2.50,0),.070,.070,D,g,8); tube((0,2.505,0),(0,2.51,0),.040,.040,K,g,8)
    for x,y in ((.36,-.22),): tube((x,y,.70),(x,y,.84),.33,.30,M,t,10); lid=J['lid']=empty('lid',t,(x,y-.30,.85),(-1.9 if hatch else 0,0,0)); tube((0,.30,.0),(0,.30,.04),.27,.27,D,lid,9)
    if hatch: disc(t,(.36,-.22,.845),(0,0,1),.255,K,10)
    disc(t,(-.42,.15,.735),(0,0,1),.24,D,9); tube((-.5,-.95,.62),(-.62,-1.1,2.7),.012,.006,K,t,4)
    if not burnt: tube((.36,-.62,.86),(.36,-.62,1.12),.03,.03,K,t,5); box((.08,.5,.12),K,t,(.36,-.50,1.16)); tube((.36,-.28,1.17),(.36,.62,1.17),.025,.02,K,t,5)
    if star:
        S=lambda n,p,q,rr,m: obj('star',[p]+[V(p)+n[0]*((rr if i%2==0 else rr*.42)*math.sin(pi*i/5))+n[1]*((rr if i%2==0 else rr*.42)*math.cos(pi*i/5)) for i in range(10)],[(0,i+1,(i+1)%10+1) for i in range(10)],m,None,q)
        for sx in (1,-1): S((V((0,1,0)),V((0,0,1))),V((sx*1.322,-.35,1.50)),h,.30,W); S((V((0,1,0)),V((0,-.0,1))),V((sx*1.005,-.35,.24)),t,.0001,W)
        gz=V((0,-.745,.667)); S((V((1,0,0)),gz),V((0,2.36,1.43)),h,.30,W)
    J['deck']=[]
    if stow and not burnt:
        for sz,lc,cl,rz in (((.95,.36,.32),(-.35,-2.42,2.10),'#8c8459',.05),((.5,.34,.36),(.55,-2.38,2.12),'#7a5c3a',-.1),((.2,.38,.46),(1.02,-2.30,2.17),'#55592f',.1),((.2,.38,.46),(-1.06,-2.2,2.17),'#55592f',-.05),((.7,.28,.26),(.35,-1.92,2.08),'#a09770',.3)):
            o=box(sz,mat(cl),h,lc,(0,0,rz)); J['deck'].append(o)
        tube((-1.18,-1.4,2.0),(-1.18,.0,2.0),.14,.14,mat('#8c8459'),h,7)
    return J
def panther(dist=lambda t:0,col='#8d8458',parent=None):
    """German Panther, facing +Y: long sloped hull, big overlapped wheels, very long gun with a muzzle brake"""
    M,D,L,K=mat(col),mat('#6e6a45'),mat('#a0966a'),mat('#262424'); J={}; r=J['root']=empty('panther',parent); h=J['hull']=empty('hull',r)
    box((1.95,6.2,.9),D,h,(0,-.1,.95)); loft([[(x*k,y,z) for y,z in ((3.35,1.05),(2.05,1.98),(-3.1,1.98),(-3.45,1.05))] for x,k in ((-1.70,1),(1.70,1))],[M,L],lambda p:1 if p.normal.y>.3 else 0,h); loft([[(-1.0,3.35,1.05),(1.0,3.35,1.05),(1.0,2.75,.45),(-1.0,2.75,.45)],[(-1.0,2.6,1.1),(1.0,2.6,1.1),(1.0,2.5,.6),(-1.0,2.5,.6)]],M,None,h)
    for sx in (1,-1):
        _belt([(-2.1,.05),(2.0,.05),(2.95,.55),(3.2,.85),(3.05,1.15),(2.7,1.22),(-2.8,1.12),(-3.15,.95),(-3.1,.6)],sx*1.36,.64,('#38332f','#4a433c'),r,dist,.2)
        for i in range(8): _wheel(r,sx*(1.36+(.12 if i%2 else .02)),-2.05+i*.56,.48,.43,.3,M,D,dist,12)
        _wheel(r,sx*1.36,2.85,.85,.34,.3,D,M,dist)
        box((.05,5.2,.55),M,h,(sx*1.72,-.4,1.12),(0,0,0))
    t=J['turret']=empty('turret',h,(0,.35,1.98)); loft([[(-.95,1.05,0),(.95,1.05,0),(1.15,-.4,0),(.95,-1.35,0),(-.95,-1.35,0),(-1.15,-.4,0)],[(-.62,.95,.74),(.62,.95,.74),(.78,-.4,.78),(.66,-1.2,.74),(-.66,-1.2,.74),(-.78,-.4,.78)]],[M,L],lambda p:1 if p.normal.z>.6 else 0,t); tube((-.35,-.6,.75),(-.35,-.6,1.0),.32,.29,M,t,9)
    g=J['gun']=empty('gun',t,(0,1.05,.38)); tube((-.58,.1,0),(.58,.1,0),.30,.30,M,g,9); tube((0,.2,0),(0,2.2,0),.11,.09,M,g,8); tube((0,2.2,0),(0,4.55,0),.075,.062,M,g,8); tube((0,4.45,0),(0,4.62,0),.12,.12,D,g,8); tube((0,4.68,0),(0,4.86,0),.12,.12,D,g,8); tube((0,4.6,0),(0,4.7,0),.07,.07,K,g,6)
    return J
def at_gun(parent=None,col='#8d8458'):
    """German towed anti-tank gun, facing +Y: low sloped shield, long barrel, muzzle brake, split trails"""
    e=empty('atgun',parent); M,D,K=mat(col),mat('#6e6a45'),mat('#262424'); g=empty('barrel',e,(0,.2,.98))
    loft([[(-1.0,.42,.45),(1.0,.42,.45),(1.0,.36,.45),(-1.0,.36,.45)],[(-.92,.12,1.32),(.92,.12,1.32),(.92,.06,1.32),(-.92,.06,1.32)]],M,None,e)
    tube((0,-.7,0),(0,.5,0),.12,.11,D,g,7); tube((0,.4,0),(0,2.75,0),.07,.058,M,g,7); tube((0,2.68,0),(0,2.84,0),.11,.11,D,g,7); tube((0,2.9,0),(0,3.04,0),.11,.11,D,g,7); tube((0,2.8,0),(0,2.95,0),.06,.06,K,g,5)
    for sx in (1,-1): tube((sx*.85,.1,.45),(sx*1.02,.1,.45),.45,.45,K,e,11); tube((sx*1.0,.1,.45),(sx*1.04,.1,.45),.33,.30,M,e,11); tube((sx*.3,0,.5),(sx*1.25,-2.7,.1),.08,.06,D,e,5)
    return e,g
def liner(grey=True,men=0,seed=1,parent=None,funnels=((40,24),(2,22.5),(-36,21))):
    """1936 three-funnel ocean liner, 311 m, bow toward +Y, water at z=0. grey = wartime paint all over. men = tiny soldiers on the open decks"""
    e=empty('liner',parent); H,S,S2,F,D=(mat(c) for c in (('#7f8b95','#8f9ba4','#a0abb2','#86929b','#4d5961') if grey else ('#1f2226','#efe8da','#f7f1e4','#b8432c','#33383c'))); 
    def sec(y,w,z,wl,yb): return [(0-w,y,z),(w,y,z),(wl,yb,-1),(-wl,yb,-1)]
    st=[(155,.4,21,.3,146),(140,6.5,19.5,3.5,136),(115,13,17.5,10,114),(80,17,16,15.5,80),(0,18,15,17.5,0),(-90,17.6,15.5,16.5,-90),(-130,14.5,17,9,-126),(-150,8.5,18,3,-140),(-155,3.5,18.5,.5,-142)]
    loft([sec(*q) for q in st],[H,mat('#9a8f7e')],lambda p:1 if p.normal.z>.7 else 0,e,'hull')
    quads([((sx*(17.9-.0),y,z),(0,.75,0),(0,0,.75)) for sx in (1,-1) for z in (6.0,9.5) for y in range(-84,74,7)],D,e)
    for w,a,b,z,h,m in ((31,-104,86,16,4,S),(29,-96,80,20,4,S2),(27,-86,72,24,3.6,S),(16,-70,62,27.6,2.6,S2),(26,54,70,24,7.5,S2)): box((w,b-a,h),m,e,(0,(a+b)/2,z+h/2))
    box((34,5,2.6),S2,e,(0,66,32.8)); quads([((0,70.1,29.5),(12,0,0),(0,0,.9))],D,e); quads([((sx*(w/2+.05),(a+b)/2,z),(0,(b-a)/2-2,0),(0,0,.55)) for sx in (1,-1) for w,a,b,z in ((31,-104,86,18.3),(29,-96,80,22.3),(27,-86,72,26))],D,e)
    for y,h in funnels:   # Queen Elizabeth had two: ((34,25),(-16,24))
        n=12; ringf=lambda z,k=1,dy=0:[(5.2*k*math.cos(2*pi*i/n),y+dy+8*k*math.sin(2*pi*i/n),z) for i in range(n)]; loft([ringf(28),ringf(28+h-4.5,1,-3.2)],F,None,e,'funnel'); loft([ringf(28+h-4.5,1.01,-3.2),ringf(28+h,1.01,-4.0)],mat('#59656d' if grey else '#1c1c1e'),None,e); loft([ringf(28+h-.2,.9,-4.0),ringf(28+h+.05,.9,-4.0)],mat('#22262a'),None,e)
    for sx in (1,-1):
        for i in range(12): b=loft([[(sx*15.6-1.3,-72+i*12-4,28.4),(sx*15.6+1.3,-72+i*12-4,28.4),(sx*15.6,-72+i*12-3,26.4)],[(sx*15.6-1.5,-72+i*12,28.4),(sx*15.6+1.5,-72+i*12,28.4),(sx*15.6,-72+i*12,26.1)],[(sx*15.6-1.3,-72+i*12+4,28.4),(sx*15.6+1.3,-72+i*12+4,28.4),(sx*15.6,-72+i*12+3,26.4)]],S2,None,e,'boat')
    for y,t in ((104,62),(-112,54)): tube((0,y,17),(0,y-4,t),.55,.25,D,e,5)
    for y in (104,-112): tube((0,y-3,56 if y>0 else 50),(0,y-(46 if y>0 else -40),48),.08,.08,D,e,3)
    if men:
        rd=random.Random(seed); Q=[]
        for i in range(men):
            q=rd.random(); 
            if q<.45: x,y,z=rd.uniform(-9,9)*(1),rd.uniform(92,134),18.4; x*=(150-y)/60
            elif q<.7: x,y,z=rd.choice((-1,1))*14.0,rd.uniform(-84,70),25.0
            else: x,y,z=rd.uniform(-12,12),rd.uniform(-126,-106),19.2
            Q+=[((x,y,z),(.42,0,0),(0,0,1.0)),((x,y,z),(0,.42,0),(0,0,1.0))]
        quads(Q[:len(Q)//2//2*2],mat('#77734a'),e); quads(Q[len(Q)//2//2*2:],mat('#8d8558'),e)
    return e
def peel(look,seed=1,road=7,size=700,mud='#8d7a5c',cols=('#8f8552','#9d8f58','#7f7a4b','#a58f5e'),trees=26,clear=None,pools=26):
    """Dutch bogland: one raised road along Y, a wet ditch on each side, pools, reeds and thin autumn trees. clear=(x0,x1,y0,y1) keeps trees out"""
    s=reset(look); rd=random.Random(seed); terrain(size,60,.35,22,cols,(0,size*.32,-.55),seed); W1,W2=mat('#8fa6ae'),mat('#a9b9b8'); n=int(size/9)
    vs=[];fs=[]
    for i in range(n+1):
        y=-size*.15+i*9; j=rd.uniform(-.25,.25); vs+=[(-road/2-1.7,y,-.9),(-road/2+j*.4,y,.0),(road/2+rd.uniform(-.1,.1),y,.0),(road/2+1.7,y,-.9)]
    for i in range(n):
        for k in range(3): a=i*4+k; fs.append((a,a+1,a+5,a+4))
    obj('road',vs,fs,[mat('#86794f'),mat(mud)],lambda p:1 if p.normal.z>.95 else 0)
    quads([((sx*(road/2+2.5),size*.3,-.52),(1.15,0,0),(0,size*.45,0)) for sx in (1,-1)],W1); quads([((sx*1.12+rd.uniform(-.1,.1),y*1.0,.006),(.24,0,0),(0,3.2,0)) for sx in (1,-1) for y in range(-100,int(size*.7),7)],mat('#77664c'))
    for i in range(pools):
        x,y=rd.choice((-1,1))*rd.uniform(road/2+9,75),rd.uniform(-10,260); a=rd.uniform(3,9); b=a*rd.uniform(.5,1.6); obj('pool',[(x+a*math.cos(2*pi*k/9)*rd.uniform(.8,1.1),y+b*math.sin(2*pi*k/9)*rd.uniform(.8,1.1),-.12) for k in range(9)],[tuple(range(9))],W2 if i%2 else W1)
    for c,k in (('#b39a5c',0),('#978850',1),('#c4ab6c',2)):   # reeds
        vs=[];fs=[]
        for i in range(420):
            x=rd.choice((-1,1))*(road/2+rd.choice((1.5,3.9,4.4))+abs(rd.gauss(0,1.2 if i%3 else 14))); y=rd.uniform(-14,150)*(rd.random()**.5); h=rd.uniform(.35,1.05); w=rd.uniform(.03,.07); q=len(vs); a=rd.uniform(0,pi); vs+=[(x-w*math.cos(a),y-w*math.sin(a),-.5),(x+w*math.cos(a),y+w*math.sin(a),-.5),(x+rd.uniform(-.2,.2),y+rd.uniform(-.2,.2),h-.3)]; fs.append((q,q+1,q+2))
        obj('reeds',vs,fs,mat(c))
    for i in range(trees):
        x,y=rd.choice((-1,1))*(rd.uniform(road/2+6,60)),rd.uniform(18,230)
        if clear and clear[0]<x<clear[1] and clear[2]<y<clear[3]: continue
        tree((x,y,-.4),rd.uniform(5,9),seed*50+i,('#b9853f','#a56f35','#c79a4a','#8a7440'))
    return s
# ---- added with Capers: Vietnam 1967. H-34 helicopter, field gear, M16, scout dog, jungle, elephant grass, rain, Medal of Honor (Navy pattern)
class Batch:
    """gathers many small shapes into one object: far cheaper than one object each"""
    def __init__(s): s.v=[];s.f=[];s.m=[];s.c=[]
    def col(s,c):
        if c not in s.c: s.c.append(c)
        return s.c.index(c)
    def add(s,vs,fs,c): k=len(s.v); i=s.col(c); s.v+=[tuple(v) for v in vs]; s.f+=[tuple(a+k for a in f) for f in fs]; s.m+=[i]*len(fs)
    def tube(s,a,b,r0,r1,c,n=5):
        a,b=V(a),V(b); q=(b-a).to_track_quat('Z','Y'); s.add([p+q@V((r*math.cos(2*pi*i/n),r*math.sin(2*pi*i/n),0)) for p,r in ((a,r0),(b,r1)) for i in range(n)],[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],c)
    def blob(s,p,r,c,rd,flat=.75):
        g=(1+5**.5)/2; vs=[V(q).normalized()*r*rd.uniform(.78,1.15) for q in ((-1,g,0),(1,g,0),(-1,-g,0),(1,-g,0),(0,-1,g),(0,1,g),(0,-1,-g),(0,1,-g),(g,0,-1),(g,0,1),(-g,0,-1),(-g,0,1))]
        F=((0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)); s.add([V(p)+V((q.x,q.y,q.z*flat)) for q in vs],F,c)
    def done(s,parent=None,name='batch'): return obj(name,s.v,s.f,[mat(c) for c in s.c],s.m,parent)
JG=('#3f6b38','#4c7a40','#5a8748','#346032','#6d9550')
def jungle(spots,seed=1,cols=JG,trunk='#6a5846',under=2):
    """broad-leaved trees as one object. spots=[(x,y,z,height)]. under = big-leaf plants round each foot"""
    rd=random.Random(seed); B=Batch()
    for x,y,z,h in spots:
        lx,ly=rd.uniform(-.06,.06)*h,rd.uniform(-.06,.06)*h; top=V((x+lx,y+ly,z+h*.72)); B.tube((x,y,z-.3),top,h*.028,h*.014,trunk)
        for i in range(4): a=rd.uniform(0,6.28); q=top+V((math.cos(a)*h*.16,math.sin(a)*h*.16,rd.uniform(-.10,.16)*h)); B.tube(top-V((0,0,h*.16)),q,h*.010,h*.005,trunk,4); B.blob(q,h*rd.uniform(.13,.2),rd.choice(cols),rd,.62)
        B.blob(top+V((0,0,h*.12)),h*.19,rd.choice(cols),rd,.7)
        for i in range(under): leafy(B,(x+rd.uniform(-1.6,1.6),y+rd.uniform(-1.6,1.6),z),rd.uniform(.7,1.5),rd,cols)
    return B.done(name='jungle')
def leafy(B,p,h,rd,cols=JG,n=7):
    """banana-like plant: long folded leaves that arch out"""
    p=V(p); c=rd.choice(cols)
    for i in range(n):
        a=2*pi*i/n+rd.uniform(-.3,.3); d=V((math.cos(a),math.sin(a),0)); s=V((-d.y,d.x,0))*h*rd.uniform(.09,.15); L=h*rd.uniform(.6,.95); m=p+d*L*.45+V((0,0,h*rd.uniform(.65,.95))); e=p+d*L+V((0,0,h*rd.uniform(.3,.7))); up=V((0,0,h*.05)); B.add([p,m+s,m-up,m-s,e],[(0,1,2),(0,2,3),(1,4,2),(2,4,3)],c)
def tallgrass(n,x0,x1,y0,y1,h=.9,seed=1,cols=('#7f9a4c','#8fa858','#6f8a44','#a3b264'),skip=None,wash=None,w=.035,z=0,parent=None):
    """elephant grass, one triangle a blade. skip(x,y)->True leaves a gap. wash(t)->(x,y,strength): rotor wind that presses it outwards"""
    import numpy as np
    rd=random.Random(seed); vs=[];fs=[];mi=[]
    while len(fs)<n:
        x,y=rd.uniform(x0,x1),rd.uniform(y0,y1)
        if skip and skip(x,y): n-=1; continue
        a=rd.uniform(0,pi); q=h*rd.uniform(.55,1.2); k=len(vs); vs+=[(x-w*math.cos(a),y-w*math.sin(a),z),(x+w*math.cos(a),y+w*math.sin(a),z),(x+rd.uniform(-.25,.25)*q,y+rd.uniform(-.25,.25)*q,z+q)]; fs.append((k,k+1,k+2)); mi.append(rd.randrange(len(cols)))
    o=obj('tallgrass',vs,fs,[mat(c) for c in cols],mi,parent); me=o.data; b=np.array(vs,'f4'); T_=b[2::3].copy(); ph=T_[:,0]*1.3+T_[:,1]*.9; H=T_[:,2]-z
    def fn(t):
        q=T_.copy(); s=np.sin(t*2.2+ph)*.06*H; q[:,0]+=s; q[:,1]+=s*.5
        if wash:
            cx,cy,k=wash(t); d=q[:,:2]-np.array([cx,cy],'f4'); r=np.sqrt((d**2).sum(1))+.4; f=k*np.exp(-r/9)*(.75+.25*np.sin(t*21+r*1.7+ph))*H; q[:,0]+=d[:,0]/r*f; q[:,1]+=d[:,1]/r*f; q[:,2]-=.55*f
        b[2::3]=q; me.vertices.foreach_set('co',b.ravel()); me.update()
    ANIM.append((o,fn)); return o
def rain(c=(0,0,0),size=(8,8,7),n=420,v=11,slant=.12,col='#c3d0dc',w=.006,L=.5,seed=1,emit=.75):
    """streaks in a box round c, as one looping object. Faces -Y or +Y."""
    rd=random.Random(seed); X,Y,Z=size; Q=[]
    for i in range(n):
        x,y,z=rd.uniform(-X/2,X/2),rd.uniform(-Y/2,Y/2),rd.uniform(0,Z)
        for k in (0,1): Q.append(((x+slant*(z+k*Z),y,z+k*Z),(w,0,0),(slant*L/2,0,L/2)))
    o=quads(Q,mat(col,emit),None,'rain'); o.visible_shadow=False; c=V(c)-V((0,0,Z/2)); ANIM.append((o,lambda t:setattr(o,'location',c+Matrix.Rotation(o.rotation_euler.z,3,'Z')@V((-slant*((v*t)%Z),0,-((v*t)%Z)))))); return o
def letters(s,size,m,parent=None,loc=(0,0,0),rot=(pi/2,0,0),font='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'):
    """flat painted lettering as a mesh, centred"""
    cu=bpy.data.curves.new('txt','FONT'); cu.body=s; cu.size=size; cu.align_x='CENTER'; cu.align_y='CENTER'
    if os.path.exists(font): cu.font=bpy.data.fonts.load(font,check_existing=True)
    a=bpy.data.objects.new('txt',cu); bpy.context.scene.collection.objects.link(a); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(a.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(a)
    me.materials.clear(); me.materials.append(m); o=bpy.data.objects.new('letters',me); bpy.context.scene.collection.objects.link(o); o.parent=parent; o.location=loc; o.rotation_euler=rot; return o
def h34(parent=None,spin=lambda t:11*t,col='#55623c',dark='#465233'):
    """Marine H-34, nose +Y, wheels on z=0, open cabin door on its right (+X) side, y -1.75 to .15, sill z .95.
    Returns root, tail wheel and main wheels are part of it. Men go inside as children of the root: floor z .93"""
    r=empty('h34',parent); G,D,K,W,GL,I=mat(col),mat(dark),mat('#24261f'),mat('#ece6d4'),mat('#9db7c4'),mat('#39402e')
    def sec(y,w,z0,z1,c=.3): m=(z1-z0)*c; q=w*.42; return [(-w,y,z0+m),(-w,y,z1-m),(-q,y,z1),(q,y,z1),(w,y,z1-m),(w,y,z0+m),(q,y,z0),(-q,y,z0)]
    loft([sec(4.95,.30,1.25,2.0),sec(4.72,.66,.98,2.45),sec(4.1,.88,.78,2.78),sec(3.0,.93,.74,2.95),sec(1.0,.93,.74,2.95,.16)],G,None,r,'nose')
    for z in (1.25,1.55,1.85): box((.62,.05,.07),K,r,(0,4.93-.10*abs(z-1.55),z))   # air intake slats
    tube((-.86,3.6,1.15),(-1.12,3.35,1.0),.14,.16,K,r,7)
    loft([sec(-2.3,.93,.74,2.95,.16),sec(-4.3,.74,1.0,2.92),sec(-6.6,.44,1.55,2.85),sec(-9.0,.24,2.2,2.86)],G,None,r,'boom')
    # cabin: floor, roof, left wall, right wall with the door hole
    box((1.86,3.4,.16),G,r,(0,-.65,.84)); box((1.7,3.4,.02),I,r,(0,-.65,.93)); box((1.86,3.4,.16),G,r,(0,-.65,2.88)); box((.06,3.4,2.0),G,r,(-.90,-.65,1.88)); box((.02,3.36,1.9),I,r,(-.86,-.65,1.88))
    box((.06,.86,2.0),G,r,(.90,.60,1.88)); box((.06,.58,2.0),G,r,(.90,-2.04,1.88)); box((.06,1.9,.24),G,r,(.90,-.80,2.72)); box((.05,1.75,1.65),D,r,(.965,-2.75,1.80)); box((.05,3.9,.05),K,r,(.985,-1.75,2.665)); box((.08,1.9,.05),K,r,(.93,-.80,.94))
    box((.02,.45,.45),GL,r,(.995,-2.75,2.15))
    for y in (.65,-.6,-1.8): box((.02,.42,.42),GL,r,(-.935,y,2.15))
    # cockpit, high behind the engine
    loft([sec(3.75,.52,2.70,2.95),sec(3.25,.78,2.8,3.55,.12),sec(2.75,.80,2.85,4.0,.12),sec(1.15,.80,2.85,4.05,.12)],[GL,G],lambda p:1 if p.normal.z>.75 or p.normal.y<-.5 else 0,r,'cockpit')
    for x in (-.81,.81):
        for y in (2.75,1.95,1.18): box((.04,.08,.80),G,r,(x,y,3.36))
        box((.05,2.0,.10),G,r,(x,1.95,2.98))
    box((.07,.06,.62),G,r,(0,3.0,3.79),(.84,0,0))
    loft([sec(1.2,.72,2.85,3.95),sec(-.6,.70,2.85,4.0),sec(-2.4,.5,2.85,3.55),sec(-4.8,.2,2.75,2.95)],G,None,r,'hump')
    # gear
    for sx in (1,-1):
        tube((sx*.8,2.75,1.35),(sx*1.78,2.6,.55),.07,.06,D,r,5); tube((sx*.85,2.9,2.3),(sx*1.78,2.62,.62),.055,.05,D,r,5); tube((sx*.8,1.3,.95),(sx*1.7,2.5,.5),.05,.05,D,r,5)
        tube((sx*1.72,2.6,.42),(sx*1.98,2.6,.42),.42,.42,K,r,12); tube((sx*1.99,2.6,.42),(sx*2.0,2.6,.42),.2,.2,D,r,8)
    tube((0,-6.4,1.7),(0,-6.9,.4),.06,.05,D,r,5); tube((-.09,-6.95,.24),(.09,-6.95,.24),.24,.24,K,r,9)
    loft([[(-.14,-8.3,2.25),(.14,-8.3,2.25),(.14,-9.4,2.35),(-.14,-9.4,2.35)],[(-.09,-9.35,4.5),(.09,-9.35,4.5),(.09,-10.2,4.7),(-.09,-10.2,4.7)]],G,None,r,'fin')
    for sx in (1,-1): box((1.5,.6,.07),G,r,(sx*.85,-8.4,2.75))
    for sx in (1,-1): letters('MARINES',.62,W,r,(sx*.665,-5.05,2.14),(pi/2,0,sx*(pi/2-.13)))
    # rotors
    tube((0,-.25,3.95),(0,-.25,4.62),.12,.09,K,r,6); m=empty('rotor',r,(0,-.25,4.62)); ico(.24,K,m,sub=1,scale=(1,1,.6))
    for i in range(4):
        a=pi*i/2; c,s=math.cos(a),math.sin(a); d=V((c,s,0)); n_=V((-s,c,0))*.21; obj('blade',[d*.2+n_*.3,d*.2-n_*.3,d*4.5-n_+V((0,0,.16)),d*4.5+n_+V((0,0,.18)),d*8.5-n_+V((0,0,.50)),d*8.5+n_+V((0,0,.52))],[(0,1,2,3),(3,2,4,5)],K,None,m)
    ANIM.append((m,lambda t:setattr(m,'rotation_euler',(0,0,spin(t))))); q=empty('tailrotor',r,(-.22,-9.85,4.5))
    for i in range(4): a=pi*i/2; box((.03,.18,1.35),K,q,(0,-math.sin(a)*.7,math.cos(a)*.7),(a,0,0))
    ANIM.append((q,lambda t:setattr(q,'rotation_euler',(spin(t)*2.3,0,0)))); return r
def m16(parent=None,loc=(0,0,0),dirv=(0,1,0),up='Z'):
    """rifle, origin at the grip, muzzle along dirv. 1 m long: butt at -.33, muzzle at +.66"""
    e=empty('m16',parent,loc); K,K2=mat('#26282a'),mat('#33363a'); e.rotation_mode='QUATERNION'; e.rotation_quaternion=V(dirv).to_track_quat('Y',up)
    box((.035,.24,.075),K2,e,(0,.06,.045)); box((.035,.26,.10),K,e,(0,-.20,.03),taper=.9); box((.045,.27,.055),K,e,(0,.32,.05)); tube((0,.44,.05),(0,.66,.05),.011,.011,K2,e,5); box((.014,.03,.07),K2,e,(0,.47,.085)); box((.018,.17,.02),K2,e,(0,.05,.125)); box((.016,.02,.05),K2,e,(0,-.02,.10)); box((.016,.02,.05),K2,e,(0,.12,.10)); box((.022,.06,.13),K2,e,(0,.09,-.05),(.15,0,0)); box((.026,.04,.10),K,e,(0,-.02,-.03),(-.35,0,0)); return e
def bush_hat(hd,z=.06,k=.94,col='#59643e',brim=.235):
    """soft field hat with a floppy brim"""
    r=lambda zz,w,d,n=11,wv=0:[(x*k,y*k,z+zz*k+wv*math.sin(3*i)) for i,(x,y,_) in enumerate(ring_z(0,w,d,n))]; c=mat(col); loft([r(-.035,brim,brim*1.06,11,.010),r(-.018,brim,brim*1.06,11,.010),r(.012,.158,.178)],c,None,hd); loft([r(.0,.158,.178),r(.10,.150,.168),r(.125,.10,.115)],c,None,hd); loft([r(.012,.163,.183),r(.038,.161,.181)],mat('#454d30'),None,hd)
FIELD=('#66714a','#5d6843')
def marine(skin,hair='#3b2a1c',hat='#59643e',pack=True,rifle=True,bandage=(),shirt=FIELD[0],pants=FIELD[1],parent=None,loc=(0,0,0),rot=0,h=1.78):
    """1967 field Marine: plain green utilities, webbing, soft hat. bandage: any of head armL armR legL legR. J['gun'] is the rifle if carried"""
    J=fig(shirt,pants,skin,hair,None,None,parent,loc,rot,h); b=J['body']; Wb,Bg=mat('#434a2f'),mat('#efe7d6')
    if hat: bush_hat(J['head'],col=hat)
    for sx in (1,-1): box((.045,.025,.46),Wb,b,(sx*.10,.142,.25),(.05,0,0)); box((.10,.06,.13),Wb,b,(sx*.12,.15,.02))
    box((.40,.30,.05),Wb,b,(0,0,.0))
    if pack: box((.34,.18,.42),mat('#505a38'),b,(0,-.22,.27)); tube((-.18,-.23,.50),(.18,-.23,.50),.07,.07,mat('#5a6240'),b,6)
    else: tube((-.17,-.15,.0),(-.17,-.15,-.17),.055,.05,mat('#505a38'),b,6)
    J['tie']={}
    for w in bandage:
        if w=='head': loft([[(x,y-.015,z) for x,y,z in ring_z(zz,.150,.163,9)] for zz in (.035,.095)],Bg,None,J['head'])
        elif w.startswith('arm'): J['tie'][w]=tube((0,0,-.10),(0,0,-.21),.077,.074,Bg,J[w],7)
        else: J['tie'][w]=tube((0,0,-.16),(0,0,-.30),.108,.100,Bg,J[w],7)
    if rifle: port(J)
    return J
def port(J,loc=(.13,.25,.13),d=(-.72,.42,-.38)):
    """rifle held across the body, both hands on it"""
    g=J['gun']=m16(J['body'],loc,d); q=V(d).normalized(); reach(J,'R',V(loc)+V((.02,-.02,-.04)),(.5,-.6,-.7)); reach(J,'L',V(loc)+q*.30+V((0,-.02,.01)),(-.6,-.3,-.8)); return g
def still(J,*names):
    for n in names or ('head','armL','armR','foreL','foreR','legL','legR','shinL','shinR','root'): ANIM.append((J[n],lambda t:None))
def march(J,path,rate=1.05,ph=0,stride=.42,limp=0,bob=.02,head=None):
    """walk along path(t)->(x,y,z,yaw). limp 0..1 stiffens the right leg and drops the body on it"""
    def fn(t):
        a=2*pi*rate*t+ph; s,c=math.sin(a),math.cos(a); x,y,z,yaw=path(t); k=1-.55*limp
        pose(J,legL=stride*s*k,legR=-stride*s*(1-.75*limp),shinL=-.10-.75*max(0,c)*k,shinR=-.10-.75*max(0,-c)*(1-.9*limp),body=(-.07-.16*limp,.10*limp*max(0,s),.05*s))
        J['root'].location=(x,y,z-bob*abs(s)-.035*limp*max(0,s)); J['root'].rotation_euler=(0,0,yaw)
        if head: J['head'].rotation_euler=head(t)
    ANIM.append((J['body'],fn)); still(J,'legL','legR','shinL','shinR','root','head')
def kneel(J,z=0,lean=-.18): pose(J,legL=1.45,shinL=-1.45,legR=-.05,shinR=-1.50,body=lean); J['root'].location.z=z-.42
def seat(J,z=0,lean=0,knees=1.35): pose(J,legL=knees,shinL=-1.35,legR=knees,shinR=-1.35,body=lean); J['root'].location.z=z+.40-.93*J['root'].scale[0]
def dog(parent=None,loc=(0,0,0),rot=0,coat='#a9794a',dark='#33281f'):
    """shepherd-type working dog, nose +Y, .62 m at the shoulder. Returns dict root head tail legs (empties)"""
    r=empty('dog',parent,loc,(0,0,rot)); C,K=mat(coat),mat(dark); J=dict(root=r)
    def s(y,w,z0,z1): return [(-w,y,(z0+z1)/2),(-w*.7,y,z1),(w*.7,y,z1),(w,y,(z0+z1)/2),(w*.6,y,z0),(-w*.6,y,z0)]
    loft([s(.36,.09,.38,.60),s(.26,.125,.29,.66),s(.0,.125,.31,.64),s(-.26,.12,.38,.62),s(-.38,.08,.42,.59)],[C,K],lambda p:1 if p.normal.z>.45 else 0,r,'dog')
    loft([s(-.04,.115,.44,.665),s(.10,.136,.30,.675),s(.17,.136,.285,.68)],mat('#4a5236'),None,r)   # harness
    h=J['head']=empty('dhead',r,(0,.33,.55)); tube((0,-.12,-.08),(0,.06,.13),.115,.085,C,h,8); loft([[(x,.02+y,z+.17) for x,y,z in q] for q in ([(-.065,0,.01),(-.05,0,.10),(.05,0,.10),(.065,0,.01),(.04,0,-.04),(-.04,0,-.04)],[(-.075,.10,.01),(-.05,.10,.095),(.05,.10,.095),(.075,.10,.01),(.045,.10,-.045),(-.045,.10,-.045)],[(-.04,.16,.0),(-.03,.16,.045),(.03,.16,.045),(.04,.16,.0),(.03,.16,-.045),(-.03,.16,-.045)],[(-.026,.29,.0),(-.02,.29,.025),(.02,.29,.025),(.026,.29,.0),(.018,.29,-.03),(-.018,.29,-.03)])],[C,K],lambda p:1 if p.center.y>.20 else 0,h)
    ico(.02,mat('#15110f'),h,(0,.315,.18),1)
    for sx in (1,-1):
        obj('ear',[(sx*.018,.03,.255),(sx*.072,.03,.24),(sx*.045,.0,.24),(sx*.060,.035,.335)],[(0,1,3),(1,2,3),(2,0,3)],K,None,h); box((.012,.016,.014),mat('#120d0a'),h,(sx*.05,.145,.215))
        for y,n in ((.26,'F'),(-.30,'B')):
            l=J[n+('R' if sx>0 else 'L')]=empty('leg',r,(sx*.07,y,.42)); 
            if n=='F': tube((0,0,.06),(0,0,-.20),.066,.042,C,l,5); tube((0,0,-.20),(0,.0,-.39),.040,.034,C,l,5)
            else: tube((0,0,.08),(0,.05,-.16),.092,.046,C,l,5); tube((0,.05,-.16),(0,-.05,-.28),.044,.034,C,l,5); tube((0,-.05,-.28),(0,-.02,-.39),.034,.033,C,l,5)
            box((.055,.09,.035),C,l,(0,.02,-.40))
    t=J['tail']=empty('tail',r,(0,-.37,.54)); tube((0,0,0),(0,-.17,-.16),.04,.05,K,t,5); tube((0,-.17,-.16),(0,-.30,-.18),.05,.012,K,t,5); return J
def moh_navy(par):
    """Medal of Honor as the Navy and Marine Corps wear it: star, one point down, hung from an anchor on a pale blue neck ribbon"""
    G,G2,G3,B,W,K=mat('#d9a441'),mat('#f3cd72'),mat('#b27f2e'),mat('#7fb4dc'),mat('#f6f4ec'),mat('#8a5f24')
    def st(R,q,y): return [((R if i%2==0 else R*q)*math.sin(pi*i/5+pi),y,(R if i%2==0 else R*q)*math.cos(pi*i/5+pi)) for i in range(10)]
    loft([st(1,.52,.06),st(1,.52,-.04),st(.90,.50,-.09)],[G,G2],lambda p:1 if p.normal.y<-.3 else 0,par)
    for i in range(5):
        a=2*pi*i/5+pi
        for d in (-.10,0,.10): ico(.075 if d else .09,G2,par,(math.sin(a+d)*1.02,-.01,math.cos(a+d)*1.02),1,scale=(1,.6,1))
        for k in range(3): ico(.055,G3,par,(math.sin(a)*(.52+.12*k),-.10,math.cos(a)*(.52+.12*k)),1,scale=(1,.5,1))
    n=20; loft([[(R*math.sin(2*pi*i/n),y,R*math.cos(2*pi*i/n)) for i in range(n)] for R,y in ((.47,-.06),(.47,-.13),(.42,-.145))],G,None,par); loft([[(R*math.sin(2*pi*i/n),y,R*math.cos(2*pi*i/n)) for i in range(n)] for R,y in ((.37,-.14),(.36,-.16))],G3,None,par)
    for i in range(34): a=2*pi*i/34; ico(.017,G2,par,(.42*math.sin(a),-.15,.42*math.cos(a)),1)
    # two standing figures, kept as plain relief
    for pts in ([(-.03,-.26),(-.18,-.26),(-.15,-.04),(-.20,.06),(-.13,.13),(-.14,.21),(-.09,.27),(-.03,.22),(-.05,.13),(.02,.08),(-.02,-.02)],[(.08,-.26),(.22,-.24),(.17,-.10),(.21,.0),(.13,.07),(.05,.02),(.07,-.10)]): loft([[(x,-.155,z) for x,z in pts],[(x*.96,-.19,z*.96) for x,z in pts]],G2,None,par)
    ico(.09,G2,par,(-.235,-.17,.03),1,scale=(.7,.4,1.2))
    # anchor above
    A=empty('anchor',par,(0,0,1.14)); tube((0,0,-.30),(0,0,.34),.055,.045,G,A,6); tube((-.26,0,.20),(.26,0,.20),.035,.035,G,A,5)
    P=[V((.42*math.sin(a),0,-.02-.34*math.cos(a))) for a in [-1.35+2.7*i/8 for i in range(9)]]
    for a,b in zip(P,P[1:]): tube(a,b,.05,.05,G,A,5)
    for sx in (1,-1): obj('fluke',[(sx*.30,-.04,.0),(sx*.52,-.04,-.02),(sx*.44,-.04,.17),(sx*.42,.04,.02)],[(0,1,2),(0,1,3),(1,2,3),(2,0,3)],G2,None,A)
    for i in range(12): a,b=2*pi*i/12,2*pi*(i+1)/12; tube((.10*math.cos(a),0,.43+.10*math.sin(a)),(.10*math.cos(b),0,.43+.10*math.sin(b)),.025,.025,G2,A,4)
    # ribbon with the pad of thirteen stars
    p=[(.23,-.30),(.42,0),(.23,.30),(-.23,.30),(-.42,0),(-.23,-.30)]; loft([[(x*1.2,y,1.96+z*1.05) for x,z in p] for y in (.05,-.09)],B,None,par)
    S=[(0,0)]+[(.13*math.cos(pi*i/3),.13*math.sin(pi*i/3)) for i in range(6)]+[(.26*math.cos(pi*i/3+pi/6),.23*math.sin(pi*i/3+pi/6)) for i in range(6)]
    for x,z in S: q=[((.045 if i%2==0 else .018)*math.sin(pi*i/5)+x*1.15,-.10,(.045 if i%2==0 else .018)*math.cos(pi*i/5)+1.96+z*1.05) for i in range(10)]; obj('star',[(x*1.15,-.105,1.96+z*1.05)]+q,[(0,i+1,(i+1)%10+1) for i in range(10)],W,None,par)
    for sx in (1,-1): loft([[(sx*.12,.02,2.18),(sx*.50,.02,2.00),(sx*.50,-.05,2.00),(sx*.12,-.05,2.18)],[(sx*1.15,.15,3.9),(sx*1.62,.15,3.72),(sx*1.62,.08,3.72),(sx*1.15,.08,3.9)],[(sx*1.7,.5,6.0),(sx*2.2,.5,6.0),(sx*2.2,.43,6.0),(sx*1.7,.43,6.0)]],B,None,par)
def lean():
    """same picture, cheaper shaders: rebuilds every plain material as one emission that works out sun, shadow, sky light and fog itself. Call after the scene is built (story.py: LEAN=True)"""
    if _REAL[0]: return   # real.finish() does this work, called by run.py
    for k_,m in MATS.items():
        if len(k_)!=4: continue   # a story's own special material
        col,emit,alpha,fog=k_
        if alpha<1 or LOOK.get('rim'): continue
        n=m.node_tree.nodes; l=m.node_tree.links; n.clear(); c=hexc(col); f=LOOK.get('fogd') if fog else 0; F=hexc(LOOK['fog'])
        out=n.new('ShaderNodeOutputMaterial'); e=n.new('ShaderNodeEmission')
        def vm(op,*a):
            q=n.new('ShaderNodeVectorMath'); q.operation=op
            for i,x in enumerate(a):
                if isinstance(x,(tuple,list)): q.inputs[i].default_value=x
                else: l.new(x,q.inputs[i])
            return q.outputs[0]
        def ma(op,*a):
            q=n.new('ShaderNodeMath'); q.operation=op
            for i,x in enumerate(a):
                if isinstance(x,(int,float)): q.inputs[i].default_value=x
                else: l.new(x,q.inputs[i])
            return q.outputs[0]
        if f: cam=n.new('ShaderNodeCameraData'); k=ma('EXPONENT',ma('MULTIPLY',cam.outputs['View Distance'],-1/(f*(3 if emit else 1))))
        if emit:
            if f: l.new(vm('MULTIPLY_ADD',k,tuple(a*emit-b for a,b in zip(c,F)),F),e.inputs[0])
            else: e.inputs[0].default_value=(*c,1); e.inputs[1].default_value=emit
            l.new(e.outputs[0],out.inputs[0])
        else:
            up,dn=[tuple(a*b for a,b in zip(hexc(LOOK[q]),c)) for q in ('amb_up','amb_dn')]; g=n.new('ShaderNodeNewGeometry'); s=n.new('ShaderNodeSeparateXYZ'); l.new(g.outputs['Normal'],s.inputs[0])
            a_=vm('MULTIPLY_ADD',s.outputs[2],tuple((u-d)/2 for u,d in zip(up,dn)),tuple((u+d)/2 for u,d in zip(up,dn))); w=None
            if LOOK.get('ao'):
                ao=n.new('ShaderNodeAmbientOcclusion'); ao.samples=1; ao.inputs['Distance'].default_value=LOOK['ao']; q=LOOK.get('ao_dark',.35); w=ma('MULTIPLY_ADD',ao.outputs['AO'],1-q,q)
            sd=V(LOOK['sun']).normalized(); E_=LOOK.get('sunp',3.2)/pi; sc=tuple(a*b*E_ for a,b in zip(hexc(LOOK['sunc']),c))   # the sun by hand: one shadow ray, no light sampling, no bounce
            dt=n.new('ShaderNodeVectorMath'); dt.operation='DOT_PRODUCT'; l.new(g.outputs['Normal'],dt.inputs[0]); dt.inputs[1].default_value=sd; rc=n.new('ShaderNodeRaycast'); xy=n.new('ShaderNodeCombineXYZ'); [setattr(xy.inputs[i],'default_value',sd[i]) for i in range(3)]; l.new(xy.outputs[0],rc.inputs['Direction']); rc.inputs['Length'].default_value=20000
            lit=ma('MULTIPLY',ma('MAXIMUM',dt.outputs['Value'],0),ma('SUBTRACT',1,rc.outputs['Is Hit'])); 
            if w: a_=vm('MULTIPLY',w,a_)
            a_=vm('MULTIPLY_ADD',lit,sc,a_)
            if f: fo=n.new('ShaderNodeVectorMath'); fo.operation='SCALE'; fo.inputs[0].default_value=F; l.new(ma('SUBTRACT',1,k),fo.inputs['Scale']); a_=vm('MULTIPLY_ADD',k,a_,fo.outputs[0])
            l.new(a_,e.inputs[0]); l.new(e.outputs[0],out.inputs[0])
        m.cycles.emission_sampling='NONE'
    for o in bpy.data.objects:
        if o.type=='MESH': o.visible_raycast=o.visible_shadow
    bpy.data.objects['sun'].hide_render=not(LOOK.get('rim') or any(len(k)!=4 or k[2]<1 for k in MATS))   # materials left alone above still need the lamp

# ---- realism layer: instancing, surfaces, wet ground, bloom, light beams (does nothing unless REAL)
from real import surface,lamp,kit,scatter,litter,street
