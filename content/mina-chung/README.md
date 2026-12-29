# Ảnh nhân vật Mina dùng chung MỌI series (chủ dự án dặn 2026-12-25: "ảnh mẫu nhân vật lấy chung 1 series, mỗi series 1 mặt khác nhau")

Nguồn duy nhất: `anh/`. Bộ chuẩn = ảnh mẫu **Style EP09 váy satin đen** (chủ dự án chọn 2026-12-25). Series/tập nào cần thì CHÉP từ đây sang
`content/<series>/models/anh/` hoặc `ep0N-*/anh/` (đã chép sẵn vào models/anh của 5 series); không tự tạo mặt riêng.

| File | Dùng cho |
|---|---|
| `anh/mina-mat-chuan.png` | Cận mặt chuẩn = `mina-mat-ep09.png` (cắt thẳng từ ảnh EP09 trước, 282 px, chủ dự án chọn; bản GPT gen lại lệch mặt → `cu/`). **Ảnh đầu tiên** của mọi lần gen GPT (ảnh mẫu đồ, khung đầu) và mọi clip Muse (`anh_tham_chieu`). |
| `anh/mina-dang-chuan-truoc.png` | Dáng chính diện (= `mina-style-ep09-truoc.png`). Ảnh mẫu đồ "trước": `gui_kem` = `mina-mat-chuan.png;mina-dang-chuan-truoc.png`. |
| `anh/mina-dang-chuan-sau.png` | Dáng 3/4 sau (= `mina-style-ep09-sau.png`). Ảnh mẫu đồ "sau": `mina-mat-chuan.png;mina-dang-chuan-sau.png`. |
| `cu/` | Bộ cũ (bảng nhân vật có chữ `mina-sheet-ref.png`, `mina-dang-v1-ref.png`, `mina-dang-sau-ref.png`) — chỉ để tra. |

Ảnh dáng mặc váy đen: prompt ghi "body from the SECOND reference, IGNORE its black dress".
