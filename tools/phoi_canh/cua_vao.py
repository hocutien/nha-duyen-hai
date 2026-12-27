# goc ve nha: san nuoc (a 6,9-8,3; b 6,3-7,7; +0,27) -> hien kho (8,3-11,7; +0,30) -> cua D7. Trong canh nen nha = 0 (da nang 0,45) nen ha 0,45
bpy.context.view_layer.update();Zs,Zh=-.18,-.15;ZY=-.10
GN=mat('gachnham',(.23,.235,.23),.75,kind='tile',c2=(.20,.205,.20),scale=(2,2,2),bump=(.3,.002));VX=mat('vachsn',(.60,.585,.54),.85,bump=(.2,.004,45),var=.06,vs=1);TN=mat('opsn',(.16,.30,.31),.25,kind='tile',c2=(.13,.26,.28),scale=(4,4,4),var=.1,vs=3)
for o in list(COL.objects):      # don cay, da buoc nam trong goc nay
    w=o.matrix_world.translation
    if o.type=='MESH' and 6.6<w.x<11.75 and 4.9<w.y<7.68 and w.z<2.0 and o.data.materials and o.data.materials[0] and (o.data.materials[0].name in LAF|{'hoathien','hoathienx'} or (w.z<0 and o.data.materials[0] is CO)):bpy.data.objects.remove(o)
box(6.9,6.3,-.7,1.4,1.4,Zs+.7,GN);box(8.3,6.5,-.7,3.4,1.25,Zh+.7,CO,.01);box(8.3,6.5,Zh,3.4,1.25,.012,GN)
for x,y,w,d in((6.9,6.24,1.4,.06),(6.84,6.24,.06,1.46)):box(x,y,-.7,w,d,Zs+.71,CO,.01)
box(6.5,6.6,-.7,.34,1.0,.36,CO,.01);box(8.4,6.15,-.7,3.2,.35,.37,CO,.01)
# vach sau san nuoc, op gach, chau so che, voi thap, moc ao mua
box(6.9,7.68,-.7,1.06,.10,2.45,VX,.004);box(6.92,7.668,Zs,1.36,.012,1.25,TN)
box(6.95,7.14,Zs+.80,.98,.53,.035,IN,.006);box(7.0,7.2,Zs+.62,.46,.40,.17,IN,.02);box(7.03,7.23,Zs+.836,.40,.34,.003,SS);box(7.52,7.2,Zs+.837,.36,.4,.025,WDY,.006)
for x in(6.97,7.87):box(x,7.17,Zs,.035,.035,.80,IN);
box(6.97,7.2,Zs+.25,.93,.42,.02,IN);cyl(7.65,7.4,Zs+.27,.15,.2,mat('ro',(.10,.30,.32),.6),28,.19)
tube((7.23,7.66,Zs+1.12),(7.23,7.45,Zs+1.12),.012,IN);tube((7.23,7.45,Zs+1.12),(7.23,7.45,Zs+1.04),.012,IN)
tube((8.12,7.66,Zs+.52),(8.12,7.54,Zs+.52),.013,IN);tube((8.12,7.54,Zs+.52),(8.12,7.54,Zs+.45),.013,IN);tube((8.05,7.66,Zs+.95),(8.05,7.6,Zs+.95),.013,IN)
for k in range(26):t=k/25*3.1416*2;tube((8.05+.09*math.sin(t),7.62,Zs+.72+.13*math.cos(t)),(8.05+.09*math.sin(t+.26),7.62,Zs+.72+.13*math.cos(t+.26)),.011,XL,6)
box(6.93,6.32,Zs,.32,.72,.40,VX,.01);box(6.91,6.30,Zs+.40,.36,.76,.04,WDY,.008)      # be ngoi rua chan
box(7.72,6.62,Zs+.001,.12,.12,.004,IN)
AM=mat('aomua',(.10,.22,.42),.35);AM2=mat('aomua2',(.55,.42,.05),.35)
tube((6.95,7.64,1.68),(7.9,7.64,1.68),.012,IN)
for x,m in((7.62,AM),(7.80,AM2)):
    vs=[]
    for i in range(15):
        for j in range(9):vs.append((x-.10+.2*i/14*(.7+.5*j/8),7.60+.03*math.sin(i*1.3)*(.4+j/8),1.66-.72*j/8))
    obj('am',vs,[(i*9+j,i*9+j+1,i*9+j+10,i*9+j+9) for i in range(14) for j in range(8)],m,True)
# hien kho: ghe + ke giay
def giay(x,y,z,m,r=0,s=1):
    for k in(0,1):
        o=khoi([(-.13,0),(.13,0),(.14,.03),(.05,.055),(-.03,.09),(-.12,.095)],.085*s,m,x+k*.105,y,z,.02)
box(8.36,7.32,Zh+.40,1.08,.36,.04,WDY,.008)
for x in(8.38,9.39):box(x,7.34,Zh,.035,.32,.40,WDZ)
for z in(.10,.25):box(8.40,7.35,Zh+z,1.0,.30,.018,WDY)
SM=[DE,mat('gnau',(.17,.075,.035),.5),mat('gtrang',(.7,.69,.66),.5),mat('gxanh',(.07,.13,.2),.5)]
for z in(.12,.27):
    for k in range(4):giay(8.50+k*.245,7.50,Zh+z,SM[(k+int(z*10))%4])
for x,m in((9.75,SM[3]),(10.05,DE)):giay(x,6.75,Zh+.014,m)
box(9.95,7.05,Zh+.012,1.1,.55,.015,mat('tham',(.22,.17,.11),.98,bump=(.6,.006,90)))
# mai hien noi dai che tu cho dau xe toi cua
ton(6.6,14.0,5.45,7.85,2.38,2.62,TO,'y');[box(6.75+k*1.44,5.55,2.30,.07,2.2,.09,WOX) for k in range(6)]
for x in(6.7,8.33,11.55,13.85):box(x,5.55,-.5,.07,.07,2.85,WO);box(x-.07,5.48,-.55,.21,.21,.22,CO,.01)
box(6.65,5.56,2.30,7.3,.07,.1,WOX)
for x in(7.6,10.4,12.9):cyl(x,6.6,2.34,.09,.05,emi('dencb',(1,.82,.58),5),28)
area((8.0,6.6,2.3),(8,6.6,0),.8,.6,16,(1,.88,.7));area((10.4,6.6,2.3),(10.4,6.6,0),.8,.6,14,(1,.88,.7))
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
bpy.context.view_layer.update()
