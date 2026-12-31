# Mina Yoga — ghi chú riêng (`content/mina-yoga/`)

**Dáng chung (2026-12-30):** dùng BODY + CURVE + câu CHARACTER/NEGATIVE ở SKILL.md §2 — đồng hồ cát đầy đặn, cao 170 cm, chân dài, đầu nhỏ ~7,5 đầu, EO THẬT (không "tiny/cinched waist"), ảnh dáng `mina-dang-dai-*`. Luật riêng bên dưới (chân dài, vòng 1…) cộng thêm, không được ép eo bé.

Mina tập lại tư thế/bài yoga từ reel mẫu, mặc định KHÔNG chữ (xem luật dưới). Phần chung: [../SKILL.md](../SKILL.md);
gần nhất là [gym.md](gym.md) (bối cảnh nhà thật, chữ, thư viện nhạc). Trạng thái: `content/mina-yoga/STATUS.md`.

## LUẬT CẢ SERIES: KHÔNG CHỮ TRÊN VIDEO (chủ dự án 2026-12-31, áp từ EP19; EP01–18 giữ nguyên chữ)
Bỏ hết chữ chèn (tiêu đề hook, nhãn 01/02/03, SAVE TO TRY, ô GOAL). Chỉ thêm chữ khi reel mẫu có chữ và chủ dự án hỏi/yêu cầu. Plan vẫn ghi nhịp giây nhưng không có cột chữ; caption đăng vẫn viết như cũ.

## LUẬT CẢ SERIES: VÒNG 3 NỔI BẬT (chủ dự án 2026-12-30)
Mọi tập Yoga: hông rộng + mông đầy, tròn, cao phải là **điểm nhấn số 1** của dáng, ở ảnh mẫu, khung đầu lẫn mọi clip Muse.
- Ảnh/khung: câu "her hips are VERY wide and her glutes strikingly full, high, round and prominent, the most eye-catching feature/part of the image; the fabric clings smoothly over her hips and glutes".
- Tư thế che mông (chó úp, quỳ ngồi lên gót…): đặt máy lệch ~20° ra sau lưng để thấy rõ độ tròn, mặt vẫn thấy nghiêng; vải ôm sát hông/mông, chỉ rủ từ gối xuống.
- Muse hay làm gầy hông/mông so với khung đầu (EP08 bị chê "v3 quá bé") → prompt Muse luôn có "very wide hips and strikingly full, high, round glutes that stand out clearly in profile in every pose" + NEGATIVE "hips and glutes never become smaller or flatter". Soi vòng 3 từng clip so với khung đầu trước khi gửi; nhỏ đi rõ → lượt gen lại duy nhất với `--sua` BODY FIX.
- Đồ mặc định từ EP11: bộ B croptop đen + quần lụa trắng ống suông (`content/mina-chung/do-mau/`).

## LUẬT CẢ SERIES: MINA CAO, CHÂN DÀI (chủ dự án 2026-12-30)
Chủ dự án thấy các tập gần đây Mina "hơi bị thấp". Từ EP14 d2 áp luật chân dài của Running (`series/running.md` mục chân dài):
- Ảnh GPT: bỏ "about 166 cm", thêm câu LONG legs / high waistline / ~170 cm của running.md; máy ngang hông, cách xa, thấy trọn chân.
- Muse CHARACTER: "long, slender-toned shapely legs with a high waistline, a tall model-like proportion (about 170 cm), leg length exactly as in the start frame and never shorter"; NEGATIVE thêm "no short legs, shortened legs or stocky proportions".

## Cách series chạy (mở 2026-12-24)
Chủ dự án gửi reel yoga (thường `content/video-mau/fb/NN_<id>.mp4`) → chép vào `goc/yoga-goc-0N.mp4`,
tách nhạc vào `nhac/nhac-goc-0N.m4a` **và** vào thư viện chung `content/mina-gym/nhac/thu-vien/fb-NN.m4a` (+1 dòng bảng).
1. Lưới 2 khung/giây + dò nhát cắt → viết plan (bảng giây/tư thế/clip, đồ, bối cảnh, nhạc; không chữ) → **chờ duyệt**.
2. Gen ảnh mẫu đồ (chính diện + 3/4 sau, `models/gen-anh.csv`) + khung đầu d1 (`ep0N-<tên>/gen-anh.csv`) → gửi duyệt.
3. Muse: d1 có mẫu nét vẽ; clip sau `@cuoi:N`, không gửi mẫu (tả bằng lời) nếu là cảnh liền.
4. Dựng ffmpeg một lệnh → `video/ep0N-thu.mp4` → chủ dự án "chốt" → `dang-mina-yoga/mina-yoga-ep0N-<tên>.mp4`, dọn `video/` + `anh/`.

## Đặc thù yoga
- **Tư thế sàn (nằm, plank, chống tay) dễ hỏng trên Muse**: tay/chân nhập vào nhau, thừa chi, cổ tay gập ngược,
  người trượt trên thảm. PHYSICS luôn ghi: "supporting hand flat under the shoulder, fingers spread, wrist straight;
  bottom foot edge stays planted on the mat; exactly two arms and two legs, limbs never merge or cross through each other;
  slow controlled transitions ~1–2 s". Kiểm từng khung chỗ chuyển tư thế (soi 24 fps).
- Máy **thấp, đặt trên sàn ngang hông, toàn thân, cố định** (như reel) — người nằm ngang khung dọc nên nằm nửa dưới,
  nửa trên là tường/phòng (chỗ đặt chữ/ô tư thế mục tiêu).
- Đồ kiểu reel (bra thể thao + legging cạp cao), "thick, matte, fully opaque, not see-through, not shiny"; kín, không cận
  soi vòng 1/vòng 3 — tư thế nằm nghiêng/mở hông dễ kéo về hướng này, khung luôn toàn thân.
- **Tư thế lộn ngược (chống cẳng tay/tay, trồng chuối)** (EP04): bụng hở + vòng 1/vòng 3 lớn → Muse làm **bụng phồng/méo, áo bra lộn ngược trông như đồ lót** ở đoạn chân chụm thẳng đứng; sửa prompt không ăn. Cách: áo che kín bụng (ba lỗ bó sơ vin) ngay từ ảnh mẫu, hoặc cắt bỏ đoạn chụm chân thẳng (chủ dự án chốt bản cắt). Khung GPT hay quay sang chính diện → ghi "seen from her SIDE… (NOT from the front)".
- Reel hay có **ảnh "tư thế mục tiêu"** dán trên (tượng thần, tranh) → **không chép ảnh đó** (tranh người khác, hình tôn giáo);
  thay bằng ô ảnh tĩnh của chính Mina ở tư thế cuối (lấy khung từ clip của mình).
- **Làm mẫu nét vẽ cho Muse** (EP01): soi khung đầu (reel hay có 1–3 khung ảnh bìa = tư thế cuối → `-ss` bỏ qua),
  tìm viền đen letterbox và ô ảnh dán; tô trắng (`drawbox ... color=white:t=fill`) mọi thứ ngoài dải người tập + thảm
  (cả vân sàn dưới thảm). Dùng nét **mịn** (`gblur=2, edgedetect 0.03/0.10, dilation×2`), không dùng nét thô — tư thế sàn
  bị dính tay chân. Khung đầu GPT đặt người đúng dải dọc như mẫu. Đoạn mẫu đúng 10,0 s, kiểm `scene>0.15` không có nhát cắt.
- Reel yoga thường ngắn (~10 s) → theo luật `mina-gym`: kéo lên ~20 s bằng 2 clip 10 s; clip 2 = "trả thưởng" (đạt tư thế mục tiêu
  đầy đủ / giữ thở), không lặp động tác. Nhạc gốc quá ngắn → bài chậm trong thư viện (`mina-gym/nhac/THU-VIEN-NHAC.md`, BPM ~65–90).

## Nhân vật
Theo SKILL.md §2 (dáng `mina-dang-v1-ref.png`; bản cũ `mina-dang-ref.png` / `mina-dang-sau-ref.png` chép từ Mina Gym).
Ảnh mẫu đồ từng tập: `models/anh/mina-yoga-<màu>-truoc/sau.png`.

> **2026-12-29 — KHÓA MẶT qua chuỗi clip:** chỗ nào ghi `@cuoi` trong file này, từ nay clip thứ 2 trở đi dùng **ảnh nối sửa mặt** (GPT dựng lại khung cuối clip trước, chỉ sửa mặt về `mina-mat-chuan.png`) + khối FACE LOCK — xem SKILL.md §2 "KHÓA MẶT qua chuỗi clip".
