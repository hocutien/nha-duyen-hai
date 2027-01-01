# Anh 360 DOT 1 (goi toi thieu, 01/2027): dung DUNG do chu nha dang co, chua co nha phu.
# Chay: python3 dot1.py net [giat1,lab1]   (thu = ban nhap nhanh). Dung lai toan bo canh cua toan.py, thay 3 phan:
#  lab: chua co vach kinh, ban go cu lam ban an, tu kinh 2 canh; nha phu: chi con nen cu; khu giat: bep tam ghep tu go cu.
import sys
s=open('toan.py').read()
def cat(a,b,moi=''):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+moi+s[j:]
def thay(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a));s=s.replace(a,b)
thay("OUT='/home/claude/r3d/pano/'","OUT='/home/claude/r3d/pano1/'")
i=s.index('DIEM={');j=s.index('\n',s.index("'de':",i))
s=s[:i]+"DIEM={'giat1':(12.0,16.95,0,.7,1),'lab1':(15.55,8.7,0,.55,1)}"+s[j:]
# ---- lab dot 1
t=open('lab_wc2.py').read()
t=t[:t.index('# tu rack')]+t[t.index('# may lanh'):]  # dot 1 chua co tu rack: do mang de tren ke go thap
t='\n'.join(l for l in t.split('\n') if not l.startswith(('vk(','g=[','mt_=','for x,y,z,a_,b_,c_,m in g','cyl(16.55,7.45','cyl(18.12,6.15')))
thay("exec(open('lab_wc2.py').read())","exec(LAB1);exec(DO_LAB)")
# ---- nha phu dot 1: nen nha tam cu da do, chua xay
cat('# ---- bep, nha phu','# ---- khu giat',"# ---- nha phu dot 1: nen cu\nmoi();box(7.95,7.75,-.1,6.05,7.55,.1,mat('nencu',(.50,.49,.46),.85,bump=(.4,.006,20),var=.25,vs=1.5));BEPO=[]\n")
# cua vao nha phu (ke giay, non sau cua D7) chua co o dot 1
_c=open('cua_vao.py').read();_i=_c.index('# ngay sau cua');_j=_c.index('bpy.context.view_layer.update()',_i);CUAVAO1=_c[:_i]+_c[_j:]
thay("exec(open('cua_vao.py').read())","exec(CUAVAO1)")
# ---- khu giat dot 1
thay("box(8.05,15.4,2.56,5.95,3.0,.03,mat('tranwc',(.74,.76,.75),.5));","box(8.05,15.4,2.56,1.9,3.0,.03,mat('tranwc',(.74,.76,.75),.5));n_wc=len(COL.objects)")
thay("def may(z):\n    box(12.33,17.62,z,.62,.72,.86,CE,.02)","def may(z,M_=CE):\n    box(12.33,17.62,z,.62,.72,.86,M_,.02)")
thay("may(.02);may(.92)","may(.02,mat('lgden',(.06,.065,.07),.35,.3));may(.92);n_may=len(COL.objects)")
cat('# WC 2: long 1,5 x 1,15','for y,x in((16.9,12.3),(17,9))',"exec(DO_GIAT)\n")
thay("area((x,y,2.5),(x,y,0),1.1,.9,26,(1,.96,.9));cyl(x,y,2.53,.14,.03,","area((x,y,2.5),(x,y,0),1.1,.9,26,(1,.96,.9));cyl(x,y,2.53 if x<10 else 2.62,.14,.03,")
# nang that tinh theo vi tri mat troi (toi-thieu.html#nang-gio): giat1 10h30 ngay 1/1 (az147 el51), lab1 16h ngay 21/4 (az278 el29, vet nang qua cua so hong phai roi vao ban an)
thay("    if k in('san','khach','hien','ve','bep'):world(75,40,.17,4.2,.7,(1,.90,.76))\n    else:world(205,34,.15,4.6,.7,(1,.85,.66))","    if k=='lab1':world(278,29.3,.17,4.2,.7,(1,.88,.72))\n    else:world(147,51,.15,4.6,.7,(1,.95,.86))")
s=s[:s.index('# anh phoi canh thuong')]
LAB1=t
_d=open('dot1_do.py').read();DO_LAB=_d.split('#LAB')[1].split('#GIAT')[0];DO_GIAT=_d.split('#GIAT')[1]
thay("moi();TS=mat('gachwc'","n_g0=len(COL.objects);moi();TS=mat('gachwc'")
exec(s)
