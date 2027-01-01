import sys;sys.path.insert(0,'/home/claude/r3d')
from lib import *
F=.45
A0,A1,B0,B1=8.05,14.0,7.85,15.3
rz=lambda a:3.0+(a-7.75)/6.25*.6
box(A0-.1,B0-.1,F-.12,A1-A0+.2,B1-B0+.2,.12,FL)
# vach trai co W2; 01/2027 bo bong gio, xay kin toi mai (chu nha muon kin dao)
W=WH
wall('y',A0-.1,B0-.1,F,7.55,.1,1.95,[(2.7,4.7,1.0,1.95)],W)
box(A0-.1,B0-.1,F+1.95,.1,7.6,rz(A0)+.25-F-1.95,W)
box(A0-.1,B0-.1,2.9,.1,7.6,.14,WOX)
# vach truoc D7 9.5-11.5, W1 11.85-13.85
wall('x',A0-.1,B0-.1,F,6.05,.1,1.95,[(1.55,3.55,0,1.95),(3.85,5.85,.75,1.95)],W)
v=[(A0-.1,B0-.1,F+1.95),(A1,B0-.1,F+1.95),(A1,B0-.1,rz(A1)+.25),(A0-.1,B0-.1,rz(A0)+.25)];v+=[(x,y+.1,z) for x,y,z in v];obj('dau2',v,[(0,1,2,3),(7,6,5,4),(0,4,5,1),(3,2,6,7)],W)
# tuong gach nha chinh (hien trang gach the lo) co cua D1 8.4-9.3 tuong ung
o=wall('y',A1,2,F-.5,17,.2,4.6,[(6.4,7.3,.5,2.7)],BR)
box(A1+.05,8.4,F,.06,.9,2.18,WDY)
# vach sau: vach gach WC + vach ngan sang khu giat
wall('x',A0-.1,B1,F,6.1,.1,2.12,[(3.5,4.3,0,2.12)],W)
v=[(A0-.1,B1,F+2.12),(A1,B1,F+2.12),(A1,B1,rz(A1)+.2),(A0-.1,B1,rz(A0)+.2)];v+=[(x,y+.1,z) for x,y,z in v];obj('dau',v,[(0,1,2,3),(7,6,5,4),(0,4,5,1),(3,2,6,7)],W)
box(11.45,B1+.03,F,.8,.04,2.11,WDZ)
for x in(11.41,12.25):box(x-.0,B1-.012,F,.05,.03,2.16,WDZ)
box(11.41,B1-.012,F+2.11,.89,.03,.05,WDZ)
for k in range(7):box(11.47+k*.113,B1+.045,F+.02,.006,.01,2.04,SS)
cyl(12.17,B1+.03,F+1.0,.018,.05,IN)
# mai: xa go, keo, tam cach nhiet, ton
ISO=mat('cachnhiet',(.72,.73,.74),.35,.55,bump=(.35,.01,9))
def sl(y0,y1,dz,t,m,x0=7.7,x1=14.0):
    v=[(x0,y0,rz(x0)+dz),(x1,y0,rz(x1)+dz),(x1,y1,rz(x1)+dz),(x0,y1,rz(x0)+dz)];v+=[(a,b,c+t) for a,b,c in v];obj('s',v,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)
for y in(8.0,9.8,11.6,13.4,15.15):sl(y,y+.09,.0,.14,WOX)
for i in range(8):
    x=8.15+i*.8;box(x,B0-.2,rz(x)+.13,.06,B1-B0+.4,.07,WO)
sl(B0-.3,B1+.3,.215,.01,ISO);ton(7.6,14.1,B0-.8,B1+.3,rz(7.6)+.27,rz(14.1)+.27,TO)
# --- BEP doc vach trai: tu lanh 9.6-10.3, mat bep 10.4-13.8
cab=mat('tubep',(.33,.17,.075),.42,bump=(.1,.001),kind='wood',scale=(9,1,9))
GR=mat('tulanh',(.09,.095,.10),.28,.7)
box(8.12,9.62,F+.03,.62,.62,1.02,GR,.012);box(8.12,9.62,F+1.06,.62,.62,.55,GR,.012);box(8.745,9.66,F+.75,.02,.025,.27,IN,.005);box(8.745,9.66,F+1.1,.02,.025,.2,IN,.005)
box(8.06,10.4,F,.5,3.4,.1,SS);box(8.06,10.4,F+.1,.56,3.4,.72,cab)
for i in range(6):
    y=10.41+i*.565;box(8.62,y,F+.12,.02,.555,.68,cab,.004);box(8.64,y+.2,F+.73,.018,.15,.012,SS)
box(8.05,10.38,F+.82,.62,3.44,.035,ST,.004)
box(8.05,10.38,F+.855,.012,3.44,.1,CE)
# gach op sau bep
op=mat('op',(.78,.79,.76),.15,kind='tile',c2=(.72,.74,.71),coords='Object',bump=(.2,.002),scale=(1,1,1));
box(8.045,12.5,F+.86,.01,1.35,.62,CE)
# chau doi
box(8.17,10.85,F+.70,.42,.8,.16,IN,.01);box(8.2,10.88,F+.858,.36,.35,.004,SS);box(8.2,11.27,F+.858,.36,.35,.004,SS)
tube((8.12,11.25,F+.855),(8.12,11.25,F+1.12),.013,IN);
pts=[(8.12+.1*(1-math.cos(t)),11.25,F+1.12+.1*math.sin(t)) for t in[i*.314 for i in range(11)]]
for p,q in zip(pts,pts[1:]):tube(p,q,.012,IN)
# bep tu + hut mui
box(8.2,12.55,F+.856,.42,.73,.01,mat('kinhden',(.01,.01,.012),.05),.003)
box(8.06,12.55,F+1.6,.48,.75,.05,IN,.006);box(8.06,12.78,F+1.65,.24,.28,.75,IN,.006)
# do bep
cyl(8.36,12.75,F+.87,.12,.12,IN);cyl(8.36,12.75,F+.99,.123,.01,IN);cyl(8.36,12.75,F+1.0,.015,.03,SS)
cyl(8.3,13.6,F+.857,.11,.17,CE);cyl(8.3,13.6,F+1.027,.11,.03,SS)
cut=box(8.14,11.95,F+.857,.02,.4,.28,WDY,.006);cut.rotation_euler[1]=-.12
for i,(yy,h) in enumerate([(12.38,.22),(12.44,.26)]):cyl(8.18,yy,F+.857,.033,h,[mat('chai',(.10,.16,.05),.08,tr=.6),mat('chai2',(.35,.12,.03),.1,tr=.5)][i])
bw=mat('su',(.75,.72,.65),.25);cyl(8.42,11.95,F+.857,.06,.06,bw,24,.1)
for i in range(4):
    o=cyl(8.4+random.uniform(-.03,.03),11.93+random.uniform(-.03,.03),F+.93,.035,.04,mat('chanh',(.25,.38,.04),.4),14)
# binh chua chay
cyl(8.3,8.05,F+.05,.075,.42,mat('do',(.45,.02,.015),.3));cyl(8.3,8.05,F+.47,.03,.08,SS)
# tu chen cu canh cua
box(8.08,7.9,F,1.15,.4,1.75,WDZ,.006)
for i in range(3):box(8.1+i*.375,8.3,F+.06,.365,.02,.8,cab,.004);box(8.1+i*.375,8.3,F+.92,.365,.015,.8,cab,.004)
# ban tron inox + 4 ghe go
cx,cy=11.25,11.3
cyl(cx,cy,F+.72,.6,.025,IN,64);cyl(cx,cy,F,.035,.72,IN);cyl(cx,cy,F,.28,.02,IN,48,.26)
def ghe(x,y,r):
    R=Matrix.Translation((x,y,F))@Matrix.Rotation(r,4,'Z');os=[box(-.2,-.2,.43,.4,.4,.03,WDZ,.008)]
    for a,b,h in((-.19,-.19,.43),(.155,-.19,.43),(-.19,.155,.92),(.155,.155,.92)):os.append(box(a,b,0,.035,.035,h,WDZ,.005))
    for z in(.62,.74,.86):os.append(box(-.19,.16,z,.38,.02,.06,WD,.004))
    os.append(box(-.18,-.18,.18,.36,.02,.03,WD));os.append(box(-.18,.165,.18,.36,.02,.03,WD))
    for o in os:o.matrix_world=R@Matrix.Translation(o.location)
ghe(cx-.05,cy+.82,.05);ghe(cx+.86,cy+.1,-1.6);ghe(cx-.86,cy-.1,1.5);ghe(cx+.1,cy-.86,3.2)
# mam com
cyl(cx+.05,cy+.05,F+.746,.12,.05,bw,32,.16);cyl(cx-.22,cy+.22,F+.746,.05,.055,bw,24,.075);cyl(cx+.3,cy-.2,F+.746,.05,.055,bw,24,.075);cyl(cx-.3,cy-.15,F+.746,.04,.16,mat('ly',(.9,.95,.95),.03,tr=.9),20)
for i in range(6):cyl(cx+.05+random.uniform(-.06,.06),cy+.05+random.uniform(-.06,.06),F+.79,.04,.05,mat('cam',(.62,.22,.02),.5),14)
# ke sat mat go
for x in(13.42,13.9):
    for y in(11.4,12.4,13.36):box(x,y,F,.035,.035,1.9,SS)
for z in(.12,.6,1.05,1.5,1.88):box(13.42,11.4,F+z,.52,2.0,.02,WO)
random.seed(3)
ps=[mat('h%d'%i,c,.7) for i,c in enumerate([(.30,.20,.11),(.55,.52,.45),(.08,.14,.17),(.40,.12,.06),(.2,.24,.12)])]
for z in(.14,.62,1.07,1.52):
    y=11.46
    while y<13.2:
        w=random.uniform(.18,.36);h=random.uniform(.14,.32)
        if random.random()<.8:box(13.52,y,F+z,.32,w,h,random.choice(ps),.008)
        y+=w+random.uniform(.03,.1)
# quat tran
fz=2.72;cyl(cx,cy,fz,.012,rz(cx)-fz,SS);cyl(cx,cy,fz-.1,.12,.12,SS,32)
for k in range(3):
    o=box(-.07+0,.1,0,.14,.55,.012,WDY,.005);o.matrix_world=Matrix.Translation((cx,cy,fz-.05))@Matrix.Rotation(k*2.094+.4,4,'Z')@Matrix.Rotation(.14,4,'Y')@Matrix.Translation((0,.4,0))
# cua so W2
AL=mat('nhom',(.30,.31,.32),.4,.6)
for y in(10.45,11.42,12.40):box(7.96,y,F+1.0,.06,.045,.95,AL)
for z in(F+1.0,F+1.905):box(7.96,10.45,z,.06,2.0,.045,AL)
KM=mat('kinhmo',(.90,.92,.91),.45,0,tr=.9);box(7.985,10.47,F+1.02,.005,1.95,.9,KM)
for i in range(16):box(8.03,10.52+i*.12,F+1.0,.014,.014,.95,AL)# song sat trong
# cua so W1 hop go
box(11.75,B0-.22,F+.69,2.2,.42,.06,WD,.006);box(11.75,B0-.18,F+1.95,2.2,.22,.05,WD)
for x in(11.8,12.82,13.84):box(x,B0-.1,F+.75,.05,.07,1.2,WDZ)
box(11.85,B0-.06,F+.76,2,.005,1.18,KM)
for i in range(16):box(11.92+i*.12,B0-.035,F+.75,.014,.014,1.2,AL)
fern(12.1,B0+.0,F+.83,.3);cyl(12.1,B0+0.0,F+.75,.07,.1,bw,24,.09)
cyl(13.5,B0+0.02,F+.75,.06,.1,mat('chau',(.4,.17,.09),.8),24,.085);mon(13.5,B0+.02,F+.84,.22)
# cua D7 mo
for x,r in((9.52,1.25),(11.48,-1.3)):
    s=1 if r>0 else -1;os=[box(0 if s>0 else -.96,-.02,0,.96,.04,1.0,TE,.004)]
    for q in(0,.9):os.append(box((q if s>0 else -q-.06),-.02,1.0,.06,.04,.93,TE))
    os.append(box(0 if s>0 else -.96,-.02,1.89,.96,.04,.06,TE));os.append(box(.05 if s>0 else -.91,-.003,1.0,.86,.006,.9,GL))
    for o in os:o.matrix_world=Matrix.Translation((x,B0-.05,F))@Matrix.Rotation(-r,4,'Z')@Matrix.Translation(o.location)
# den tha
LA=mat('den',(1,.72,.42),emit=9)
for dx in(-.0,):
    cyl(cx+.75,cy,2.35,.008,1.0,SS);cyl(cx+.75,cy,2.2,.16,.14,SS,32,.03);cyl(cx+.75,cy,2.19,.045,.05,LA)
# ngoai nha
box(-10,-6,-.4,60,60,.33,DA)
box(7,2,-.08,7,5.8,.06,mat('soi',(.42,.38,.32),.8,bump=(1,.03),kind='pebble',c2=(.62,.58,.5),vs=26))
box(3,7,-.08,4.6,9,.06,mat('dami',(.3,.29,.27),.95,bump=(.8,.02),kind='pebble',c2=(.42,.4,.37),vs=70))
for i in range(5):fern(7.2+random.uniform(-.2,.2),9+i*1.1,-.05,.6)
for i in range(12):mon(8.3+random.random()*1.2,3+random.random()*2.2,-.02,.5)
for y in(9.6,11.8,14):cau(3.0+y*.02,y,-.05,4.6)
tree(5.5,3.0,-.1,5,2,[LF1,LF2],120,.12,seed=5)
tree(1.5,16,-.1,6,2,[LF1,LF2],140,.15,seed=8)
box(-.5,-.2,.7,24,.2,2.0,WH2)
random.seed(4)
hc=[leafcluster(150,.5,.13,.065,[LF1,LF2,LF3][i%3]) for i in range(5)]
for i in range(420):
    y=random.uniform(4,22);inst(random.choice(hc),(y*.247-.3+random.gauss(0,.35),y,random.uniform(-.1,2.3)),(0,0,random.uniform(0,6.28)),random.uniform(.8,1.3))
for yy,ss in((9,3),(14.5,7),(19,9)):tree(-2.5,yy,-.1,7,2,[LF1,LF3],150,.18,seed=ss)
world(100,34,.3,3.6,.8)
area((11.3,8.0,2.3),(11.3,12,1),3.5,1.2,80,(1,.93,.84));area((8.0,11.45,1.9),(11,11.5,.8),1.9,.9,55,(.95,.98,1))
q=sys.argv[-1]=='full'
cam((13.35,8.25,F+1.62),(9.75,13.4,F+.95),20)
render('/home/claude/r3d/bep%s.jpg'%('' if q else '_t'),1440 if q else 720,900 if q else 450,110 if q else 40,.75)
