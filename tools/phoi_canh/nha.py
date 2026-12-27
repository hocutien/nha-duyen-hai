from lib import *
T='/home/claude/r3d/tx/'
def imat(n,f,su,sv,axes,r=.6,off=(0,0),bump=0,tint=None,dirt=0):
    x=bpy.data.materials.new(n);x.use_nodes=True;N=x.node_tree.nodes;L=x.node_tree.links;b=[q for q in N if q.type=='BSDF_PRINCIPLED'][0];b.inputs['Roughness'].default_value=r
    g=N.new('ShaderNodeNewGeometry');s=N.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Position'],s.inputs[0]);c=N.new('ShaderNodeCombineXYZ')
    for i,(a,sc,o) in enumerate(zip(axes,(su,sv),off)):
        m=N.new('ShaderNodeMath');m.operation='MULTIPLY_ADD';m.inputs[1].default_value=1/sc;m.inputs[2].default_value=-o/sc;L.new(s.outputs['XYZ'.index(a)],m.inputs[0]);L.new(m.outputs[0],c.inputs[i])
    t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(T+f);L.new(c.outputs[0],t.inputs[0]);o=t.outputs[0]
    if tint:
        mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;L.new(o,mx.inputs[6]);mx.inputs[7].default_value=(*tint,1);o=mx.outputs[2]
    L.new(o,b.inputs['Base Color'])
    if bump:bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.006;L.new(t.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
    return x
TRAN=imat('tran','tran.png',.6,.6,'XY',.55,(14.25,10.1),tint=(.92,.93,.92))
VIENX=imat('vienx','vien.png',.31,.08,'XZ',.25,(0,1.2));VIENY=imat('vieny','vien.png',.31,.08,'YZ',.25,(0,1.2))
OPX=imat('opx','op.png',.30,.48,'XZ',.12,(14.2,-.24));OPY=imat('opy','op.png',.30,.48,'YZ',.12,(5.7,-.24))
GACH=imat('gachthat','gach.png',4.0,4.2,'YZ',.9,(0,0),.5)
# nen gach van go trang
def nen(doc=False):
    x=bpy.data.materials.new('nengach');x.use_nodes=True;N=x.node_tree.nodes;L=x.node_tree.links;b=[q for q in N if q.type=='BSDF_PRINCIPLED'][0];b.inputs['Roughness'].default_value=.13
    g=N.new('ShaderNodeNewGeometry');m=N.new('ShaderNodeMapping');m.inputs['Scale'].default_value=(1.6,26,1) if doc else (26,1.6,1);L.new(g.outputs['Position'],m.inputs[0]);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1;n.inputs['Detail'].default_value=6;n.inputs['Distortion'].default_value=.5;L.new(m.outputs[0],n.inputs['Vector']);r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.3;r.color_ramp.elements[0].color=(.50,.485,.46,1);r.color_ramp.elements[1].position=.62;r.color_ramp.elements[1].color=(.74,.73,.71,1);L.new(n.outputs[0],r.inputs[0])
    br=N.new('ShaderNodeTexBrick');br.offset=0;br.inputs['Scale'].default_value=1;br.inputs['Brick Width'].default_value=.6;br.inputs['Row Height'].default_value=.6;br.inputs['Mortar Size'].default_value=.0022;L.new(g.outputs['Position'],br.inputs['Vector']);mx=N.new('ShaderNodeMix');mx.data_type='RGBA';L.new(br.outputs['Fac'],mx.inputs[0]);L.new(r.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(.32,.31,.3,1);L.new(mx.outputs[2],b.inputs['Base Color']);return x
NEN=nen();NEN2=nen(True)
NTR=mat('nentrang',(.70,.71,.70),.22,kind='tile',c2=(.66,.67,.66),var=.06,vs=.7)
SON=mat('son',(.80,.785,.735),.75,bump=(.12,.003,55),var=.03,vs=1.2)   # tuong son lai trang nga
XM=mat('ximang',(.36,.345,.315),.92,bump=(.35,.006,14),var=.28,vs=.8)
ND=mat('naudo',(.105,.016,.014),.32,bump=(.06,.001),kind='wood',scale=(7,7,1))
def kinhmo():
    x=bpy.data.materials.new('kinhmo');x.use_nodes=True;N=x.node_tree.nodes;L=x.node_tree.links;o=[q for q in N if q.type=='OUTPUT_MATERIAL'][0];t=N.new('ShaderNodeBsdfTranslucent');t.inputs[0].default_value=(.93,.97,.94,1);g=N.new('ShaderNodeBsdfGlossy');g.inputs['Roughness'].default_value=.12;m=N.new('ShaderNodeMixShader');m.inputs[0].default_value=.10;gg=N.new('ShaderNodeNewGeometry');v=N.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=42;L.new(gg.outputs['Position'],v.inputs['Vector']);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.6;b.inputs['Distance'].default_value=.004;L.new(v.outputs['Distance'],b.inputs['Height']);L.new(b.outputs[0],g.inputs['Normal']);L.new(b.outputs[0],t.inputs['Normal']);L.new(t.outputs[0],m.inputs[1]);L.new(g.outputs[0],m.inputs[2]);L.new(m.outputs[0],o.inputs[0]);return x
KM=kinhmo()
zc=lambda b:3.25-(b-5.7)*.05          # tran that: truoc cao, sau thap
zr=lambda b:4.62-(b-5.5)*.10          # mai ton doc mot phia, uoc tu anh
A=15.8                                  # vach ngan hanh lang (uoc tu anh ~1,4m)
GOC=68
RW=18.5  # mat trong tuong phai, uoc tu anh
def cuaso(ax,p,s,w,z0,h,inn=1,F=0):
    # cua so nau do: o tren co dinh, 2 canh lua, song o vuong
    def B(a,b,za,zb,d0,d1,m):
        box(p+d0,s+a,F+za,d1-d0,b-a,zb-za,m) if ax=='y' else box(s+a,p+d0,F+za,b-a,d1-d0,zb-za,m)
    f=.05;zt=z0+h*.74
    for a,b in((0,f),(w-f,w)):B(a,b,z0,z0+h,-.04,.04,ND)
    for za in(z0,zt,z0+h-f):B(f,w-f,za,za+f,-.04,.04,ND)
    B(w/2-.03,w/2+.03,z0+f,zt,-.03,.03,ND);B(.05,w-.05,z0+f,z0+h-f,-.004,.004,KM)
    n=round(w/.13)
    for i in range(1,n):B(i*w/n-.005,i*w/n+.005,z0,z0+h,inn*.045-.005,inn*.045+.005,ND)
    m=round(h/.2)
    for i in range(1,m):B(0,w,z0+i*h/m-.005,z0+i*h/m+.005,inn*.045-.005,inn*.045+.005,ND)
def canhcua(M,w=.76,h=2.1,o=(0,0)):
    os=[box(0,-.02,0,.07,.04,h,ND),box(w-.07,-.02,0,.07,.04,h,ND),box(.07,-.02,h-.09,w-.14,.04,.09,ND),box(.07,-.02,.86,w-.14,.04,.09,ND),box(.07,-.02,0,w-.14,.04,.07,ND),box(.07,-.012,.07,w-.14,.024,.8,ND),box(.07,-.004,.95,w-.14,.008,h-1.04,KM)]
    for i in range(12):os.append(box(.09+i*(w-.18)/12,-.016,.08,.006,.032,.78,SS))
    os.append(cyl(w-.035,-.06,1.0,.022,.12,IN,16));
    for q in os[:-1]:q.matrix_world=M@Matrix.Translation(q.location)
    k=os[-1];k.matrix_world=M@Matrix.Translation((w-.035,-.06,1.0))@Matrix.Rotation(-1.5708,4,'X')
def khung(ax,p,s,w,h,t=.12):
    for a in(0,w-.05):box(p-t/2,s+a,0,t,.05,h,ND) if ax=='y' else box(s+a,p-t/2,0,.05,t,h,ND)
    box(p-t/2,s+.05,h-.05,t,w-.1,.05,ND) if ax=='y' else box(s+.05,p-t/2,h-.05,w-.1,t,.05,ND)
def nhachinh(D2=False,D4=True,ext=None,ngoai=True):
    E_=ext or SON
    box(14,2.5,-.6,RW-13.8,16,.6,XM);box(14.2,5.7,-.001,RW-14.2,12.6,.004,NEN);box(A+.1,10.1,.001,RW-A-.1,8.2,.004,NEN2)
    # tuong trong/ngoai: lop trong son, lop ngoai theo vat lieu
    def lop(ax,x,y,L,T,ops,m,H=2.9):wall(ax,x,y,0,L,T,H,ops,m)
    hall=[(.35,1.3,0,2.35)] if D2 else [(.35,1.3,.9,2.35)]
    P=[(2.7,3.6,0,2.18)]+([(11.0,11.8,0,2.18)] if D4 else [])
    H=4.9
    lop('y',14.1,5.5,13,.1,[(a+.2,b+.2,c,d) for a,b,c,d in P],SON,3.3)
    lop('y',RW,5.5,13,.1,[(1.2,2.4,1.0,2.5),(6.8,7.75,.85,2.3),(10.9,11.85,.85,2.3)],SON,3.3)
    lop('x',14.1,18.3,RW-14.0,.1,[(a-.1,b-.1,c,d) for a,b,c,d in hall],SON,2.75)
    lop('x',14.1,5.6,RW-14.0,.1,[(.7,4.1,0,2.9)],SON,3.3)
    # vach phong khach / ngu 1: vom + o thoang
    lop('x',14.2,10.0,RW-14.2,.1,[(.55,1.6,0,2.05),(2.2,4.0,2.05,2.45)],SON,3.05)
    for x in(14.72,15.77):box(x,9.95,0,.05,.2,2.08,CE)
    box(14.72,9.95,2.08,1.1,.2,.05,CE)
    for i in range(6):  # goc bo vom
        t=i*.26;r=.18
        for sx,x0 in((1,14.77),(-1,15.77)):tube((x0+sx*(r-r*math.sin(t)),9.96,2.05-r+r*math.cos(t)),(x0+sx*(r-r*math.sin(t+.26)),9.96,2.05-r+r*math.cos(t+.26)),.028,CE,8)
    for x in(16.38,16.98,17.58,18.14):box(x+.02,10.0,2.05,.035,.1,.4,ND)
    for z in(2.05,2.415):
        for x in(16.435,17.035,17.635):box(x,10.0,z,.565 if x<17.5 else .525,.1,.035,ND)
    for z in(2.15,2.23,2.33):box(16.4,10.03,z,1.8,.012,.012,ND)
    lop('y',A,10.1,8.2,.1,[(3.1,3.9,0,2.18),(7.2,8.0,0,2.18)],SON,3.05);lop('x',A+.1,14.1,RW-A-.1,.1,[],SON,2.9)
    for b in(13.2,17.3):khung('y',A+.05,b,.8,2.18,.13)
    khung('y',14.1,8.4,.9,2.18,.24);
    if D4:khung('y',14.1,16.5,.8,2.18,.24)
    # tran doc
    v=[(14.2,5.7,zc(5.7)),(RW,5.7,zc(5.7)),(RW,18.3,zc(18.3)),(14.2,18.3,zc(18.3))];obj('tran',v,[(0,1,2,3)],TRAN)
    cuaso('y',RW+.1,6.7,1.2,1.0,1.5,-1)
    for b in(12.3,16.4):cuaso('y',RW+.1,b,.95,.85,1.45,-1)
    if D2:
        # cua ra sau: ha be cua so xuong nen, giu lanh to cu; o kinh co dinh tren
        x0,w=14.35,.95
        for a in(x0,x0+w-.05):box(a,18.33,0,.05,.16,2.35,ND)
        for z in(2.0,2.3):box(x0+.05,18.33,z,w-.1,.16,.05,ND)
        box(x0+.05,18.4,2.05,w-.1,.008,.25,KM)
        canhcua(Matrix.Translation((x0+w-.05,18.47,0))@Matrix.Rotation(math.radians(GOC),4,'Z'),w-.1,1.98)
        box(x0-.05,18.28,-.02,w+.1,.3,.03,XM)
    else:cuaso('x',18.4,14.35,.95,.9,1.45,-1)
def opchan():  # gach op chan tuong phong khach + vien
    def y(b0,b1,x,sx):box(x if sx>0 else x-.012,b0,0,.012,b1-b0,1.2,OPY);box(x if sx>0 else x-.014,b0,1.2,.014,b1-b0,.08,VIENY)
    y(5.7,8.4,14.2,1);y(9.3,10,14.2,1);y(5.7,10,RW,-1)
    for a0,a1 in((14.2,14.72),(15.82,RW)):box(a0,9.988,0,a1-a0,.012,1.2,OPX);box(a0,9.986,1.2,a1-a0,.014,.08,VIENX)
def denop(x,y,r=.15):
    z=zc(y)-.05;cyl(x,y,z,r,.05,mat('mang',(1,.96,.88),emit=2.2),40)
def oc(ax,p,s,z,sg=1):
    if ax=='y':box(p if sg>0 else p-.012,s,z,.012,.125,.08,CE,.002);[box(p+.012 if sg>0 else p-.0135,s+.03+k*.045,z+.03,.0015,.012,.02,SS) for k in(0,1)]
    else:box(s,p if sg>0 else p-.012,z,.125,.012,.08,CE,.002);[box(s+.03+k*.045,p-.0135,z+.03,.012,.0015,.02,SS) for k in(0,1)]
def giuong(x,y,w,l,dau='x'):
    box(x,y,.28,w,l,.06,WDZ,.01)
    for a in(x+.03,x+w-.1):
        for b in(y+.03,y+l-.1):box(a,b,0,.07,.07,.3,WDZ)
    n=mat('nem',(.72,.69,.62),.95,bump=(.25,.006,18));box(x+.03,y+.03,.34,w-.06,l-.06,.18,n,.05)
def saunha():  # canh ben ngoai cua so
    box(-30,-30,-.7,100,100,.05,DA)
def anhsang_trong():
    for b in(7.3,11.3,15.3):area((19.4,b,1.8),(17,b,1.2),1.6,1.8,95,(1,.98,.95))
    area((14.8,19.2,1.7),(14.8,17,1.3),1.2,1.6,90,(1,.98,.95))
