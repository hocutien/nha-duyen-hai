import sys;sys.path.insert(0,'/home/claude/r3d')
from nha import *
q=sys.argv[-1]=='full';nhachinh(D2=True);opchan();saunha()
# canh cua 2 phong ngu mo vao trong
for b in(13.2,17.3):canhcua(Matrix.Translation((A+.1,b+.05,0))@Matrix.Rotation(1.15,4,'Z')@Matrix.Translation((0,0,0)),.7,2.1)
canhcua(Matrix.Translation((14.1,16.55,0))@Matrix.Rotation(1.5708,4,'Z'),.7,2.12)
denop(15.0,12);denop(15.0,16);denop(16,7.9,.2)
box(14.2,17.05-.0,0,.0001,.0001,.0001,CE)
oc('y',A,13.0,1.22,-1);oc('y',A,17.1,1.22,-1);oc('y',14.2,16.3,1.22)
# wifi so 2 tren cao cuoi hanh lang
box(A-.17,17.45,2.12,.17,.26,.02,WDZ);box(A-.15,17.5,2.14,.12,.18,.04,SS,.008)
for k in(0,1):tube((A-.05,17.52+k*.14,2.17),(A-.04,17.52+k*.14,2.34),.006,SS)
# tu giay thap + chau cay cuoi hanh lang
box(14.22,13.4,0,.32,1.0,.8,WDZ,.006)
for k in(0,1):box(14.54,13.42+k*.49,.04,.012,.47,.72,WDZ,.004);cyl(14.555,13.78+k*.14,.42,.012,.02,IN)
cyl(14.38,14.15,.8,.06,.12,CE,24,.075);fern(14.38,14.15,.92,.26);box(14.27,13.5,.8,.2,.3,.05,BGD,.01)
# vuon sau nhin qua cua
box(5,18.5,-.3,20,12,.15,mat('codat2',(.07,.12,.03),.95,bump=(.8,.03,8),var=.4,vs=1.2));box(14,18.5,-.15,1.7,.8,.14,CO)
for k in range(6):cyl(14.75+random.uniform(-.1,.1),19.7+k*.7,-.16,.26,.05,CO,9,.25,False)
grass(12.5,18,19.2,27,-.15,2600,.12,lambda x,y:abs(x-14.75)<.35 and random.random()<.8)
hc=[leafcluster(150,.6,.15,.07,[LF1,LF2,LF3][i%3]) for i in range(5)]
for k in range(330):inst(random.choice(hc),(random.uniform(8,23),28+random.gauss(0,.8),random.uniform(-.2,2.6)),(0,0,random.uniform(0,6.28)),random.uniform(.8,1.5))
tree(17.6,25,-.2,5.5,3,[LF1,LF2],150,.15,seed=11)
# giuong thay thoang trong phong
giuong(17.15,11.9,1.25,2.0);giuong(17.15,16.0,1.25,2.0)
world(245,42,.3,2.6,.8);anhsang_trong();area((14.9,9.6,2.6),(15,14,1),1.0,.8,55,(1,.96,.9))
cam((15.25,9.7,1.42),(16.2,13.6,1.38),23)
render('/home/claude/r3d/hl%s.jpg'%('' if q else '_t'),1200 if q else 720,675 if q else 405,56 if q else 24,.7)
