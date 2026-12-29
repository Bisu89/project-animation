# Mina Affiliate — trạng thái series

Mở 2026-12-28. Mina thử/mặc lại đồ phổ thông mua được từ reel mẫu, nhắm gắn link affiliate về sau.
Giai đoạn 1 (hiện tại): **xây follower — không chữ, không CTA, không giọng đọc**, video sạch như Mina Style từ EP08.
Sản xuất y hệt Mina Style: 2 clip Muse 10 s (d1 khung GPT + d2 `@cuoi:1`), máy cầm tay ngang tầm mắt cách 2–3 m,
mẫu nét vẽ **thô** cho d1, d2 tả bằng lời không gửi mẫu. Luật riêng: `.claude/skills/mina/series/affiliate.md`.

Nhân vật: bộ ảnh chuẩn chung `content/mina-chung/anh/` (đã chép vào `models/anh/`), `mina-mat-chuan.png` luôn đứng đầu
mọi lần gen GPT và mọi clip Muse.

Muse: **profile-5 / 9340** — tài khoản mới từ 2026-12-29, chat cũ `c9315e29…` không mở được; chat mới tạo ở EP04: `(link chat: xem muse-chat.json tren may)` (`muse/muse-chat.json`).
(tạo 2026-12-28, cấu hình `muse/muse-chat.json` — chép sang mỗi tập mới).

Nhật ký sản phẩm từng tập: `SAN-PHAM.md`.

## Hàng chờ
(trống)

## EP01 — Ivory Satin (**CHỐT** 2026-12-28 → `dang-mina-affiliate/mina-affiliate-ep01-ivory-satin.mp4`, 16,58 s)
Reel `goc/affiliate-goc-01.mp4` (fb-172, 22,66 s, 720×1280, **một cảnh liền, không nhát cắt**): người mẫu đi trên đường nhựa
rộng cuối chiều, ô tô đỗ bên phải, xe máy chạy xa; váy maxi satin kem + **cape lụa phủ vai** (thân váy bên dưới là cúp ngực lưng trần).
Nhạc `nhac/nhac-goc-01.m4a` (+ thư viện `mina-gym/nhac/thu-vien/fb-172.m4a`).
- **Đồ: bỏ cape + dải lụa cổ** (chủ dự án yêu cầu) → váy maxi satin trắng ngà **cúp ngực, lưng trần**, giày cao gót nude,
  búi tóc thấp đen, không phụ kiện. **Vòng 1 + vòng 3 "đủ wow"** → câu BUST đầy đủ, bỏ ràng buộc "đúng cỡ ảnh dáng chuẩn"
  cho vòng 1 (gen 3 lượt mới đạt; `scripts/tao_anh_ep01.py`).
- Ảnh: `models/anh/mina-affiliate-ep01-truoc/sau.png`, khung đầu `ep01-ivory-satin/anh/d1-khung-dau.png`.
- Kế hoạch 2 clip (~18,1 s): d1 = reel 1,6–11,5 (đi tới máy → xoay 180° → bắt đầu đi xa), có **mẫu nét vẽ thô**
  `anh/mau-d1-1.6-11.5-tho.mp4`; d2 = `@cuoi:1`, **không mẫu**, tả bằng lời (đi xa khoe lưng/vòng 3 → xoay lại → đi tới máy → dừng tạo dáng).
  Bỏ đoạn ngoái đầu lại của reel (10,3–13,5 s) và đoạn vẫy tay chào cuối.
- **Kết quả Muse (cả 2 clip đạt lượt đầu):** d1 có mẫu nét vẽ thô → KHÔNG bị vẽ cape (NEGATIVE cấm cape + RULES nói thẳng
  "nét vẽ là váy KHÁC có cape, bỏ qua toàn bộ quần áo trong mẫu" đã ăn); d2 `@cuoi:1` không mẫu → đúng kịch bản.
  Không clip nào có nhát cắt, không phải cắt đầu clip (mặt ổn định từ khung 0).
- **Điểm mặt:** d1 TB 0,68 (thấp nhất 0,54) ĐẠT · d2 TB 0,44 (3,7–5,8 s xuống 0,32–0,38, do mặt ở xa + mờ chuyển động,
  soi lưới vẫn ra Mina: cằm V, mắt hạnh, khuyên tai) · bản dựng TB 0,59. Theo luật "không quá khắt khe" của Style → nhận.
- **BẢN 1 BỊ CHÊ** (chủ dự án: "đoạn đầu hơi cứng, có cả cảnh bị đi lùi", "video quá thiếu tự nhiên"). Nguyên nhân:
  prompt CAMERA viết "máy lùi theo, GIỮ NGUYÊN khoảng cách và khuôn hình" → Muse giữ nguyên cỡ người → Mina bước tại chỗ
  như trên máy chạy, tay đơ, váy dài che chân nên nhìn như trôi/đi lùi.
- **Sửa (gen lại cả 2 clip, chủ dự án duyệt 2 lượt):**
  · CAMERA: **máy đứng yên một chỗ như trên chân máy**, không lùi, không bám theo, không zoom; "cô thật sự đi qua khung:
    **to dần** khi lại gần, **nhỏ dần** khi đi xa".
  · PHYSICS: "thật sự đi được vài mét, KHÔNG BAO GIỜ bước tại chỗ/không trôi lùi/không lướt không bước", gót chạm đất rõ,
    bàn chân bám đất khi trọng tâm đi qua, tay vung theo chân đối diện, vai–hông xoay ngược chiều, tà váy mở rồi xuôi mỗi sải.
  · NEGATIVE thêm: no walking on the spot / treadmill / moonwalking / sliding / drifting backwards / camera movement / stiff arms.
  · Động tác thật khi đang đi (không phải động tác lấp): d1 vuốt sợi tóc mai ra sau tai ~2,5–3,2 s, chậm 2 bước rồi dừng,
    dồn trọng tâm sang một hông mới xoay; d2 tay lướt tà váy khi đi xa, tà váy quét quanh chân lúc xoay lại, về gần chậm dần
    rồi dừng, một tay chạm hông đổi chân trụ.
- **Kết quả bản 2:** hết đi tại chỗ, cỡ người thay đổi đúng. Mặt d1 TB 0,53 (khung thấp là lúc cụp mắt vuốt tóc) ·
  d2 TB 0,58 ĐẠT · bản dựng 0,57 ĐẠT. Không nhát cắt, không cape, không ngoái đầu.
- **Dựng:** d1 0–9,9 + d2 0,04–10,0, nối **xfade 0,2 s** (chỗ nối khớp gần như trùng khung), 1080×1920 24 fps, nhạc gốc
  loudnorm + fade out 1,2 s, **không chữ**. Tổng 19,67 s.
- **Cắt lần cuối (chủ dự án: "đoạn đi hơi xa không cần thiết", "đầu cuối khá ổn rồi"):** bỏ **10,0–13,0 s** — đoạn đó
  cỡ người gần như không đổi nên 3,5 s chỉ lặp một hình. Giữ nguyên đầu và cuối. Nối: xfade 0,3 s bị **bóng ma**
  (hai vị trí chồng nhau), cắt cứng thì thấy nhảy, **xfade 0,12 s** chỉ mờ đúng 1 khung → dùng cách này.
  **Bản chốt 16,58 s.**
- Chat Muse series: profile-5, `c9315e29-b8a8-4b8b-ab34-12d067daf627` (tạo ở tập này).

## EP02 — Red Tweed (**CHỐT** 2026-12-28 → `dang-mina-affiliate/mina-affiliate-ep02-red-tweed.mp4`, 14,3 s)
Reel `goc/affiliate-goc-02.mp4` (fb-200, 14,0 s, 720×1280): "1 set dự tiệc" quay trong phòng thay đồ có tủ kính
đựng túi/giày; **có chữ tiếng Việt và logo thương hiệu** → phải tô trắng trước khi làm bản nét vẽ.
Nhạc `nhac/nhac-goc-02.m4a` (+ thư viện `fb-200.m4a`).
- **Bỏ đoạn cởi đồ 0–3,0 s của reel; thay bằng đoạn MẶC VÀO** (chủ dự án 2026-12-28: "bỏ đoạn cởi thay bằng đoạn
  mặc từ đồ trong sẵn"): Mina đã mặc sẵn áo ba lỗ nude kín + quần đùi nude, kéo váy đỏ lên — giữ được nhịp "đang
  chuẩn bị" mà không vướng giới hạn kín đáo và không bị bộ lọc Muse chặn.
- **Đồ:** váy tweed đỏ ngắn trên gối, cổ vuông, dây vai bản to, nơ nhỏ giữa ngực, lưng hở · áo khoác tweed đỏ cropped
  viền ngọc trai · găng satin đen dài quá khuỷu · túi hộp trắng nhỏ · cao gót bạc quai mảnh có nơ · tóc búi thấp, khuyên ngọc trai.
  Vòng 1 + vòng 3 theo câu đầy đủ như EP01.
- Ảnh: `models/anh/mina-affiliate-ep02-truoc/sau/set.png`; khung đầu `ep02-red-tweed/anh/d1-khung-dau.png` (đang kéo váy lên)
  và `d2-khung-dau.png` (set hoàn chỉnh). Script `scripts/tao_anh_ep02.py`.
- **Kế hoạch 2 clip, mỗi clip một khung GPT riêng** (reel có nhát cắt giữa bài): d1 = mặc váy → chỉnh thân váy → xoay lưng
  soi gương → xoay lại đeo khuyên tai; d2 = set hoàn chỉnh, khoác áo, tạo dáng các góc, kết. d1 có mẫu nét vẽ thô
  (reel 3,0–12,0 s, đã che chữ/logo), d2 không mẫu.
- **Kết quả Muse: cả 2 clip đạt lượt đầu.** d1 mặt TB 0,63 · d2 TB 0,64 · bản dựng 0,61, không clip nào có nhát cắt,
  không phải cắt đầu clip.
- **Dựng:** d1 0–8,6 + d2 2,8–8,5 (bỏ 2,8 s đầu d2 đứng gần như tĩnh), nối bằng **chớp trắng 0,14 s** —
  crossfade bị chồng hình vì hai cảnh khác trang phục; chớp trắng hợp kiểu video thay đồ. 1080×1920 24 fps,
  nhạc gốc 14,0 s (video 14,3 s nên khớp đúng nhạc, không phải nối nhạc), **không chữ**.
- Chân trần ở d1 (đang mặc đồ) và cao gót ở d2 (đã xong) là chủ ý, không phải lỗi nối.

## EP03 — Two Dresses (CHỐT — `dang-mina-affiliate/mina-affiliate-ep03-olive-cream.mp4`, 14,9 s)

Chốt 2026-12-28. Bản chốt mở màn **ngay ở tư thế kéo khóa** (lưng đã quay sẵn, tay đã ở khóa) — làm bằng cách
cắt bớt đầu bản dựng, KHÔNG gen lại clip.
Reel `goc/affiliate-goc-03.mp4` (fb-159, 16,9 s): **hai bộ váy trong một video**, quay ở hành lang trước cửa gỗ.
Bộ 1 (0–7,8 s) váy lụa olive hai dây viền ren trắng; bộ 2 (8,0–16,9 s) váy satin kem cổ V cài nút, tay bồng, chân xòe.
Nhạc `nhac/nhac-goc-03.m4a` (+ thư viện `fb-159.m4a`).
- **Bỏ 0–1,0 s của reel** — khung cận nửa người soi vòng 1, vướng giới hạn cứng của series.
- Ảnh: `models/anh/mina-affiliate-ep03a-truoc/sau.png` (olive) và `ep03b-truoc/sau.png` (kem);
  khung đầu `ep03-two-dresses/anh/d1-khung-dau.png`, `d2-khung-dau.png`. Script `scripts/tao_anh_ep03.py`.
- **2 clip, mỗi bộ một clip, khung GPT riêng**, nối bằng **chớp trắng** như EP02 (đổi trang phục).
  Không gửi video mẫu (reel có đoạn cận nửa người; động tác đơn giản, tả bằng lời đủ).
- **Cảnh kéo khóa** (chủ dự án chỉ ra từ reel 5,25–5,75 s: "cảnh mẫu có cảnh kéo khóa khá hay đấy"): d1 bản 1 chưa có,
  đã gen lại d1 thêm shot "xoay lưng về máy, đưa tay ra sau kéo khóa từ ngang eo lên giữa hai bả vai". Prompt ghi rõ
  khóa **chỉ đi LÊN**, váy chỉ càng kín + NEGATIVE "no undressing, no unzipping, no zip going down" → không bị chặn.
  Bản 1 giữ ở `video/d1-ban1.mp4` làm dự phòng.
- **Kết quả:** d2 đạt lượt đầu (mặt 0,61). d1 bản 2 mặt TB 0,57 — đoạn 0,8–1,7 s điểm thấp là lúc **cụp mắt nhìn xuống**,
  không phải đổi mặt; từ 6 s trở đi 0,55–0,68. Bản dựng 0,61 ĐẠT.
- **Mở màn bằng cảnh kéo khóa** (chủ dự án: "cảnh kéo khóa là đầu tiên mà"): cắt d1 từ **2,2 s** — vào thẳng cú xoay
  lưng, kéo khóa ở 0,5–3,0 s, tới 3,5 s mới xoay lại lộ mặt. Không tốn lượt gen, chỉ đổi điểm cắt.
- **Dựng:** d1 2,2–9,5 + d2 1,2–9,4, nối **chớp trắng 0,14 s**, 1080×1920 24 fps, nhạc gốc cắt 15,5 s, **không chữ**.
  Tổng **15,5 s**. Bản cũ mở bằng đứng tạo dáng giữ ở `video/ep03-thu-v1.mp4`.

## EP04 — Black Ruffle (CHỐT 2026-12-29, 15,96 s — `dang-mina-affiliate/mina-affiliate-ep04-black-ruffle.mp4`; đã dọn clip + ảnh trung gian)
Reel `goc/affiliate-goc-04.mp4` (fb-233, 15,1 s, 720×1280, một cảnh liền): nhảy vui tại chỗ, váy đen xếp tầng. Nhạc `nhac/nhac-goc-04.m4a`.
2 clip: d1 = reel 0–9,6 (khung GPT) · d2 `@cuoi:1` = reel 9,6–15,1. Không chữ. Máy đứng yên, đứng xa hơn reel để tay không văng khỏi khung.
Đồ kín hơn reel: cổ V có lót, thân váy dày, quần trong. Ảnh `models/anh/mina-affiliate-ep04-truoc/sau.png`, khung `ep04-black-ruffle/anh/d1-khung-dau.png`.
- Muse 2/2 đạt lượt đầu, mặt d1 0,63 · d2 0,58 · bản dựng 0,62. Mẫu nét vẽ thô đã che mặt người mẫu.
- Khung đầu: gửi kèm khung màu của reel làm ảnh tư thế → GPT chép luôn váy + dáng người mẫu; bỏ ảnh đó, tả tư thế bằng lời thì đúng.
- Dựng `scripts/dung_ep04.py`: d2 lặp cú nghiêng + cú đá → cắt 41 và 31 khung (đúng 4 và 3 nhịp nhạc); chỗ cắt nắn hình bằng optical flow 5 khung, không bóng ma như xfade. Nhạc kéo chậm 4 %.

## EP05 — Red Varsity (plan duyệt 2026-12-29; ảnh mẫu + khung đầu CHỜ DUYỆT)
Reel `goc/affiliate-goc-05.mp4` (fb-207, 11,6 s, 720×1280, 30 fps). Nhạc `nhac/nhac-goc-05.m4a`. **Tập đầu áp luật chân dài.**
Đồ: áo sơ mi bóng chày đỏ tay ngắn (trơn, không chữ) khoác ngoài + jumpsuit short đen vải dày trơn, cổ yếm kín, lưng có vải; cao gót nude.
Không làm ren lộ da / cổ xẻ sâu như reel. Áo đỏ khoác hờ vai rồi vung quanh người, nhịp thời trang, không diễn kiểu cởi đồ.
Nhịp: 0–1,5 chống hông rồi bước tới · 1,5–4 đi tới, áo bay · 4–6 áo trượt khuỷu tay, dừng chân rộng · 6–8,5 xoay một vòng, tóc bay ·
8,5–11,5 bắt chéo chân, vung áo một vòng, vắt áo lên vai, nhìn máy. Bối cảnh: hiên nhà cột vàng nhạt, lan can trắng, cây xanh; bỏ đồ Giáng Sinh.
2 clip: d1 = reel 0–6 (khung GPT) · d2 `@cuoi:1` = reel 6–11,6. Không chữ.

- Khung đầu: máy lùi ~8 m; khung GPT chân 52 % → kéo thêm trên khung (vùng đùi–cổ chân ×1,14, cắt bớt mép trên) lên 54 %. Ảnh mẫu kéo ×1,4 vì bản GPT chỉ ~48 %.
- Bộ jumpsuit cổ yếm có đai bị chê (vòng 1 phẳng, đồ không ổn) → bỏ. Làm 2 kiểu mới `models/anh/mina-affiliate-ep05a/b-truoc-goc.png` (a: ren có lót kín · b: satin corset), chủ dự án chọn **A** 2026-12-29. Ảnh mẫu `mina-affiliate-ep05a-truoc/sau.png`, khung `ep05-red-varsity/anh/d1-khung-dau.png` (chân kéo lên ~54 %) — CHỜ DUYỆT chạy Muse.
