# goc ve nha 02/01/2027: nha xe -> san nuoc hong trai (a 6,85-7,95; b 8,8-10,2; +0,27, khuat sau vach go) -> hien gach tau (6,9-11,75; +0,30) -> cua D7. Trong canh nen nha = 0 (da nang 0,45) nen ha 0,45
bpy.context.view_layer.update();Zs,Zh=-.18,-.15;ZY=-.10
GN=mat('gachnham',(.23,.235,.23),.75,kind='tile',c2=(.20,.205,.20),scale=(2,2,2),bump=(.3,.002));VX=mat('vachsn',(.60,.585,.54),.85,bump=(.2,.004,45),var=.06,vs=1);TN=mat('opsn',(.16,.30,.31),.25,kind='tile',c2=(.13,.26,.28),scale=(4,4,4),var=.1,vs=3)
for o in list(COL.objects):      # don cay, da buoc nam trong goc nay
    w=o.matrix_world.translation
    if o.type=='MESH' and (6.4<w.x<11.8 and 4.9<w.y<7.68 or 3.5<w.x<7.95 and 5.6<w.y<15.45) and w.z<2.3 and o.data.materials and o.data.materials[0] and (o.data.materials[0].name in LAF|{'hoathien','hoathienx'} or (w.z<0 and o.data.materials[0] is CO)):bpy.data.objects.remove(o)
GT=mat('gachtau',(.40,.15,.07),.8,kind='tile',c2=(.34,.12,.055),scale=(3.33,3.33,3.33),bump=(.3,.002),var=.15,vs=2)
VT=mat('sonvang',(.66,.50,.29),.85,bump=(.2,.004,45),var=.06,vs=1)
PT=[mat('phen%d'%k,c,.75,bump=(.3,.003,60),var=.15,vs=2) for k,c in enumerate(((.42,.30,.14),(.36,.25,.11),(.47,.34,.17)))]
# 02/01/2027 mat tien chill: hien gach tau a 6,9-11,75 (+0,30), bac trai + bac truoc; san nuoc doi sang hong trai, khuat sau vach go
box(6.9,6.5,-.7,4.85,1.25,Zh+.7,CO,.01);box(6.9,6.5,Zh,4.85,1.25,.012,GT)
box(6.55,6.65,-.7,.35,1.0,.37,CO,.01);box(6.55,6.65,-.33,.35,1.0,.01,GT);box(8.4,6.15,-.7,3.2,.35,.37,CO,.01);box(8.4,6.15,-.33,3.2,.35,.01,GT)
# vo son vang dat ngoai vach truoc + vach trai nha phu
wall('x',7.95,7.738,0,6.05,.012,2.3,[(1.55,3.55,0,1.95),(3.85,5.85,.75,1.95)],VT)
wall('y',7.938,7.75,0,7.55,.012,2.83,[(2.7,4.7,1.0,1.95)],VT)
# hien kho: ghe + ke giay
def giay(x,y,z,m,r=0,s=1):
    for k in(0,1):
        o=khoi([(-.13,0),(.13,0),(.14,.03),(.05,.055),(-.03,.09),(-.12,.095)],.085*s,m,x+k*.105,y,z,.02)
box(7.05,7.33,Zh+.40,2.3,.40,.05,WO,.008)
for x in(7.08,8.15,9.25):box(x,7.36,Zh,.06,.34,.40,WOX)
box(7.1,7.38,Zh+.10,2.2,.32,.02,WO);box(7.25,7.37,Zh+.45,.95,.34,.03,mat('nem',(.50,.40,.26),.95,bump=(.5,.005,80)),.01)
SM=[DE,mat('gnau',(.17,.075,.035),.5),mat('gtrang',(.7,.69,.66),.5),mat('gxanh',(.07,.13,.2),.5)]
for k in range(7):giay(7.2+k*.3,7.50,Zh+.12,SM[k%4])
for x,m in((9.75,SM[3]),(10.05,DE)):giay(x,6.75,Zh+.014,m)
box(9.95,7.05,Zh+.012,1.1,.55,.015,mat('tham',(.22,.17,.11),.98,bump=(.6,.006,90)))
# mai hien noi dai che tu cho dau xe toi cua
ton(6.6,14.0,5.45,7.85,2.38,2.62,TO,'y');[box(6.75+k*1.44,5.55,2.30,.07,2.2,.09,WOX) for k in range(6)]
for x in(6.7,8.33,11.55,13.85):box(x,5.55,-.5,.07,.07,2.85,WO);box(x-.07,5.48,-.55,.21,.21,.22,CO,.01)
box(6.65,5.56,2.30,7.3,.07,.1,WOX)
for x in(7.6,10.4,12.9):cyl(x,6.6,2.34,.09,.05,emi('dencb',(1,.82,.58),5),28)
area((8.0,6.6,2.3),(8,6.6,0),.8,.6,16,(1,.88,.7));area((10.4,6.6,2.3),(10.4,6.6,0),.8,.6,14,(1,.88,.7))
for i in range(22):box(6.72,6.45+i*.0595,2.262,7.2,.056,.008,PT[i%3])      # phen tre chi tren phan hien (b 6,45-7,75)
DD=emi('denday',(1,.78,.45),2.5);tube((6.75,6.62,2.22),(13.85,6.62,2.22),.003,DE,5)
for k in range(22):
    x=7.0+k*.32;z=2.2-.07*math.sin((x-7.0)/1.6*math.pi)**2;tube((x,6.62,2.22),(x,6.62,z),.002,DE,4);cyl(x,6.62,z-.07,.028,.07,DD,12,.02)
for i in range(20):box(6.77,6.62,1.75+i*.022,.012,1.06,.016,PT[i%3])
cyl(0,0,0,.05,1.08,PT[0],16).matrix_world=Matrix.Translation((6.78,6.6,2.22))@Matrix.Rotation(-1.5708,4,'X')
for y in(6.75,7.55):tube((6.765,y,2.2),(6.765,y,1.74),.002,DE,4)
CD_=mat('chaudat',(.36,.15,.08),.85);cyl(7.25,6.85,Zh,.17,.34,CD_,32,.22);mon(7.25,6.85,Zh+.34,.55);cyl(11.6,7.2,Zh,.14,.30,CD_,32,.18);fern(11.6,7.2,Zh+.3,.5)
# 2 xe may duoi hien
for x,c in((12.25,(.35,.03,.03)),(13.2,(.05,.06,.075))):xemay(x,5.35,-.48,mat('sx%d'%(x*10),c,.25,.2))
# buc qua ong
v=[(5.9,5.0,-.495),(7.1,5.0,-.29),(7.1,6.15,-.29),(5.9,6.15,-.495)];obj('buc',v,[(0,1,2,3)],CO);v=[(7.1,5.0,-.29),(7.5,5.0,-.29),(7.5,6.15,-.29),(7.1,6.15,-.29)];obj('buc',v,[(0,1,2,3)],CO);v=[(7.5,5.0,-.29),(8.7,5.0,-.475),(8.7,6.15,-.475),(7.5,6.15,-.29)];obj('buc',v,[(0,1,2,3)],CO)
# ngay sau cua: ke treo thay tu chen cu
for o in BEPO:
    if o.type!='MESH' or not o.data.vertices:continue
    vv=[o.matrix_world@v_.co for v_ in o.data.vertices];cx_=sum(v_.x for v_ in vv)/len(vv);cy_=sum(v_.y for v_ in vv)/len(vv);cz_=max(v_.z for v_ in vv)
    if 8.06<cx_<9.24 and 7.86<cy_<8.34 and cz_<1.85 and max(v_.x for v_ in vv)-min(v_.x for v_ in vv)<1.3:o.location+=Vector((13.93-8.08-.0-.0,0,0)) if 0 else Vector((3.45,0,0)) if 0 else Vector((0,0,-50))
box(8.08,7.86,.55,1.30,.025,1.40,GOS[1],.004)
for i in range(9):box(8.09+i*.145,7.885,.56,.135,.008,1.38,GOS[i%4],.002)
box(8.08,7.89,.42,1.30,.34,.04,WDY,.008);[box(x,7.9,0,.04,.32,.42,WDZ) for x in(8.1,9.32)];box(8.12,7.91,.14,1.2,.28,.02,WDY)
for k in range(3):giay(8.28+k*.36,8.05,.16,mat('dep%d'%k,[(.25,.32,.33),(.45,.25,.18),(.12,.12,.13)][k],.7))
box(8.08,7.89,1.62,1.30,.27,.03,WDY,.006)
def non(x,y,z,c):
    o=cyl(0,0,0,.125,.16,mat('non%d'%(x*100),c,.18),36,.10);o.location=(x,y,z);q_=o.modifiers.new('b','BEVEL');q_.width=.055;q_.segments=5;q_.limit_method='ANGLE';box(x-.10,y+.06,z+.005,.2,.085,.02,DE,.008)
for k,c in enumerate(((.05,.13,.22),(.55,.54,.50),(.42,.05,.04),(.03,.03,.035))):non(8.25+k*.31,8.03,1.65,c)
box(8.98,7.895,1.32,.36,.02,.10,WDZ,.004)
for k in range(5):
    x=9.02+k*.07;tube((x,7.915,1.35),(x,7.945,1.34),.004,IN,6)
    if k in(0,1,3):tube((x,7.94,1.335),(x,7.94,1.26),.005,[IN,DO,XL][k%3],6);box(x-.013,7.936,1.21,.026,.008,.05,[DE,DO,DE][k%3],.003)
for x in(8.2,8.42,8.64):tube((x,7.90,1.45),(x,7.97,1.47),.007,DE,8)
box(8.32,7.93,1.02,.27,.12,.36,mat('tui',(.40,.31,.19),.95,bump=(.4,.004,70)),.03);tube((8.36,7.97,1.36),(8.42,7.97,1.46),.007,WO,6);tube((8.55,7.97,1.36),(8.42,7.97,1.46),.007,WO,6)
box(8.98,7.89,1.02,.38,.16,.02,WDY,.004);box(9.05,7.93,1.04,.08,.012,.15,DE,.004)
# san nuoc rua tay chan: hong trai nha phu, goc truoc nha xe, vach go cu che phia san
box(6.85,8.8,-.7,1.1,1.4,Zs+.7,CO,.01);box(6.85,8.8,Zs,1.1,1.4,.012,GN)
box(7.35,9.62,Zs,.55,.5,.3,VX,.01);box(7.35,9.62,Zs+.3,.55,.5,.012,GN);box(7.886,9.2,Zs,.014,.9,.9,TN);box(7.1,9.25,Zs+.013,.12,.12,.004,IN)
tube((7.89,9.45,Zs+.72),(7.78,9.45,Zs+.72),.012,IN);tube((7.78,9.45,Zs+.72),(7.78,9.45,Zs+.64),.012,IN);tube((7.89,9.3,Zs+.42),(7.82,9.3,Zs+.42),.012,IN)
for k in range(20):t=k/19*6.2832;tube((7.88,9.9+.08*math.sin(t),Zs+.95+.1*math.cos(t)),(7.88,9.9+.08*math.sin(t+.33),Zs+.95+.1*math.cos(t+.33)),.01,XL,6)
box(7.905,9.2,Zs+1.25,.02,.32,.42,mat('khan',(.45,.55,.52),.95,bump=(.4,.004,60)),.01);cyl(7.05,9.35,Zs,.14,.26,mat('ghenhua',(.05,.15,.35),.5),24,.12)
for i in range(7):box(6.85+i*.151,8.65,-.5,.14,.035,1.9,GOS[i%4],.003)
box(6.83,8.63,1.4,1.1,.08,.05,WOX,.005);box(6.83,8.63,-.5,.06,.08,1.95,WOX)
# nha xe go 4,0 x 6,7 sat nha phu (GD5): cot 12x12 tren de BT roi, xa go, ton cu, nen da mi; mai noi toi hien
box(3.0,7.75,-.56,4.95,7.7,.09,DMI)
for x,y in((4.0,8.7),(7.7,8.7),(4.0,15.05),(7.7,15.05)):box(x-.08,y-.08,-.52,.28,.28,.18,CO,.01);box(x,y,-.34,.12,.12,2.24 if x<5 else 2.46,WO)
for x,z in((4.0,1.9),(7.7,2.12)):box(x,8.6,z,.12,6.6,.1,WOX)
for y in(8.7,11.9,15.05):
    v=[(3.85,y,1.98),(7.9,y,2.2),(7.9,y+.07,2.2),(3.85,y+.07,1.98)];v+=[(a,b,c+.1) for a,b,c in v];obj('k',v,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(2,3,7,6),(0,4,7,3),(1,2,6,5)],WOX)
ton(3.75,7.93,7.75,15.35,2.08,2.31,TO);box(3.62,7.75,1.98,.12,7.6,.1,mat('mang',(.55,.56,.57),.4,.6),.01)
bpy.context.view_layer.update()
