# Mẫu giữ lại từ series Elise (đã xóa 2026-12-23)

Script và ghi chú đã chạy thật, để chép làm khung cho series mới. Đường dẫn ghi bên trong file là đường cũ (`content/elise-*`), không còn tồn tại: chép sang thư mục series mới rồi sửa.

- `luoi_khung.py` — ghép lưới khung hình từ clip/ảnh để QA (dùng trực tiếp được).
- `mau_tao_gen.py`, `tao_gen_tap17.py` (DIY), `tao_gen_tap47.py` (Garden, tập mẫu chạy đúng lần đầu) — tạo `gen-anh.csv` + `gen-video.csv`.
- `dung_tap33.py` — dựng reel trộn 1×/2× ở 48 fps.
- `render_ffmpeg.py`, `muse_prompt.py`, `video-dai.md` — phim dài 16:9 có lời dẫn (hook 1–3 phút, dựng theo SQ).
- `loi-chi-tiet-elise.md` — lỗi Muse chi tiết theo từng tập.
