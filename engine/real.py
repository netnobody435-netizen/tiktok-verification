"""Realism layer: 1 instancing, 2 surfaces, 3 wet reflections, 4 bloom, 5 light beams. On only for stories with REAL=True in story.py.
Everything stays flat-faceted: the shapes are low-poly, the light and the surfaces are not. See 'Realism layer' in TOOLKIT.md."""
import bpy, math, random
from mathutils import Vector as V
import lp                       # lp imports this file at its end: use lp.<name> inside functions only
pi=math.pi
SURF={}                         # '#hex' -> surface kind, for models whose colours you do not pass in yourself
KINDS=('brick','block','wood','metal','plaster','earth','cloth')
def surface(kind,*cols):
    """give existing colours a surface everywhere they are used: surface('metal','#6a7046','#565c39'). For your own shapes write mat('#96584a@brick')."""
    assert kind in KINDS,kind
    for c in cols: SURF[c]=kind
def lamp(loc,col='#ffb060',power=6,r=9,cone=None,flick=0,seed=1,on=None,beam=1,shadow=True):
    """a light that really lights what is near it, and shows in the mist. At most 4 a shot. power 3 candle, 8 street lamp or fire, 20 burning house.
    r = reach in metres. cone=(direction, half angle in degrees) makes a torch, headlamp or window beam. flick 0..1 = fire flicker. on(t) -> 0..1. beam = how much it shows in the air."""
    L=lp.LOOK.setdefault('_lamps',[]); assert len(L)<4,'at most 4 lamps in a shot'
    g=bpy.data.node_groups.new(f'lamp{len(L)}','ShaderNodeTree'); g.interface.new_socket('v',in_out='OUTPUT',socket_type='NodeSocketFloat'); v=g.nodes.new('ShaderNodeValue'); v.outputs[0].default_value=1; g.links.new(v.outputs[0],g.nodes.new('NodeGroupOutput').inputs[0]); s=v.outputs[0]
    if flick or on:
        N=lp.noise; lp.ANIM.append((s,lambda t:setattr(s,'default_value',(on(t) if on else 1)*(1+flick*(.55*N.noise(V((t*5,seed,0)))+.35*N.noise(V((t*13,seed,4))))))))
    L.append(dict(loc=V(loc),col=lp.hexc(col),p=power,r=r,cone=cone,g=g,beam=beam,shadow=shadow))
# ---------------------------------------------------------------- small shader-writing helper
class N_:
    def __init__(s,m): s.t=m.node_tree; s.n=s.t.nodes; s.l=s.t.links; s.n.clear(); s.c={}
    def new(s,k): return s.n.new(k)
    def once(s,k):
        if k not in s.c: s.c[k]=s.n.new(k)
        return s.c[k]
    def put(s,sock,x):
        if isinstance(x,bpy.types.NodeSocket): s.l.new(x,sock)
        elif isinstance(x,(int,float)) and hasattr(sock.default_value,'__len__'): sock.default_value=(x,)*len(sock.default_value)
        else: sock.default_value=x
    def f(s,op,*a,clamp=False):
        q=s.n.new('ShaderNodeMath'); q.operation=op; q.use_clamp=clamp; [s.put(q.inputs[i],x) for i,x in enumerate(a)]; return q.outputs[0]
    def v(s,op,*a):
        q=s.n.new('ShaderNodeVectorMath'); q.operation=op
        if op=='SCALE': s.put(q.inputs[0],a[0]); s.put(q.inputs['Scale'],a[1])
        else: [s.put(q.inputs[i],x) for i,x in enumerate(a)]
        return q.outputs['Value' if op in('DOT_PRODUCT','LENGTH','DISTANCE') else 'Vector']
    def xyz(s,x,y,z): q=s.n.new('ShaderNodeCombineXYZ'); [s.put(q.inputs[i],a) for i,a in enumerate((x,y,z))]; return q.outputs[0]
    def sep(s,x): q=s.n.new('ShaderNodeSeparateXYZ'); s.put(q.inputs[0],x); return q.outputs
    def step(s,x,a,b): q=s.n.new('ShaderNodeMapRange'); q.interpolation_type='SMOOTHSTEP'; s.put(q.inputs[0],x); q.inputs[1].default_value=a; q.inputs[2].default_value=b; return q.outputs[0]
    def mix(s,a,b,k): return s.f('ADD',s.f('MULTIPLY',a,s.f('SUBTRACT',1,k)),s.f('MULTIPLY',b,k))
    def noise(s,p,sc,d=2): q=s.n.new('ShaderNodeTexNoise'); s.put(q.inputs['Vector'],p); q.inputs['Scale'].default_value=sc; q.inputs['Detail'].default_value=d; return q.outputs[0]
    def cell(s,p,sc):    # one flat value per facet-like cell
        q=s.n.new('ShaderNodeTexVoronoi'); s.put(q.inputs['Vector'],p); q.inputs['Scale'].default_value=sc; return s.sep(q.outputs['Color'])[0],q.outputs['Distance']
    def ray(s,p,d,L): q=s.n.new('ShaderNodeRaycast'); s.put(q.inputs['Position'],p); s.put(q.inputs['Direction'],d); s.put(q.inputs['Length'],L); return q.outputs['Is Hit']
def _surf(S,kind,near):
    """-> (brightness factor, rust or dirt amount 0..1, height or None, shine, tightness). near fades detail out far away, so it never shimmers"""
    tc=S.once('ShaderNodeTexCoord'); P=tc.outputs['Object']; x,y,z=S.sep(P); nx,ny,nz=S.sep(tc.outputs['Normal'])
    side=S.f('GREATER_THAN',S.f('ABSOLUTE',nx),S.f('ABSOLUTE',ny)); flat=S.f('GREATER_THAN',S.f('ABSOLUTE',nz),.75)
    u=S.mix(x,y,S.f('MULTIPLY',side,S.f('SUBTRACT',1,flat))); w=S.mix(z,y,flat); uv=S.xyz(u,w,0); big=S.noise(P,.45,3)
    def amp(k,base=1): return S.f('ADD',base,S.f('MULTIPLY',k,near))
    if kind in('brick','block'):
        q=S.new('ShaderNodeTexBrick'); S.put(q.inputs['Vector'],uv); I=q.inputs; b=kind=='brick'; I['Scale'].default_value=1; I['Brick Width'].default_value=.30 if b else .95; I['Row Height'].default_value=.105 if b else .42; I['Mortar Size'].default_value=.011 if b else .014; I['Mortar Smooth'].default_value=.25
        I['Color1'].default_value=(.62,)*3+(1,); I['Color2'].default_value=(1.30,)*3+(1,); I['Mortar'].default_value=((1.45 if b else .5),)*3+(1,)
        c=S.sep(q.outputs['Color'])[0]; soot=S.step(big,.52,.72); return S.f('MULTIPLY',amp(S.f('SUBTRACT',c,1)),S.f('SUBTRACT',1,S.f('MULTIPLY',soot,.45))),0,S.f('MULTIPLY',q.outputs['Factor'],-.012),.05,12
    if kind=='wood':     # boards 14 cm wide with grain along the longer way
        b=S.f('DIVIDE',u,.14); k=S.f('FLOOR',b); e=S.f('ABSOLUTE',S.f('SUBTRACT',S.f('FRACT',b),.5)); wn=S.new('ShaderNodeTexWhiteNoise'); wn.noise_dimensions='1D'; S.put(wn.inputs['W'],k)
        g=S.noise(S.xyz(S.f('MULTIPLY',u,34),S.f('MULTIPLY',w,1.6),k),1,2); gap=S.step(e,.44,.485); t=S.f('ADD',S.f('MULTIPLY',S.f('SUBTRACT',wn.outputs['Value'],.5),.42),S.f('MULTIPLY',S.f('SUBTRACT',g,.5),.9))
        return amp(S.f('SUBTRACT',t,S.f('MULTIPLY',gap,.6))),0,S.f('MULTIPLY',gap,-.012),.06,14
    if kind=='metal':    # paint worn through to rust, streaks running down
        st=S.noise(S.xyz(S.f('MULTIPLY',u,5),S.f('MULTIPLY',w,.8),0),1,3); m=S.noise(P,2.6,4); r=S.step(S.f('ADD',S.f('MULTIPLY',m,.72),S.f('MULTIPLY',st,.28)),.55,.61)
        return amp(S.f('MULTIPLY',S.f('SUBTRACT',big,.5),.7)),S.f('MULTIPLY',r,near),S.f('MULTIPLY',r,-.006),.55,38
    if kind=='plaster':  # stains, and patches fallen off
        r=S.step(S.noise(P,.9,4),.60,.625); st=S.noise(S.xyz(S.f('MULTIPLY',u,2.6),S.f('MULTIPLY',w,.35),3),1,3)
        return S.f('MULTIPLY',amp(S.f('MULTIPLY',S.f('SUBTRACT',st,.5),.75)),S.f('SUBTRACT',1,S.f('MULTIPLY',S.f('MULTIPLY',r,near),.38))),0,S.f('MULTIPLY',r,-.02),.04,10
    if kind=='cloth':
        a,_=S.cell(P,9); return amp(S.f('ADD',S.f('MULTIPLY',S.f('SUBTRACT',a,.5),.16),S.f('MULTIPLY',S.f('SUBTRACT',big,.5),.5))),0,None,0,1
    a,d=S.cell(P,5.5); b,_=S.cell(P,1.3)   # earth: clods and stones as flat chips
    return amp(S.f('ADD',S.f('MULTIPLY',S.f('SUBTRACT',a,.5),.42),S.f('ADD',S.f('MULTIPLY',S.f('SUBTRACT',b,.5),.18),S.f('MULTIPLY',S.f('SUBTRACT',big,.5),.5)))),0,S.f('MULTIPLY',d,-.05),.05,9
GROUND=('terrain','ground','lz','road')
def _paint(k_,m):
    col,emit,alpha,fog=k_; LK=lp.LOOK; h=lp.hexc; S=N_(m); c=h(col); F=h(LK['fog']); f=LK.get('fogd') if fog else 0; out=S.new('ShaderNodeOutputMaterial'); em=S.new('ShaderNodeEmission'); S.l.new(em.outputs[0],out.inputs[0])
    dist=S.once('ShaderNodeCameraData').outputs['View Distance']; k=S.f('EXPONENT',S.f('MULTIPLY',dist,-1/(f*(3 if emit else 1)))) if f else 1.0
    if emit:
        if f: S.put(em.inputs[0],S.v('MULTIPLY_ADD',k,tuple(a*emit-b for a,b in zip(c,F)),F))
        else: em.inputs[0].default_value=(*c,1); em.inputs[1].default_value=emit
        if emit>=1 and LK.get('bloom',1) and col not in LK.get('dull',()):   # what glows goes to its own channel, so white walls and sky never do
            a=S.new('ShaderNodeOutputAOV'); a.aov_name='glow'; S.put(a.inputs[0],S.v('SCALE',tuple(x*emit**2 for x in c),k))
        m.cycles.emission_sampling='NONE'; return
    kind=col.split('@')[1] if '@' in col else SURF.get(col) or LK.get('_auto',{}).get(col); g=S.once('ShaderNodeNewGeometry'); Nn=g.outputs['Normal']; P=g.outputs['Position']; I=g.outputs['Incoming']; A=c; sh=0
    if kind:
        assert kind in KINDS,f'unknown surface {col}'; reach={'brick':55,'wood':38,'metal':70,'cloth':18,'earth':30}.get(kind,80); near=S.f('SUBTRACT',1,S.step(dist,reach*.35,reach)); q,rust,H,sh,ti=_surf(S,kind,near); A=S.v('SCALE',c,q)
        if not isinstance(rust,int): A=S.v('ADD',S.v('SCALE',A,S.f('SUBTRACT',1,rust)),S.v('SCALE',(.125,.052,.024),rust)); sh=S.f('MULTIPLY',S.f('SUBTRACT',1,S.f('MULTIPLY',rust,.9)),sh)
        if H is not None and LK.get('bump',1): b=S.new('ShaderNodeBump'); b.inputs['Distance'].default_value=1; S.put(b.inputs['Strength'],S.f('MULTIPLY',near,LK.get('bump',1))); S.put(b.inputs['Height'],H); Nn=b.outputs[0]
    nz=S.sep(Nn)[2]; wet=LK.get('wet') if kind=='earth' or col in (LK.get('wet') or {}).get('cols',()) else None
    if wet:   # flat water lying in the hollows: level, whatever the facet under it does
        pu=S.noise(S.v('MULTIPLY',P,(1,1,0)),1/wet.get('size',5),2); lo=.70-.45*wet.get('amount',.5); W=S.f('MULTIPLY',S.step(pu,lo,lo+.035),S.step(S.sep(g.outputs['True Normal'])[2],.80,.93)); A=S.v('SCALE',A,S.f('SUBTRACT',1,S.f('MULTIPLY',S.step(pu,lo-.12,lo+.02),.45)))
    up,dn=h(LK['amb_up']),h(LK['amb_dn']); L=S.v('MULTIPLY_ADD',nz,tuple((a-b)/2 for a,b in zip(up,dn)),tuple((a+b)/2 for a,b in zip(up,dn)))
    if LK.get('ao'):
        ao=S.new('ShaderNodeAmbientOcclusion'); ao.samples=1; ao.inputs['Distance'].default_value=LK['ao']; q=LK.get('ao_dark',.35); L=S.v('SCALE',L,S.f('MULTIPLY_ADD',ao.outputs['AO'],1-q,q))
    sd=V(LK['sun']).normalized(); E=LK.get('sunp',3.2)/pi; sc=tuple(a*E for a in h(LK['sunc'])); vis=S.f('SUBTRACT',1,S.ray(P,S.xyz(*sd),20000)); lit=S.f('MULTIPLY',S.f('MAXIMUM',S.v('DOT_PRODUCT',Nn,tuple(sd)),0),vis); L=S.v('MULTIPLY_ADD',lit,sc,L)
    for q in LK.get('_lamps',()):
        d=S.v('SUBTRACT',tuple(q['loc']),P); r=S.v('LENGTH',d); u=S.v('NORMALIZE',d); a=S.f('DIVIDE',q['p'],S.f('ADD',S.f('MULTIPLY',r,r),1.2)); a=S.f('MULTIPLY',a,S.f('SUBTRACT',1,S.step(r,q['r']*.45,q['r']))); a=S.f('MULTIPLY',a,S.f('MAXIMUM',S.f('MULTIPLY_ADD',S.v('DOT_PRODUCT',Nn,u),.85,.15),0))
        if q['cone']: a=S.f('MULTIPLY',a,_cone(S,u,q))
        if q['shadow']: a=S.f('MULTIPLY',a,S.f('SUBTRACT',1,S.ray(P,u,S.f('SUBTRACT',r,.35))))
        gg=S.new('ShaderNodeGroup'); gg.node_tree=q['g']; L=S.v('MULTIPLY_ADD',S.f('MULTIPLY',a,gg.outputs[0]),q['col'],L)
    C=S.v('MULTIPLY',L,A)
    if not isinstance(sh,int) or sh>.045:   # highlight of the sun: tight on steel, wide and faint on wood
        hv=S.v('NORMALIZE',S.v('ADD',I,tuple(sd))); C=S.v('MULTIPLY_ADD',S.f('MULTIPLY',S.f('MULTIPLY',S.f('POWER',S.f('MAXIMUM',S.v('DOT_PRODUCT',Nn,hv),0),ti),lit),sh),sc,C)
    if f: C=S.v('MULTIPLY_ADD',k,C,S.v('SCALE',F,S.f('SUBTRACT',1,k)))
    S.put(em.inputs[0],C)
    if wet:
        gl=S.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value=wet.get('rough',0); gl.inputs['Color'].default_value=(.94,.96,1,1); rp=wet.get('ripple',.012); b=S.new('ShaderNodeBump'); b.inputs['Distance'].default_value=1; b.inputs['Strength'].default_value=1; b.inputs['Normal'].default_value=(0,0,1)
        tg=_time(); S.put(b.inputs['Normal'],S.xyz(0,0,1)); S.put(b.inputs['Height'],S.f('MULTIPLY',S.noise(S.v('ADD',S.v('MULTIPLY',P,(1,1,0)),S.xyz(0,0,S.f('MULTIPLY',_grp(S,tg),.9))),2.2,1),rp)); S.l.new(b.outputs[0],gl.inputs['Normal'])
        co=S.f('MAXIMUM',S.sep(I)[2],0); fr=S.f('ADD',.16,S.f('MULTIPLY',S.f('POWER',S.f('SUBTRACT',1,co),3),.78)); mi=S.new('ShaderNodeMixShader'); S.put(mi.inputs[0],S.f('MULTIPLY',S.f('MULTIPLY',W,fr),S.f('MULTIPLY',k,wet.get('mirror',1)),clamp=True)); S.l.new(em.outputs[0],mi.inputs[1]); S.l.new(gl.outputs[0],mi.inputs[2]); S.l.new(mi.outputs[0],out.inputs[0])
    m.cycles.emission_sampling='NONE'
def _grp(S,g): q=S.new('ShaderNodeGroup'); q.node_tree=g; return q.outputs[0]
def _time():
    g=bpy.data.node_groups.get('clock')
    if not g:
        g=bpy.data.node_groups.new('clock','ShaderNodeTree'); g.interface.new_socket('v',in_out='OUTPUT',socket_type='NodeSocketFloat'); v=g.nodes.new('ShaderNodeValue'); g.links.new(v.outputs[0],g.nodes.new('NodeGroupOutput').inputs[0]); s=v.outputs[0]; lp.ANIM.append((s,lambda t:setattr(s,'default_value',t)))
    return g
def _cone(S,u,q):   # u points from the place to the lamp
    d,a=q['cone']; c=math.cos(math.radians(a)); return S.step(S.f('MULTIPLY',S.v('DOT_PRODUCT',u,tuple(V(d).normalized())),-1),c,c+(1-c)*.55)
# ---------------------------------------------------------------- finishing a shot
def finish():
    """called by run.py after the shot is built"""
    s=bpy.context.scene; LK=lp.LOOK; au=LK['_auto']={}; used={k for k in SURF}
    for o in s.objects:
        if o.type=='MESH' and o.name.split('.')[0] in GROUND and not LK.get('plain'):
            for m in o.data.materials:
                for k,q in lp.MATS.items():
                    if q==m and len(k)==4 and k[0] not in used: au[k[0]]='earth'
    wet=LK.get('wet')
    for k_,m in list(lp.MATS.items()):
        if len(k_)!=4 or k_[2]<1 or LK.get('rim'): continue
        _paint(k_,m)
    for o in bpy.data.objects:
        if o.type in('MESH','FONT'): o.visible_raycast=o.visible_shadow; o.visible_glossy=bool(wet); o.visible_diffuse=False
    bpy.data.objects['sun'].hide_render=not(LK.get('rim') or any(len(k)!=4 or k[2]<1 for k in lp.MATS))
    if wet: s.cycles.max_bounces=1; s.cycles.glossy_bounces=1; s.cycles.diffuse_bounces=0; s.cycles.blur_glossy=0; s.world.cycles_visibility.glossy=True
    if LK.get('bloom',1) and any(k[1]>=1 for k in lp.MATS if len(k)==4): _bloom(s,LK.get('bloom',1))
    lp.LOOK['_vol']=_beams(s) if LK.get('beams',.35) and (LK.get('fogd') or LK.get('beams')) else None
def _bloom(s,k):
    vl=s.view_layers[0]; vl.aovs.add().name='glow'; g=bpy.data.node_groups.new('post','CompositorNodeTree'); s.compositing_node_group=g; g.interface.new_socket('Image',in_out='OUTPUT',socket_type='NodeSocketColor'); n,l=g.nodes,g.links
    r=n.new('CompositorNodeRLayers'); o=n.new('NodeGroupOutput'); prev=r.outputs['Image']
    for size,w in ((.35,.55),(.8,.75)):   # a tight core and a wide spill
        q=n.new('CompositorNodeGlare'); I=q.inputs; I['Type'].default_value='Bloom'; I['Quality'].default_value='Low'; I['Threshold'].default_value=0; I['Size'].default_value=size; I['Strength'].default_value=1; l.new(r.outputs['glow'],I['Image']); m=n.new('ShaderNodeMix'); m.data_type='RGBA'; m.blend_type='ADD'; m.inputs[0].default_value=w*k; m.clamp_result=False; l.new(prev,m.inputs[6]); l.new(q.outputs['Glare'],m.inputs[7]); prev=m.outputs[2]
    l.new(prev,o.inputs[0]); s.render.use_compositing=True
def _beams(s):
    """a second, quarter-size picture of only the light in the air: sun shafts between things, cones of lamps"""
    LK=lp.LOOK; b=LK.get('beams',.35); m=bpy.data.materials.new('air'); m.use_nodes=True; S=N_(m); g=S.once('ShaderNodeNewGeometry'); P,I=g.outputs['Position'],g.outputs['Incoming']; ln=S.once('ShaderNodeLightPath').outputs['Ray Length']; far=LK.get('beam_far',45); D=S.f('MINIMUM',ln,far); K=4
    cam=S.v('MULTIPLY_ADD',I,S.xyz(ln,ln,ln),P); wn=S.new('ShaderNodeTexWhiteNoise'); wn.noise_dimensions='2D'; S.put(wn.inputs['Vector'],S.v('MULTIPLY',S.once('ShaderNodeTexCoord').outputs['Window'],(7919.3,6271.7,0))); rn=wn.outputs['Value']
    sd=V(LK['sun']).normalized(); top=LK.get('mist',5); tot=(0,0,0); sun=S.f('MULTIPLY_ADD',S.f('POWER',S.f('MAXIMUM',S.f('MULTIPLY',S.v('DOT_PRODUCT',I,tuple(sd)),-1),0),5),2.2,.35)   # beams are strongest when you look towards the sun
    for i in range(K):
        t=S.f('MULTIPLY',D,S.f('DIVIDE',S.f('ADD',rn,i),K)); p=S.v('SUBTRACT',cam,S.v('SCALE',I,t)); den=S.f('EXPONENT',S.f('MULTIPLY',S.f('MAXIMUM',S.sep(p)[2],0),-1/top)); x=S.f('MULTIPLY',S.f('SUBTRACT',1,S.ray(p,S.xyz(*sd),400)),S.f('MULTIPLY',den,sun)); tot=S.v('MULTIPLY_ADD',x,tuple(a*b*.028*LK.get('sunp',3)/pi for a in lp.hexc(LK['sunc'])),tot)
        for q in LK.get('_lamps',()):
            if not q['beam']: continue
            d=S.v('SUBTRACT',tuple(q['loc']),p); r=S.v('LENGTH',d); a=S.f('DIVIDE',q['p']*q['beam']*b*.009,S.f('ADD',S.f('MULTIPLY',r,r),.8)); a=S.f('MULTIPLY',a,S.f('SUBTRACT',1,S.step(r,q['r']*.5,q['r'])))
            if q['cone']: a=S.f('MULTIPLY',S.f('MULTIPLY',a,3),_cone(S,S.v('NORMALIZE',d),q))
            if q['shadow']: a=S.f('MULTIPLY',a,S.f('SUBTRACT',1,S.ray(p,S.v('NORMALIZE',d),S.f('SUBTRACT',r,.35))))
            tot=S.v('MULTIPLY_ADD',S.f('MULTIPLY',a,_grp(S,q['g'])),q['col'],tot)
    e=S.new('ShaderNodeEmission'); S.put(e.inputs[0],S.v('SCALE',tot,S.f('DIVIDE',D,K))); S.l.new(e.outputs[0],S.new('ShaderNodeOutputMaterial').inputs[0]); m.cycles.emission_sampling='NONE'
    z=bpy.data.scenes.new('air'); z.render.engine='CYCLES'; c=z.cycles; c.samples=LK.get('beam_rays',16); c.use_adaptive_sampling=False; c.use_denoising=False; c.max_bounces=0; r=z.render; r.resolution_x,r.resolution_y=s.render.resolution_x,s.render.resolution_y; r.use_persistent_data=True; r.use_compositing=False; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGB'; r.image_settings.color_depth='16'; r.dither_intensity=0; z.view_settings.view_transform='Raw'; z.camera=s.camera; z.view_layers[0].material_override=m
    clear=set(q for k,q in lp.MATS.items() if len(k)==4 and (k[2]<1 or k[1]))
    for o in s.objects:
        if o.hide_render or o.type=='LIGHT' or o.name.split('.')[0] in('rain','tallgrass') or (o.type=='MESH' and o.data.materials and all(q in clear for q in o.data.materials)): continue
        z.collection.objects.link(o)
    d=lp.ico(1,lp.mat('#000000'),None,(0,0,0),3,name='airdome'); s.collection.objects.unlink(d); z.collection.objects.link(d); d.scale=(900,)*3; d.visible_shadow=d.visible_raycast=d.visible_glossy=False; cam_=s.camera; lp.ANIM.append((d,lambda t:setattr(d,'location',cam_.location)))
    return z
def shoot(path,pct):
    """LOOK['post'] = a function picture -> picture, laid over the finished frame: night goggles, blurred eyes (see `post` in stories/gerbeth)"""
    _shoot(path,pct); f=lp.LOOK.get('post')
    if f: import cv2; cv2.imwrite(path,f(cv2.imread(path)),[cv2.IMWRITE_JPEG_QUALITY,96])
def _shoot(path,pct):
    """the picture, then the light in the air laid over it"""
    import cv2,numpy as np,os
    s=bpy.context.scene; s.render.resolution_percentage=pct; s.render.filepath=path; bpy.ops.render.render(write_still=True); z=lp.LOOK.get('_vol')
    if not z: return
    q=f'/tmp/_air{os.getpid()}.png'; z.render.resolution_percentage=max(6,round(pct/4)); z.render.filepath=q; bpy.ops.render.render(write_still=True,scene=z.name)
    im=cv2.imread(path); a=cv2.imread(q,cv2.IMREAD_UNCHANGED).astype(np.float32)/65535; h,w=a.shape[:2]; a=np.clip(cv2.medianBlur(a,3),0,1)
    a=(a*a/(a+.9*cv2.GaussianBlur(a,(0,0),w/7)+1e-4))**(1/2.2)                      # keep the shafts, drop the even haze: the fog is already in the picture
    G=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY); g=cv2.resize(G,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255; r=max(3,w//45)*2+1; B=lambda x:cv2.blur(x,(r,r)); mg=B(g); vr=B(g*g)-mg*mg+4e-4; ma=B(a)   # guided filter: the light stops at the edge of a man, not around it
    k=np.dstack([(B(g*a[:,:,i])-mg*ma[:,:,i])/vr for i in range(3)]); c=ma-k*mg[:,:,None]; k,c=B(k),B(c); S=(im.shape[1],im.shape[0]); up=lambda x:cv2.resize(x,S,interpolation=cv2.INTER_LINEAR)
    k8,c8=up(k),up(c); a=cv2.add(cv2.multiply(k8,cv2.cvtColor(G,cv2.COLOR_GRAY2BGR),dtype=cv2.CV_32F),cv2.multiply(c8,(255,)*4)); a=cv2.convertScaleAbs(cv2.max(a,0))
    cv2.imwrite(path,cv2.add(im,cv2.multiply(a,255-im,scale=1/255)),[cv2.IMWRITE_JPEG_QUALITY,96])
# ---------------------------------------------------------------- 1 instancing: thousands of pieces for the price of a few
def kit(*objs):
    """turn finished objects into pieces for scatter(). They leave the scene themselves."""
    c=bpy.data.collections.new('kit'); bpy.context.view_layer.update()
    for i,o in enumerate(objs):
        o.data.transform(o.matrix_world); o.parent=None; o.matrix_world.identity(); o.name=f'k{i:03d}'
        for q in list(o.users_collection): q.objects.unlink(o)
        c.objects.link(o)
    return c
def scatter(K,pts,name='field',shadow=True):
    """K = kit(...). pts = [(which piece, (x,y,z), (rx,ry,rz), scale)], as many thousands as you like, all one object. scale may be (x,y,z)."""
    names=[o.name for o in K.objects]; order=sorted(range(len(names)),key=lambda i:names[i]); rank={i:k for k,i in enumerate(order)}
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(p[1]) for p in pts],[],[]); I=me.attributes.new('which','INT','POINT'); R=me.attributes.new('rot','FLOAT_VECTOR','POINT'); Z=me.attributes.new('size','FLOAT_VECTOR','POINT')
    I.data.foreach_set('value',[rank[p[0]%len(names)] for p in pts]); R.data.foreach_set('vector',[a for p in pts for a in p[2]]); Z.data.foreach_set('vector',[a for p in pts for a in ((p[3],)*3 if isinstance(p[3],(int,float)) else p[3])])
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); g=bpy.data.node_groups.new(name,'GeometryNodeTree'); g.interface.new_socket('G',in_out='INPUT',socket_type='NodeSocketGeometry'); g.interface.new_socket('G',in_out='OUTPUT',socket_type='NodeSocketGeometry'); n,l=g.nodes,g.links; a,b=n.new('NodeGroupInput'),n.new('NodeGroupOutput'); q=n.new('GeometryNodeInstanceOnPoints'); ci=n.new('GeometryNodeCollectionInfo'); ci.inputs['Collection'].default_value=K; ci.inputs['Separate Children'].default_value=True; ci.inputs['Reset Children'].default_value=True
    def at(nm,ty): x=n.new('GeometryNodeInputNamedAttribute'); x.data_type=ty; x.inputs[0].default_value=nm; return x.outputs[0]
    l.new(a.outputs[0],q.inputs['Points']); l.new(ci.outputs[0],q.inputs['Instance']); q.inputs['Pick Instance'].default_value=True; l.new(at('which','INT'),q.inputs['Instance Index']); l.new(at('rot','FLOAT_VECTOR'),q.inputs['Rotation']); l.new(at('size','FLOAT_VECTOR'),q.inputs['Scale']); l.new(q.outputs[0],b.inputs[0]); o.modifiers.new('field','NODES').node_group=g
    o.visible_shadow=shadow
    for k in K.objects: k.visible_shadow=shadow
    return o
def litter(kind,n,x=(-10,10),y=(2,30),z=None,seed=1,skip=None,size=1,cols=None):
    """a field of small things on the ground: stones, rubble, bricks, branches, tufts, leaves, shells. n up to about 6000. z(x,y) = height of the ground. skip(x,y)->True leaves a place clear."""
    rd=random.Random(seed); m=lp.mat; P=[]
    def c(d): return cols or d
    if kind=='stones': P=[lp.ico(.09,m(c(('#8d857a','#756e66','#9f968a'))[i%3]),None,sub=1,jit=.3,scale=(1.2,1,.7),seed=i) for i in range(6)]; r=(.4,2.2); tilt=.5
    elif kind=='rubble': P=[lp.box((rd.uniform(.16,.5),rd.uniform(.14,.36),rd.uniform(.08,.24)),m(c(('#9a8f82@plaster','#96584a@brick','#7f776d@plaster','#a86a54@brick'))[i%len(c((1,)*4))]),taper=rd.uniform(.6,.95)) for i in range(8)]; r=(.5,1.7); tilt=.9
    elif kind=='bricks': P=[lp.box((.215,.10,.065),m(q)) for q in c(('#96584a','#a86a54','#80483e'))]; r=(.95,1.05); tilt=.7
    elif kind=='branches': P=[lp.tube((-.5,0,.03),(.5,.06*(i-1),.04+.03*i),.028,.012,m(c(('#5d4836','#6d5641','#4c3b2d'))[i%3]),None,4) for i in range(3)]; r=(.4,1.6); tilt=.12
    elif kind=='shells': P=[lp.tube((-.045,0,.012),(.045,0,.012),.011,.009,m('#b98f45@metal'),None,6)]; r=(.9,1.1); tilt=.1
    elif kind=='leaves': P=[lp.obj('leaf',[(-.07,0,.01),(0,-.04,.03),(.08,0,.012),(0,.04,.03)],[(0,1,2),(0,2,3)],m(q)) for q in c(('#a5662f','#8a4a2a','#c08a3a','#6d5a30'))]; r=(.6,1.4); tilt=.3
    elif kind=='tufts':
        for q in c(('#7f9a4c','#8fa858','#6f8a44')):
            vs=[];fs=[]
            for i in range(9): a=rd.uniform(0,6.28); w=.022; h=rd.uniform(.2,.42); b=len(vs); ox,oy=rd.uniform(-.06,.06),rd.uniform(-.06,.06); vs+=[(ox-w*math.sin(a),oy+w*math.cos(a),0),(ox+w*math.sin(a),oy-w*math.cos(a),0),(ox+.16*math.cos(a),oy+.16*math.sin(a),h)]; fs.append((b,b+1,b+2))
            P.append(lp.obj('tuft',vs,fs,m(q)))
        r=(.6,1.6); tilt=.05
    else: raise ValueError(kind)
    Q=[];g=0
    while len(Q)<n and g<n*20:
        g+=1; a,b=rd.uniform(*x),rd.uniform(*y)
        if skip and skip(a,b): continue
        Q.append((rd.randrange(len(P)),(a,b,z(a,b) if z else 0),(rd.uniform(-tilt,tilt),rd.uniform(-tilt,tilt),rd.uniform(0,6.28)),size*rd.uniform(*r)))
    return scatter(kit(*P),Q,kind,shadow=kind not in('leaves','shells'))
def street(y=(0,72),x=6.5,floors=(2,4),ruin=.5,lit=.06,seed=1,walls=('#96584a@brick','#a86a54@brick','#b9a98e@plaster','#8b8378@block'),rubble=1500,wires=True):
    """a whole town street along Y out of a few repeated pieces: bays with windows, shop fronts, broken tops, lamp posts, wires, rubble. ruin 0 = whole, 1 = shelled out. lit = share of lamplit windows."""
    rd=random.Random(seed); m=lp.mat; BW,BH=3.0,3.3; T='#d8cdb8@plaster'; D='#1d1b20'; F='#5a4636@wood'
    def bay(w,kind):   # one bay, front on x=0 facing +X, from y 0 to 3, z 0 to 3.3
        P=[]; b=lambda sz,c,loc,rot=(0,0,0):P.append(lp.box(sz,m(c),None,loc,rot))
        if kind=='top': h=[rd.uniform(.3,2.6) for _ in range(5)]; vs=[];fs=[]; [vs.extend([(-.35,i*.75,0),(0,i*.75,0),(-.35,i*.75,h[i]),(0,i*.75,h[i])]) for i in range(5)]; [fs.extend([(4*i+1,4*i+5,4*i+7,4*i+3),(4*i,4*i+2,4*i+6,4*i+4),(4*i+2,4*i+3,4*i+7,4*i+6)]) for i in range(4)]; P.append(lp.obj('top',vs,fs+[(0,1,3,2),(16,18,19,17)],m(w)))
        elif kind=='shop': b((.35,.4,BH),w,(-.175,.2,BH/2)); b((.35,.4,BH),w,(-.175,2.8,BH/2)); b((.35,2.2,.7),w,(-.175,1.5,2.95)); b((.1,2.2,2.6),D,(-.32,1.5,1.3)); b((.10,2.2,.5),F,(-.05,1.5,.25)); b((.16,2.3,.42),F,(.05,1.5,2.75)); b((.06,.07,2.1),F,(-.06,1.1,1.5))
        else:
            b((.35,.9,BH),w,(-.175,.45,BH/2)); b((.35,.9,BH),w,(-.175,2.55,BH/2)); b((.35,1.2,.95),w,(-.175,1.5,.475)); b((.35,1.2,.65),w,(-.175,1.5,BH-.325)); b((.2,1.5,.12),T,(.03,1.5,.95)); b((.12,1.5,.2),T,(.02,1.5,2.72))
            if kind=='lit': P.append(lp.box((.04,1.2,1.7),lp.mat('#ffc673',1.2),None,(-.28,1.5,1.8)))
            else: b((.04,1.2,1.7),D,(-.33,1.5,1.8))
            if kind in('win','lit','shut'): b((.05,.06,1.7),T,(-.2,1.5,1.8)); b((.05,1.2,.06),T,(-.2,1.5,2.1)); [b((.05,.06,1.7),T,(-.2,q,1.8)) for q in(.93,2.07)]
            if kind=='shut': [b((.05,.58,1.65),'#5f7464@wood',(.03,q,1.8)) for q in(.60,2.40)]
            if kind=='board': [b((.05,1.5,.2),F,(.03,1.5,1.15+.33*i),(rd.uniform(-.12,.12),0,0)) for i in range(5)]
        return lp.merge(P)
    names=('win','hole','shut','board','lit','shop','top'); pcs=[bay(w,k) for w in walls for k in names]; Q=[]; nk=len(names)
    for sx in (-1,1):
        q=y[0]; last=-1
        while q<y[1]:
            w=rd.choice([i for i in range(len(walls)) if i!=last]); last=w; n=rd.randint(3,5); H=rd.randint(*floors); set_=rd.uniform(-.5,.35)
            cut=H
            for i in range(n):
                if rd.random()<ruin: cut=max(1,min(H,cut+rd.choice((-1,-1,1))))   # the broken top steps down and up, no lone towers
                for f in range(cut+1):
                    if f==cut:
                        if ruin<.05 or (cut==H and rd.random()>ruin): break
                        k='top'
                    elif f==0: k=rd.choice(('shop','win','board'))
                    else: k='lit' if rd.random()<lit else 'hole' if rd.random()<ruin else rd.choice(('win','shut','win','board' if ruin>.2 else 'win'))
                    Q.append((w*nk+names.index(k),(sx*(x+set_),q+i*BW+(BW if sx>0 else 0),f*BH),(0,0,pi if sx>0 else 0),1))
            q+=n*BW
    r=[scatter(kit(*pcs),Q,'street')]
    [lp.box((9,.4,H_*3.3),m('#4a4348@block'),None,(sx*(x+5),yy,H_*1.65)) for sx in(-1,1) for yy,H_ in ((y[0]-.3,floors[0]),(y[1]+2,floors[0]))]
    if rubble: r.append(litter('rubble',rubble,(-x-.2,x+.2),y,seed=seed+1,skip=lambda a,b:rd.random()>(abs(a)/x)**5*(.25+ruin)+.012,size=1.05))
    n=int((y[1]-y[0])/12); post=lp.merge([lp.tube((0,0,0),(0,0,4.6),.09,.05,m('#3b3d42@metal'),None,7),lp.tube((0,0,4.5),(.9,0,4.9),.035,.03,m('#3b3d42@metal'),None,5),lp.ico(.17,m('#c9c4b4'),None,(.9,0,4.75),1)]); r.append(scatter(kit(post),[(0,(sx*(x-1.4),y[0]+5+12*i+(6 if sx>0 else 0),0),(rd.uniform(-.12,.12)*ruin*2,rd.uniform(-.1,.1)*ruin*2,pi if sx>0 else 0),1) for i in range(n) for sx in(-1,1)],'posts'))
    if wires:
        B=lp.Batch()
        for i in range(n+2):
            yy=y[0]+4+rd.uniform(0,10)+i*9; a=V((-x,yy,rd.uniform(5.4,7))); b=V((x,yy+rd.uniform(-3,3),rd.uniform(5.4,7))); pt=[a.lerp(b,j/6)-V((0,0,1.1*(1-(j/3-1)**2))) for j in range(7)]; [B.tube(p,q_,.014,.014,'#26242a',3) for p,q_ in zip(pt,pt[1:])]
        B.done(name='wires')
    return r
