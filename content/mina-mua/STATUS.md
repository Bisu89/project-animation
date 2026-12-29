# Mina Dance — trạng thái series

Tạo 2026-12-22. Khung sao chép từ `content/mina-taichi/` (cùng nhân vật, khác bài).
Quy trình: skill chung `mina` (`series/mua.md`) + `muse-video`.

## Đã chốt (chủ dự án, 2026-12-22)
- Nguồn bài múa: **chủ dự án gửi reel mẫu** (giống Mina Tai Chi), Mina múa lại trọn bài, dùng nhạc gốc.
- Trang phục: **cổ trang thủy tụ** — hán phục giao lĩnh lụa trắng ngà, tay áo thủy tụ dài, đai lụa đỏ siết eo,
  váy mã diện xếp ly. Giữ luật kín đáo, vải mỏng không trong suốt.
- Lập khung + gen ảnh mẫu trước, chờ reel thì dựng EP01.

## Đã làm
- `content/mina-mua/` (`models/`, `goc/`, `nhac/`, `scripts/`), ảnh tham chiếu nhân vật chép từ mina-taichi.
- `models/gen-anh.csv` — 3 ảnh mẫu đồ múa: chính diện, 3/4 sau, thế thủy tụ.
- (2026-12-24 gom vào `.claude/skills/mina/series/mua.md`) + dòng trong `CLAUDE.md`.
- `muse-chat.json` mẫu (profile-6/9341, `url` trống để tool tự tạo chat).

## Tập đã chốt
| Tập | Thư mục | Video mẫu | Bối cảnh / đồ | Kết quả |
|---|---|---|---|---|
| EP01 Đôn Hoàng | `ep01-donhoang/` | `goc/mua-goc-01.mp4` (24,7 s, 3 đoạn) | sảnh hang Đôn Hoàng, tường bích họa, đôn gỗ cao ngang hông; đồ thủy tụ trắng + đai đỏ | `mina-da-dang/mua/mina-mua-ep01-donhoang.mp4` 24,7 s — **chốt 2026-12-22** |
| EP02 Lụa xanh | `ep02-lua-xanh/` | `goc/mua-goc-02.mp4` (bỏ 7 s đầu, còn 45,7 s, 5 đoạn) | sân chùa đỏ, hành lang sơn son đèn lồng, không khán giả; áo kem ôm + quần đen cạp cao + dải lụa xanh | `mina-da-dang/mua/mina-mua-ep02-lua-xanh.mp4` 45,6 s — **chốt 2026-12-22** |
| EP03 Áo đỏ | (đã xóa) | (đã xóa, link ở `DA-DUNG.md` số 21) | — | **BỎ 2026-12-28** (chủ dự án); còn ảnh đồ đỏ `models/anh/mina-do-mau-truoc/sau.png`, nhạc `nhac-goc-03.m4a`, script |

Cả hai dùng nhạc gốc của reel → rủi ro Content ID khi đăng.
Đã dọn clip rời, `ghep-hinh.mp4`, ảnh `*-cuoi.png` và ảnh khung bị loại (2026-12-22).

## Muse (quan trọng cho tập sau)
- Profile `chrome-profile-7` / 9342. **Tài khoản này không tạo được side chat**: link `/thread/...` tool tự tạo là link ma,
  mở ra bị đẩy về main chat và **mất sạch ảnh đính kèm** → `muse-chat.json` để `url = https://muse.ai/` (dùng main chat).
- `upload_wait_ms = 30000` (4 file mỗi tin: ảnh khung + 2 ảnh mẫu + mp4 mẫu; 8 s là không đủ → lỗi "0/4, không gửi").
  Đã vá `muse_auto.py` để mỗi series tự đặt `upload_wait_ms`/`timeout_min` trong muse-chat.json.
- Muse có thể báo **chặn vùng** ("không khả dụng ở quốc gia này") — gõ "tạo lại" trong chat là nó làm tiếp.
- profile-3 (9336) và profile-4 (9337): hết lượt video 7 ngày từ 2026-12-22.

## Việc tiếp
Chờ chủ dự án gửi reel múa mới → làm theo `ep02-lua-xanh/` (script `scripts/tao_gen_ep02.py` là khung mẫu tốt nhất).
