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
def lean():
    """same picture, cheaper shaders: rebuilds every plain material as one emission that works out sun, shadow, sky light and fog itself. Call after the scene is built (story.py: LEAN=True)"""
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

