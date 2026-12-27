import sys;sys.path.insert(0,'/home/claude/r3d')
from nha import *
q=sys.argv[-1]=='full';nhachinh();saunha()
canhcua(Matrix.Translation((A+.1,14.12-.02,0)) if 0 else Matrix.Translation((A+.1,13.93,0))@Matrix.Rotation(-.10,4,'Z'),.7,2.1)
# phong ngu 1: may lanh, giuong, tu ao trang 3 canh co san
giuong(17.05,11.2,1.35,2.0)
g=mat('goi',(.80,.79,.75),.95,bump=(.2,.004,20))
for x in(17.15,17.8):
    o=box(x,11.25,.53,.6,.4,.14,g,.06);o.rotation_euler[0]=.18
ch=mat('chan',(.20,.27,.29),.95,bump=(.4,.008,14));box(17.03,12.5,.50,1.39,.72,.05,ch,.02)
box(17.3,10.12,2.33,.82,.21,.28,CE,.03);box(17.35,10.32,2.35,.72,.012,.05,SS)
oc('y',RW,13.75,1.0,-1);oc('x',14.1,16.2,1.0)
box(16.0,13.55,0,.0001,.0001,.0001,CE)
rm=mat('remx',(.60,.53,.42),.95,bump=(.3,.004,40))
for b0,b1 in((11.9,12.25),(13.3,13.65)):
    vs=[];n=54
    for i in range(n+1):y=b0+(b1-b0)*i/n;d=.035*math.sin(i*1.05);vs+=[(18.41+d,y,.9),(18.41+d*.8,y,2.5)]
    obj('rem',vs,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)],rm,True)
tube((18.41,11.8,2.53),(18.41,13.75,2.53),.012,IN)
denop(17.1,12.2,.17);denop(15.0,12)
world(110,40,.35,2.4,.8);anhsang_trong();area((14.6,13.0,2.2),(17,12.8,1.2),1.2,1.2,30,(1,.96,.9))
cam((14.62,13.72,1.5),(18.5,12.85,1.30),21)
render('/home/claude/r3d/ngu%s.jpg'%('' if q else '_t'),810 if q else 450,1200 if q else 667,120 if q else 32,.8)
