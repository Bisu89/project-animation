# Mina Style — trạng thái series

Tạo 2026-12-23. Mina mặc lại bộ đồ + đi lại đúng động tác của reel OOTD/stylist mẫu, nhạc gốc, chữ tên món đồ.
Làm theo cách Mina Tai Chi: clip 10 s nối `@cuoi`, video mẫu gửi bản nét vẽ, ảnh mẫu đồ + khung đầu gen trước và chờ duyệt.
Muse hiện tại (từ EP07): profile-7 / 9342, chat Style `(link chat: xem muse-chat.json tren may)` (ghi trong `ep07-sea-breeze/muse-chat.json`; chat cũ: profile-5 `e621eb75…`, profile-7 cũ `9bc15d43…`).

## EP01 — White Wide-Leg (CHỐT 2026-12-23 → `dang-mina-style/mina-style-ep01-white-wide-leg.mp4`; đã xóa video/ và anh/)
Video mẫu `goc/style-goc-01.mp4` (18,2 s; cắt 1,53 s; mờ dần ~13,5 s). Đồ: áo hai dây đen croptop + quần ống rộng cạp cao trắng + mũ đen + giày cao gót
→ `models/anh/mina-style-ep01-truoc/sau.png` (chủ dự án chốt). Bỏ cảnh quay sát lưng 0–1,5 s của reel.
- d1: khung GPT `d1-khung-dau.png`, mẫu 1,55–11,55 s → đạt lượt đầu, liền một cảnh, lấy 0–9,9.
- d2: `@cuoi:1`, mẫu 11,5–18,2 s → đạt; Muse chép nhát mờ dần của reel ở ~3,8 s (để nguyên), lấy 0,04–8,34.
- Dựng: `video/ep01-thu.mp4` 18,2 s, 1080×1920, nhạc gốc, chữ Segoe UI Black (hook "ONE RULE TO LOOK TALLER", tên từng món, kết "HIGH WAIST = LONGER LEGS").
Script: `scripts/tao_anh_mau_ep01.py`, `tao_anh_ep01.py`, `tao_gen_ep01.py`.

## EP02 — Satin Mountain (CHỐT 2026-12-23 → `dang-mina-style/mina-style-ep02-satin-mountain.mp4`; đã xóa video/ và anh/)
Video mẫu `goc/style-goc-02.mp4` (18,3 s, váy hai dây satin kem, đường quê dưới núi, máy cầm tay đi vòng, có cắt ~11 s và ~13 s).
Body như EP01 (chủ dự án yêu cầu): ảnh mẫu `models/anh/mina-style-ep02-truoc/sau.png` gen với ảnh mẫu EP01 làm ảnh dáng; tóc đen xõa, bỏ kính râm.
- Muse: profile-7 hết lượt → chuyển profile-5 / 9340, chat `(link chat: xem muse-chat.json tren may)` (url profile-7 cũ giữ trong `url_profile7`).
  d1 trả chậm hơn thời gian chờ của tool → tải bằng `--chi-tai`.
- d1 (mẫu 0–9,9) đạt, lấy 0–9,9; d2 `@cuoi:1` (mẫu 9,9–18,3) đạt, Muse tự chép các nhát cắt, lấy 0,04–8,44.
- `video/ep02-thu.mp4` 18,3 s, chữ "ONE DRESS. ZERO EFFORT." / tên món / "BIAS CUT = HOURGLASS". Script `scripts/tao_anh_ep02.py`, `tao_gen_ep02.py`.
- Lưu ý: `models/gen-anh.csv` giờ là prompt EP02; prompt mẫu EP01 tạo lại bằng `scripts/tao_anh_mau_ep01.py`.

### EP02 lần 2 (2026-12-23) — chủ dự án: "mặt mẫu có phải Mina đâu", "vòng 1 chưa oki"
- Ảnh v3 (vòng 1 đầy, ảnh dáng = Tai Chi v5b-truoc → `models/anh/mina-dang-v1-ref.png`): `mina-style-ep02-truoc-v3.png`, khung `d1-khung-dau-v3.png` (thấy mặt). Script `scripts/tao_anh_vong1.py`.
- Gửi kèm ảnh mặt cắt từ ảnh mẫu tập (`anh/mina-mat-ep02.png`), cấm cười to. Vẫn lệch mặt khi máy góc thấp chính diện (d1-v2, d1-v3 mẫu nét vẽ thô — không đổi).
- **Cách được: máy NGANG TẦM MẮT, cách ~3 m, lùi khi Mina đi tới** (d1-v4, d2-v4) → mặt giữ Mina. Mẫu nét vẽ thô `-tho.mp4`
  (`scale=360,gblur=3.5,edgedetect=0.06:0.16,dilation×3`). Mẫu từ 2,0 s; dựng d1 0–9,9 + d2 0,04–9,9, ×1,08, nhạc gốc từ 0 → `video/ep02-thu-v2.mp4` 18,3 s.

### EP02 bản chốt: d1-v4 0–4,0 (sau 4,5 s d1 có kính từ reel) + d3 (nối @cuoi d1 giây 4,0, KHÔNG gửi video mẫu, quay liền, cấm kính) 0,04–9,9 → 13,9 s, nhạc gốc 0–13,9.

## EP03 — Office Chic (CHỐT 2026-12-23 → `dang-mina-style/mina-style-ep03-office-chic.mp4`; đã xóa video/ và anh/ của tập)
Video mẫu `goc/style-goc-03.mp4` (28,2 s, showroom bất động sản, có lời nói). Lấy 0–19,5 s, bỏ cận tay chỉ mô hình. Nhạc `nhac-goc-02`.
Ảnh duyệt: `mina-style-ep03-truoc-v3.png` + `-sau.png`, khung `d1-khung-dau-v3.png`. Prompt `scripts/tao_gen_ep03.py` (máy ngang tầm mắt + mẫu thô). d1 có mẫu thô; d2 KHÔNG gửi video mẫu (prompt quay liền 1 cảnh, không kính) — đạt lượt đầu. Dựng d1 0–9,9 + d2 0,04–9,9, ×1,086, nhạc `nhac-goc-01`, 18,2 s.

## EP04 — Blue Balcony (CHỐT 2026-12-24 → `dang-mina-style/mina-style-ep04-blue-balcony.mp4`; đã xóa video/ và anh/ của tập)
Reel `goc/style-goc-04.mp4` 13,7 s, kính râm cả bài → kính từ ảnh mẫu. Ảnh duyệt `mina-style-ep04-truoc/sau.png`, khung `d1-khung-dau.png`.
d1 mẫu thô 0–9,9; d2 prompt-only. Nhạc gốc `nhac/nhac-goc-04.m4a`.
- d1 đạt (mặt, kính, đồ giữ cả clip) nhưng Muse chép nhát mờ dần ở 3,55–3,65 s → dựng lấy d1 0–3,45 + 3,75–9,9 (cắt gọn sau lưng → chính diện); còn 2 nhát phóng-mờ nữa ở 5,98–6,03 và 7,23–7,46 → cắt bỏ.
- d2 gửi 2026-12-24 (profile-5) → Muse báo **hết giới hạn video của tuần** (job #job-1798078489-2 chưa tạo). Chủ dự án đăng nhập tài khoản Muse mới trên profile-5 → chat series mới `(link chat: xem muse-chat.json tren may)` (chat cũ hết tuần giữ ở `url_het_tuan_2026_12_24`); d2 gửi lại, đạt lượt đầu (quay liền, kính suốt).
- Dựng: d1 0–3,45 + 3,75–5,95 + 6,07–7,2 + 7,5–9,9 + d2 0,04–4,42 = 13,56 s, nhạc gốc, chữ "SOFT KNIT. SHINY SATIN." / tên món / "MATTE + SHINE = EXPENSIVE LOOK".
- Bài học: d1 có mẫu nét vẽ vẫn chép các nhát chuyển phóng-mờ của reel → soi khung 24 fps quanh mọi điểm `scene>0.15`. Script `scripts/tao_anh_ep04.py`, `tao_gen_ep04.py`.

## EP05 — Lotus Satin (CHỐT 2026-12-24 → `dang-mina-style/mina-style-ep05-lotus-satin.mp4`; đã xóa video/ và anh/ của tập)
Reel `goc/style-goc-05.mp4` (`video-mau/fb/50_1434505721479780.mp4`) 28,6 s, váy hai dây satin vàng bơ, ruộng sen, tóc bob, không kính; nhiều nhát cắt (4,6/10,0/14,3/16,1/17,7/21,2/23,5…).
Ảnh: `models/anh/mina-style-ep05-truoc/sau.png`, khung `ep05-lotus-satin/anh/d1-khung-dau.png`. Script `scripts/tao_anh_ep05.py`. Nhạc `nhac/nhac-goc-05.m4a`.
- d1 mẫu thô ghép 0–4,6 + 10,0–15,4 (`scripts/tao_gen_ep05.py`) → đạt lượt đầu; Muse chép nhát cắt ở 4,67 s (cùng chỗ, máy lùi xa) — giữ. Mặt, đồ ổn, không kính.
- d2 @cuoi:1 prompt-only đạt lượt đầu (đi tới, khoanh tay, chắp tay).
- Dựng d1 0–9,9 + d2 0,04–8,6 = 18,46 s, nhạc gốc (bài hát tiếng Việt có lời) 0–18,46, chữ "ONE SATIN DRESS. ALL SUMMER." / "BUTTER YELLOW SLIP DRESS" / "BIAS-CUT SATIN" / "THIN GOLD LAYERS" / "SOFT YELLOW = GLOWING SKIN".

## EP06 — Lakeside Cream (CHỐT 2026-12-24 → `dang-mina-style/mina-style-ep06-lakeside-cream.mp4`; đã xóa video/ và anh/ của tập)
Reel `goc/style-goc-06.mp4` (`video-mau/fb/52_1240618021962345.mp4`) 13,9 s, quay liền (máy đi vòng), váy body hai dây kem, kính mắt mèo cả bài, cầm áo len kem, bờ hồ thông Đà Lạt.
Ảnh: `models/anh/mina-style-ep06-truoc/sau.png`, khung `ep06-lakeside-cream/anh/d1-khung-dau.png`. Script `scripts/tao_anh_ep06.py`. Nhạc gốc là bài hát thương mại tiếng Anh → chủ dự án chọn nhạc cũ: `nhac-goc-02` (18,2 s).
- Prompt `scripts/tao_gen_ep06.py`: d1 mẫu thô 0–9,9, d2 @cuoi:1 prompt-only; kính mắt mèo + áo len cầm tay suốt video. d1, d2 đạt lượt đầu (liền cảnh, không nhát mờ; Muse làm váy ngắn như reel, vẫn dày kín).
- Dựng d1 0–9,9 + d2 0,04–8,34 = 18,2 s, `nhac-goc-02`, chữ "CREAM ON CREAM." / "RIBBED KNIT BODYCON" / "CABLE-KNIT CARDIGAN" / "CAT-EYE SHADES" / "TONE ON TONE = LONG & LEAN".

## EP07 — Sea Breeze (CHỐT 2026-12-24)
Reel `goc/style-goc-07.mp4` (`video-mau/fb/51_1449386256828606.mp4`) 22,2 s, cắt 16,0 s, váy maxi voan trắng dây đính hoa, bờ kè biển Nha Trang lộng gió, không kính. Nhạc gốc = bài "Habibi" thương mại (như EP06) → đề xuất `nhac-goc-01`.
Ảnh: `models/anh/mina-style-ep07-truoc/sau.png`, khung `ep07-sea-breeze/anh/d1-khung-dau.png` (lần 2: lần 1 cười híp mắt → mặt tròn). Lần 3 (chủ dự án: "khác với đồ mẫu video"): tả lại váy sát reel — cúp V viền bèo, bèo dưới ngực, đoạn xếp ly dọc tới hông, 1 hoa 3D to/dây + dây buộc rủ, màu ngà; gen lại cả ảnh mẫu + khung. Script `scripts/tao_anh_ep07.py`.
Chủ dự án duyệt lần 3, chạy trên **profile-7/9342** (chat Style mới `6537fba7-…`). d1 (mẫu thô 0–9,9) + d2 `@cuoi:1` đạt lượt đầu, `scripts/tao_gen_ep07.py`.
Dựng d1 0–9,9 + d2 0,04–8,27 = 18,13 s, nhạc `nhac-goc-01`. Chữ: "ONE WHITE DRESS. SEA WIND." (cỡ 58) / PIN-TUCK MAXI DRESS / FLOWER STRAPS / FLOWY CHIFFON SKIRT / "FITTED TOP + FLOWY SKIRT" + "= HOURGLASS". Bản đăng `dang-mina-style/mina-style-ep07-sea-breeze.mp4`.

## EP08 — Sa Pa Plaid (CHỐT 2026-12-25)
Reel `goc/style-goc-08.mp4` (`video-mau/fb/49_1112086411512944.mp4`) 13,6 s, nhát cắt 1,47/2,9/4,5/8,07/9,43/10,4/11,73. Áo cúp ngực đen + chân váy mini caro be 4 cúc đen + giày quai trong, đuôi ngựa cao, đài ngắm cảnh kính Sa Pa. Reel cầm cốc nước một số đoạn → bỏ cốc cả video. Nhạc reel ngắn hơn video → đề xuất `nhac-goc-02`.
Ảnh: `models/anh/mina-style-ep08-truoc/sau.png`, khung `ep08-sapa-plaid/anh/d1-khung-dau.png` (lượt 1). Script `scripts/tao_anh_ep08.py`.
Chủ dự án: "bỏ text đi" → EP08 và các tập sau KHÔNG chèn chữ.
d1 (mẫu thô 0–9,9) đạt lượt đầu, Muse chép nhát cắt sạch 4,54 s của reel → giữ. d2 `@cuoi:1` đạt. Profile-7 hết lượt giữa d2 → chủ dự án đăng nhập tài khoản mới, chat Style mới `621c0780-…`. Dựng d1 0–9,9 + d2 0,04–8,34 = 18,2 s, nhạc `nhac-goc-02`, không chữ. Bản đăng `dang-mina-style/mina-style-ep08-sapa-plaid.mp4`.

## EP09 — Black Satin (CHỐT 2026-12-25)
Reel `goc/style-goc-09.mp4` (`video-mau/fb/81_1154188850462311.mp4`) 42,4 s, nhiều nhát cắt (1,4/5,73/11,27/15,9/21,3/23,5/27,1/30/31,8/40,6). Váy maxi satin đen hai dây cổ V lưng khoét, đồng hồ dây da nâu, tóc dài thẳng xõa, phố Pháp Hà Nội tường vàng kem cửa chớp xanh, nắng chiều. Nhạc reel = bài hát tiếng Việt có lời → `nhac-goc-01`. Không chữ.
Ảnh: `models/anh/mina-style-ep09-truoc/sau.png`, khung `ep09-black-satin/anh/d1-khung-dau.png` (lượt 1). Script `scripts/tao_anh_ep09.py`. Ảnh mẫu EP09 được chủ dự án chọn làm **bộ nhân vật chuẩn chung mọi series Mina** (`content/mina-chung/anh/`); từ EP10 gui_kem = `mina-mat-chuan.png;mina-dang-chuan-truoc.png` (sau: `;mina-dang-chuan-sau.png`). `mina-mat-chuan.png` chung = đúng `ep09-black-satin/anh/mina-mat-ep09.png` → khi dọn EP09 GIỮ file này (hoặc kiểm bản ở `content/mina-chung/anh/` còn nguyên). Đề xuất d1 mẫu thô 1,4–11,3; d2 @cuoi:1 không mẫu (hất tóc xoay, khoe lưng, quay lại cười).
Bản 1 (d1 mẫu thô 1,4–11,3): chủ dự án "3s đầu là mẫu về sau lại là mặt khác" — reel cận mặt + nhiều nhát cắt → Muse vẽ lại mặt từ 1,2 s. **Làm lại**: d1 KHÔNG gửi mẫu, tả lời + máy giữ khoảng cách đầu→gối; d1 + d2 đạt lượt đầu, mặt giữ suốt. Dựng d1 0–9,9 + d2 0,04–8,27 = 18,13 s, nhạc `nhac-goc-01`, không chữ → `dang-mina-style/mina-style-ep09-black-satin.mp4` (thay bản 1). Đã dọn video/ + anh/ (giữ `anh/mina-mat-ep09.png`).

## EP10 — Mountain Gingham (CHỐT 2026-12-25)
Reel `goc/style-goc-10.mp4` (`video-mau/fb/26_1833518127967491.mp4`) 23,6 s, cắt 9/11/15,37/20,03, quay xa trên đồi cỏ núi mây. Chủ dự án: "không đội mũ, trang phục cháy hơn" → áo corset kem cổ V sâu viền ren tay bồng + maxi tầng bèo caro xanh than xẻ đùi cao + bốt cao bồi kem, bỏ mũ. Nhạc reel không lời → đề xuất `nhac-goc-02` (an toàn) hoặc nhạc gốc.
Ảnh: `models/anh/mina-style-ep10-truoc/sau.png` (bộ chuẩn chung), khung `ep10-mountain-gingham/anh/d1-khung-dau.png`. Script `scripts/tao_anh_ep10.py`. Đề xuất d1 + d2 đều KHÔNG gửi mẫu (nét vẽ có vành mũ → Muse dễ thêm mũ).
d1 + d2 không mẫu đạt lượt đầu (không mũ, mặt giữ). Dựng d1 0–9,9 + d2 0,04–8,34 = 18,2 s, nhạc `nhac-goc-02`, không chữ → `dang-mina-style/mina-style-ep10-mountain-gingham.mp4`. Đã dọn video/ + anh/.
Soi mặt (`soi_mat.py`, sau khi chốt): EP09 0,70 đạt; EP10 d1 ~0,6, d2 ~0,53 (cảnh toàn thân xa, mặt nhỏ). Làm lại d2 2 lần (0,46 / 0,48) không khá hơn → chủ dự án: "không cần quá khắt khe" → giữ bản cũ.

## EP11 — Cloud Silk (CHỐT 2026-12-25)
Reel `goc/style-goc-11.mp4` (fb `86_1775001354190557.mp4`, đã xóa khỏi fb) 25,1 s, 1 nhát cắt 11,67, đỉnh núi trên biển mây, máy trung cảnh. Áo quây gân trắng ngà croptop hàng cúc ngọc + quần nỉ ống rộng xám cạp trễ + sneaker trắng, tóc đen thẳng dài tới hông (bản "cháy hơn"). Nhạc reel không lời → đề xuất `nhac-goc-01`.
Ảnh: `models/anh/mina-style-ep11-truoc/sau.png`, khung `ep11-cloud-sweatpants/anh/d1-khung-dau.png`. Script `scripts/tao_anh_ep11.py`. Chủ dự án xem thêm bản B quần lụa satin xám ngọc trai (`scripts/tao_anh_ep11b.py`, ảnh `mina-style-ep11b-*`, khung `d1-khung-dau-b.png`) → **chọn B**. `scripts/tao_gen_ep11.py` đã viết (d1+d2 không mẫu). Chủ dự án: đợi Tai Chi (profile-7) xong rồi tạo chat Muse mới trên profile-7 mới chạy.
Chat Style mới profile-7 `8f29845a-…` (tạo sau khi Tai Chi xong). d1 0,73 · d2 0,65 (soi_mat), không mẫu, đạt lượt đầu; d2 mất hàng cúc ngọc nhỏ (chấp nhận). Dựng d1 0–9,9 + d2 0,04–8,27 = 18,13 s, bản dựng 0,70, nhạc `nhac-goc-01`, không chữ → `dang-mina-style/mina-style-ep11-cloud-silk.mp4`. Đã dọn video/ + anh/.

## EP12 — River Bed (CHỐT 2026-12-25)
Reel `goc/style-goc-12.mp4` (fb `92_1819533195867426.mp4`, đã xóa khỏi fb) 15,4 s (13,67 s sau là quảng cáo, bỏ), cắt 5,5; nằm/ngồi tựa gối trên nệm trắng ở bè gỗ ven sông, máy đứng yên. Váy maxi quây vải nhăn kem ôm body, bản "cháy hơn": cổ trái tim sâu + xẻ đùi cao, chân trần. Nhạc reel có lời → `nhac-goc-02`.
Ảnh: `models/anh/mina-style-ep12-truoc/sau.png`, khung `ep12-river-bed/anh/d1-khung-dau.png`. Script `scripts/tao_anh_ep12.py`. Đề xuất d1 + d2 không mẫu.
Kết quả: d1 lần 1 máy xa ~3 m → mặt nhỏ, điểm 0,34 → gen lại khung đầu máy ~2 m cắt đầu→gối (0,63), d1 lần 2 0,47, d2 0,56. Dựng d1 0–9,9 + d2 0,04–8,34, `nhac-goc-02`, không chữ → `dang-mina-style/mina-style-ep12-river-bed.mp4` 18,2 s, mặt bản dựng 0,67. **Bài học: cảnh ngồi/nằm đặt máy ~2 m cắt đầu→gối, đừng để toàn thân xa.**

## EP13 — Lake Cliff (CHỐT 2026-12-25)
Reel `goc/style-goc-13.mp4` (fb `97_1030206406062677.mp4`, đã xóa) 17,1 s: ven hồ dưới vách núi đá vôi, gió thổi tóc, bộ nỉ xám. Bản "cháy hơn": áo khoác nỉ xám lửng kéo khóa giữa ngực + áo quây gân xám, hở eo, quần nỉ cạp trễ ống loe, sneaker trắng, bỏ túi.
d1 + d2 không mẫu, máy ~2 m đầu→giữa đùi. d1 0,62; d2 0,60 (d2 lần đầu chat cũ bị trang điều hướng khi profile-7 đang tạo tài khoản mới → chat mới `88e81b8c…`, gửi lại). Dựng d1 0–9,9 + d2 0,04–8,27, `nhac-goc-01`, không chữ → `dang-mina-style/mina-style-ep13-lake-cliff.mp4` 18,13 s, mặt 0,59.

## EP14 — Night Pier (CHỐT 2026-12-25)
Reel `goc/style-goc-14.mp4` (fb `90_2627697944310194.mp4`, đã xóa) 8,8 s: tối ven sông, máy cầm tay gần, khoanh tay/vẫy/chống cằm. Đồ: áo dài tay đen ôm cổ nơ nhung, khoét giọt nước sâu, gấu nhọn corset hở eo hai bên + quần đen cạp gập ống loe, đồng hồ bạc, bốt đen; BỎ kính. Ảnh `models/anh/mina-style-ep14-truoc/sau.png`, khung `ep14-night-pier/anh/d1-khung-dau.png` (mặt 0,86). Script `scripts/tao_anh_ep14.py`. Nhạc `nhac-goc-02`. `scripts/tao_gen_ep14.py`, d1 + d2 không mẫu, d1 0,76, d2 0,67 (đồng hồ đôi lúc đổi tay, bỏ qua). Dựng d1 0–9,9 + d2 0,04–8,34 → `dang-mina-style/mina-style-ep14-night-pier.mp4` 18,2 s, mặt 0,72.

## EP15 — Rice Field (CHỐT 2026-12-25)
Reel `goc/style-goc-15.mp4` (fb `47_2418311402253340.mp4`, đã xóa) 21 s một cảnh liền: đồng lúa chín vàng chiều, đi về phía máy, tay lướt ngọn lúa. Đồ: áo đen trễ vai dài tay viền bèo, cổ trái tim sâu + quần đen ôm ống loe, tóc đuôi ngựa cao scrunchie đen, dây chuyền vàng mảnh, xăng-đan đen; BỎ túi xích. Ảnh `models/anh/mina-style-ep15-truoc/sau.png`, khung `ep15-rice-field/anh/d1-khung-dau.png`. Script `scripts/tao_anh_ep15.py`. Nhạc `nhac-goc-01`. `scripts/tao_gen_ep15.py`, d1 + d2 không mẫu. d1 0,74 nhưng từ ~9 s quay lưng hẳn → cắt d1 ở 8,3 s cho d2 `@cuoi` thấy mặt; d2 0,68. Dựng d1 0–8,3 + d2 0,04–9,87 → `dang-mina-style/mina-style-ep15-rice-field.mp4` 18,13 s, mặt 0,71.

## EP16 — Ivory Corset (CHỐT 2026-12-25)
Reel `goc/style-goc-16.mp4` (fb `44_4577746225812766.mp4`, đã xóa) 24,3 s: phòng khách căn hộ, máy đứng yên, set ngà. Bản "cháy hơn": áo corset ngà hai dây cổ trái tim sâu peplum + chân váy đuôi cá dài xẻ cao trước đùi, cao gót trắng, tóc xoăn nửa búi; bỏ túi + kính cài đầu.
Máy để chân ~2 m đầu→gối, d1 + d2 không mẫu (`scripts/tao_anh_ep16.py`, `tao_gen_ep16.py`). d1 0,72, d2 0,64. Dựng d1 0–9,9 + d2 0,04–8,34, `nhac-goc-02` → `dang-mina-style/mina-style-ep16-ivory-corset.mp4` 18,2 s, mặt 0,72.

## EP17 — Grand Stairs (CHỐT 2026-12-28)
Reel `goc/style-goc-17.mp4` (fb `151_2265637360828112.mp4`, đã xóa) 10,1 s: cầu thang xoắn sảnh khách sạn, đầm ren nude ngắn, góc thấp sau lưng, có chữ. Tập đầu **vòng 1 tự nhiên** (mẫu đồ gần cỡ EP01). Đồ: đầm ren gân nude ôm giữa đùi, tay bồng trễ vai + dây mảnh, cao gót nude, tóc dài thẳng.
Muse chuyển sang **profile-5 (Gym) chat `d73a4840…`** (giao diện mới: nút "+" cạnh "Side chats"). d1 0,63 (Muse tự thêm đồng hồ từ 6 s, giữ), d2 0,59 (máy hơi thấp). Dựng d1 0–9,9 + d2 0,04–8,27, `nhac-goc-01` → `dang-mina-style/mina-style-ep17-grand-stairs.mp4` 18,13 s, mặt 0,64.

## Việc tiếp (chốt sổ 2026-12-28)
- Đã chốt EP01–EP17, final ở `dang-mina-style/`, không còn tập dở. Đã dọn hết file trung gian.
- Tập sau là **EP18**, dùng `nhac-goc-02` (EP17 dùng 01). Muse chạy profile-5/9340 (profile Gym), chat `d73a4840-e0d2-48b9-af02-2266bf7d8749`; chép `ep17-grand-stairs/muse-chat.json`. Trước khi chạy, kiểm tra không có muse_auto nào khác đang chạy port 9340.
- **Vòng 1 TỰ NHIÊN** (chỉ Style): mẫu là `scripts/tao_anh_ep17.py` / `tao_gen_ep17.py`, bám đúng cỡ ảnh dáng chuẩn, không "very large / deep cleavage".
- Các bước khi chủ dự án gửi reel `content/video-mau/fb/NN_<id>.mp4`:
  1. Chép vào `goc/style-goc-18.mp4`, `cmp` rồi xóa file fb, **xóa dòng NN trong `fb/links.txt` + thêm dòng vào `fb/DA-DUNG.md`** (thiếu bước này `tai_video_fb.py` sẽ tải lại).
  2. Xem lưới + dò nhát cắt; reel có cận/cắt thì d1/d2 chỉ prompt. Tả đồ sát reel, đồ "cháy hơn" nhưng kín, bỏ mũ/túi/kính nếu dễ lệch mặt; máy ~2 m, khung đầu–gối.
  3. Gen ảnh mẫu đồ (trước + 3/4 sau) + khung đầu d1 → gửi kèm kế hoạch ngắn → **chờ duyệt**.
  4. Muse d1 → d2 `@cuoi:1`; QA mỗi clip (soi_mat, lưới, nhát cắt); hỏng thì gen lại 1 lần.
  5. Dựng ~18 s không chữ, tự duyệt → chép vào `dang-mina-style/` → cập nhật file này, `series/style.md`, memory → **liệt kê file dọn và hỏi trước khi xóa**.
- Kho fb đã kiểm 2026-12-28: mọi reel đã dùng (mọi series Mina) đã ra khỏi `fb/` và có trong `DA-DUNG.md`. Link 03, 13, 14, 16, 22 trong `links.txt` không có file, đã đánh dấu "đã tải" nên không tải lại, để nguyên.
- Skill: dùng skill chung `mina` (`.claude/skills/mina/SKILL.md`) cộng ghi chú riêng của Style ở `.claude/skills/mina/series/style.md`.
