import bpy, math, random
from mathutils import Vector, Matrix, noise
random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
SC=bpy.context.scene; COL=SC.collection
M={}
def mat(n,c,r=.7,m=0,bump=None,var=0,vs=3,tr=0,spec=.5,emit=0,coords='Object',scale=(1,1,1),kind=None,c2=None):
    if n in M:return M[n]
    x=bpy.data.materials.new(n);x.use_nodes=True;N=x.node_tree.nodes;L=x.node_tree.links;b=[q for q in N if q.type=='BSDF_PRINCIPLED'][0]
    b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m;b.inputs['Transmission Weight'].default_value=tr;b.inputs['Specular IOR Level'].default_value=spec
    col=(*c,1);b.inputs['Base Color'].default_value=col
    if emit:b.inputs['Emission Color'].default_value=col;b.inputs['Emission Strength'].default_value=emit
    tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=scale;L.new(tc.outputs[coords],mp.inputs[0]);V=mp.outputs[0]
    def noi(s,d=6):
        q=N.new('ShaderNodeTexNoise');q.inputs['Scale'].default_value=s;q.inputs['Detail'].default_value=d;L.new(V,q.inputs['Vector']);return q
    src=None;h=None
    if kind=='brick':
        q=N.new('ShaderNodeTexBrick');q.inputs['Scale'].default_value=1;q.inputs['Brick Width'].default_value=.19;q.inputs['Row Height'].default_value=.09;q.inputs['Mortar Size'].default_value=.008;q.inputs['Color1'].default_value=col;q.inputs['Color2'].default_value=(*(c2 or c),1);q.inputs['Mortar'].default_value=(.45,.42,.38,1);L.new(V,q.inputs['Vector']);src=q.outputs['Color'];h=q.outputs['Fac'];hs=-1
    elif kind in('wood',):
        q=noi(4,8);q.inputs['Distortion'].default_value=.6;rm=N.new('ShaderNodeValToRGB');rm.color_ramp.elements[0].color=(*[v*.45 for v in c],1);rm.color_ramp.elements[1].color=(*[min(1,v*1.35) for v in c],1);rm.color_ramp.elements[0].position=.3;rm.color_ramp.elements[1].position=.72;L.new(q.outputs[0],rm.inputs[0]);src=rm.outputs[0];h=q.outputs[0];hs=1
    elif kind=='tile':
        q=N.new('ShaderNodeTexBrick');q.offset=0;q.inputs['Scale'].default_value=1;q.inputs['Brick Width'].default_value=.6;q.inputs['Row Height'].default_value=.6;q.inputs['Mortar Size'].default_value=.003;q.inputs['Color1'].default_value=col;q.inputs['Color2'].default_value=(*(c2 or c),1);q.inputs['Mortar'].default_value=(.3,.3,.3,1);L.new(V,q.inputs['Vector']);src=q.outputs['Color'];h=q.outputs['Fac'];hs=-1
    elif kind=='pebble':
        q=N.new('ShaderNodeTexVoronoi');q.inputs['Scale'].default_value=vs;L.new(V,q.inputs['Vector']);hsv=N.new('ShaderNodeMix');hsv.data_type='RGBA';hsv.inputs[6].default_value=col;hsv.inputs[7].default_value=(*(c2 or c),1);sp=N.new('ShaderNodeSeparateColor');L.new(q.outputs['Color'],sp.inputs[0]);L.new(sp.outputs[0],hsv.inputs[0]);src=hsv.outputs[2];h=q.outputs['Distance'];hs=-1
    if var:
        q=noi(vs if kind!='pebble' else 1.2,8);rm=N.new('ShaderNodeMapRange');rm.inputs[1].default_value=.3;rm.inputs[2].default_value=.7;rm.inputs[3].default_value=1-var;rm.inputs[4].default_value=1+var*.35;L.new(q.outputs[0],rm.inputs[0])
        mx=N.new('ShaderNodeVectorMath');mx.operation='SCALE';
        if src:L.new(src,mx.inputs[0])
        else:mx.inputs[0].default_value=c
        L.new(rm.outputs[0],mx.inputs['Scale']);src=mx.outputs[0]
    if src:L.new(src,b.inputs['Base Color'])
    if bump:
        bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump[0];bp.inputs['Distance'].default_value=bump[1]
        if h is None:q=noi(bump[2],8);h=q.outputs[0];hs=1
        if hs<0:bp.invert=True
        L.new(h,bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
    M[n]=x;return x
def obj(n,vs,fs,m,smooth=False):
    me=bpy.data.meshes.new(n);me.from_pydata(vs,[],fs);me.update();me.materials.append(m)
    if smooth:me.shade_smooth()
    o=bpy.data.objects.new(n,me);COL.objects.link(o);return o
def box(x,y,z,w,d,h,m,bev=0,rot=0):
    v=[(sx*w/2,sy*d/2,sz*h/2) for sz in(-1,1) for sy in(-1,1) for sx in(-1,1)]
    o=obj('b',v,[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)],m);o.location=(x+w/2,y+d/2,z+h/2);o.rotation_euler[2]=rot
    # van theo toa do that
    if bev:
        q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=3;q.limit_method='NONE'
    return o
def cyl(x,y,z,r,h,m,n=24,r2=None,smooth=True):
    r2=r if r2 is None else r2;v=[];f=[]
    for k,(q,zz) in enumerate(((r,0),(r2,h))):v+=[(q*math.cos(i/n*6.2832),q*math.sin(i/n*6.2832),zz) for i in range(n)]
    f=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]
    o=obj('c',v,f,m);o.location=(x,y,z)
    if smooth:
        for p in o.data.polygons[:n]:p.use_smooth=True
    return o
def tube(p,q,r,m,n=10,r2=None):
    p,q=Vector(p),Vector(q);d=q-p;o=cyl(0,0,0,r,d.length,m,n,r2);o.matrix_world=Matrix.Translation(p)@d.to_track_quat('Z','Y').to_matrix().to_4x4();return o
def wall(ax,x,y,z,L,T,H,ops,m):
    # ops: s0,s1,z0,z1 tuong doi z
    cur=0
    def seg(a,b,za,zb):
        if b-a>1e-4 and zb-za>1e-4:
            box(x+a,y,z+za,b-a,T,zb-za,m) if ax=='x' else box(x,y+a,z+za,T,b-a,zb-za,m)
    for a,b,za,zb in sorted(ops):
        seg(cur,a,0,H);seg(a,b,0,za);seg(a,b,zb,H);cur=b
    seg(cur,L,0,H)
def ton(x0,x1,y0,y1,za,zb,m,ax='x',pitch=.2,amp=.018,th=0):
    # tam ton song, doc theo truc ax (za o dau x0/y0)
    vs=[];fs=[]
    if ax=='x':n=int((y1-y0)/pitch*6);
    else:n=int((x1-x0)/pitch*6)
    for i in range(n+1):
        t=i/n;d=amp*max(-.4,math.sin(t*n/6*6.2832))
        if ax=='x':y=y0+(y1-y0)*t;vs+=[(x0,y,za+d),(x1,y,zb+d)]
        else:x=x0+(x1-x0)*t;vs+=[(x,y0,za+d),(x,y1,zb+d)]
    fs=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)]
    return obj('ton',vs,fs,m,True)
def inst(me,loc,rot=(0,0,0),s=1):
    o=bpy.data.objects.new('i',me);o.location=loc;o.rotation_euler=rot;o.scale=(s,s,s) if not hasattr(s,'__len__') else s;COL.objects.link(o);return o
def leafcluster(n,R,ll,lw,m,flat=.7,name='lc'):
    vs=[];fs=[]
    for i in range(n):
        d=Vector((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized()*R*random.uniform(.35,1);d.z*=flat
        q=Matrix.Rotation(random.uniform(0,6.28),3,'Z')@Matrix.Rotation(random.uniform(-1,.6),3,'Y')@Matrix.Rotation(random.uniform(-.6,.6),3,'X')
        k=len(vs);L=ll*random.uniform(.7,1.2);w=lw*random.uniform(.8,1.2)
        for p in((0,0,0),(L*.35,w/2,-.0),(L*.75,w*.4,-L*.08),(L,0,-L*.2),(L*.75,-w*.4,-L*.08),(L*.35,-w/2,0),(L*.5,0,L*.05)):vs.append(tuple(d+q@Vector(p)))
        fs+=[(k,k+1,k+6),(k+1,k+2,k+6),(k+2,k+3,k+6),(k+3,k+4,k+6),(k+4,k+5,k+6),(k+5,k,k+6)]
    me=bpy.data.meshes.new(name);me.from_pydata(vs,[],fs);me.materials.append(m);me.update();return me
def leafmat(n,c,t=.35):
    x=mat(n,c,.45,var=.45,vs=9);N=x.node_tree.nodes;L=x.node_tree.links;b=[q for q in N if q.type=='BSDF_PRINCIPLED'][0];o=[q for q in N if q.type=='OUTPUT_MATERIAL'][0]
    tr=N.new('ShaderNodeBsdfTranslucent');tr.inputs[0].default_value=(c[0]*1.8,c[1]*1.9,c[2]*.8,1);mx=N.new('ShaderNodeMixShader');mx.inputs[0].default_value=t;L.new(b.outputs[0],mx.inputs[1]);L.new(tr.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],o.inputs[0]);return x
WH=mat('tuong',(.80,.77,.70),.9,bump=(.25,.004,60),var=.06,vs=1.4)
WH2=mat('tuong2',(.62,.60,.55),.92,bump=(.3,.005,50),var=.14,vs=1.1)
BR=mat('gach',(.42,.15,.08),.9,bump=(.6,.006),kind='brick',c2=(.52,.22,.12),var=.15,vs=2,coords='Object')
WD=mat('go',(.30,.155,.07),.5,bump=(.15,.002),kind='wood',scale=(1,9,9))
WDY=mat('goy',(.30,.155,.07),.5,bump=(.15,.002),kind='wood',scale=(9,1,9))
WDZ=mat('goz',(.27,.13,.055),.45,bump=(.15,.002),kind='wood',scale=(9,9,1))
WO=mat('gocu',(.16,.105,.07),.8,bump=(.4,.004),kind='wood',scale=(8,1,8))
WOX=mat('gocux',(.16,.105,.07),.8,bump=(.4,.004),kind='wood',scale=(1,8,8))
TO=mat('ton',(.42,.44,.45),.42,.75,var=.25,vs=1.2)
CO=mat('betong',(.36,.355,.34),.75,bump=(.25,.004,25),var=.22,vs=1.3)
FL=mat('nenlang',(.33,.325,.31),.3,bump=(.05,.002,20),var=.18,vs=.9)
IN=mat('inox',(.75,.76,.77),.22,1)
SS=mat('sat',(.12,.125,.13),.45,.6)
TE=mat('covit',(.028,.115,.145),.4)
GL=mat('kinh',(.92,.97,.96),.02,0,tr=1)
ST=mat('daden',(.018,.018,.02),.16,var=.5,vs=60)
BG=mat('bonggio',(.40,.385,.36),.9,bump=(.3,.004,40),var=.15,vs=5)
BGD=mat('bonggiodo',(.48,.17,.085),.85,bump=(.3,.004,40),var=.18,vs=6)
DA=mat('dat',(.17,.12,.075),.95,bump=(.7,.03,6),var=.35,vs=1.5)
CE=mat('trang',(.85,.85,.83),.3)
BA=mat('vocay',(.13,.095,.065),.95,bump=(.9,.02,14),var=.35,vs=6)
LF1=leafmat('la1',(.045,.12,.022));LF2=leafmat('la2',(.075,.17,.03));LF3=leafmat('la3',(.10,.20,.035))
def grass(x0,x1,y0,y1,z,n,h=.12,avoid=lambda x,y:False,g=lambda x,y:0):
    G=leafmat('co',(.085,.16,.03),.4)
    ts=[]
    for k in range(5):
        vs=[];fs=[]
        for i in range(26):
            a=random.uniform(0,6.28);r=random.uniform(0,.09);px,py=r*math.cos(a),r*math.sin(a);hh=h*random.uniform(.5,1.25);b=random.uniform(0,6.28);ln=random.uniform(.1,.6)*hh;w=.0045
            dx,dy=math.cos(b),math.sin(b);k0=len(vs)
            vs+=[(px-dy*w,py+dx*w,0),(px+dy*w,py-dx*w,0),(px+dx*ln*.4+dy*w*.8,py+dy*ln*.4-dx*w*.8,hh*.6),(px+dx*ln*.4-dy*w*.8,py+dy*ln*.4+dx*w*.8,hh*.6),(px+dx*ln,py+dy*ln,hh)];fs+=[(k0,k0+1,k0+2,k0+3),(k0+3,k0+2,k0+4)]
        me=bpy.data.meshes.new('co');me.from_pydata(vs,[],fs);me.materials.append(G);ts.append(me)
    c=0
    while c<n:
        x,y=random.uniform(x0,x1),random.uniform(y0,y1);c+=1
        if avoid(x,y) or noise.noise((x*.5,y*.5,0))<-.42:continue
        inst(random.choice(ts),(x,y,z+g(x,y)),(0,0,random.uniform(0,6.28)),random.uniform(.6,1.4))
def tree(x,y,z,H,R,lm,n=170,r0=.2,ll=.16,lw=.075,seed=1):
    random.seed(seed);tips=[]
    def br(p,d,L,r,lv):
        q=p
        for i in range(3):
            d=(d+Vector((random.gauss(0,.13),random.gauss(0,.13),random.gauss(.03,.08)))).normalized();e=q+d*L/3;tube(q,e,r*(1-i*.12),BA,9,r*(1-(i+1)*.12));q=e
            if lv>1:tips.append(q)
        if lv<4:
            for k in range(3 if lv else 5):
                a=k*2.4+random.uniform(0,1);s=random.uniform(.55,1.0);nd=(d*.75+Vector((math.cos(a)*s,math.sin(a)*s,random.uniform(-.05,.45)))).normalized();br(q,nd,L*random.uniform(.6,.8),r*.6,lv+1)
        else:tips.append(q)
    br(Vector((x,y,z)),Vector((0,0,1)),H*.36,r0,0)
    cs=[leafcluster(95,.42,ll,lw,lm[i%len(lm)]) for i in range(5)]
    random.shuffle(tips)
    for t in tips[:n*2]:inst(random.choice(cs),t+Vector((random.gauss(0,.12),random.gauss(0,.12),random.gauss(0,.1))),(random.uniform(-.4,.4),random.uniform(-.4,.4),random.uniform(0,6.28)),random.uniform(.8,1.35))
def frond(L,m,n=34,w=.34,droop=.55,up=.9,lw=.035):
    vs=[];fs=[];pr=None
    for i in range(n+1):
        t=i/n;px=L*(t*math.cos(up*(1-t*.6)));pz=L*(math.sin(up)*t-droop*1.6*t*t);
        if pr:
            k=len(vs);vs+=[(pr[0],-.012,pr[1]),(pr[0],.012,pr[1]),(px,.01,pz),(px,-.01,pz)];fs.append((k,k+1,k+2,k+3))
        if i>3:
            ww=w*L*math.sin(min(1,(t*.92+.1))*3.14)**.6*.8
            for s in(-1,1):
                k=len(vs);vs+=[(px,0,pz),(px+ww*.25,s*ww*.5+0,pz-ww*.08+.0),(px+ww*.55,s*ww,pz-ww*.38),(px+ww*.25+lw,s*ww*.5,pz-ww*.08)];fs.append((k,k+1,k+2,k+3))
        pr=(px,pz)
    me=bpy.data.meshes.new('fr');me.from_pydata(vs,[],fs);me.materials.append(m);return me
def cau(x,y,z,H=5,m=None,s=1):
    tube((x,y,z),(x+.08,y+.05,z+H),.075*s,mat('thancau',(.17,.165,.12),.85,bump=(.5,.01,14),var=.4,vs=6),14,.055*s);tube((x+.08,y+.05,z+H),(x+.09,y+.05,z+H+.6),.062*s,LF3,12,.045*s)
    f=frond(1.9*s,m or LF2,46,.3,.5,1.0,.03)
    for i in range(9):inst(f,(x+.09,y+.05,z+H+.55),(random.uniform(-.1,.1),random.uniform(-.25,.2),i*.698+random.uniform(-.1,.1)),random.uniform(.85,1.1))
def fern(x,y,z,s=.6):
    f=frond(s,random.choice([LF2,LF3]),24,.32,.6,1.05,.02)
    for i in range(11):inst(f,(x,y,z),(0,random.uniform(-.25,.35),i*.571+random.uniform(-.15,.15)),random.uniform(.7,1.1))
def mon(x,y,z,s=.5):
    me=leafcluster(1,0.001,.001,.001,LF2)
    vs=[];fs=[];n=10
    for i in range(n+1):
        t=i/n;w=.36*math.sin(min(1,t*1.08+.12)*3.0)**.8 if t<1 else 0;vs+=[(t*.55,-w/2,-.1*t*t+.03),(t*.55,0,-.1*t*t),(t*.55,w/2,-.1*t*t+.03)]
    for i in range(n):k=3*i;fs+=[(k,k+3,k+4,k+1),(k+1,k+4,k+5,k+2)]
    me=bpy.data.meshes.new('mon');me.from_pydata(vs,[],fs);me.materials.append(LF1);me.shade_smooth()
    for i in range(8):
        a=i*.785+random.uniform(-.3,.3);h=s*random.uniform(.6,1.4);r=s*.5;p=(x+math.cos(a)*r,y+math.sin(a)*r,z+h);tube((x,y,z),p,.009,LF3,6);inst(me,p,(0,random.uniform(.2,.7),a),s*random.uniform(1.0,1.6))
def bong(ax,x,y,z,L,H,T,m,st=.2,t=.035,dia=False):
    n=max(1,round(L/st));k=max(1,round(H/st));sx=L/n;sz=H/k
    for i in range(n+1):
        box(x+i*sx-t/2,y,z,t,T,H,m,.004) if ax=='x' else box(x,y+i*sx-t/2,z,T,t,H,m,.004)
    for j in range(k+1):
        box(x,y,z+j*sz-t/2,L,T,t,m,.004) if ax=='x' else box(x,y,z+j*sz-t/2,T,L,t,m,.004)
BRG=math.radians(319.67)
def sundir(az,el):
    # huong toi mat troi, he truc a,b (b = 229.7 do phuong vi)
    a=math.radians(az)-BRG;  # goc so voi truc a (truc a theo phuong vi 319.67 nguoc: goc 2->1)
    e=math.radians(el);return Vector((math.cos(a)*math.cos(e),-math.sin(a)*math.cos(e),math.sin(e)))
def world(az,el,strength=.35,sun=3.5,size=.6,col=(1,.93,.82)):
    w=bpy.data.worlds.new('w');SC.world=w;w.use_nodes=True;N=w.node_tree.nodes;L=w.node_tree.links;bg=N['Background'];s=N.new('ShaderNodeTexSky')
    for t in('MULTIPLE_SCATTERING','NISHITA','HOSEK_WILKIE'):
        try:s.sky_type=t;break
        except Exception:pass
    d=sundir(az,el)
    try:s.sun_disc=False;s.sun_elevation=math.radians(el);s.sun_rotation=math.atan2(d.x,d.y)
    except Exception as e:print(e)
    # may nhe
    tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,3.2);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.3;n.inputs['Detail'].default_value=9;n.inputs['Roughness'].default_value=.58;L.new(tc.outputs['Generated'],mp.inputs[0]);L.new(mp.outputs[0],n.inputs['Vector']);r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.5;r.color_ramp.elements[1].position=.74;L.new(n.outputs[0],r.inputs[0])
    mx=N.new('ShaderNodeMix');mx.data_type='RGBA';L.new(r.outputs[0],mx.inputs[0]);L.new(s.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(2.6,2.55,2.5,1);L.new(mx.outputs[2],bg.inputs[0]);bg.inputs[1].default_value=strength
    l=bpy.data.lights.new('sun','SUN');l.energy=sun;l.angle=math.radians(size);l.color=col;o=bpy.data.objects.new('sun',l);o.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler();COL.objects.link(o)
def cam(p,t,lens=24,shift=0):
    c=bpy.data.cameras.new('c');c.lens=lens;c.shift_y=shift;o=bpy.data.objects.new('c',c);o.location=p;o.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();COL.objects.link(o);SC.camera=o;c.clip_end=2000
def area(p,t,w,h,e,c=(1,1,1)):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=w;l.size_y=h;l.energy=e;l.color=c;o=bpy.data.objects.new('a',l);o.location=p;o.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;COL.objects.link(o)
def render(f,W,H,spp,expo=0):
    r=SC.render;r.engine='CYCLES';c=SC.cycles;c.device='CPU';c.samples=spp;c.use_adaptive_sampling=True;c.adaptive_threshold=.03;c.use_denoising=True
    try:c.denoiser='OPENIMAGEDENOISE'
    except Exception as e:print('dn',e)
    c.max_bounces=globals().get('NAY',8);c.diffuse_bounces=min(4,c.max_bounces);c.transparent_max_bounces=8;c.caustics_reflective=False;c.caustics_refractive=False;c.sample_clamp_indirect=6
    r.resolution_x=W;r.resolution_y=H;r.filepath=f;r.image_settings.file_format='JPEG';r.image_settings.quality=93
    SC.view_settings.view_transform='AgX'
    try:SC.view_settings.look='AgX - Medium High Contrast'
    except Exception as e:print(e)
    SC.view_settings.exposure=expo;bpy.ops.render.render(write_still=True)
