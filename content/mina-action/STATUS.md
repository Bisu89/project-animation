# Mina Action — trạng thái

Mina đánh võ / tập bổ trợ võ (Muay Thai, boxing, kickboxing) làm lại từ reel mẫu. Skill: `.claude/skills/mina/` + `series/action.md`.

| Tập | Thư mục | Reel gốc | Nội dung | Trạng thái |
|---|---|---|---|---|
| EP01 Hip Mobility | `ep01-first-round/` | `goc/action-goc-01.mp4` (fb-176, 23,9 s) | Giãn hông để đá cao: hook đá cao + 4 bài | **chốt** 2026-12-28, 39,6 s → `dang-mina-action/mina-action-ep01-hip-mobility.mp4` |
| (để dành) | — | `goc/action-goc-02.mp4` (fb-160, 14,0 s) | Muay Thai đối đích với HLV → chuyển sang đánh bao cát (hướng A) | dành cho EP02 |

## EP01 "Hip Mobility for High Kicks"
Reel fb-176: 23,9 s, một góc máy cố định, chữ "Exercise 1…4" trên màn hình, phòng MMA có lồng lưới (chữ/logo phải che khi làm nét vẽ).

- **Luật series** (chủ dự án chốt 2026-12-28): Mina một mình, không có người thứ hai chạm vào.
- Đồ: **croptop ống hồng không dây, không tay** + short Muay Thai đen viền trắng, chân trần, tóc đuôi ngựa cao (`models/anh/mina-action-pinkmt-truoc/sau.png`).
- Bối cảnh: phòng tập võ ban ngày — gương trái, giá găng đỏ/đen, sàn thảm xám, cửa sổ cây xanh, bao cát treo. Không chữ/logo.
- Camera cố định, nhìn ngang, toàn thân; cảnh sàn đặt máy ngang hông nhìn ngang (không nhìn từ trên xuống).

| Clip | Giây | Nội dung | Khung đầu |
|---|---|---|---|
| d1 | 0–10 | Hook: đứng cạnh bao, tay chạm bao giữ thăng bằng, đá cao 2 lần + đá vòng cao, giữ chân cao | `ep01-khung-d1.png` |
| d2 | 10–20 | Bài 1 (ngồi chống tay sau, nâng gối cao 10×3) + Bài 2 (ôm cẳng chân giữ 30 s) | `ep01-khung-d2.png` |
| d3 | 20–30 | Bài 3: squat sâu chân rộng, tay đẩy đùi trong (15×3) | `ep01-khung-d3.png` |
| d4 | 30–38 | Bài 4: ngồi 90-90 xoay hông, giữ 10 s ×5, khung rộng, thế kết | `ep01-khung-d4.png` |

- Nhạc: `nhac/nhac-goc-01.m4a` (23,9 s → nối ×2, `acrossfade=d=0.4`).
- Chữ: 2,4 s đầu hook "HIP MOBILITY FOR HIGH KICKS", rồi MOVE 1 · 10×3 / MOVE 2 · HOLD 30s / MOVE 3 · 15×3 / MOVE 4 · HOLD 10s ×5, kết một dòng.
- **Rủi ro cần soi kỹ**: áo ống không dây ở các bài nằm/ngồi sàn dễ bị Muse làm tụt hoặc trông như đồ lót (bài học Yoga EP04) → prompt đã ghi "stays firmly in place", soi từng clip, hỏng thì đổi sang croptop ống có quai nhỏ.

### Kết quả EP01 (chốt 2026-12-28)
4/4 clip đạt lượt đầu, không clip nào phải cắt đầu. Điểm mặt TB 0,44–0,48 (soi lưới đúng mặt Mina; điểm thấp là khung cúi/nghiêng/mờ).
Áo ống không tụt ở mọi tư thế sàn. Nhạc gốc reel nối ×2 (rủi ro Content ID).
Muse: profile-8 / 9343, chat `(link chat: xem muse-chat.json tren may)`.
Lỗi gặp phải: profile-7 mất mạng (`ERR_TUNNEL_CONNECTION_FAILED`) giữa lượt gen → chủ dự án xóa profile-7, tạo profile-8; mỗi lần chạy lại tool mở một side chat mới.

## EP03 "Bottle Kick" — hài (2026-12-29, **CHỐT** 2026-12-29)
- Reel `goc/action-goc-04.mp4` (fb-198, 13,7 s). Mạch ĐÚNG (chủ dự án sửa): tháp **3 chai nước xếp chồng** trên **tủ gỗ cao**; Mina co gối ngắm rất ngầu,
  tung chân nhưng ống chân đập vào **cạnh tủ gỗ** → tủ đổ, chai rơi → hét, ôm ống chân nhảy lò cò. KHÔNG phải thử thách đá qua chai.
- Khung `ep03-khung-d1.png` đã gen lại đúng đạo cụ. Chỉ 1 clip nên không có d2 (ảnh d2 hiểu sai đã xóa).
- EP02 "Bag Work": montage 13,8 s **CHỐT** 2026-12-29, thay nhạc reel bằng tiếng đánh bao + beat house (`scripts/dung_ep02_am_thanh.py`).

## EP01 đổi nhạc vì DÍNH BẢN QUYỀN (2026-12-29, **chốt bản A phonk**, đã thay ở dang-mina-action/ + dang_2812/)
- `nhac-goc-01` / `fb-176` dính bản quyền → không dùng lại. Thử 2 beat tự tổng hợp (`scripts/lam_nhac_goc.py`, không sample ngoài): `nhac/goc-tu-lam-phonk.wav`, `goc-tu-lam-house.wav`.
- Bản nghe thử: `ep01-first-round/video/ep01-nhac-phonk.mp4` / `-house.mp4`. Chọn xong: chép đè `dang-mina-action/` VÀ bản sao `content/dang_2812/`.
- Bản chốt `dang-mina-action/mina-action-ep03-bottle-kick.mp4` 11 s (chờ đăng), dựng bằng `scripts/dung_ep03.py`: ngắm → đá trúng tủ → REPLAY chậm 0,5× (chèn ở 6,37 s để che nhát nhảy dáng) → nhảy lò cò.
  Tiếng: tiếng Muse + beat `goc-tu-lam-house.wav` (tắt lúc va, vào lại khi lò cò). Clip lượt 1 bị đá 2 lần xuyên chai + quần chép từ mẫu nét; gen lại 1 lần đã hết.

## EP04 "Kick Harder in 3 Moves" (2026-12-29, **CHỐT**)
- Reel `goc/action-goc-05.mp4` (fb-199, 19,9 s). Đồ: croptop ống TRẮNG + short đen (`models/anh/mina-action-whitemt-*`). Phòng MMA tối, lưới sắt, thảm xanh, 1 bao xanh bên phải.
- Plan ~28 s, 4 clip: d1 đá bao liên tiếp 0–5 / d2 squat ngang → đá cao 5–13 / d3 lùi chân hạ gối → bật dậy 13–20 / d4 co gối, nhảy đổi chân, đá bao 20–28.
- Chữ: KICK HARDER IN 3 MOVES; MOVE 1 · 10×3; MOVE 2 · 15×3; MOVE 3 · 18×3. Beat tự làm. Tiếp: mẫu nét + gen-video.csv → Muse profile-8 (chat 051ec206).
- Bản thử `ep04-harder-kicks/video/ep04-thu.mp4` 24,4 s (`scripts/dung_ep04.py`, beat `nhac/goc-tu-lam-phonk-ep04.wav` 145 BPM, cắt theo phách).
- d1 lượt 1 hỏng: mẫu nét 2,4 s bị Muse tự lặp 4 lần (nhảy hình, bỏ khung đầu) → bỏ mẫu, chỉ tả lời: đạt. d2–d4 đạt lượt đầu (d3 lần đầu Muse quá tải).
- EP01–04 đều chốt, chờ đăng ở `dang-mina-action/`.

## EP05 "Wait for the Last Kick" (2026-12-29, **CHỐT**)
- Reel `goc/action-goc-06.mp4` (fb-224, 11,5 s), phô kỹ thuật, phòng tối, máy thấp. Đồ: croptop ống đen + quần LỤA ĐEN ống suông rộng gấu hở, chủ dự án đổi (`mina-action-blacksilk-*`).
- ~13 s, 3 clip: d1 nâng chân thẳng đứng giữ yên + đá liên tiếp 0–5 / d2 đá bao, xoay đá móc, gác chân lên bao 5–9 / d3 nhảy xoay đá, quay lưng đi, tối dần 9–13. Chỉ một dòng chữ WAIT FOR THE LAST KICK. Beat tự làm, khựng lúc giữ chân.
- Bản chốt `dang-mina-action/mina-action-ep05-last-kick.mp4` 16,6 s (chờ đăng) (`scripts/dung_ep05.py`), 3/3 clip đạt lượt đầu. d2 không dùng mẫu nét.

## EP06 "He said girls can't kick" (2026-12-29, plan + khung đã duyệt, đang chạy Muse)
- Reel `goc/action-goc-07.mp4` (fb-174, 13,8 s), taekwondo đá liên hoàn vào hình nộm. Đồ y EP05. Phòng sáng tường xanh, thảm xanh/hồng, không gương; hình nộm cao su xám KHÔNG mặt (Muse làm nó sống → đổi bao đứng).
- ~15 s, 3 clip: d1 đá 3 cú + hụp né 0–5 / d2 xoay đá sau, đá vòng cao liên tiếp 5–10 / d3 nhảy xoay lấy đà, đá trúng đầu hình nộm, phủi tay cười 10–15. Chữ: HE SAID GIRLS CAN'T KICK → ANY QUESTIONS? Beat house, khựng trước cú cuối.
