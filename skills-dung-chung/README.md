# Skill dùng chung: làm video AI bằng ảnh GPT + Muse + ffmpeg

Ngày gom: 2026-11-25. Đây là **bản chép** để đọc, mang sang dự án khác hoặc gửi người khác. Bản gốc mà Claude Code
đang dùng vẫn nằm trong `.claude/skills/`. Sửa thì sửa ở bản gốc rồi chép lại vào đây, đừng sửa riêng ở đây.

## Có gì trong thư mục

| Thư mục / file | Dùng khi | Bản gốc |
|---|---|---|
| `muse-video/` | Quy tắc chung mọi series dùng Muse: viết prompt ảnh/video, chạy tool, nối clip, dựng/render, lỗi hay gặp | `.claude/skills/muse-video/` |
| `muse-video/SKILL.md` | Đọc đầu tiên: hai chế độ làm việc và 12 luật không được quên | |
| `muse-video/prompt.md` | Viết prompt ảnh khung (GPT) và prompt video Muse chia mục | |
| `muse-video/van-hanh.md` | Chạy `gpt_anh.py`, `muse_auto.py`, profile Chrome, QA, gen lại | |
| `muse-video/noi-clip.md` | Nối hai clip, chuyển động Muse làm được | |
| `muse-video/dung-render.md` | Chọn đoạn sạch, chuyển cảnh, render 24/48 fps không giật, âm thanh | |
| `muse-video/loi.md` | Bảng lỗi Muse/GPT và cách phòng, cách cứu | |
| `quy-trinh-video-ai/` | Các bước làm một tập, từ ý tưởng tới dọn file (viết cho Elise nhưng dùng được cho series người thật khác) | `.claude/skills/elise/` |
| `quy-trinh-video-ai/y-tuong.md` | Bước 1: phân tích ảnh/video mẫu, lên nhịp, gửi duyệt | |
| `quy-trinh-video-ai/prompt.md` | Bước 2: viết CSV và prompt sau khi được duyệt | |
| `quy-trinh-video-ai/chay-tool.md` | Bước 3: gen ảnh, chạy Muse | |
| `quy-trinh-video-ai/ghep-cat.md` | Bước 4: xem, cắt, ghép, báo cáo, dọn | |
| `quy-trinh-video-ai/video-dai.md` | Phim dài 16:9: chia đoạn, chuyển cảnh, âm thanh nền, màu | |
| `quy-trinh-video-ai/loi-thuong-gap.md` | Lỗi hay gặp rút từ các tập Elise | |
| `quy-trinh-video-ai/scripts/luoi_khung.py` | Ghép lưới ảnh khung để xem một lần | `.claude/skills/elise/scripts/` |
| `quy-trinh-video-ai/scripts/mau_tao_gen.py` | Mẫu script sinh `gen-anh.csv` / `gen-video.csv` | `.claude/skills/elise/scripts/` |
| `quy-trinh-video-ai/scripts/mau_tao_gen_build_grow.py` | Mẫu đầy đủ mới nhất (Garden EP35): khối prompt dùng chung, 12 ảnh, 10 clip, bảng `EDIT` điểm cắt → `ghep.csv` | `content/elise-garden/scripts/tao_gen_tap35.py` |
| `quy-trinh-video-ai/scripts/mau_dung_48fps.py` | Mẫu dựng reel 48 fps trộn 1×/2×, nối bằng hòa, chữ đè, chuẩn hóa âm lượng | `content/elise-garden/scripts/dung_tap35.py` |

## Không gom vào đây
- Skill riêng từng series (`elise` phần nhân vật và từng dòng, `mack-bucky`, `marek-training`, `survival-logs`): chỉ đúng
  cho series đó.
- Các skill `remotion-*`: bộ skill chính thức của Remotion, cài sẵn, không phải của dự án.
- Tool `muse-auto` (`gpt_anh.py`, `muse_auto.py`, `qa.py`, `ghep.py`) nằm ở `C:\Users\HoaVan\Desktop\tool AI\muse-auto\`,
  có README riêng. Các file trên cần tool này để chạy.

## Lưu ý khi mang sang dự án khác
- Hai mẫu script đang trỏ đường dẫn tập Elise (`EP = .../ep35-watermelon-hammock`): đổi `EP`, tên ảnh và prompt.
- Profile Chrome, cổng và chat Muse đọc từ `muse-chat.json` của từng tập; nhớ đặt `video_spec` đúng khung hình.
