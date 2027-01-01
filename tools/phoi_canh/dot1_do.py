# Do that cua chu nha cho anh dot 1 (kich thuoc uoc tu anh 19/11, 21/11, 01/01). Goi tu dot1.py, khong chay rieng.
#LAB
# chua co vach kinh, chua co tu mang dong rieng. Ban go cu 1,4x0,7 chan tien lam ban an (anh 0d24ed12), tu kinh 2 canh khung trang (anh ec4ac366)
GC=mat('bangocu',(.20,.10,.05),.5,bump=(.1,.001),kind='wood',scale=(1,8,8))
box(16.2,6.35,.71,1.4,.7,.04,GC,.006);box(16.25,6.4,.6,1.3,.6,.05,GC)
for x in(16.24,17.5):
    for y in(6.39,6.99):box(x,y,0,.06,.06,.71,GC,.004)
for x in(16.24,17.5):box(x,6.45,.12,.06,.5,.04,GC)
box(16.3,6.66,.12,1.2,.04,.04,GC)
DN=mat('ghenhua',(.12,.32,.42),.5)
for x,y in((16.55,7.35),(17.3,7.35),(16.9,6.05)):cyl(x,y,0,.15,.45,DN,24,.12)
TK=mat('khungtrang',(.86,.86,.84),.35)
box(18.05,5.92,.08,.4,.9,.88,TK,.006)
for y in(5.95,6.38):box(18.04,y,.14,.01,.42,.76,GL,.002)
for y in(6.3,6.43):box(18.03,y,.55,.02,.02,.14,IN)
for z in(.35,.62):box(18.07,5.95,z,.36,.84,.015,GL)
for y,c_ in((6.1,(.75,.2,.15)),(6.25,(.9,.9,.88)),(6.55,(.3,.5,.7))):
    for k in range(3):cyl(18.24,y,.37+k*.04,.08,.03,mat('chen%d'%int(c_[0]*10),c_,.3),24)
for x,y in((18.09,5.96),(18.41,5.96),(18.09,6.78),(18.41,6.78)):cyl(x,y,0,.025,.08,SS,12)
# ke go thap 3 tang canh ban: UPS Prolink duoi san, NAS DS220j, MikroTik hEX, modem, BE6500 so 1 tren cung
for z in(.02,.42,.82):box(15.98,9.42,z,.46,.5,.025,GOS[1],.004)
for x in(15.98,16.41):
    for y in(9.42,9.89):box(x,y,0,.03,.03,.86,GOS[1])
box(16.02,9.5,.045,.16,.36,.24,mat('upsden',(.04,.04,.045),.4),.01);box(16.22,9.5,.445,.11,.23,.17,mat('nasden',(.03,.03,.035),.35),.008)
box(16.05,9.5,.445,.11,.12,.03,CE,.004);box(16.05,9.66,.445,.12,.16,.035,CE,.004);box(16.1,9.55,.845,.2,.12,.26,CE,.03)
#GIAT
# WC 1 dot 1: san +0,50, chieu nghi + 2 bac 170 ngoai cua; khu giat nen 0
XM=mat('langxm',(.56,.55,.52),.8,bump=(.3,.004,30),var=.15,vs=1.2)
for o in list(COL.objects)[n_g0:n_may]:
    if o.type=='MESH' and o.location.x<9.9 and o.location.z<2.4 and not(o.location.x==0 and o.dimensions.x>3):o.location.z+=.45
box(8.05,15.4,0,1.9,3.0,.45,XM)
box(10.05,16.7,0,.9,.9,.5,XM,.01);box(10.95,16.7,0,.3,.9,.34,XM,.01);box(11.25,16.7,0,.3,.9,.17,XM,.01)
tube((10.1,16.62,.6),(11.5,16.62,1.0),.018,IN);[tube((x,16.62,0),(x,16.62,z),.015,IN) for x,z in((10.1,.6),(11.5,1.0))]
# mai theo ban ve KT (zroof_annex): 3,0 o a7,75 -> 3,6 o a14, doc ~10% ve hong trai. Bo mai thap 2,6-3,0 cua sau.py
zn=lambda a:3.0+(a-7.75)/6.25*.6
def _bb(o):
    vs=[o.matrix_world@v.co for v in o.data.vertices] if o.type=='MESH' and o.data.vertices else [];return vs and (min(v.x for v in vs),max(v.x for v in vs),min(v.y for v in vs),max(v.y for v in vs),min(v.z for v in vs),max(v.z for v in vs))
for o in list(COL.objects):
    if o.name.split('.')[0] in('ton','hoi','k'):
        b_=_bb(o)
        if b_ and b_[0]>7.4 and b_[1]<14.05 and b_[2]>14.9 and b_[3]<19.05 and b_[4]>2.3:bpy.data.objects.remove(o)
ton(7.6,14.0,15.0,18.8,zn(7.6)+.02,zn(14.0)+.02,TO)
TUI=mat('tuikhi',(.80,.81,.82),.28,.85,bump=(.35,.004,9))
v=[(10.05,15.3,zn(10.05)-.015),(14.0,15.3,zn(14.0)-.015),(14.0,18.45,zn(14.0)-.015),(10.05,18.45,zn(10.05)-.015)];obj('tuikhi',v,[(0,1,2,3)],TUI)
for a in(8.0,8.95,9.9,10.85,11.8,12.75,13.7):box(a,15.0,zn(a+.02)-.1,.04,3.8,.08,SS)   # xa go thep hop 40x80 doc theo b
v=[(8.0,18.40,2.4),(14.0,18.40,2.4),(14.0,18.40,zn(14.0)+.03),(8.0,18.40,zn(8.0)+.03)];obj('hoi2',v,[(0,1,2,3)],TT)
box(9.95,15.3,2.55,.1,3.15,zn(10.05)-2.5,TT);box(9.95,15.26,0,.1,.16,zn(10.05)+.03,TT);box(13.97,15.3,3.15,.03,3.15,.5,TO)   # bit tren vach WC, up ton cho mai ap nha chinh
# vach truoc: ton cu tren khung thep hop, kin toi mai; o chop 0,6x0,4 tren chau (a 11,0-11,6; +2,2), lo quat hut tren bep gas
for a0,a1,segs in((10.05,11.0,((0,3.3),)),(11.0,11.6,((0,2.2),(2.6,3.35))),(11.6,13.05,((0,3.5),)),(13.05,13.33,((0,2.0),(2.28,3.55))),(13.33,14.0,((0,3.6),))):
    for z0,z1 in segs:
        box(a0,15.27,z0,a1-a0,.02,z1-z0,TO)
        n_=int((a1-a0)/.19)
        for i in range(n_+1):box(a0+i*(a1-a0)/max(n_,1)-.012,15.29,z0,.024,.018,z1-z0,TO)
for a in(10.05,10.95,11.6,12.5,13.95):box(a,15.31,0,.05,.05,zn(a)-.1,SS)
for z in(.9,2.2,2.6):box(10.05,15.31,z,3.95,.05,.04,SS)
for k in range(6):o=box(11.02,15.29,2.22+k*.065,.56,.06,.012,mat('nhomchop',(.78,.79,.8),.35,.6));o.rotation_euler[0]=.6
for k in range(6):box(11.05+k*.1,15.33,2.2,.012,.012,.4,SS)
box(13.03,15.3,1.98,.32,.05,.32,CE,.01);o=cyl(0,0,0,.12,.04,mat('quathut',(.2,.2,.21),.5),24);o.matrix_world=Matrix.Translation((13.19,15.33,2.14))@Matrix.Rotation(math.pi/2,4,'X')
# tu lanh xam 2 canh co san (anh 1000083784), ~0,55x0,62x1,45
TL=mat('tulanhxam',(.40,.41,.42),.3,.8)
box(10.3,15.42,.02,.55,.62,1.45,TL,.02);box(10.3,16.045,.96,.55,.004,.006,mat('khe',(.05,.05,.05),.5))
for z,h in((.55,.3),(1.1,.22)):box(10.78,16.05,z,.025,.03,h,SS,.006)
# bep tam: khung sat do chau 0,6 | tu go thap 2 canh 1,25 (anh 84286d2a) | ban van phong ngan keo 1,05, thap hon 8cm cho bep gas
for x in(11.02,11.55):
    for y in(15.45,15.96):box(x,y,0,.03,.03,.84,SS)
box(11.02,15.45,.2,.56,.54,.02,SS);box(11.0,15.42,.84,.6,.6,.025,IN,.003)
box(11.08,15.53,.72,.44,.36,.14,mat('longchau',(.62,.63,.64),.25,1));box(11.09,15.54,.858,.42,.34,.004,mat('daychau',(.3,.31,.32),.2,1))
tube((11.3,15.47,.865),(11.3,15.47,1.15),.012,IN);tube((11.3,15.47,1.15),(11.3,15.62,1.1),.01,IN)
box(11.1,15.6,.05,.3,.3,.2,mat('baymo',(.2,.2,.22),.5))
TG=mat('tugodo',(.30,.075,.045),.35,bump=(.12,.001),kind='wood',scale=(1,8,8))
box(11.62,15.44,.04,1.22,.5,.78,TG,.008)
for x in(11.64,12.82):
    for y in(15.46,15.9):box(x,y,0,.02,.04,.04,mat('channhua',(.1,.1,.1),.6))
for x,w in((11.66,.5),(12.34,.47)):box(x,15.94,.1,w,.012,.66,TG,.006)
box(12.18,15.94,.12,.14,.014,.62,TG,.006);[box(x,15.955,.5,.02,.01,.05,IN) for x in(12.12,12.38)]
box(11.6,15.42,.82,1.27,.6,.018,mat('vanep',(.62,.5,.35),.7));box(11.6,15.42,.838,1.27,.6,.006,IN,.002)
BV=mat('banvp',(.36,.19,.10),.45,bump=(.1,.001),kind='wood',scale=(1,8,8))
box(12.88,15.42,.7,1.05,.6,.03,BV,.006);box(12.9,15.45,0,.04,.55,.7,BV);box(13.5,15.44,0,.4,.56,.7,BV,.006)
for k in range(3):box(13.52,16.0,.06+k*.21,.36,.012,.19,BV,.004);box(13.66,16.013,.13+k*.21,.08,.01,.015,IN)
box(12.88,15.42,.73,1.05,.6,.012,mat('cemboard',(.6,.6,.58),.8));box(12.88,15.42,.742,1.05,.6,.006,IN,.002)
GA=mat('matbepgas',(.02,.02,.025),.08)
box(12.93,15.5,.748,.62,.38,.08,GA,.01)
for x in(13.08,13.4):
    cyl(x,15.69,.828,.07,.012,SS,24);cyl(x,15.69,.84,.045,.01,mat('dongbep',(.3,.2,.1),.4,.8),24)
[cyl(x,15.89,.79,.018,.03,IN,12) for x in(13.08,13.4)]
cyl(13.08,15.69,.84,.12,.11,IN,32)
cyl(13.74,15.62,.748,.13,.22,CE,32);cyl(13.74,15.62,.968,.1,.03,mat('napnoi',(.6,.6,.62),.3,.8),32)
cyl(13.78,15.9,.748,.075,.2,IN,24);tube((13.71,15.9,.88),(13.64,15.9,.96),.01,SS)
tube((13.86,15.55,.9),(13.99,15.5,1.2),.006,DE);tube((13.85,15.95,.85),(13.99,15.8,1.2),.006,DE)   # day cam O12
# binh gas 12kg dung trong gam ban van phong, ngay duoi bep, mat truoc ho; day dan 1,5m; bao ro gas thap
BG=mat('binhgas',(.12,.28,.50),.35,.3);cyl(13.22,15.72,0,.155,.5,BG,32);cyl(13.22,15.72,.5,.1,.07,BG,24);cyl(13.22,15.72,.57,.035,.05,SS,16)
tube((13.22,15.72,.62),(13.3,15.6,.66),.009,DE);tube((13.3,15.6,.66),(13.2,15.52,.745),.009,DE)
box(13.96,15.75,.26,.04,.09,.12,CE,.01)
box(11.9,15.55,.844,.38,.26,.015,mat('thot',(.55,.38,.2),.6))
# ke treo inox 2 tang tren cho so che
for z in(1.45,1.8):box(11.65,15.34,z,1.0,.3,.015,IN)
for x in(11.66,12.63):box(x,15.34,1.4,.015,.015,.45,IN)
for k in range(6):cyl(11.75+k*.15,15.48,1.465,.04,.13,[GL,CE,mat('lo%d'%k,(.6,.3,.1),.4)][k%3],16)
for k in range(5):cyl(11.78+k*.18,15.48,1.815,.07,.05,CE,24)
cyl(13.88,15.6,.0,.0001,.0001,CE)
