# Nối clip, giới hạn của Muse, làm video hấp dẫn

## 1. Nối hai clip: chỉ có 2 cách chắc ăn
- **(a) Nối liền:** khung đầu clip sau = **khung cuối thật** của clip trước. Khung đó phải là tư thế tĩnh hoặc vừa xong việc, không phải đang giữa hành động. Prompt mô tả chuyển động tiếp theo.
- **(a+) Chuỗi nối liền — quy tắc chuẩn khi cảnh liên tục** (chủ dự án yêu cầu 2026-11-19): **chỉ gen ảnh GPT cho khung
  đầu của clip 1**; mỗi clip sau lấy **khung cuối thật của clip trước** làm khung đầu, bằng cột `khung_dau=@cuoi:N`
  trong `gen-video.csv` (`muse_auto` tự trích khung ở `cat_den − 0,1 s` của clip N vào `anh/<tập>-clipN-cuoi.png`).
  Không cần ảnh khung cuối ép Muse — ép thì đồ hay hiện hàng loạt.
  - Phải gen **lần lượt**: clip N về → xem → ghi `cat_den` của clip N vào `gen-video.csv` (điểm cắt thật sẽ dùng) →
    mới chạy clip N+1. Khung đầu clip sau = đúng khung tại điểm cắt, nên chỗ nối khớp, chỉ cần `mo` 0,25 s.
  - Chọn `cat_den` ở khung **rõ nét, tư thế đọc được** (không nhòe chuyển động, không giữa cú nhảy).
  - Lỗi trôi mặt cộng dồn qua chuỗi → **luôn gửi kèm ảnh nhân vật chuẩn** ở `anh_tham_chieu` mọi clip.
  - Clip nào hỏng phải gen lại thì **mọi clip sau nó cũng phải gen lại** (khung đầu đổi). Chuỗi dài thì chia thành
    đoạn 3–4 clip, mỗi đoạn mở bằng một ảnh GPT mới.
  - Đổi bối cảnh / nhảy thời gian lớn: đó là chỗ **mở đoạn mới** bằng ảnh GPT, không nối `@cuoi`.
  - **Thêm cảnh vào chuỗi đã xong** (tập 05: chủ dự án xin thêm mở đầu và cảnh chốt): cảnh **mở đầu** không nối
    ngược được → gen ảnh GPT mới (từ ảnh khung đầu cũ + ảnh mẫu, "the pot is OPEN…"), nối vào chuỗi bằng `mo_dai`.
    Cảnh **chốt** nối từ khung tại điểm cắt của đoạn cuối; nếu đoạn đó là bản `.lan1` thì `@cuoi` không lấy được
    (tool trích từ `luu_tai`) → trích tay bằng ffmpeg vào `anh/` rồi ghi tên ảnh vào `khung_dau`.
- **(b) Độc lập rồi cắt thẳng:** clip sau dùng ảnh riêng, canh góc máy và cỡ cảnh khớp tay, rồi cắt thẳng.
  - **Vật tích lũy qua các clip** (mức chất lỏng, số lớp, số vật): Muse rót/làm vượt mức khung cuối. Cắt clip trước **đúng lúc mức của nó bằng mức ở khung đầu clip sau** (đặt hai khung cạnh nhau mà so), không cắt theo số giây định sẵn — nếu không người xem thấy mức tụt xuống, như "làm lại từ đầu" (Elise DIY tập 19: lớp đỏ phải cắt ở 3,1 s thay vì 6,5 s).
- **(c) Match-cut đổi trang phục / đổi trạng thái:** máy khóa cứng, cùng phòng, **mọi ảnh khung dùng CHUNG một tư thế rõ nét** (ví dụ tay phải giơ ngang vai, lòng bàn tay hướng máy). Mỗi clip mở và kết đúng tư thế đó, nối bằng `chuyen_canh=cat`. Người xem đọc là "cùng một khoảnh khắc, chỉ quần áo đổi".
  - Gen các ảnh khung bằng `Recreate exactly… Only change: <thứ cần đổi>` từ **một ảnh gốc duy nhất**. Tư thế giống hệt nhau *dễ khóa hơn* mỗi ảnh một dáng.
  - Kiểm bằng số trước khi gen clip: lệch nền giữa các ảnh < 10/255 thì match-cut sẽ ăn (Elise Style EP01 đo được 5–7/255).
  - Muse trả tư thế đó ở **0,0–0,6 s và lại ở ~8–9,9 s** (nó trải hành động ra hết 10 s, xem `loi.md`), nên đoạn dùng được là gần **trọn clip** — không cắt ngắn ở giữa được.
    Muốn ngắn hơn thì tăng tốc **đúng 1,25× (ra 30 fps) hoặc 2× (ra 48 fps)**, không dùng hệ số khác (giật, xem `dung-render.md` §3). 1,25× cho mỗi look ~6,6 s; 2× cho ~4,2 s.
  - Đặt chữ đè **thấp** (y ≈ 1450/1920): nhân vật toàn thân thì đầu sát mép trên, chữ ở trên che mặt.
  - Vật nhỏ cầm/đeo (túi nhỏ, ví) **hay mất sau cú xoay người** dù đã gen lại 3 lần. Look có vật nhỏ thì bỏ cú xoay, hoặc cắt trước cú xoay.
  - Kết quả tập thử Elise Style EP01: hiệu ứng ăn (3/3 chỗ nối khớp), lỗi còn lại là giật do tăng tốc sai hệ số — đã sửa bằng bảng trên.
- **Không** cho clip sau bắt đầu từ một khung *đang hành động* (giữa cú đấm, giữa bước chân) rồi mong Muse chuyển sang việc khác. Muse sẽ lặp lại đúng hành động đó. Ngoại lệ là cách (c): ở đó việc Muse lặp lại tư thế khung đầu **chính là** thứ ta cần.
- Hai tư thế đầu và cuối quá khác nhau về hình dáng thì mặt và tỷ lệ cơ thể sẽ trôi. Gặp vậy thì chia nhỏ hoặc bỏ đoạn nối.

- **(d) Cảnh chèn cận cho hành động chạm** (Mack & Bucky tập 07, 2026-11-19): cảnh toàn không cho thấy mỏ/tay chạm
  đúng chỗ (bị che, trượt ra đất). Gen một clip **cận sát đất chỉ có bộ phận liên quan** (bàn chân + con gà, không mặt
  nhân vật), ảnh GPT lấy chính khung clip trước làm tham chiếu. Dựng: toàn (lao tới) → `cat` → cận ~1 s (chạm, tia
  sáng tóe) → `cat` → toàn (phản ứng). Đổi cỡ cảnh nên cắt thẳng không giật. Chỉ cần **1 s sạch** của cận: Muse hay
  lặp hành động (mổ nhiều lần) và để mặt lọt khung sau giây 3.

## 2. Ít clip hơn thì nhất quán hơn
Lỗi lớn nhất thường là **mặt, da, tỷ lệ cơ thể trôi giữa các clip gen riêng**, không phải lỗi bên trong một clip.
Gộp các bước liên tục vào ít lượt quay thì đỡ trôi. Cảnh cần thấy mặt nên có ít điểm nối.
Cảnh cận tay, đồ vật thì nối nhiều cũng không sao.
Cách giảm clip mà không mất thời lượng: giao mỗi clip một chuỗi động tác lấp đủ 10 s và giữ 6–7 s
([prompt.md](prompt.md) §2 "SHOTS", [dung-render.md](dung-render.md) §1b).

### 2b. Ít cảnh, cảnh dài — đừng cắt vụn (chủ dự án yêu cầu, 2026-12-04)
Cắt vụn khó kiểm soát: mỗi nhát cắt là một chỗ mặt/bối cảnh có thể trôi, chữ chưa kịp đọc đã mất,
và sửa một cảnh là phải tính lại cả chuỗi hòa.

| Reel 9:16 dài 50–65 s | Nên | Đừng |
|---|---|---|
| Số cảnh bản cuối | **8–10** | 14–17 (Garden EP43: 17 cảnh, chủ dự án chê khó theo dõi) |
| Độ dài một cảnh | **5,5–7 s** | 2,5–3,5 s hàng loạt |
| Một bước làm nhỏ (khoan lỗ, rải dăm, gạt đất) | gộp vào clip bên cạnh thành chuỗi 3–4 động tác | mỗi bước một clip 3 s |

- Dưới 4 s chỉ dành cho nhịp **before/after** của đúng một việc (cắt cuống → quả đã rời).
- **Một clip Muse = một cảnh.** Lấy hai đoạn của cùng một clip chỉ khi phải **bỏ khúc hỏng ở giữa**,
  không phải để đẻ thêm cảnh; hai mốc thời gian khác nhau thì quay hai clip.
- Vẫn giữ: cảnh tĩnh không quá 3–4 s (§4), mỗi cảnh phải mang thông tin mới.

## 3. Muse làm được gì, không làm được gì
| Hay hỏng | Làm thay bằng |
|---|---|
| Vật nhỏ lặp lại tự hiện hàng loạt (dây, giấy, hạt, đá) | Quay cận tay, mỗi clip 2–3 vật; khung cuối chỉ hơn khung đầu một chút |
| Khung, lưới, bạt dựng từ đầu (lều, mái hiên, phòng lưới) | Khung đầu đã dựng 70–90%, clip chỉ làm nốt bước cuối |
| Chuyển động hiếm và phức tạp (đu người lên, xoay người giữa không trung, đòn bẩy một tay) | Mở clip khi đã ở sẵn tư thế khó, bỏ đoạn vào thế. Muse hay "treo" ở tư thế đầu, hoặc tự đổi sang biến thể dễ hơn nhưng sai dạng |
| Dụng cụ, đồ vật đổi dáng hoặc màu ở nửa sau clip | Lấy đoạn đầu (0–6 s); NEGATIVE ghi "no tool changing shape" |
| Cảnh tối rồi bật đèn | Không làm, vì cả khung bị ám cam |
| Lia vòng lâu | Lấy 5 s đầu, làm chậm thành 6 s |
| Bóng bay xẹp dần | Cho chọc kim nổ |
| Muse kéo máy vào cận mặt | Cảnh cần thấy đồ thì quay cận đồ, không có mặt |

Lưới khung tĩnh có thể **trông ổn dù chuyển động thật lại sai**, nhất là cảnh kéo hay đu người. Những cảnh này phải xem chạy thật.

## 4. Làm video hấp dẫn (luật cứng)
- **Phim dài: 1–3 phút đầu quyết định người xem có ở lại không.** Phải có hook, nhân vật tự giới thiệu và dự định của series, lời dẫn kể liên tục (chi tiết: `.claude/skills/muse-video/mau/video-dai.md` §0).
- **Hook trong 1–2 s đầu:** mở bằng hành động hoặc thành phẩm, không mở bằng cảnh đứng chờ. Cắt 0,5–1 s đầu nếu chỉ có tư thế đứng yên.
- **Cảnh giữ tĩnh không quá 3–4 s** trong bản cuối, kể cả khi clip gốc giữ đẹp được 10 s. Giữ càng lâu điểm càng tệ (Marek: giữ 3,5 s được 50 điểm, giữ 7 s chỉ còn 44).
- **Khóa bối cảnh trong một tập:** sàn, tường, góc máy không được nhảy. Ảnh clip sau luôn gửi kèm ảnh clip trước.
- **Cắt sang tư thế hoặc cảnh khác hẳn thì cần một tín hiệu:** chữ đè (tên bước, level, "Day 2"), mờ qua đen, hoặc lời dẫn. Không có gì báo hiệu thì người xem khó hiểu.
- **Âm thanh viết theo nội dung** từng clip (va chạm, nước, đất, gỗ…), không lặp một công thức "nhạc nền + tiếng thở" cho mọi clip.
- Tư thế kết nên là tư thế Muse giữ được ổn định thật (chân hoặc tay chạm đất rõ, trọng tâm hợp lý), hơn là tư thế bay người.

## 5. Reel hài 3 clip (Mack & Bucky, Yuna's Alley…)
- **Khuôn 3 nhịp, mỗi clip một nhịp:** (1) thử / gây chuyện → (2) bất ngờ hoặc đảo vai → (3) trả thưởng + phản ứng.
  Nhịp 2 phải **đổi hướng** câu chuyện, không chỉ "làm lại to hơn" — tập nào cũng một công thức thì người xem đoán trước.
- **Mở giữa hành động:** tập mạnh nhất của Mack & Bucky (tập 04) mở bằng cú bỏ chạy, tập 03 mở bằng cú vung chày.
  Tập 01 mở bằng 1 s đứng nhìn là yếu nhất.
- **Clip 3 phải có một khung "chụp làm thumbnail được"** (mặt đỏ phun lửa, mỏ vịt trùm đầu). Viết khung đó vào nội
  dung trước khi gen, không đợi clip về rồi mới tìm.
- **Kết vòng (loop) cho Shorts:** khung cuối gợi lại khung đầu (cùng tư thế, cùng đạo cụ) để lượt xem lại liền
  mạch. Không kết bằng cảnh đứng cười quá 2 s.
- Không thoại, không chữ giải thích: hậu quả phải **nhìn thấy được** trên mặt/thân nhân vật.
