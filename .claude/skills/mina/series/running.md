# Mina Running — ghi chú riêng (`content/mina-running/`)

Mina chạy bộ, làm lại từ reel mẫu. Mở 2026-12-28. Phần chung: [../SKILL.md](../SKILL.md). Trạng thái: `content/mina-running/STATUS.md`.

| Tập | Thư mục | Reel | Bối cảnh | Đồ | Kết quả |
|---|---|---|---|---|---|
| EP01 Night Track Run | `ep01-night-track/` | `running-goc-01` (fb-126) 14,8 s selfie liền cảnh | sân vận động ban đêm | áo thun chạy + short navy | **chốt** 2026-12-28, 19,6 s, nhạc gốc; mặt 0,69/0,62 |
| EP02 Lakeside Run | `ep02-lakeside-run/` | `running-goc-02` (fb-235) 12,2 s quay chậm, liền cảnh | công viên ven hồ, liễu | áo lửng trắng phối đen + quần ôm trắng (`mina-running-white-*`, chân đã kéo dài) | **chốt** 2026-12-29, 9,4 s, nhạc gốc: 1 clip đạt ngay lượt 1, chạy mềm; mặt 0,46; mẫu nét `scripts/net_ep02.py` nguyên tốc độ, không lặp |
| ~~6 Running Drills~~ | — | fb-223, 6 bài bổ trợ quay ngang | công viên ven sông bình minh | áo trắng + biker hồng (`mina-running-blush-*`) | **BỎ** 2026-12-29, động tác cứng |

## MINA CHÂN DÀI — bắt buộc mọi tập sau EP01 (chủ dự án dặn 2026-12-29)
Series này Mina phải có **đôi chân dài, thon, săn**, nhìn ra ngay ở mọi khung. Mặt, eo, hông, vòng 1 giữ như SKILL.md; chỉ kéo dài chân.
- **Ảnh mẫu đồ (GPT), thêm sau câu BODY** (bỏ "about 166 cm"): "Her legs are noticeably LONG and slender-toned, clearly longer than in the SECOND reference: high waistline,
  legs from hip to heel a little over half of her total height, long thighs and long lower legs, a tall model-like runner's proportion of about 172 cm; head small in proportion; natural and realistic, never stretched or distorted."
- **Khung đầu (GPT):** "same LONG legs as in the SECOND and THIRD reference photos, never shortened"; thấy trọn chân tới giày. Góc rộng selfie nhìn từ trên xuống làm chân ngắn → máy ngang hông/ngực, cách ~4 m.
- **Prompt Muse, trong CHARACTER:** "long, slender-toned legs, high waistline, leg length exactly as in the start frame and never shorter"; NEGATIVE thêm "short legs, shortened legs, stocky proportions".
- **Đồ khoe chân dài:** cạp cao, áo ôm kết thúc ngay cạp, quần biker ngắn hơn giữa đùi một chút nhưng vẫn kín; tất cổ thấp. Tránh quần quá gối, tất cao.
- **Kéo dài chân trên ảnh mẫu — bước bắt buộc** (EP02 Lakeside): GPT bám ảnh dáng chuẩn nên chỉ tả bằng lời thì chân vẫn ~51 %. Gen ảnh mẫu đứng thẳng hai chân, rồi
  `python scripts/chan_dai.py <vào> <ra> <y gấu quần> <y cổ chân> 1.27` (y tính 0..1; chỉ giãn đùi + bắp chân, mặt/thân/giày giữ nguyên) → dùng ảnh đó cho GPT khung đầu và Muse.
- **Đo:** đáy quần → gót ≥ ~54 % chiều cao (không đo từ cạp quần: cạp cao thì lúc nào cũng "đạt"). Soi lại tỉ lệ ở khung đầu và clip.
- Ảnh mẫu cũ (`mina-running-blue-*`, `mina-running-blush-*`) làm trước luật này → muốn dùng lại đồ thì gen lại bản chân dài.

## CÔNG THỨC ĐANG TỐT NHẤT (EP02 Lakeside, chủ dự án khen "ổn đấy", 1 clip đạt ngay lượt 1)
1. **Chọn reel:** chạy thật, quay chậm, liền một mạch không cắt, máy tele đi ngang theo người.
2. **Video mẫu = 10 s liền của reel, nguyên tốc độ, không lặp** (`scripts/net_ep02.py`): nét đen nền trắng, 24 fps, 540×960, < 3 MB; mặt làm mờ theo tâm đầu nội suy từng 0,5 s (reel mới phải đo lại tâm).
3. **Khung đầu trùng pha chân với mẫu:** trích nét dáng của reel ở giây X làm ảnh tham chiếu dáng cho GPT, rồi bắt đầu video mẫu đúng từ giây X → Mina vào bước chạy ngay, không khựng.
4. **Prompt** (`scripts/tao_gen_ep02.py`): đoạn MOTION QUALITY (trọng lượng lún vào gối khi chạm đất, cổ chân đẩy đi, hông vai xoay ngược, mỗi bước hơi khác nhau) + NEGATIVE "stiff robotic motion, mechanical repeated loop, treadmill look"; `video_spec` ghi "smooth cinematic slow motion", bỏ "real live-action speed".
5. **Bỏ qua chi tiết thừa của mẫu bằng lời** (tất cao, kính trên mũ, chữ trên quai, dáng, chân): Muse không chép cái nào.
6. **Thân cây/ghế lướt qua tiền cảnh** Muse chép theo nét rất đẹp, tạo chiều sâu. Đừng để vật che người ở khung cuối → cắt trước đó.
7. **Kiểm:** `scripts/do_giat.py <clip>` (khung giật/đứng) + lưới 12 fps hai đoạn 2,5 s.
- **Còn yếu:** mặt 0,46, hơi đầy ở giây 2–3; máy tiến gần theo mẫu dù prompt dặn giữ trọn người → nửa sau bàn chân ra khỏi khung. Muốn thấy trọn chân thì thu nhỏ hình trong video mẫu ở đoạn sau (chưa thử).
- Chữ: đầu y=170, cuối y=56 (máy gần, mũ lên cao); soi khung có chữ để không đè mũ.

## Khác các series khác (EP01: 2/2 clip đạt lượt đầu)
- **Máy selfie di chuyển cùng Mina**: máy cách một sải tay, ngang tầm mắt, cùng tốc độ; người giữ chỗ trong khung, nền trôi ra sau. Điện thoại không bao giờ hiện trong hình; tay phải cầm máy, chỉ tay trái tự do.
- `video_spec` không có câu "No camera movement" (khác Action).
- Tai nghe trắng + đồng hồ tay trái ở mọi khung.
- **Có chữ** (chủ dự án chốt 2026-12-28): hook 2,4 s + một dòng kết, kiểu chữ Gym.

- **Reel selfie sát mặt → không gửi video mẫu** (theo Style EP09), tả động tác bằng lời.
- **"Duỗi tay ra xa hơn" giữa clip làm Muse nhảy khung** (EP01 d2 3,58 s) → lần sau bỏ câu này; chữa khi dựng: phóng đoạn sau khớp mặt rồi thu dần 0,7 s + mờ 3 khung (`scripts/dung_ep01.py`). Mờ 0,25 s không phóng thì chồng hai mặt.

- **Đồ tôn dáng cho bài nâng gối/sải chân: quần biker giữa đùi**, không short ngắn xẻ tà (EP02: co lên hở mông ở khung sải chân ở tập 6 Running Drills, gen lại vẫn hở).
- **ĐỘNG TÁC PHẢI MỀM, TỰ NHIÊN** (chủ dự án bỏ tập 6 Running Drills vì "động tác cứng khá tệ", 2026-12-29). Nguyên nhân nghi ngờ: mẫu nét vẽ lặp một chu kỳ ~0,6 s, 3 bài nhồi vào một clip, tập tại chỗ với máy đứng yên → Muse làm như máy.
  · Không nhận reel bài bổ trợ/tập tại chỗ nhiều bài; ưu tiên chạy thật liền mạch, có di chuyển, 1–2 hành động một clip như EP01.
  · Không lặp chu kỳ ngắn trong video mẫu; đoạn mẫu phải là chuyển động liền ở tốc độ gốc, không có thì tả bằng lời.
  · Soi chuyển động liên tiếp 12–24 fps (nhún, vai, hông, tay đánh, tóc có theo nhịp không), không chỉ xem lưới ảnh tĩnh; cứng thì nói thẳng với chủ dự án, đừng báo "đạt".
- Chữ tên bài đặt ở khoảng trời trống trên đầu (y≈505), đừng đè tán lá (y=48).

## Muse
chrome-profile-9 / cổng 9344 (`muse-auto/1-dang-nhap-chrome-9.bat`), chat `https://muse.ai/thread/f4e1667e-783a-4bb9-9b2c-275755f40bc6` (từ EP02) (`muse/muse-chat.json`).
