# Quy tắc cho project này

Trả lời bằng tiếng Việt.

- Kênh Shorts truyện Kinh Thánh AI (`content/kinh-thanh-shorts/`): dùng skill `kinh-thanh-shorts` (`.claude/skills/kinh-thanh-shorts/`).
- Mọi series Mina — Tai Chi (`content/mina-taichi/`), Dance (`content/mina-mua/`), Gym (`content/mina-gym/`), Style (`content/mina-style/`), Yoga (`content/mina-yoga/`), Action (`content/mina-action/`), Affiliate (`content/mina-affiliate/`), Running (`content/mina-running/`), Jump Rope (`content/mina-nhay-day/`), Mix (`content/mina-mix/`) và series Mina mới: dùng skill chung `mina` (`.claude/skills/mina/`); phần khác nhau của từng series ở `series/<tên>.md` trong đó.
- Mọi series làm video bằng Muse AI (Mina, Kinh Thánh, series mới): đọc thêm skill chung `muse-video` (`.claude/skills/muse-video/`) cho prompt, nối clip, dựng và render.

## Duyệt nội dung trước (chủ dự án yêu cầu, 2026-10-30)
Mỗi video/tập mới: viết nội dung trước (danh sách nhịp có giây), gửi cho chủ dự án và **chờ duyệt rõ ràng** rồi mới viết code, tạo tài nguyên hay render.
Sửa nhỏ trên video đã duyệt thì làm luôn.

## Ưu tiên retention: tiêu đề, thumbnail, hook và 180 giây đầu (chủ dự án yêu cầu, 2026-11-11)
Thumbnail, tiêu đề, hook mở đầu và 180 giây đầu tiên là **ưu tiên sáng tạo cao nhất** của mỗi tập, mọi series.
Hoàn thành kỹ thuật (render chạy được) **không đồng nghĩa** với nội dung hay — áp dụng cho phần mở đầu của
MỌI tập mới từ nay, như một bước nằm trong "Duyệt nội dung trước" ở trên, không thay thế nó.

**Quy trình bắt buộc trước khi làm phần còn lại của tập:**
1. Đưa ra 3 phương án tiêu đề + thumbnail.
2. Giải thích "khoảng trống tò mò" (curiosity gap) và lời hứa với người xem của từng phương án.
3. Chọn phương án mạnh nhất.
4. Viết 3 hook thay thế cho 5–30 giây đầu.
5. Dựng chi tiết 180 giây mở đầu, có tiến triển mạch truyện rõ ràng.
6. Làm storyboard từng cảnh cho đoạn mở đầu.
7. Tự rà lại đoạn mở đầu về nhịp độ, độ rõ, độ mới, sức hút hình ảnh.
8. Gửi chủ dự án và **chờ duyệt sáng tạo** phần mở đầu này trước khi sản xuất toàn bộ tập.

**Yêu cầu cho đoạn mở đầu:**
- Không giới thiệu logo không cần thiết; không chào hỏi chung chung hay giải thích bối cảnh dài dòng.
- Nêu ngay câu hỏi/mâu thuẫn trung tâm; có tiến triển ý nghĩa trong phút đầu, có diễn biến/thông tin mới ở phút 1–3.
- Có "trả thưởng" sớm nhưng không lộ hết; không tạo hồi hộp giả bằng lời hứa gây hiểu lầm.
- Tránh lặp lại animation, tránh cảnh tĩnh kiểu "nói chuyện đứng yên" — mọi cảnh phải mang lại thông tin,
  hành động, cảm xúc hoặc hồi hộp mới.

**Cổng chất lượng:** chưa duyệt tiêu đề/thumbnail/hook/180 giây đầu thì chưa làm toàn bộ tập. Mở đầu yếu
thì sửa hướng sáng tạo trước, đừng thêm animation để "lấp".

**Sau khi đăng**, xem lại số liệu kênh thật (lượt hiển thị & CTR thumbnail, retention 30s/60s/180s, điểm
rớt người xem lớn, thời lượng xem trung bình, người xem quay lại) để tinh chỉnh tập sau — không mặc định
hook "thành công" chỉ vì tự rà soát nội bộ thấy ổn.

## Dọn rác sau mỗi video (chủ dự án yêu cầu, 2026-10-29)
Mỗi khi render xong một video và đã kiểm tra, **xóa hết các file trung gian đã tạo ra để làm video đó**, chỉ giữ lại video cuối cùng:

- Xóa: ảnh kiểm tra và contact sheet (`sheet*.png`), ảnh cắt/khung hình trích ra, `frame-*.png`, các bản mp4 nháp/cũ (`*-v1.mp4`, `*-60s.mp4`, `*-preview.mp4`...), file tạm trong scratchpad.
- Giữ: file mp4 hoàn chỉnh, code (`src/`), kịch bản và tài liệu (`content/`, `docs/`), ảnh nguồn cần để render lại
  (nền GPT, model sheet trong `content/<series>/models/`).
- Trước khi xóa, liệt kê những gì sẽ xóa trong câu trả lời; không xóa thứ gì nằm ngoài danh sách trên mà chưa hỏi.
