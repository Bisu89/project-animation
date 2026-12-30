---
name: muse-video
description: Quy tắc chung khi làm video AI bằng ảnh GPT + Muse AI + ffmpeg (người thật "quay thật" lẫn hoạt hình 3D), áp dụng cho MỌI series dùng Muse (Elise DIY/Wild/Talent/Garden, Marek Training, Camping Diary, Mack & Bucky, series mới), kể cả khi chủ dự án tự gen clip rồi gửi Claude review + ghép. Dùng khi viết prompt ảnh/video cho Muse, chạy muse_auto/gpt_anh, xem/cắt clip Muse, nối clip, dựng/render video từ clip Muse, hoặc gặp lỗi Muse (biến hình, vật tự hiện, giật, bộ lọc chặn ảnh). Skill riêng của từng series chỉ ghi nhân vật/bối cảnh/luật riêng; phần dùng chung nằm ở đây.
---

# Video AI quay thật bằng Muse: quy tắc chung mọi series

Trả lời chủ dự án bằng tiếng Việt. Quy trình: **ảnh khung GPT → clip Muse (10 s) → chọn đoạn sạch → dựng ffmpeg**.
Skill riêng của từng series (`mina-mua`, `mina-taichi`, `kinh-thanh-shorts`...) giữ phần riêng: nhân vật, trang phục, bối cảnh, nhịp của dòng.
Phần nào hai bên ghi khác nhau thì **luật riêng của series thắng**.

## Hai chế độ làm việc — xác định trước
| Chế độ | Series | Claude làm | Bỏ qua |
|---|---|---|---|
| **A. Claude chạy tool** | Elise, Marek, Camping Diary, Mack & Bucky từ tập 07 | prompt → `gpt_anh` → `muse_auto` → cắt, ghép | — |
| **B. Chủ dự án tự gen** | Mack & Bucky tập 01–06 | viết prompt để chủ dự án dán; nhận clip tải tay → review → `ghep-v2.csv` → dựng → kiểm | `van-hanh.md` (không chạy `muse_auto`, không đụng profile) |

Chế độ B: clip về tên `media-generation-*.mp4` trong Downloads, thứ tự theo số cuối tên file hoặc theo lời chủ dự án.
Chép vào `video/` của tập với tên có nghĩa trước khi dựng. Lỗi do prompt (nhân vật trôi, thiếu khối) thì báo rõ
**gen lại clip nào, prompt sửa ra sao** — Claude không tự gen lại.

## Đọc đúng file theo việc đang làm
| Việc | File |
|---|---|
| Viết prompt ảnh khung và prompt video Muse | [prompt.md](prompt.md) (hoạt hình / nhiều nhân vật: §2b) |
| Chạy tool: gpt_anh, muse_auto, profile, QA, gen lại | [van-hanh.md](van-hanh.md) |
| Nối hai clip, chọn chuyển động Muse làm được, làm video hấp dẫn | [noi-clip.md](noi-clip.md) |
| Xem clip, chọn đoạn sạch, dựng và render, âm thanh, chống giật | [dung-render.md](dung-render.md) |
| **Chọn chuyển cảnh** (bảng chuẩn duy nhất cho mọi series, cú pháp `chuyen_canh`) | [dung-render.md](dung-render.md) §2 |
| Lỗi Muse/GPT gặp nhiều nhất và cách cứu | [loi.md](loi.md) |

## Luật không được quên
1. **Duyệt nội dung trước** (`CLAUDE.md`): chưa có OK rõ ràng của chủ dự án thì không gen.
2. **Cảnh liên tục thì nối chuỗi:** chỉ gen ảnh GPT cho clip đầu, clip sau lấy khung cuối thật của clip trước (`khung_dau=@cuoi:N`, [noi-clip.md](noi-clip.md) §1 a+).
2b. **Mỗi clip một việc**, có khung đầu và (thường có) khung cuối. Khung cuối là lúc tay còn đang làm.
3. **Muse không nhớ gì giữa các lần gen.** Prompt nào cũng tả lại nhân vật, bối cảnh, ánh sáng, và luôn gửi kèm ảnh tham chiếu. **Có hai nhân vật thì cả hai đều phải có khối CHARACTER** — nhân vật chỉ được gọi tên sẽ trôi hình (Mack & Bucky tập 01–03). Ảnh tham chiếu không được trùng khung đầu, nếu trùng Muse từ chối.
4. **Mỗi clip 10 s chỉ có khoảng 4,5–7 s sạch.** Khi lên kế hoạch, mỗi clip tính khoảng 6 s. Không kéo, không làm chậm để đủ giây.
5. **Không có hành động thừa:** đứng không, đung đưa, ngắm lâu. Cảnh giữ tĩnh trong bản cuối không quá 3–4 s.
6. **Một profile Chrome, mỗi lúc một lượt.** Trước khi chạy `muse_auto`, kiểm tra không có phiên nào khác đang chạy. Mỗi series hoặc mỗi tập dài dùng một chat Muse riêng (`muse-chat.json`).
7. **Gen lại đúng cách:** clip trượt QA thì gửi lại đủ ảnh, prompt và câu FIX. Nhắn "render lại" trơn chỉ dành cho lỗi phía Muse. Ảnh đã gửi Muse mà phải gen lại thì đặt tên mới.
8. **Render ở 24 fps gốc của Muse** bằng ffmpeg. Đổi sang 30 fps sẽ giật. **Tăng tốc chỉ dùng 1,25× (→30 fps) hoặc 2× (→48 fps)**, hệ số khác vứt khung không đều nên giật (xem [dung-render.md](dung-render.md) §3).
9. **Ít cảnh, cảnh dài:** reel 50–65 s chỉ **8–10 cảnh**, mỗi cảnh **5,5–7 s**; gộp bước nhỏ vào clip bên cạnh, không cắt vụn 2,5–3,5 s ([noi-clip.md](noi-clip.md) §2b).
10. **Muse không nghe mốc giây trong prompt**, luôn trải hành động ra hết 10 s. Tận dụng điều đó: **giao mỗi clip một chuỗi 3–4 động tác lấp đủ 10 s**, giữ 6–7 s tốc độ thật, bỏ đoạn lỗi khi dựng ([prompt.md](prompt.md) §2 SHOTS, [dung-render.md](dung-render.md) §1b). Cần đoạn ngắn thì bớt hành động.
11. **Tự mắt xem clip.** QA bằng GPT và lưới khung chỉ để tham khảo. Tư thế khó thì trích khung full-res so với ảnh gốc.
10b. **Ảnh tham chiếu nhân vật = ảnh mẫu sạch** (chính diện, nền trơn, gen bằng GPT), không dùng khung cắt từ video ([prompt.md](prompt.md) §2b).
10c. **Hành động chạm bị che trong cảnh toàn → chèn cận 1 s** bằng `cat` ([noi-clip.md](noi-clip.md) §1 d); clip hỏng một nửa → ghép đoạn sạch từ hai lượt gen ([dung-render.md](dung-render.md) §1).
12. **Mọi chỗ nối đều có `chuyen_canh`** chọn theo bảng [dung-render.md](dung-render.md) §2. Chuyển cảnh chỉ che chỗ Muse không dừng đúng khung; nó **không giấu được nhân vật đổi mặt** — lỗi đó phải sửa từ prompt.
11b. **Cấu trúc nhiều mảnh giống nhau, timelapse quả chín, thứ tự thao tác** là ba chỗ Muse hỏng nhiều nhất ở các tập 
   dựng-và-trồng (Elise Garden EP34–35). Cách phòng ở [loi.md](loi.md) (bảng Muse) — đọc trước khi lên nhịp tập có
   những cảnh này.
13. **Ghi bài học mới:** lỗi dùng chung ghi vào skill này; lỗi riêng của một dòng ghi vào skill của dòng đó.

Lịch sử bài học chi tiết theo từng tập: `docs/muse-video-pipeline.md`.
- Mẫu script (tạo CSV, dựng, lưới khung) từ series cũ: `mau/` (xem `mau/README.md`).
