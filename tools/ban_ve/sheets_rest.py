from sheets_sec import *
from sheets_plan import *

# 27/12 (tong-the.html): giu ao nen bo 4 cay lon ve trong ao va 3 cay C1-C3 sat ong thoat; con 2 mu u san sau, cau doc hong phai
TREES = [(21.2, 24, 1.0, 'Mù u'), (9.4, 25.6, .8, 'Mù u')]  # 02/01/2027: bo cong, mu u tren phan dat chua cap quyen
PALMS = [(20.4, 6.8, 'Cau'), (20.2, 12.4, 'Cau'), (20.5, 16.8, 'Cau'), (5.4, 21.6, 'Chà là'), (14.8, 24.6, 'Chà là'), (7.4, 25.8, 'Chà là')]
WORKSHOP = (6.0, 11.4, 20.2, 23.8)  # xuong go 5,4x3,6 san +0,45 (vuon.py)
DRIVE = [(3.2, 0), (7.7, 0), (7.2, 6), (7.1, 15.3), (3.9, 15.3), (2.6, 8.6), (2.6, 6)]  # loi xe ra da mi
ROADWALL = [(0.3, 2.9), (7.7, 10.1), (11.5, 23.0)]  # tuong 10cm cao 1,9m tren go, 16,5m


# ------------------------------------------------------------------ KT-01 TONG MAT BANG
def sheet_site(sh):
    v = View(sh, 45, 17, 300, -2, -5)
    # duong
    v.rect(-3, -4.6, 57, -0.3, fill=(.82, .82, .82), edge=None, layer='NEN')
    v.line([(-3, -0.3), (57, -0.3)], .35, BLK); v.text(30, -3.6, 'ĐƯỜNG NHỰA (mặt lộ +0.700)', 2.4, anc='c', bold=True)
    v.poly(POND, fill=(.85, .92, .97), edge=(.3, .5, .7), lw=.25, layer='NEN'); v.text(40, 35, 'AO HIỆN TRẠNG – GIỮ AO', 2.4, anc='c', col=(.2, .4, .6), bold=True)
    v.text(40, 32.5, '(27/12/2026: bỏ san lấp ao; có triều)', 1.8, anc='c', col=(.2, .4, .6))
    v.line([(22.7, 1.0), (22.7, 25.7), (7.2, 25.7)], .25, (.3, .3, .3), [.6, 1.2], 'TRUC'); v.text(22.4, 18.0, 'Rào lưới bờ ao', 1.3, anc='c', rot=90, col=(.3, .3, .3))
    v.poly(LOT, edge=RED, lw=.6, dash=[6, 1.5, 1, 1.5], layer='TRUC')
    v.poly(LAND, edge=(.85, .55, .1), lw=.4, dash=[2, 1.2], layer='TRUC', close=False)
    v.text(33, 60, 'PHẦN ĐẤT CHƯA CẤP QUYỀN SỬ DỤNG (~1.200m², dò ảnh vệ tinh)', 1.8, anc='c', col=(.6, .4, .1)); v.text(33, 57.6, 'Chủ nhà báo sâu 30–40m tới sông: để nguyên hiện trạng, không xây, đắp, trồng, rào, làm kè', 1.5, anc='c', col=(.6, .4, .1))
    v.text(50, 73.0, 'SÔNG (phía Tây Nam)', 2.6, anc='c', bold=True, col=(.2, .4, .6))
    for i, (p, q, L) in enumerate([(LOT[0], LOT[1], '53,45m'), (LOT[1], LOT[2], '44,91m'), (LOT[2], LOT[3], '44,07m'), (LOT[3], LOT[0], '41,65m')]):
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2); ang = math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))
        if ang > 90: ang -= 180
        if ang < -90: ang += 180
        X, Y = v.P(*m); sh.text(X, Y + 1, L, 2.0, 'c', 'b', rot=ang, col=RED)
    for n, p in zip(['M2', 'M1', 'M4', 'M3'], LOT):
        X, Y = v.P(*p); sh.circle(X, Y, .8, fill=RED, edge=RED); sh.text(X + 1.5, Y + 1.5, n, 1.8, col=RED)
    v.text(38, 22, 'THỬA 320 – TỜ 51 – 2.064,2m² (GCN)', 2.4, anc='c', bold=True, col=RED)
    # loi xe, san soi, tuong rao, cong (tong-the.html 27/12)
    v.poly(DRIVE, fill=(.87, .84, .78), edge=GRY, lw=.2, layer='NEN'); v.text(5.0, 4.0, 'Lối xe đá mi', 1.3, anc='c', rot=90, col=(.35, .3, .25))
    v.rect(8.1, .4, 13.9, 7.6, fill=(.93, .91, .86), edge=GRY, lw=.2, layer='NEN'); v.text(11.7, 5.1, 'Sân sỏi, đá bước', 1.2, anc='c', col=(.35, .3, .25))
    for b in (1.2, 2.1, 3.0, 3.9, 4.8): v.rect(10.35, b, 11.1, b + .5, edge=GRY, lw=.15)
    for a0, a1 in ROADWALL: v.rect(a0, 0, a1, .28, fill=(.7, .35, .25), edge=BLK, lw=.2, layer='TUONG')
    for (a0, a1, t), dz in zip(GATES, (-1.4, -1.4)):
        v.line([(a0, .12), (a1, .12)], .8, (.35, .2, .1)); v.text((a0 + a1) / 2, dz, t, 1.5, anc='c')
    v.text(25.0, -1.4, 'Tường rào 10cm kín, cao 1,9m trên gờ (16,5m)', 1.5, anc='c', col=(.5, .2, .15))
    # nha
    v.rect(14, 2.5, 18, 18.5, fill=(.55, .55, .55), edge=BLK, lw=.4); v.text(16, 10.5, 'NHÀ CHÍNH', 1.7, anc='c', rot=90, col=(1, 1, 1), bold=True)
    v.rect(7.95, 7.75, 14, 18.5, fill=(1, 1, 1), edge=BLK, lw=.4); v.hatch(7.95, 7.75, 14, 18.5, sp=1.2)
    v.text(11, 13, 'NHÀ PHỤ', 1.7, anc='c', bold=True)
    v.rect(6.9, 5.6, 13.95, 7.75, edge=GRY, lw=.2, dash=[1.2, .8])
    for a in (11.75, 12.5, 13.25): v.rect(a, 5.6, a + .5, 7.4, edge=GRY, lw=.15)
    a0, a1, b0, b1 = CARPORT; v.rect(a0, b0, a1, b1, edge=(.45, .3, .2), lw=.3, dash=[2, 1]); v.text((a0 + a1) / 2 - .4, 12.0, 'Nhà xe 4,0×6,7', 1.3, anc='c', rot=90, col=(.45, .3, .2))
    a0, a1, b0, b1 = WORKSHOP; v.rect(a0, b0, a1, b1, edge=(.45, .3, .2), lw=.3, dash=[2, 1]); v.text((a0 + a1) / 2 + .5, b0 + .8, 'Xưởng 5,4×3,6', 1.3, anc='c', col=(.45, .3, .2))
    a0, a1, b0, b1 = TANK; v.rect(a0, b0, a1, b1, fill=(.7, .75, .8), edge=BLK, lw=.3); v.text(a1 + .3, (b0 + b1) / 2, 'Hầm', 1.3, va='m')
    v.rect(6.85, 8.8, 7.95, 10.2, fill=(.72, .85, .84), edge=BLK, lw=.2); v.rect(6.9, 6.5, 11.75, 7.75, fill=(.86, .62, .5), edge=GRY, lw=.15)
    a0, a1, b0, b1 = SOAK; v.rect(a0, b0, a1, b1, fill=(.9, .87, .78), edge=GRY, lw=.25, dash=[1.5, 1]); v.text(1.65, 5.2, 'Bãi thấm', 1.3, anc='c', rot=90)
    v.circle(*WELL, .35, fill=BLU, edge=BLU); v.text(WELL[0] - .6, WELL[1] + .6, 'Giếng', 1.4, anc='r', col=BLU)
    v.circle(*WTANK, .55, fill=(1, 1, 1), edge=BLK); v.text(WTANK[0] + .9, WTANK[1] - .4, 'Bồn 1.000L', 1.4, col=BLK)
    v.line([(18.1, 19.75), (21.3, 19.75)], .3, GRY); v.text(19.7, 20.3, 'Dây phơi', 1.3, anc='c', col=GRY)
    v.line([(9.0, 4.7), (WELL[0], WELL[1])], .2, GRN, [1.5, 1]); v.text(11.2, 12.0, '≈15,2m', 1.6, col=GRN, rot=79)
    for a, b, s, n in TREES:
        v.circle(a, b, 3.0 * s, edge=GRN, lw=.25); v.circle(a, b, .25, fill=GRN, edge=GRN); v.text(a, b - .8, n, 1.4, anc='c', col=GRN)
    for a, b, n in PALMS:
        v.circle(a, b, 1.0, edge=GRN, lw=.2, dash=[1, .6]); v.text(a + 1.2, b, n, 1.2, col=GRN)
    X, Y = v.P(10.8, 1.0); tag(sh, X + 2, Y, '12')
    north(sh, 225, 268, NORTH_PLAN)
    view_title(sh, 45, 282.5, 'TỔNG MẶT BẰNG', '1:300')
    y = notes(sh, 255, 280, 'GHI CHÚ', [
        'Ranh GCN thửa 320 tờ 51 (đỏ, theo GCN): 53,45 – 44,91 – 44,07 – 41,65m. Phần sau mốc 3–4 tới sông (~1.200m², chủ nhà báo sâu 30–40m) chưa được cấp quyền sử dụng: để nguyên hiện trạng, không xây, không đắp, không trồng, không rào, không làm kè.',
        'Toạ độ công trình: gốc tại mốc 2, trục a dọc lộ, b vào trong. Nhà chính cách ranh trái 14,0m, cách mép lộ 2,5m (hiên).',
        'Mặt bằng tổng thể chốt 27/12/2026 (trang Tổng thể): giữ ao, bỏ san lấp; nhà xe 3,55×6,7m sát hông trái nhà phụ, nền phẳng; lối xe đá mi từ cổng xe 4,5m; cửa đi bộ gỗ 1,2m vào sân sỏi; tường rào 10cm kín cao 1,9m, 16,5m dọc lộ.',
        'Hầm tự hoại xây gạch 3 ngăn 1,4×3,0m (a 8,3–9,7; b 1,7–4,7) dưới sân trước bếp, cách giếng ≈15,2m (chủ nhà bỏ bồn composite 02/01/2027). [12] Cửa đi bộ chỉ cho người; mọi xe vào cổng xe, không xe nào chạy lên nắp hầm.',
        'TẠM DỪNG hầm, bãi thấm (27/12/2026): triều cường lên gần mé nền nhà. Đo lại mực triều cường, làm hố thử thấm rồi mới chốt cao độ hầm, bãi thấm (N-02).',
        'Cây: 2 mù u ở sân sau, cau dọc hông phải, chà là phía sau. Bỏ 3 cây tán cao bên trái nhà phụ (rễ sát ống thoát, bãi thấm): mái nhà xe che nắng sáng Đông Nam.',
        'Xưởng gỗ 5,4×3,6m sàn +0,45 ở vườn sau và dây phơi sau nhà chính: làm sau.',
    ], 60, 1.85)
    sh.text(255, y - 3, 'Vị trí cây, ao, ranh phần chưa cấp lấy theo ảnh vệ tinh – sai số vài mét.', 1.7, col=GRY)


# ------------------------------------------------------------------ KT-05 MAT BANG MAI
def sheet_roof(sh):
    v = View(sh, 34, 14, 75, 5.0, 0.9)
    # nha chinh
    v.rect(14.0, 2.5, 18.0, 18.5, fill=(.93, .93, .93), edge=BLK, lw=.5, layer='MAI')
    v.rect(14.2, 2.7, 17.8, 18.3, edge=BLK, lw=.2, layer='MAI')
    v.text(16, 12, 'MÁI NHÀ CHÍNH (hiện trạng)', 1.9, anc='c', rot=90, bold=True)
    v.text(15.2, 12, 'tôn sau tường chắn mái +4.500 – kiểm tra dột, keo các mối', 1.5, anc='c', rot=90, col=GRY)
    v.rect(13.8, 2.0, 18.2, 2.5, fill=(.85, .55, .45), edge=BLK, lw=.3, layer='MAI'); v.text(16, 1.6, 'Mái hắt trang trí trước hiên', 1.5, anc='c')
    # nha phu
    v.rect(7.75, 7.6, 14.0, 18.7, fill=(1, 1, 1), edge=BLK, lw=.5, layer='MAI')
    for b in [7.7, 9.8, 11.9, 14.0, 16.1, 18.4]: v.line([(7.75, b + .03), (14.0, b + .03)], .15, (.55, .4, .25), [2, 1])
    for k in range(1, 26): v.line([(7.75 + k * .25, 7.6), (7.75 + k * .25, 18.7)], .07, LGR)
    v.rect(12.9, 18.5, 15.4, 19.7, fill=(1, 1, 1), edge=BLK, lw=.3, layer='MAI'); v.text(14.15, 19.1, 'Mái hắt 2,5×1,2m (D10, S2)', 1.4, anc='c')
    v.rect(15.4, 18.5, 17.9, 19.7, edge=GRY, lw=.2, dash=[1.5, 1], layer='DEXUAT'); v.text(16.65, 19.1, 'nối thêm 2,5m che W3 (GĐ6)', 1.3, anc='c', col=GRY)
    v.rect(9.4, 5.6, 13.95, 7.75, edge=BLU, lw=.3, dash=[2, 1], layer='DEXUAT'); v.text(11.7, 6.7, '[5] Mái hiên 2,1m × 4,6m (GĐ4)', 1.5, anc='c', col=BLU)
    v.rect(15.0 - 7.35, 15.0, 14.0, 18.8, edge=RED, lw=.35, dash=[3, 1], layer='DEXUAT'); v.text(10.9, 18.2, 'Đợt 1 (gói tối thiểu): chỉ lợp phần WC + khu giặt b 15,0–18,8', 1.4, anc='c', col=RED)
    for b in (10.0, 14.0):
        v.line([(13.0, b), (8.6, b)], .35, BLK); v.line([(8.9, b - .2), (8.6, b), (8.9, b + .2)], .35, BLK)
        v.text(11.0, b + .25, 'dốc ~10%', 1.6, anc='c')
    v.text(11.0, 12.0, 'MÁI TÔN CŨ NHÀ PHỤ', 2.0, anc='c', bold=True)
    v.text(11.0, 11.4, '+3.600 (đỉnh, giáp tường nhà chính) → +3.000 (mép trái)', 1.5, anc='c', col=GRY)
    v.text(11.0, 10.9, 'diềm che mưa + máng xối tôn mép trái → ống xuống Ø90', 1.5, anc='c', col=GRY)
    v.line([(7.65, 7.6), (7.65, 18.7)], .5, BLK); v.text(7.4, 13, 'Máng xối tôn mép trái', 1.5, anc='c', rot=90)
    v.circle(7.45, 17.7, .08, fill=BLK); v.text(7.3, 17.7, 'Thông hơi Ø60', 1.4, anc='r')
    v.circle(7.67, 18.72, .07, fill=(1, 1, 1), edge=BLK, lw=.3); v.text(7.5, 18.95, 'Ống xuống Ø90 → vườn sau', 1.4, anc='r')
    v.rect(13.85, 7.6, 14.0, 18.7, fill=BLK, edge=BLK); v.text(13.7, 16.5, 'Úp nóc/diềm tôn chống thấm giáp tường', 1.4, anc='c', rot=90)
    v.circle(*WTANK, .55, fill=(1, 1, 1), edge=BLK); v.text(WTANK[0] - .7, WTANK[1] + .2, 'Bồn nhựa 1.000L trên bệ gạch 0,5m + bơm tăng áp', 1.5, anc='r')
    v.dim_chain([7.75, 14.0, 18.0], 1.2, True, -1); v.dim_chain([7.6, 18.7, 19.9], 6.5, False, 1); v.dim_chain([2.0, 2.5, 18.5, 19.7], 19.2, False, -1)
    north(sh, 232, 268, NORTH_PLAN)
    view_title(sh, 34, 282.5, 'MẶT BẰNG MÁI', '1:75')
    notes(sh, 255, 280, 'GHI CHÚ MÁI', [
        'Mái nhà phụ: tận dụng tôn + xà gồ gỗ cũ, THAY TOÀN BỘ VÍT bằng vít có long đền cao su, tôn thủng thay tấm mới cùng sóng.',
        'Chống nóng: túi khí cách nhiệt dưới tôn (2 mặt bạc) ; vách xây kín tới mái, không bông gió (chủ nhà muốn kín); thoát nóng qua O7 chớp hồi có song + quạt hút; 1–2 quạt trần.',
        'Giáp tường nhà chính: diềm tôn chụp + keo Silicon/ Sika; kiểm tra sau mưa đầu tiên.',
        'Máng xối mép trái nhà phụ → ống xuống Ø90 ở đầu sau (a 7,67; b 18,72) xả ra vườn sau; đợt sau dẫn về bồn nước mưa / rãnh ra ao (không vào hầm tự hoại). Tôn chồng đầu ≥200, băng keo butyl; mép mái phía gió chướng (hông trái) vít dày.',
        'Mái nhà chính: chưa khảo sát kết cấu. Phương án sân thượng (PA A) hoặc lầu gỗ (PA B) chỉ làm khi có kỹ sư kiểm tra dầm, cột.',
        'Mái hắt 1,2m sau nhà (đợt 1, 01/2027): a 12,9–15,4 che cửa sau D10 và cửa sổ cũ S2 (mặt sau hứng mưa Tây Nam), khung sắt hộp bắt vào tường bằng bulông nở, tôn cũ +2,95 sát tường → +2,72 mép ngoài; láng nền dưới mái dốc ra ngoài. Nối thêm che W3 khi làm W3.',
        'Đợt 1 chỉ lợp lại phần WC + khu giặt (khung đỏ), túi khí dưới tôn 18m²; phần nhà phụ phía trước làm ở GĐ4.',
    ], 60, 1.9)
    sh.text(255, 150, 'CAO ĐỘ CHÍNH', 2.6, bold=True)
    rows = [['Mặt lộ', '+0.700', 'chủ nhà đo'], ['Nền nhà chính, nhà phụ', '±0.000', 'chuẩn'], ['Sân trước', '−0.050', 'chủ nhà đo'], ['Sàn WC, chiếu nghỉ', '+0.500', ''],
            ['Triều cao nhất (ước)', '−0.300', 'hỏi dân địa phương'], ['Trần nhà chính', '+3.300', ''], ['Đỉnh tường nhà chính', '+4.500', ''],
            ['Mái nhà phụ (thấp/cao)', '+3.000/+3.600', ''], ['Đợt 2: nền nâng', '+0.450', 'cả 2 nhà'], ['Đợt 2: sân nâng', '+0.400', 'thấp hơn nền 5cm']]
    table(sh, 255, 146, [('Vị trí', 62), ('Cao độ', 30), ('Ghi chú', 55)], rows, 1.8, 4.2)


# ------------------------------------------------------------------ MAT DUNG
def carport_front(S):
    v = S.v
    for a in (3.95, 7.7): v.rect(a, 0, a + .12, 2.5, edge=GRY, lw=.25, dash=[1.5, 1])
    v.rect(3.75, 2.5, 7.93, 2.76, edge=GRY, lw=.25, dash=[1.5, 1]); v.text(5.7, 1.9, 'Nhà xe gỗ 4,0m (GĐ5)', 1.6, anc='c', col=GRY)


def louver(v, a0, a1, z0, z1):
    v.rect(a0, z0, a1, z1, fill=(1, 1, 1), edge=BLK, lw=.3, layer='CUA')
    for k in range(1, int((z1 - z0) / .06)): v.line([(a0, z0 + k * .06), (a1, z0 + k * .06)], .1, BLK, None, 'CUA')


def elev(sh, plane, c, look, oy, x0, title, ox=40, extra=None, lv_x=None, dimx=None):
    S = Sec(sh, plane, c, look, False, ox, oy, 75, x0)
    building(S, furn=False)
    S.draw(); v = S.v
    lo, hi = (x0, x0 + 22.5) if not v.flip else (x0 - 22.5, x0)
    if plane == 'b': lo, hi = (x0, x0 + 18.5) if not v.flip else (x0 - 18.5, x0)
    ground(S, lo, hi, road=False)
    if extra: extra(S)
    lvx = lv_x if lv_x is not None else (lo + .1 if not v.flip else hi - .1)
    levels(S, lvx, [(0, '±0.000'), (2.4, '+2.400'), (3.0, '+3.000'), (3.6, '+3.600'), (4.62, '+4.620')], 'r')
    if dimx is not None: v.dim_chain([-0.1, 0, 2.4, 3.0, 4.5, 4.62], dimx, False, -1)
    view_title(sh, ox, oy + 6.1 * 13.33, title, '1:75')
    return S


def sheet_elev_fb(sh):
    def fr(S):
        carport_front(S); v = S.v
        callout(v, 9.0, 2.65, ['Tường gạch xây kín tới mái', '(bỏ bông gió, 01/2027)'], 6.5, 4.6)
        callout(v, 10.2, 1.8, ['D7 nhôm 2 cánh xanh cổ vịt, nửa trên', 'kính mờ, ô kính trên tới lanh tô +2.650 [10]'], 6.5, 3.85)
        callout(v, 9.8, 2.7, 'Mái hiên 2,1m × 7,0m [5] (GĐ4), trần phên tre, đèn dây', 6.5, 2.9)
        callout(v, 8.0, 0.55, ['Hiên gạch tàu +0,30, ghế băng gỗ cũ + kệ giày,', '2 chậu cây, mành tre cuốn đầu hiên (GĐ4)'], 6.4, 0.8)
        callout(v, 16.0, 1.5, 'Cửa xếp/cuốn D1 hiện trạng', 18.8, 3.2)
        callout(v, 12.9, 1.5, 'Cửa sổ rộng W1 2.050×1.350 kính mờ + song trong, nhôm lùa (hộp gỗ đợt 2)', 13.0, 5.1)
        louver(v, 12.6, 13.8, 2.95, 3.35); callout(v, 13.2, 3.3, 'O7 chớp hồi đầu cao mái 1.200×400 [17]', 15.0, 5.6)
        v.poly([(6.9, 2.8), (13.95, 2.8), (13.95, 2.6), (6.9, 2.6)], fill=None, edge=BLU, lw=.35, layer='DEXUAT')
        v.text(5.6, -0.6, 'Nhà phụ sơn vàng đất, nhà chính trắng ngà · gỗ nâu · mái xám đậm · cổng song sắt nâu (bỏ qua cổng rào khi vẽ)', 1.6, col=GRY)
    elev(sh, 'b', -1.0, +1, 85, 1.5, 'MẶT ĐỨNG TRƯỚC (nhìn từ lộ – hướng Đông Bắc)', extra=fr, dimx=19.3)
    def bk(S):
        v = S.v
        callout(v, 13.5, 1.2, ['Cửa sau nhà phụ D10 ra dây phơi,', 'lanh tô +2.650 [10]'], 11.0, 4.6)
        callout(v, 14.8, 1.4, ['Cửa sổ cũ S2 cuối hành lang giữ nguyên,', 'có song (không đục thành cửa D2)'], 12.0, 5.3)
        callout(v, 13.6, 2.85, ['Mái hắt 2,5×1,2m che D10 + S2 (đợt 1),', '+2,95 sát tường → +2,72 mép ngoài'], 9.5, 3.9)
        louver(v, 11.8, 13.0, 2.95, 3.35); callout(v, 12.4, 3.3, 'O7 chớp hồi 1.200×400 [17]', 10.0, 5.7)
        callout(v, 17.15, 1.6, 'W3 1.200×1.200 đón gió Tây Nam [17] (GĐ6)', 16.4, 5.45)
        callout(v, 15.9, 1.3, 'Bồn 1.000L, bệ 0,5m + bơm', 15.2, 4.75)
    elev(sh, 'b', 21.5, -1, 188, 19.5, 'MẶT ĐỨNG SAU (nhìn từ vườn sau – hướng Tây Nam)', extra=bk, dimx=5.6)


def sheet_elev_side(sh):
    def lf(S):
        v = S.v
        for b in (8.65, 15.15): v.rect(b, 0, b + .12, 2.5, edge=GRY, lw=.25, dash=[1.5, 1])
        v.rect(7.8, 2.5, 15.4, 2.76, edge=GRY, lw=.25, dash=[1.5, 1]); v.text(13.5, 1.4, 'Nhà xe gỗ 4,0 × 6,7m (GĐ5, nét đứt)', 1.6, anc='c', col=GRY)
        callout(v, 8.75, 1.3, ['Vách gỗ cũ cao 1,9m che sàn nước rửa tay chân', '(+0,27, dời khỏi mặt tiền 02/01/2027)'], 6.0, 4.0)
        v.line([(6.7, 0.27), (17.4, 0.27)], .5, (.45, .3, .2)); v.text(14.0, 0.45, 'Ống thoát Ø90 đi nổi, dốc 1,5% về hầm', 1.5, col=(.45, .3, .2))
        v.line([(6.7, 0.7), (18.6, 0.7)], .35, BLU); v.text(14.0, 0.85, 'Ống cấp Ø27 cao 0,7m', 1.5, col=BLU)
        v.line([(17.7, 0), (17.7, 3.6)], .4, GRY); v.text(17.85, 3.65, 'Thông hơi Ø60', 1.5)
        callout(v, 11.0, 1.7, ['Cửa sổ W2 trên mặt bếp 2.000×900, đáy +1.350', 'nhôm thường, 2 cánh lùa, không bệ'], 6.0, 5.0)
        callout(v, 12.0, 2.7, 'Xây kín tới mái', 9.0, 4.2)
    elev(sh, 'a', 0.5, +1, 85, 23.0, 'MẶT ĐỨNG HÔNG TRÁI (phía lối đi ra sau – hướng Đông Nam)', extra=lf, dimx=-0.8)
    def rt(S):
        v = S.v
        callout(v, 7.3, 1.7, ['3 cửa sổ S1 hiện trạng 1.200×1.400,', 'thêm lưới chống muỗi, 1 ô thoát hiểm'], 8.0, 5.4)
        callout(v, 10.0, .7, ['Dàn nóng trên chân đế 400', '+ mái che nhỏ [8]'], 12.6, 5.4)
        callout(v, 20.1, 1.3, 'Bồn nhựa 1.000L trên bệ 0,5m', 19.5, 5.0)
        v.text(8.0, -0.6, 'Tường hông phải hướng Tây Bắc – nắng chiều tháng 5–8: hàng cau + cây tán che (xem TMB)', 1.6, col=GRY)
    elev(sh, 'a', 21.5, -1, 188, -1.0, 'MẶT ĐỨNG HÔNG PHẢI (phía ao – hướng Tây Bắc)', extra=rt, dimx=21.0)


# ------------------------------------------------------------------ KT-11 CHI TIET WC + KHU GIAT + BEP TAM (DOT 1)
# Bo tri khu giat 27/12/2026, bep tam 01/01/2027 (mo-hinh.html che do toi thieu, toi-thieu.html). Diem dien lay tu he-thong.js.
BEPTAM = [  # (a0, a1, b0, b1, ten, kieu)
    (10.2, 10.9, 15.5, 16.2, 'Tủ lạnh', 'tl'), (11.0, 12.88, 15.4, 16.0, '', 'mat'), (12.88, 13.93, 15.4, 16.0, '', 'mat'),
    (11.05, 11.55, 15.5, 15.9, 'Chậu', 'chau'), (11.62, 12.84, 15.44, 15.94, 'Tủ gỗ thấp có sẵn (sơ chế)', 'tu'),
    (12.93, 13.55, 15.5, 15.88, 'Bếp gas có sẵn', 'gas'), (13.5, 13.9, 15.44, 16.0, '', 'hoc'),
]


def sheet_wc(sh):
    import copy
    from mep import HT, point
    v = View(sh, 30, 136, 30, 7.2, 15.05)
    names = ('Tường WC phía bếp', 'Tường WC phía khu giặt', 'Tường WC hông trái', 'Tường sau WC', 'Tường sau khu giặt', 'Vách ngăn tôn bếp–khu giặt')
    sub = copy.deepcopy([w for w in WALLS if w['name'] in names])
    hw = copy.deepcopy([w for w in WALLS if w['name'] == 'Tường hông trái nhà chính'][0]); hw['s0'] = 15.0; hw['s1'] = 18.3; hw['ops'] = [o for o in hw['ops'] if o[5] == 'D4']
    lw = copy.deepcopy([w for w in WALLS if w['name'] == 'Tường hông trái nhà phụ'][0]); lw['s0'] = 15.0; lw['ops'] = []
    for w in sub:
        w['ops'] = [(o[0], o[1], o[2], o[3], 'open', o[5], o[6]) if o[5] == 'D10' else o for o in w['ops'] if o[5] != 'D8']  # dot 1: vach truoc ton kin, chua co D8
        if w['name'] == 'Vách ngăn tôn bếp–khu giặt': w['t0'], w['t1'] = 15.27, 15.32
    plan_walls(v, sub + [hw, lw], tags=True, cols=[COLS[-1]])
    v.text(13.5, 18.62, 'D10 mở ra ngoài', 1.5, anc='c', col=(.1, .3, .55))
    furn_plan(v, [f for f in FURN if f[7] in ('bc', 'kt', 'gs', 'lv')])
    steps_plan(v); future_wc2(v, 16.5)
    # bep tam dot 1
    for a0, a1, b0, b1, n, k in BEPTAM:
        if k == 'mat': v.rect(a0, b0, a1, b1, edge=BLK, lw=.3, layer='NOITHAT')
        elif k == 'chau': v.rect(a0, b0, a1, b1, fill=(.88, .9, .92), edge=BLK, lw=.25, layer='NOITHAT'); v.circle((a0 + a1) / 2, (b0 + b1) / 2, .04, edge=BLK, lw=.2)
        elif k == 'gas':
            v.rect(a0, b0, a1, b1, fill=(.25, .25, .25), edge=BLK, lw=.25, layer='NOITHAT')
            for ca in (13.09, 13.39): v.circle(ca, 15.69, .09, edge=(1, 1, 1), lw=.3)
        elif k == 'tu': v.rect(a0, b0, a1, b1, edge=GRY, lw=.2, dash=[1, .6], layer='NOITHAT'); v.text((a0 + a1) / 2, 15.56, n, 1.35, anc='c', col=GRY)
        elif k == 'tl': v.rect(a0, b0, a1, b1, fill=(1, 1, 1), edge=BLK, lw=.3, layer='NOITHAT'); v.line([(a0, b0), (a1, b1)], .12, GRY); v.text((a0 + a1) / 2, (b0 + b1) / 2, n, 1.5, anc='c', va='m')
    v.text(11.3, 15.75, 'Chậu', 1.3, anc='c', va='m')
    v.text(13.24, 15.42, 'Bếp gas', 1.3, anc='c', col=(1, 1, 1))
    v.circle(13.2, 15.75, .16, edge=BLU, lw=.3, dash=[1, .6]); v.text(13.2, 16.32, 'Bình gas dưới gầm', 1.3, anc='c', col=BLU)
    for (a, b, r) in ((13.74, 15.62, .11), (13.78, 15.88, .08)): v.circle(a, b, r, edge=GRY, lw=.2)
    v.text(13.72, 16.08, 'Nồi, ấm', 1.2, anc='c', col=GRY)
    v.rect(11.6, 15.36, 12.6, 15.66, edge=GRY, lw=.2, dash=[1.5, .8]); v.text(12.1, 16.12, 'Kệ treo 2 tầng +1,45/+1,80', 1.2, anc='c', col=GRY)
    v.rect(13.05, 15.2, 13.33, 15.32, fill=(1, 1, 1), edge=RED, lw=.3); v.text(13.19, 14.95, 'Quạt hút tâm +2,14', 1.3, anc='c', col=RED)
    v.rect(11.0, 15.24, 11.6, 15.35, fill=(1, 1, 1), edge=RED, lw=.3, dash=[1, .5]); v.text(11.3, 14.95, 'Ô chớp 600×400 đáy +2,2', 1.3, anc='c', col=RED)
    v.rect(13.9, 15.7, 13.96, 15.78, fill=(1, 1, .3), edge=BLK, lw=.15); v.text(13.86, 15.74, 'Báo rò gas +0,3', 1.1, anc='r', va='m')
    v.text(12.45, 14.7, 'BẾP TẠM ĐỢT 1 – 2,9m: tủ lạnh → chậu → sơ chế → gas → đặt nồi', 1.7, anc='c', bold=True)
    # WC
    v.rect(8.12, 16.3, 8.22, 16.6, fill=(.95, .8, .85), edge=RED, lw=.25); v.text(8.3, 16.65, 'Máy nước nóng 4,5kW (đáy +1.900)', 1.5, va='m', col=RED)
    v.line([(9.3, 15.45), (9.3, 16.55)], .5, (.3, .6, .8)); v.text(9.4, 15.6, 'Thanh treo + rèm tắm', 1.5, col=(.2, .4, .6))
    v.rect(8.67, 15.92, 8.83, 16.08, fill=BLK, edge=BLK); v.text(8.9, 15.85, 'Phễu thu', 1.5)
    v.line([(9.2, 16.3), (8.85, 16.05)], .25, BLK); v.text(9.05, 16.4, 'i=2%', 1.4)
    v.line([(9.6, 17.2), (9.0, 16.4)], .25, BLK); v.text(9.6, 17.3, 'i=1% về phễu', 1.4, anc='c')
    v.rect(8.17, 17.35, 8.21, 17.95, fill=BLU, edge=BLU); v.text(8.3, 17.98, 'Tay vịn', 1.3, col=BLU)
    # ong (nuoc.html 27/12)
    BR = (.45, .3, .2)
    v.line([(12.25, 18.17), (8.4, 18.17), (7.3, 17.6)], .8, BR, [2.5, .8], 'ONG'); v.text(10.9, 18.05, 'Ø90 chính, đáy +0,31 → +0,25 dưới sàn WC', 1.25, anc='c', va='t', col=BR)
    v.line([(12.55, 15.47), (7.7, 15.47), (7.3, 15.2)], .8, BR, [2.5, .8], 'ONG'); v.circle(12.55, 15.47, .06, fill=RED, edge=RED)
    v.text(9.0, 15.0, 'Ø90 sát vách trước, đi trong nền WC 1 (đáy +0,20 → +0,28)', 1.25, anc='c', col=BR)
    v.text(12.6, 15.25, 'Đầu chờ WC 2', 1.2, col=RED)
    v.line([(11.3, 15.7), (11.3, 15.47)], .5, BR, None, 'ONG'); v.circle(11.3, 15.47, .035, fill=BR, edge=BR)
    v.line([(12.64, 17.98), (12.64, 18.17)], .5, BR, None, 'ONG')
    v.line([(12.64, 18.34), (12.64, 18.62)], 1.0, (.55, .55, .55)); v.text(12.75, 18.75, 'Ø100 sấy +1,5, chụp lật', 1.25, col=(.35, .35, .35))
    v.circle(7.45, 17.7, .03, fill=BLK); v.text(7.4, 17.85, 'Thông hơi Ø60', 1.4, anc='r')
    v.rect(7.22, 17.32, 7.38, 17.48, fill=BLK, edge=BLK); v.text(7.4, 17.25, 'Nắp KT', 1.4)
    BLc = (.1, .43, .58)
    v.line([(14.6, 18.8), (7.85, 18.8), (7.62, 18.5), (7.62, 15.12), (11.3, 15.12), (11.3, 15.42)], .4, BLc, None, 'NUOC')
    v.line([(11.3, 15.12), (13.3, 15.12), (13.3, 15.3)], .4, BLc, [1.5, .8], 'NUOC'); v.text(13.35, 15.05, 'tê + van + bít Ø21 chờ WC 2', 1.2, col=BLc, va='t')
    for a in (12.25, 11.9): v.line([(a, 18.8), (a, 18.42)], .4, BLc, None, 'NUOC')
    v.line([(8.22, 18.8), (8.22, 16.7)], .4, BLc, None, 'NUOC'); v.line([(8.22, 16.7), (8.22, 16.1)], .4, RED, None, 'NUOC')
    v.text(7.55, 16.2, 'Cấp Ø21 đi nổi ngoài tường, trên ống thoát', 1.25, anc='c', rot=90, col=BLc)
    # diem dien trong khung (he-thong.js)
    for d in HT['D']:
        if 7.9 <= d[2] <= 14.1 and 15.0 <= d[3] <= 18.6 and d[0] not in HT['NP']:
            point(v, d, r=.07, h=1.4)
    v.dim_chain([10.05, 10.9, 11.0, 11.6, 12.88, 13.93, 14.0], 14.55, True, -1)
    v.dim_chain([8.05, 10.05, 11.62, 12.17, 12.33, 12.95, 13.1, 13.9, 14.0], 18.95, True, 1)
    v.dim_chain([15.4, 15.55, 16.55, 16.8, 17.5, 17.55, 18.25], 7.75, False, 1)
    v.dim_chain([15.35, 16.0, 16.7, 17.6, 18.4], 14.45, False, -1)
    v.plan_level(9.5, 17.6, '+0.500', 1.6); v.plan_level(10.5, 17.35, '+0.500', 1.4); v.plan_level(13.3, 17.25, '±0.000', 1.6)
    v.text(9.05, 16.95, 'WC + TẮM', 2.0, anc='c', bold=True); v.text(12.6, 17.55, 'KHU GIẶT', 1.8, anc='c', bold=True)
    X, Y = v.P(11.55, 17.9); tag(sh, X, Y, '1'); X, Y = v.P(8.65, 18.65); tag(sh, X, Y, '9'); X, Y = v.P(13.6, 17.0); tag(sh, X, Y, '16')
    view_title(sh, 30, 108, 'MẶT BẰNG WC – KHU GIẶT – BẾP TẠM (gói tối thiểu đợt 1)', '1:30')
    # mat cat qua chieu nghi + bac
    S = Sec(sh, 'b', 17.1, +1, True, 32, 36, 25, 9.6, z0=0)
    ws = copy.deepcopy([w for w in WALLS if w['name'] == 'Tường WC phía khu giặt'])
    for w in ws:
        w['z1'] = 1.6
    S.walls(ws)
    S.draw(); vv = S.v
    vv.rect(9.6, -0.1, 12.4, 0, fill=CONC, edge=BLK, lw=.3)
    for (a0, a1, z) in [(10.05, 10.95, .5), (10.95, 11.25, .34), (11.25, 11.55, .17)]:
        vv.rect(a0, 0, a1, z, fill=(1, 1, 1), edge=BLK, lw=.45); vv.hatch(a0, 0, a1, z, sp=1.2, col=GRY)
        vv.rect(a0, z - .02, a1, z, fill=BLK, edge=BLK, lw=.1)
    vv.rect(10.05, .42, 10.95, .45, fill=(1, 1, 1), edge=BLK, lw=.25)
    vv.line([(10.1, 1.4), (10.95, 1.4), (11.55, 1.07), (11.65, 1.07)], .6, BLU)
    vv.dim_chain([0, .17, .34, .5], 12.1, False, 1); vv.dim_chain([10.05, 10.95, 11.25, 11.55], -0.35, True, -1)
    vv.text(10.5, 1.25, 'Tay vịn inox Ø32 cao 900', 1.5, anc='c', col=BLU)
    vv.text(10.5, .28, 'khung gạch, cát, tấm đan rời', 1.2, anc='c', col=GRY)
    view_title(sh, 30, 98, 'MẶT CẮT BẬC LÊN WC (b 17,1)', '1:25')
    rows = [['Bồn cầu 2 khối', 'tâm cách tường 450, xả sàn', 'chếch Y vào Ø90'], ['Máy nước nóng 4,5kW', 'đáy +1.900 (1,4m so sàn WC)', 'RCBO 25A 30mA, hộp H1'],
            ['Quạt hút WC ≥100m³/h', 'trên ô chớp O4 vách trái', 'công tắc K7'],
            ['Lavabo khu giặt', 'a 11,62–12,17, mặt +850, loại treo', 'ống mềm dài (nâng nền dời lên)'],
            ['Máy giặt + sấy chồng', 'a 12,33–12,95 vách sau; vòi +1.500', 'ống đứng Ø60 cao 0,8m + khay hứng; ổ O13'],
            ['Tủ lạnh', 'a 10,2–10,9, cách vách 120', 'ổ O19 +1,2 (ống chờ sau lưng)'],
            ['Chậu bếp tạm', 'a 11,05–11,55 trên khung sắt hộp, mặt +0,84', 'Ø60 qua bẫy mỡ kê 200 → chếch Y Ø90'],
            ['Bếp gas có sẵn', 'trên bàn văn phòng, mặt +0,75', 'van điều áp ngắt tự động, dây 1,5m'],
            ['Bình gas 12kg', 'gầm bàn văn phòng, mặt trước hở', 'báo rò gas +0,3 cạnh bình'],
            ['Nồi cơm, ấm', 'a 13,6–13,9 dưới ổ O12 (2 ổ đôi +1,2)', 'dây không vắt qua bếp gas'],
            ['Quạt hút tường 250–300', 'a 13,05–13,33, tâm +2,14 trên bếp', 'lá chặn gió ngược (gió Đông Bắc)'],
            ['Ô chớp nhôm nan Z có song', 'a 11,0–11,6, đáy +2,2, trên chậu', 'lưới côn trùng, xa lửa gas 1,9m']]
    table(sh, 150, 104, [('Thiết bị', 28), ('Vị trí, cao độ', 40), ('Ghi chú', 30)], rows, 1.4, 3.5)
    y = notes(sh, 320, 280, 'BẾP TẠM ĐỢT 1 (01/2027)', [
        'Ghép đồ gỗ có sẵn: tủ gỗ thấp dưới chỗ sơ chế, bàn văn phòng ngăn kéo dưới bếp gas + chỗ đặt nồi; chậu trên khung sắt hộp riêng (không đặt chậu lên tủ gỗ). Mặt ván ép chống ẩm bọc inox 0,5mm phủ liền. Tủ gỗ kê chân nhựa 4cm.',
        'Đi một chiều: lấy đồ → rửa → thái → nấu, không băng qua lối đi. Gas cách tủ lạnh 2,1m, cách cửa hành lang ~0,8m.',
        'Ống thoát Ø90 và ống cấp nằm sau lưng tủ lạnh, bếp: kê cách vách 120. Đợt 2 chỗ này là WC 2: tháo ổ O12 trước khi xây.',
    ], 44, 1.6)
    y = notes(sh, 320, y - 2, 'QUY CÁCH BẬC', [
        'Chiếu nghỉ 900×900 cao +0.500 trước cửa lùa D9; 2 bậc cao 170, rộng 300 quay ra cửa hành lang D4 (27/12); mũi bậc nẹp nhôm chống trượt.',
        'Làm tạm cho khỏi đập: khung gạch cao 0,42m, trong đổ cát, trên tấm đan rời 50 lát gạch; không câu vào tường WC; tay vịn bắt vít. Nâng nền khu giặt +0,45 thì nhấc tấm đan, lấp cát.',
    ], 44, 1.6)
    notes(sh, 320, y - 2, 'HOÀN THIỆN WC', [
        'Sàn gạch chống trơn R11 300×300, dốc 1–2% về phễu. Chống thấm 2 lớp gốc xi măng – polymer, lật tường 300 (khu tắm 1.800), ngâm thử 48h.',
        'Tường ốp 300×600 cao 1.800 khu tắm; trần nhựa PVC +2.900. Cửa lùa D9 700, ray treo mặt ngoài, khoá mở được từ ngoài.',
        'Chờ WC 2: Ø90 sát vách trước trong nền WC 1, đầu chờ a 12,55 đáy +0,28 bịt nút có ron; cấp Ø21 tê + van +0,95. Sàn WC 2 +0,50 (N-02).',
        'Khu giặt không phễu sàn (nền thấp hơn ống chính): khay hứng dưới máy giặt.',
    ], 44, 1.6)


# ------------------------------------------------------------------ KT-12 CHI TIET BEP
def sheet_kitchen(sh):
    S = Sec(sh, 'a', 9.6, -1, True, 40, 200, 40, 7.4, z0=0)
    sub = [w for w in WALLS if w['name'] in ('Tường hông trái nhà phụ', 'Tường trước nhà phụ', 'Tường WC phía bếp')]
    S.walls(sub)
    for a0, a1, b0, b1, z0, z1, name, k in FURN:
        if k in ('tu', 'tl', 'mb', 'hm', 'ke', 'tk'): S.box(a0, a1, b0, b1, z0, z1, label=name, lw=.3)
    S.draw(); v = S.v
    v.rect(7.4, -0.1, 15.5, 0, fill=CONC, edge=BLK, lw=.3)
    v.rect(11.65, .02, 12.25, .82, fill=(.93, .95, 1), edge=BLU, lw=.3, dash=[1.2, .8])
    v.text(11.95, .5, 'Chừa chỗ', 1.4, anc='c', col=BLU); v.text(11.95, .35, 'máy rửa chén', 1.4, anc='c', col=BLU); v.text(11.95, .2, '600×600', 1.4, anc='c', col=BLU)
    v.rect(12.36, .66, 12.44, .74, fill=(1, 1, 1), edge=RED, lw=.3); v.text(12.4, .58, 'Ổ +700', 1.2, anc='c', col=RED)
    v.rect(10.85, .8, 11.65, .85, fill=(.7, .7, .7), edge=BLK, lw=.2); v.text(11.25, .7, 'Chậu đôi', 1.5, anc='c', va='t')
    v.rect(12.55, .85, 13.28, .87, fill=BLK, edge=BLK); v.text(12.9, .95, 'Bếp âm 1 gas + 1 từ', 1.5, anc='c')
    v.rect(12.6, .1, 13.2, .8, edge=BLU, lw=.25, dash=[1, .6]); v.text(12.9, .45, 'Hộc bình gas', 1.3, anc='c', col=BLU); v.text(12.9, .3, 'lỗ thoáng đáy', 1.2, anc='c', col=BLU)
    for b in (12.0, 12.3, 10.2): v.rect(b - .04, 1.43, b + .04, 1.49, fill=(1, 1, 1), edge=RED, lw=.3)
    v.text(12.15, 1.55, 'Ổ cắm đôi +1.450', 1.4, anc='c', col=RED)
    v.rect(13.3, .25, 13.4, .35, fill=(1, 1, .4), edge=BLK); v.text(13.5, .3, 'Báo rò gas +0,3', 1.4)
    v.dim_chain([0, .85, 1.45, 2.0, 2.3], 15.2, False, -1); v.dim_chain([0, 1.35, 2.25, 2.95], 7.55, False, 1)
    v.dim_chain([7.85, 8.3, 9.6, 10.3, 10.4, 10.85, 11.65, 12.55, 13.28, 13.8], -0.3, True, -1)
    view_title(sh, 40, 281, 'MẶT ĐỨNG TRIỂN KHAI BẾP (vách trái nhà phụ, nhìn từ bàn ăn)', '1:40')
    # mat bang bep 1:50
    p = View(sh, 38, 22, 50, 7.0, 7.6)
    sub2 = [w for w in WALLS if w['name'] in ('Tường hông trái nhà phụ', 'Tường trước nhà phụ', 'Tường WC phía bếp', 'Vách ngăn tôn bếp–khu giặt')]
    import copy
    hw = copy.deepcopy([w for w in WALLS if w['name'] == 'Tường hông trái nhà chính'][0]); hw['s1'] = 15.4; hw['ops'] = [o for o in hw['ops'] if o[5] == 'D3']; hw['s0'] = 7.75
    plan_walls(p, sub2 + [hw], tags=True, cols=COLS[2:4])
    furn_plan(p, [f for f in FURN if f[7] in ('tu', 'tl', 'mb', 'ban', 'tk', 'tg')])
    p.circle(8.4, 12.9, .16, edge=BLU, lw=.3, dash=[1, .6]); p.text(8.95, 12.9, 'Bình gas trong hộc tủ', 1.3, va='m', col=BLU)
    p.line([(8.75, 12.0), (8.75, 10.5), (10.4, 10.5), (10.4, 12.0)], .15, GRN, [1, .7]); p.text(9.5, 12.25, 'Lối đi ≥1.750', 1.5, anc='c', col=GRN)
    p.dim_chain([7.85, 9.6, 10.4, 13.8, 14.7, 15.3], 7.3, False, 1)
    p.dim_chain([8.05, 8.7, 10.42, 12.18, 14.0], 15.6, True, 1)
    view_title(sh, 190, 182, 'MẶT BẰNG BẾP – ĂN', '1:50')
    notes(sh, 190, 172, 'QUY CÁCH BẾP', [
        'Bếp lớn làm ở GĐ4 cùng nhà phụ (đợt 1 nấu ở bếp tạm trong khu giặt, KT-11). Mặt bếp đá granite/đá nhân tạo dày 18–20 đặt trên tủ gỗ thấp + bàn văn phòng có sẵn (chuyển từ bếp tạm) và khung thép V; cao 850, sâu 600, len tường ốp gạch cao 600.',
        'Thứ tự: tủ lạnh → mặt để đồ 450 → chậu đôi 800 → sơ chế 900 → bếp âm 1 gas + 1 từ 730 → mặt đặt nồi 520 (tổng 3.400). Chủ nhà giữ bếp gas (01/2027); bếp gas rời có sẵn để dự phòng.',
        'CHỪA CHỖ MÁY RỬA CHÉN 600 (mua đợt 2) ngay dưới phần sơ chế, sát chậu: để trống không đặt tủ, khung thép V đỡ đá mặt bếp trên khoảng trống. Đợt 1 làm sẵn: van chia T + van khoá Ø21 trên ống cấp chậu, xi phông chậu có nhánh chờ cho ống xả máy, ổ đơn 16A riêng (mạch R2) cao +700 trong hộc tủ bên cạnh. Máy cao 820–870 chỉnh chân, vừa mặt bếp 850; khi nâng nền đợt 2 máy đặt theo nền mới.',
        'Vùng từ của bếp âm: mạch R1 riêng RCBO 25A, dây 4mm² (GĐ4), hộp đấu dưới mặt bếp cao +900 (lắp sau khi nâng nền).',
        'Máy hút mùi mua ở GĐ4 cùng bếp âm, lắp sau khi nâng nền: đáy máy +2.000 (cách mặt bếp mới 700). Đợt 1 khoan sẵn lỗ Ø150 xuyên tường trái tâm +2.300, bịt nắp.',
        'Đợt 2 nâng nền +0,45: kê khung tủ mặt bếp lên 450 (mặt bếp mới +1.300), dùng lại đá mặt, chậu, bẫy mỡ; nối dài ống thoát. Vì vậy đợt 1 không lát gạch nền bếp, chỉ láng.',
        'Bỏ kệ treo trên chậu: thay bằng cửa sổ rộng W2 (đồ khô cất tủ, kệ có sẵn [3]). Không đặt kệ trên bếp.',
        '[6] Bình gas 12kg trong hộc tủ ngay dưới bếp âm: cửa hộc có lỗ thoáng sát đáy, không bịt kín; van điều áp ngắt tự động, dây dẫn ≤1,5m có van khoá; báo rò gas cao 300 cạnh hộc. Bỏ lồng gas ngoài vách (27/12: nhà xe, xe chạy sát).',
        '[3] Dọc vách WC phía bếp: 4 tủ nhựa có sẵn (cách mặt bếp ≥900); kệ sắt lớn có sẵn ở vách phải. Không đóng tủ mới.',
    ], 52, 1.75)
    notes(sh, 300, 172, 'CAO ĐỘ LẮP ĐẶT', [
        'Ổ cắm mặt bếp: +1.450 (cao hơn mặt bếp mới +1.300 sau khi nâng nền), cách mép chậu ≥600.', 'Ổ tủ lạnh: +1.200 (cạnh tủ).', 'Công tắc đèn bếp: +1.250 cạnh cửa D7.',
        'Đèn LED gắn trên khung cửa sổ W2 chiếu mặt sơ chế (ban đêm).', 'Báo nhiệt trần bếp (không dùng báo khói gần bếp).', 'Bình chữa cháy 4kg cạnh cửa D7, cao 1.300.',
    ], 52, 1.75)


# ------------------------------------------------------------------ KT-13 THONG KE CUA + VAT LIEU
def sheet_schedule(sh):
    view_title(sh, 30, 280, 'BẢNG THỐNG KÊ CỬA ĐI – CỬA SỔ', '–')
    rows = [
        ['D1', 'Cửa chính nhà chính (vào lab)', '2.800×3.000', '1', 'Cửa xếp/cuốn hiện trạng', 'Giữ; thêm cửa lưới chống muỗi bên trong', 'Hiện trạng'],
        ['D3', 'Lab → nhà phụ (bếp)', '900×2.200', '1', 'Gỗ hiện trạng, mở về bếp', 'Đợt 2 nâng nền: nâng lanh tô', 'Hiện trạng'],
        ['D4', 'Hành lang → khu giặt', '800×2.100 + ô kính trên', '1', 'Đục mới (đoạn này đang là tường kín); cửa nhựa, lanh tô đổ +2.600', 'Nâng nền sau vẫn cao 2,1m; đèn cảm biến 2 bên', 'Đợt 1 – mới'],
        ['D5', 'Phòng ngủ 1', '800×2.200', '1', 'Gỗ đỏ ô kính mờ', 'Giữ, thay bản lề, khoá', 'Hiện trạng'],
        ['D6', 'Phòng ngủ 2/kho', '800×2.200', '1', 'Gỗ đỏ ô kính mờ', 'Giữ', 'Hiện trạng'],
        ['D7', 'Cửa nhà phụ (lối vào hằng ngày)', '2.000×2.650', '1', '2 cánh cao 2.200 nhôm hệ thường sơn tĩnh điện xanh cổ vịt, nửa trên kính mờ 5mm + ô kính trên (rẻ hơn khung sắt hộp; cửa sắt cũ duy nhất đã dùng cho D10)', 'Lanh tô +2.650 [10]', 'GĐ4'],
        ['D8', 'Bếp → khu giặt', '800×2.100', '1', 'Cửa gỗ/nhựa, mở về phía bếp. Đợt 1 để ô trống treo rèm', 'a 11,45–12,25 [2]; đợt 1 vách tôn kín, bếp tạm kê sát', 'GĐ4'],
        ['D9', 'Cửa WC 1 (tắm + bồn cầu)', '700×2.080', '1', 'Cửa lùa nhựa lõi thép, ray treo mặt ngoài, lùa về phía bếp', 'Khoá mở được từ ngoài; chiếu nghỉ 0,9×0,9 trước cửa', 'Đợt 1'],
        ['D11', 'Cửa WC 2 (bồn cầu)', '700×2.080', '1', 'Cửa lùa nhựa lõi thép', 'WC 2 chừa chỗ', 'Đợt 2'],
        ['D10', 'Cửa sau khu giặt', '800×2.650', '1', 'Cửa sắt cũ có sẵn lắp lại, cao 2.100 + ô kính mờ có song trên, mở ra', 'Lanh tô +2.650 [10]; dưới mái hắt 1,2m', 'Đợt 1'],
        ['V1', 'Vòm khách → hành lang', '1.100×2.500', '1', 'Ô trống', '', 'Hiện trạng'],
        ['S1', 'Cửa sổ hông phải', '1.200×1.400, đáy +1.000', '3', 'Sắt kính hiện trạng', 'Thêm lưới; nếu là cánh lùa thì đổi 2 cánh mở quay ra ngoài 90° làm cánh đón gió (KT-16)', 'Hiện trạng'],
        ['S2', 'Cửa sổ cuối hành lang', '950×1.450, đáy +900', '1', 'Sắt kính hiện trạng, giữ nguyên; kiểm tra song', 'Không đục thành cửa D2 (02/01/2027): D10 cách 0,4m đã ra vườn sau; dưới mái hắt 1,2m', 'Hiện trạng'],
        ['W3', 'Cửa sổ sau P.ngủ 2 (đón gió Tây Nam)', '1.200×1.200, đáy +1.000', '1', 'Khung nhôm/gỗ, kính trơn, 2 cánh mở quay + lưới', 'Đục mới, lanh tô BTCT; nối mái hắt thêm 2,5m che W3', 'GĐ6'],
        ['W1', 'Cửa sổ rộng trước nhà phụ', '2.050×1.350, đáy +0.900', '1', 'GĐ4: nhôm thường 2 cánh lùa như W2, kính mờ 5mm, lưới lùa, không ô chia; song sắt hộp 14 a120 phía trong (01/2027, chủ nhà muốn kín). Về sau: gắn thêm hộp ốp viền + bệ nhô 150 bằng gỗ thông sơn PU theo ảnh mẫu', 'Thay S2 (theo ảnh mẫu)', 'GĐ4'],
        ['W2', 'Cửa sổ rộng hông bếp', '2.000×900, đáy +1.350', '1', 'Đáy +1.350 để cao hơn mặt bếp +1.300 sau khi nâng nền đợt 2; đỉnh +2.250. Kính mờ + song sắt trong a120 (chủ nhà muốn kín). Làm đơn giản cho đỡ vật liệu: nhôm hệ thường màu xám, kính mờ 5mm, 2 cánh lùa + lưới chống muỗi lùa; không hộp gỗ, không ốp viền, không bệ (bậu vữa láng dốc ra ngoài)', 'Thay S3; chỉ W1 mặt trước làm theo mẫu có bệ', 'GĐ4'],
        ['O1', 'Ô thoáng vách khách–ngủ', '1.700×400, đáy +2.600', '1', 'Hiện trạng', '', 'Hiện trạng'],
        ['O3', 'Ô thoáng trên cửa D5, D6', '800×500, đáy +2.350', '2', 'Nan gỗ/nhôm chớp cố định + lưới', 'Gió phòng ngủ ra hành lang khi đóng cửa', 'GĐ6'],
        ['O4', 'Cửa chớp lật WC 1 (vách trái)', '600×400, đáy +2.200', '1', 'Nhôm chớp lật + lưới + quạt hút', 'Trên khu tắm; ô chớp duy nhất của WC [9]', 'Đợt 1 – mới'],
        ['O5', 'Ô thoáng áp mái nhà chính (trước, sau)', '2.000×300, đáy +3.400', '2', 'Chớp nhôm + lưới', 'Chưa làm đợt 1: đục tường 200 cũ phải đổ lanh tô. Khảo sát mái rồi quyết; có thể thay bằng vài lỗ bông gió 200×200 không cần lanh tô', 'Đợt 2'],
        ['O6', 'Ô thoáng vách P.ngủ 1 – P.ngủ 2', '1.900×400, đáy +2.600', '1', 'Nan gỗ cố định', 'Nối luồng gió W3 → P.ngủ 1 → O1', 'GĐ6'],
        ['O7', 'Chớp hồi mái nhà phụ (trước a12,6–13,8; sau a11,8–13,0)', '1.200×400, đáy +2.950', '2', 'Chớp nhôm nan Z + song + lưới', 'Ở đầu cao của mái: thoát khí nóng', 'GĐ4'],
        ['O8', 'Ô chớp khu giặt, trên chậu bếp tạm (vách trước)', '600×400, đáy +2.200', '1', 'Nhôm nan chữ Z cố định + song sắt trong + lưới', 'a 11,0–11,6; cách quạt hút 1,9m để gió quét dọc bàn bếp', 'Đợt 1 – mới'],
        ['Q1', 'Quạt hút tường trên bếp gas (vách trước khu giặt)', 'Ø250, tâm +2.140', '1', 'Quạt hút có lá chặn gió ngược', 'a 13,05–13,33; vách hứng gió Đông Bắc T12–T4', 'Đợt 1 – mới'],
    ]
    cols = [('Ký hiệu', 16), ('Vị trí', 62), ('Kích thước R×C (mm)', 46), ('SL', 9), ('Vật liệu / loại', 82), ('Ghi chú', 82), ('Giai đoạn', 34)]
    y = table(sh, 30, 272, cols, rows, 1.8, 4.6)
    view_title(sh, 30, y - 5, 'BẢNG VẬT LIỆU HOÀN THIỆN', '–')
    rows2 = [
        ['Nhà chính (khách, ngủ, hành lang)', 'Giữ gạch men; đợt 2 nâng nền +0,45 lát mới', 'Xử lý chân tường ẩm: cạo, chống thấm ngược 1,2m, sơn chống kiềm + trắng ngà', 'Giữ trần thả', 'Lưới chống muỗi mọi cửa sổ'],
        ['Bếp + ăn (nhà phụ)', 'Láng vữa M75 xoa nhám (đợt 1 không lát gạch)', 'Gạch ống trát, sơn trắng ngà; len ốp gạch sau bếp cao 600', 'Túi khí cách nhiệt dưới tôn', 'Quạt trần đợt 2 (đợt 1 chờ móc + dây)'],
        ['WC', 'Gạch chống trơn R11 300×300 trên chống thấm 2 lớp', 'Ốp gạch 300×600 cao 1.800 khu tắm', 'Nhựa PVC +2.900', 'Xem KT-11'],
        ['Khu giặt – tắm', 'Láng vữa xoa nhám, không phễu sàn (khay hứng máy giặt)', 'Sơn chống ẩm; ốp gạch sau lavabo cao 1.200', 'Túi khí dưới tôn', 'Cảm biến rò nước (đợt 2)'],
        ['Ngoài nhà', 'Sân đá mi / xà bần lu chặt −0,05, dốc ra xa nhà về rãnh hở chân gờ, chảy ngang ra ao (KT-15)', 'Tường trắng ngà, gỗ nâu, mái xám đậm', '–', 'Ống đi nổi sơn chống nắng'],
    ]
    table(sh, 30, y - 10, [('Khu vực', 58), ('Sàn', 82), ('Tường', 100), ('Trần', 45), ('Ghi chú', 46)], rows2, 1.8, 4.6)


# ------------------------------------------------------------------ KT-14 RA SOAT
REVIEW = [
    ['1', 'Bậc lên WC', 'Chiếu nghỉ chỉ 0,5m trước cửa lùa, cao 0,5m: thai phụ đứng mở cửa dễ hụt chân.', 'Chiếu nghỉ 0,9×0,9m + 2 bậc 170/300 quay ra cửa hành lang D4 (27/12) + tay vịn; bậc làm tạm, nâng nền thì bỏ.', 'Cao', '+0,3–0,5tr'],
    ['2', 'Cửa D8 bếp → khu giặt', 'Cánh mở vào khu giặt quét sát góc bậc lên WC.', 'Đổi chiều mở về phía bếp, bản lề phía phải.', 'Cao', '0'],
    ['3', 'Kho chứa đồ', 'Kho chỉ có kệ sắt V ở P.ngủ 2 – sẽ thiếu chỗ khi phòng này thành phòng em bé.', 'Dùng tủ gỗ thấp 3 cánh, 4 tủ nhựa, kệ sắt lớn có sẵn dọc vách WC phía bếp; không đóng tủ kho mới (21/11).', 'Vừa', '0'],
    ['4', 'Lối vào hằng ngày', 'Ra vào thật sự qua cửa nhà phụ (sân xe) nhưng không có chỗ để giày, áo mưa, chìa khoá.', 'Kệ giày nhựa có sẵn + ghế đẩu dưới cửa sổ W1, móc treo; không đóng tủ (21/11).', 'Vừa', '~0,1tr'],
    ['5', 'Che mưa lối vào', 'Đi từ nhà xe/sân vào nhà phụ bị ướt; bệ rửa chân ngoài trời.', 'Mái hiên tôn 1,2m × 4,6m (chỉ che D7 + W1) trên khung sắt hộp, tận dụng tôn cũ. Hoãn đợt 2.', 'Vừa', '+1,5–2tr'],
    ['6', 'Bình gas', 'Lồng gas ngoài vách đè tuyến ống thoát; từ 27/12 nhà xe sát vách, xe chạy sát.', 'Bỏ lồng gas ngoài. Đợt 1: bình dưới gầm bàn văn phòng của bếp tạm. GĐ4: trong hộc tủ dưới bếp âm 1 gas + 1 từ, hộc có lỗ thoáng; báo rò gas +0,3.', 'Cao', '0'],
    ['7', 'Phòng ngủ 1', 'Phòng rộng 2,3m: tủ áo sau giường làm lối bên kia chỉ còn ~0,25m; dàn lạnh thổi thẳng đầu giường.', 'Bỏ tủ áo sang P.ngủ 2; giường đầu quay vách phải; dàn lạnh lên vách trước.', 'Cao', '0'],
    ['8', 'Dàn nóng máy lạnh', 'Theo vị trí dàn lạnh mới.', 'Dàn nóng ra cạnh vách trước P.ngủ 1, ống đồng ~1m, chân đế 400 + mái che.', 'Vừa', '−0,2tr (ống ngắn)'],
    ['9', 'Thông gió WC', 'WC 5,2m² chỉ có ô thoáng 0,3×0,3 – ẩm, mốc, mùi.', '1 cửa chớp lật O4 0,6×0,4 + quạt hút (bỏ O2: 1 ô là đủ).', 'Vừa', '+0,4tr'],
    ['10', 'Chiều cao cửa sau khi nâng nền', 'Đợt 2 nâng nền +0,45: cửa cao 2,2m chỉ còn 1,75m, phải đục lại.', 'Cửa xây mới đợt 1 (D7, D10) đặt lanh tô +2,65; cửa nhà chính (D3–D6) ghi chú đục nâng ở đợt 2.', 'Cao', '+0,3tr'],
    ['11', 'Đường đêm P.ngủ → WC', 'Chưa có công tắc 2 chiều hành lang, chưa có công tắc đầu giường (thuyết minh ghi "chưa sửa").', 'Công tắc 2 chiều (D5 ↔ D4) + công tắc đầu giường + đèn chân tường cảm biến mỗi chặng.', 'Cao', '+0,5tr'],
    ['12', 'Xe khách & nắp hầm', 'Cổng chính mở thẳng vào sân có hầm tự hoại (nắp nhô ~0,38m, cấm xe đè) – chỉ còn ~2,1m bên phải bể.', 'Cổng chính thành cửa đi bộ gỗ 1,2m (27/12); mọi xe vào cổng xe 4,5m, nhà xe cạnh nhà phụ. Bỏ dốc xe, ụ chắn bánh.', 'Vừa', '−2,5–3,5tr'],
    ['13', 'Phòng em bé', 'Vợ đang mang thai – chưa có phương án chỗ ngủ của bé.', 'P.ngủ 2 cạnh P.ngủ 1 chuẩn bị làm phòng em bé: dời kệ sắt, ổ cắm, rèm cản sáng.', 'Vừa', '+1tr'],
    ['14', 'Thống nhất tài liệu', 'Số liệu lệch giữa các trang (RCBO máy nước nóng, bồn nước, cao độ sân); điện, nước, mạng chỉ có ở phụ lục in từ web.', 'Chốt RCBO 25A + dây 4mm²; sân −0,05; bồn 1.000L a 15,35–16,45 (W3 không bị che). Bản v2.0 vẽ thêm E-01, E-02, N-01, N-02, M-01 đọc thẳng dữ liệu các trang web.', 'Thấp', '0'],
    ['15', 'Cửa sổ & thoát nước mặt', 'Cửa sổ nhỏ S2, S3 bí; lộ cao hơn nền 0,70m, nền chỉ cao hơn sân 5cm.', 'W1 dáng theo ảnh mẫu nhưng nhôm vân gỗ + kính 6,38 + hộp gỗ thông; W2 nhôm lùa đơn giản; gờ +0,80 chỉ đoạn a0–23 (làm móng tường rào đợt 2), rãnh hở chảy ngang ra ao, không bơm (KT-15).', 'Cao', '+8–11tr / +3–5tr'],
    ['16', '2 WC', 'Chỉ 1 WC chung cho tắm và đi vệ sinh: có người tắm là người khác phải chờ.', 'Đợt 1 làm 1 WC (tắm + bồn cầu). WC 2 (bồn cầu + lavabo, a 12,35–13,95) ở chỗ bếp tạm, xây sau khi nâng nền; Ø90 chờ sẵn trong nền WC 1, sàn WC 2 +0,50.', 'Vừa', '0 đợt 1 / ~6–9tr đợt 2'],
    ['17', 'Thông gió theo hướng', 'Phòng ngủ chỉ có cửa sổ hông phải, song song cả 2 mùa gió → đóng cửa phòng là bí; khoang mái tôn tích nhiệt.', 'W3 vách sau P.ngủ 2, O3 trên cửa D5/D6, O6 giữa 2 phòng, O7 hồi mái nhà phụ; S1 mở quay làm cánh đón gió (KT-16). O5 áp mái để đợt 2.', 'Cao', '+3–4,5tr'],
    ['18', 'Nắng hông trái', 'Vách bếp hướng Đông Nam nắng sáng gắt; 3 cây tán cao đề xuất trước đây sát ống thoát, bãi thấm.', 'Bỏ 3 cây (27/12); nhà xe 3,55×6,7m sát hông trái nhà phụ, mái che nắng sáng.', 'Vừa', '0'],
    ['19', 'Bàn làm việc lab', 'Bàn kê sát cửa sắt trước: không thực tế (chủ nhà 01/2027).', 'Bàn 2,0×1,2 sát vách phòng ngủ 1, tủ mạng cạnh bàn; bàn gỗ cũ làm bàn ăn đợt 1, chừa 0,8m trước tủ điện.', 'Cao', '0'],
    ['20', 'Kín đáo', 'Bông gió, khe thoáng hở: người ngoài nhìn vào, chui lọt (chủ nhà 01/2027).', 'Bỏ hết bông gió, khe thoáng; W1, W2 kính mờ + song trong; bỏ cửa D2, giữ cửa sổ cũ; khu giặt quạt hút + ô chớp có song.', 'Cao', '≈0'],
    ['21', 'Bếp tạm đợt 1', 'Nhà phụ phía trước để GĐ4, cần chỗ nấu ngay khi dọn vào; chủ nhà giữ bếp gas, tận dụng bàn gỗ.', 'Bếp tạm 2,9m trong khu giặt (KT-11): tủ lạnh → chậu → sơ chế → gas → đặt nồi, ghép tủ gỗ thấp + bàn văn phòng có sẵn.', 'Cao', '~2tr'],
    ['22', 'Hầm tự hoại', 'Bể nhựa 2.000L dễ nổi khi triều cao; bồn composite neo đã xét rồi bỏ.', 'Hầm xây gạch 3 ngăn ~3m³ (27/12; chủ nhà bỏ composite 02/01/2027). Tạm dừng đào tới khi đo triều cường + thử thấm (N-02).', 'Cao', 'nhóm bể ≈29,9tr'],
    ['23', 'Nắng, mưa tạt', 'Chưa tính nắng từng mặt; mưa Tây Nam tạt mặt sau.', 'Tính NOAA (01/01/2027): mái hắt 1,2m trên D10, S2; túi khí dưới tôn; ống xuống đầu sau máng; rèm 2 cửa sổ hông phải (KT-16).', 'Vừa', '+2,4tr'],
    ['24', 'Hai cửa ra sau sát nhau', 'Cửa D2 cuối hành lang cách cửa D10 khu giặt 0,4m, cùng ra vườn sau; phải phá bệ cửa sổ dưới lanh tô cũ.', 'Bỏ D2, giữ cửa sổ cũ S2 (02/01/2027); ra sau qua D4 → D10, thêm ~1,5m; bớt 1 cửa phải khoá.', 'Vừa', '−3,25tr'],
]


def sheet_review(sh):
    view_title(sh, 30, 280, 'RÀ SOÁT PHƯƠNG ÁN & TỐI ƯU CÔNG NĂNG SỬ DỤNG HẰNG NGÀY', '–')
    sh.text(30, 271, 'Rà soát theo tiêu chí: an toàn cho thai phụ và em bé – đường đi đêm – lối vào thật sự hằng ngày – chỗ chứa đồ – thông gió, nắng, mưa – kín đáo – không phải đập bỏ khi làm đợt 2.', 2.0)
    cols = [('#', 8), ('Hạng mục', 38), ('Vấn đề phát hiện', 132), ('Đề xuất (đã đưa vào bản vẽ)', 140), ('Ưu tiên', 16), ('Chi phí thêm', 46)]
    y = table(sh, 30, 266, cols, REVIEW, 1.9, 4.6)
    notes(sh, 30, y - 6, 'TỔNG HỢP', [
        'Gói tối thiểu dọn vào ở (22/12/2026, giá 02/01/2027 ≈149,0tr, trang Gói tối thiểu): điện, WC + khu giặt + bếp tạm, hầm, sơn, mái khu giặt, mái hắt sau. Nhà phụ phía trước, bếp lớn, sân, tường rào, nhà xe: GĐ4–GĐ6 (trang Tổng thể).',
        'Giữ nguyên: vị trí WC, bếp 1 dãy (GĐ4), hầm tự hoại sân trước bếp, tủ điện 24 module, mặt tiền kín đáo.',
        'Rà soát chi phí độc lập 21/11/2026 đã sửa vào bản vẽ: bỏ đóng tủ kho, tủ giày; nhà phụ không lát gạch; WC bồn cầu 2 khối, rèm tắm thay vách kính, bỏ O2; W1 vật liệu rẻ hơn giữ dáng; mái hắt sau chỉ 5m, mái hiên 4,6m; O5 dời đợt 2; cổng chính chỉ đi bộ; gờ chắn chỉ a0–23, rãnh hở thay B200; bồn nước bệ 0,5m + bơm tăng áp; cáp nguồn 2×16; bể tự hoại tấm lót chống nổi dày hơn. Chủ nhà chốt hoãn sang đợt 2: W3, O3, O6, D8, quạt trần, hộp + bệ gỗ W1, mái hiên trước, đá mặt bếp; D7 đổi nhôm hệ thường; chừa chỗ máy rửa chén.',
        'Chi phí thêm là ước tính sơ bộ, chưa có báo giá thợ địa phương.',
    ], 190, 1.85)


# ------------------------------------------------------------------ KT-00 BIA
def sheet_cover(sh, index_rows):
    sh.text(30, 268, PROJECT, 7, bold=True)
    sh.text(30, 258, 'HỒ SƠ BẢN VẼ CẢI TẠO – GÓI TỐI THIỂU DỌN VÀO Ở + PHƯƠNG ÁN HOÀN THIỆN', 3.6, bold=True, col=(.2, .2, .2))
    sh.text(30, 250, SITE + '   ·   Chủ nhà: ' + OWNER + '   ·   ' + DATE, 2.4, col=GRY)
    sh.image(30, 120, 210, 122, '/mnt/user-data/uploads/NHA_DUYEN_HAI_CAI_TAO/01_THIET_KE/3D_tong_quan.png')
    sh.text(30, 116, 'Phối cảnh tổng thể (trích mô hình 3D, bản 11/2026 – vị trí nhà xe, cổng đã đổi, xem KT-01)', 1.9, col=GRY)
    view_title(sh, 255, 270, 'DANH MỤC BẢN VẼ', '')
    table(sh, 255, 264, [('Ký hiệu', 20), ('Tên bản vẽ', 105), ('Tỉ lệ', 28)], index_rows, 1.8, 4.3)
    notes(sh, 30, 106, 'GHI CHÚ CHUNG', [
        'Đơn vị kích thước: mm; cao độ: m. ±0.000 = mặt nền nhà chính hiện trạng (thấp hơn mặt lộ 0,70m, cao hơn sân 0,05m – chủ nhà đo 19/11/2026).',
        'Bản v2.0 (02/01/2027) đồng bộ với các trang web của dự án. Tờ E-01, E-02 (điện), N-01, N-02 (nước), M-01 (mạng) đọc thẳng dữ liệu của he-thong.js và trang Tự làm điện, Nước, Mạng; phụ lục PDF in lại từ chính các trang đó.',
        'Giai đoạn: Đợt 1 = gói tối thiểu dọn vào ở (điện, WC + khu giặt + bếp tạm, hầm, sơn). GĐ4 nhà phụ + bếp lớn; GĐ5 tường, cổng, sân, nhà xe; GĐ6 tiện nghi (W3, O3, O6, camera…). Giá ở trang Gói tối thiểu, Tổng thể.',
        'Kích thước hiện trạng là ước tính từ mô hình – thợ/kỹ sư ĐO KIỂM TẠI CHỖ trước khi thi công, sai lệch báo lại để chỉnh bản vẽ.',
        'Hạng mục kết cấu (đục cửa D4, mái hắt, hầm tự hoại, PA sân thượng/lầu) cần kỹ sư có chứng chỉ kiểm tra và ký.',
        'Ô lục giác số xanh [n]: điểm tối ưu sau rà soát 19/11/2026, sửa theo rà soát chi phí 21/11/2026 (xem KT-04, KT-14).',
    ], 110, 1.85)
    notes(sh, 255, 158, 'GIẢ ĐỊNH CẦN XÁC NHẬN', [
        'Tường nhà chính dày 200, vách trong 100; tường mới gạch ống 100.',
        'Trần thả +3,3m; đỉnh tường +4,5m; mái nhà chính là tôn sau tường chắn mái (chưa khảo sát).',
        'Mặt lộ +0,70; sân −0,05; triều cao nhất −0,30 (chủ nhà đo 19/11). 27/12 chủ nhà báo triều cường lên gần mé nền nhà: hầm, bãi thấm tạm dừng tới khi đo lại. Thoát nước mặt: KT-15.',
        'Móng nhà chính chưa khảo sát (vẽ nét đứt tượng trưng).',
        'Hướng: tính từ sơ đồ GCN, cạnh giáp lộ phương vị 319,67° → mặt tiền nhìn 49,7° (Đông Bắc), mặt sau 229,7° (Tây Nam). Kiểm lại bằng la bàn khi đo.',
    ], 72, 1.85)
