# Bàn giao – Nhà Duyên Hải (cải tạo để dọn vào ở)

Tài liệu này giúp người khác hoặc một tài khoản Claude khác tiếp tục làm mà không cần đọc lại lịch sử chat.

## 1. Mục tiêu
- Chủ nhà là Tiến. Hai vợ chồng dọn vào ở sớm; **vợ đang mang thai**.
- Ngân sách đợt 1 khoảng **100–115tr**. Dự toán chi tiết (bóc tách 152 dòng, đơn giá Thông báo 561/TB-SXD Vĩnh Long PL II KV10 + PL IV, kỳ 01–15/9/2026) = **~145,6tr** gồm VAT + 10% dự phòng (bản 17/11), vượt mốc 100tr ~45tr: chủ nhà cần chọn hạng mục để dời sang đợt 2. Nguồn số liệu: `tools/dutoan.py` → `tools/out/dutoan.json`; bảng tính Sheets https://claude.ai/artifact/B8LPuDUHWvyX6ktExjic4L. Đã bỏ ổ sạc xe điện và mua bình nóng lạnh (chủ nhà không có xe điện, đã có bình). Máy nước nóng là Panasonic DH-4VP1VW trực tiếp 4500W có bơm (đồ cũ, có sen) nên vòi sen không cần bơm tăng áp; bơm tăng áp chỉ lắp nếu máy giặt thiếu áp (đợt 2). Đợt 2: 30–46tr thiết bị + nhà xe + san lấp ao 50–80tr + tường mặt tiền 70–110tr.
- Mọi việc làm ở đợt 1 phải dùng tiếp được khi nâng cấp về sau, không phải đập bỏ.
- Thửa 320, tờ 51 (số cũ 595), 2.064,2m² theo GCN, cạnh 53,45 / 44,91 / 44,07 / 41,65m. Phía sau giáp sông lớn; phần đất sát sông (~1.200m²) chưa được cấp GCN.

## 2. Nguyên tắc đợt 1
1. Vào ở sớm và an toàn. Hạng mục không phục vụ việc vào ở thì để sang đợt 2.
2. Tận dụng đồ có sẵn: tủ lạnh, máy giặt, máy sấy, **1** máy lạnh 1,5HP (không mua thêm), tôn, cột gỗ, cửa sắt cũ.
3. Không phải làm lại về sau:
   - ổ cắm cao ≥1m, vì nền nhà sẽ nâng +0,45m và sân +0,5m;
   - sàn WC +0,5m;
   - hộp công tắc có dây N để lắp Zigbee;
   - ống chờ cho mạng, camera và đường lên mái;
   - tủ điện 24 module, chừa module dự phòng cho máy lạnh thứ hai, bơm tăng áp, nhà xe.
4. An toàn trước, thẩm mỹ sau:
   - điện: RCBO, nối đất, chống sét lan truyền;
   - bể tự hoại cách giếng ≥15m (hiện ~15,9m);
   - chữa cháy: báo khói, báo rò gas, 2 bình chữa cháy 4kg, ô cửa sổ thoát hiểm;
   - thai phụ: lưới chống muỗi, gạch chống trơn, tay vịn, đèn cảm biến đêm.
5. Phần âm (điện, nước, mạng, chống thấm, bể tự hoại) làm đúng một lần. Phần hoàn thiện làm dần.
6. Không còn bụi hay hoá chất khi vợ đã vào ở: làm xong phần bụi và phần sơn/keo, thông gió ≥2 tuần rồi mới dọn vào.
7. Công năng theo cách dùng thật:
   - cửa WC không nhìn ra bàn ăn;
   - khu tắm sát máy giặt + sấy, **không làm phòng giặt riêng**;
   - đường đi đêm từ phòng ngủ đến WC ngắn và có đèn.
8. Hạng mục phụ (nhà xe, mái che) ưu tiên vật liệu rẻ, khung gỗ bắt bulông, để sau này sửa hoặc dời dễ.
9. Ống đi nổi, dễ kiểm tra. Thử áp ống nước và đo cách điện trước khi che lại.
10. Làm đúng ranh GCN và đúng thủ tục: xả thải, san lấp ao, sửa nhà.
11. Số liệu là ước tính, phải hỏi giá thợ địa phương. PA A và PA B cần kỹ sư kiểm tra kết cấu.

## 3. Quyết định đã chốt (đừng đổi lại nếu chủ nhà chưa đồng ý)
- **Bếp:** bếp từ đôi (mạch R1, RCBO 32A, dây 4mm², đợt 2) cộng bếp gas đơn dự phòng; bình gas đặt trong lồng ngoài vách. Thứ tự trên bàn: tủ lạnh → chậu → sơ chế 90cm → bếp. Ổ cắm mặt bếp cách chậu ≥0,6m.
- **WC:**
  - xây tại chỗ WC cũ, sàn +0,5m;
  - **cửa lùa** quay vào khu giặt;
  - lên WC: chiếu nghỉ 0,5m, rồi 2 bậc ~17cm, có tay vịn;
  - quạt hút thổi ra vách ngoài;
  - máy giặt + sấy đặt chồng cạnh WC; lavabo ngoài; cửa sau ra dây phơi.
- **Thoát nước (chốt 17/11):** bể tự hoại nhựa 2.000L nằm ngang có ngăn lọc, ở sân trước bếp, trục dọc vào trong (a 8,4–9,6; b 2,3–4,6), cách giếng ≥15,3m, nắp nhô ~0,35m đắp đất, không cho xe lên. Ống chính Ø90 dốc 1,5% từ khu giặt → dưới sàn WC → đi nổi chân tường hông trái → bể; đầu ra bể ≈ 0,0 (cao hơn triều cao nhất −0,3). Co lơi 45° mọi chỗ rẽ, chếch Y nhập nhánh, thông hơi Ø60 ở đầu tuyến sau WC. Khu giặt không phễu sàn; bệ rửa chân cao 0,3m; rửa xe không vào bể. Bãi thấm dự kiến ~10m² dọc rào trái, **chốt kích thước sau khi thử thấm**. Hầm cũ hút sạch, rắc vôi, lấp cát, đậy bê tông.
- **Điện:** CB tổng 63A, cáp CVV 2×25 chôn trong HDPE Ø50 (cần công tơ ≥63A), 1 cọc tiếp địa, 9 mạch C1–C4, R1–R5. Chống giật mọi mạch: RCCB 63A #1 cho C1–C3; RCBO riêng C4 tủ mạng, R2 bếp, R4 máy nước nóng 4500W (25A, dây 4mm² ống riêng); RCCB 63A #2 cho R3, R5. R5 ngoài trời CVV 3×2,5 có PE. Tủ 24 module. Chi tiết trang dien.html.
- **Mạng:**
  - cáp quang từ cột vào tủ mạng ở phòng khách cạnh bàn làm việc, gồm ONT, MikroTik hEX (RB750), switch thường có sẵn, NAS DS220j + WD, UPS; PC i7-6700 ở bàn làm việc cắm thẳng switch; không dùng Lenovo M720q, không mua switch PoE (camera dùng nguồn PoE rời);
  - **không dùng Aruba**: wifi bằng 2 Xiaomi BE6500 chế độ AP nối dây (phòng khách cạnh TV, kệ cao ở bếp);
  - ~80m CAT6 có sẵn, có ống chờ cho camera.
- **Nhà xe:** góc trước bên trái, 5,7×7,1m, xe vào bằng cổng phụ 4,5m.
  - Kết cấu: 4 cột gỗ 12×12 trên đế bê tông rời (chân sắt U bắt bulông), đà và xà gồ gỗ nối bulông và ke, tôn cũ, nền đá mi. Tháo và dời được, không đổ bê tông.
  - Sedan ≤4,7×1,8m lùi vào, đầu xe ra cổng. 4 xe máy xếp so le sát rào trái, cách nhau 0,55m.
  - Sân trước bếp để trống làm lối đi và chỗ xe khách.
- **Cây (chủ nhà thích kiểu rừng nhiệt đới, cây to):** 3 tầng.
  - Tầng trên: mù u ×3, còng ×2, trên ụ đất cao +0,5m. Còng cách nhà ≥12m.
  - Tầng giữa: cau ×4 hông phải, chuối ×4 bụi phía sau cạnh hố ga nước xám.
  - Tầng dưới: môn, ráy.
  - Thêm phi lao bờ sông, bông giấy rào mặt tiền. Không trồng trúc đào.
- **Mặt tiền (chốt 15/11):** không trồng cây giáp lộ (chủ nhà không thích rào bông giấy). Đợt 1: nâng nền mí lộ + rào kẽm gai tạm. Đợt sau: tường xây kín, bỏ 5 ô bông gió (01/2027: chủ nhà muốn kín, không nhìn vào, không đột nhập), cổng gỗ kín (nhóm `fut`).
- **Nhà phụ:** vách kín lên mái, **không bông gió** (01/2027, chủ nhà muốn kín; thoát nóng bằng 2 chớp hồi nhôm có song + quạt hút bếp), cách nhiệt dưới tôn, 2 quạt trần (bàn ăn; khu bếp gần cửa, cách bếp gas >3m).
- **Gió:** mặt tiền hướng Đông Bắc, phía sông Tây Nam. Gió mùa mưa Tây Nam thổi qua vườn sau vào nhà; cửa sau nhà chính làm đợt 1, mái hắt 1,2m cho cả 2 cửa sau. Không làm giàn leo.
- **Thẩm mỹ:** tường trắng ngà, gỗ nâu (nhà xe, lam gỗ mặt bếp), mái xám đậm, cổng song sắt nâu.
- **Ban công trên cao:** hai phương án, chưa chọn.
  - PA A: sân thượng trên mái nhà chính, 32–53tr.
  - PA B: lầu gỗ kiểu Hà Giang trên nhà tạm, 50–80tr (bản đầy đủ 130–220tr).

## 4. Tệp trong repo
| Tệp | Nội dung |
|---|---|
| `index.html` | Trang 3D (three.js r128, một tệp duy nhất). Là nguồn chính của mọi thứ. Panel Thuyết minh nằm trong `<div id="tmp">`. |
| `map.html` | Bản đồ thực địa (Leaflet), có `ORIGIN`, `BRG0`, danh sách khối `F` và điểm `P`. Hàm `toLL(a,b)` đổi toạ độ công trình sang kinh/vĩ độ. |
| `phuong-an.kml` | Lớp 2D cho Google Earth, bản đồ (repo Tracuu không còn dùng). |
| `nha-duyen-hai-3d.kmz` | Mô hình 3D chi tiết cho Google Earth (~14.000 tam giác, gồm thư mục Đợt 1, PA A, PA B). |
| `tools/genkml.js` | `map.html` → `phuong-an.kml` |
| `tools/export_kmz.py` | `index.html` + `map.html` → `nha-duyen-hai-3d.kmz` |
| `tools/budget.py` | Danh sách hạng mục đợt 1 và đợt 2 → bảng HTML trong `tools/out/b1.html`, `b2.html`, dán vào Thuyết minh mục 11. |
| `tools/dutoan.py` | Dự toán chi tiết (nguồn số liệu tiền) → `tools/out/dutoan.json`. |
| `tools/sodo_dien.py`, `sodo_nuoc.py`, `sodo_mang.py` (+ `plan_common.py`) | Đọc `index.html` + `out/dutoan.json`, sinh lại `dien.html`, `nuoc.html`, `mang.html`. |
| `tools/check_render.py` | Mở trang ở chế độ ẩn, báo lỗi JS, chụp ảnh các góc nhìn vào `tools/out/`. |

Cách vẽ chân thật trong `index.html`:
- `mat(màu)` tra bảng `MT` theo mã màu để gán vân (`TEX`: plaster, brick, wood, ton, gravel, grass, asphalt, concrete, tile), độ nhám và độ kim loại. Muốn thêm vật liệu mới thì thêm dòng `mt([...],{...})`.
- Cuối trang có một bước tính UV theo mét và bật bóng đổ cho mọi khối gần nhà.
- Mặt trời đặt ở hướng 245°, cao 42° (khoảng 15h).
- Hàm vẽ cây: `bigTree(a,b,tỉ_lệ,'cong'|'muu')`, `cau`, `chuoi`, `ray`, `phiLao`, `mound` (ụ đất). Hàng rào cây: `hedge`. Cổng song: `gate`.

Hệ toạ độ trong `index.html`:
- `a` chạy dọc mặt lộ, `b` chạy từ lộ vào trong (về phía sông), `z` là cao độ (m).
- Nhóm `site` được xoay theo góc PHI; điểm (a, b, z) nằm ở vị trí mesh (a, z, −b).
- Hàm tiện ích: `box`, `wall`, `pipe`, `label(text,a,b,z,parent)`.
- Các nhóm: `mep` (điện nước), `fut` (cao độ tương lai), `optA`, `optB`, `treeObjs`.

## 5. Sửa và xuất lại
```bash
cd tools && npm i three@0.128.0 && pip install playwright   # chỉ làm lần đầu
python3 check_render.py           # phải in "Không lỗi JS"
node genkml.js                    # khi sửa map.html
python3 export_kmz.py             # khi sửa khối nhà trong index.html
python3 dutoan.py && python3 budget.py   # khi sửa giá; dán out/b1.html vào index.html mục 11
python3 sodo_dien.py && python3 sodo_nuoc.py && python3 sodo_mang.py   # sinh lại 3 trang chi tiết
```
- Nếu Chrome không nằm ở `/usr/bin/google-chrome`, đặt biến môi trường `CHROME=<đường dẫn>`.
- Đăng web: push lên nhánh `main`, GitHub Pages tự cập nhật trang https://hocutien.github.io/nha-duyen-hai/.
- Có một bản artifact trên claude.ai (slug `f920515a-088f-4da2-9912-090238ba537a`) chỉ tài khoản gốc sửa được. Tài khoản khác dùng GitHub Pages.

## 6. Việc còn dở / có thể làm tiếp
- [ ] Đo tại chỗ (Thuyết minh mục 14):
  - cao độ nền so với mặt lộ;
  - trần thả;
  - vị trí giếng và hầm cũ;
  - khoảng cách đến cột điện;
  - công tơ điện (≥80A?);
  - kiểm tra nước giếng (nitrat, asen, vi sinh).
- [ ] Hỏi giá 2–3 thợ địa phương để thay giá ước tính trong `tools/budget.py`.
- [ ] Tải Phụ lục II của Thông báo 573/TB-SXD (Sở Xây dựng Vĩnh Long, giá vật liệu khu vực Trà Vinh cũ) rồi thay giá vật liệu trong `tools/budget.py`.
- [ ] Hỏi giá cây bàng Đài Loan, mù u, phi lao, bông giấy ở vựa Chợ Lách hoặc Trà Vinh.
- [ ] Chọn PA A hay PA B, rồi nhờ kỹ sư kiểm tra kết cấu (dầm mái nhà chính, hoặc cột nhà tạm).
- [ ] Danh sách kiểm tra in cho thợ: thử áp, đo cách điện, chụp ảnh đường ống trước khi che.
- [ ] Đợt 2: kệ V lỗ phòng kho; đục cửa sau hành lang; sơn; san lấp ao; nâng nền +0,45m và sân +0,5m; switch PoE và camera; cảm biến rò nước.
- [ ] Nếu sửa vị trí khối nhà: chạy lại `export_kmz.py`, và cập nhật `F`/`P` trong `map.html` rồi chạy `genkml.js`.

## 7. Repo liên quan
- `hocutien/Tracuu`: từng nạp `phuong-an.kml` qua nút “Lớp nhà Duyên Hải”; đã gỡ hẳn ngày 22/12/2026 theo yêu cầu chủ nhà.
- `hocutien/quyhoach`: **không** nhúng nhà vào repo này (đã từng làm nhầm và đã revert).

## 8. Lịch sử audit (đợt tự kiểm tra 15/11/2026)
Đã sửa:
- Ổ cắm bếp đặt quá sát chậu (0,35m) → dời ra ≥0,6m.
- Cửa WC mở ra ngoài quét ngang bậc, dễ té → đổi sang cửa lùa, thêm chiếu nghỉ 0,5m.
- Kệ khăn chắn đường cửa → dời sang vách ngăn.
- Cây che mất nắng dây phơi → dời cây ra xa.
- Các hạng mục đợt 2 còn ghi như đợt 1 → ghi rõ “đợt 2”.
- Thiếu hạng mục cho thai phụ (lưới chống muỗi, đèn cảm biến đêm, chống trơn) → đã thêm vào dự toán và vào mô hình.
- README ghi giá cũ → đã cập nhật.
- Tệp `phuong-an-3d.kml` dạng khối lỗi thời → đã xoá.
- Các script nằm ngoài repo → đã chuyển vào `tools/`.

- 15/11 tối: nhà xe chuyển vào lớp `fut` (đợt 2, bật nút Tương lai). Ống thông hơi bể tự hoại dời từ giữa cửa nhà phụ (10,9; 7,68) lên góc trái nhà chính (13,88; 6,0), cao 5,3m. Ống âm (đáy dưới +0,45m) trong nhóm `mep` dùng depthTest=false để hiện xuyên nền; thêm 2 hố thu + ống Ø114 ra ao, hố ga góc rẽ ống xí, bơm tăng áp.
- 15/11 khuya: gói vào ở. Nhà phụ: vách gạch ống 10cm trát (vách trái b7,85–15,3; vách sau a11,35–14; mặt trước) trên đà kiềng, dải bông gió xi măng tháo từ nhà 914 (màu xám, `bong(...,col)`), 1 quạt trần (17/11: bỏ 2 quả cầu hút nhiệt). Mí lộ + rào tạm chuyển vào lớp `fut`. Máy giặt–sấy trên giá chồng, ống thoát hơi Ø100. Bàn làm việc ở phòng khách, kệ sắt + tủ mạng ở phòng kho. Dự toán: loại `Tự làm` (0đ, ghi tiết kiệm), `Đồ cũ` (0đ); nhóm `Đợt 2 – ...` không cộng vào đợt 1.
- 17/11: rà soát độc lập 2 lượt (Docs "Rà soát thiết kế điện – nước – mạng"). Đã sửa: bỏ Aruba; dời bể về sân trước bếp, ống chính 19m dốc 1,5% đi nổi, bỏ nắp lật/hố ga/phễu sàn khu giặt, ống cấp lên trên ống thoát, máy nước nóng trực tiếp 4500W; điện thêm RCCB #2 cho C1–C3, RCBO C4, R4 4mm² + 32A, R5 3×2,5, tủ 24 module. Script sodo_* đổi sang đường dẫn tương đối. Còn chờ: thử thấm (chốt bãi thấm), công tơ (chốt cáp nguồn), model máy giặt, cao độ ống bồn cầu; bảng nhánh công tắc C1 (dây đảo chiều, công tắc đầu giường) chưa sửa.
- 22/12: chủ nhà chọn làm **tối thiểu để vào ở**: điện, WC có chỗ máy giặt đúng thiết kế, sơn lại phòng. Trang `toi-thieu.html` (dữ liệu giá nằm trong hằng `G`, chưa nối với `tools/dutoan.py`). Nhà phụ phía trước (bếp, ăn) để sau; mái chỉ che WC + giặt. `index.html`: nhóm `minHide` (ẩn) và `minG` (mái, vách riêng), hàm `setMin()`; `?che-do=hoan-thien` mở bản đầy đủ. Bếp tạm ở chỗ chừa WC 2 đã chốt 22/12.
- 27/12: rà công năng khu WC, giặt, bếp tạm. **Mục này thay cho mục 3 ở chỗ khác nhau:** bậc WC quay ra cửa hành lang (a 10,95–11,55; b 16,7–17,6); máy giặt + sấy ở a 12,33–12,95, bên phải lavabo; ống chính Ø90 bắt đầu cạnh máy (a 12,25; b 18,17); tủ lạnh cạnh bếp tạm, ổ O19; chậu bếp tạm thoát Ø60 trong nền WC (b 15,47); vách trước chừa khe thoáng 0,3m. Chủ nhà chốt thêm: sơn hành lang, dời máy lạnh cũ về phòng ngủ 1 ngay giai đoạn 1 (mạch C3).
- `he-thong.js` là nguồn dữ liệu chung điểm điện, mạng cho `index.html`, `dien-tu-lam.html`, `mang.html`, `nuoc.html`. `dien.html` chỉ còn chuyển hướng. **Không chạy lại `tools/sodo_*.py`**, vì sẽ ghi đè các trang mới bằng bản cũ. KT-04, KT-11 (PDF, DXF) và KMZ chưa cập nhật bố trí khu giặt.
- 27/12 (chiều): thêm trang `tong-the.html`. Chủ nhà chốt mặt bằng mới: nhà xe 3,6×6,7m cạnh nhà phụ, cửa đi bộ 1,2m, tường 16,5m cao 2m, giữ ao, bỏ san lấp ao, bỏ bình gas ngoài vách; nâng nền 0,45m làm sau. Cửa sổ cuối hành lang bỏ, mở thành cửa ra sau ngay gói tối thiểu. **Mục này thay cho mục 3 ở chỗ khác nhau.**
- Ảnh trong `anh/` dựng bằng Blender (`pip install bpy`), mã ở `tools/phoi_canh/` (sửa lại đường dẫn `/home/claude/r3d` trước khi chạy; `python3 khach.py` ra bản nháp, thêm `full` ra bản nét, 3–13 phút mỗi ảnh). `nha.py` là nhà chính theo ảnh chụp thật.
- **Chưa khớp, chờ chủ nhà đo:** lòng nhà rộng hơn 4m; mái nhà chính là mái tôn dốc về sau (mô hình 3D web còn vẽ mái bằng); hai cửa phòng ngủ lệch về sau khoảng 2,5m; trần phía sau ước 2,5–2,7m nên phải xét lại việc nâng nền. Sau khi có số đo thì sửa `he-thong.js`, `index.html`, mặt bằng, PDF.

- 27/12 (tối): chủ nhà chốt **hầm tự hoại xây gạch 3 ngăn** (1,4×3,0m; a 8,3–9,7; b 1,7–4,7; đáy lòng −1,35; vào +0,02, ra −0,05) thay bể nhựa. Ống chính hạ 5cm (đầu +0,31). Chờ WC 2: Ø90 sát vách trước b 15,47, đi trong nền WC 1, đầu chờ a 12,55 đáy +0,28, sàn WC 2 +0,50. Bậc WC làm tạm, nâng nền khu giặt thì bỏ. Bục bước qua ống ở sân tại (8,1; 5,9). Vỏ nhà chính trong mô hình 3D dựng lại theo ảnh thật (`vat-lieu/`). PDF, DXF, KMZ vẫn cũ. Xem `nuoc.html`.
- 27/12 (tối, 2): chủ nhà báo **triều cường lên gần mé nền nhà**, dự định đắp đất phía sau làm bờ đê. Trang Nước, Gói tối thiểu có cảnh báo tạm dừng hầm, bãi thấm tới khi đo lại. Vườn sau nhiệt đới rậm, xưởng gỗ 5,4×3,6m (a 6,0–11,4; b 20,2–23,8; sàn +0,45) chia xưởng và lab PC: ảnh dựng bằng `tools/phoi_canh/vuon.py`.
- 27/12 (tối, 3): `index.html` giờ là trang **đi trong nhà** (13 ảnh 360° trong `pano/`, 2048×1024, mũi tên giữa các phòng, khai báo ở hằng `P`). Mô hình 3D xoay cũ chuyển sang `mo-hinh.html`. Dựng lại ảnh: `tools/phoi_canh/toan.py net [san,khach,...]` (3–5 phút mỗi điểm, chạy `thu` để thử nhanh, xoá `.xong` để dựng lại).
- 27/12 (tối, 4): chủ nhà chốt **phòng khách thành lab PC** (vách kính chữ L làm sau), xưởng còn 1 phòng 19m². Vẽ WC 2 (a 12,35–13,95; b 15,4–16,7). Thêm **góc về nhà**: sàn nước 1,4×1,4m (a 6,9–8,3; b 6,3–7,7; +0,27 so với nền hiện tại), hiên khô, kệ giày, cửa D7 đổi thành cửa lùa, móc khóa và kệ nón ở vách cạnh cửa. Ống chính đổi tuyến: (7,3; 4,95) → (7,95; 4,3) → hầm. Mô hình xoay chưa có xưởng, lab. **Bàn thờ chưa chốt chỗ.** Mã ảnh: `toan.py` gọi `lab_wc2.py`, `cua_vao.py`.
- 01/01/2027 (rà soát kín đáo + bếp + chi phí): bỏ mọi bông gió, khe thoáng hở (khu giặt, nhà phụ, tường trước); cửa sau hành lang thép bọc tôn kín 2 chốt; bếp tạm nối dài 2,9m đúng thứ tự tủ lạnh → chậu → sơ chế → gas → đặt nồi, quạt hút + ô chớp có song; dây điện trừ ~310m chủ nhà đang có (DV 25,2 → 21,9tr). PDF, DXF dựng lại (W1, W2 kiểu `mo` trong model.py: kính mờ + song). Ảnh bếp, pano bep, san, hien, pc_ve dựng lại. Dựng PDF cần ảnh `/mnt/user-data/uploads/.../3D_tong_quan.png`: lấy bằng `pdfimages -png` từ PDF cũ. Thumb: pdftoppm rộng 820, cắt (46,40,566,446).
- 01/01/2027 (2): chủ nhà chọn **bồn tự hoại composite kín 2m³** neo trên đáy BT 2,4×1,4×0,25 (thay hầm xây 3 ngăn): cùng chỗ, vào +0,02, ra −0,05, mặt đáy −1,00. Gói tối thiểu ≈142,7tr. Bãi thấm vẫn tạm dừng. Bếp tạm ghép đồ gỗ có sẵn (tủ gỗ thấp, bàn văn phòng) + khung sắt đỡ chậu, dùng lại bếp gas; GĐ4 bếp âm 1 gas + 1 từ. Lab: bàn thật 2,0×1,2 sát vách phòng ngủ 1 (a16,46–18,46; b8,78–9,98), bỏ bàn kê sát cửa sắt trước (chủ nhà: không thực tế).
- 01/01/2027 (3, nắng gió mưa): chủ nhà yêu cầu **tính nắng, gió, mưa tạt xong mới dựng, dựng 1 lần**. Tính vị trí mặt trời (NOAA, 9,620°B 106,499°Đ, trục 319,67°): mặt sau (TN) và hông trái (ĐN) nắng nhiều nhất T10–T2 (7–8,4 giờ/ngày), hông phải (TB) và mặt trước (ĐB) nhiều nhất T4–T8; mái nhận gần gấp đôi mặt tường nắng nhất. Bảng ở `toi-thieu.html#nang-gio`. Gói tối thiểu thêm: mái hắt 2,5×1,2m trên D10 + D2 (dời từ giai đoạn 6), túi khí cách nhiệt dưới tôn khu giặt 18m², ống xuống Ø90 đầu sau máng, băng keo butyl + tôn úp tường, rèm 2 cửa sổ hông phải → **≈145,4tr**. Bếp tạm: gas trên bàn văn phòng (a 12,93–13,55, mặt 0,75), bình gas trong gầm bàn (chủ nhà bỏ bình ngoài vách từ 27/12), nồi cơm + ấm dưới ổ O12, ô chớp dời lên trên chậu (a 11,0–11,6), quạt hút a 13,05–13,33. Bàn gỗ cũ trong `mo-hinh.html` dời khỏi trước tủ điện (a 16,2–17,6; b 6,35–7,05).
  - Ảnh 360° đợt 1: `tools/phoi_canh/dot1.py net giat1,lab1` (đọc `toan.py`, `lab_wc2.py`, `dot1_do.py`; chép cả vào `/home/claude/r3d/` rồi chạy ở đó), ra `pano1/`, chép vào `pano/`. Nắng đặt theo giờ thật: giat1 10h30 ngày 1/1, lab1 16h ngày 21/4. Điểm `giat1`, `lab1` trong `index.html` có `d1:1` (không vẽ chấm trên sơ đồ nhỏ).
  - **Chưa khớp:** mái khu giặt trong `mo-hinh.html` cao 3,0→3,31 (dốc ~5%), còn bản vẽ PDF và `dot1.py` theo `zroof_annex` 3,0→3,6 (dốc ~10%). Mái nhà chính phía sau ước +3,3 từ ảnh: đo rồi chốt chỗ mái khu giặt áp vào.
- 02/01/2027 (giờ VN): chủ nhà **bỏ bồn composite, quay lại hầm xây 3 ngăn** (spec 27/12: ngoài 1,4×3,0m, lòng 1,0×2,6, ngăn 1,3/0,6/0,5, nước ≈3,1m³; `HAM` trong `tools/ban_ve/sheets_sec.py`). Các trang trả về bản 5e6e0f0 phần hầm; gói tối thiểu **≈152,5tr**. W1, W2 kính mờ + song: chủ nhà OK. Đồ gỗ cũ, giường, bơm giếng cũ chưa đo nên chưa trừ dự toán; màu đồ gỗ (gỗ tự nhiên hay sơn xanh cổ vịt) chưa chốt, bản vẽ giữ màu gỗ.
  - Bồn nước 1.000L chốt ở (15,9; 20,1) = a15,35–16,45 để không che W3 (nuoc.html, tong-the.html, model.py `WTANK` cùng số).
  - **Bộ PDF v2.0: 22 tờ** (`python3 tools/ban_ve/build.py ban-ve`): thêm E-01 mặt bằng điện, E-02 tủ điện + bảng mạch, N-01 cấp thoát nước (+ khung phóng to WC 1:50), N-02 hầm + trắc dọc ống, M-01 mạng. `tools/ban_ve/mep.py` đọc thẳng `he-thong.js` và hằng `MC` của `dien-tu-lam.html` bằng node, nên sửa điểm/mạch ở trang web rồi build lại là PDF khớp. Tuyến ống nước (MAIN, FRONT, CAP, INV) chép từ `nuoc.html` draw() vào `sheets_mep.py`: sửa một bên phải sửa bên kia. Cáp mạng tính như `mang.html` (N2, N3 một sợi).
  - Phụ lục: `node tools/ban_ve/appx.js <repo> <tmp>` in dien-tu-lam, nuoc, mang (có CSS chống trang trắng) rồi ghép bằng pypdf theo thứ tự đó vào `ban-ve/PHU_LUC_DIEN_NUOC_MANG.pdf`. `ban-ve/index.html` dòng 8–11 sinh lại từ SPEC trong build.py; thumb 22 tờ.
  - D2 thống nhất: phá bệ cửa sổ cũ, lỗ 950×2.400, cánh thép bọc tôn 2.000 + ô kính trên có song, giữ lanh tô cũ (kỹ sư kiểm tra).
- 02/01/2027 (2): chủ nhà **bỏ vách kính chữ L ở lab PC** (thấy phức tạp). Lab để trống, không vách ngăn, lối đi 1,7m từ bếp sang hành lang vẫn thông; khi thêm máy lạnh thì treo rèm vải dày có ray (ước 1–2tr). Đã xoá vách khỏi `tools/phoi_canh/lab_wc2.py` và dựng lại `pano/khach.jpg`, `hl.jpg`, `hl2.jpg`, `bep.jpg`, `anh/lab.jpg` (`toan.py net khach,hl,hl2,bep,pc_lab`, xoá file `.xong` trước). Bản vẽ PDF và `mo-hinh.html` chưa từng vẽ vách này nên không đổi.
- 02/01/2027 (3, rà soát tiếp): **bỏ cửa D2** cuối hành lang, giữ cửa sổ cũ (gọi là S2, 950×1.450 đáy +0,9, a 14,35–15,3). Lý do: D10 khu giặt cách D2 chỉ 0,4m, cùng ra vườn sau; bỏ D2 bớt 1 cửa phải khoá (chủ nhà muốn kín) và không phải phá bệ dưới lanh tô cũ. Gói tối thiểu −3,25tr → **≈149,0tr**. Mái hắt 2,5m giữ nguyên, che D10 + S2. Trang Đi trong nhà: ra vườn từ khu giặt (`giat` ↔ `vuon`), không còn từ cuối hành lang. Trong mã dựng ảnh: `sau.py` gọi `nhachinh(D4=True)` (không D2) và lỗ tường ngoài từ 1,3 (đáy cửa sổ); `hl.py` gọi `nhachinh()`. Dựng lại `pano/hl,hl2,vuon,lab1`, `anh/hanh-lang,san-sau,vuon,vuon-toi` (`vuon.py <view> vua` ra 1200×750).
  - Trang mô hình: sửa bình gas (trong gầm dưới bếp), bếp GĐ4 (1 gas + 1 từ), lối thoát, thêm dòng báo bảng dự toán mục 11 là số cũ.
  - Còn cần chủ nhà: đo triều cường (hầm đang tạm dừng), đo cao mái nhà chính phía sau (chốt dốc mái khu giặt), xem công tơ 10(40)A hay lớn hơn (40A thì đợt 1 vẫn đủ), thử bơm giếng cũ.
- 02/01/2027 (4, chủ nhà): **không làm kè/đê sau vườn.** Sau mốc 3–4 còn 30–40m đất (chủ nhà báo; ảnh vệ tinh ~25–30m) chưa được cấp quyền sử dụng mới tới sông: không xây, đắp, trồng, rào, làm kè. Đã bỏ đê, đèn, lối sỏi trong `tools/phoi_canh/vuon.py` (bờ ao đất tự nhiên, vẽ bờ xa b~66 có dừa nước + cây), bỏ còng/mù u/phi lao trên phần chưa cấp ở `mo-hinh.html` và KT-01 (`sheets_rest.py`). Điểm 360° `de` đổi tên "Mép ao sau vườn".
  - Cửa ra sau: giữ D10 khu giặt (D2 vẫn bỏ). Trên 3D D10 trước tô đen như lỗ trống, nay vẽ cửa sắt xanh.
  - **Nâng nền +0,45 (GĐ3) nay thấy được trên 3D ở chế độ Hoàn thiện**: nhà chính, hiên trước, khu giặt, nhà phụ lên 0,45; WC giữ +0,5, bỏ 2 bậc tạm; 6 cửa đục nâng (D1, vòm, D5, D6, D4, D10). Mã: hằng `NEN`, mảng `lift`/`onlyMin`/`FUTL`, hàm `nen(on)` trong `mo-hinh.html`.
  - **Mặt tiền nhà phụ kiểu thư giãn (GĐ4, ≈4,6tr):** hiên gạch tàu 1,25×4,85m (a 6,9–11,75) + 2 bậc, ghế băng 2,3m gỗ cũ + kệ giày, trần phên tre, đèn dây, 2 chậu cây, mành tre cuốn đầu hiên, tường nhà phụ sơn vàng đất. Mái hiên 2,1m kéo tới a 6,9. Vẫn kín, không bông gió.
  - **Sàn nước dời khỏi mặt tiền** sang hông trái nhà phụ, góc trước nhà xe (a 6,85–7,95; b 8,8–10,2; +0,27), vách gỗ cũ cao 1,9m ở b 8,68 che phía sân. Phễu Ø60 nhập thẳng ống chính Ø90 ngay dưới; cấp nhánh Ø21 từ ống Ø27 góc WC đi nổi ~6m. Chỗ này do Claude chọn (điều phối đồng ý), chủ nhà có thể đổi. Gói tối thiểu gần như không đổi (+0,05tr).
  - **Nhà xe rộng 4,0m** (a 3,9–7,9, trước 3,55m) để mái che luôn sàn nước, mái kéo tới b 7,8 luồn dưới mái hiên: +1,25tr ở GĐ5.
  - Ảnh: `toan.py net de,vuon,xuong,san,hien,bep,giat,pc_ve,pc_sn` (ảnh mới `anh/san-nuoc.jpg` từ `pc_sn`), `vuon.py vuon|dem|gan|xuong vua`. Mặt tiền mới vẽ trong `cua_vao.py` (kèm nhà xe).
