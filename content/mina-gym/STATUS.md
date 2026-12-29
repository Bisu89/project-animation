# Mina Gym — trạng thái series

Tạo 2026-12-23. Khung theo `mina-taichi` + `mina-mua` (cùng nhân vật Mina, cùng cách "làm lại bài từ video mẫu").
Quy trình: skill chung `mina` (`.claude/skills/mina/`, ghi chú riêng `series/gym.md`) + `muse-video`.
Model sheet gốc của Mina vốn là đồ gym (`models/mina-sheet-goc.png`) → series này hợp nhân vật nhất.

## ▶ LÀM TIẾP (cập nhật 2026-12-29 tối)
**Không còn việc treo.** Chờ chủ dự án gửi reel mới → EP22.
**Đã chốt:** EP01–16, EP18–21 (finals trong `dang-mina-gym/`).
**EP17 BỎ (2026-12-29, chủ dự án):** reel trả về `video-mau/fb/165_*.mp4` + dòng links.txt; đã xóa video/ + anh/ của tập.
**Tập mới (EP22):** chủ dự án gửi reel `video-mau/fb/NN_*.mp4` → quy trình skill `mina` §1 (chuyển reel sang `goc/gym-goc-22.mp4`, xóa dòng `links.txt`, thêm dòng `video-mau/fb/DA-DUNG.md` sau dòng Mina cuối, tách nhạc + `nhac/thu-vien/fb-NN.m4a` + dòng `THU-VIEN-NHAC.md`) → plan ngắn + ảnh đồ + khung d1 → chờ OK → Muse.
**Muse:** profile-5 / cổng 9340, chat Gym mới từ EP21 `(link chat: xem muse-chat.json tren may)` (chép `muse-chat.json` từ `ep21-squat-machine/`). Muse quá tải → chọn "tự thử lại sau 10 phút" rồi `--chi-tai`. gpt_anh phiên khác chạy cùng profile-5 có thể làm tab Muse chuyển trang → chờ nó xong. Profile-5 dùng chung với Affiliate/Style → kiểm process `muse_auto` trước khi chạy (Action 9343, Nhảy dây 9344, Yoga/Tai Chi 9342).
**Rút kinh nghiệm gần đây (chủ dự án):**
- LUẬT SERIES (2026-12-29): quay sau lưng thì Mina KHÔNG quay đầu lại nhìn camera (mặt hướng về máy/gương) → tránh lỗi mặt. Chỉ hook (góc trước/3/4 trước) nhìn camera.
- Bench press nằm: chủ dự án bỏ khỏi EP20 → hạn chế bài nằm đẩy tạ.
- Hook = tạo dáng rõ 3–3,5 s rồi vào bài (EP19); không chỉ vén tóc cười.
- Chỉ 1 lần Mina nhìn/ngoái camera mỗi video; nhiều lần = lặp, bị chê (EP18). Muse hay tự thêm ngoái cuối clip → cắt.
- Đạo cụ (ghế, máy) phải y hệt từ khung đầu; khóa bằng ảnh ref chỗ + "never changes shape". Sửa clip đầu mà giữ clip sau: `khung_cuoi` = khung đầu clip sau.
- Máy tập lạ: cắt 1 khung máy trống từ reel làm ảnh ref GPT; góc máy bám reel (góc cận soi mông thì lùi ra toàn thân) (EP21).
- Reel chốt xong: xóa `goc/gym-goc-NN.mp4` (link còn ở DA-DUNG.md); tập bỏ → trả reel về `video-mau/fb/` + dòng links.txt.
- Đồ: ưu tiên giống reel; tóc dài/búi theo reel nhưng chủ dự án thích tóc dài.
- `soi_mat.py` chấm thấp khi mặt nhỏ trong gương hoặc có mái → soi bằng mắt.

## Đã làm
- Thư mục `models/anh/` (mina-mat-ref, mina-dang-ref, mina-dang-sau-ref), `goc/gym-goc-01.mp4`, `nhac/nhac-goc-01.m4a`.

## EP01 — Home Glute Workout (CHỐT 2026-12-23 → `dang-mina-gym/mina-gym-ep01-home-glute.mp4`; đã xóa video/ và anh/ của tập)
Video mẫu: `goc/gym-goc-01.mp4` — 17,8 s, 720×1280, 30 fps. Nữ, áo xanh dài tay + quần biker, dây kháng lực,
quay ngang hông, máy đứng yên. Reel có chữ tiêu đề, tên bài, ô nhỏ "bản gym" góc phải trên và con mèo.

| Giây | Bài trong reel | Đoạn Muse |
|---|---|---|
| 0–2,0 | split squat có dây (mở bài, chữ "Gym vs Home") | d1 |
| 2,0–6,5 | RDL dây kháng lực — gập hông, lưng thẳng | d1 |
| 6,5–10,7 | sumo squat dây — chân rộng, mũi chân mở | d1 |
| 10,7–14,0 | hip thrust — vai tựa ghế đệm, dây quanh hông | d2 (cảnh cắt) |
| 14,0–17,8 | Bulgarian split squat — chân sau gác ghế đệm, dây dưới chân trước | d2 (reel có nhát cắt ở 14,0) |

2 clip Muse (chủ dự án hỏi gộp, 2026-12-23), mỗi clip ảnh khung đầu GPT riêng (reel cắt cảnh giữa d1 và d2).
d1 dài 10,7 s → Muse 10 s, tăng tốc ×1,07 khi dựng. d2 mẫu 7,1 s có nhát cắt giữa → Muse có thể chép nhát cắt
(như Tai Chi EP05, để nguyên). Nếu Muse biến hình/dịch chuyển chỗ chuyển bài thì mới tách d2 thành 2 clip.

### Tiến độ EP01 (2026-12-23, tạm dừng: tài khoản Muse profile-7 hết lượt tạo video)
- Đã chốt: ảnh mẫu `models/anh/mina-gym-mau-truoc/sau.png` (đồ trắng giống reel), khung `ep01-khung-d1-v2/d2-v2.png`
  (phòng khách nhà thường quay điện thoại — bản v1 nền căn hộ skyline bị chê "nhìn AI quá").
- Prompt: `scripts/tao_gen_ep01.py` → `gen-video.csv`; mẫu nét vẽ `anh/mau-d*-net.mp4` (đã che chữ + ô gym).
- Muse: side chat `(link chat: xem muse-chat.json tren may)` (profile-7, tạo được side chat).
  Profile-5 bị đăng xuất Muse.
- `video/d1.mp4` XONG, đạt: Muse chép 3 nhát cắt của reel (1,4 / 2,2 / 6,2 s), sumo squat quay chính diện. Giữ.
- d2 chạy tài khoản mới profile-7 (chat `(link chat: xem muse-chat.json tren may)`): đạt, nhưng 4,5→4,6 s
  Mina lật hướng đột ngột → cắt bỏ 3,5–4,65 s (nhát cắt như reel).
- Dựng `video/ep01-thu.mp4` 17,8 s = d1 0–10 + d2 0–3,5 + d2 4,65–8,95, nhạc gốc, chữ tên bài (Segoe UI Black, drawtext). Chốt.
  Tài khoản mới: sửa `profile/port/url` trong `ep01-home-glute/muse-chat.json` (chat cũ không mở được bằng tài khoản khác → `url` để trống).

## EP02 — Back Day (CHỐT 2026-12-23 → `dang-mina-gym/mina-gym-ep02-back-day.mp4`)
Reel `goc/gym-goc-02.mp4` (78 s, tập lưng phòng gym, quay sau lưng). Chủ dự án: lấy đủ 6 bài, video < 60 s, có đoạn cởi áo thun
(mặc sẵn áo bra trắng bên trong). Đồ: áo bra trắng lưng dây chéo + quần ống rộng hồng chấm bi (`models/anh/mina-gym-bra-*.png`).
6 clip (d3 @cuoi:2, d4 @cuoi:3, d5/d6 ảnh GPT; khung d5 bản đầu quá cận vòng 3 → gen lại toàn thân). Cả 6 đạt lượt đầu.
Dựng `ep02-back-day/video/ep02-thu.mp4` 57,6 s = mỗi clip 0–9,6 s nối cứng, nhạc gốc 0–57,6, chữ tên bài. Script `scripts/tao_gen_ep02.py`.

## EP03 — Smith Squat (CHỐT 2026-12-23 → `dang-mina-gym/mina-gym-ep03-smith-squat.mp4`)
Reel `goc/gym-goc-03.mp4` (60 s, squat máy Smith, gym lớn). Đồ A đỏ mận (`models/anh/mina-gym-maroon-*.png`; bản B trắng `whiteromper` để dành).
4 clip trên tài khoản mới profile-7 (chat mới), đạt lượt đầu; Muse chép crossfade của reel (d2, d4) — để nguyên.
**Muse chép logo phòng gym "CITY…" của reel lên tường** (dù mẫu là nét vẽ) → boxblur vùng x540–720 y590–700 ở d2–d4.
Lần sau: che logo trong đoạn mẫu trước khi gửi. Dựng `ep03-smith-squat/video/ep03-thu.mp4` 38,8 s. Script `scripts/tao_gen_ep03.py`.

## EP04 — Hip Abduction (CHỐT 2026-12-23 → `dang-mina-gym/mina-gym-ep04-hip-abduction.mp4`)
Reel `goc/gym-goc-04.mp4` (11,4 s, 4 biến thể máy mở đùi). Đồ áo kem + legging xanh rêu (`models/anh/mina-gym-green-*.png`).
Chủ dự án muốn dài hơn (~20 s) → 2 clip giữ gần đủ 10 s, mỗi biến thể ~4,7 s; nhạc gốc quá ngắn → chủ dự án chọn "bài khác":
`nhac/thu-vien/fb-10.m4a`. 2 clip đạt lượt đầu (d2 chép nhát cắt reel ở 4,6 s). Dựng `ep04-hip-abduction/video/ep04-thu.mp4` 19 s.

## EP05 — Legs No Machine (CHỐT 2026-12-23 → `dang-mina-gym/mina-gym-ep05-legs-no-machine.mp4`, đã dọn video/ anh/)
Reel `goc/gym-goc-05.mp4` (fb-02, 26,4 s, dây mini + tạ tay, 6 bài). Đồ A đen (`models/anh/mina-gym-black-*.png`; bản B lavender để dành).
3 clip đạt lượt đầu (Muse chép đúng nhát cắt chuyển bài). Dựng `ep05-legs-no-machine/video/ep05-thu.mp4` 26,4 s, nhạc gốc. Script `scripts/tao_gen_ep05.py`.

## EP06 — Mobility Barbell (bản thử xong 2026-12-24, chờ chủ dự án xem)
Reel `goc/gym-goc-06.mp4` (fb-10, 28,9 s, "Mobility challenge", MỘT cảnh liền, máy đứng nhìn ngang): tạ đòn kéo lên → đẩy qua đầu →
hạ xuống xoạc dọc → tạ xuống vai → quỳ → đứng → overhead squat ×2 → hạ tạ. Chữ trên 0–8,8 s đã boxblur trước khi làm nét vẽ.
Đồ A (chủ dự án chọn): áo nỉ croptop xanh xám loang trắng + quần nỉ ống rộng xám, tóc búi kẹp càng cua (`models/anh/mina-gym-blue-*.png`; B trắng `white` để dành).
3 clip nối liền: d1 khung GPT (mẫu 0–10), d2 `@cuoi:1` (mẫu 10–19), d3 `@cuoi:2` (mẫu 19–27,5). Script `scripts/tao_anh_ep06.py`, `tao_gen_ep06.py`.
Nhạc: `nhac/thu-vien/fb-40.m4a` (chủ dự án chọn; nhạc gốc fb-10 đã dùng ở EP04).
Muse: profile-7 tài khoản cũ hết lượt (budget) 13:38 → chủ dự án đăng nhập tài khoản mới, side chat mới `(link chat: xem muse-chat.json tren may)`.
d1 đạt lượt đầu; d2, d3 gửi kèm ảnh cận mặt `anh/mina-mat-ep06.png` đứng đầu — cả 3 đạt lượt đầu, không nhát cắt, tạ giữ nguyên.
Dựng `ep06-mobility-barbell/video/ep06-thu.mp4` 28,3 s = 3 clip 0(0,04)–9,9, ×1,047, nhạc fb-40, chữ từng động tác (filter trong file: ffmpeg 8 dùng `-/filter_complex <file>`).

## Việc tiếp
Đã dọn video/ và anh/ của EP02–04. Chờ chủ dự án gửi reel gym mới (các reel khác ở `content/video-mau/fb/`) → làm theo skill `mina` (`series/gym.md`), chép `scripts/tao_gen_ep01.py`.
- EP06 sửa (chủ dự án báo): d2 cũ hạ tạ xuống trước ngực rồi thanh tạ xuyên qua cổ ra vai (~10–13 s). Làm lại d2 + d3 (d3 nối @cuoi:2) với FIX "bar travels behind the back of her head… never in front of face/neck/chest, never passes through her body" + NEGATIVE chung. (thay bởi sửa lần 2)
- EP06 sửa lần 2: bản FIX "ra sau gáy" vẫn lỗi (chủ dự án báo: hạ trước ngực rồi xuyên qua đầu). Đổi hẳn đường tạ sang FRONT RACK (hạ trước mặt xuống vai trước, giữ trước cổ khi xoay/quỳ/đứng, đẩy lên), d2 BỎ video mẫu (mẫu kéo về đường ra sau). d2+d3 làm lại, soi khung phóng to: đạt. Chữ đổi "bar to front rack". Bài học: nhìn ngang Muse không vẽ được tạ đi ra sau gáy → dùng front rack.
- **EP06 CHỐT 2026-12-24** → `dang-mina-gym/mina-gym-ep06-mobility-barbell.mp4` (28,3 s, nhạc fb-40). Đã dọn `video/` + `anh/`; giữ CSV, muse-chat.json, script.

## EP07 — Leg Day (đang làm 2026-12-24)
Reel `goc/gym-goc-07.mp4` (fb-62, 13,1 s, 5 cảnh: khoanh tay / đi tới khung / Bulgarian split squat tạ đơn / Romanian deadlift tạ đòn / selfie gương). Reel 63 (montage 7 cảnh/8,8 s) và 64 (selfie gương, không bài tập) chủ dự án bỏ.
Đồ A `mina-gym-babyblue-*` (áo thun trắng oversize in ngôi sao vẽ tay thay hình hoạt hình bản quyền + biker xanh baby), tóc thả. Phương án B `mina-gym-pink-*` để dành.
2 clip khung GPT riêng (`ep07-khung-d1/d2.png`, gym tầng cao cửa kính), mẫu nét vẽ `mau-d1-net.mp4` (0–1,6 + 4,7–7,4 ×2), `mau-d2-net.mp4` (7,6–11,3 ×2). Bỏ selfie cuối. Nhạc đề xuất fb-11 (18,2 s). Script `scripts/tao_anh_ep07.py`, `tao_gen_ep07.py`. Muse profile-7, chat series 4cae3aad….
- d1, d2 đạt lượt đầu (d1 Muse chép 1 nhát cắt ở 3,5 s pose→split squat, sạch, giữ). Dựng d1 0,2–9,9 + d2 0,04–9,0, ×1,03 → `video/ep07-thu.mp4` 18,1 s, nhạc fb-11. Chữ: LEG DAY / 2 moves · glutes on fire → BULGARIAN SPLIT SQUAT 3 × 12 → ROMANIAN DEADLIFT 3 × 10 → LEG DAY DONE / save it for your next leg day. Chờ xem.
- **EP07 CHỐT 2026-12-24** → `dang-mina-gym/mina-gym-ep07-leg-day.mp4` (18,1 s, nhạc fb-11). Đã dọn `video/` + `anh/`; giữ CSV, muse-chat.json, script.

## EP08 — BỎ (2026-12-25)
Reel fb-78 (cởi áo nỉ, người mẫu thể hình gồng khoe cơ) — chủ dự án bỏ: "không hợp series". Bản Muse: Mina thành cơ bắp + mặt trôi về người reel dù nét thô + prompt cấm. Reel trả về `video-mau/fb/`, đã xóa thư mục tập, script, nhạc, ảnh đồ creamsw/greysw.
Bài học: reel người cơ bắp / khoe cơ → không nhận cho Mina (video mẫu kéo cả thân hình lẫn mặt).
Muse Gym từ 2026-12-25: **profile-5 / 9340**, chat `(link chat: xem muse-chat.json tren may)` (cấu hình mẫu `muse/muse-chat.json`, chép sang tập mới).

## EP08 — Back Day (đang làm 2026-12-25)
Reel `goc/gym-goc-08.mp4` (fb-70, 23,9 s, quay sau lưng): tủ đồ → đẩy vai máy → kéo cáp ngồi → (chèo tạ đơn, bỏ) → hít xà → quỳ kéo cáp. Nhạc gốc `nhac-goc-08` (23,9 s).
Đồ B `mina-gym-blackjs-*` (jumpsuit đen hở lưng dây chéo + áo khoác crop đen + tất len nâu); A `plumjs` để dành. Ảnh theo bộ chung `mina-chung` (mina-mat-chuan đứng đầu), không cơ bắp.
4 clip khung riêng `ep08-khung-d1..4.png` (d3, d4 kèm khung d2 "SAME gym"), mẫu nét mịn `mau-d1..4-net.mp4` (0–6,3 / 6,4–8,95+15,6–17,6 / 9,0–15,5 / 19,65–23,9). Script `tao_anh_ep08.py`, `tao_gen_ep08.py`. Muse profile-5.
- 4/4 clip đạt lượt đầu (profile-5, chat 4e1347f2…); d1 Muse chép 3 nhát cắt góc máy của reel (giữ). Dựng d1 0,5–2,9+4,4–5,6+7,3–9,9, d2 4,0–9,6, d3 3,0–8,0, d4 0,8–4,6+6,0–9,9, ×1,03 → `video/ep08-thu.mp4` 23,8 s, nhạc gốc. Chữ BACK DAY / come train with me → SHOULDER PRESS 3 × 12 → SEATED CABLE ROW 3 × 12 → PULL-UPS 2 reps → KNEELING PULLDOWN 3 × 10.
- **EP08 CHỐT 2026-12-25** → `dang-mina-gym/mina-gym-ep08-back-day.mp4` (23,8 s, nhạc gốc). Đã dọn `video/` + `anh/`; giữ CSV, muse-chat.json, script.

## EP09 — Cable Legs (chốt 2026-12-25)
Reel `goc/gym-goc-09.mp4` (fb-83, 29,7 s, 5 bài máy cáp, có chữ + logo che khi làm mẫu). Đồ A hoodie teal (`mina-gym-tealhd-*`), gym kho tối tường tranh vẽ cam/kem không chữ.
3 clip nối `@cuoi` (chat Muse mới profile-5 `23a69e62…`, chat cũ 4e1347f2 kẹt → `url_ket_2026_12_25`). d2+d3 gen lại 1 lần (mặt tròn, chân lơ lửng). Bỏ đoạn step-ups (ghế tự hiện ra ở chỗ nối) theo chủ dự án.
**CHỐT** → `dang-mina-gym/mina-gym-ep09-cable-legs.mp4` (23,4 s): GOBLET SQUAT → B-STANCE RDL → SUMO SQUAT → KICKBACKS. Nhạc fb-33 nối 2 lần (bỏ "Viết sao về tôi" — hợp Style hơn; bỏ audio TikTok). Đã dọn `video/` + `anh/`.

## EP10 — Hip Mobility (chốt 2026-12-25)
Reel `goc/gym-goc-10.mp4` (fb-88, 15 s, giãn hông với ghế dài, phòng trắng tối giản; chữ reel che khi làm mẫu). Đồ A áo crop dài tay gân trắng + legging xanh xô thơm + tất trắng (`mina-gym-sagels-*`; B `blushls` để dành).
d1 khung GPT (ghế có sẵn từ đầu) + mẫu 0–10; d2 lần đầu `@cuoi:1` bị Muse CHẶN (khung cuối d1 quay lưng sát mông + xoay hông quay lưng) → khung GPT riêng `ep10-khung-d2.png` nghiêng 3/4 trước, khung rộng, prompt bỏ quay lưng → đạt.
**CHỐT** → `dang-mina-gym/mina-gym-ep10-hip-mobility.mp4` (18,1 s): d1 0–9,9 + d2 0,04–8,8, ×1,03. Chữ UNLOCK TIGHT HIPS / 3 moves → HIP FLEXOR STEP-UP → LATERAL HIP SHIFT → HIP OPENER (45 sec each side) → hips unlocked. Nhạc gốc nối 2 lần. Đã dọn `video/` + `anh/`.

## EP11 — Dumbbell RDL (chốt 2026-12-25)
Reel `goc/gym-goc-11.mp4` (fb-103, 18,6 s: 8,5 s đứng tạo dáng quay thấp sau lưng + RDL tạ đơn). Bỏ đoạn tạo dáng; góc máy đổi sang nghiêng 3/4 trước, ngang hông, khung rộng (tránh Muse chặn). Đồ A be latte (`mina-gym-latteset-*`; B `mochaset` để dành).
Tài khoản Muse profile-5 hết lượt tuần (chat 23a69e62) → chủ dự án đăng nhập tài khoản mới, chat Gym mới `ded62dcf…`.
d1 khung GPT + mẫu nét 8,55–18,55; d2 `@cuoi:1` không mẫu. Cả 2 đạt lượt đầu; cuối d2 tạ đặt xuống xuyên mũi giày → cắt d2 ở 5,6 s (đứng cầm tạ cười).
**CHỐT** → `dang-mina-gym/mina-gym-ep11-dumbbell-rdl.mp4` (15,0 s): RDL DAY / glutes & hamstrings → DUMBBELL RDL 4 x 10 → slow down / squeeze at the top → save it for leg day. Nhạc gốc. Đã dọn `video/` + `anh/`.

## EP12 — Cable Kickback (chốt 2026-12-25)
Reel `goc/gym-goc-12.mp4` (fb-105, 11,3 s, kickback cáp quay nghiêng; có người thứ hai + chữ đùa "chị em tập chung bài" → bỏ). Đồ A đen (`mina-gym-blackrun-*`: bra + short chạy bộ đen; B `pinkrun` để dành).
d1 khung GPT (nghiêng, dây cáp tới cổ chân) + mẫu nét 0–10 che chữ; d2 `@cuoi:1` không mẫu (2 lần đá + tháo cáp + tạo dáng). Cả 2 đạt lượt đầu, chat `ded62dcf…`.
**CHỐT** → `dang-mina-gym/mina-gym-ep12-cable-kickback.mp4` (18,1 s): d1 0–9,9 + d2 0,04–8,8, ×1,03. Chữ CABLE KICKBACK / 3 x 12 each leg → squeeze at the top / slow on the way back → glutes on fire. Nhạc gốc nối 2 lần. Đã dọn `video/` + `anh/`.

## EP13 — Hourglass Cable (chốt 2026-12-25)
Reel `goc/gym-goc-13.mp4` (fb-98, 25,2 s: hook tựa giá tạ + kickback cáp + lunge cáp + squat cáp; chữ "50kg tạo đường hồ cát", logo SODA, tai nghe chụp). Bỏ tai nghe, bỏ ~5 s squat cuối. Đồ B xanh da trời nhạt (`mina-gym-skylg-*`; A `ashlg` để dành).
d1 khung GPT (hook tựa giá tạ) + mẫu nét 0–10 (che chữ/logo vùng trên, LÀM MỜ MẶT người reel ở hook 0–2,4 s để Muse không chép mặt) → mặt hook 0,85; d2 `@cuoi:1` + mẫu 10–20. Cả 2 đạt lượt đầu, Muse chép 2 nhát đổi góc của reel (giữ).
**CHỐT** → `dang-mina-gym/mina-gym-ep13-hourglass-cable.mp4` (19,3 s): d1 0–9,9 + d2 0,04–10, ×1,03. Chữ HOURGLASS WORKOUT / 3 cable moves → CABLE KICKBACK → CABLE LUNGE → CABLE SQUAT → hourglass loading. Nhạc gốc. Đã dọn `video/` + `anh/`.

## EP14 — Upper Body Day (chốt 2026-12-25)
Reel `goc/gym-goc-14.mp4` (fb-110, 26 s, mỗi bài một gym khác: lat pulldown, máy đẩy vai, kéo cáp ngồi, duỗi tay dây thừng + selfie gương; người reel đeo kính). Bỏ kính + selfie. Đồ A bra trắng ngà + legging loe đen (`mina-gym-whitefl-*`; B `lilacfl` để dành). Cả 4 bài trong 1 gym cửa kính cây xanh.
Lượt đầu: d1 (pulldown→đẩy vai) và d2 (kéo cáp→duỗi tay) mẫu ghép 2 đoạn → nửa sau Muse chép reel: nhảy gym khác, mặt trôi (0,13–0,3), mất ống loe. Giữ nửa đầu (d1 0–5,7, d2 0–4,85); làm d3 (đẩy vai) + d4 (duỗi tay + cười) khung GPT riêng cùng gym, KHÔNG mẫu, một cảnh liền → mặt 0,69 / 0,61.
**CHỐT** → `dang-mina-gym/mina-gym-ep14-upper-body.mp4` (21,9 s): d1 0–5,7 + d3 0–5 + d2 0–4,85 + d4 3–10, ×1,03. Chữ UPPER BODY DAY / 4 moves → LAT PULLDOWN → SHOULDER PRESS → SEATED ROW → OVERHEAD TRICEP → upper body done. Nhạc gốc. Đã dọn `video/` + `anh/`.

## EP15 — Glute Kickback Machine (chốt 2026-12-28)
Reel `goc/gym-goc-15.mp4` (fb-99, 26,3 s, máy đá mông đứng, quay sát sau lưng; chữ reel che khi làm mẫu). Đồ A hồng phấn chấm bi (`mina-gym-pinkdot-*`: áo hai dây + biker; B `bluedot` để dành). Gym trần sọc hồng–cam–xanh.
Muse: **side chat mới** profile-5 `(link chat: xem muse-chat.json tren may)` (chủ dự án "tạo ss mới"; chat cũ ded62dcf → `url_ep09_14`).
Lần 1 khung chéo 3/4 trước → chủ dự án: "đạp máy phải góc ngang" + chân đá tự do rời đệm. Làm lại khung **ngang vuông góc** (máy bên trái), prompt khóa đệm lăn dính sau đùi → d1 + d2 (`@cuoi:1`, mẫu 16,3–26,3) đạt, mặt 0,62/0,63.
**CHỐT** → `dang-mina-gym/mina-gym-ep15-glute-kickback.mp4` (19,7 s): d1 0–9,9 + d2 0,04–9,9. Chữ GLUTE KICKBACK → MACHINE KICKBACK 4 x 12 each leg → squeeze at the top → glute day done. Nhạc gốc. Đã dọn `video/` + `anh/`.

## EP16 — Incline Walk 12-3-30 (chốt 2026-12-28)
Reel `goc/gym-goc-16.mp4` (fb-157, 20,7 s: 0,9–2,5 s đứng xoạc 2 chân trên 2 thành máy chạy, rồi đi dốc; quay thấp sau lưng, gym tối). Chủ dự án: "đồ sáng" → croptop quây không dây hở rốn + quần ống rộng vải mỏng (lót kín): A kem be `mina-gym-creambd-*` (B `whitebd`; bản áo thun `creamwl`/`whitewl` bỏ).
Không video mẫu. Lần 1 góc 3/4 trước (d1+d2 đạt, mặt 0,55/0,49) → chủ dự án: "chưa focus được v3", "giữ cảnh cũ để kết hợp" → thêm 2 clip góc **3/4 sau lưng ngang hông**, mở bằng đứng xoạc. Khung GPT lần đầu dốc như cầu trượt (chủ dự án chê) → prompt "gentle realistic incline 8–10°".
Góc sau: lúc Mina ngoái lại mặt tròn (0,26–0,38) → cắt bỏ các đoạn ngoái, mặt lấy từ góc trước.
**CHỐT** → `dang-mina-gym/mina-gym-ep16-incline-walk.mp4` (23,3 s): sau d1 0–4,3 | trước d1 2,2–7,4 | sau d1 6,0–9,9 + d2 0,04–2,4 | trước d2 2,4–9,9. Chữ 12-3-30 WALK → INCLINE WALK → HANDS OFF THE RAILS → 30 min done. Nhạc gốc nối 2 lần. Đã dọn `video/` + `anh/`.

## EP17 — Full Body + Cardio (BỎ 2026-12-29 — chủ dự án không dùng; reel trả về video-mau/fb/165)
Reel `goc/gym-goc-17.mp4` (fb-165, 59,6 s, 8 bài mỗi bài một phòng; chữ hướng dẫn dày ở nửa trên). Đồ: giống reel (bra dây đan chéo lưng + biker) màu **xanh baby** `mina-gym-babycb-*` (chủ dự án duyệt), tóc tết lệch vai trái. Gym sang ban đêm tường be đèn vàng, cửa sổ vòm.
7 clip, mỗi clip khung GPT riêng cùng gym (`ep17-khung-d1..7.png` đã gen, ổn): d1 chèo thuyền · d2 reverse pec deck (mẫu 5,95–15,55) · d3 chest-supported row (mẫu 15,6–21,5) · d4 decline crunch (ngang) · d5 leg extension · d6 leg press (ngang) · d7 nhảy bục step + vung tạ ấm (mẫu 49,95–59,45). Mẫu nét đã che chữ. Script `tao_anh_ep17.py`, `tao_gen_ep17.py` → `ep17-full-body/gen-video.csv`.
Chủ dự án: "đợi xong style rồi tiếp" → chưa chạy Muse (lúc đó phiên khác chạy Yoga EP10). Khi chạy: chia 7 clip cho profile đang rảnh (5/9340 chat 42cecda5…, 7/9342), dùng ~6 s mỗi bài, nhạc gốc, chữ tên bài + hiệp.
Đã chạy Muse trên chat mới 2e6ad858 (profile-5, tài khoản mới sau khi bị đăng xuất); d7 làm lại 1 lần (mặt tròn cười há). Bản dựng 7 đoạn ~6 s + chữ tên bài/hiệp, nhạc gốc.

## EP18 — Night Treadmill (CHỐT 2026-12-28)
Reel `goc/gym-goc-18.mp4` (fb-155, 11,1 s). Đồ giống reel `mina-gym-moto-*`: áo khoác zip crop đen tay trắng + bra kem + legging đen cạp chéo + tất trắng cao, tóc dài mái thưa. Gym đêm, cây nhiệt đới sau kính.
2 clip: d1 khung GPT (3 s hook tựa máy vén tóc → lên máy đi → ngoái tay trái tim), d2 @cuoi:1 (đi → quay ra chữ V). d2 mặt ~0,3 khi quay chính diện, làm lại 1 lần vẫn ~0,34.
Bản 19,8 s chủ dự án chê "toàn quay lại, lặp lại nhiều" → chốt bản ngắn 12,4 s: d1 0–9,9 + d2 0,04–2,6, chỉ 1 lần ngoái. Final `dang-mina-gym/mina-gym-ep18-night-treadmill.mp4`.
Bài học: reel đi bộ ngắn → 1 clip + 1 lần ngoái là đủ; đừng plan nhiều lần quay ra camera (lặp + mặt dễ trôi).

## EP19 — Smith Shoulder Press (CHỐT 2026-12-28)
Reel `goc/gym-goc-19.mp4` (fb-156, 15,4 s, đẩy vai máy Smith ngồi, quay sau lưng + gương). Đồ `mina-gym-sagewl-*`: áo ống xanh rêu + quần nỉ ống rộng kem, tóc búi thấp.
d1 bản 1 (ghế có lưng tựa đổi thành ghế phẳng khi ngồi + hook yếu) → chủ dự án chê → làm lại d1 với khung GPT tạo dáng (tay nắm thanh đòn, chống hông, ngoái cười) + ref thứ 4 = khung đầu d2 (cùng ghế phẳng) + `khung_cuoi` = khung đầu d2 → nối d2 cũ, không gen lại d2. Ghế xoay nhanh ~4 s → che bằng xfade 0,3 s (d1 0–4,05 | 4,15–9,9).
d2 @cuoi:1 + mẫu nét 5,4–15,4; cắt 0,04–8,8 (bỏ đoạn Muse tự ngoái camera). Final 18,3 s `dang-mina-gym/mina-gym-ep19-smith-press.mp4`.
Bài học: hook = tạo dáng rõ rồi vào bài; đạo cụ (ghế) phải giống hệt từ khung đầu → khóa bằng ảnh ref chỗ + câu "never changes shape".

## EP20 — Full Body 2 (CHỐT 2026-12-29)
Reel `goc/gym-goc-20.mp4` (fb-170, 60,4 s, 7 bài, chữ dày phía trên — đã che trước khi làm nét). Đồ `mina-gym-navycb-*`: bra navy dây chéo lưng + biker navy, tóc đuôi ngựa cao. Gym sáng kính phố, trần gỗ.
Chat Muse mới e14fe45a (chủ dự án "tạo ss mới"). 7 clip: d1 hook 3/4 trước + squat, d2 @cuoi squat (bỏ: lặp d1, mặt nhòe), d3 @cuoi đẩy vai quay lưng, d4 bench press (bỏ theo chủ dự án), d5 cable row ngang, d6 bench crunch, d7 sit-up press.
Ảnh lỗi: bench press góc ngang thuần → thanh đòn chĩa vào camera thành khúc ngắn → gen lại góc 3/4 từ phía chân.
Final 34,7 s: d1 0–8,5 | xfade 0,3 | d3 3,0–9,0 | d5 0,3–6,3 | d6 0,3–6,3 | d7 0–8,5; nhạc gốc. `dang-mina-gym/mina-gym-ep20-full-body-2.mp4`.

## EP21 — Abduction Squat (CHỐT 2026-12-29)
Reel `goc/gym-goc-21.mp4` (fb-154, 9,3 s): máy standing hip abduction (bục phẳng, 2 tay cầm cong cao, 2 đệm dọc ngang gối), squat đẩy gối ra, quay thẳng sau lưng ngang hông. Đồ `mina-gym-redtee-*`: áo phông trắng phối đỏ buộc vạt + biker đen, đuôi ngựa cao.
Lần 1 vẽ sai máy (máy squat bục thường) + góc 3/4 xa → chủ dự án: "khác video gốc", "2 máy khác hẳn" → gen lại khung với ảnh máy cắt từ reel (`the-may.png`) làm ref thứ 4, d2 góc thẳng sau lưng ~2,5 m như reel; làm lại d1+d2 (chat mới 7943024a).
Final 16,7 s: d1 0–9,9 (hook + lên máy + squat) | d2 0,8–7,6 (bỏ 0,8 s đầu zoom/máy đổi hình); nhạc gốc nối 2 lần. `dang-mina-gym/mina-gym-ep21-abduction-squat.mp4`.
Bài học: máy lạ → luôn cắt 1 khung máy trống từ reel làm ảnh ref cho GPT; góc máy bám reel (trừ cận soi).
