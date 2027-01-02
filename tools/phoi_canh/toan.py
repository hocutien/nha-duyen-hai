import sys,os,time
OUT='/home/claude/r3d/pano/';os.makedirs(OUT,exist_ok=True)
MODE=sys.argv[1];CHON=sys.argv[2].split(',') if len(sys.argv)>2 else None
# diem dung: x,y,san,phoi sang,trong nha
DIEM={'san':(11.3,3.4,-.5,.15,0),'hien':(9.75,5.55,-.5,.35,0),'khach':(16.95,7.65,0,.55,1),'hl':(15.0,11.7,0,.6,1),'ngu1':(16.55,12.9,0,.6,1),'hl2':(15.0,16.6,0,.6,1),'ngu2':(16.55,15.7,0,.6,1),
'giat':(11.75,17.0,0,.7,1),'wc2':(13.2,16.3,.05,.9,1),'wc':(9.25,16.75,.05,1.0,1),'bep':(10.0,9.35,0,.85,1),'vuon':(14.55,20.45,-.1,.45,0),'xuong':(9.35,20.95,.45,.8,1),'de':(14.0,24.9,-.1,.2,0)}
sys.argv=['toan','vuon','full']
s=open('vuon.py').read();s=s[:s.index("RU=mat('ruong'")]
a_='return Y+.57*r-2.4*f+noise.noise((x*.35,y*.35,0))*.03';assert a_ in s
s=s.replace("def gz(x,y):","def lo_(x,y):\n    k=1-_st((y-15.6)/1.8) if x<8.1 else 1 if y<8.1 and x<13.9 else 1 if y<2.4 else 0\n    return .38*k\ndef gz(x,y):",1).replace(a_,a_+'-lo_(x,y)')
def _cat(a,b,moi_=''):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+moi_+s[j:]
s=s.replace("box(9.47,20.22,S,.06,3.56,2.6,PV);","")
_cat('# bang treo do nghe','# cua ban co','''# bang treo do nghe tren vach truoc
box(8.35,20.225,S+.85,2.75,.02,.78,GOS[2])
for i in range(24):
    x=8.5+(i%12)*.215;z=S+1.56-(i//12)*.38;tube((x,20.255,z),(x,20.255,z-random.uniform(.14,.24)),.011,IN,8);box(x-.02,20.245,z-.33,.04,.03,.12,[DO,CAM,DE,XL][i%4],.006)
''')
_cat('# lab\n','# tran lab','''
box(9.37,23.08,S+.84,1.95,.66,.06,GOS[2],.006)
for x in(10.3,11.2):
    for y in(23.12,23.64):box(x,y,S,.09,.09,.84,GOS[1])
box(9.4,23.15,S+.22,1.9,.55,.03,GOS[0])
for i in range(4):box(9.5+i*.45,23.2,S+.25,.36,.4,random.uniform(.18,.3),[SS,CAM,GOS[1],BN][i],.01)
box(9.75,23.2,S+.9,.5,.3,.26,mat('maybao',(.55,.40,.06),.4),.02);box(9.7,23.22,S+.93,.6,.26,.04,IN)
box(10.75,23.12,S+.9,.2,.3,.16,SS,.02);tube((10.85,23.05,S+.98),(10.85,23.3,S+.98),.03,IN)
for i in range(6):box(11.02+i*.05,23.0-i*.0,S,.035,.12,random.uniform(1.6,2.2),GOS[i%4])
box(9.7,21.4,S+.74,1.15,.62,.045,GOS[0],.006)
for x in(9.76,10.72):
    for y in(21.45,21.94):box(x,y,S,.055,.055,.74,GOS[1])
for i in range(3):box(9.8,21.47+i*.13,S+.785,.95,.1,.03,GOS[(i+1)%4])
box(10.35,21.8,S+.785,.2,.14,.12,XL,.02)
''')
s=s.replace("box(9.5,20.2,S+2.38,1.9,3.6,.03,CE)\n","")
exec(s)
import lib;lib.NAY=5
RU=mat('ruong',(.13,.17,.055),.95,var=.5,vs=.05);box(-900,-1500,-.45,1800,1493,.3,RU)
world(205,34,.15,4.6,.7,(1,.85,.66))
bpy.context.view_layer.update()
LAF={m_.name for m_ in(LF1,LF2,LF3,LC,LT,LM)}|{'lado','hoagiay','hoavang','hoatrang','co','thanchuoi','thanvang','thandua','traidua','thancau'}
KH=[(6.02,11.38,20.22,23.78,S-.02,9),(13.9,18.7,5.4,18.5,-1,4),(7.8,14.1,7.6,18.5,-1,3)]
CP=[Vector((v[0],v[1],v[2]+1.5)) for k,v in DIEM.items()]
def don(ds,trong=True):
    n=0
    for o in ds:
        if o.type!='MESH' or not o.data.materials or o.data.materials[0] is None or o.data.materials[0].name not in LAF:continue
        W4=o.matrix_world;v=o.data.vertices;st=max(1,len(v)//50);hit=False
        L0=W4.translation;gan=[c for c in CP if (c-L0).length<3.2]
        for k_ in range(0,len(v),st):
            w=W4@v[k_].co
            if trong and any(a<w.x<b and c<w.y<d and e<w.z<f for a,b,c,d,e,f in KH) or any((w-c).length<.75 for c in gan):hit=True;break
        if hit:bpy.data.objects.remove(o);n+=1
    return n
print('don',don(list(COL.objects)))
LIBK={'tuong','tuong2','gach','go','goy','goz','gocu','gocux','ton','betong','nenlang','inox','sat','covit','kinh','daden','bonggio','bonggiodo','dat','trang','vocay','la1','la2','la3','mang','thancau'}
def moi():
    for k in list(M):
        if k not in LIBK:M.pop(k)
def lay(f,a,b,bo=()):
    t=open(f).read();i=t.index(a);j=t.index(b,i);t=t[i:j]
    return '\n'.join(l for l in t.split('\n') if not any(x in l for x in bo))
A=15.8;q=True
# ---- phong khach
moi();opchan();exec(open('lab_wc2.py').read())
canhcua(Matrix.Translation((14.25,8.42,0))@Matrix.Rotation(.0,4,'Z'),.8,2.12)
A=15.8;moi();exec(lay('hl.py','# canh cua 2 phong','# vuon sau nhin',('denop','14.1,16.55','.0001')))
A=15.8;moi();exec(lay('ngu.py','# phong ngu 1','denop(17.1',('.0001',)))
canhcua(Matrix.Translation((14.02,17.27,0))@Matrix.Rotation(math.pi-.1,4,'Z'),.7,2.12)
for x,y,r_ in((16,7.9,.2),(15.0,11.9,.13),(15.0,15.6,.13),(17.1,12.2,.17),(17.1,16.2,.17)):denop(x,y,r_)
# phong ngu 2: giuong, tu ao trang 3 canh, rem
giuong(17.1,16.05,1.3,2.0);g2=mat('goi2',(.80,.79,.75),.95,bump=(.2,.004,20))
for x in(17.15,17.76):o=box(x,17.55,.53,.56,.38,.14,g2,.06)
box(17.08,16.1,.50,1.34,.8,.05,mat('chan2',(.42,.30,.20),.95,bump=(.4,.008,14)),.02)
box(17.0,14.22,0,1.2,.55,1.9,CE,.008)
for k in range(3):box(17.01+k*.4,14.77,.05,.38,.015,1.8,CE,.006);cyl(17.33+k*.4,14.8,1.0,.012,.02,IN)
rm=mat('remx',(.60,.53,.42),.95,bump=(.3,.004,40))
for b0,b1 in((16.0,16.35),(17.4,17.75)):
    vs=[];n=54
    for i in range(n+1):y=b0+(b1-b0)*i/n;d=.035*math.sin(i*1.05);vs+=[(18.41+d,y,.9),(18.41+d*.8,y,2.45)]
    obj('rem',vs,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)],rm,True)
tube((18.41,15.95,2.48),(18.41,17.8,2.48),.012,IN)
for x,y,e in((16.4,7.6,45),(15.0,12.2,16),(15.0,15.8,16),(17.0,12.4,30),(17.0,16.3,30)):area((x,y,zc(y)-.12),(x,y,0),1.0,1.0,e,(1,.93,.84))
for b in(7.3,12.8,16.9):area((18.85,b,1.8),(17,b,1.2),1.1,1.3,55,(1,.98,.95))
# ---- bep, nha phu: ha 0,45 cho dong muc nen da nang
moi();n0=len(COL.objects);t=lay('bep.py','F=.45','# ngoai nha',('box(11.45,B1+.03','box(11.47+k*.113','cyl(12.17,B1',"box(A1+.05,8.4"))
t=t.replace("wall('y',A1,2,F-.5,17,.2,4.6,[(6.4,7.3,.5,2.7)],BR)","wall('y',A1,5.5,F-.5,13,.1,4.3,[(2.9,3.8,.5,2.7),(11.0,11.8,.5,2.7)],GACH)")
t=t.replace('for x,r in((9.52,1.25),(11.48,-1.3)):','for x,r in((11.48,-.0001),(11.46,-.0001)):').replace('Matrix.Translation((x,B0-.05,F))','Matrix.Translation((x,B0-.05-(.06 if x<11.47 else 0),F))')
exec(t)
for k in(0,1):area((10.2+k*2.2,10+k*2.5,2.95),(10.2+k*2.2,10+k*2.5,0),1.2,1.2,38,(1,.92,.82))
area((8.25,11.45,1.95),(11,11.5,.9),1.8,.8,35,(.95,.98,1));area((12.6,8.05,2.0),(12,12,.8),1.8,1.0,35,(1,.96,.9))
bpy.context.view_layer.update()
BEPO=list(COL.objects)[n0:]
for o in BEPO:o.location.z-=.45
F=0
for k in range(1):
    c=box(0,0,0,.78,.035,2.05,WDZ,.004);c.matrix_world=Matrix.Translation((12.23,15.42,.01))@Matrix.Rotation(1.45,4,'Z')@Matrix.Translation((.39,0,1.02))
# ---- khu giat + WC 1, nen dong muc
moi();TS=mat('gachwc',(.62,.68,.68),.15,kind='tile',c2=(.58,.645,.645),scale=(1,1,1),coords='Object',bump=(.15,.001));NN=mat('nenwc',(.30,.32,.32),.4,kind='tile',c2=(.27,.29,.29),scale=(2,2,2));TT=mat('tuongtrong',(.76,.745,.70),.8)
box(8.05,15.4,-.12,5.95,3.0,.12,mat('nengiat',(.55,.54,.51),.2,kind='tile',c2=(.52,.51,.48)));box(8.05,15.4,0,1.9,3.0,.05,NN)
box(13.97,15.4,0,.03,1.1,2.6,TT);box(13.97,17.3,0,.03,1.1,2.6,TT);box(13.97,16.5,2.2,.03,.8,.4,TT);box(10.05,18.37,0,3.03,.03,2.45,TT);box(13.9,18.37,0,.1,.03,2.45,TT)
wall('y',9.95,15.4,0,3.0,.1,2.6,[(1.4,2.1,.05,2.1)],TT)
for bx in((8.05,15.4,1.9,.02),(8.05,18.375,1.9,.02)):box(bx[0],bx[1],.05,bx[2],bx[3],2.1,TS)
box(8.05,15.4,.05,.02,3.0,2.1,TS)
wall('y',9.93,15.42,.05,2.96,.02,2.1,[(1.38,2.08,0,2.05)],TS)
box(8.05,15.4,2.56,5.95,3.0,.03,mat('tranwc',(.74,.76,.75),.5));
c=box(10.07,16.1,.02,.035,.72,2.06,mat('cualua',(.62,.66,.66),.35),.005);box(10.06,15.95,2.12,.04,1.55,.05,IN)
SU=mat('suwc',(.86,.87,.86),.08)
box(8.4,18.12,.45,.40,.2,.40,SU,.03);khoi([(-.62,0),(-.62,.12),(-.70,.36),(-.66,.41),(0,.41),(0,0)],.36,SU,8.6,18.2,.05,.05);o=cyl(8.6,17.78,.47,.19,.035,SU,40);o.scale=(1,1.32,1)
box(9.35,18.3,.75,.3,.012,.42,mat('khan',(.45,.55,.52),.95,bump=(.4,.004,60)),.01)
box(8.09,16.65,1.42,.09,.36,.42,CE,.03);tube((8.14,16.83,1.42),(8.14,16.5,.95),.008,IN);tube((8.12,16.42,.9),(8.12,16.42,1.95),.011,IN);cyl(8.2,16.42,1.88,.05,.03,IN)
for y in(15.5,15.9):pass
RT=mat('remtam',(.62,.70,.70),.6);vs=[];n=50
for i in range(n+1):x=8.1+.45*i/n;d=.03*math.sin(i*1.1);vs+=[(x,16.52+d,.12),(x,16.52+d*.8,1.98)]
obj('remtam',vs,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)],RT,True);tube((8.07,16.52,2.0),(9.93,16.52,2.0),.012,IN)
cyl(8.95,15.75,.051,.06,.004,IN,24);box(8.1,15.44,1.15,.5,.12,.015,GL);[cyl(8.18+k*.11,15.5,1.165,.028,.17,[CE,TE,BGD][k]) for k in range(3)]
box(8.1,18.33,1.5,.0001+.01,.01,.01,CE)
# may giat + say chong, lavabo, guong, ke khan
def may(z):
    box(12.33,17.62,z,.62,.72,.86,CE,.02);cc=Matrix.Translation((12.64,17.615,z+.40))@Matrix.Rotation(math.pi/2,4,'X')
    for r_,m_,d in((.215,IN,.012),(.175,mat('kinhmay',(.02,.025,.03),.05),.02)):o=cyl(0,0,0,r_,d,m_,40);o.matrix_world=cc
    box(12.36,17.612,z+.72,.56,.01,.11,mat('bangdk',(.10,.105,.11),.3));o=cyl(0,0,0,.035,.03,IN,24);o.matrix_world=Matrix.Translation((12.64,17.61,z+.775))@Matrix.Rotation(math.pi/2,4,'X')
may(.02);may(.92)
box(11.60,17.98,.78,.6,.40,.14,SU,.04);box(11.68,18.03,.905,.44,.27,.02,mat('longchau',(.70,.72,.72),.1),.01);tube((11.9,18.34,.92),(11.9,18.34,1.08),.013,IN);tube((11.9,18.34,1.08),(11.9,18.2,1.06),.011,IN);tube((11.9,18.25,.3),(11.9,18.25,.78),.02,IN)
box(11.62,18.355,1.2,.56,.012,.7,mat('guong',(.9,.92,.92),.02,1),.003)
for z in(.35,.8,1.25,1.7):box(10.12,17.98,z,1.3,.38,.025,WDZ)
KK=[mat('kh%d'%i,c,.95,bump=(.4,.004,60)) for i,c in enumerate([(.62,.60,.54),(.20,.30,.32),(.50,.28,.18),(.70,.70,.68)])]
for z in(.375,.825,1.275):
    for k in range(4):
        for h in range(random.randint(2,4)):box(10.17+k*.31,18.02,z+h*.05,.26,.3,.045,KK[(k+h)%4],.015)
# WC 2: long 1,5 x 1,15
wall('x',12.35,16.6,0,1.62,.1,2.56,[(.70,1.40,.05,2.1)],TT);box(12.35,15.4,0,.1,1.2,2.56,TT);box(12.45,15.4,0,1.5,1.2,.05,NN)
box(12.45,15.4,.05,1.5,.02,2.1,TS);box(12.45,15.4,.05,.02,1.2,2.1,TS);box(13.95,15.4,.05,.02,1.2,2.1,TS);wall('x',12.45,16.58,.05,1.5,.02,2.1,[(.60,1.30,0,2.05)],TS)
c=box(12.40,16.72,.02,.72,.035,2.06,mat('cualua',(.62,.66,.66),.35),.005);box(12.36,16.71,2.12,1.55,.04,.05,IN)
box(12.65,15.43,.45,.40,.2,.40,SU,.03);khoi([(0,0),(0,.41),(.62,.41),(.66,.36),(.60,.12),(.56,0)],.36,SU,12.85,15.44,.05,.05);o=cyl(12.85,15.86,.47,.19,.035,SU,40);o.scale=(1,1.32,1)
box(13.38,15.43,.78,.5,.34,.13,SU,.04);cyl(13.63,15.62,.9,.13,.012,mat('longchau2',(.66,.68,.68),.1),32);tube((13.63,15.47,.9),(13.63,15.47,1.06),.012,IN);tube((13.63,15.47,1.06),(13.63,15.58,1.04),.01,IN);tube((13.63,15.5,.3),(13.63,15.5,.78),.02,IN)
box(13.40,15.425,1.2,.46,.012,.62,mat('guong',(.9,.92,.92),.02,1),.003);box(13.93,16.0,1.25,.012,.3,.4,mat('khan',(.45,.55,.52),.95,bump=(.4,.004,60)),.01)
area((13.2,16.0,2.5),(13.2,16,0),.6,.6,11,(1,.96,.9));cyl(13.2,16.0,2.53,.11,.03,mat('mang2',(1,.96,.88),emit=2.0),32)
for y,x in((16.9,12.3),(17,9)):area((x,y,2.5),(x,y,0),1.1,.9,26,(1,.96,.9));cyl(x,y,2.53,.14,.03,mat('mang2',(1,.96,.88),emit=2.0),36)
# ---- mat truoc nha chinh + san truoc
moi();wall('x',14,5.44,0,RW-13.8,.1,zr(5.5),[(.8,4.0,0,2.95)],mat('darua',(.40,.39,.37),.95,bump=(.8,.012),kind='pebble',c2=(.22,.22,.22),vs=120))
XB2=mat('xmsach2',(.30,.29,.27),.9,bump=(.3,.005,16),var=.3,vs=.55);wall('y',13.985,5.5,-.4,2.2,.015,zr(7)+.4,[],XB2)
for i in range(40):
    for x0,sg in((14.8,1),):box(x0+sg*i*.0815,5.36+(.05 if i%2 else 0),.02,.02,.07,2.9,mat('cuaxep',(.20,.23,.235),.5,.4),.003)
box(13.85,2.35,2.92,RW-13.45,3.15,.14,XB2,.01);box(13.85,2.35,2.92,RW-13.45,.1,.42,XB2,.01);box(13.85,2.35,2.92,.1,3.1,.42,XB2,.01)
MZ=mat('mosaic',(.06,.065,.07),.35,kind='tile',c2=(.62,.62,.60),scale=(12,12,12))
for a in(14.0,RW-.05):box(a,2.45,-.4,.25,.25,3.35,MZ)
box(14,2.5,-.02,RW-13.8,3.0,.03,NTR)
SOI=mat('soi2',(.42,.38,.32),.8,bump=(1,.03),kind='pebble',c2=(.62,.58,.5),vs=26);box(8.0,0,-.62,6.0,7.7,.14,SOI);DMI=mat('dami',(.3,.29,.27),.95,bump=(.8,.02),kind='pebble',c2=(.42,.4,.37),vs=70);box(3.0,5.6,-.62,5.0,9.8,.12,DMI)
v=[(3.0,-.2,.25),(7.9,-.2,.25),(7.9,5.7,-.5),(3.0,5.7,-.5),(3.0,-.2,-.7),(7.9,-.2,-.7),(7.9,5.7,-.7),(3.0,5.7,-.7)];obj('docxe',v,[(0,1,2,3),(1,5,6,2),(0,3,7,4)],DMI)
for k in range(4):box(10.5,.0+k*.32,-.7,1.4,.34,.87-k*.19-.02,CO,.01)
for i in range(4):o=cyl(11.15+(.16 if i%2 else -.1),1.85+i*.86,-.485,.36,.045,CO,9,.34,False);o.scale=(1.25,.9,1);o.rotation_euler[2]=i
box(7.95,7.70,-.72,6.05,.1,.71,CO);box(7.90,7.70,-.72,.1,10.7,.71,CO);box(14,2.5,-.72,RW-13.8,3.0,.70,XB2);box(13.96,5.5,-.72,.05,2.3,.5,XB2)
# ghe go hien + chau
box(17.3,3.0,.42,.5,1.5,.05,WDZ,.01);[box(17.33,y,0,.44,.08,.42,WDZ,.005) for y in(3.1,4.3)]
WT=mat('tuongrao',(.72,.69,.62),.9,bump=(.25,.004,50),var=.08,vs=1)
for a0,a1 in((-.5,3.1),(7.8,10.0),(12.3,13.9)):box(a0,-.2,-.72,a1-a0,.18,2.62,WT);box(a0-.03,-.24,1.9,a1-a0+.06,.26,.07,XB2)
box(18.4,-.2,-.72,4.5,.18,2.62,WT);box(13.9,-.2,-.72,4.5,.18,2.62,WT);box(13.87,-.24,1.9,4.56,.26,.07,XB2)# 01/2027 bo mang bong gio, xay kin
for i in range(31):box(3.12+i*.151,-.14,.27,.135,.03,1.56,random.choice(GOS))
for z in(.42,1.6):box(3.1,-.11,z,4.7,.03,.09,SS)
for i in range(8):box(10.58+i*.147,-.14,.27,.135,.03,1.68,random.choice(GOS))
for x in(10.0,11.8):box(x,-.32,-.4,.5,.42,2.75,XB2,.01)
box(9.9,-.45,2.35,2.5,.75,.13,XB2,.01)
box(-300,-8,-.5,700,7.6,.74,mat('nhua',(.045,.046,.048),.85,bump=(.3,.01,60),var=.2,vs=.8))
random.seed(17)
for x,y,s_ in((8.35,1.0,1),(8.4,2.9,.9),(8.5,4.6,1),(13.4,1.0,1),(13.3,2.6,.85),(9.4,1.0,.9),(8.4,6.3,.85)):thiendieu(x,y,s_)
for x,y,s_ in((9.0,2.0,1),(8.9,3.8,.9),(13.5,1.8,.9),(12.9,.6,.95),(8.9,5.6,.8),(13.55,3.9,.8),(9.9,.5,.8)):trauba(x,y,s_)
for x,y in((9.4,2.9),(9.3,4.7),(13.1,3.3),(8.8,.6),(13.4,5.0),(12.6,1.3),(9.2,6.4)):fern(x,y,gz(x,y),random.uniform(.45,.7))
buichuoi(8.45,3.6,1.7);caubui(13.35,.5,2.8,7);caubui(8.4,.5,2.9,7);cau(19.6,3.2,Y,5.0);dua(20.8,2.2,3.0)
hc=[leafcluster(140,.55,.14,.07,[LF1,LF2,LF3][i%3]) for i in range(5)]
for i in range(160):y=random.uniform(.5,6.5);inst(random.choice(hc),(y*.247+.2+random.gauss(0,.3),y,random.uniform(-.2,1.8)),(0,0,random.uniform(0,6.28)),random.uniform(.8,1.3))
exec(open('cua_vao.py').read())
cyl(17.9,5.0,0,.19,.36,mat('chaudat',(.36,.15,.08),.85),32,.24);trauba(17.9,5.0,.6)
for x,y,s_ in((8.55,5.55-.9,.9),(9.0,5.2-.6,.8)):trauba(x,y,s_)
bpy.context.view_layer.update();print('don2',don(list(COL.objects),False),len(COL.objects))
import os as _os
# ---- dung anh 360
c=bpy.data.cameras.new('p');c.type='PANO'
try:c.panorama_type='EQUIRECTANGULAR'
except Exception:c.cycles.panorama_type='EQUIRECTANGULAR'
c.clip_end=3000
co=bpy.data.objects.new('p',c);co.rotation_euler=(math.pi/2,0,0);COL.objects.link(co);SC.camera=co
SC.render.use_persistent_data=True
W_,H2,sO,sI=(640,320,8,10) if MODE=='thu' else (2048,1024,14,14)
for k,(x,y,z,ex,tr) in DIEM.items():
    if CHON and k not in CHON:continue
    if MODE!='thu' and _os.path.exists(OUT+k+'.xong'):continue
    
    for o in[o for o in COL.objects if o.type=='LIGHT' and o.data.type=='SUN']:bpy.data.objects.remove(o)
    if k in('san','khach','hien','ve','bep'):world(75,40,.17,4.2,.7,(1,.90,.76))
    else:world(205,34,.15,4.6,.7,(1,.85,.66))
    co.location=(x,y,z+1.5);t0=time.time();render(OUT+k+('_t' if MODE=='thu' else '')+'.jpg',W_,H2,sI if tr else sO,ex);print('XONG',k,round(time.time()-t0),flush=True)
    if MODE!='thu':open(OUT+k+'.xong','w').close()

# anh phoi canh thuong
PC_={'ve':((6.2,3.3,1.25),(10.0,7.5,.55),20,.3),'sn':((5.2,11.8,1.05),(7.55,9.45,.05),19,.65),'lab':((14.95,7.55,1.8),(17.75,9.25,.95),17,.55),'xuong':((11.1,20.5,2.15),(7.6,22.7,1.05),17,.75)}
for k,(p,t,l_,ex) in PC_.items():
    if CHON and 'pc_'+k not in CHON:continue
    if k=='ve':      # bo cay dai lo vao ngay truoc ong kinh de thay mat tien
        for o in COL.objects:
            if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name in LAF|{'hoathien','hoathienx'} and 8.0<o.location.x<9.8 and 2.8<o.location.y<6.5:o.hide_render=True
    cam(p,t,l_);render(OUT+'pc_'+k+('_t' if MODE=='thu' else '')+'.jpg',*((640,400,14) if MODE=='thu' else (1200,750,40)),ex);print('XONG pc',k,flush=True)
