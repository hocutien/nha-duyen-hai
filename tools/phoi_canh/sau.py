import sys;sys.path.insert(0,'/home/claude/r3d')
from nha import *
F=0.0;Y=-.12
q=sys.argv[-1]=='full'
# bo dat + ao: bo ao b=26 (a 6.7-23), a=23 (b .8-26)
def gz(x,y):
    d=min(26.5-y if x<23.4 else 99, 99); e=23-x
    k=min(max(0,(y-25.8)/1.6),1) if x<22 else 1
    m=min(max(0,(x-22.5)/1.6),1)
    t=max(k,m);return Y-1.7*t*t*(3-2*t)+noise.noise((x*.35,y*.35,0))*.05
vs=[];fs=[];nx,ny=110,120;X0,X1,Y0,Y1=-6,40,-2,45
for j in range(ny+1):
    for i in range(nx+1):
        x=X0+(X1-X0)*i/nx;y=Y0+(Y1-Y0)*j/ny;vs.append((x,y,gz(x,y) if x>y*.247-1 or y<26 else gz(x,y)))
for j in range(ny):
    for i in range(nx):k=j*(nx+1)+i;fs.append((k,k+1,k+nx+2,k+nx+1))
CD=mat('codat',(.10,.125,.04),.95,bump=(.8,.03,8),var=.45,vs=1.1)
obj('dat',vs,fs,CD,True)
WA=mat('nuoc',(.055,.075,.05),.04,bump=(.12,.02,3.2),spec=.6);box(-20,-5,-1.0,90,90,.01,WA)
# bai da mi loi di quanh gieng
for i in range(9):
    o=cyl(12.9+i*.03+random.uniform(-.08,.08),19.1+i*.72,Y+.0,.27,.05,CO,9,.26,False);o.rotation_euler[2]=random.random()*6;o.scale=(1.15,.85,1)
# ---- nha chinh that: mai ton doc ve sau
nhachinh(D4=True)  # 02/01/2027 bo cua D2, giu cua so cu (D10 cach 0,4m)
XB=mat('xmsach',(.25,.24,.22),.9,bump=(.35,.005,16),var=.36,vs=.55);AL=SS
w0,w1=14.3,15.35
R_=RW+.2
wall('x',13.98,18.5,-.4,R_-13.96,.03,zr(18.5)+.4,[(w0+.05-13.98,w1-.05-13.98,1.3,2.75)],XB)
ys=[5.5,8,11,14,18.5]
vs=[(R_+.005,5.5,-.4),(R_+.005,18.53,-.4),(R_+.005,18.53,zr(18.53)),(R_+.005,5.5,zr(5.5))]
def pgx(b0,b1,z0,z1t):obj('h',[(R_+.004,b0,z0),(R_+.004,b1,z0),(R_+.004,b1,z1t(b1)),(R_+.004,b0,z1t(b0))],[(0,1,2,3)],XB)
wins=[(6.7,7.9,1.0,2.5),(12.3,13.25,.85,2.3),(16.4,17.35,.85,2.3)];c=5.5
for a,b,z0,z1 in wins:pgx(c,a,-.4,zr);pgx(a,b,-.4,lambda y,z0=z0:z0);pgx(a,b,z1,zr);c=b
pgx(c,18.53,-.4,zr)
ton(13.85,R_+.15,5.3,19.15,zr(5.3)+.05,zr(19.15)+.05,TO,'y')
for a in(13.95,15.5,17.05,18.6):
    v=[(a,17.5,zr(17.5)-.07),(a,19.1,zr(19.1)-.07),(a,19.1,zr(19.1)+.03),(a,17.5,zr(17.5)+.03)];v+=[(x+.05,y,z) for x,y,z in v];obj('xg',v,[(0,1,2,3),(7,6,5,4),(3,2,6,7),(0,4,5,1),(1,5,6,2)],SS)
# ---- khu giat + WC moi
SO2=mat('tuongmoi',(.56,.54,.485),.85,bump=(.2,.004,45),var=.08,vs=1)
rz=lambda a:2.62+(a-7.75)/6.25*.35
wall('x',8.0,18.4,-.4,5.98,.1,3.02,[(5.1,5.9,.4,2.5)],SO2)
v=[(8.0,18.45,2.6),(13.98,18.45,2.6),(13.98,18.45,rz(14)),(8.0,18.45,rz(8))];obj('hoi',v,[(0,1,2,3)],SO2)
wall('y',7.95,15.3,-.4,3.15,.1,3.02,[],SO2)
for x in(13.08,13.88):box(x,18.42,F,.04,.06,2.12,SS)
c=box(0,0,0,.78,.035,2.08,mat('sat xanh',(.055,.11,.12),.5,.3),.004);c.matrix_world=Matrix.Translation((13.12,18.46,F))@Matrix.Translation((.38,0,1.05))
for z in(.35,.75,1.15,1.55,1.85):box(13.2,18.485,z,.62,.012,.03,SS)
ton(7.55,13.98,15.0,18.98,rz(7.55)+.06,rz(13.98)+.06,TO)
for y in(16.8,18.75):
    v=[(7.6,y,rz(7.6)-.07),(13.98,y,rz(13.98)-.07),(13.98,y+.07,rz(13.98)-.07),(7.6,y+.07,rz(7.6)-.07)];v+=[(a,b,c+.1) for a,b,c in v];obj('k',v,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(2,3,7,6),(0,4,7,3),(1,2,6,5)],WOX)
# ong hoi say, quat hut, ong thong hoi
box(12.5,18.47,1.5,.24,.08,.24,CE,.01);tube((8.6,18.54,-.1),(8.6,18.54,3.5),.03,CE)
tube((8.2,18.53,.28),(12.2,18.53,.28),.014,CE)
box(12.9,18.54,Y-.1,2.75,.85,.2,CO,.012)
# gieng + be tong mieng gieng
cyl(12,19.75,Y-.02,.85,.12,CO,48);cyl(12,19.75,Y+.1,.075,.42,mat('onggieng',(.25,.3,.33),.5));cyl(12,19.75,Y+.52,.09,.05,mat('nap',(.05,.12,.3),.4))
box(12.55,19.55,Y+.08,.34,.22,.06,CO);cyl(12.72,19.66,Y+.14,.0001+.09,.2,mat('bom',(.02,.1,.32),.4));tube((12.07,19.75,Y+.4),(12.66,19.69,Y+.3),.018,CE)
# bon nuoc nhua tren be gach
box(16.0,20.2,Y-.05,1.15,1.15,.6,BR,.005);box(15.96,20.16,Y+.55,1.23,1.23,.07,CO,.01)
BN=mat('bonnhua',(.045,.13,.27),.45);cyl(16.575,20.775,Y+.62,.5,1.02,BN,64);cyl(16.575,20.775,Y+1.64,.5,.14,BN,64,.2);cyl(16.575,20.775,Y+1.78,.2,.05,BN,40)
for z in(.2,.45,.7,.95):cyl(16.575,20.775,Y+.62+z,.512,.03,BN,64)
tube((12.8,19.7,Y+.05),(16.1,20.8,Y+.05),.017,CE);tube((16.0,20.8,Y+.05),(16.0,20.8,Y+1.5),.017,CE);tube((16.0,20.8,Y+1.5),(16.2,20.8,Y+1.5),.017,CE)
# day phoi + do
for x in(8.9,13.4):tube((x,21.4,Y-.1),(x,21.4,Y+2.0),.03,SS);tube((x,21.1,Y+1.95),(x,21.7,Y+1.95),.02,SS)
for y in(21.15,21.65):tube((8.9,y,Y+1.95),(13.4,y,Y+1.93),.004,SS)
cl=[(.70,.68,.62),(.12,.2,.3),(.45,.16,.1),(.6,.5,.33),(.75,.75,.74)]
x=9.25
for i in range(6):
    w=random.uniform(.42,.7);h=random.uniform(.6,1.1);n=14;vs=[]
    for a in range(n+1):
        for b in range(9):vs.append((x+w*a/n,21.65+.05*math.sin(a*1.1+i)*b/8+.02*math.sin(b),Y+1.93-h*b/8))
    obj('ao',vs,[(a*9+b,a*9+b+1,a*9+b+10,a*9+b+9) for a in range(n) for b in range(8)],mat('v%d'%(i%5),cl[i%5],.95,bump=(.2,.003,60)),True);x+=w+random.uniform(.05,.12)
# rao bo ao: coc tram + luoi
LU=mat('luoi',(.35,.36,.36),.5,.7)
def rao(p,q,cua=()):
    p,q=Vector(p),Vector(q);L=(q-p).length;n=int(L/1.6)
    for i in range(n+1):
        r=p.lerp(q,i/n);tube((r.x,r.y,Y-.3),(r.x+random.uniform(-.02,.02),r.y,Y+1.02),.035,WO,9,.03)
    for z in(.12,.55,.95):tube((p.x,p.y,Y+z),(q.x,q.y,Y+z),.004,LU,5)
    m=int(L/.14)
    for i in range(m):r=p.lerp(q,i/m);tube((r.x,r.y,Y+.12),(r.x,r.y,Y+.95),.0022,LU,4)
rao((7.2,25.7,0),(22.4,25.7,0));rao((22.4,25.7,0),(22.4,6,0))
# cay
tree(21.2,24,Y-.05,6.3,3,[LF1,LF1,LF2],330 if q else 200,.17,.17,.085,seed=11)
tree(9.4,25,Y-.05,5.4,2.4,[LF1,LF2],260 if q else 160,.13,.17,.08,seed=21)
for b in(6.8,12.4,16.8):cau(20.4,b,Y,5.4)
for p in[(18.5,18.9),(18.7,17.6),(18.6,16.2),(18.8,15),(20.6,21.6),(19.1,21.5),(7.4,19.2),(8.3,23.2)]:fern(p[0],p[1],Y,random.uniform(.55,.85))
for p in[(18.45,18.2),(18.5,16.9),(21.6,24.4),(18.8,22.0),(8.0,20.2),(15.2,21.9),(7.5,21.5)]:mon(p[0],p[1],Y,random.uniform(.45,.7))
random.seed(5)
def av(x,y):
    return (7.7<x<18.2 and y<18.6) or (12.7<x<15.8 and y<19.9) or (x-12)**2+(y-19.75)**2<.95 or (15.9<x<17.3 and 20.1<y<21.4) or x<y*.247 or gz(x,y)<-.95 or (12.6<x<13.4 and y>18.5 and random.random()<.75) or (16.8<x<18.4 and y>25.1)
grass(6,23.6,17.5,27,0,30000 if q else 14000,.10,av,gz)
grass(18,23.4,5,17.5,0,9000 if q else 4000,.13,av,gz)
# co nuoc mep ao
R=leafmat('lau',(.10,.17,.04),.4)
bl=[]
for k in range(4):
    vs=[];fs=[]
    for i in range(22):
        a=random.uniform(0,6.28);h=random.uniform(.4,1.0);l=random.uniform(.1,.5)*h;w=.009;p=(random.gauss(0,.07),random.gauss(0,.07));dx,dy=math.cos(a),math.sin(a);k0=len(vs)
        for t in(0,.4,.75,1):ww=w*(1-t*.9);vs+=[(p[0]+dx*l*t*t-dy*ww,p[1]+dy*l*t*t+dx*ww,h*t*(1-.15*t)),(p[0]+dx*l*t*t+dy*ww,p[1]+dy*l*t*t-dx*ww,h*t*(1-.15*t))]
        fs+=[(k0+2*j,k0+2*j+1,k0+2*j+3,k0+2*j+2) for j in range(3)]
    me=bpy.data.meshes.new('lau');me.from_pydata(vs,[],fs);me.materials.append(R);bl.append(me)
for i in range(420):
    if random.random()<.7:x=random.uniform(6.5,22.5);y=random.gauss(26.65,.18)
    else:x=random.gauss(22.75,.18);y=random.uniform(8,27)
    inst(random.choice(bl),(x,y,gz(x,y)-.03),(0,0,random.uniform(0,6.28)),random.uniform(.5,1.05))
# hang cay ranh trai + nen xa
hc=[leafcluster(140,.55,.14,.07,[LF1,LF2,LF3][i%3]) for i in range(5)]
for i in range(520):
    y=random.uniform(6,26.5);inst(random.choice(hc),(y*.247-.4+random.gauss(0,.3),y,random.uniform(-.2,2.0)),(0,0,random.uniform(0,6.28)),random.uniform(.8,1.3))
for i,(x,y) in enumerate([(-8,-14),(0,-16),(9,-18),(24,-16),(33,-18),(42,-14),(-10,2),(40,2),(17,-20)]):tree(x,y,-.1,random.uniform(7,9.5),3,[LF1,LF2],150,.22,.24,.12,seed=40+i)
box(-60,-60,-.4,160,53,.3,CD)
world(262,33,.13,3.3,.7,(1,.84,.64))
cam((12.0,29.6,1.9),(14.4,18.3,1.2),25)
render('/home/claude/r3d/sau%s.jpg'%('' if q else '_t'),1200 if q else 720,750 if q else 450,56 if q else 24,.15)
