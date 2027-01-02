# E-01, E-02 dien; N-01, N-02 nuoc; M-01 mang. Du lieu dien/mang doc tu he-thong.js + bang MC dien-tu-lam.html (mep.py),
# tuyen ong nuoc theo nuoc.html (draw()) -> sua trang web thi sua o day cho khop.
from math import hypot
from sheets_sec import *
from plan import plan_walls, furn_plan, steps_plan
from mep import HT, MC, CC, NM, PANEL, point, lamp, legend_elec

PINK, LBLU, ORG = (.99, .91, .9), (.89, .95, .97), (1, .89, .76)
BRN, BRN2, WBL = (.42, .35, .28), (.69, .54, .37), (.1, .43, .58)
LGRY = (.72, .72, .72)
seg = lambda p: sum(hypot(q[0] - p[i][0], q[1] - p[i][1]) for i, q in enumerate(p[1:]))
vn = lambda x, d=2: f'{x:.{d}f}'.replace('.', ',')
sz = lambda z: ('+' if z > 0 else ('−' if z < 0 else '±')) + vn(abs(z))


def _plan(sh):
    v = View(sh, 30, 14, 75, 6.5, 1.5)
    plan_walls(v, tags=False)
    furn_plan(v, col=LGRY)
    steps_plan(v)
    return v


# ------------------------------------------------------------------ E-01 MAT BANG DIEN
def sheet_elec(sh):
    v = _plan(sh)
    for c, segs in HT['RT'].items():
        for s in segs:
            t, pts = s[0], s[1:]
            v.line(pts, .45 if t == 1 else .35, CC[c], None if t == 1 else ([2, 1] if t == 'c' else [.8, .8]), 'DIEN')
    for l in HT['LP']:
        lamp(v, l[0], l[1], CC[l[2] if len(l) > 2 else 'C1'])
    for d in HT['D']:
        point(v, d, ghost=d[0] in HT['CHO'] or d[0] in HT['NP'])
    a0, b0, a1, b1 = PANEL
    v.rect(a0, b0, a1 + .1, b1, fill=BLK, edge=BLK, layer='DIEN'); v.text(a1 + .2, b0 - .05, 'TỦ ĐIỆN 24 module (11 ống lên la phông)', 1.5, bold=True)
    X, Y = v.P(*HT['TU']); sh.rect(X - 1.5, Y - 1.2, X + 1.5, Y + 1.2, fill=CC['M'], edge=BLK, lw=.2); v.text(HT['TU'][0] + .2, HT['TU'][1] - .42, 'Tủ mạng', 1.3, col=CC['M'])
    legend_elec(sh, 30, 60)
    view_title(sh, 30, 280, 'MẶT BẰNG ĐIỆN – Ổ CẮM, CÔNG TẮC, ĐÈN, TUYẾN ỐNG', '1:75')
    # bang diem
    x0 = 198
    sh.text(x0, 281, 'BẢNG ĐIỂM ĐIỆN (34 điểm, cùng dữ liệu trang Tự làm điện và mô hình 3D)', 2.4, bold=True)
    gd = lambda c: 'đế chờ' if c in HT['CHO'] else ('GĐ4 nhà phụ' if c in HT['NP'] else 'đợt 1')
    rows = [[d[0], d[1], sz(d[4]), d[5], d[6], d[7], gd(d[0])] for d in HT['D']]
    y = table(sh, x0, 277, [('Mã', 10), ('Mạch', 11), ('Cao', 11), ('Vị trí', 48), ('Lắp gì', 91), ('Sợi', 9), ('Đợt', 20)], rows, 1.5, 3.2)
    # chu giai mach
    y -= 5; sh.text(x0, y, 'MÀU MẠCH', 2.2, bold=True); y -= 4.2
    for i, m in enumerate(MC):
        cx, cy = x0 + (i % 3) * 67, y - (i // 3) * 3.6
        sh.line([(cx, cy + .6), (cx + 6, cy + .6)], .8, CC[m[0]]); sh.text(cx + 8, cy, f'{m[0]} {NM[m[0]]}', 1.6)
    y -= (len(MC) + 2) // 3 * 3.6 + 2
    notes(sh, x0, y, 'GHI CHÚ', [
        'Vị trí điểm, tuyến ống, số sợi đọc thẳng từ he-thong.js (chung với trang Tự làm điện, Mạng, mô hình 3D): sửa ở đó rồi in lại bộ bản vẽ, không sửa tay trên tờ này.',
        'Cao độ là tâm hộp, tính từ nền ±0.000. K7, K8 ở +1,75 vì người đứng trên chiếu nghỉ +0,5. Ổ khu giặt, WC có nắp che; ổ ngoài trời IP55.',
        'Ống PVC Ø20 (Ø25 cho dây 4mm² mạch R3, R4) đi trên la phông, thả đứng trong rãnh tường, không đi chéo. Dây PE xanh-vàng đi chung mọi ống. Ống mạng đi riêng, cách ống điện ≥20cm (M-01).',
        'Nét liền: làm xong đợt 1. Gạch dài: đợt 1 đặt ống + đế chờ, kéo dây sau. Chấm: làm cùng nhà phụ (GĐ4). Điểm rỗng: đế chờ hoặc GĐ4.',
        'K2, K3: công tắc 2 chiều đèn hành lang (đường đêm P.ngủ → WC). Mạch, CB, dây từng mạch: E-02.',
        'Tham khảo TCVN 9206:2012, 9207:2012 (đặt thiết bị, đường dẫn điện trong nhà ở). Đo vị trí thực tế trước khi đục.',
    ], 96, 1.7, 1.4, 2.2)


# ------------------------------------------------------------------ E-02 SO DO NGUYEN LY TU DIEN
def sheet_panel(sh):
    X = lambda x: 30 + x * .3
    Y = lambda y: 272 - y * .3
    def B(x, y, w, h, t, u='', f=(1, 1, 1)):
        sh.rect(X(x), Y(y + h), X(x + w), Y(y), fill=f, edge=BLK, lw=.3, layer='DIEN')
        sh.text(X(x + w / 2), Y(y + (h / 2 - 3 if u else h / 2 + 5)), t, 2.1, 'c', 'b', bold=True)
        if u: sh.text(X(x + w / 2), Y(y + h / 2 + 13), u, 1.8, 'c', 'b', col=GRY)
    def L(pts, col=BLK, w=.5):
        sh.line([(X(a), Y(b)) for a, b in pts], w, col, None, 'DIEN')
    def TG(x, y, c, w=34):
        sh.rect(X(x - w / 2), Y(y + 26), X(x + w / 2), Y(y), fill=CC[c], edge=CC[c], layer='DIEN'); sh.text(X(x), Y(y + 19), c, 2.3, 'c', 'b', bold=True, col=(1, 1, 1))
    GN = GRN
    B(10, 14, 110, 44, 'Công tơ', 'điện lực, cáp 2×16', PINK); L([(120, 36), (160, 36)], w=.8)
    B(160, 14, 120, 44, 'CB tổng 2P', '63A', PINK); L([(280, 36), (400, 36)])
    B(400, 14, 110, 44, 'Chống sét', 'lan truyền (SPD)'); L([(455, 58), (455, 78)], GN); sh.text(X(455), Y(94), 'về thanh PE', 1.8, 'c', col=GN)
    L([(220, 58), (220, 108)], w=.6); L([(80, 108), (440, 108)], w=.6)
    for x in (80, 440, 200, 274, 346): L([(x, 108), (x, 126)], w=.6)
    B(8, 126, 150, 46, 'RCCB 1', '2P 63A 30mA', LBLU); B(168, 126, 64, 46, 'RCBO', '10A', LBLU); B(240, 126, 66, 46, 'RCBO', '16A', LBLU)
    B(313, 126, 66, 46, 'RCBO', '25A', LBLU); B(388, 126, 126, 46, 'RCCB 2', '2P 63A 30mA', LBLU)
    L([(80, 172), (80, 188)]); L([(26, 188), (140, 188)])
    for x in (26, 64, 102, 140): L([(x, 188), (x, 206)])
    B(9, 206, 34, 46, '10A'); B(47, 206, 34, 46, '16A'); B(85, 206, 34, 46, '16A'); B(123, 206, 34, 46, '16A', '', ORG)
    L([(440, 172), (440, 188)]); L([(406, 188), (474, 188)]); L([(406, 188), (406, 206)]); L([(474, 188), (474, 206)])
    B(382, 206, 48, 46, '20A'); B(450, 206, 48, 46, '16A')
    for x, c in [(26, 'C1'), (64, 'C2'), (102, 'C3'), (140, 'C5'), (200, 'C4'), (273, 'R2'), (346, 'R4'), (406, 'R3'), (474, 'R5')]:
        y = 172 if c in ('R2', 'R4', 'C4') else 252
        L([(x, y), (x, 282)], CC[c], .8); TG(x, 282, c)
    L([(237, 108), (237, 320)], w=.6); L([(237, 320), (310, 320)], w=.6); L([(237, 320), (237, 330)], w=.6); L([(310, 320), (310, 330)], w=.6)
    for x, c, amp in [(237, 'R6', '16A'), (310, 'R1', '25A')]:
        B(x - 34, 330, 68, 46, 'RCBO', amp, ORG); L([(x, 376), (x, 392)], CC[c], .8); TG(x, 392, c, 40)
    sh.text(X(10), Y(446), 'Dây N về đâu', 2.3, bold=True)
    for x, t, u in [(10, 'Thanh N1', 'C1, C2, C3, C5'), (185, 'Vào thẳng RCBO', 'C4, R2, R4, R6, R1'), (360, 'Thanh N2', 'R3, R5')]:
        sh.rect(X(x), Y(484), X(x + 150), Y(458), fill=(.12, .44, .72), edge=None); sh.text(X(x + 75), Y(476), t, 2.0, 'c', bold=True, col=(1, 1, 1))
        sh.text(X(x + 75), Y(502), u, 1.9, 'c')
    sh.rect(X(10), Y(554), X(510), Y(526), fill=GN, edge=None); sh.text(X(260), Y(545), 'Thanh PE: mọi mạch, vỏ tủ, ống kim loại', 2.1, 'c', bold=True, col=(1, 1, 1))
    L([(260, 554), (260, 586)], GN, .8); L([(225, 586), (295, 586)], GN, .6); L([(238, 595), (282, 595)], GN, .6); L([(250, 604), (270, 604)], GN, .6)
    sh.text(X(305), Y(592), '1 cọc đồng Ø16 × 2,4m (đo ≤ 4Ω theo TCVN 4756:1989, không đạt thì đóng thêm cọc)', 1.9)
    sh.rect(X(8), Y(650), X(30), Y(636), fill=ORG, edge=BLK, lw=.2); sh.text(X(36), Y(648), 'Nền cam: gắn thêm đợt sau (C5 máy lạnh 2; R6, R1 bếp lớn GĐ4). Đợt 1 dùng 18/24 module, đủ bộ 23/24.', 1.8)
    view_title(sh, 30, 280, 'SƠ ĐỒ NGUYÊN LÝ TỦ ĐIỆN 24 MODULE (đợt 1 + đợt sau)', '–')
    x0 = 200
    sh.text(x0, 281, 'BẢNG MẠCH (trang Tự làm điện, bảng MC)', 2.4, bold=True)
    rows = [[m[0], m[1], m[2], m[3], 'đợt 1' if m[4] == 1 else 'đợt sau', m[5] if len(m) > 5 else ''] for m in MC]
    y = table(sh, x0, 277, [('Mạch', 12), ('Cấp cho', 60), ('Bảo vệ', 38), ('Dây', 17), ('Đợt', 14), ('Đợt sau đổi gì', 62)], rows, 1.6, 3.6)
    notes(sh, x0, y - 6, 'GHI CHÚ', [
        'Đọc số công tơ trước: loại 10(40)A thì CB tổng dùng 40A hoặc xin điện lực nâng công tơ rồi mới lắp 63A, nhất là trước khi dùng bếp từ. Cáp từ công tơ CVV 2×16 đủ cho 63A.',
        'Mỗi RCCB có thanh N riêng (N1, N2). Mạch qua RCBO thì N về thẳng RCBO đó; đấu N nhầm thanh là RCCB nhảy vô cớ. Cầu đầu vào RCCB dùng dây 16mm² hoặc thanh lược đúng loại.',
        'R4 máy nước nóng 4.500W (~20A): RCBO 25A 30mA, dây 4mm², công tắc 2 cực 32A có đèn (K8) ngoài cửa WC, hộp đấu kín nước H1.',
        'R1 bếp từ (đợt sau): chọn loại chỉnh được giới hạn dưới 5.500W cho RCBO 25A. R6: không bật ấm, lò vi sóng, nồi chiên cùng lúc.',
        'C4 tủ mạng đi riêng qua RCBO 10A để RCCB nhảy thì mạng, camera vẫn chạy; ổ O11 cấp cho UPS.',
        'Thử trước khi đóng tủ: đo cách điện từng mạch (tháo chống sét, đèn ra trước), đo điện trở tiếp địa, bấm nút TEST mọi RCCB, RCBO phải ngắt ngay. Lặp lại nút TEST mỗi tháng.',
        'Tủ âm tường 24 module, 2 thanh N + 1 thanh PE, trong lab cạnh cửa trước (E-01); 11 ống trên tủ chia 2 rãnh hai bên, mỗi rãnh rộng ≤18cm. Dán nhãn tên mạch dưới từng CB.',
        'Cắt điện từ công tơ trước khi đấu đầu vào CB tổng: phía trên CB tổng vẫn có điện.',
    ], 100, 1.75, 1.4, 2.2)


# ------------------------------------------------------------------ N-01 MAT BANG CAP THOAT NUOC
MAIN = [(12.25, 18.17), (8.4, 18.17), (7.3, 17.6), (7.3, 4.95), (7.95, 4.3), (8.3, 4.3)]
FRONT = [(12.55, 15.47), (7.7, 15.47), (7.3, 15.2)]
OUTL = [(9, 1.7), (9, 1.5), (2.2, 1.5), (1.65, 2.1), (1.65, 8.2)]
CAP = [(15.9, 20.1), (14.6, 18.8), (7.85, 18.8), (7.62, 18.5), (7.62, 15.12), (11.3, 15.12), (11.3, 15.42)]
CAPB = [[(12.25, 18.8), (12.25, 18.42)], [(11.9, 18.8), (11.9, 18.42)], [(8.22, 18.8), (8.22, 16.7)], [(7.62, 15.12), (7.62, 9.45), (7.85, 9.45)]]  # nhanh cuoi: san nuoc hong trai (02/01/2027)
WC2C = [(11.3, 15.12), (13.3, 15.12), (13.3, 15.45)]
INV = [((12.25, 18.17), .31, 'Đầu ống chính, cạnh máy giặt', 'ống đứng máy giặt Ø60 cao 0,8m, bẫy mùi'),
       ((9.2, 18.17), .25, 'Dưới sàn WC (+0,5)', 'bồn cầu vào bằng chếch Y'),
       ((7.3, 17.6), .22, 'Góc sau hông trái', 'nắp thăm, thông hơi Ø60 lên khỏi mái 0,5m'),
       ((7.3, 15.2), .20, 'Nhánh trước nhập vào', 'nhánh Ø90 dài ~5,3m, dốc 1,5%'),
       ((12.55, 15.47), .28, 'Đầu chờ WC 2', 'bịt nút; sàn WC 2 sau này +0,50'),
       ((11.3, 15.47), .34, 'Dưới chậu bếp tạm', 'bẫy mỡ kê 20cm, miệng ra cao hơn số này'),
       ((8.3, 4.3), .02, 'Vào hầm (sân trước)', 'ống chính ~19m, dốc 1,5%'),
       ((9.0, 1.7), -.05, 'Ra khỏi hầm', 'cao hơn triều cao nhất ~0,25m'),
       ((1.65, 2.1), -.15, 'Bãi thấm', 'đáy lớp đá −0,30; chốt sau khi thử thấm')]


def valve(v, a, b):
    X, Y = v.P(a, b); s = .9
    v.sh.poly([(X - s, Y - s), (X + s, Y + s), (X + s, Y - s), (X - s, Y + s)], fill=WBL, edge=WBL, lw=.2, layer='NUOC')


INSET = (7.0, 14.7, 14.8, 19.35)  # khung phong to WC + khu giat (a0, a1, b0, b1)


def clip(pts, R):
    """cat polyline theo hinh chu nhat R=(a0,a1,b0,b1) (Liang-Barsky) -> list cac doan lien"""
    if R is None: return [list(pts)]
    a0, a1, b0, b1 = R; out, cur = [], []
    for p, q in zip(pts, pts[1:]):
        t0, t1, dx, dy, ok = 0, 1, q[0] - p[0], q[1] - p[1], True
        for pp, qq in ((-dx, p[0] - a0), (dx, a1 - p[0]), (-dy, p[1] - b0), (dy, b1 - p[1])):
            if pp == 0:
                if qq < 0: ok = False
            elif pp < 0: t0 = max(t0, qq / pp)
            else: t1 = min(t1, qq / pp)
        if not ok or t0 > t1:
            if cur: out.append(cur); cur = []
            continue
        s, e = (p[0] + t0 * dx, p[1] + t0 * dy), (p[0] + t1 * dx, p[1] + t1 * dy)
        if cur and hypot(cur[-1][0] - s[0], cur[-1][1] - s[1]) < 1e-9: cur.append(e)
        else:
            if cur: out.append(cur)
            cur = [s, e]
    if cur: out.append(cur)
    return out


assert clip([(0, 0), (10, 0)], (2, 5, -1, 1)) == [[(2, 0), (5, 0)]] and clip([(0, 5), (1, 5)], (2, 5, -1, 1)) == []


def pipes(v, R=None, k=1):
    L = lambda pts, lw, col, dash=None, lay='ONG': [v.line(c, lw * k, col, dash, lay) for c in clip(pts, R)]
    L(MAIN, .9, BRN); L(FRONT, .9, BRN); L(OUTL, .6, BRN, [2, 1])
    L([(8.75, 16), (7.3, 15.8)], .5, BRN2); L([(7.15, 9.3), (7.3, 9.45)], .5, BRN2)
    for p in [(11.9, 18.42), (12.64, 18.3)]: L([p, (p[0], 18.17)], .5, BRN2)
    v.circle(12.55, 15.47, .12 / k, fill=RED, edge=RED)
    L([WELL, WTANK], .5, WBL, [2, .8], 'NUOC'); L(CAP, .6, WBL, None, 'NUOC')
    for b in CAPB: L(b, .4, WBL, None, 'NUOC')
    L([(8.22, 16.7), (8.22, 16.1)], .5, RED, None, 'NUOC'); L(WC2C, .4, WBL, [1.2, .6], 'NUOC')
    for p in [(11.3, 15.42), (12.25, 18.42), (11.9, 18.42), (8.22, 16.9), (13.3, 15.45), (15.2, 19.4), (7.62, 14.7)]:
        if R is None or (R[0] <= p[0] <= R[1] and R[2] <= p[1] <= R[3]): valve(v, *p)
    for p in [(7.3, 17.6)]:
        X, Y = v.P(*p); v.sh.rect(X - 1.1, Y - 1.1, X + 1.1, Y + 1.1, fill=(1, 1, 1), edge=BRN, lw=.3); v.sh.text(X - 1.6, Y - .6, 'NT', 1.4, 'r', col=BRN)
    v.circle(7.3, 17.6, .06 / k, fill=BLK, edge=BLK)


def inset(sh):
    import copy
    a0, a1, b0, b1 = R = INSET
    v = View(sh, 250, 70, 50, a0, b0)
    ws = []
    for w in WALLS:
        lo, hi, tlo, thi = (a0, a1, b0, b1) if w['ax'] == 'x' else (b0, b1, a0, a1)
        s0, s1 = max(w['s0'], lo), min(w['s1'], hi)
        if w['t1'] < tlo or w['t0'] > thi or s1 <= s0: continue
        w2 = copy.deepcopy(w); w2['s0'], w2['s1'] = s0, s1; w2['ops'] = [o for o in w['ops'] if s0 <= o[0] and o[1] <= s1]; ws.append(w2)
    plan_walls(v, ws, tags=False, cols=[c for c in COLS if a0 <= c[0] <= a1 and b0 <= c[1] <= b1])
    furn_plan(v, [f for f in FURN if a0 <= f[0] and f[1] <= a1 and b0 <= f[2] and f[3] <= b1], col=LGRY)
    steps_plan(v); pipes(v, R, 1.3)
    for i, (p, z, _, _) in enumerate(INV[:6]):
        v.circle(p[0], p[1], .06, fill=(1, 1, 1), edge=BRN, lw=.3)
        dx, dy, an = [(.75, -.12, 'l'), (.3, -.27, 'c'), (-.15, .12, 'r'), (-.15, -.12, 'r'), (.18, -.25, 'l'), (0, -.25, 'c')][i]
        v.text(p[0] + dx, p[1] + dy, f'{i + 1}) đáy {sz(z)}', 1.5, anc=an, col=BRN, bold=True)
    for t, a, b, col in [('Ø90 chính, dốc 1,5%', 10.6, 17.98, BRN), ('Ø90 nhánh trước trong nền WC 1', 9.0, 15.3, BRN), ('Chờ WC 2, bịt nút', 12.75, 15.62, RED),
                         ('Ø60 phễu tắm', 9.5, 15.62, BRN2), ('Ø60 lavabo', 11.55, 17.75, BRN2), ('Ø60 máy giặt', 13.0, 17.75, BRN2),
                         ('Ø21 chờ WC 2 (tê + van + bịt)', 13.25, 14.93, WBL), ('Ø27 chôn sau nhà', 10.6, 19.0, WBL), ('Nóng', 8.35, 16.25, RED), ('Thông hơi Ø60 lên mái', 7.15, 17.95, BLK)]:
        v.text(a, b, t, 1.4, anc='r' if t.startswith(('Thông', 'Ø21')) else ('l' if a > 12.6 else 'c'), col=col)
    v.text(7.95, 17.0, 'Ø27 lên +0,7', 1.3, anc='c', rot=90, col=WBL)
    view_title(sh, 250, 163, 'PHÓNG TO WC 1 – KHU GIẶT – BẾP TẠM', '1:50')


def sheet_water(sh):
    v = View(sh, 30, 20, 100, 0.5, -1.0)
    plan_walls(v, tags=False)
    a0, a1, b0, b1 = TANK
    v.rect(a0, b0, a1, b1, fill=(.93, .9, .85), edge=BRN, lw=.4, layer='HAM')
    for bb in (HAM['vach'][0][0], HAM['vach'][1][0]): v.line([(a0 + .2, bb), (a1 - .2, bb)], .3, BRN, None, 'HAM')
    v.text(a1 + .15, 3.9, 'Hầm xây 3 ngăn ~3m³', 1.5, va='m'); v.text(a1 + .15, 3.5, '(N-02)', 1.4, va='m', col=GRY)
    a0, a1, b0, b1 = SOAK
    v.rect(a0, b0, a1, b1, fill=(.93, .9, .85), edge=BRN, lw=.3, dash=[1.5, 1], layer='HAM'); v.text(2.6, 6.6, 'Bãi thấm', 1.6); v.text(2.6, 6.1, 'chốt sau', 1.4, col=GRY); v.text(2.6, 5.65, 'khi thử thấm', 1.4, col=GRY)
    v.poly([(5.9, 5), (8.7, 5), (8.7, 6.15), (5.9, 6.15)], fill=(.98, .85, .7), edge=(.7, .37, .02), lw=.3); v.text(5.8, 5.5, 'Bục qua ống', 1.4, anc='r', col=(.55, .28, 0))
    v.rect(6.85, 8.8, 7.95, 10.2, fill=(.73, .85, .84), edge=(.18, .43, .42), lw=.3); v.text(6.7, 9.7, 'Sàn nước +0,27', 1.4, anc='r', col=(.12, .33, .32)); v.text(6.7, 9.2, '(khuất sau vách gỗ)', 1.2, anc='r', col=GRY)
    pipes(v)
    for p in [(7.3, 4.95)]:
        X, Y = v.P(*p); sh.rect(X - 1.1, Y - 1.1, X + 1.1, Y + 1.1, fill=(1, 1, 1), edge=BRN, lw=.3); sh.text(X - 1.6, Y - .6, 'NT', 1.4, 'r', col=BRN)
    v.text(7.1, 12.9, 'Ø90 đi nổi sát chân tường, dốc 1,5% →', 1.5, anc='c', rot=90, col=BRN)
    v.text(5.2, 1.2, 'Ø90 ra bãi thấm (tạm dừng, xem N-02)', 1.4, anc='c', col=BRN)
    for i, (p, z, _, _) in enumerate(INV):
        v.circle(p[0], p[1], .09, fill=(1, 1, 1), edge=BRN, lw=.3)
        if i in (0, 1, 4, 5): continue  # xem khung phong to
        dx, dy, an = {2: (-.2, .15, 'r'), 3: (-.2, -.1, 'r'), 6: (.3, .05, 'l'), 7: (.2, -.5, 'l'), 8: (.2, -.35, 'l')}[i]
        v.text(p[0] + dx, p[1] + dy, f'{i + 1}) đáy {sz(z)}', 1.4, anc=an, col=BRN, bold=True)
    v.rect(*INSET[0::2], *INSET[1::2], edge=GRY, lw=.25, dash=[2, 1]); v.text(INSET[0] + .1, INSET[2] - .3, 'xem khung phóng to 1:50', 1.3, col=GRY)
    v.circle(*WELL, .35, fill=(1, 1, 1), edge=WBL, lw=.4); v.text(WELL[0] - .5, WELL[1] + .35, 'Giếng khoan + bơm (O15)', 1.5, anc='r', col=WBL)
    v.circle(*WTANK, .55, fill=(.86, .93, .95), edge=WBL, lw=.4); v.text(WTANK[0] + .7, WTANK[1] + .1, 'Bồn 1.000L trên bệ 0,5m', 1.5, col=WBL); v.text(WTANK[0] + .7, WTANK[1] - .35, '+ bơm tăng áp (O14)', 1.4, col=WBL)
    v.text(13.9, 20.2, 'Ø27 chôn sâu 0,3m', 1.4, anc='c', col=WBL)
    v.circle(7.67, 18.72, .1, fill=(1, 1, 1), edge=GRY, lw=.3); v.line([(7.67, 18.72), (7.3, 19.6)], .3, GRY, [1, .6]); v.text(7.2, 19.75, 'Ống xuống mưa Ø90 → vườn sau (không vào hầm)', 1.3, anc='r', col=GRY)
    v.line([(0.5, -.3), (21, -.3)], .3); v.text(16, -.85, 'LỘ (mặt lộ +0,70)', 1.6, anc='c', bold=True)
    for t, a, b in [('NHÀ CHÍNH', 16.0, 12.9), ('NHÀ PHỤ (GĐ4)', 11.0, 11.5)]: v.text(a, b, t, 1.6, anc='c', col=GRY)
    inset(sh)
    # chu giai
    x, y = 32, 266; sh.text(x, y + 3.5, 'KÝ HIỆU', 2.2, bold=True)
    for col, w, d, t in [(WBL, .6, None, 'Nước cấp uPVC Ø27 / nhánh Ø21'), (RED, .5, None, 'Nước nóng từ máy 4,5kW'), (BRN, .9, None, 'Thoát Ø90 (dốc 1,5%)'),
                         (BRN2, .5, None, 'Nhánh Ø60'), (BRN, .6, [2, 1], 'Chờ chốt (bãi thấm)')]:
        y -= 3.6; sh.line([(x, y + .6), (x + 7, y + .6)], w, col, d); sh.text(x + 9, y, t, 1.6)
    y -= 3.6; X, Y = x + 3.5, y + .6; sh.poly([(X - .9, Y - .9), (X + .9, Y + .9), (X + .9, Y - .9), (X - .9, Y + .9)], fill=WBL, edge=WBL); sh.text(x + 9, y, 'Van khoá', 1.6)
    y -= 3.6; sh.rect(x + 2.4, y - .5, x + 4.6, y + 1.7, edge=BRN, lw=.3); sh.text(x + 9, y, 'NT: nắp thăm / tê kiểm tra', 1.6)
    view_title(sh, 30, 280, 'MẶT BẰNG CẤP – THOÁT NƯỚC (đợt 1)', '1:100')
    # bang
    x0 = 244
    sh.text(x0, 281, 'CAO ĐỘ ĐÁY ỐNG THOÁT (so với nền nhà ±0)', 2.4, bold=True)
    y = table(sh, x0, 277, [('#', 6), ('Điểm', 48), ('Đáy', 14), ('Ghi chú', 96)], [[f'{i + 1}', n, sz(z), g] for i, (p, z, n, g) in enumerate(INV)], 1.6, 3.6)
    Lm = seg(MAIN); Lf = seg(FRONT); Lo = seg(OUTL); Lc = seg(CAP) + seg([WELL, WTANK]); Lb = sum(seg(b) for b in CAPB) + seg(WC2C)
    assert 18 < Lm < 20 and 5 < Lf < 6, 'tuyen ong doi, kiem lai bang cao do'
    sh.text(x0, y - 6, 'ỐNG CHÍNH (đo theo tuyến vẽ, chưa cộng 10% hao hụt)', 2.4, bold=True)
    rows = [['Thoát uPVC Ø90', f'{vn(Lm, 1)} + {vn(Lf, 1)} m', 'ống chính + nhánh trước; chếch 45° + Y, không dùng cút vuông'],
            ['Ra bãi thấm Ø90', f'{vn(Lo, 1)} m', 'chưa mua tới khi thử thấm đạt (N-02)'],
            ['Nhánh uPVC Ø60', '≈ 4 m', 'phễu tắm, lavabo, máy giặt, chậu bếp tạm; thông hơi Ø60 ≈ 4,5m'],
            ['Cấp uPVC Ø27', f'{vn(Lc, 1)} m', 'giếng → bồn → vòng hông trái → vách trước; luôn cao hơn ống thoát'],
            ['Cấp Ø21 nhánh', f'{vn(Lb, 1)} m', 'máy giặt, lavabo, WC, chờ WC 2; 6 van khoá'],
            ['Nóng PPR Ø20', '≈ 0,6 m', 'từ máy nước nóng xuống sen tắm']]
    y = table(sh, x0, y - 10, [('Loại', 30), ('Dài', 24), ('Ghi chú', 110)], rows, 1.6, 3.6)
    notes(sh, x0, y - 6, 'GHI CHÚ', [
        'Tuyến ống, cao độ theo trang Nước (nuoc.html). Ống chính bắt đầu cạnh máy giặt, đi sát vách sau dưới lavabo vào nền WC: không ống nào nằm dưới máy giặt hay giữa lối đi.',
        'Nhánh Ø90 sát vách trước đặt trong nền WC 1 trước khi lấp cát: nhận chậu bếp tạm + chờ WC 2 (chấm đỏ). Chi tiết WC, khu giặt: KT-11.',
        'Khu giặt nền ±0 thấp hơn ống chính nên không làm phễu sàn: khay hứng dưới máy giặt.',
        'Bồn 1.000L đặt a15,35–16,45 để không che W3 (KT-16). Thứ tự: đo giếng, bơm thử, xét nghiệm nước → lắp bơm + bồn + vòi tạm → mới xây WC.',
        'Thử kín ống thoát: bịt đầu, đổ đầy nước giữ 24 giờ không tụt trước khi lấp. Thử áp ống cấp bằng bơm tăng áp, xem rò ở từng mối.',
        'Nước mưa đi riêng ra vườn/ao, không đổ vào hầm.',
    ], 92, 1.75, 1.4, 2.2)


# ------------------------------------------------------------------ N-02 HAM TU HOAI + TRAC DOC
def sheet_septic(sh):
    H = HAM
    v = View(sh, 50, 184, 30, 0.9, -2.0)
    v.poly([(H['b0'] - .6, -.05), (H['b0'] - .05, -.05), (H['b0'] - .05, H['zn']), (H['b1'] + .05, H['zn']), (H['b1'] + .05, -.05), (H['b1'] + .7, -.05)], fill=None, edge=BLK, lw=.35)
    ham_long(v, det=True)
    v.dim_chain([H['b0'], H['b0'] + .2, 2.4, 2.5, 3.1, 3.2, H['b1'] - .2, H['b1']], -1.75, True, -1)
    v.dim_chain([H['zd'], H['zl'], H['zw'], H['zt'], H['zn']], .75, False, 1)
    for x, z, t, tx, tz in [(4.6, -.4, ['Tường gạch thẻ đặc 200, vữa M75,', 'trát 2 mặt + chống thấm 2 lớp'], 5.15, -.8),
                            (3.0, -1.45, ['Đáy BTCT 150, thép D10 a150 2 lớp,', 'bê tông lót đá 4×6 dày 100'], 5.15, -1.55),
                            (3.6, .3, ['Nắp BTCT 80, 3 lỗ thăm 500×500', 'nắp kín, gioăng cao su'], 4.0, .62),
                            (4.35, -.2, 'Tê vào ngập 40cm', 5.15, -.52),
                            (1.95, -.2, 'Tê ra ngập 20cm', 1.6, .5),
                            (3.15, -.55, 'Vách 100, lỗ 150×150', 1.6, -.45),
                            (2.2, -.8, ['Đan BT 50 có lỗ, cách', 'đáy 30 + đá 1×2 dày 60'], 1.6, -1.05)]:
        callout(v, x, z, t, tx, tz, 1.6)
    v.text(H['b1'] + .65, H['zin'] + .12, 'Ø90 vào +0,02', 1.5, col=BRN); v.text(H['b0'] - .45, H['zout'] + .12, 'Ra −0,05', 1.5, anc='c', col=BRN)
    view_title(sh, 38, 281, 'MẶT CẮT DỌC HẦM TỰ HOẠI 3 NGĂN', '1:30')
    # mat bang ham (truc ngang = b nhu mat cat, truc dung = a)
    p = View(sh, 50, 95, 30, 0.9, 8.0)
    a0, a1 = TANK[0], TANK[1]; b0, b1, t = H['b0'], H['b1'], H['t']
    p.rect(b0, a0, b1, a1, fill=(1, 1, 1), edge=BLK, lw=.45, layer='HAM'); p.hatch(b0, a0, b1, a1, sp=.9)
    p.rect(b0 + t, a0 + t, b1 - t, a1 - t, fill=(.86, .92, .95), edge=BLK, lw=.35, layer='HAM')
    for x0, x1 in H['vach']: p.rect(x0, a0 + t, x1, a1 - t, fill=(1, 1, 1), edge=BLK, lw=.3, layer='HAM')
    for c, n in ((3.85, '1. Chứa'), (2.8, '2. Lắng'), (2.15, '3. Lọc')):
        p.rect(c - .25, 8.75, c + .25, 9.25, edge=BLK, lw=.3, dash=[1, .6]); p.text(c, 9.35, n, 1.5, anc='c')
    p.line([(b1 + .6, 9.0), (b1 - .35, 9.0)], 1.2, BRN, None, 'ONG'); p.line([(b0 - .6, 9.0), (b0 + .35, 9.0)], 1.2, BRN, None, 'ONG')
    p.dim_chain([b0, b1], a0 - .25, True, -1); p.dim_chain([a0, a1], b0 - .35, False, 1)
    p.text((b0 + b1) / 2, a0 - .6, 'Nắp thăm nét đứt; nắp +0,33 nhô ~0,38 trên sân −0,05 (chỉ cửa đi bộ, không xe lên)', 1.5, anc='c')
    view_title(sh, 38, 163, 'MẶT BẰNG HẦM (dưới nắp)', '1:30')
    # canh bao
    sh.rect(30, 16, 238, 52, fill=(1, .93, .93), edge=RED, lw=.5)
    notes(sh, 33, 48, 'TẠM DỪNG ĐÀO HẦM, LÀM BÃI THẤM (27/12/2026)', [
        'Chủ nhà báo triều cường lên gần mé nền nhà. Đo lại mực triều cao nhất (vạch trên cột, hỏi hàng xóm) và làm hố thử thấm ngay mùa mưa, rồi mới chốt cao độ đáy hầm, bãi thấm và mua vật tư.',
        'Nếu triều cao hơn −0,30: nâng cả tuyến ống + nắp hầm, hoặc ống ra bãi thấm thay bằng ụ thấm đắp nổi, giữ ống tràn ra mương có van một chiều.',
        'Chống nổi: hầm rỗng ~7 tấn (đáy 15cm, tường 20cm, nắp 8cm) so với lực đẩy nổi ~5–6 tấn khi nước ngập ngang sân; hút bùn xong phải châm nước ngay, không để hầm rỗng mùa triều.',
    ], 118, 1.75, 1.4, 2.4, RED)
    # bang thong so
    x0 = 246
    sh.text(x0, 281, 'THÔNG SỐ HẦM (chốt 27/12/2026, chủ nhà bỏ bồn composite 02/01/2027)', 2.2, bold=True)
    inner = (TANK[1] - TANK[0] - 2 * t) * (b1 - b0 - 2 * t - .2) * (H['zw'] - H['zl'])
    assert 3.0 < inner < 3.3, inner
    rows = [['Kích thước ngoài', '1,4 × 3,0m, đáy bê tông rộng hơn 0,1m mỗi bên'], ['Lòng hầm', '1,0 × 2,6m (trừ 2 vách)'],
            ['Ngăn 1 / 2 / 3', 'chứa 1,3m · lắng 0,6m · lọc 0,5m'], ['Cao độ', f'đáy lòng {sz(H["zl"])}, mặt nước {sz(H["zw"])}, đỉnh tường {sz(H["zt"])}, nắp {sz(H["zn"])}'],
            ['Thể tích nước', f'≈ {vn(inner, 1)} m³ (đủ 5–6 người, hút bùn 3–5 năm/lần)'], ['Tường', 'gạch thẻ đặc 200, vữa M75, trát 2 mặt, chống thấm 2 lớp trong'],
            ['Đáy', 'BTCT 150 đá 1×2 M250, D10 a150; lót đá 4×6 dày 100'], ['Nắp', 'BTCT 80, D8 a150, 3 lỗ thăm 500×500 có nắp kín'],
            ['Vị trí', 'a 8,3–9,7; b 1,7–4,7 (sân trước bếp), cách giếng ≈15,2m'], ['Hầm cũ', 'hút sạch, rắc vôi, lấp cát, đậy BT (KT-02)']]
    y = table(sh, x0, 277, [('Hạng mục', 30), ('Thông số', 132)], rows, 1.6, 3.6)
    # trac doc ong thoat chinh
    ch = [0]
    for q0, q1 in zip(MAIN, MAIN[1:]): ch.append(ch[-1] + hypot(q1[0] - q0[0], q1[1] - q0[1]))
    Lm = ch[-1]; Lo = seg(OUTL)
    pts = [(0, .31), (ch[1] - .6, .25), (ch[2], .22), (ch[2] + 2.4, .20), (Lm, .02), (Lm + 3.0, -.05), (Lm + 3.0 + Lo * .12, -.15)]
    X = lambda s: x0 + 4 + s * 128 / (Lm + 3.0 + Lo * .12 + 1)
    Z = lambda z: y - 50 + (z + .35) * 45
    sh.text(x0, y - 7, 'TRẮC DỌC ỐNG THOÁT CHÍNH (ngang 1:200 · đứng 1:20)', 2.2, bold=True)
    for z, t, col in [(0, '±0 nền nhà', GRY), (-.05, '−0,05 sân', GRY), (-.3, '−0,30 triều cao', BLU)]:
        sh.line([(X(0), Z(z)), (X(Lm + 3.0 + Lo * .12), Z(z))], .15, col, [1.5, 1]); sh.text(X(Lm + 3.0 + Lo * .12) + 1, Z(z) - (1.6 if z == -.05 else .2), t, 1.4, col=col)
    sh.line([(X(s), Z(z)) for s, z in pts[:5]], .8, BRN); sh.line([(X(s), Z(z)) for s, z in pts[5:]], .8, BRN, [2, 1])
    sh.rect(X(Lm), Z(-.35), X(Lm + 3.0), Z(.33), fill=(.93, .9, .85), edge=BRN, lw=.3); sh.text(X(Lm + 1.5), Z(.15), 'hầm', 1.4, 'c')
    for i, (s, z) in enumerate(pts):
        sh.circle(X(s), Z(z), .5, fill=(1, 1, 1), edge=BRN, lw=.3)
        sh.text(X(s), Z(z) + (1.2 if i % 2 == 0 else -2.8), sz(z), 1.4, 'c', col=BRN, bold=True)
    for s, t in [(0, 'máy giặt'), (ch[2], 'góc sau'), (ch[2] + 2.4, 'nhánh trước'), (Lm, 'vào hầm')]:
        sh.text(X(s), Z(-.35) - 3, t, 1.3, 'c', col=GRY)
    sh.text(X(Lm / 2), Z(.3), f'Ø90 dài ≈{vn(Lm, 1)}m, dốc 1,5%', 1.5, 'c', col=BRN)
    notes(sh, x0, Z(-.35) - 9, 'GHI CHÚ', [
        'Hình hầm, vách, lỗ, tê theo trang Nước (#ham) và Gói tối thiểu. Đổ đáy, xây tường trong 1 đợt nước ròng; bơm hố móng liên tục.',
        'Ngâm thử nước 24 giờ trước khi lấp; tường thấm thì trát lại trước khi dùng.',
        'Ống ra bãi thấm (nét đứt) chưa thi công tới khi thử thấm đạt.',
    ], 95, 1.7, 1.4, 2.2)


# ------------------------------------------------------------------ M-01 MANG + CAMERA
def net_sym(v, n, col, label=True):
    X, Y = v.P(n[1], n[2]); sh = v.sh; c = n[0][0]
    fill = col if n[7] == 1 else (1, 1, 1)
    if c == 'W':
        sh.circle(X, Y, 1.5, fill=fill, edge=col, lw=.3)
        for r in (2.2, 3.0): sh.arc(X, Y, r, 30, 150, lw=.25, col=col)
    elif c == 'M':
        sh.rect(X - 1.6, Y - 1, X + 1.2, Y + 1, fill=fill, edge=col, lw=.3); sh.poly([(X + 1.2, Y), (X + 2.2, Y + .9), (X + 2.2, Y - .9)], fill=fill, edge=col, lw=.3)
    else:
        sh.poly([(X - 1.5, Y - 1.2), (X + 1.5, Y - 1.2), (X, Y + 1.4)], fill=fill, edge=col, lw=.3)
    if label: sh.text(X, Y + 3.2, n[0], 1.6, 'c', bold=True, col=col)


def sheet_net(sh):
    v = _plan(sh)
    col = CC['M']
    VR = (6.5, 21, 1.6, 21)  # vung ve cua mat bang; M3 o cong nam ngoai
    for n in HT['N']:
        for c in clip(n[8], VR): v.line(c, .4, col, None if n[7] == 1 else [1.6, .9], 'MANG')
    for n in HT['N']:
        if n[2] >= VR[2]: net_sym(v, n, col)
    X, Y = v.P(*HT['TU']); sh.rect(X - 2, Y - 1.5, X + 2, Y + 1.5, fill=col, edge=BLK, lw=.2); v.text(HT['TU'][0] - .2, HT['TU'][1] - .45, 'Tủ mạng (TU)', 1.5, anc='r', bold=True, col=col)
    v.text(12.9, 1.9, '↓ M3 camera cổng: ống HDPE Ø32 ngầm', 1.4, anc='c', col=col)
    view_title(sh, 30, 280, 'MẶT BẰNG MẠNG – WIFI – CAMERA', '1:75')
    # ky hieu
    x, y = 32, 56; sh.text(x, y, 'KÝ HIỆU', 2.2, bold=True)
    for c, t in [('W', 'Wifi (Xiaomi BE6500, chế độ AP)'), ('N', 'Mặt mạng 2 cổng RJ45 Cat6'), ('M', 'Camera (đợt sau, chỉ kéo sẵn cáp)')]:
        y -= 5; net_sym(View(sh, x + 3, y + 1, 1000), [c, 0, 0, 0, 0, 0, 0, 1, []], col, False); sh.text(x + 8, y, t, 1.6)
    y -= 5; sh.line([(x, y + .6), (x + 6, y + .6)], .4, col); sh.text(x + 8, y, 'Ống Ø20 riêng mỗi điểm, làm đợt 1', 1.6)
    y -= 4.5; sh.line([(x, y + .6), (x + 6, y + .6)], .4, col, [1.6, .9]); sh.text(x + 8, y, 'Kéo cáp cùng đợt nhà phụ / camera', 1.6)
    # bang cap
    x0 = 198
    sh.text(x0, 281, 'BẢNG ĐIỂM MẠNG, CHIỀU DÀI CÁP (1,8m lên tủ + tuyến + thả xuống + 2m dư)', 2.2, bold=True)
    so = lambda n: 1 if n[0] in ('N2', 'N3') else n[6]  # = so() trong mang.html
    cap = lambda n: 1.8 + seg(n[8]) + max(0, 3.45 - n[3]) + 2 if n[8] else 0  # = HT.capDai
    rows = [[n[0], n[4], n[5], sz(n[3]), so(n) or 'dây nhảy', 'đợt 1' if n[7] == 1 else 'đợt sau', vn(cap(n), 1) if n[8] else '–', vn(cap(n) * so(n), 1) if n[8] else '–'] for n in HT['N']]
    tot = sum(cap(n) * so(n) for n in HT['N']); t1 = sum(cap(n) * so(n) for n in HT['N'] if n[7] == 1) * 1.05
    assert 0 < t1 < 80, t1
    y = table(sh, x0, 277, [('Mã', 9), ('Vị trí', 44), ('Thiết bị', 60), ('Cao', 11), ('Sợi', 13), ('Đợt', 14), ('1 sợi m', 14), ('Tổng m', 14)], rows, 1.5, 3.3)
    sh.text(x0, y - 4, f'Tổng cáp Cat6 ≈ {vn(tot, 0)}m; đợt 1 ≈ {vn(t1, 0)}m kể cả 5% hao hụt (cuộn 80m đang có vừa đủ, đo lại trước khi cắt).', 1.7, bold=True)
    # so do khoi
    yb = y - 14; sh.text(x0, yb + 4, 'SƠ ĐỒ KẾT NỐI (trang Mạng)', 2.2, bold=True)
    def bx(x, y, w, t, u='', f=(1, 1, 1)):
        sh.rect(x, y - 7, x + w, y, fill=f, edge=BLK, lw=.3); sh.text(x + w / 2, y - 3.2, t, 1.7, 'c', bold=True)
        if u: sh.text(x + w / 2, y - 6.0, u, 1.35, 'c', col=GRY)
    yb -= 2
    bx(x0, yb, 30, 'ONT', 'modem cáp quang', PINK); bx(x0 + 46, yb, 36, 'MikroTik hEX', 'router, trong tủ', LBLU); bx(x0 + 98, yb, 38, 'UPS', 'từ ổ O11 (mạch C4)', (.93, .93, .93))
    sh.line([(x0 + 30, yb - 3.5), (x0 + 46, yb - 3.5)], .4); sh.text(x0 + 38, yb - 2.6, 'ether1', 1.3, 'c')
    sh.line([(x0 + 98, yb - 3.5), (x0 + 82, yb - 3.5)], .25, GRY, [1, .6]); sh.text(x0 + 90, yb - 2.6, 'nguồn', 1.3, 'c', col=GRY)
    yy = yb - 16
    for i, (port, t, u) in enumerate([('ether2', 'BE6500 số 1 (W1)', 'AP, dây nhảy trong tủ'), ('ether3', 'Switch có sẵn', 'N1, N2, N3, NAS, TV, camera'),
                                      ('ether4', 'Để trống', 'đường mạng dự phòng'), ('ether5', 'BE6500 số 2 (W2)', 'AP, dây âm tường, nguồn O17')]):
        xx = x0 + i * 52
        sh.line([(x0 + 64, yb - 7), (x0 + 64, yb - 11), (xx + 20, yb - 11), (xx + 20, yy)], .3)
        sh.text(xx + 21, yy + 1.2, port, 1.3); bx(xx, yy, 44, t, u, (.93, .93, .93) if port == 'ether4' else (1, 1, 1))
    y = notes(sh, x0, yy - 12, 'GHI CHÚ', [
        'Điểm, tuyến, độ cao đọc từ he-thong.js (chung trang Mạng, Tự làm điện, mô hình 3D).',
        'Mỗi điểm một ống Ø20 đi thẳng về tủ mạng, không nối giữa đường; uốn bằng lò xo, tối đa 3 chỗ uốn. Song song ống điện cách ≥20cm, cắt nhau thì vuông góc; không chung ống, chung hộp với dây điện.',
        'Chừa 1m cáp trong tủ, 20cm ở mỗi đế. Bấm chuẩn T568B cả hai đầu, thử đủ 8 lõi, thấy đèn 1Gbps mới đóng mặt. Ghi mã hai đầu.',
        'Ra cổng: ống HDPE Ø32 chôn cùng rãnh cáp nguồn, cách ống điện 30cm, luồn dây mồi, bịt hai đầu.',
        'Hai BE6500 chế độ AP, cùng tên wifi, mật khẩu; kênh 5GHz 36 và 149, kênh 2,4GHz 1 và 11. Dọn vào rồi đo sóng từng phòng, dưới −70dBm mới mua thêm (chờ sẵn W3).',
    ], 100, 1.7, 1.4, 2.2)
