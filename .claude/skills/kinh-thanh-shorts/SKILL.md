---
name: kinh-thanh-shorts
description: Làm kênh Shorts truyện Kinh Thánh AI (tiếng Anh, người thật điện ảnh, 9:16 ~50 s, ảnh GPT + Muse + giọng Brian + ffmpeg; +1 video dài/tuần). Dùng khi chủ dự án nói tới kênh Kinh Thánh, Bible shorts, truyện Jesus/Kinh Thánh, làm tiếp/sửa/dựng/đóng gói đăng một tập trong content/kinh-thanh-shorts/, hoặc hỏi title, thumbnail, mô tả, nhạc, giọng của kênh này.
---

# Kinh Thánh Shorts (Bible stories AI)

Trả lời chủ dự án bằng tiếng Việt. Quy tắc chung Muse (prompt chia mục, 24 fps, chuyển cảnh, lỗi Muse): skill **`muse-video`**.
Kế hoạch kênh, số liệu ngách, lịch: `content/kinh-thanh-shorts/PLAN.md`. Mỗi tập mới vẫn qua **duyệt nội dung** (`CLAUDE.md`).
(Khác series "Khoảnh Khắc Jesus" — reel lộ tranh vẽ trong `content/jesus-reveal/`.)

## Vì sao làm thế này (phân tích ban đầu 2026-11-30, `scripts/yt_ngach.py`)
- Ngách Kinh Thánh là ngách duy nhất trong 10 ngách thử mà kênh Shorts mới (< 150 ngày) lọt top.
- Video đột phá của kênh mẫu Aletheia (người thật AI, x50–186 trung vị): **một người ở lúc tận cùng → Chúa đáp lại
  không ngờ**; 4/5 là chuyện **phụ nữ** bị bỏ rơi/chờ đợi/mất mát. Phép lạ hoành tráng chỉ trung bình.
- YPP: AI được kiếm tiền nhưng cấm "inauthentic/templated" → **xoay cấu trúc mỗi tập** (kể thẳng / mở giữa cảnh rồi
  hồi tưởng / ngôi thứ nhất / đi ngược từ kết) + **một "ý riêng" mỗi tập** (chi tiết ít người để ý, có câu Kinh Thánh).
- Shorts RPM ~0,03–0,3 USD/1000 → Shorts kéo người xem; tiền chính ở **video dài 1/tuần**.

## Khung 1 tập (~50 s, 7 clip Muse)
0–5 hook (xung đột/đau ngay khung đầu, không giới thiệu) → nguyên nhân → leo thang → lời đáp không ngờ → **ý riêng**
→ cú chốt cảm xúc + câu Kinh Thánh. Phần thưởng chính để dành tới ~giây 40–46, tiêu đề **không lộ** nó.
Đúng bản văn: ghi sách + câu, không thêm lời của Jesus/nhân vật ngoài Kinh Thánh.

## Sản xuất (mẫu: `ep01-*/`, `ep02-hannah/`)
1. `scripts/tao_gen.py` → `gen-anh.csv` + `gen-video.csv`. Mỗi nhân vật có mặt ≥ 2 cảnh có ảnh mẫu `m-*.png` (chính diện,
   nền xám) và khối CHARACTER. Nhân vật chính mỗi tập **trông khác tập trước** (tuổi, màu khăn).
2. `gpt_anh.py` (muse-auto) → tự xem lưới ảnh → `muse_auto.py run` trên **Opera profile-2 / 9339** (từ 2026-12-07; profile-3 bị Muse chặn khu vực), chat riêng
   (`content/kinh-thanh-shorts/muse-chat.json`). Chạy ngầm, log ra scratchpad, grep mốc.
3. Giọng **Brian** `nPczCjzI2devNBz1zQrb`, `eleven_multilingual_v2` qua `scripts/vibi_tts.py`, **1 file/cảnh**
   `audio/vo-cN.mp3`. Câu thoại trong Kinh Thánh để trong ngoặc kép, đọc bằng giọng kể (không dùng tiếng Muse).
4. Tự xem clip (lưới 1 khung/giây, chỗ nghi ngờ 4 khung/giây), chọn đoạn sạch; clip trượt QA thường vẫn ghép được từ
   2 lượt (`lan1` + bản cuối). Sửa `SCENES` trong `scripts/dung.py` (chép từ tập trước) → `epXX-FINAL.mp4`.
5. **Nhạc: chỉ 2 bài của kênh** `nhac/goc/` (Window Prayer, Locket Rainfall). Đoạn cắt sẵn 52 s + tập đã dùng ở
   `nhac/bang-nhac.txt` — đổi đoạn mỗi tập, ghi lại. Nhạc nhỏ dưới giọng (`volume=0.12`), loudnorm −14.
   Jazz và piano mượn đã bị loại.

## Dựng: chi tiết đã chốt
- Chữ đầu khung: Georgia Bold **50**, băng trắng chữ đen, **y = 130** (sát mép trên — to/thấp hơn là che người).
- Phụ đề: Arial Bold 78, viền đen 7, y = 1300, 1–3 từ/cụm theo mốc từ của whisper trên chính file giọng; từ khóa vàng.
- Kết: dòng câu Kinh Thánh (Georgia 46) 2,6 s cuối; giữ khung cuối tối đa ~1,5 s (`tpad`) nếu cần chỗ.
- Chuyển cảnh: hồi tưởng/nhảy thời gian `mo_dai` 0,5 s, còn lại `mo` 0,25 s. 24 fps, 1080×1920.

## Lỗi đã gặp
- Muse cho nhân vật **cầm tua áo đưa lên miệng / túm hẳn** thay vì chạm nhẹ (EP01 c4, c1): ghép 1 s chạm của lượt 1
  với phần phản ứng của lượt 2.
- **Jesus cúi sát mặt người phụ nữ** (mũi gần chạm, EP01 c7) — trông như cảnh tình cảm: cắt bỏ. Cảnh chạm mặt/nâng cằm
  chỉ giữ 3–4 s đầu; prompt nên ghi "he keeps a respectful distance, faces never close".
- Bàn tay người lạ cầm vật lạ (bàn chải) lọt vào cảnh đám đông macro (EP01 c1 lượt 1, giây 1–2): cắt.
- QA GPT chấm trượt vì một nhịp nhỏ chưa rõ (EP02 c2 đẩy đĩa) — tự xem trước khi gen lại.
- **Cảnh vui sướng bị Muse kéo về mặt khóc** (EP03 c1): ảnh mẫu nhân vật đang buồn + khung đầu mặt khóc → cả 2 lượt
  khóc thảm. Sửa: khung đầu mới mặt **cười rạng rỡ, đang chạy** + SHOTS toàn hành động vui ("laughing out loud",
  "never sobbing"). Vẫn trôi về khóc sau 3–7 s → chỉ lấy đoạn đầu. Ảnh mẫu nhân vật cho tập có cảnh vui: mặt trung tính.
- Muse đổi áo nhân vật ở giây đầu (EP03 c5: Jesus áo nâu → trắng ở 0,75 s) khi ảnh mẫu mặc áo khác khung đầu → cắt từ 1 s.
- Muse lia máy theo người rời cảnh rồi lộ ra nhân vật đứng một mình (EP03 c4) — không phải lỗi, dùng làm nhịp "she stayed".

## Video dài 16:9 (1/tuần) — mẫu `long01-peter/`
- **Trạng thái việc đang dở: `content/kinh-thanh-shorts/STATUS.md`** — đọc trước khi làm tiếp.
- Quy trình retention bắt buộc (CLAUDE.md): 3 tiêu đề + thumbnail, 3 hook, 180 s đầu có storyboard → duyệt → mới làm cả tập.
  Mở lạnh bằng khoảnh khắc mạnh nhất (tận cùng), 1 câu giới thiệu kênh, không chào hỏi; hứa trước hành trình nhưng không lộ
  cú lật; mỗi tập có 1 cú lật kiểu "chi tiết ẩn" (LONG01: chữ Hy Lạp *anthrakia* chỉ xuất hiện 2 lần).
- Kịch bản là **file dữ liệu** `scripts/kich_ban.py` (nhịp = lời kể + loại hình + bối cảnh + nhân vật + động tác) →
  sinh `gen-anh.csv`, `gen-video.csv`, `loi-ke.txt`. Loại `clip` / `cuoi` (@cuoi) / `anh` (ảnh + zoom chậm) / `lai:<id>`
  (dùng lại hình, vd mở lạnh chiếu lại ở chương giữa). Tỉ lệ ~55 % clip Muse, ~45 % ảnh zoom.
- **Brian đọc ~3,1 từ/giây** (nhanh hơn ước tính 2,4): 10 phút cần ~1.700 từ lời kể. Thiếu thời lượng thì thêm nhịp có
  nội dung thật (chi tiết bản văn ít người để ý, bối cảnh lịch sử), không kéo dài cảnh.
- `muse-chat.json` riêng mỗi tập dài với `video_spec` **NGANG 16:9**; ảnh GPT `ty_le` 16:9 (ra 1672×941); ảnh mẫu nhân vật
  vẫn 9:16. Clip Muse về 1248×704 hoặc 1280×720 → dựng scale về 1920×1080.
- Ảnh khung cho khoảnh khắc cảm xúc chính phải ghi biểu cảm rõ ("sorrow, NOT smiling", vết bầm, tay bị trói) — GPT hay
  cho Jesus mỉm cười (LONG01 b05).
- Gửi Muse từng đợt ngay khi ảnh đạt (`--only <stt>`), không chờ đủ 80 ảnh.
- Dựng bản dài: `scripts/dung_long.py` (đọc thẳng `kich_ban.py`): mỗi nhịp 1 đoạn = 0,15 + lời kể + 0,35 s (+ `PAUSE`),
  clip lấy từ giây `START` (mặc định 0,4; thiếu thì giữ khung cuối), ảnh zoom 1→1,07 bằng `perspective`, phụ đề 54 px
  y=930, thẻ chương Georgia trên băng trắng, cắt thẳng + mờ đen đầu chương, nhạc 2 bài kênh nối luân phiên volume 0,10.
  Thử nhanh: `--chi b01 b02 ...` → `_dung/thu.mp4`.
- **Phụ đề: chữ lấy từ kịch bản, whisper chỉ để lấy mốc thời gian** (whisper nghe "and wept" thành "in wet"). Short
  EP01–03 dùng chữ whisper — tập short sau nên đưa câu lời kể vào `dung.py` và căn như `dung_long.words()`.

## Thủ thuật tool (dùng chung)
- `gpt_anh.py`: Codex đôi khi lưu **sai tên** ảnh (vd `peter-washing-net.png`) → tool dừng cả lượt. Đổi đúng tên rồi chạy lại
  (tool bỏ qua ảnh đã có). Chạy trong vòng lặp nền vài lượt; dừng nếu log có "usage limit / try again at".
- `vibi_tts.py` theo file danh sách: dùng `while IFS=$'\t' read -r id line || [ -n "$id" ]` (thiếu `|| ...` mất dòng cuối).
- Python in tiếng Việt ra console Windows lỗi cp1252 → chạy với `PYTHONIOENCODING=utf-8`.
- Vòng lặp bash đọc số clip từ `python -c` phải `| tr -d '\r'`: Windows in kèm `\r` → `--only "2\r"` không khớp
  clip nào, muse_auto thoát **im lặng** (log chỉ có dòng "=== clip N (lần k)").
- Codex/GPT hết hạn mức thì QA clip của muse_auto báo "QA clip không trả JSON" nhưng vẫn giữ clip → tự xem lưới khung.
- Sửa khối trong script bằng `re.sub` thì truyền **lambda** làm chuỗi thay thế (không thì `\n` thành xuống dòng thật).
- Ngách / tiêu đề đột phá: `scripts/yt_ngach.py`, hướng dẫn `docs/yt-ngach.md`.

## Đóng gói đăng (chủ dự án yêu cầu 2026-12-01)
Tập chốt xong: viết `<tập>/dang.json` rồi `python tools/dang.py <tập>` → `dang_kinh-thanh-shorts/<tập>/`:
`video.mp4` (chuyển từ FINAL), **2 thumbnail** `thumb-A.jpg` / `thumb-B.jpg`, `title-des.txt`. Sau đó dọn `_dung/`,
`video/qa/`, `*.qa.json`, clip không dùng.
- **Tiêu đề** (công thức video đột phá): 2 vế "nỗi đau/tình huống lạ… bước ngoặt" + `| Tên nhân vật's Story` hoặc
  `| Sách chương`. ≤ 100 ký tự. Không lộ cú chốt cuối.
- **Thumb A** `style: box`: khung đẹp nhất (thường ảnh khung hook `anh/k1-*.png`), chữ đen trên băng trắng ở y 0.12
  (kiểu Aletheia). **Thumb B** `style: bold`: cận mặt cảm xúc, chữ Impact trắng, 1 từ khóa vàng, y 0.70. Hai thumb
  hai góc tò mò khác nhau để thử A/B.
- **Mô tả**: câu hook → 2–3 câu tóm chuyện (không lộ hết) → 📖 sách + câu, trích **KJV** → "ý riêng" của tập →
  💬 câu hỏi kéo bình luận → dòng "Scenes are AI-generated dramatizations based on the biblical text." → hashtag
  `#shorts #bible #biblestories #jesus #faith #christian`.
- Khi đăng: bật nhãn **nội dung bị thay đổi/tổng hợp** (người thật do AI tạo).
