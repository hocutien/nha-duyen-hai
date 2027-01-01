from section import *


def callout(v, x, z, t, tx, tz, h=1.7, col=BLK):
    X, Y = v.P(x, z); TX, TY = v.P(tx, tz)
    sh = v.sh
    sh.circle(X, Y, .5, fill=col, edge=col, lw=.1)
    sh.line([(X, Y), (TX, TY)], .15, col, None, 'CHU')
    lines = t if isinstance(t, list) else [t]
    right = TX >= X
    w = max(stringWidth(l, 'F', fs(h)) / MM for l in lines)
    sh.line([(TX, TY), (TX + (w + 1) * (1 if right else -1), TY)], .15, col, None, 'CHU')
    for i, l in enumerate(lines):
        sh.text(TX + (0.5 if right else -0.5), TY + .6 - i * h * 1.4 if i == 0 else TY - .9 - i * h * 1.35 + h * .1, l, h, 'l' if right else 'r', 'b' if i == 0 else 't', col=col)


# Ham tu hoai xay gach 3 ngan (chot 27/12/2026; chu nha bo bon composite 02/01/2027). Nguon: nuoc.html#ham
# Cat doc theo b (ong vao o dau b 4,7 phia nha, ong ra o dau b 1,7 phia lo). z: m so voi nen nha.
HAM = dict(b0=1.7, b1=4.7, t=.2, vach=[(3.1, 3.2), (2.4, 2.5)], zl=-1.35, zd=-1.5, zt=.25, zn=.33,
           zin=.02, zout=-.05, zw=-.05)


def ham_long(v, det=False):
    """ve mat cat doc ham len View v (truc ngang = b, truc dung = z)"""
    H = HAM; b0, b1, t = H['b0'], H['b1'], H['t']
    v.rect(b0 - .1, H['zd'], b1 + .1, H['zl'], fill=CONC, edge=BLK, lw=.35, layer='HAM'); v.hatch(b0 - .1, H['zd'], b1 + .1, H['zl'], sp=1.4, col=GRY)
    for x0, x1 in ((b0, b0 + t), (b1 - t, b1)):
        v.rect(x0, H['zl'], x1, H['zt'], fill=(1, 1, 1), edge=BLK, lw=.45, layer='HAM'); v.hatch(x0, H['zl'], x1, H['zt'], sp=.9)
    v.rect(b0 - .04, H['zt'], b1 + .04, H['zn'], fill=CONC, edge=BLK, lw=.35, layer='HAM')
    v.rect(b0 + t, H['zl'], b1 - t, H['zw'], fill=(.86, .92, .95), edge=None, layer='HAM')
    for x0, x1 in H['vach']:
        v.rect(x0, H['zl'], x1, H['zt'] - .06, fill=(1, 1, 1), edge=BLK, lw=.35, layer='HAM')
    # lo vach 1 (-0,55) va vach 2 (cach day 20cm)
    v.rect(3.1, -.625, 3.2, -.475, fill=(.86, .92, .95), edge=BLK, lw=.15, layer='HAM')
    v.rect(2.4, H['zl'] + .2, 2.5, H['zl'] + .35, fill=(.86, .92, .95), edge=BLK, lw=.15, layer='HAM')
    # ngan 3: dan do cach day 30cm + da 4x6 day 60cm
    v.rect(b0 + t, H['zl'] + .3, 2.4, H['zl'] + .36, fill=CONC, edge=BLK, lw=.25, layer='HAM')
    v.rect(b0 + t, H['zl'] + .36, 2.4, H['zl'] + .96, fill=(.78, .76, .7), edge=BLK, lw=.2, layer='HAM'); v.hatch(b0 + t, H['zl'] + .36, 2.4, H['zl'] + .96, sp=.7, col=GRY, ang=-45)
    # nap tham moi ngan
    for c in (3.85, 2.8, 2.15): v.rect(c - .25, H['zn'], c + .25, H['zn'] + .04, fill=BLK, edge=BLK, layer='HAM')
    # ong vao (te ngap 40cm), ong ra (te ngap 20cm)
    v.line([(b1 + .6, H['zin'] + .045), (b1 - .35, H['zin'] + .045)], 1.2 if det else .7, (.42, .32, .25), None, 'ONG')
    v.line([(b1 - .35, H['zin'] + .2), (b1 - .35, H['zw'] - .4)], 1.2 if det else .7, (.42, .32, .25), None, 'ONG')
    v.line([(b0 - .6, H['zout'] + .045), (b0 + .35, H['zout'] + .045)], 1.2 if det else .7, (.42, .32, .25), None, 'ONG')
    v.line([(b0 + .35, H['zout'] + .2), (b0 + .35, H['zw'] - .2)], 1.2 if det else .7, (.42, .32, .25), None, 'ONG')
    v.line([(b0 - .8, -.3), (b1 + .8, -.3)], .2, BLU, [2, 1], 'HAM')
    h = 1.6 if det else 1.3
    v.text(3.85, -.75, '1. Chứa 1,3m', h, anc='c'); v.text(2.8, -.75, '2. Lắng 0,6', h, anc='c'); v.text(2.15, -.2, '3. Lọc', h, anc='c')
    if det:
        v.text(b1 + .65, -.27, 'Triều cao −0,30', 1.5, col=BLU, va='t')


def septic(S):
    v = S.v
    if S.plane == 'a' and S.cut and TANK[0] <= S.c <= TANK[1]:
        def f():
            v.poly([(HAM['b0'] - .3, -0.1), (HAM['b0'] - .05, HAM['zn'] + .02), (HAM['b1'] + .05, HAM['zn'] + .02), (HAM['b1'] + .3, -0.1)], fill=(.9, .85, .75), edge=BLK, lw=.2, layer='NEN')
            ham_long(v)
            v.text(3.2, -1.75, 'HẦM TỰ HOẠI XÂY GẠCH 3 NGĂN ~3m³ (xem N-02)', 1.5, anc='c', va='m', bold=True)
        S.cuts.append(f)


def sec_long(sh, name, c, oy, title, calls):
    S = Sec(sh, 'a', c, -1, True, 40, oy, 75, -3.0)
    building(S); septic(S); S.draw(); ground(S, -3.0, 21.0)
    v = S.v
    levels(S, -2.9, [(0, '±0.000 nền nhà'), (ROAD_Z, '+0.700 mặt lộ'), (3.3, '+3.300 trần'), (4.5, '+4.500')], 'r')
    v.dim_chain([0, 2.2, 3.3, 4.5], 20.6, False, -1)
    for args in calls: callout(v, *args)
    view_title(sh, 40, oy + 5.9 * 13.33, title, '1:75')


def sheet_long_sections(sh):
    sec_long(sh, 'A', 14.8, 190, 'MẶT CẮT A-A (dọc qua hành lang nhà chính, nhìn về hông trái)', [
        (4.0, 4.56, ['Mái hiện trạng: tôn sau tường chắn mái +4.500', '(giả định – khảo sát lại, chống dột trước khi vào ở)'], 5.5, 5.25),
        (12.0, 3.31, 'Trần thả nhựa hiện trạng +3.300', 12.5, 3.9),
        (18.4, 2.0, ['Cửa sau D2 950×2.400 (phá bệ cửa sổ cũ)', 'giữ lanh tô cũ, kỹ sư kiểm tra'], 19.5, 1.2),
        (19.2, 2.7, 'Mái hắt tôn 1,2m', 20.0, 3.3),
        (9.0, -0.05, 'Nền BT hiện trạng + gạch men; đợt 2 nâng +0.450', 9.5, -0.6),
    ])
    sec_long(sh, 'B', 9.0, 84, 'MẶT CẮT B-B (dọc qua hầm tự hoại – bếp – WC, nhìn về hông trái)', [
        (16.5, 0.45, ['Sàn WC +0.500: gạch chống trơn 300×300 / vữa / chống thấm', '2 lớp lật tường 300 (khu tắm 1.800) / BT lót 80 / cát đầm'], 17.5, -0.65),
        (12.0, zroof_annex(9.0) + .02, ['Mái tôn cũ dốc ~10% về hông trái, xà gồ gỗ cũ,', 'cách nhiệt túi khí dưới tôn'], 12.5, 3.85),
        (7.8, 2.6, ['Tường gạch ống 100 trát 2 mặt (mới)', 'trên đà kiềng BTCT 200×200'], 5.0, 3.6),
        (3.2, 0.37, ['Nắp hầm BT +0,33, nhô ~0,38 trên sân,', 'chỉ cửa đi bộ, không xe lên [12]'], 0.0, 2.3),
        (17.0, 2.9, 'Trần nhựa WC +2.900', 19.5, 3.4),
    ])


def sec_cross(sh, c, title, calls, extra=None):
    S = Sec(sh, 'b', c, +1, True, 30, 110, 50, 5.0, z0=-0.9)
    building(S); S.draw(); ground(S, 5.0, 20.0, road=False)
    v = S.v
    levels(S, 5.1, [(0, '±0.000'), (0.5, '+0.500'), (2.9, '+2.900'), (3.3, '+3.300'), (4.5, '+4.500')], 'r')
    v.dim_chain([-0.1, 0, 1.0, 2.4, 3.3, 4.5, 4.62], 19.6, False, -1)
    v.dim_chain([7.95, 8.05, 14.0, 14.2, 15.4, 15.5, 17.8, 18.0], -0.75, True, -1)
    for args in calls: callout(v, *args)
    if extra: extra(S)
    view_title(sh, 33, 283, title, '1:50')


def sheet_sec_C(sh):
    sec_cross(sh, 11.2, 'MẶT CẮT C-C (ngang qua bếp – bàn ăn – hành lang – phòng ngủ 1)', [
        (8.4, 0.85, ['Bếp GĐ4: mặt đá cao 850, sâu 600', 'chậu đôi dưới cửa sổ W2'], 9.3, 1.9),
        (8.0, 1.5, ['Cửa sổ W2 nhôm thường lùa', '2.000×900, đáy +1.350'], 7.4, 2.1),
        (8.0, 2.65, ['Tường gạch xây kín tới mái (bỏ bông gió),', 'thoát nóng qua chớp hồi O7 có song'], 9.0, 4.4),
        (11.0, zroof_annex(11.0) + .02, ['Mái tôn cũ dốc ~10%, xà gồ gỗ cũ,', 'cách nhiệt túi khí dưới tôn'], 10.0, 5.0),
        (17.9, 1.7, ['Cửa sổ S1 hiện trạng 1.200×1.400', 'thêm lưới chống muỗi; 1 ô mở khoá thoát hiểm'], 18.3, 4.25),
        (11.3, 0.75, 'Bàn tròn inox Ø1.200 có sẵn', 12.0, 1.4),
    ])
    notes(sh, 330, 280, 'GHI CHÚ C-C', [
        'Nhà phụ: nền ±0.000 giữ nền nhà tạm cũ, láng vữa xoa nhám (không lát gạch).',
        'Mái nhà phụ gác cột gỗ cũ, tường xây mới không đỡ mái; khe giữa đỉnh tường và mái bịt kín bằng tôn diềm + keo (chủ nhà muốn kín, 01/2027), thoát nóng qua O7 có song.',
        'Lối đi bếp – bàn ăn ≥1,75m (chuẩn NKBA ≥1,07).',
        'Máy hút mùi (đợt 2, sau nâng nền) đáy +2.000 (cách mặt bếp mới +1.300 là 700), ống thải xuyên tường trái tâm +2.300.',
        'Đợt 2: nâng nền nhà chính + nhà phụ +0.450 → trần nhà chính còn 2,85m; cửa nhà phụ lanh tô +2.650 còn 2,2m.',
    ], 36, 1.75)


def steps_beyond(S):
    # chieu nghi + 2 bac (b 16,7-17,6) nam sau mat cat, nhin thay
    v = S.v
    for a0, a1, z in [(10.05, 10.95, .5), (10.95, 11.25, .34), (11.25, 11.55, .17)]: v.rect(a0, 0, a1, z, edge=GRY, lw=.3)
    v.line([(10.1, .5), (10.1, 1.4), (10.95, 1.4), (11.55, 1.07), (11.65, 1.07), (11.65, 0)], .5, BLU)
    v.text(10.15, 1.6, 'Tay vịn inox Ø32 cao 900', 1.5, col=BLU); v.text(10.5, .2, 'chiếu nghỉ +0,5', 1.2, anc='c', col=GRY)


def sheet_sec_D(sh):
    sec_cross(sh, 16.2, 'MẶT CẮT D-D (ngang qua WC – khu giặt – hành lang – phòng ngủ 2)', [
        (13.1, 0.3, ['Khu giặt nền ±0.000; chỗ chừa WC 2 (đợt 2)', 'sát tường nhà chính'], 14.6, 3.4),
        (8.75, 0.55, ['Khay tắm, phễu thu', 'có bẫy mùi'], 7.4, 1.3),
        (10.0, zroof_annex(10.0) + .02, ['Mái tôn cũ dốc ~10%, xà gồ gỗ cũ,', 'cách nhiệt túi khí dưới tôn'], 9.0, 4.6),
        (16.8, 0.45, 'Giường phụ / nôi em bé ([13])', 18.2, 1.0),
    ], extra=steps_beyond)
    notes(sh, 330, 280, 'GHI CHÚ D-D', [
        'Đường đêm P.ngủ → WC: hành lang 1,2m → cửa D4 → khu giặt → 2 bậc 170 (lên từ phía D4) → chiếu nghỉ 900×900 +0,5 → cửa lùa D9. Đèn cảm biến chân tường mỗi chặng.',
        'Bậc làm tạm: khung gạch + cát + tấm đan rời (KT-11), không liên kết sàn WC; đợt 2 nâng nền +0,45 thì nhấc tấm đan, lấp cát, WC chỉ còn cao hơn 5cm.',
        'Ống thoát chính Ø90 dọc vách sau dưới sàn WC (đáy +0,31 → +0,25) ra hông trái; nắp kiểm tra ở góc (N-01).',
        'Máy nước nóng trực tiếp 4,5kW treo đáy cao 1,4m so sàn WC, ngoài tia nước.',
    ], 36, 1.75)
