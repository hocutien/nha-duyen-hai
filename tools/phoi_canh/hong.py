import sys;sys.path.insert(0,'/home/claude/r3d')
from nha import *
q=sys.argv[-1]=='full'
nhachinh(D4=True)
# ---- vo ngoai hong trai theo anh: vua xi mang, mang gach tran, tru + giang be tong
_n=GACH.node_tree;_b=[q for q in _n.nodes if q.type=='BSDF_PRINCIPLED'][0];_g=_n.nodes.new('ShaderNodeHueSaturation');_g.inputs['Value'].default_value=.62;_g.inputs['Saturation'].default_value=1.12;_t=[q for q in _n.nodes if q.type=='TEX_IMAGE'][0];_n.links.new(_t.outputs[0],_g.inputs['Color']);_n.links.new(_g.outputs[0],_b.inputs['Base Color'])
XB=mat('xmsach',(.235,.225,.205),.9,bump=(.3,.005,16),var=.38,vs=.55)
def pg(n,pts,x,m):  # da giac tren mat phang a=x
    return obj(n,[(x,b,z) for b,z in pts],[tuple(range(len(pts)))],m)
D=(8.4,9.3,2.18)
pg('xm1',[(5.5,0),(8.4,0),(8.4,2.18),(9.3,2.18),(9.3,0),(18.5,0),(18.5,zr(18.5)),(5.5,zr(5.5))],13.995,XB)
pg('gach',[(9.75,.12),(18.15,.12),(18.15,2.75),(17.0,2.9),(13.6,3.72),(10.35,2.95),(9.75,2.7)],13.985,GACH)
for b in(18.15,13.12,11.05,9.6):box(13.955,b,-.1,.05,.2 if b<18 else .35,2.9 if b!=13.12 else 3.75,XB)
box(13.958,9.6,2.68,.045,8.6,.17,XB);box(13.93,5.5,-.45,.08,13,.57,XB)
box(13.96,8.3,2.18,.05,1.1,.08,XB)
canhcua(Matrix.Translation((14.05,8.45,0))@Matrix.Rotation(1.5708,4,'Z'),.8,2.12)
for i in range(1,8):box(14.0,8.52+i*.083,.95,.012,.008,1.08,ND)
for i in range(1,5):box(14.0,8.52,.95+i*.216,.012,.66,.008,ND)
khung('y',14.03,8.4,.9,2.18,.12)
box(13.55,8.35,-.05,.42,1.0,.1,XB,.01)
# tuong truoc, sau + mai ton doc ve sau
v=[(14,18.5,-.4),(RW+.2,18.5,-.4),(RW+.2,18.5,zr(18.5)),(14,18.5,zr(18.5))];obj('sau',v,[(0,1,2,3)],XB)
wall('x',14,5.44,0,RW-13.8,.1,zr(5.5),[(.8,4.0,0,2.95)],mat('darua',(.40,.39,.37),.95,bump=(.8,.012),kind='pebble',c2=(.22,.22,.22),vs=120))
for i in range(38):box(14.8+i*.085,5.5+(.02 if i%2 else -.02),.02,.06,.02,2.9,mat('cuaxep',(.20,.23,.235),.5,.4),.003)
ton(13.85,RW+.35,5.3,19.1,zr(5.3)+.05,zr(19.1)+.05,TO,'y')
for a in(13.95,15.4,16.9,18.5):box(a,5.4,0,.001,.001,.001,SS)
v=[(13.9,5.35,zr(5.35)-.06),(13.9,19.05,zr(19.05)-.06),(13.9,19.05,zr(19.05)+.02),(13.9,5.35,zr(5.35)+.02)];v+=[(x+.05,y,z) for x,y,z in v];obj('xg',v,[(0,1,2,3),(7,6,5,4),(3,2,6,7),(0,4,5,1)],SS)
# hien BTCT mai bang
box(13.85,2.35,2.92,RW-13.45,3.15,.14,XB,.01);box(13.85,2.35,2.92,RW-13.45,.1,.42,XB,.01);box(13.85,2.35,2.92,.1,3.1,.42,XB,.01)
MZ=mat('mosaic',(.06,.065,.07),.35,kind='tile',c2=(.62,.62,.60),scale=(12,12,12))
for a in(14.0,RW-.05):box(a,2.45,-.4,.25,.25,3.35,MZ)
box(14,2.5,-.02,RW-13.8,3.0,.03,NTR)
# ---- nen gach trang cu 6 x 10,7 da don sach
box(8,7.8,-.25,6,10.7,.25,XB);box(8.02,7.82,0,5.98,10.66,.006,mat('nentrang2',(.46,.465,.455),.2,kind='tile',c2=(.42,.425,.415),var=.12,vs=.7))
box(-4,-1,-.2,24,8.9,.15,mat('sanxm',(.205,.198,.182),.92,bump=(.3,.006,9),var=.25,vs=.6))
# ho nuoc cu canh cua
for a in((12.35,6.15,1.5,.1),(12.35,7.45,1.5,.1),(12.35,6.15,.1,1.4),(13.75,6.15,.1,1.4)):box(a[0],a[1],-.05,a[2],a[3],.58,XB,.01)
box(12.4,6.2,.3,1.4,1.3,.01,mat('nc',(.10,.14,.13),.03))
# ---- khoi WC + giat moi, mai ton
rz=lambda a:2.62+(a-7.75)/6.25*.35
SO2=mat('tuongmoi',(.55,.53,.475),.85,bump=(.2,.004,45),var=.05,vs=1)
wall('x',8.05,15.3,0,2.0,.1,2.62,[],SO2);wall('y',8.05,15.3,0,3.1,.1,2.62,[(.25,.85,2.1,2.5)],SO2)
for z in(2.16,2.26,2.36,2.46):box(8.0,15.56,z,.06,.58,.012,AL if 'AL' in globals() else SS)
TC=mat('toncu',(.20,.225,.225),.5,.6,var=.35,vs=1.6)
def tonv(x0,x1,y,z0,z1):
    vs=[];n=int((x1-x0)/.2*6)
    for i in range(n+1):
        t=i/n;d=.018*max(-.4,math.sin(t*n/6*6.2832));x=x0+(x1-x0)*t;vs+=[(x,y-d,z0),(x,y-d,z1)]
    obj('tv',vs,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)],TC,True)
tonv(10.05,14,15.3,.03,2.3)
for x in(10.05,11.35,12.65,13.9):box(x,15.32,0,.05,.05,2.75,SS)
box(10.05,15.32,2.3,3.95,.04,.05,SS)
for i in range(46):box(10.1+i*.085,15.33,2.35,.003,.003,.42,SS)
for z in(2.45,2.55,2.65):box(10.05,15.33,z,3.95,.003,.003,SS)
ton(7.55,14.0,14.95,18.95,rz(7.55)+.06,rz(14)+.06,TC)
for y in(15.05,16.8,18.6):
    v=[(7.6,y,rz(7.6)-.07),(14,y,rz(14)-.07),(14,y+.07,rz(14)-.07),(7.6,y+.07,rz(7.6)-.07)];v+=[(a,b,c+.1) for a,b,c in v];obj('k',v,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(2,3,7,6),(0,4,7,3),(1,2,6,5)],WOX)
box(7.86,15.1,0,.14,.14,2.6,WO)
UV=mat('uv',(.62,.64,.65),.35)
tube((7.45,17.6,.28),(7.45,7.0,.14),.045,UV,16);tube((7.45,7.0,.14),(7.75,6.5,-.12),.045,UV,16);tube((7.45,17.6,.28),(7.45,17.6,3.4),.03,UV,12)
for y in(8.5,10.5,12.5,14.5):box(7.35,y,-.05,.2,.2,.2,BR)
# chau cay, ghe
for a,b,k in((13.45,9.75,.55),(9.0,8.3,.6),(13.5,14.7,.5)):
    cyl(a,b,.005,.17,.34,mat('chaudat',(.36,.15,.08),.85),32,.22);(mon if a>10 else fern)(a,b,.34,k)
box(11.2,14.55,.42,1.3,.36,.05,WO,.01);[box(11.28+k*1.0,14.6,.005,.1,.28,.42,WO,.005) for k in(0,1)]
# ---- cay co san: dua canh sat hien, bui ram xung quanh
for a,b,h in((13.0,3.4,3.6),(12.1,4.3,4.4),(19.8,3.2,4.0)):
    f=frond(2.5,LF2,46,.36,.62,1.02,.035);tube((a,b,-.1),(a+.12,b,h),.10,XB,14,.075);tube((a+.12,b,h),(a+.13,b,h+.7),.085,LF3,12,.05)
    for i in range(12):inst(f,(a+.13,b,h+.6),(random.uniform(-.1,.1),random.uniform(-.35,.25),i*.5236+random.uniform(-.1,.1)),random.uniform(.85,1.12))
hc=[leafcluster(150,.6,.15,.07,[LF1,LF2,LF3][i%3]) for i in range(6)]
for i in range(1500):
    t=random.random()
    if t<.4:x=random.uniform(-14,34);y=20.6+random.gauss(0,.9);z=random.uniform(-.2,2.4)
    elif t<.65:y=random.uniform(4,21);x=y*.247-.6+random.gauss(0,.5);z=random.uniform(-.2,1.9)
    else:x=random.uniform(19.5,30);y=random.uniform(2,22);z=random.uniform(-.2,1.8)
    inst(random.choice(hc),(x,y,z),(0,0,random.uniform(0,6.28)),random.uniform(.8,1.5))
for i,(x,y) in enumerate([(2,24),(9,26),(16,25),(23,24),(-5,20),(24,12),(27,6),(6,30),(20,30)]):tree(x,y,-.1,random.uniform(5.5,8),3,[LF1,LF2,LF3],150,.18,.2,.1,seed=60+i)
box(-60,-60,-.42,140,160,.2,DA)
def av(x,y):return x>7.9 and 7.7<y<18.6 or x>13.9 and y<18.6 or y<7.95 and x>1.5
grass(1.5,8,7.9,20,-.2,9000 if q else 4000,.13,av);grass(8,22,18.6,21,-.2,4000 if q else 1500,.14,av)
world(118,46,.115,3.5,.6,(1,.92,.80))
cam((5.1,3.0,1.75),(12.9,13.0,1.62),21.5)
render('/home/claude/r3d/hong%s.jpg'%('' if q else '_t'),1440 if q else 720,810 if q else 405,110 if q else 32,.25)
