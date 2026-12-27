import sys;sys.path.insert(0,'/home/claude/r3d')
from nha import *
q=sys.argv[-1]=='full';nhachinh();opchan();saunha()
# cua hong D1 dong
canhcua(Matrix.Translation((14.1,8.45,0))@Matrix.Rotation(1.5708,4,'Z'),.8,2.12)
# ban lam viec go 2,0x1,2 co san, may tinh
DK=mat('godo',(.16,.045,.022),.3,bump=(.08,.001),kind='wood',scale=(1,8,8))
_n0=len(COL.objects)
box(15.78,8.78,.72,2.0,1.15,.045,DK,.008)
for x in(15.82,17.3):
    box(x,8.85,.05,.44,1.0,.67,DK,.004)
    for k in range(3):box(x+.02,8.835,.09+k*.205,.4,.018,.19,DK,.008);box(x+.16,8.822,.18+k*.205,.12,.012,.012,IN)
box(16.35,9.45,.78,.24,.18,.012,SS);box(16.46,9.52,.79,.03,.02,.14,SS);box(16.17,9.5,.9,.62,.02,.37,SS,.006);box(16.185,9.497,.915,.59,.004,.335,mat('mh',(.02,.05,.09),.1,emit=.6))
box(16.25,9.08,.768,.44,.14,.02,SS,.004);box(16.78,9.12,.768,.065,.1,.03,SS,.01)
cyl(17.45,9.5,.765,.05,.1,CE,24);fern(17.45,9.5,.86,.22)
box(17.1,9.62,.765,.05,.2,.26,TE);box(17.155,9.62,.765,.04,.2,.24,BGD);box(17.2,9.62,.765,.05,.2,.27,CE)
# ghe
box(16.25,8.05,.44,.48,.46,.06,SS,.02);o=box(16.26,8.02,.56,.46,.05,.5,SS,.02);cyl(16.49,8.28,.08,.03,.37,IN)
for k in range(5):tube((16.49,8.28,.1),(16.49+.27*math.cos(k*1.257),8.28+.27*math.sin(k*1.257),.05),.016,SS)
for _o in list(COL.objects)[_n0:]:_o.matrix_world=Matrix.Translation((.62,0,0))@_o.matrix_basis
# tu mang nho canh vach, wifi
box(15.95,9.5,.0,.3,.42,.62,WDZ,.006);box(15.98,9.6,.64,.24,.24,.05,SS,.01)
for k in(0,1):tube((16.0+k*.2,9.82,.68),(16.0+k*.2,9.84,.86),.007,SS)
box(15.95,9.92,1.95,.26,.07,.2,CE,.01)
# TV tuong phai? ban tra go cu + 2 ghe ben trai
box(14.32,6.35,.40,.62,1.25,.05,WO,.008)
for a,b in((.04,.05),(.5,.05),(.04,1.12),(.5,1.12)):box(14.32+a,6.35+b,0,.07,.07,.4,WO)
cyl(14.6,7.1,.45,.085,.09,CE,24,.07);cyl(14.72,6.85,.45,.035,.05,CE);cyl(14.5,6.8,.45,.035,.05,CE)
cyl(18.1,6.15,0,.17,.34,mat('chaudat',(.36,.15,.08),.85),32,.21);mon(18.1,6.15,.34,.6)
# tu lanh khong con o day; o cam, cong tac
oc('y',RW,8.35,1.2,-1);oc('x',9.988,18.2,1.35);oc('x',9.988,18.03,1.35)
rm=mat('remx',(.60,.53,.42),.95,bump=(.3,.004,40))
def rem(b0,b1,s):
    vs=[];n=60
    for i in range(n+1):
        y=b0+(b1-b0)*i/n;d=.035*math.sin(i*1.05)
        vs+=[(18.42+d,y,.92),(18.42+d*.8,y,2.52)]
    obj('rem',vs,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)],rm,True)
rem(8.0,8.3,1);tube((18.42,6.1,2.55),(18.42,8.45,2.55),.012,IN)
denop(16,7.9,.2);denop(14.9,12);denop(14.9,16)
world(110,40,.35,2.4,.8);anhsang_trong();area((16,5.2,2.2),(16,9,1),2.6,2.0,75,(1,.97,.92))
cam((16.75,5.88,1.42),(17.12,10,1.42),22.5)
render('/home/claude/r3d/khach%s.jpg'%('' if q else '_t'),1440 if q else 720,810 if q else 405,120 if q else 32,.35)
