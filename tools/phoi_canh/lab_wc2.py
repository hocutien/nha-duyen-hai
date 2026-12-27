# lab PC trong phong khach cu (a 14,2-18,5; b 5,7-10), vach kinh tach loi di D1 - vom
KT=mat('kinhtrong',(.80,.92,.90),.05);[q_ for q_ in KT.node_tree.nodes if q_.type=='BSDF_PRINCIPLED'][0].inputs['Alpha'].default_value=.13
VT=mat('vachtrang',(.74,.735,.71),.6)
def vk(ax,p,s0,s1,cua=None,cot=()):
    H_=zc(9)-.01
    def B(u,v,z0,z1,d,m):
        if v-u>.004:box(u,p-d,z0,v-u,2*d,z1-z0,m) if ax=='x' else box(p-d,u,z0,2*d,v-u,z1-z0,m)
    segs=[(s0,s1)] if not cua else [(s0,cua[0]),(cua[1],s1)]
    for u,v in segs:
        B(u,v,0,.95,.025,VT);B(u,v,.95,H_,.004,KT);B(u,v,.93,.98,.03,DE);B(u,v,2.12,2.17,.03,DE)
    B(s0,s1,H_-.05,H_,.03,DE)
    if cua:B(cua[0],cua[1],2.17,H_,.004,KT);B(cua[0],cua[1],2.12,2.17,.03,DE)
    for c in(s0+.02,s1-.02)+tuple(cot)+(cua or ()):B(c-.022,c+.022,0,H_,.03,DE)
vk('x',8.15,14.21,15.95,None,(15.08,));vk('y',15.92,8.15,9.99,(8.52,9.36))
g=[(.03,0,1.05,.05,.03,2.1,DE),(.80,0,1.05,.05,.03,2.1,DE),(.415,0,2.08,.8,.03,.05,DE),(.415,0,.03,.8,.03,.06,DE),(.415,0,1.05,.76,.008,2.05,KT),(.74,-.03,1.05,.02,.04,.3,IN)]
mt_=Matrix.Translation((15.95,8.54,.01))@Matrix.Rotation(-.22,4,'Z')
for x,y,z,a_,b_,c_,m in g:o=box(-a_/2,-b_/2,-c_/2,a_,b_,c_,m,.003);o.matrix_world=mt_@Matrix.Translation((x,y,z))
# rem kin sat cua sat truoc
RM=mat('remlab',(.20,.255,.25),.95,bump=(.3,.004,40))
def man(ax,p,s0,s1,z0,z1,m,k=1.05,d=.035):
    vs=[];n=int((s1-s0)/.022)
    for i in range(n+1):
        s_=s0+(s1-s0)*i/n;e=d*math.sin(i*k)
        for z in(z0,z1):vs.append((s_,p+e,z) if ax=='x' else (p+e,s_,z))
    obj('man',vs,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)],m,True)
man('x',5.80,14.62,18.42,.04,2.98,RM);tube((14.5,5.80,3.0),(18.47,5.80,3.0),.014,DE)
rm=mat('remx',(.60,.53,.42),.95,bump=(.3,.004,40));man('y',18.41,7.92,8.2,.9,2.52,rm);tube((18.41,6.5,2.55),(18.41,8.3,2.55),.012,IN)
# ban chinh sat vach phong ngu, 2 man hinh, may
G4=GOS[2]
box(16.78,9.28,.725,1.68,.70,.035,G4,.005)
for x in(16.8,18.39):box(x,9.33,0,.05,.6,.72,DE)
box(16.85,9.93,.35,1.55,.02,.3,DE)
MH=emi('manh',(.05,.16,.30),1.5);MH2=emi('manh2',(.10,.13,.12),1.1)
for x,m in((16.95,MH),(17.61,MH2)):
    box(x,9.76,.95,.62,.03,.37,DE,.006);box(x+.012,9.756,.965,.596,.004,.34,m);box(x+.27,9.79,.76,.08,.05,.2,DE);box(x+.18,9.7,.762,.26,.2,.012,DE)
    for k in range(9):box(x+.05,9.752,1.26-k*.03,random.uniform(.12,.42),.003,.008,emi('chu%d'%(k%3),[(.3,.9,.5),(.9,.7,.2),(.6,.75,.9)][k%3],1.8))
box(17.2,9.42,.762,.44,.14,.02,DE,.006);box(17.78,9.42,.762,.065,.11,.03,DE,.012)
box(18.24,9.36,.762,.21,.45,.44,DE,.01);box(18.236,9.4,.80,.004,.37,.36,emi('ledpc',(.1,.5,.9),2.5))
# tu rack
box(16.04,9.38,0,.62,.58,1.5,DE,.01)
for k in range(8):
    box(16.08,9.373,.12+k*.165,.54,.006,.125,[SS,IN][k%2])
    for t in range(7):box(16.12+t*.05,9.368,.165+k*.165,.012,.004,.012,emi('led%d'%(t%2),[(.1,.9,.2),(1,.55,.05)][t%2],5))
box(16.15,9.55,1.5,.26,.2,.05,CE,.01);[tube((16.2+k*.16,9.7,1.54),(16.2+k*.16,9.72,1.74),.007,DE) for k in(0,1)]
# may lanh, tu dien, o cam
box(18.28,8.72,2.42,.21,.84,.29,CE,.03);box(14.2,7.0,1.45,.09,.44,.58,CE,.008);box(14.29,7.03,1.5,.012,.38,.48,mat('naptu',(.55,.57,.57),.3),.004)
# ke linh kien ben trai, tranh tu dien
for x in(14.22,14.6):
    for y in(5.95,6.84):box(x,y,0,.03,.03,1.9,SS)
for z in(.12,.6,1.08,1.56,1.88):box(14.22,5.95,z,.41,.92,.025,GOS[1])
for z in(.145,.625,1.105,1.585):
    y=5.99
    while y<6.68:w=random.uniform(.13,.27);box(14.27,y,z,.3,w,random.uniform(.13,.28),random.choice([DE,CE,BN,CAM,SS,GOS[3]]),.006);y+=w+.03
# ban go cu lam ban lap rap, sua may
DK=mat('godo',(.16,.045,.022),.3,bump=(.08,.001),kind='wood',scale=(1,8,8))
box(15.55,5.98,.72,2.0,1.05,.045,DK,.008)
for x in(15.6,17.08):box(x,6.03,.05,.42,.92,.67,DK,.004)
box(15.85,6.35,.766,1.0,.55,.006,mat('thamlot',(.03,.16,.14),.8))
box(16.0,6.42,.775,.42,.4,.2,SS,.005);box(16.03,6.45,.95,.36,.34,.012,XL);[box(16.08+k*.08,6.5,.96,.03,.2,.04,[DE,CE][k%2]) for k in range(4)]
box(16.62,6.5,.775,.12,.16,.1,BN,.01);tube((16.8,6.55,.79),(16.95,6.72,.9),.008,DE);cyl(17.25,6.2,.765,.07,.02,DE);tube((17.25,6.2,.78),(17.2,6.35,1.15),.008,DE);tube((17.2,6.35,1.15),(16.95,6.5,1.22),.008,DE);cyl(16.92,6.52,1.16,.06,.06,DE,24,.03)
box(17.1,6.55,.766,.32,.22,.1,CAM,.01)
def ghex(x,y,r):
    n0_=len(COL.objects);cyl(0,0,.06,.025,.36,IN);khoi([(-.24,.42),(.22,.42),(.24,.49),(-.24,.5)],.48,DE,0,0,0,.03);khoi([(-.27,.6),(-.21,.6),(-.27,1.12),(-.33,1.12)],.44,DE,0,0,0,.03)
    for k in range(5):a_=k*1.2566;tube((0,0,.07),(.27*math.cos(a_),.27*math.sin(a_),.05),.016,DE,8)
    bpy.context.view_layer.update();R_4=Matrix.Translation((x,y,0))@Matrix.Rotation(r,4,'Z')
    for o in list(COL.objects)[n0_:]:o.matrix_world=R_4@o.matrix_world
ghex(17.55,8.85,.15)
cyl(16.55,7.45,.58,.17,.05,G4,32);[tube((16.55+.05*math.cos(t),7.45+.05*math.sin(t),.58),(16.55+.17*math.cos(t),7.45+.17*math.sin(t),0),.014,DE,8) for t in(0,1.57,3.14,4.71)]
cyl(18.12,6.15,0,.17,.34,mat('chaudat',(.36,.15,.08),.85),32,.21);mon(18.12,6.15,.34,.6)
oc('y',RW,8.35,1.2,-1);oc('y',14.2,9.5,1.35)
