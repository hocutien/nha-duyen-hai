# Du lieu dien, mang lay tu he-thong.js (nguon chung cua index.html, dien-tu-lam.html, mang.html) -> ban ve luon dong bo voi trang web.
import json, os, subprocess
from common import *

_ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
_JS = ("global.window={};require(process.argv[1]);const H=window.HT;"
       "console.log(JSON.stringify({D:H.D,RT:H.RT,LP:H.LP,N:H.N,TU:H.TU,CHO:[...H.CHO],NP:[...H.NP],TC:H.TC,TM:H.TM}))")


def load_ht():
    out = subprocess.run(['node', '-e', _JS, os.path.abspath(os.path.join(_ROOT, 'he-thong.js'))], capture_output=True, text=True, check=True).stdout
    h = json.loads(out)
    h['CHO'], h['NP'] = set(h['CHO']), set(h['NP'])
    return h


HT = load_ht()
assert len(HT['D']) > 30 and 'C1' in HT['RT'] and HT['N'], 'he-thong.js doc sai'

_hex = lambda s: tuple(int(s[i:i + 2], 16) / 255 for i in (1, 3, 5))
# mau mach = dien-tu-lam.html (hang C)
CC = {k: _hex(v) for k, v in {'C5': '#1b7f8c', 'M': '#3949ab', 'C1': '#a67c00', 'C2': '#c62828', 'C3': '#2e7d32', 'C4': '#546e7a', 'R2': '#d9600a',
                              'R3': '#7b3fa0', 'R4': '#c2255c', 'R5': '#00838f', 'R1': '#ad1457', 'R6': '#5d4037'}.items()}
NM = {'C5': 'Máy lạnh 2', 'M': 'Dây mạng', 'C1': 'Đèn', 'C2': 'Ổ nhà chính', 'C3': 'Máy lạnh 1', 'R2': 'Bếp tạm', 'R3': 'Giặt sấy', 'R4': 'Nước nóng',
      'R5': 'Ngoài trời', 'C4': 'Tủ mạng', 'R1': 'Bếp từ', 'R6': 'Bếp lớn'}
# bang mach: hang MC trong dien-tu-lam.html: [ma, cap cho, bao ve, day, giai doan, ghi chu gd2]
def _mc():
    s = open(os.path.join(_ROOT, 'dien-tu-lam.html'), encoding='utf-8').read()
    i = s.index('const MC='); j = s.index(';', s.index(']]', i))
    return json.loads(subprocess.run(['node', '-e', 'console.log(JSON.stringify(' + s[i + 9:j] + '))'], capture_output=True, text=True, check=True).stdout)


MC = _mc()
assert [m[0] for m in MC][:3] == ['C1', 'C2', 'C4'], 'dien-tu-lam.html doi cau truc MC'
PANEL = (14.2, 6.95, 14.4, 7.45)  # tu dien 24 module (dien-tu-lam.html)


def point(v, d, r=.11, h=1.35, dx=0, dy=0, ghost=False):
    """ky hieu 1 diem dien tren mat bang: K cong tac, O/P o cam, H hop dau"""
    code, c, a, b = d[0], d[1], d[2], d[3]
    col = CC.get(c, BLK); X, Y = v.P(a, b); sh = v.sh; R_ = r * v.k
    fill = (1, 1, 1) if ghost else col
    if code[0] == 'K':
        sh.circle(X, Y, R_, fill=fill, edge=col, lw=.3, layer='DIEN'); sh.line([(X, Y), (X + R_ * 1.9, Y + R_ * 1.9)], .3, col, None, 'DIEN')
    elif code[0] == 'H':
        sh.rect(X - R_, Y - R_, X + R_, Y + R_, fill=fill, edge=col, lw=.3, layer='DIEN')
    else:
        sh.poly([(X - R_, Y), (X + R_, Y), (X + R_ * .7, Y + R_ * .7), (X, Y + R_), (X - R_ * .7, Y + R_ * .7)], fill=fill, edge=col, lw=.3, layer='DIEN')
        sh.line([(X - R_ * 1.3, Y), (X + R_ * 1.3, Y)], .3, col, None, 'DIEN')
    sh.text(X + dx, Y + dy + R_ + .6, code, h, 'c', 'b', bold=True, col=col, layer='DIEN')


def lamp(v, a, b, col, r=.16):
    X, Y = v.P(a, b); R_ = r * v.k; sh = v.sh
    sh.circle(X, Y, R_, fill=(1, 1, .85), edge=col, lw=.3, layer='DIEN')
    d = R_ * .7; sh.line([(X - d, Y - d), (X + d, Y + d)], .25, col, None, 'DIEN'); sh.line([(X - d, Y + d), (X + d, Y - d)], .25, col, None, 'DIEN')


def legend_elec(sh, x, y, w=60):
    """bang ky hieu dien. Tra ve y cuoi"""
    sh.text(x, y, 'KÝ HIỆU', 2.6, bold=True); y -= 5.5
    items = [('K', 'Công tắc (K…), cao +1,25 trừ khi ghi khác'), ('O', 'Ổ cắm (O…, P…), cao theo bảng'), ('H', 'Hộp đấu kín nước (H1)'), ('L', 'Đèn trần / đèn tường')]
    for k, t in items:
        if k == 'L':
            sh.circle(x + 3, y + 1, 1.6, fill=(1, 1, .85), edge=BLK, lw=.3); sh.line([(x + 1.9, y - .1), (x + 4.1, y + 2.1)], .25); sh.line([(x + 1.9, y + 2.1), (x + 4.1, y - .1)], .25)
        elif k == 'K':
            sh.circle(x + 3, y + 1, 1.2, fill=BLK, edge=BLK); sh.line([(x + 3, y + 1), (x + 5.2, y + 3.2)], .3)
        elif k == 'H':
            sh.rect(x + 1.8, y - .2, x + 4.2, y + 2.2, fill=BLK, edge=BLK)
        else:
            sh.poly([(x + 1.6, y + .6), (x + 4.4, y + .6), (x + 4, y + 1.6), (x + 3, y + 2), (x + 2, y + 1.6)], fill=BLK, edge=BLK); sh.line([(x + 1.2, y + .6), (x + 4.8, y + .6)], .3)
        sh.text(x + 8, y + .3, t, 1.7); y -= 4.6
    sh.line([(x + .5, y + 1), (x + 5.5, y + 1)], .5, CC['C2']); sh.text(x + 8, y + .3, 'Ống luồn dây Ø20 đi trên la phông, thả đứng trong rãnh tường', 1.7); y -= 4.6
    sh.line([(x + .5, y + 1), (x + 5.5, y + 1)], .5, CC['C2'], [1.5, 1]); sh.text(x + 8, y + .3, 'Đợt 1 đặt ống + đế chờ, đợt sau mới kéo dây', 1.7); y -= 4.6
    sh.circle(x + 3, y + 1, 1.2, fill=(1, 1, 1), edge=CC['C2'], lw=.3); sh.text(x + 8, y + .3, 'Điểm chờ (chỉ đế âm + dây mồi)', 1.7); y -= 4.6
    return y
