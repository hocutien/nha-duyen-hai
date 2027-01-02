import sys
VIEW=sys.argv[1]   # vuon | xuong | lab | dem
src=open('/home/claude/r3d/sau.py').read()
a=src.index('# day phoi');s=src[:a]
i=s.index('def gz(');j=s.index('vs=[];fs=[];nx,ny')
s=s[:i]+'''
def _st(t):t=min(max(t,0),1);return t*t*(3-2*t)
def gz(x,y):
    r=0;f=max(_st((y-25.7)/2.4),_st((x-23.0)/2.2))   # 02/01/2027 bo de/ke sau vuon: mep vuon giu cao do, bo dat tu nhien xuong ao
    return Y+.57*r-2.4*f+noise.noise((x*.35,y*.35,0))*.03
'''+s[j:]
s=s.replace('nx,ny=110,120','nx,ny=190,200')
i=s.index('# bai da mi');j=s.index('# ---- nha chinh that');s=s[:i]+s[j:]
exec(s)
dem=VIEW=='dem'
random.seed(3)
# ===== nha xuong 5,4 x 3,6: a 6,0-11,4; b 20,2-23,8; san +0,45
S=.45;zt=lambda y:3.42-(y-20.2)*.13
GOS=[mat('van%d'%i,c,.62,bump=(.25,.002),kind='wood',scale=(11,11,.9),var=.15,vs=2) for i,c in enumerate([(.30,.17,.085),(.26,.145,.07),(.34,.20,.105),(.235,.135,.075)])]
GX=mat('gkhung',(.15,.085,.045),.55,bump=(.2,.002),kind='wood',scale=(9,9,1.2))
box(5.9,20.1,Y-.25,5.6,3.8,S-Y+.25-.02,CO,.012);box(6.0,20.2,S-.02,5.4,3.6,.02,FL)
def ghep(ax,p,s0,s1,ops,top,sg):
    s=s0
    while s<s1-1e-3:
        w=min(.148,s1-s);segs=[(S-.06,None)]
        c=s+w/2;cut=[o for o in ops if o[0]<c<o[1]]
        z=S-.06;tp=top(c) if ax=='y' else top(p);parts=[]
        for o in sorted(cut,key=lambda o:o[2]):parts.append((z,o[2]));z=o[3]
        parts.append((z,tp))
        for z0,z1 in parts:
            if z1-z0<.02:continue
            m=random.choice(GOS);d=random.uniform(0,.004)
            if ax=='x':box(s+.003,p-.012+d*sg,z0,w-.006,.024,z1-z0,m,.002)
            else:box(p-.012+d*sg,s+.003,z0,.024,w-.006,z1-z0,m,.002)
        s+=w
OF=[(6.25,7.85,S,2.68),(8.3,9.3,2.2,2.75),(9.75,11.1,2.2,2.75)]
OR=[(20.5,21.36,S,2.55),(21.8,23.4,1.35,2.45)]
OB=[(6.4,9.1,1.62,2.42),(9.85,11.1,1.42,2.42)]
OL=[(21.2,23.0,2.1,2.6)]
ghep('x',20.2,6.0,11.4,OF,zt,-1);ghep('x',23.8,6.0,11.4,OB,zt,1);ghep('y',6.0,20.2,23.8,OL,zt,-1);ghep('y',11.4,20.2,23.8,OR,zt,1)
def kg(ax,p,o,t=.055,kinh=True,ch=0):
    a,b,z0,z1=o
    B=(lambda u,v,za,zb,d=.05,m=GX:box(u,p-d,za,v-u,2*d,zb-za,m,.003)) if ax=='x' else (lambda u,v,za,zb,d=.05,m=GX:box(p-d,u,za,2*d,v-u,zb-za,m,.003))
    B(a-t,a,z0-t,z1+t);B(b,b+t,z0-t,z1+t);B(a,b,z1,z1+t)
    if z0>S:B(a,b,z0-t,z0)
    if kinh:
        B(a,b,z0,z1,.003,GL)
        for k in range(1,ch):B(a+(b-a)*k/ch-.018,a+(b-a)*k/ch+.018,z0,z1,.025)
kg('x',20.2,OF[0],kinh=False);kg('x',20.2,OF[1],ch=2);kg('x',20.2,OF[2],ch=3);kg('x',23.8,OB[0],ch=4);kg('x',23.8,OB[1],ch=2);kg('y',11.4,OR[0],kinh=False);kg('y',11.4,OR[1],ch=3);kg('y',6.0,OL[0],kinh=False)
for k in range(5):b=box(5.99,21.2,2.13+k*.1,.02,1.8,.085,GX);b.rotation_euler[1]=.6
for x in(6.0,9.5,11.4):
    for y in(20.2,23.8):box(x-.06,y-.06,S-.1,.12,.12,zt(y)-S+.1,GX,.004)
# mai
ton(5.6,11.85,19.15,24.25,zt(19.15)+.17,zt(24.25)+.17,TO,'y')
for x in(5.7,7.0,8.3,9.6,10.9,11.7):
    v=[(x,19.2,zt(19.2)),(x,24.2,zt(24.2)),(x,24.2,zt(24.2)+.13),(x,19.2,zt(19.2)+.13)];v+=[(p+.06,q_,r) for p,q_,r in v];obj('kk',v,[(0,1,2,3),(7,6,5,4),(3,2,6,7),(0,4,5,1),(1,5,6,2),(0,3,7,4)],GX)
box(5.58,19.12,zt(19.15)+.02,6.29,.03,.17,GX);tube((5.6,24.29,zt(24.25)+.1),(11.85,24.29,zt(24.25)+.07),.045,SS)
for x,y0,y1 in((6.0,20.14,19.35),(9.5,20.14,19.35),(11.4,20.14,19.35)):tube((x,y0,2.45),(x,y1,zt(y1)),.035,GX,8)
# canh cua doi mo ra + cua lab
def canh(hx,hy,w,h,ang,kinh=False):
    g=[]
    n=round(w/.135)
    for i in range(n):
        if kinh:break
        g.append(((i+.5)*w/n,0,h/2,w/n-.004,.03,h,random.choice(GOS)))
    for z in(.12,h/2,h-.12):g.append((w/2,.028 if not kinh else 0,z,w,.028,.11,GX))
    if kinh:
        for x in(.05,w-.05):g.append((x,0,h/2,.1,.04,h,GX))
        g+=[(w/2,0,h/2,w,.006,h,GL),(w/2,0,.4,w,.03,.8,GOS[0])]
    g.append((w-.08,-.03,1.05,.025,.03,.2,SS));mt=Matrix.Translation((hx,hy,S+.02))@Matrix.Rotation(ang,4,'Z')
    for x,y,z,a_,b_,c_,m in g:o=box(-a_/2,-b_/2,-c_/2,a_,b_,c_,m,.003);o.matrix_world=mt@Matrix.Translation((x,y,z))
canh(6.25,20.16,.8,2.2,-math.radians(100));canh(7.85,20.16,.8,2.2,math.pi+math.radians(100))
canh(11.44,20.5,.84,2.08,math.radians(8 if VIEW!='lab' else 40),True)
# doc dat xe
v=[(6.2,20.1,S-.02),(7.9,20.1,S-.02),(7.9,17.2,Y+.02),(6.2,17.2,Y+.02),(6.2,20.1,Y-.2),(7.9,20.1,Y-.2),(7.9,17.2,Y-.2),(6.2,17.2,Y-.2)];obj('doc',v,[(3,2,1,0),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],CO)
for i in range(18):t=(i+.5)/18;box(6.25,17.2+2.9*t,Y+.02+(S-.04-Y)*t+.002,1.6,.03,.008,CO)
# bac vao lab
box(11.45,20.45,Y-.1,.75,.95,.32,CO,.01);box(11.45,20.45,Y+.1,.4,.95,.28,CO,.01)
# ---- vach + do trong
PV=mat('vachlab',(.78,.78,.75),.6);box(9.47,20.22,S,.06,3.56,2.6,PV);DE=mat('den',(.02,.02,.022),.4);DO=mat('dodo',(.42,.03,.02),.35);CAM=mat('cam',(.75,.22,.03),.45);XL=mat('xanhla',(.03,.22,.09),.45);VA=mat('vang2',(.7,.42,.04),.45)
def emi(n,c,e):return mat(n,c,emit=e)
# ban moc dai sat vach sau
box(6.12,23.08,S+.84,3.25,.66,.06,GOS[2],.006)
for x in(6.15,7.7,9.25):
    for y in(23.12,23.64):box(x,y,S,.09,.09,.84,GOS[1])
box(6.15,23.15,S+.22,3.15,.55,.03,GOS[0])
for i in range(7):box(6.25+i*.44,23.2,S+.25,.34,.4,random.uniform(.18,.3),[CAM,SS,XL,GOS[2],DO,BN,VA][i],.01)
box(6.7,23.25,S+.9,.16,.2,.18,BN,.015);cyl(8.6,23.4,S+.9,.12,.03,SS);cyl(8.6,23.5,S+.9,.03,.75,IN);box(8.49,23.28,S+1.42,.22,.32,.24,XL,.03);cyl(8.6,23.34,S+1.24,.014,.18,IN)
for i in range(4):box(7.2+i*.02,23.2+i*.1,S+.9+i*.0,.75,.09,.035,GOS[i%4])
# bang treo do nghe (vach ngan)
box(9.44,21.2,S+1.0,.02,1.75,1.15,GOS[2])
for i in range(13):
    y=21.3+(i%7)*.24;z=S+1.95-(i//7)*.55;tube((9.42,y,z),(9.42,y,z-random.uniform(.18,.34)),.011,IN,8);box(9.405,y-.02,z-.42,.03,.04,.14,[DO,CAM,DE][i%3],.006)
# cua ban co banh xe
box(8.0,21.45,S+.80,1.0,.75,.05,IN,.006);box(8.12,21.55,S+.12,.76,.55,.68,mat('mayxanh',(.04,.13,.16),.45,.2),.015);cyl(0,0,0,.125,.004,IN,48).matrix_world=Matrix.Translation((8.5,21.85,S+.86))@Matrix.Rotation(math.pi/2,4,'Y');box(8.02,21.62,S+.85,.96,.025,.06,IN)
for x in(8.18,8.8):
    for y in(21.6,22.02):tube((x-.015,y,S+.05),(x+.015,y,S+.05),.05,DE,16)
# nen khi
tube((8.55,20.55,S+.3),(9.15,20.55,S+.3),.16,DO,24);box(8.68,20.45,S+.46,.3,.2,.2,DE,.03);tube((8.6,20.72,S+.09),(8.63,20.72,S+.09),.08,DE,16);tube((9.05,20.72,S+.09),(9.08,20.72,S+.09),.08,DE,16)
# khay nhot + go'
box(6.35,20.75,S,1.15,2.1,.012,mat('khay',(.10,.10,.105),.35,.5));
# xe may: ve chung, khong hang nao
def torus(c,R,r,m,ax='x',n=40,k=12):
    vs=[];fs=[]
    for i in range(n):
        for j in range(k):
            A=i/n*6.2832;B=j/k*6.2832;q=R+r*math.cos(B);vs.append((c[0]+r*math.sin(B),c[1]+q*math.cos(A),c[2]+q*math.sin(A)))
    for i in range(n):
        for j in range(k):fs.append((i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+(j+1)%k,i*k+(j+1)%k))
    return obj('to',vs,fs,m,True)
def khoi(prof,w,m,cx,cy,cz,bev=.03):
    n=len(prof);v=[(cx-w/2,cy+a_,cz+b_) for a_,b_ in prof]+[(cx+w/2,cy+a_,cz+b_) for a_,b_ in prof];o=obj('kh',v,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)],m);q_=o.modifiers.new('b','BEVEL');q_.width=bev;q_.segments=4;q_.limit_method='ANGLE';o.data.shade_smooth();return o
def xemay(cx,cy,cz,mau):
    T=mat('lop',(.018,.018,.018),.85)
    for y in(0,1.32):
        torus((cx,cy+y,cz+.30),.245,.055,T);torus((cx,cy+y,cz+.30),.20,.014,DE)
        for k in range(5):
            A=k*1.2566+.3;tube((cx,cy+y,cz+.3),(cx,cy+y+.2*math.cos(A),cz+.3+.2*math.sin(A)),.013,DE,8)
        tube((cx-.07,cy+y,cz+.3),(cx+.07,cy+y,cz+.3),.035,SS,14);tube((cx+.06,cy+y,cz+.3),(cx+.066,cy+y,cz+.3),.12,IN,28)
    H=lambda y,z,x=0:(cx+x,cy+y,cz+z)
    for x in(-.09,.09):tube(H(1.32,.3,x),H(1.02,1.0,x),.021,IN,12);tube(H(0,.3,x),H(.42,.36,x),.019,DE,10)
    for p_,q_ in[((1.03,.92),(.42,.36)),((1.03,.92),(.1,.8)),((.42,.36),(.1,.8)),((1.03,.84),(.66,.25))]:tube(H(*p_),H(*q_),.02,DE,10)
    khoi([(.44,.24),(.80,.22),(.92,.42),(.84,.58),(.5,.6),(.42,.42)],.24,SS,cx,cy,cz,.03)
    for k in range(5):box(cx-.13,cy+.66+k*.035,cz+.42+k*.02,.26,.012,.16,IN)
    khoi([(.52,.72),(.98,.74),(1.02,.92),(.88,1.02),(.62,.97),(.5,.84)],.27,mau,cx,cy,cz,.07)
    khoi([(-.22,.86),(.02,.78),(.5,.72),(.56,.80),(.36,.85),(.02,.92),(-.2,.95)],.21,DE,cx,cy,cz,.04)
    khoi([(-.28,.80),(.05,.68),(.42,.62),(.5,.72),(.02,.80),(-.26,.88)],.18,mau,cx,cy,cz,.04)
    khoi([(1.06,.58),(1.34,.64),(1.62,.52),(1.6,.56),(1.34,.69),(1.04,.63)],.11,mau,cx,cy,cz,.01)
    khoi([(1.06,.84),(1.17,.82),(1.22,.92),(1.15,1.04),(1.04,1.02)],.2,DE,cx,cy,cz,.04);o=cyl(0,0,0,.075,.01,CE,28);o.matrix_world=Matrix.Translation(H(1.215,.92))@Matrix.Rotation(math.pi/2,4,'X')
    tube(H(1.0,1.03,-.35),H(1.0,1.03,.35),.013,DE,10)
    for x in(-.33,.33):tube(H(1.0,1.03,x-.06),H(1.0,1.03,x+.06),.02,DE,12);tube(H(1.0,1.04,x*.8),H(1.0,1.2,x*.95),.006,DE,6);o=cyl(0,0,0,.05,.012,DE,20);o.matrix_world=Matrix.Translation(H(.99,1.22,x))@Matrix.Rotation(math.pi/2,4,'X');o.scale=(1.4,1,1)
    tube(H(.75,.24,.13),H(.35,.24,.15),.022,IN,12);tube(H(.36,.26,.15),H(-.12,.42,.16),.05,SS,18,.042)
    box(cx-.045,cy-.3,cz+.75,.09,.03,.05,DO,.008)
    tube(H(.5,.25,-.1),H(.42,0,-.28),.011,DE,8)
xemay(6.92,21.15,S+.012,mat('sonxe',(.035,.05,.11),.22,.3))
# lab
box(9.6,23.1,S+.72,1.7,.66,.035,GOS[2],.005)
for x in(9.63,11.22):box(x,23.15,S,.05,.55,.72,SS)
MH=emi('manh',(.05,.16,.30),2.2);MH2=emi('manh2',(.10,.13,.12),1.6)
for x,m in((9.72,MH),(10.42,MH2)):
    box(x,23.62,S+.92,.62,.03,.36,DE,.006);box(x+.012,23.614,S+.935,.596,.004,.33,m);box(x+.27,23.6,S+.755,.08,.1,.18,DE);box(x+.18,23.52,S+.755,.26,.2,.012,DE)
    for k in range(9):box(x+.05,23.611,S+1.22-k*.03,random.uniform(.12,.42),.003,.008,emi('chu%d'%(k%3),[(.3,.9,.5),(.9,.7,.2),(.6,.75,.9)][k%3],2.5))
box(10.0,23.2,S+.757,.44,.14,.02,DE,.006);box(10.52,23.2,S+.757,.065,.11,.03,DE,.012)
box(11.05,23.2,S+.757,.21,.45,.42,DE,.01);box(11.045,23.24,S+.8,.004,.36,.33,emi('ledpc',(.1,.5,.9),3))
# tu rack + ke
box(9.62,20.32,S,.6,.6,1.45,DE,.01)
for k in range(8):
    box(9.66,20.925,S+.12+k*.16,.52,.006,.12,[SS,IN][k%2]);
    for t in range(7):box(9.70+t*.05,20.932,S+.16+k*.16,.012,.004,.012,emi('led%d'%(t%2),[(.1,.9,.2),(1,.55,.05)][t%2],6))
for z in(.5,.95,1.4,1.85):box(9.56,21.5,S+z,.32,1.3,.025,GOS[1])
for z in(.525,.975,1.425):
    y=21.55
    while y<22.6:w=random.uniform(.12,.3);box(9.6,y,S+z,.24,w,random.uniform(.12,.3),random.choice([DE,CE,BN,CAM,SS,GOS[3]]),.006);y+=w+.03
box(10.2,20.24,S+2.02,.85,.2,.28,CE,.03)
# ghe xoay
cyl(10.35,22.5,S+.06,.025,.36,IN);khoi([(-.24,.42),(.22,.42),(.24,.49),(-.24,.5)],.48,DE,10.35,22.5,S,.03);khoi([(-.27,.6),(-.21,.6),(-.27,1.12),(-.33,1.12)],.44,DE,10.35,22.5,S,.03)
for k in range(5):A=k*1.2566;tube((10.35,22.5,S+.07),(10.35+.27*math.cos(A),22.5+.27*math.sin(A),S+.05),.016,DE,8)
# lot vach lab kin bui
for o in[1]:
    wall('x',9.53,23.755,S,1.84,.03,2.4,[(.32,1.57,.97,1.97)],PV);wall('x',9.53,20.215,S,1.84,.03,2.4,[(.22,1.57,1.75,2.3)],PV)
    wall('y',11.355,20.245,S,3.51,.03,2.4,[(.255,1.115,0,2.1),(1.555,3.155,.9,2.0)],PV)
# tran lab
box(9.5,20.2,S+2.38,1.9,3.6,.03,CE)
WL=(1,.74,.45)
def den(p,e,r=.045,c=WL):
    o=cyl(p[0],p[1],p[2],r,.05,emi('bongden',(1,.72,.40),14),16);l=bpy.data.lights.new('p','POINT');l.energy=e;l.color=c;l.shadow_soft_size=.06;q_=bpy.data.objects.new('p',l);q_.location=(p[0],p[1],p[2]-.08);COL.objects.link(q_)
kE=1 if dem else .55
box(7.2,21.6,S+2.45,1.2,.09,.04,emi('tuyp',(1,.93,.82),10));area((7.8,21.9,S+2.4),(7.8,21.9,0),2.2,1.4,(70 if dem else 90)*1,(1,.9,.76))
box(10.0,21.9,S+2.35,.9,.09,.025,emi('tuyp',(1,.93,.82),10));area((10.45,21.9,S+2.33),(10.45,22,0),1.2,1.2,45,(1,.93,.84))
den((7.05,19.95,2.85),18*kE);den((11.62,21.9,2.75),14*kE)
# binh chua chay
cyl(8.1,20.08,1.0,.07,.36,DO,24);cyl(8.1,20.08,1.36,.025,.07,DE);box(8.0,19.98,.45,.0001+.02,.02,.02,DE)
# go xep ngoai hien
for k in range(3):
    for t in range(5):
        if random.random()<.88:box(8.55+random.uniform(0,.12),19.66+t*.09,S-.1+k*.08+.12,2.3+random.uniform(-.4,.2),.08,.05,random.choice(GOS))
for x in(8.8,10.5):box(x,19.62,Y-.02,.12,.5,.5,CO)
# ===== vuon
SO=mat('soi',(.42,.39,.33),.9,bump=(.8,.012),kind='pebble',vs=26,c2=(.24,.22,.19))
def tam(pts,z,m):obj('tam',[(x,y,z) for x,y in pts],[tuple(range(len(pts)))],m)
# san go duoi gian
for i in range(17):box(12.15,21.05+i*.152,Y+.1,3.1,.142,.03,random.choice(GOS),.003)
for y in(21.1,22.3,23.5):box(12.15,y,Y-.05,3.1,.08,.15,GX)
for x in(12.25,15.05):
    for y in(21.2,23.45):box(x,y,Y,.11,.11,2.55,GX,.005)
for y in(21.19,23.44):box(11.95,y,Y+2.5,3.5,.07,.15,GX,.004)
for i in range(12):box(12.05+i*.285,20.95,Y+2.65,.05,2.9,.09,GOS[1],.003)
# day leo
LL=leafcluster(60,.2,.10,.085,LF2,.5);HG=mat('hoagiay',(.55,.04,.20),.6);LH=leafcluster(40,.17,.06,.06,HG,.6)
for i in range(300):
    x=random.uniform(12.0,15.4);y=random.uniform(20.95,23.85);inst(LL,(x,y,Y+2.78+random.uniform(-.06,.1)),(random.random(),random.random(),random.uniform(0,6)),random.uniform(.7,1.3)) if noise.noise((x*.9,y*.9,3))>-.12 else None
for i in range(70):
    inst(random.choice([LL,LL,LH]),(15.12+random.gauss(0,.07),23.5+random.gauss(0,.07),random.uniform(0,2.7)),(random.random(),random.random(),random.uniform(0,6)),random.uniform(.5,.9))
for i in range(60):inst(LH,(random.uniform(13.6,15.5),random.choice([20.95,23.85])+random.gauss(0,.1),Y+2.72+random.uniform(-.25,.12)),(random.random(),0,random.uniform(0,6)),random.uniform(.6,1.1))
# ban + 2 bang
box(12.95,21.95,Y+.85,1.5,.78,.05,GOS[0],.006)
for x in(13.05,14.25):
    for y in(22.02,22.58):box(x,y,Y+.13,.08,.08,.72,GX)
for y in(21.42,23.02):
    box(12.95,y,Y+.54,1.5,.32,.045,GOS[2],.005)
    for x in(13.05,14.27):box(x,y+.03,Y+.13,.06,.26,.41,GX)
cyl(13.7,22.34,Y+.9,.085,.12,mat('am',(.10,.16,.13),.3),32,.06);
for x,y in((13.4,22.2),(14.0,22.45),(13.95,22.12)):cyl(x,y,Y+.9,.03,.055,CE,20,.036)
# day den
for y in(21.0,22.35,23.8):
    P=[(12.0+i*.35,y,Y+2.42-.12*math.sin(i/10*3.1416*2)**2) for i in range(11)]
    for u,w_ in zip(P,P[1:]):tube(u,w_,.004,DE,5)
    for p in P[1:-1:2]:den((p[0],p[1],p[2]-.07),3.2*kE,.028)
# bon rau
for k,x in enumerate((17.6,19.0,20.4)):
    for z in(0,.14,.28):
        for yy in(21.3,23.47):box(x,yy,Y+z,1.0,.03,.135,random.choice(GOS),.002)
        for xx in(x,x+.97):box(xx,21.3,Y+z,.03,2.2,.135,random.choice(GOS),.002)
    box(x+.03,21.33,Y,.94,2.14,.37,DA)
    C=[leafcluster(26,.13,.15,.10,m,.6) for m in(LF2,LF3,LF1)]
    if k<2:
        for i in range(4):
            for j in range(8):inst(C[(j//3+k)%3],(x+.15+i*.23,21.5+j*.255,Y+.43),(0,0,random.uniform(0,6)),random.uniform(.7,1.15))
    else:
        for y in(21.5,22.4,23.3):
            tube((x+.15,y,Y+.35),(x+.5,y,Y+1.9),.014,WO,7);tube((x+.85,y,Y+.35),(x+.5,y,Y+1.9),.014,WO,7)
        tube((x+.5,21.4,Y+1.88),(x+.5,23.4,Y+1.88),.014,WO,7)
        for i in range(120):t=random.random();s_=random.choice((-1,1));inst(LL,(x+.5+s_*.36*(1-t),random.uniform(21.4,23.4),Y+.4+1.5*t),(random.random(),0,random.uniform(0,6)),random.uniform(.4,.75))
# day phoi
for x in(18.1,21.3):tube((x,19.75,Y-.1),(x,19.75,Y+2.0),.03,SS);tube((x,19.45,Y+1.95),(x,20.05,Y+1.95),.02,SS)
for y in(19.5,20.0):tube((18.1,y,Y+1.95),(21.3,y,Y+1.94),.004,SS)
cl=[(.70,.68,.62),(.12,.2,.3),(.6,.5,.33),(.75,.75,.74)];x=18.4
for i in range(4):
    w=random.uniform(.45,.7);h=random.uniform(.6,1.0);vs=[(x+w*a_/14,20.0+.05*math.sin(a_*1.1+i)*b_/8,Y+1.93-h*b_/8) for a_ in range(15) for b_ in range(9)]
    obj('ao',vs,[(a_*9+b_,a_*9+b_+1,a_*9+b_+10,a_*9+b_+9) for a_ in range(14) for b_ in range(8)],mat('v%d'%i,cl[i],.95),True);x+=w+.08
# loi da
PT=[(14.4,19.5),(14.5,20.1),(14.5,20.7),(13.6,20.5),(12.7,20.45)]
for i in range(9):PT.append((15.6+i*.66,20.55+.08*math.sin(i)))
PT+=[(16.0,21.9),(16.0,22.6),(15.9,23.3),(15.9,23.95),(17.0,21.0)]
for x,y in PT:o=cyl(x,y,gz(x,y)-.0,.27,.045,CO,9,.26,False);o.rotation_euler[2]=random.random()*6;o.scale=(1.15,.85,1)
# rao luoi B40 coc tram chan tre nho o mep vuon (02/01/2027: khong lam de, khong loi dao)
LU=mat('luoi',(.35,.36,.36),.5,.7)
def rao(p,q_):
    p,q_=Vector(p),Vector(q_);L=(q_-p).length;n=int(L/1.6)
    for i in range(n+1):r=p.lerp(q_,i/n);z=gz(r.x,r.y);box(r.x-.04,r.y-.04,z-.2,.08,.08,1.2,GX,.004)
    for h in(.3,.62,.95):
        for i in range(n):a_=p.lerp(q_,i/n);b_=p.lerp(q_,(i+1)/n);tube((a_.x,a_.y,gz(a_.x,a_.y)+h),(b_.x,b_.y,gz(b_.x,b_.y)+h),.012 if h>.9 else .006,GX if h>.9 else LU,7)
    m=int(L/.13)
    for i in range(m):r=p.lerp(q_,i/m);z=gz(r.x,r.y);tube((r.x,r.y,z+.05),(r.x,r.y,z+.95),.0022,LU,4)
rao((6.6,25.55,0),(22.95,25.55,0));rao((22.95,25.55,0),(22.95,6,0))
# cay

LC=leafmat('lachuoi',(.085,.20,.03),.45);LT=leafmat('lathien',(.04,.13,.035),.3);LM=leafmat('lamon',(.03,.105,.022),.3)
def lato(L,w,m,up=1.1,droop=1.0,xe=0,name='lt'):
    # la to co gan giua, uon cong; xe = so khia
    vs=[];fs=[];n=22;x=z=0;ang=up
    for i in range(n+1):
        t=i/n;W_=w*math.sin(min(1,.06+t*.98)*3.05)**.62
        for k in(-1,-.5,0,.5,1):vs.append((x-math.sin(ang)*abs(k)*W_*.18,k*W_/2,z+math.cos(ang)*abs(k)*W_*.18+.012*math.sin(i*2.6)*abs(k)))
        x+=L/n*math.cos(ang);z+=L/n*math.sin(ang);ang-=droop*2.1/n*(t*1.5+.25)
    for i in range(n):
        for k in range(4):
            if xe and k in(0,3) and i%xe==0 and i>3:continue
            q_=5*i+k;fs.append((q_,q_+5,q_+6,q_+1))
    me=bpy.data.meshes.new(name);me.from_pydata(vs,[],fs);me.materials.append(m);me.shade_smooth();return me
CH=[lato(1.75,.46,LC,1.25,1.15,7),lato(1.5,.42,LC,1.1,.9),lato(1.3,.38,LC,1.35,.6)]
TD=[lato(1.0,.24,LT,1.35,.55),lato(.85,.22,LT,1.25,.7)]
TB=[lato(.55,.44,LM,.5,.75,3),lato(.45,.36,LM,.4,.8,3)]
RD=[lato(.6,.17,leafmat('lado',(.20,.03,.05),.3),1.0,.8)]
THC=mat('thanchuoi',(.20,.22,.09),.6,var=.4,vs=5)
def cuong(x,y,z,a_,h,d,me,s=1,mm=LF3,r_=.012):
    p=(x+d*math.cos(a_),y+d*math.sin(a_),z+h);tube((x,y,z),p,r_,mm,7,r_*.7);inst(me,p,(0,random.uniform(-.12,.18),a_),s)
def chuoi(x,y,H,s=1):
    z=gz(x,y);tube((x,y,z-.05),(x+.04,y,z+H),.10*s,THC,16,.06*s)
    for i in range(8):
        a_=i*2.4+random.uniform(-.2,.2);cuong(x+.04,y,z+H-.05,a_,.30*s,.09*s,random.choice(CH),s*random.uniform(.8,1.05),LF3,.022)
def buichuoi(x,y,H=1.7):chuoi(x,y,H,1);chuoi(x+.42,y+.12,H*.68,.8);chuoi(x-.25,y+.33,H*.45,.62)
HC=mat('hoathien',(.85,.25,.02),.4);HX=mat('hoathienx',(.05,.07,.4),.4)
def thiendieu(x,y,s=1):
    z=gz(x,y)
    for i in range(13):a_=i*2.4;cuong(x+random.gauss(0,.05),y+random.gauss(0,.05),z,a_,random.uniform(.35,.75)*s,random.uniform(.05,.22)*s,random.choice(TD),s*random.uniform(.7,1.05),LF1,.010)
    for i in range(3):
        a_=random.uniform(0,6.28);h=random.uniform(1.0,1.25)*s;p=Vector((x+.2*math.cos(a_),y+.2*math.sin(a_),z+h));tube((x,y,z),p,.009,LF1,6);tube(p,p+Vector((.16*math.cos(a_),.16*math.sin(a_),.03)),.013,LF1,7,.002)
        for k in range(4):tube(p+Vector((.02*k*math.cos(a_),.02*k*math.sin(a_),0)),p+Vector(((.03+.035*k)*math.cos(a_),(.03+.035*k)*math.sin(a_),.13-.012*k)),.010,HC if k!=2 else HX,6,.001)
def trauba(x,y,s=1,ds=TB,n=12):
    z=gz(x,y)
    for i in range(n):a_=i*2.4+random.uniform(-.2,.2);cuong(x,y,z,a_,random.uniform(.18,.62)*s,random.uniform(.12,.36)*s,random.choice(ds),s*random.uniform(.75,1.15),LF1,.009)
def caubui(x,y,H=2.6,n=6):
    z=gz(x,y);f=frond(1.35,LF3,44,.26,.5,1.15,.026)
    for k in range(n):
        a_=k*1.05+random.uniform(-.2,.2);h=H*random.uniform(.5,1);p=(x+.13*math.cos(a_),y+.13*math.sin(a_),z-.05);t_=(x+(.18+.10*h)*math.cos(a_),y+(.18+.10*h)*math.sin(a_),z+h);tube(p,t_,.032,mat('thanvang',(.32,.33,.10),.5,var=.4,vs=8),10,.024)
        for i in range(7):inst(f,t_,(random.uniform(-.1,.1),random.uniform(-.35,.15),i*.9+random.uniform(-.2,.2)),random.uniform(.7,1.05))
def dua(x,y,H=2.2):
    z=gz(x,y);p=Vector((x,y,z-.1))
    for k in range(9):e=Vector((x+.05*(k+1)**1.25*.35,y,z+H*(k+1)/9));tube(p,e,.13-.006*k,mat('thandua',(.24,.20,.15),.9,bump=(.6,.012,12),var=.35,vs=7),14,.135-.006*k);p=e
    f=frond(2.7,LF2,60,.22,.55,1.05,.036)
    for i in range(17):inst(f,p,(random.uniform(-.1,.1),random.uniform(-.5,.45),i*2.4),random.uniform(.75,1.05))
    for i in range(6):o=cyl(p.x+.17*math.cos(i),p.y+.17*math.sin(i),p.z-.28,.09,.2,mat('traidua',(.25,.33,.06),.4),16,.05)
random.seed(8)
for b in(6.8,11.2,15.6):cau(20.4,b,Y,5.2)
dua(20.9,18.1,2.3)
caubui(15.75,23.55,2.7,7);caubui(11.85,20.55,2.0,5);caubui(18.6,18.9,2.3,6)
buichuoi(16.95,23.55,1.6);buichuoi(5.55,20.0,1.5)
for x,y,s_ in((15.55,21.0,1),(11.8,23.3,.95),(17.35,22.3,.8),(15.6,22.35,.85),(9.0,24.0,.7),(12.8,24.0,.75),(19.6,23.95,.75)):thiendieu(x,y,s_)
for x,y,s_ in((11.85,21.75,1),(11.85,22.5,.9),(15.65,21.7,.9),(15.6,19.75,.95),(17.45,20.95,.85),(17.5,19.1,1),(10.3,24.0,.7),(14.2,24.02,.75),(16.3,24.0,.8),(11.0,19.1,.85),(8.35,19.0,.8),(18.4,16.9,1)):trauba(x,y,s_)
for x,y in((13.4,24.0),(17.6,24.0),(7.6,24.0),(15.35,24.0),(16.6,19.0),(21.0,24.0),(9.7,24.05)):trauba(x,y,.8,RD,10)
for p in[(12.1,24.0),(15.0,24.05),(18.6,24.0),(6.8,24.05),(11.4,24.05),(20.3,24.0),(8.3,24.05),(17.2,21.5),(15.9,20.0),(16.0,18.95),(5.8,22.2),(9.6,18.95),(18.55,15.6),(17.75,20.4)]:fern(p[0],p[1],gz(*p),random.uniform(.5,.8))
for p in[(15.45,20.3),(18.5,17.9),(5.7,21.4),(21.4,20.9),(10.3,18.95),(17.2,23.0)]:mon(p[0],p[1],gz(*p),random.uniform(.55,.8))
# lu nuoc + vach tre
def lu(x,y,s=1):
    G=mat('lu',(.13,.065,.035),.3,var=.4,vs=4);pr=[(.17,0),(.27,.16),(.32,.34),(.30,.5),(.22,.62),(.19,.66),(.23,.70)];n=40;vs=[(r_*s*math.cos(i/n*6.2832),r_*s*math.sin(i/n*6.2832),h*s) for r_,h in pr for i in range(n)]
    o=obj('lu',vs,[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(len(pr)-1) for i in range(n)],G,True);o.location=(x,y,gz(x,y));cyl(x,y,gz(x,y)+.6*s,.2*s,.004,WA,30)
lu(15.55,20.6,1);lu(17.6,18.75,1.05);lu(11.75,23.85,.75)
TR=[mat('tre%d'%i,c,.4,var=.3,vs=6) for i,c in enumerate([(.42,.30,.12),(.36,.27,.10),(.46,.35,.16)])]
for i in range(46):tube((12.16+i*.0655,20.93,Y+.13),(12.16+i*.0655,20.93,Y+1.0+random.uniform(-.02,.02)),.029,random.choice(TR),10) if 1.95>i*.0655 or i*.0655>2.75 else None
for z in(.35,.85):tube((12.1,20.96,Y+z),(14.1,20.96,Y+z),.018,TR[0],8)

BUI=[leafcluster(110,.3,.09,.045,m_,.75) for m_ in(LF1,LF2,LF3)];HV=leafcluster(18,.3,.05,.05,mat('hoavang',(.8,.5,.03),.6),.8);HT=leafcluster(18,.3,.05,.05,mat('hoatrang',(.8,.78,.72),.6),.8)
def bui(x,y,s=1,h=None):
    inst(random.choice(BUI),(x,y,gz(x,y)+.2*s),(0,0,random.uniform(0,6)),s)
    if h:inst(h,(x,y,gz(x,y)+.24*s),(0,0,random.uniform(0,6)),s)
# ===== rung ram: rai cay nhieu tang, chua loi di, gieng, cua, bon rau
random.seed(21)
def cam_(x,y,d=0):
    if y<18.65+d and 7.6<x<18.25+d:return True
    if 5.8-d<x<11.6+d and 20.0-d<y<24.0+d*.3:return True
    if 11.4<x<12.35+d and 20.35-d<y<21.5+d:return True      # bac vao lab
    if 6.0-d<x<8.1+d and 16.9<y<20.3:return True            # doc dat xe
    if 12.0-d<x<15.35+d and 20.85-d<y<23.75+d:return True   # san go
    if 17.5-d<x<21.5+d and 21.2-d<y<23.6+d:return True      # bon rau
    if 17.9-d<x<21.5+d and 19.35-d*.5<y<20.15+d*.5:return True # day phoi
    if 12.75-d<x<15.8+d and y<19.45:return True             # cua sau
    if (x-12)**2+(y-19.75)**2<(1.0+d)**2:return True        # gieng
    if 15.9-d<x<17.3+d and 20.1-d<y<21.45+d:return True     # bon
    if 14.8<x<17.9 and 19.4<y<20.95:return True
    return any((x-a_)**2+(y-b_)**2<(.36+d)**2 for a_,b_ in PT)
PL=[]
def rai(n,x0,x1,y0,y1,sp,d,f):
    k=0;t=0
    while k<n and t<n*60:
        t+=1;x,y=random.uniform(x0,x1),random.uniform(y0,y1)
        if x<y*.247+.35 or cam_(x,y,d) or any((x-a_)**2+(y-b_)**2<(sp*(.5 if h_ else 1))**2 for a_,b_,h_ in PL):continue
        f(x,y);PL.append((x,y,sp<.5));k+=1
for x,y,h in((11.75,20.35-.9,3.6),(15.75,22.95,3.4),(17.3,18.9,3.2),(5.35,19.3,3.0),(18.6,17.6,3.4),(21.35,18.6,3.2),(16.95,22.1,2.8),(5.45,21.6,3.2)):
    if not (12.75<x<15.8 and y<19.4):caubui(x,y,h,8);PL.append((x,y,False))
for x,y,h in((17.55,23.95,1.9),(11.75,24.05,1.7),(18.75,18.6,2.0),(15.75,18.95,1.7),(21.5,20.7,1.6),(18.5,15.2,1.9),(5.3,18.2,1.9),(19.1,16.4,1.7)):buichuoi(x,y,h);PL.append((x,y,False))
G1=(5,21.7,18.6,24.25);G2=(18.35,21.6,7,18.6)
def tg(x,y):random.choice([lambda:thiendieu(x,y,random.uniform(.8,1.25)),lambda:trauba(x,y,random.uniform(.95,1.45)),lambda:trauba(x,y,random.uniform(.9,1.3)),lambda:mon(x,y,gz(x,y),random.uniform(.7,1.05))])()
def tt(x,y):random.choice([lambda:fern(x,y,gz(x,y),random.uniform(.5,.85)),lambda:fern(x,y,gz(x,y),random.uniform(.4,.7)),lambda:trauba(x,y,random.uniform(.5,.75)),lambda:trauba(x,y,random.uniform(.6,.85),RD,9),lambda:mon(x,y,gz(x,y),random.uniform(.35,.5)),lambda:bui(x,y,random.uniform(.6,.9),random.choice([HV,HT,None,None]))])()
rai(34,*G1,.62,.12,tg);rai(26,*G2,.7,0,tg);rai(95,*G1,.33,-.04,tt);rai(50,*G2,.4,0,tt)
# bo ao ngoai rao: chi cay thap, dua nuoc sat mep nuoc
def mn(x,y):random.choice([lambda:fern(x,y,gz(x,y),random.uniform(.5,.9)),lambda:mon(x,y,gz(x,y),random.uniform(.4,.75)),lambda:bui(x,y,random.uniform(.7,1.2),random.choice([HV,None,None])),lambda:trauba(x,y,random.uniform(.6,.95))])()
rai(80,6.6,22.8,25.95,27.0,.5,0,mn)
# dat phu la kho, reu
# day leo bam vach go va goc hang rao trai
LV=[leafcluster(16,.13,.12,.10,m_,.5) for m_ in(LF1,LF2,LF3)]
for i in range(520):
    k=random.random()
    if k<.34:x,y=11.45,random.uniform(23.45,23.85) if random.random()<.55 else random.uniform(20.2,20.45);z=random.uniform(.3,3.0)
    elif k<.72:x,y=random.uniform(6,11.4),23.87;z=random.uniform(.2,1.35) if random.random()<.75 else random.uniform(2.5,2.95)
    else:x,y=random.choice([(9.55,20.13),(11.3,20.13),(6.0,20.12),(8.15,20.13)]);x+=random.gauss(0,.12);z=random.uniform(.5,3.2)
    if noise.noise((x*1.3+y,z*1.1,7))>-.18:inst(random.choice(LV),(x,y,z),(random.uniform(-.5,.5),random.uniform(-.5,.5),random.uniform(0,6)),random.uniform(.6,1.15))
random.seed(5)
def av(x,y):
    return (7.7<x<18.2 and y<18.6) or (12.7<x<15.8 and y<19.6) or (x-12)**2+(y-19.75)**2<.9 or (15.9<x<17.3 and 20.1<y<21.4) or x<y*.247 or gz(x,y)<-.95 or (5.85<x<11.9 and 19.55<y<23.95) or (6.15<x<7.95 and 17.1<y<20.2) or (12.1<x<15.3 and 21<y<23.65) or (17.5<x<21.5 and 21.25<y<23.55) or any((x-a_)**2+(y-b_)**2<.07 for a_,b_ in PT)
grass(5.5,23.8,17,27,0,34000 if q else 14000,.09,av,gz);grass(18,23.4,5,17,0,9000 if q else 3500,.09,av,gz);grass(3.5,7.9,9,18,0,9000 if q else 4000,.07,lambda x,y:av(x,y) or 4.3<x<7.2 and y<16.5,gz)
i=src.index('# co nuoc mep ao');j=src.index("box(-60,-60,-.4,160,53,.3,CD)");t=src[i:j].replace('random.gauss(26.65,.18)','random.gauss(27.0,.2)').replace('random.gauss(22.75,.18)','random.gauss(24.0,.2)');k_=t.index('for i,(x,y) in enumerate([(-8');exec(t[:k_])
random.seed(12)
for x,y,h in((-9,-13,7),(-5,-17,8.5),(2,-14,7.5),(6,-19,9),(12,-15,7),(17,-18,8.5),(23,-14,7.5),(28,-18,9),(34,-13,8),(41,-16,8.5),(-12,1,7),(4,-24,9),(21,-25,9)):dua(x,y,h)
ND=[frond(2.6,LF1,44,.2,.28,1.35,.05),frond(2.2,LF2,44,.2,.35,1.25,.05)]
for x,y in((7.0,27.2),(8.6,27.5),(10.6,27.3),(22.6,27.3),(24.1,25.6),(24.3,22.5)):
    for i in range(13):inst(random.choice(ND),(x+random.gauss(0,.16),y+random.gauss(0,.12),-1.05),(random.uniform(-.1,.1),random.uniform(-.15,.35),i*2.4),random.uniform(.65,1.05))
# 02/01/2027 chu nha: khong lam ke sau nha; ao trong ranh so toi moc 3-4 (b~41-45), tiep theo 30-40m dat chua cap quyen roi moi toi song.
# Ve bo ao phia xa theo ban do ao ve tinh (b~66) voi cay hien trang (ban, dua nuoc), bo bao ranh trai, ranh phai; song nam sau bo xa, tu vuon khong thay.
BX=mat('boxa',(.10,.125,.045),.95,bump=(.7,.03,5),var=.45,vs=.6,spec=.15)
box(-80,66,-1.3,240,90,1.05,BX);box(53.6,-6,-1.3,70,72,1.05,BX)
# bo bao trai: dai dat tu nhien (khong be tong), mat go ghe, co + bui phu kin
vs=[];fs=[];N_=80
for k in range(N_+1):
    y_=26+40*k/N_;a_=5.2+(y_-26)*.2525
    for j,(da,z_) in enumerate(((0,-1.05),(.35,-.36),(.85,-.3),(1.35,-.36),(1.7,-1.05))):vs.append((a_+da+random.gauss(0,.05),y_,z_+random.gauss(0,.05)*(0<j<4)))
for k in range(N_):
    for j in range(4):fs.append((k*5+j,k*5+j+1,k*5+j+6,k*5+j+5))
obj('bobao',vs,fs,BX)
grass(5.0,17.5,26,66,-.33,4500,.38,lambda x,y:not(5.35+(y-26)*.2525<x<6.75+(y-26)*.2525))
grass(-20,60,65.6,69,-.27,5000,.42)
random.seed(21)
for i in range(70):inst(random.choice(ND),(random.uniform(-10,60),66+random.gauss(0,.25),-1.05),(random.uniform(-.1,.1),random.uniform(-.15,.35),random.uniform(0,6.3)),random.uniform(.8,1.3))
for i in range(16):x=-12+i*5.2+random.uniform(-1.5,1.5);tree(x,random.uniform(67.5,71),-.25,random.uniform(4.5,7.5),random.uniform(2.2,3.4),[[LF1,LF2,LF3][i%3],LF2],120,.2,.18,.09,seed=60+i)
for i in range(12):tree(random.uniform(-15,60),random.uniform(69,78),-.25,random.uniform(3.5,9.5),random.uniform(1.8,4.0),[[LF1,LF2,LF3][i%3],LF3],110,.2,.18,.09,seed=90+i)
for i in range(40):inst(random.choice(BUI),(random.uniform(-12,58),66.3+random.gauss(0,.5),-.22),(0,0,random.uniform(0,6)),random.uniform(.9,1.6))
for i in range(30):t_=random.random();inst(random.choice(BUI),(5.8+10*t_+random.gauss(0,.3),26+40*t_,-.15),(0,0,random.uniform(0,6)),random.uniform(.7,1.2))
for i in range(36):y_=random.uniform(0,66);inst(random.choice(BUI),(53.9+random.gauss(0,.3),y_,-.1),(0,0,random.uniform(0,6)),random.uniform(.8,1.3))
RU=mat('ruong',(.13,.17,.055),.95,var=.5,vs=.05);box(-900,-1500,-.45,1800,1493,.3,RU)
vua=sys.argv[-1]=='vua';W,H_=(1440,900) if q else (1200,750) if vua else (720,450);sp=72 if q else 44 if vua else 26
if dem:
    world(262,5,.045,.05,2,(1,.55,.35));area((14.9,18.2,2.0),(14.9,21,0),.8,1.6,22,(1,.8,.55))
else:world(205,34,.15,4.6,.7,(1,.85,.66))
V={'vuon':((20.4,25.0,1.75),(12.9,20.4,1.15),19,.6),'dem':((13.4,25.45,1.6),(13.3,21.9,1.05),20,.9),'xuong':((7.55,19.95,2.05),(8.2,23.0,1.2),16,.7),'lab':((11.05,20.4,2.0),(10.2,23.5,1.28),17,.5),'gan':((15.45,20.3,1.7),(11.7,22.5,1.4),19,.9)}
p,t_,l_,ex=V[VIEW];cam(p,t_,l_)
# bo la xuyen vao trong nha va la sat ong kinh
bpy.context.view_layer.update();PC=Vector(p);LAF={m_.name for m_ in(LF1,LF2,LF3,LC,LT,LM)}|{'lado','hoagiay','hoavang','hoatrang','co'};xoa=0
for o in list(COL.objects):
    if o.type!='MESH' or not o.data.materials or o.data.materials[0] is None or o.data.materials[0].name not in LAF:continue
    if (o.location-PC).length>4 and not(5<o.location.x<12.5 and 19<o.location.y<25):continue
    v=o.data.vertices;st=max(1,len(v)//60);W4=o.matrix_world;hit=False
    for k_ in range(0,len(v),st):
        w=W4@v[k_].co
        if (6.02<w.x<11.38 and 20.22<w.y<23.78 and w.z>S-.02) or (w-PC).length<(.95 if VIEW in('gan','vuon','dem') else 1.3) or (7.7<w.x<18 and w.y<18.4 and w.z<2.4):hit=True;break
    if hit:bpy.data.objects.remove(o);xoa+=1
print('bo',xoa,'la')
render('/home/claude/r3d/%s%s.jpg'%(VIEW,'' if q else '_t'),W,H_,sp,ex)
