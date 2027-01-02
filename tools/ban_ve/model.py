# Du lieu hinh hoc lay tu mo hinh 3D index.html (repo nha-duyen-hai, ban 17/11/2026).
# He toa do: a doc mat lo (trai -> phai khi dung ngoai lo nhin vao), b tu lo vao trong (ve phia song), z cao do (m).
# Cao do ±0.000 = nen nha chinh hien trang.

def W(ax, s0, s1, t0, t1, z1, kind, ops=(), z0=0.0, name=''):
    return dict(ax=ax, s0=s0, s1=s1, t0=t0, t1=t1, z0=z0, z1=z1, kind=kind, ops=list(ops), name=name)

# op: (s0, s1, z_bau, z_dinh, loai, ma, thong_so)
# loai: door (hinge 'lo'/'hi', swing +1/-1 theo truc t), door2, slide, win, arch, roll, vent
WALLS = [
    # ---- NHA CHINH (hien trang, tuong 200) ----
    W('x', 14.0, 18.0, 5.5, 5.7, 4.5, 'old', [(14.6, 17.4, 0.0, 3.0, 'roll', 'D1', None)], name='Tường trước nhà chính'),
    W('x', 14.0, 18.0, 18.3, 18.5, 4.5, 'old', [(14.35, 15.3, 0.9, 2.35, 'win', 'S2', None), (16.55, 17.75, 1.0, 2.2, 'win', 'W3', 'clear')], name='Tường sau nhà chính'),
    W('y', 5.7, 18.3, 14.0, 14.2, 4.5, 'old', [(8.4, 9.3, 0.0, 2.2, 'door', 'D3', ('hi', -1)), (16.7, 17.5, 0.0, 2.2, 'door', 'D4', ('lo', -1))], name='Tường hông trái nhà chính'),
    W('y', 5.7, 18.3, 17.8, 18.0, 4.5, 'old', [(6.7, 7.9, 1.0, 2.4, 'win', 'S1', None), (10.7, 11.9, 1.0, 2.4, 'win', 'S1', None), (14.7, 15.9, 1.0, 2.4, 'win', 'S1', None)], name='Tường hông phải'),
    W('x', 14.2, 17.8, 10.0, 10.1, 3.3, 'old_in', [(14.25, 15.35, 0.0, 2.5, 'arch', 'V1', None), (15.8, 17.5, 2.6, 3.0, 'vent', 'O1', None)], name='Vách khách–ngủ'),
    W('y', 10.1, 18.3, 15.4, 15.5, 3.3, 'old_in', [(10.7, 11.5, 0.0, 2.2, 'door', 'D5', ('lo', +1)), (14.8, 15.6, 0.0, 2.2, 'door', 'D6', ('hi', +1)), (10.7, 11.5, 2.35, 2.85, 'vent', 'O3', None), (14.8, 15.6, 2.35, 2.85, 'vent', 'O3', None)], name='Vách hành lang'),
    W('x', 15.5, 17.8, 14.1, 14.2, 3.3, 'old_in', [(15.7, 17.6, 2.6, 3.0, 'vent', 'O6', None)], name='Vách ngủ 1–ngủ 2'),
    # ---- NHA PHU (xay moi dot 1: gach ong 100 tren da kieng 200x200) ----
    W('x', 8.0, 14.0, 7.75, 7.85, 2.9, 'new', [(9.5, 11.5, 0.0, 2.65, 'door2', 'D7', 2.2), (11.8, 13.85, 0.9, 2.25, 'win', 'W1', 'mo')], name='Tường trước nhà phụ'),
    W('y', 7.85, 15.3, 7.95, 8.05, 2.95, 'new', [(10.45, 12.45, 1.35, 2.25, 'win', 'W2', 'mo')], name='Tường hông trái nhà phụ'),
    W('x', 10.05, 14.0, 18.4, 18.5, 2.9, 'new', [(13.1, 13.9, 0.0, 2.65, 'door', 'D10', ('hi', +1, 2.1))], name='Tường sau khu giặt'),
    W('x', 10.05, 14.0, 15.3, 15.35, 2.3, 'light', [(11.45, 12.25, 0.0, 2.1, 'door', 'D8', ('hi', -1))], name='Vách ngăn tôn bếp–khu giặt'),
    # Dot 1 chi xay WC 1 (tam + bon cau) san +0,5; hanh lang giat giu nen ±0. WC 2 de dot 2 (FUTURE_WALLS)
    W('x', 8.05, 10.05, 15.3, 15.4, 2.9, 'new', [], name='Tường WC phía bếp'),
    W('y', 15.4, 18.4, 9.95, 10.05, 2.9, 'new', [(16.8, 17.5, 0.52, 2.6, 'slide', 'D9', None)], name='Tường WC phía khu giặt'),
    W('y', 15.4, 18.35, 8.05, 8.15, 2.9, 'new', [(15.55, 16.15, 2.2, 2.6, 'vent', 'O4', None)], name='Tường WC hông trái'),
    W('x', 8.15, 9.95, 18.25, 18.35, 2.9, 'new', [], name='Tường sau WC'),
]
# WC 2 (bon cau) – chua xay o dot 1, chua cho de dot 2: (a0, a1, b0, b1)
FUTURE_WC2 = (12.35, 13.95, 15.4, 16.7)  # 27/12: nam dung cho bep tam, long ~1,5x1,15
COLS = [  # cot (a0,b0,w,d,z1,kind)
    (14.0, 2.5, .25, .25, 4.5, 'old'), (17.75, 2.5, .25, .25, 4.5, 'old'),
    (7.93, 7.77, .15, .15, 2.73, 'wood'), (7.93, 13.02, .15, .15, 2.73, 'wood'), (7.93, 18.22, .15, .15, 2.73, 'wood'),
]
# San: (a0,a1,b0,b1,z_mat,day,ten)
SLABS = [
    (14.0, 18.0, 2.5, 18.5, 0.0, .10, 'Nền nhà chính'),
    (7.95, 14.0, 7.75, 18.5, 0.0, .10, 'Nền nhà phụ'),
    (8.05, 10.05, 15.3, 18.4, 0.5, .10, 'Sàn WC +0,5'),
]
# Do dac/noi that: (a0,a1,b0,b1,z0,z1,ten,loai)
FURN = [
    (8.1, 9.3, 7.9, 8.3, 0, 1.8, 'Tủ chén', 'tu'),
    (7.05, 9.35, 7.33, 7.73, .3, .75, 'Ghế băng + kệ giày', 'tg'),  # 02/01/2027: ghe bang go cu tren hien gach tau +0,30
    (8.1, 8.8, 9.6, 10.3, 0, 1.75, 'Tủ lạnh', 'tl'),
    (8.1, 8.7, 10.4, 13.8, 0, .85, 'Mặt bếp', 'mb'),
    (8.1, 8.6, 12.55, 13.3, 2.0, 2.3, 'Hút mùi (đợt 2)', 'hm'),
    (10.7, 11.9, 10.6, 11.8, 0, .75, 'Bàn tròn inox Ø1,2', 'btr'),
    (8.4, 8.8, 17.55, 18.2, .5, .92, 'Bồn cầu WC 1', 'bc'),
    (8.25, 9.25, 15.55, 16.55, .5, .55, 'Khay tắm', 'kt'),
    (12.33, 12.95, 17.62, 18.34, 0, 1.73, 'Giặt + sấy', 'gs'),  # 27/12: ben phai lavabo, ong chinh bat dau canh may
    (11.62, 12.17, 18.0, 18.38, .65, .85, 'Lavabo', 'lv'),
    (16.2, 17.6, 6.35, 7.05, 0, .78, 'Bàn gỗ cũ', 'bgo'),  # 01/2027: roi khoi truoc tu dien, dot 1 lam ban an
    (16.38, 16.72, 7.23, 7.57, 0, .45, '', 'don'), (17.13, 17.47, 7.23, 7.57, 0, .45, '', 'don'), (16.73, 17.07, 5.88, 6.22, 0, .45, '', 'don'),
    (15.8, 17.8, 8.75, 9.95, 0, .76, 'Bàn làm việc 2,0×1,2', 'blv'),
    (15.32, 15.8, 9.51, 10.0, .9, 1.56, 'Tủ mạng', 'tm'),
    (15.75, 17.75, 12.0, 13.6, 0, .45, 'Giường 1,6×2,0', 'g'),
    (16.6, 17.8, 14.2, 14.75, 0, 1.9, 'Tủ áo trắng có sẵn', 'ta'),
    (16.6, 17.4, 10.1, 10.35, 2.4, 2.7, 'Dàn lạnh', 'ac'),
    (8.1, 10.5, 14.75, 15.3, 0, .9, 'Tủ nhựa có sẵn', 'tk'),
    (15.55, 16.75, 17.7, 18.3, 0, .78, 'Bàn thay tã', 'btt'),
    (13.4, 13.9, 11.0, 13.0, 0, 1.9, 'Kệ sắt có sẵn', 'ks'),
    (15.8, 17.8, 15.95, 17.15, 0, .45, 'Giường phụ 1,2×2,0', 'g2'),
    (15.6, 16.6, 14.3, 14.85, 0, 1.9, 'Tủ', 'ta2'),
]
# Site
LOT = [(0, 0), (53.45, 0), (53.84, 44.91), (10.0, 40.43)]  # theo GCN (map.html)
LAND = [(10.0, 40.43), (53.84, 44.91), (54.1, 69.0), (48.4, 72.9), (38.2, 74.1), (28.6, 73.9), (20.7, 72.3), (17.3, 70.0)]
POND = [(23, 0.8), (52.6, 0.8), (53.4, 65.5), (48, 68.5), (38, 70), (28.5, 69.8), (20.5, 68.3), (15.8, 64.5), (12.5, 46), (8.0, 32), (6.7, 26), (23, 26)]
BANDS = []  # 01/2027: bo dai bong gio nha phu (chu nha muon kin); giu bien cho section.py
GATES = [(3.2, 7.7, 'Cổng xe 4,5m'), (10.1, 11.5, 'Cửa đi bộ 1,2m')]
TANK = (8.3, 9.7, 1.7, 4.7)  # ham xay 3 ngan chot 27/12 (chu nha bo bon composite 02/01/2027)
SOAK = (1.0, 2.3, 2.0, 8.3)
WELL = (12.0, 19.75)
WTANK = (15.9, 20.1)  # bon nhua dung 1.000L tren be 0,5m; a15,35-16,45 de W3 (a16,55-17,75) khong bi che gio (KT-16)
CARPORT = (3.9, 7.9, 8.6, 15.3)  # nha xe 4,0x6,7 sat nha phu, goc truoc phai la san nuoc (02/01/2027)
OLD_PIT = (9.8, 19.4)
ROAD_Z = 0.7; YARD_Z = -0.05  # chu nha do 19/11/2026

# Vat the ngoai nha (cho mat dung/cat): (a0,a1,b0,b1,z0,z1,ten)
OUT = [
    (15.4, 16.4, 19.6, 20.6, 0, 0.5, 'Bệ gạch 0,5m'), (15.35, 16.45, 19.55, 20.65, 0.5, 1.7, 'Bồn nhựa 1.000L'),
    (18.0, 18.9, 9.6, 10.4, 0.4, 0.95, 'Dàn nóng'),
    (6.85, 7.95, 8.8, 10.2, -0.1, 0.27, 'Sàn nước'), (6.85, 7.78, 8.66, 8.71, -0.1, 1.85, 'Vách gỗ'),
]
ROOMS = [  # ten, a,b (tam nhan), dien tich m2 (thong thuy)
    ('HIÊN', 16.0, 4.0, 4.0 * 3.0), ('LAB PC', 16.0, 8.1, 3.6 * 4.3), ('HÀNH LANG', 14.8, 13.0, 1.2 * 8.2),
    ('P. NGỦ 1', 16.65, 10.9, 2.3 * 4.0), ('P. NGỦ 2 / KHO', 16.65, 15.6, 2.3 * 4.1),
    ('BẾP + ĂN', 11.2, 13.2, 5.95 * 7.45 - 3.4 * 0.0), ('KHU GIẶT', 12.6, 17.25, 3.95 * 3.05), ('WC + TẮM', 9.05, 16.75, 1.8 * 2.9),
]
