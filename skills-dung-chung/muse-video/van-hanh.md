# Vận hành tool: gpt_anh, muse_auto, profile, QA

Tool nằm ở `C:\Users\HoaVan\Desktop\tool AI\muse-auto\` (README trong đó). Chạy lệnh với `cd "$TOOL"`, không dùng `python -I`.

## Ảnh: `gpt_anh.py`
```
python gpt_anh.py --csv <thư mục>/gen-anh.csv [--only 3 5] [--force] [--dry]
```
- Cột CSV: `stt, ten_file, ty_le, gui_kem, prompt`. Ảnh lưu vào `anh/` cạnh CSV, ảnh gửi kèm cũng lấy từ `anh/`.
- Ảnh đã có thì tool bỏ qua. Muốn gen lại: **xóa file** rồi chạy (Codex có thể trả lại y ảnh cũ). Ảnh đã gửi Muse thì **đặt tên mới**.
- Chạy nền, mỗi ảnh mất 1–2 phút. Bị bộ lọc chặn thì tool tự thử lại một lần với khung kín đáo hơn. Lần thử lại này có thể đổi góc máy hoặc kiểu tóc, nên phải xem lại ảnh.
- **Hạn mức ChatGPT:** "You've hit your usage limit… try again at HH:MM" nghĩa là dừng, báo chủ dự án. Mỗi lần hạn mức được làm mới chỉ chạy được khoảng 30–40 ảnh.
- Gen xong thì ghép lưới để so cặp khung đầu và cuối: `.claude/skills/muse-video/mau/luoi_khung.py <anh/> out.png --loc <tiền tố>`.

## Ảnh khi GPT hết lượt: `muse_anh.py` (dùng thật lần đầu ở Nửa Đời Thấu Hiểu EP07, 2026-11-27)
```
python -X utf8 muse_anh.py --csv <thư mục>/gen-anh.csv [--only 4 5] [--force]
```
- Cùng CSV với `gpt_anh`, cùng chat/profile với `muse_auto` (muse-chat.json). Mở đầu prompt bằng "Generate ONE still
  IMAGE (not a video). The woman must be EXACTLY the woman in the FIRST reference photo…" — giữ mặt mẫu tốt (5/5 ảnh).
- **Chat ảnh tách riêng chat video** (chủ dự án 2026-12-08: "1 cái video 1 cái ảnh đừng làm chung"): chạy `muse_anh.py --chat-key url_anh`; chưa có `url_anh` trong muse-chat.json thì tool tự tạo side chat ảnh và ghi lại. Series hoạt hình thêm `--kieu "tranh hoạt hình vector 2D ..."` (mặc định tin gửi ghi "ảnh chụp thật").
- **Ảnh trong chat Muse chỉ là bản xem trước** (ngang 498×280, dọc 498×882). Bản gốc (vd **2048×1152**) nằm trong khung xem ảnh (lightbox): từ 2026-12-08 `muse_anh.py` tự bấm mở, tải ảnh lớn nhất rồi đóng. Ảnh Muse đúng nét 2D, nét hơn GPT.
- Lỗi đã sửa 2026-12-08 trong `muse_anh.py`: (1) fetch `data:` trong trang Muse bị CSP chặn → ảnh gốc đọc thẳng ở Python; (2) lightbox đóng vẫn nằm cuối trang và giữ ảnh trước → ảnh sau bị lưu trùng ảnh trước; nay bỏ qua ảnh trong `[data-hatch-media-lightbox]`. Vẫn nên xem lưới ảnh: ảnh lưu < 50 KB thường là ảnh xem trước/lấy nhầm.
- Muse trả ảnh nhỏ **498×882** → phóng `ffmpeg -i x.png -vf scale=1080:1920:flags=lanczos` trước khi gen video.
- Muse hay trả ảnh **không nhắc lại mã `#img`**: tool đã sửa để lấy ảnh lớn (≥ 480 px) đầu tiên sau tin vừa gửi, nhưng
  vẫn có lần lỡ, chờ hết 30 phút → xem chat (Playwright nối cổng profile), tải tay blob ảnh lớn cuối cùng.
- **QA clip GPT đã TẮT mặc định từ 2026-12-08** (chủ dự án, cho đỡ tốn hạn mức Codex): `"clip_qa": ""` ở config.json
  và mọi `muse-chat.json`. Claude tự xem clip (lưới khung nhỏ + phóng to vùng tay/đồ vật). Đừng bật lại khi chưa được
  yêu cầu. Ảnh gửi Codex (gen ảnh, QA) tự thu nhỏ ≤ 1024 px; gen ảnh khung ưu tiên **một** ảnh tham chiếu khi đủ.

## Video: `muse_auto.py`
```
python muse_auto.py run --csv <...>/gen-video.csv [--only N ...] [--dry] [--lam-lai --sua "câu sửa"] [--chi-tai]
```
- Cột CSV: `stt, doan, luu_tai, khung_dau, khung_cuoi, anh_tham_chieu, prompt, am_thanh, dung_giay, che_do, cat_tu, cat_den, chuyen_canh`.
- **Cột `video_mau`** (thêm 2026-12-22, Mina Tai Chi): tên file mp4 trong `anh/` (đoạn cắt ≤10 s từ video gốc của chủ dự án).
  Tool đính kèm cùng ảnh và thêm dòng "làm theo đúng chuyển động, nhịp, thứ tự động tác trong video này; nhân vật/bối cảnh/góc
  máy lấy theo khung đầu + ảnh tham chiếu". Dùng cho cảnh động tác khó tả bằng lời (võ, múa, thái cực). Chưa thử thật trên Muse:
  lần đầu chạy `--dry` xem Muse có nhận file video không.
- **`khung_dau=@cuoi:N`**: khung đầu là khung cuối thật của clip N (trích ở `cat_den` của clip N, hoặc cuối clip nếu
  trống). Dùng cho chuỗi nối liền ([noi-clip.md](noi-clip.md) §1 a+). Chạy `--only` từng clip theo thứ tự, ghi
  `cat_den` của clip trước rồi mới chạy clip sau.
- **Profile và chat:** đọc `muse-chat.json` ở thư mục CSV, thư mục cha hoặc thư mục ông. File có `profile`, `port`, `url` của chat, `video_spec`.
  - `url` để trống thì lượt chạy đầu tự tạo chat mới.
  - Muốn chuyển sang chat mới thì chuyển `url` cũ sang `url_cu` và để `url` trống.
  - Không tự tạo hay xóa profile. Tool chỉ điều khiển được Chrome/Opera (CDP), không điều khiển được Firefox.
  - **Tài khoản Muse mới** (2026-12-03, Becoming Him EP02): side chat do tool tự tạo (`/thread/new` + gửi intro) có link
    nhưng không tồn tại — mở link bị đẩy về main chat. Cách làm: tạo bằng nút **Chats → New side chat**, gửi intro,
    **chờ Muse trả "OK"**, rồi mới ghi link vào `muse-chat.json`. Lượt đầu trên tài khoản mới có thể báo "ảnh đính kèm
    chưa tải lên xong (0/4)" → chạy lại là qua.
  - 2026-12-21 (profile-3/9336): tool tự tạo chat (`url` trống) báo "không lấy được địa chỉ side chat mới". Làm tay
    bằng Playwright: bấm nút **Chats** → `aria-label="New side chat"` → điền intro vào ô tin nhắn, Enter → URL thành
    `/thread/<uuid>` → ghi vào `muse-chat.json`.
  - Hết lượt: Muse trả lời "tài khoản vẫn hết lượt gen video trong 24 giờ qua" → tool chờ tới hết giờ rồi báo quá thời
    gian. Đổi profile/tài khoản khác (chủ dự án quyết), không chạy lại trên profile đó.
- **Mỗi lúc một lượt trên một profile.** Trước khi chạy:
  ```
  powershell -NoProfile -Command "Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | Where-Object { $_.CommandLine -like '*muse_auto*' }"
  ```
  Thấy lượt khác thì chờ bằng vòng lặp nền (kiểm mỗi 30 s), xong mới chạy. Thấy chính mình đang chạy trùng thì dừng lượt của mình.
- Chạy thử `--dry` **một lần mỗi phiên** (clip 1), không chạy thử trước mỗi tập.
- Ảnh nào đạt thì gửi Muse ngay, không chờ đủ bộ ảnh.
- Clip đã gửi mà phiên bị cắt: `--only N --chi-tai` để chỉ tải về, không gửi lại.

## QA và gen lại
- Tool tự QA từng clip bằng GPT. Clip trượt thì tự gửi lại **một lần** kèm "FIX FROM PREVIOUS ATTEMPT"; bản đầu giữ lại thành `*.lan1.mp4`.
- Muse lỗi ("Delivery not confirmed", hết giờ chờ) thì gửi lại nguyên tin yêu cầu. **Không bao giờ** nhắn "render lại" trơn cho clip trượt QA.
- Trượt QA hai lần **chưa chắc phải bỏ**: thường đoạn đầu clip vẫn dùng được. Tự xem rồi chọn đoạn sạch ([dung-render.md](dung-render.md)).
- **QA hoạt hình chấm gắt hơn mắt người** (Mack & Bucky tập 05, 07: 8/12 lượt trượt, nhưng 5/6 clip vẫn có đoạn dùng
  được). QA so với **prompt**, mà prompt thường viết chặt hơn nội dung đã duyệt (gà "cao tới mắt cá" trong prompt,
  "tới gối" trong nội dung duyệt). Luôn tự xem lưới 2 khung/giây cả hai lượt rồi mới quyết gen lại.
- **Chuỗi `@cuoi` dùng chung profile với series khác:** chạy từng clip bằng vòng chờ (kiểm `muse_auto` mỗi 30 s, giới
  hạn 2 giờ) trong lệnh chạy nền, không chạy song song.
- **QA báo "QA clip không trả JSON"** (Garden EP35 c10): clip vẫn tải về bình thường, chỉ thiếu điểm chấm. Tự xem lưới
  rồi dùng; không cần gen lại.
- **Profile-4/9337 dùng chung cho Elise DIY/Garden, Mack & Bucky, Christmas Music** (2026-11-25). Thấy lượt khác đang chạy
  trên cùng cổng thì gộp "vòng chờ + lệnh chạy" vào **một** lệnh chạy nền của công cụ; sau vòng chờ, kiểm lại lần nữa
  (phiên khác có thể chen vào) rồi mới chạy. Không dùng `&` trong shell — tiến trình tách ra, mất thông báo khi xong.
- Một chuyển động thử 2 lần vẫn sai dạng thì đổi cách quay (xem [noi-clip.md](noi-clip.md)), đừng gửi lần 3 y nguyên.

## Sau khi dùng clip: dọn (theo `CLAUDE.md`)
Liệt kê trước khi xóa. Được xóa: `*.lan1.mp4`, `*.truoc.mp4`, `*.qa.json`, `qa/`, lưới và ảnh kiểm tra, bản render nháp. Giữ: video cuối, ảnh khung nguồn, CSV, dữ liệu.

## Đọc output/log tiết kiệm token (chủ dự án yêu cầu, 2026-11-26)
`muse_auto.py`/`gpt_anh.py`/`ghep.py`/`qa.py` in rất nhiều dòng (mỗi clip, mỗi lượt QA, mỗi lỗi). Đừng để toàn bộ đổ
thẳng vào context:
- Chạy nền và **đổ stdout+stderr ra file** (`... > "$TMP/run.log" 2>&1`, hoặc file trong thư mục scratchpad), không
  đọc trực tiếp output đầy đủ của lệnh chạy foreground.
- Muốn biết tiến độ/lỗi: **Grep** các mốc (`== Bước`, `QA clip:`, `lỗi:`, `Delivery not confirmed`, `đã lưu`,
  `CHƯA ĐẠT`) hoặc đọc vài dòng cuối, không `Read` cả file log.
- Chỉ `Read` nguyên file log khi cần debug sâu đúng một lỗi cụ thể đã khoanh vùng bằng Grep.
