---
name: mina
description: Skill chung cho MỌI series có nhân vật Mina (cô gái Á Đông dáng đồng hồ cát bốc lửa làm lại bài/dáng từ reel mẫu, reel dọc 9:16, ảnh GPT + Muse có video mẫu + ffmpeg) — Mina Tai Chi (thái cực), Mina Dance (múa Trung Hoa), Mina Gym (gym/tập tại nhà), Mina Style (OOTD/phối đồ), Mina Yoga (yoga/giãn cơ), Mina Action (võ/Muay Thai), Mina Affiliate (thử đồ mua được), Mina Running (chạy bộ), Mina Jump Rope (nhảy dây), Mina Mix (một món đồ nhiều look), và series Mina mới. Dùng khi chủ dự án gửi một reel để Mina làm lại, nói tới Mina / tên một series Mina, làm tiếp/sửa/dựng một tập trong content/mina-*/, hoặc khi viết prompt ảnh/video có Mina, chọn ảnh tham chiếu, sửa lỗi Mina đổi mặt/tròn mặt/mất dáng.
---

# Mina — skill chung (gom 2026-12-24, chủ dự án: "các skill giống nhau, cái gì khác thì note riêng")

Trả lời bằng tiếng Việt. Đọc thêm skill `muse-video` (prompt, nối clip, vận hành tool).
**Phần chung ở file này; khác biệt của từng series nằm trong `series/<tên>.md` — luật trong file series thắng.**
Trạng thái + chi tiết từng tập: `content/<thư mục>/STATUS.md`.

| Series | Thư mục | Ghi chú riêng | File gốc reel | Thư mục đăng |
|---|---|---|---|---|
| Mina Tai Chi | `content/mina-taichi/` | [series/taichi.md](series/taichi.md) | `goc/taichi-goc-0N.mp4` | `dang/` |
| Mina Dance | `content/mina-mua/` | [series/mua.md](series/mua.md) | `goc/mua-goc-0N.mp4` | `dang-mina-mua/` |
| Mina Gym | `content/mina-gym/` | [series/gym.md](series/gym.md) | `goc/gym-goc-0N.mp4` | `dang-mina-gym/` |
| Mina Style | `content/mina-style/` | [series/style.md](series/style.md) | `goc/style-goc-0N.mp4` | `dang-mina-style/` |
| Mina Yoga | `content/mina-yoga/` | [series/yoga.md](series/yoga.md) | `goc/yoga-goc-0N.mp4` | `dang-mina-yoga/` |
| Mina Action | `content/mina-action/` | [series/action.md](series/action.md) | `goc/action-goc-0N.mp4` | `dang-mina-action/` |
| Mina Affiliate | `content/mina-affiliate/` | [series/affiliate.md](series/affiliate.md) | `goc/affiliate-goc-0N.mp4` | `dang-mina-affiliate/` |
| Mina Running | `content/mina-running/` | [series/running.md](series/running.md) | `goc/running-goc-0N.mp4` | `dang-mina-running/` |
| Mina Jump Rope | `content/mina-nhay-day/` | [series/nhay-day.md](series/nhay-day.md) | `goc/nhay-day-goc-0N.mp4` | `dang-mina-nhay-day/` |
| Mina Mix | `content/mina-mix/` | [series/mix.md](series/mix.md) | `goc/mix-goc-0N.mp4` | `dang-mina-mix/` |

Tập chốt mới → vào "Thư mục đăng" của series (hàng chờ đăng). Khi chủ dự án đã đăng, chuyển sang
`content/mina-da-dang/<taichi|mua|gym|style|yoga|affiliate>/` (gom 2026-12-28: Tai Chi EP01–10, Dance EP01–02, Gym EP01–14,
Style EP01–16, Yoga EP01–07).

Series mới cùng kiểu: tạo `content/<series>/` (`models/ goc/ nhac/ scripts/ ep01-<tên>/ STATUS.md`), thêm một file
`series/<tên>.md` (chỉ ghi điểm khác) + một dòng bảng trên + một dòng `CLAUDE.md`.

## 1. Cách một tập chạy (giống nhau mọi series)
Chủ dự án làm nhanh, **không cần quy trình 3 tiêu đề/hook dài**: nhận reel → plan ngắn + ảnh → duyệt → Muse → bản dựng.
1. **Dán reel vào là CHUYỂN NGAY vào series** (chủ dự án 2026-12-30): việc đầu tiên, trước cả khi phân tích, là `mv` + `links.txt` + `DA-DUNG.md` + nhạc như dưới, không chờ hỏi hay duyệt.
   Chủ dự án gửi reel (thường `content/video-mau/fb/NN_<id>.mp4`, link gốc ở dòng có số `NN` đầu dòng trong `links.txt`; hoặc `Downloads/FSave.com_Reels_...mp4`). **Giao reel cho tập là CHUYỂN hẳn, mọi series** (chủ dự án dặn 2026-12-24/25: có video gốc trong series thì **xóa video ở path cũ**, tránh trùng): `mv` file sang `goc/<tiền tố>-goc-0N.mp4` — kể cả reel ở `Downloads/` hay chỗ khác, không để lại bản sao; reel từ `video-mau/fb/` thì xóa thêm dòng `NN` khỏi `links.txt` và ghi 1 dòng vào `content/video-mau/fb/DA-DUNG.md` (số, series, tập, file, link). Tập bị bỏ → trả reel về chỗ cũ (`video-mau/fb/` + dòng `links.txt`). Tách nhạc `ffmpeg -i reel -vn -c:a copy nhac/nhac-goc-0N.m4a`
   **và** lưu vào thư viện chung `content/mina-gym/nhac/thu-vien/fb-NN.m4a` + 1 dòng `THU-VIEN-NHAC.md` (không bao giờ xóa `nhac/`).
2. Đọc reel: `ffprobe`, lưới 2 khung/giây
   (`-vf "fps=2,scale=200:-2,drawtext=font=Arial:text='%{pts\:flt}':fontsize=20:fontcolor=yellow:box=1:boxcolor=black,tile=10x6"`),
   dò nhát cắt `select='gt(scene,0.3)',showinfo`. Chủ dự án bảo "bỏ đoạn đầu" → cắt video lẫn nhạc từ cùng mốc.
3. **Plan ngắn** (bảng giây / động tác / clip, đồ, bối cảnh, nhạc, chữ) + **gen ảnh mẫu đồ + khung đầu d1 → gửi duyệt,
   chờ OK rồi mới chạy Muse** (luật cứng, chủ dự án nhắc nhiều lần). Chủ dự án hay bảo "gen 2 bản" để chọn màu.
4. Muse từng clip (§5), kiểm (§6), ghi `cat_tu/cat_den` vào dict `CUT` của script.
5. Dựng → `video/ep0N-thu.mp4` → gửi (nhắc rủi ro Content ID nếu nhạc reel người khác).
6. Chủ dự án nói "chốt" → làm luôn §8, chỉ liệt kê đã xóa gì.

**Đồ mỗi tập = kiểu đồ trong reel, may tôn dáng** (áo ôm ngực + eo, cạp cao ôm hông). Đổi đồ → gen bộ ảnh mẫu mới
(chính diện + 3/4 sau, nền xám studio, `models/gen-anh.csv` qua `scripts/tao_anh_ep0N.py`), ảnh mẫu cũ sẽ kéo đồ cũ về.
Cùng kiểu đồ với tập trước → dùng lại ảnh mẫu. Script mỗi tập `scripts/tao_gen_ep0N.py` (chép tập trước), không sửa CSV bằng tay.

## 2. Khóa nhân vật Mina (mọi prompt có Mina phải dán đủ)
### Ảnh gốc — MỘT bộ chung cho mọi series (chủ dự án dặn 2026-12-25: "mỗi series 1 mặt khác nhau")
Nguồn duy nhất `content/mina-chung/anh/` (bộ chuẩn = ảnh mẫu Style EP09 váy satin đen, chủ dự án chọn; xem README); chép sang `models/anh/` hoặc `ep0N-*/anh/` khi cần, **không tự tạo mặt riêng**:
- `mina-mat-chuan.png` — ảnh cận mặt chuẩn, **ảnh ĐẦU TIÊN** của mọi lần gen GPT và mọi clip Muse.
- `mina-dang-dai-truoc.png` / `mina-dang-dai-sau.png` — **dáng dùng từ 2026-12-30** (dáng chuẩn kéo dài từ hông, ~7,4 đầu, cao 170 cm chân dài). Bản cũ: `mina-dang-chuan-truoc.png` — dáng chính diện; `mina-dang-chuan-sau.png` — dáng 3/4 sau (mặc váy đen → prompt "IGNORE the dress of the SECOND reference").
- Bộ cũ (`mina-mat-ref.png` = bảng nhân vật có chữ, `mina-dang-v1-ref.png`, `mina-dang-sau-ref.png`) ở `mina-chung/cu/`, không gửi nữa.
- **Bỏ cách cũ** cắt `mina-mat-chuan.png` từ ảnh mẫu đồ của tập: GPT vẽ lại mặt mỗi tập nên mặt trôi dần giữa các tập/series.

### MẶT: chỉ cần RA NÉT Mina, không ép V-line (chủ dự án 2026-12-29, mọi series)
"Chỉ cần nét giống, không cần khuôn mặt cố V-line, làm mẫu bị đơ." Câu ép hàm V / "never rounder" / "face never changes shape" / cấm cười làm mặt đứng hình.
- **BỎ** khỏi prompt ảnh, Muse và câu `--sua`: "slim V-shaped jawline", "narrow cheeks", "never rounder", "no rounder face", "the face never changes shape", "EXACTLY/identical" cho mặt.
- **THAY** bằng: giống nét mặt (mắt, mũi, môi) + biểu cảm sống: chớp mắt, ánh nhìn đổi hướng, khóe môi đổi nhẹ, cười tự nhiên thấy răng cũng được.
- Mặt hơi tròn hơn khi cười/chính diện **không phải lỗi**, không gen lại, không cắt. Chỉ sửa khi thành hẳn người khác hoặc thành người mẫu trong reel.
- Vẫn gửi `mina-mat-chuan.png` đứng đầu. Script tập cũ còn câu cũ → chép sang tập mới thì phải thay.

### KHÓA MẶT qua chuỗi clip (chủ dự án 2026-12-29, Tai Chi EP13: "động tác mượt nhưng mặt thay đổi liên tục")
Khóa **danh tính** (vẫn là Mina), không khóa **hình dạng** (luật trên vẫn giữ: không V-line, mặt hơi đầy khi cười không phải lỗi).
Nguyên nhân trôi: clip `@cuoi` lấy khung cuối clip trước làm khung đầu → lệch mặt nhỏ ở mỗi clip **cộng dồn**, clip 3 thành cô khác.
1. **Ảnh nối sửa mặt** cho mọi clip thứ 2 trở đi của chuỗi liền cảnh (thay `@cuoi` thô): sau khi xem clip N, gen GPT
   `gui_kem = mina-mat-chuan.png;<tap>-clipN-cuoi.png`, prompt: "Recreate the SECOND reference photo EXACTLY: same framing, camera, pose and limb positions,
   outfit, place, light, fabric motion. Change ONLY her face: clearly the woman of the FIRST reference photo (same eyes, brows, nose, lips), natural expression,
   keeping the head angle of the SECOND photo. Sharp, no motion blur on the face." → `dN+1-khung-dau.png`. Chỉ tốn 1 ảnh GPT, không tốn lượt Muse.
   Seam ảnh nối ↔ clip trước gần như trùng → mờ chuyển `mo` 0,25 s là liền. Mẫu: `content/mina-taichi/ep13-river-town/gen-anh-noi.csv`.
2. **Chọn điểm cắt clip N ở khung mặt rõ** (không nhòe, không quay lưng hẳn) để ảnh nối có mặt thấy được; tránh cắt giữa cú xoay nhanh.
3. **Khối FACE LOCK** trong prompt Muse (sau CHARACTER): "She is the same woman from the first to the last frame; through every fast turn and strike her
   features stay those of the close-up face reference (same eyes, brows, nose, lips), never becoming a different girl or the woman of the reference video."
   Không thêm chữ về hàm/má/độ tròn.
4. **Soi**: so khung rõ mặt của clip mới với clip 1 và ảnh chuẩn (không chỉ điểm soi_mat). Clip N+1 đã thành người khác → đó là lượt gen lại duy nhất, chạy từ ảnh nối sửa mặt.
5. Chuỗi phải chạy **lần lượt** (xem clip N → ảnh nối → clip N+1); không xếp hàng nhiều clip `@cuoi` một lúc.

### Ảnh GPT (ảnh mẫu đồ, khung đầu)
`gui_kem` ảnh mẫu = `mina-mat-chuan.png;mina-dang-dai-truoc.png` (ảnh sau: `mina-mat-chuan.png;mina-dang-dai-sau.png`; bản kéo dài ~7,4 đầu trong `mina-chung/anh/`, THAY `mina-dang-chuan-*` từ 2026-12-30). Khung đầu = `mina-mat-chuan.png`;ảnh mẫu trước;ảnh mẫu sau;ảnh tư thế (`the-mau-d1.png`, khung reel đã che chữ) — prompt: mặt theo ảnh 1, đồ/dáng theo ảnh 2–3, tư thế ảnh 4
[;khung clip trước làm ảnh thứ 4 "SAME place, keep everything identical" nếu clip có khung riêng cùng chỗ].
```
FACE = "The young East Asian woman is recognisably the woman in the FIRST reference photo: similar features, same dark brown almond eyes, same natural brows,
 same soft lips, a natural relaxed face with a lively expression, small stud earrings, natural realistic skin with fine pores, light makeup; <kiểu tóc theo reel, luôn tóc ĐEN>. "
# DÁNG CHUẨN MỌI SERIES MINA (chủ dự án 2026-12-30: "đồng hồ cát nhưng vẫn đầy đặn, cao 1m7, chân dài, tỷ lệ đầu không bị to"; eo "quá bé đến vô lý" bị chê)
BODY = "Body proportions and fullness EXACTLY like the woman in the SECOND reference photo (IGNORE the dress of the SECOND reference): a tall, FULL,
 voluptuous hourglass figure about 170 cm, never slim or skinny: a large full rounded bust, a slim but REALISTIC natural waist in proportion to her
 ribcage and full figure (never pinched, never wasp-like, never cartoonishly tiny), wide full rounded hips, full round lifted glutes, full soft shapely
 thighs, soft feminine arms, and VERY LONG legs (legs clearly longer than her torso, hip line at about half her height). Her head is SMALL and in natural
 proportion to her tall body: about 7.5 head-lengths tall, never big-headed or doll-like. "
CURVE = "Her hourglass curves are glamorous but believable: the waist-to-hip contrast comes from her wide full hips and full, high, round lifted glutes,
 not from an unnaturally small waist; the fitted outfit hugs her curves smoothly. "
```
**Không dùng chữ "tiny / very tiny / extremely tiny / cinched / wasp" cho eo ở bất kỳ series nào** (câu BUST cũ có "very tiny cinched waist" đã bỏ). Vòng 1: "large full rounded bust" như BODY; Mina Style riêng vòng 1 TỰ NHIÊN — xem `series/style.md`.
**Soi mỗi ảnh/clip:** eo cân với khung sườn (không thắt như corset), đầu ~1/7,5 chiều cao, chân dài hơn thân, hông + vòng 3 + đùi đầy.
**Lộ cơ KHÔNG còn là lỗi** (chủ dự án bỏ quy tắc 2026-12-25, Gym EP09: "bỏ quy tắc lộ cơ đi"): đùi/bắp chân/tay săn có đường cơ như người tập thật là được, không cần ghi "NOT muscular / no visible muscle definition" vào ảnh, khung đầu hay prompt Muse, và không gen lại clip chỉ vì lộ cơ. Vẫn giữ dáng đồng hồ cát và mặt Mina; reel người khoe cơ/gồng thì cân nhắc riêng (Gym EP08 bỏ vì đổi mặt + không hợp series).
Ảnh mẫu: chính diện dáng chữ S, cười nửa miệng; 3/4 sau ngoái lại qua vai. Khung đầu: "Use the THIRD reference ONLY for the pose …
not for the face, body, clothes, room or any text"; **khung đầu phải thấy rõ mặt** (ngoái / 3/4 / nghiêng), không chụp sau lưng.

### Prompt Muse
`anh_tham_chieu` = **`mina-mat-chuan.png;<ảnh mẫu trước>;<ảnh mẫu sau>`**, ảnh cận mặt đứng đầu; clip `@cuoi:N` dùng lại đúng bộ này.
```
CHARACTER: The young East Asian woman from the start frame and reference photos, clearly the same person: her features resemble the close-up
 face reference photo whenever her face is visible (dark brown almond eyes, natural brows, similar nose and lips; never becoming the woman of the reference video), small stud earrings, light makeup; <tóc>. A dramatic, glamorous
 A tall (about 170 cm), full, voluptuous hourglass figure exactly as in the start frame: a large full round bust, a slim but realistic natural
 waist (never pinched or unrealistically tiny), wide full hips, full round lifted glutes, full shapely thighs, very long legs and a small head in natural
 proportion to her body (about 7.5 head-lengths tall). <Đồ>, thick, matte, fully opaque fabric (not see-through, not shiny).
EXPRESSION: <theo cảnh>, alive and relaxed: she blinks naturally, her gaze shifts, her lips and cheeks move with a natural changing smile; never a frozen mask-like face.
HEAD AND TURNS (chủ dự án chê 2026-12-28: động tác quay lưng mà Mina cứ ngoái đầu lại nhìn máy, rất khó hiểu): luôn thêm câu "Her head always turns together with her body; when she turns sideways or away, the camera sees her profile/back/ponytail exactly like the reference video; she never twists her head back over her shoulder to look at the camera." Khóa mặt viết "whenever it is visible", KHÔNG viết "in every frame" (ép Muse giữ mặt hướng máy).
NEGATIVE: no change into another person, no stiff frozen face, no change of hairstyle or outfit, no body proportion change, no unrealistically tiny or pinched waist, no big head, legs never get shorter, hips and glutes never become smaller or flatter, no see-through fabric, …
```
**Phụ kiện thống nhất cả video** ("đeo kính thì phải đeo kính tất"): có thì cho vào ảnh mẫu + khung đầu + "ALWAYS wearing … in every single frame";
không thì NEGATIVE "NO GLASSES OR SUNGLASSES EVER". Mũ, túi, bình nước cũng vậy.

### Vì sao (bài học)
- Mina quay chính diện → **mặt tròn ra, giống người trong reel** (Style EP02 tốn 4 lượt). Chữa: ảnh cận mặt đứng đầu + mẫu nét vẽ xóa mặt. (Câu "never rounder" + ép cười mím môi đã bỏ 2026-12-29 vì đơ mặt.)
- **Góc máy thấp nhìn ngước lên làm méo mặt.** Cảnh đứng: máy ngang tầm mắt cách 2–3 m. Cảnh sàn: máy ngang thảm nhưng nhìn ngang.
- Video mẫu luôn là **bản nét vẽ** (§3), không gửi reel màu: Muse chép mặt/tóc/đồ/zoom người mẫu (Tai Chi EP04).

### Giới hạn cứng
Đồ luôn kín, vải dày không trong suốt ("thick, matte, fully opaque, not see-through, not shiny"); không lộ đầu ngực/vùng kín,
không "không mặc đồ lót"; khung toàn thân hoặc nửa người, **không cận soi vòng 1/vòng 3/bộ phận cơ thể** (bài tập mông, tư thế mở hông
dễ kéo về hướng này). Quyến rũ = dáng, đường cong, thần thái — không phải hở hay cận cảnh. Đã từ chối một lần, giữ nguyên.

## 3. Video mẫu gửi Muse
- **Che chữ/logo/ô video phụ/ảnh dán** của reel trước khi làm nét vẽ — Muse chép cả từ bản nét vẽ (Gym EP03 logo "CITY…").
  Làm mờ ở bản màu rồi mới nét vẽ, để vật đi qua vùng đó (tạ, tay) vẫn còn nét:
  `-filter_complex "[0:v]split[a][b];[b]crop=W:H:X:Y,boxblur=14:3[t];[a][t]overlay=X:Y:enable='lt(t+<từ>,<hết chữ>)',…"`;
  hoặc tô trắng trong bản nét vẽ `drawbox=…:color=white:t=fill`. Kiểm 1 khung.
- **Nét mịn** (mặc định; tư thế sàn, động tác tay chân nhiều):
  `scale=540:-2,format=gray,gblur=sigma=2,edgedetect=low=0.03:high=0.10,dilation,dilation,negate,scale=720:-2,format=yuv420p`
- **Nét thô** (Style — đi/tạo dáng, cần Muse bớt chép mặt):
  `scale=360:-2,format=gray,gblur=sigma=3.5,edgedetect=low=0.06:high=0.16,dilation,dilation,dilation,negate,scale=720:-2,format=yuv420p`
- `-an -r 24 -crf 30`, ≤ ~3 MB, tên `anh/mau-dK-<từ>-<đến>-net.mp4` (thô: `-tho.mp4`).
- RULES: "The attached reference video is only a black-and-white line drawing of a DIFFERENT woman: copy ONLY her movement and timing,
  never her face, hair, clothes, the room, any animal or any text" (+ "camera moves, cuts or transition effects" nếu không muốn chép nhát cắt).

## 4. Chia clip + prompt
- Clip Muse 10 s; chia đoạn **9–10,7 s**, cắt ở chỗ tư thế rõ (không giữa cú xoay/bật), gộp các động tác cùng dụng cụ/cùng chỗ;
  chủ dự án muốn **ít clip** ("có cần chia nhiều cảnh thế không").
- Reel **liền một cảnh** → clip 1 khung GPT, clip sau = **ảnh nối sửa mặt** từ khung cuối clip trước (xem §2 KHÓA MẶT qua chuỗi clip; `@cuoi:N` thô chỉ cho chuỗi 2 clip ngắn khi mặt clip trước còn chuẩn). Reel **cắt cảnh giữa bài** → mỗi clip một khung GPT riêng.
- Muse hay chép nhát cắt/crossfade của reel — thường để nguyên (giống nhịp reel); lật hướng người 1 khung → cắt bỏ thành nhát cắt.
- Cấu trúc prompt (`muse-video/prompt.md`): CHARACTER · SCENE "Exactly as the start frame…" · LIGHT · CAMERA (cố định, toàn thân,
  không zoom/cận) · PROP nếu có (một vật liền, giữ màu/độ dài, "never bends, splits, duplicates or disappears") ·
  **SHOTS 3–5 động tác đánh số đúng thứ tự đoạn mẫu**, mở bằng "follow the attached reference video for timing and exact movement",
  cái cuối "still moving / still … in the final frame" · PHYSICS (chân không trượt, vải theo người, 5 ngón tay, tốc độ thật) ·
  EXPRESSION · RULES (luôn làm việc, không đứng chờ/đung đưa) · STYLE "real smartphone footage, slight grain, nothing glossy or CGI" · AUDIO (không nhạc, không lời) · NEGATIVE.
- Cột `gen-video.csv`: `stt,doan,luu_tai,khung_dau,khung_cuoi,anh_tham_chieu,video_mau,prompt,am_thanh,dung_giay,che_do,cat_tu,cat_den,chuyen_canh`.
  Ảnh/mp4 nằm trong `ep0N/anh/` (chép ảnh mẫu từ `models/anh/` vào đó).
- Đạo cụ ghế/đôn: ghi chiều cao theo cơ thể ("cushioned top level with her knee / mid-thigh").

## 5. Muse (vận hành chung; chat + profile hiện tại của từng series ghi trong file series)
- Tool `C:\Users\HoaVan\Desktop\tool AI\muse-auto\`: `python muse_auto.py run --csv <ep>/gen-video.csv [--only K]`, chạy nền,
  log ra scratchpad, grep mốc (`đã lưu`, `lỗi`, `quá thời gian`). Ảnh GPT: `python gpt_anh.py --csv <...>/gen-anh.csv` (ảnh có rồi thì bỏ qua → xóa để gen lại).
- **Mỗi profile chỉ một lượt `muse_auto`** (tool dùng lại tab đang mở) — kiểm process trước khi chạy. Chuỗi `@cuoi` tool chạy tuần tự.
- `muse-chat.json` mỗi tập (chép tập trước): `profile`, `port`, `url` chat series, `video_spec` (thiếu là ra clip sai khung), `upload_wait_ms: 30000`.
  **Tạo/sửa JSON tiếng Việt bằng Python utf-8**, không pipe `sed | python`.
- Đổi tài khoản Muse → chat cũ không mở được: `url` để trống hoặc tạo side chat mới (nút New side chat, chờ OK), giữ url cũ ở khóa khác.
  Muse báo "weekly video generation limit" / hết lượt → dừng, báo chủ dự án. Ảnh Muse thì chat riêng `--chat-key url_anh`.
- Muse trả chậm hơn thời gian chờ ("quá thời gian chờ" / tool treo dù chat đã "Delivered") → đọc chat qua CDP, dừng lượt chờ của mình, tải `--chi-tai`.
- "Delivery not confirmed" lặp lại → chat đó không nhận; chuyển chat khác đang chạy tốt. Báo chặn vùng → gõ "tạo lại".
- Lỗi chờ textarea → chụp tab qua CDP xem có bị đăng xuất. Chrome do Claude bật bị chặn mạng → nhờ chủ dự án bật, Claude chỉ nối CDP.
- `gpt_anh` 429 "giới hạn lượt" = rate-limit tạm, chờ rồi gen lại. Bị bộ lọc chặn → tool thử lại khung kín hơn (xem lại ảnh).

## 6. Kiểm mỗi clip
**Giới hạn lượt gen (chủ dự án dặn 2026-12-25: "không có nhiều lượt gen"):** clip lỗi mặt/lỗi khác → **làm lại đúng 1 lần** (`--lam-lai --sua`), rồi **chọn bản tốt hơn** trong 2 bản và đi tiếp; không gen lượt thứ 3.

**TỰ CHECK LỖI NGAY KHI MUSE TRẢ CLIP — BẮT BUỘC mọi series** (chủ dự án dặn 2026-12-25: "gen video xong tự check lại xem có lỗi không").
Không gửi bản dựng cho chủ dự án khi chưa qua đủ bảng dưới; lỗi thì tự làm lại clip (`--lam-lai --sua` / đổi động tác / bỏ video mẫu) rồi mới báo.
Soi bằng **khung PHÓNG TO** (crop vùng người, ≥ 200 px/khung), **6–12 fps quanh mọi đoạn đạo cụ đi gần người** — lưới thu nhỏ 2 fps
từng bỏ lọt lỗi (Gym EP06: tạ đòn xuyên qua đầu, báo "đạt" sai, chủ dự án phải chỉ ra).
| Lỗi | Soi gì |
|---|---|
| Đạo cụ xuyên người | tạ/cáp/khăn/điện thoại đi qua đầu, cổ, thân, tay; đường đi của vật trước/sau người (nhìn ngang dễ nhầm) |
| Đạo cụ biến hình | nhân đôi, tự hiện/mất, đổi màu/size, thanh cong; số bánh tạ, số tạ đơn |
| Mặt | **xem mục Soi MẶT chi tiết bên dưới** (`soi_mat.py` + soi mắt) |
| Thân hình | đổi số đo, mất dáng đồng hồ cát; đồ mỏng/xuyên thấu, hở ngoài ý, đổi đồ |
| Tay chân | thừa/thiếu ngón, tay chân thừa, khớp gập ngược, chân trượt/dịch chuyển |
| Nhát cắt | `scene>0.15`; nhát cắt lạ, flash, đổi góc máy giữa động tác |
| Động tác | đúng thứ tự plan, đủ rep, không đứng chờ thừa |
### Soi MẶT chi tiết (chủ dự án: "mặt dễ bị lỗi nhất", 2026-12-25) — chạy cho MỌI clip + bản dựng
**Công cụ tự động** (`muse-auto/soi_mat.py`, OpenCV YuNet tìm mặt + SFace so mặt, mô hình ở `muse-auto/models/`):
`python soi_mat.py video/d1.mp4 video/d2.mp4 … --ref anh/mina-mat-chuan.png --fps 6 --out <scratchpad>/luoi-mat.png`
→ in mỗi clip: số khung mặt chính diện, điểm TB / thấp nhất, kết luận; lưới ảnh mặt phóng to mọi khung (ô đầu = mặt chuẩn).
| Điểm (chỉ mặt chính diện) | Nghĩa | Làm gì |
|---|---|---|
| ≥ 0,55 (thường 0,6–0,8) | đúng mặt chuẩn | đạt |
| 0,40–0,55 (viền VÀNG) | mặt hơi lệch (kiểu mặt Mina cũ trước khi có mặt chuẩn: 0,3–0,45) | trung vị cả clip < 0,55 → **làm lại clip**; vài khung lẻ → xem lưới |
| < 0,40 ≥ 2 khung liền (viền ĐỎ) | đổi mặt / thành người khác (người reel: 0,1–0,25) | cắt bỏ đoạn đó nếu ở đầu/cuối clip; giữa clip → làm lại |
| "ngh" (viền XÁM) | nghiêng > ~30°, nghiêng đầu > 18°, mặt quá nhỏ | **không chấm được** → soi bằng mắt trên lưới |
Điểm KHÔNG tin khi: nhắm mắt, cúi/ngửa mạnh, nháy mắt, tay che mặt, cười há to (Yoga EP05 nhắm mắt bị chấm ~0,05 oan) → nhìn lưới mà phán.
Clip quay lưng gần hết (Gym EP08) → "không có khung chính diện" → soi bằng mắt mọi lúc ngoái lại.
**Soi bằng mắt trên lưới** (so từng ô với ô mặt chuẩn): nét tổng thể có ra Mina không, mặt có sống không (chớp mắt, đổi biểu cảm); mắt hạnh nâu đậm 2 mí, lông mày tự nhiên,
sống mũi + đầu mũi, môi mềm (không dày lên), khuyên tai nhỏ, đường chân tóc + ngôi, tuổi (không già/trẻ hơn), trang điểm nhẹ.
**Chỗ mặt hay lỗi — soi kỹ nhất:**
1. 0,3–1,5 s đầu clip (từ ảnh GPT sang video, mặt "trôi" rồi mới về) → cắt đầu.
2. Lúc quay từ sau lưng/nghiêng ra chính diện (ngoái lại cười) → hay thành mặt khác hẳn.
3. Cười to → má đầy hơn là bình thường, chỉ sửa khi ra người khác.
4. Video mẫu có mặt người reel to, gần máy, hoặc người mẫu khác hẳn dáng Mina → Muse chép mặt + thân (Gym EP08 cơ bắp bỏ) → dùng nét thô / bỏ mẫu / không nhận reel.
5. Clip nối `@cuoi` thứ 2, 3 trở đi: lỗi mặt cộng dồn → luôn kèm `mina-mat-chuan.png` đứng đầu, soi riêng từng clip.
6. 2–3 s cuối clip, ánh sáng tối, người ở xa → mặt "chung chung".
**Phòng trước:** `mina-mat-chuan.png` đứng đầu mọi lần gen GPT + Muse; khung đầu thấy rõ mặt; prompt "her features resemble the close-up face reference
photo … never becoming the woman of the reference video".
**Sửa:** làm lại với `--sua "she must be recognisable as the woman in the close-up face reference: similar almond eyes, nose and lips, natural lively expression"`.
Báo cáo cho chủ dự án ghi điểm mặt từng clip (vd "d1 0,71 · d2 0,66 · d3 không có mặt chính diện, soi mắt ổn").

Sau khi dựng: chạy `soi_mat.py` lần nữa trên bản dựng + xem lại cả bản dựng (lưới 0,5–1 fps + soi lại các mốc nối) — chữ không đè mặt, nối không giật. Báo cáo ghi ngắn đã soi gì, lỗi gì đã tự sửa.

Lưới 2 khung/giây so với đoạn mẫu + dò nhát cắt `scene>0.15` + crop vùng đầu 5 khung (`crop=300:300:210:120`) so với `mina-mat-chuan.png`
(mắt, mũi, môi) + soi phụ kiện/đạo cụ từng đoạn + chỗ chuyển động tác soi 24 fps.
- **Soi đầu clip, cắt đoạn đổi mặt — BẮT BUỘC mọi clip, mọi series** (chủ dự án dặn 2026-12-25: từ ảnh vào video Muse
  hay đổi mặt ở 0,3–1,5 s đầu). Crop mặt 0–2 s ở 12 fps (`-t 2 -vf "fps=12,crop=…,tile=6x4"`), so với khung 0 và `mina-mat-chuan.png`:
  mặt méo/tròn/nhòe rồi mới "về" → ghi `cat_tu` = khung đầu mặt đã ổn định.
  · Clip đầu tập (khung GPT): cắt thẳng, không ảnh hưởng gì.
  · Clip nối `@cuoi`: cắt đầu clip này **và** làm mờ chuyển `xfade 0,3 s` với clip trước (không nối cứng, sẽ nhảy tư thế);
    cắt ≤ ~0,6 s. Đổi mặt lâu hơn → `--lam-lai` chứ không cắt sâu (luật liền cảnh, [mục dựng](#7-dựng)).
  Ghi trong báo cáo clip nào đã cắt đầu bao nhiêu.
- Đổi hẳn thành người khác → `--lam-lai --sua "she must be recognisable as the woman in the close-up face reference…"`.
- Lỗi giữa chừng → giữ đoạn đầu sạch, gen clip mới `@cuoi` từ giây đó (Style EP02: d1 0–4,0 + d3).
- **Soi ĐẦU clip xem có đoạn đứng im không — BẮT BUỘC mọi clip, mọi series** (chủ dự án chê 2026-12-29, Dance EP04:
  "đoạn đầu bị đứng xem cắt đi"; hay bị ở clip bắt đầu từ ảnh GPT): Muse thường giữ nguyên tư thế của ảnh khung đầu
  ~0,5–1,2 s rồi mới vào động tác. Soi 8–12 fps 3 s đầu; khung gần như y hệt nhau → `cat_tu` = lúc bắt đầu động thật.
  Bài theo nhạc (nhảy, gym, nhảy dây): **cắt nhạc cùng một mốc** (`-ss`) để nhịp không lệch.
- Muse hay đứng yên 2–3 s cuối clip cuối → cắt, giữ ~1,5 s thế kết; cắt ~0,25 s đầu nếu có nhát cắt. Không độn hành động thừa.
- Clip đạt thì `cat_den=9.9` (clip `@cuoi` bắt đầu `0.04`).

## 7. Dựng
**Cách chính (Gym, Style, Yoga): ffmpeg một lệnh** —
`[0:v]trim=0:9.9,setpts=PTS-STARTPTS[a];[1:v]trim=0.04:9.9,…[b];…concat` → `setpts=PTS/<dài hình/dài nhạc>` nếu cần (≤ ~×1,1; Tai Chi chịu tới ×1,2–1,38)
→ `fps=24,scale=1080:1920:flags=lanczos` (tài khoản trả 720p) → drawtext → nhạc
`apad,atrim=0:<dài>,afade=t=out:st=<dài-1.2>:d=1.2,loudnorm=I=-16:TP=-1.5:LRA=11`, `-t <dài>`.
**Cách cũ (Tai Chi, Dance): `ghep.py`** — xem file series.
Chữ: `C\:/Windows/Fonts/seguibl.ttf`, trắng viền đen 55 %, căn giữa; 2–2,4 s đầu là hook, rồi tên từng động tác/món đồ, kết một dòng.
Kiểm khung có chữ: không tràn mép, không đè đầu/mũ. Nhạc reel người khác → nhắc rủi ro Content ID.

## 8. Chốt và dọn
- **Kiểm reel gốc trước tiên:** `ls content/video-mau/fb/NN_*` phải trống. Còn sót → so trùng (`cmp`) với `goc/` rồi xóa luôn, không hỏi lại; bỏ dòng `NN` ở `links.txt`, ghi `DA-DUNG.md` (chủ dự án nhắc 2026-12-29 vì EP05 Affiliate, EP03 Running bị `cp` thay vì `mv`).
`video/ep0N-thu.mp4` → thư mục đăng của series (`<series>-ep0N-<tên>.mp4`), xóa `video/` + `anh/` của tập và ảnh scratchpad.
Giữ: CSV, `muse-chat.json`, `scripts/`, `models/`, `goc/`, `nhac/`, `STATUS.md`. Cập nhật STATUS + bảng tập trong file series.
- **Thư mục đăng theo ngày** (chủ dự án 2026-12-29, mọi series): chép thêm BẢN SAO bản chốt sang `content/dang_<ngày><tháng>/<series>/` (ngày chốt, vd `dang_2912/gym/`; tên series ngắn: action, affiliate, gym, mua, nhay-day, running, style, taichi, yoga, mix) và thêm khối vào `CAPTION.txt` của thư mục series đó: caption gốc reel (lấy `og:title` qua `html_tab_an()` trong `scripts/tai_video_fb.py`, tab ẩn Chrome 9340) + 1 caption tiếng Việt + 1 tiếng Anh (câu mở theo chữ hook trong video, 1 câu hỏi tương tác, 5 hashtag). Đăng xong: bản chính chuyển sang `mina-da-dang/<series>/`; thư mục ngày đăng hết thì xóa (hỏi trước).

## Lỗi vặt
`ffmpeg -frames:v 1` đặt sau `-i`; `print()` tiếng Việt chạy `python -X utf8`; drawtext đường dẫn font trong Git Bash dễ hỏng escape → dùng `font=Arial`
cho ảnh kiểm; Bash `cmd &` chết theo shell → dùng `run_in_background`. **`xfade` trả về yuv444p** → luôn thêm `format=yuv420p` sau xfade hoặc `-pix_fmt yuv420p` (Style EP18: Windows báo "unsupported encoding settings").
