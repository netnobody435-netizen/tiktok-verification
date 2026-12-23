"""Low-poly toolkit for Blender (works headless via bpy, or inside Blender / Blender MCP)."""
import bpy, math, random
from mathutils import Vector as V, Matrix, Euler, noise
pi=math.pi
def hexc(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)
LOOK={}; MATS={}; ANIM=[]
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
def zero(name='Zero'):
    r=empty(name); G,L,R,D,GL=mat('#4d6b4b'),mat('#b9bdb0'),mat('#c0241c'),mat('#22252a'),mat('#a9cfdd')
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
def pixel_fx(name,loc,size,t0=0,face=(0,-1),cell=11,speed=1,cols=7,glow=1.1,depth=.5,parent=None,opts=None):
    """a pixelfx effect rebuilt as faceted puffs. name like 'explosions/big-explosion' (list: node ~/.warstory/pixelfx/tools/list.mjs <word>).
    size = metres per cell. face = ground direction toward the camera. Only fire, smoke, dirt, water and weather: no game magic or UI."""
    D=_bake('fx_bake.mjs',(name,cell,30,cols,json.dumps(opts or {}))); fy=V((face[0],face[1],0)).normalized(); rt=V((-fy.y,fy.x,0)); pools=[]
    def rgb(c): return [int(c[i:i+2],16) for i in (1,3,5)]
    def hot(c): r,g,b=rgb(c); return r>120 and r-b>48
    fire=('#e2401a','#ff7a1a','#ffb52e','#fff0a0')   # the averaged cells come out muddy: put fire back on this look's own ramp
    for k,c in enumerate(D['palette']):
        n=max(sum(q[2]==k for q in f) for f in D['frames']); h=hot(c)
        if h: c=fire[min(3,max(0,int((sum(rgb(c))-260)/75)))]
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
