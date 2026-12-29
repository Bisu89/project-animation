# Xem clip, chọn đoạn sạch, dựng, render

## 1. Xem từng clip (đừng chỉ tin QA GPT)
- Lưới 1–2 khung/giây: `python .claude/skills/muse-video/mau/luoi_khung.py clip.mp4 out.png --fps 1 --rong 160 --cot 10`.
- Dò **Muse tự cắt cảnh**:
  ```
  ffmpeg -i clip.mp4 -vf "select='gt(scene,0.18)',showinfo" -f null - 2>&1 | grep pts_time
  ```
- Dò **đứng hình ở đầu clip** (thường 0,2–0,4 s, có khi tới 1 s):
  ```
  ffmpeg -i clip.mp4 -vf "freezedetect=n=0.003:d=0.15" -t 1.5 -f null -
  ```
- Ghi lại mốc vật tự hiện, đổi dáng, găng mất, máy trôi, đứng không. **Cắt trước mốc đó.**
- Ghi điểm vào/ra vào **một file quyết định cắt riêng** (ví dụ `edit_decisions.json` hoặc `ghep-v2.csv`). Không sửa CSV gốc dùng để gen.
- Thiếu đoạn sạch thì **rút shot đó và cân sang shot hay đoạn chưa sản xuất**. Không kéo khung đứng, không làm chậm quá 1,5×.
- Muse tự đổi góc giữa clip: phần sau mốc đổi có thể dùng như một góc máy mới, nối bằng cắt thẳng.
- **Ghép đoạn sạch từ nhiều lượt gen** (Mack & Bucky tập 05: 3/3 clip trượt QA cả 2 lượt): `ghep-v2.csv` trỏ được
  từng hàng vào `clipN.mp4.lan1.mp4` hoặc `clipN.mp4`, lấy nửa đầu lượt 1 + nửa sau lượt 2, nối bằng `mo_dai` (hai
  lượt lệch tư thế). Khi dọn: đổi tên bản đang dùng (`clipN-ban1.mp4`) và sửa CSV, đừng xóa nhầm.
- Hoạt hình: Muse tự cắt sang **cận hơn** ở 3/6 clip tập 05 — thường lại là cảnh đẹp nhất (cận hai cái đầu = thumbnail).
- **Thêm đoạn rồi thì xem lại cả tập**: hai đoạn cùng nội dung đứng liền nhau (tập 05: hai cận Bucky nhai, 8 s) →
  cắt `cat_tu` phần lặp. Tập 05 từ 37 s còn 32,6 s.

## 1b. Giữ nhiều giây, bỏ đoạn lỗi (chuẩn từ 2026-11-18, đi cùng SHOTS chuỗi 10 s ở `prompt.md` §2)
- Kế hoạch: **ít clip, mỗi clip giữ 6–7 s ở tốc độ thật** (`che_do=cat`, 24 fps gốc, không tăng tốc nên không giật).
  Reel 7 clip ≈ 35–40 s.
- Xem clip (lưới khung + `scene` + `freezedetect` ở §1), đánh dấu từng đoạn lỗi. Chọn **cửa sổ liền sạch nhất** rồi
  đặt `cat_tu` (chế độ `cat` lấy từ `cat_tu` đủ `dung_giay` giây). Không cần lấy từ 0 s.
- **Lỗi nằm giữa clip** (vật tự hiện ở 4–5 s, phần sau lại sạch): tách thành **2 dòng cùng `luu_tai`** trong
  `ghep-v2.csv`, dòng 1 `cat_tu/cat_den` trước lỗi, dòng 2 `cat_tu` sau lỗi, nối `mo_dai` (người xem đọc là "một lúc
  sau"). Chỉ làm khi trạng thái hai bên lệch nhỏ; nhân vật đổi mặt thì không cứu được.
- Cửa sổ sạch < 4 s thì rút `dung_giay` của clip đó, **không** kéo chậm hay lặp khung. Hụt nhiều thì gen lại clip đó.
- `dung_giay` là số giây giữ trước khi trừ phần hòa; mỗi chỗ `mo` ăn 0,25 s, `mo_dai` 0,5 s của clip trước.
- **Kết quả thử lần đầu (Elise DIY tập 17, 2026-11-18)** — giây sạch thật trên 10 s:
  | Loại clip | Sạch | Ghi chú |
  |---|---|---|
  | Cảnh rộng, một dụng cụ, việc có hình rõ (cắt chai bằng kéo) | 7,5 s | tốt nhất, chuỗi chạy đúng thứ tự |
  | Cận tay, vật đổi trạng thái liên tục (sơn lan trong chai) | 6,5 s | rất "đã mắt" |
  | **Mực chất lỏng dâng trong khuôn đứng yên** (đổ resin quanh ống lõi) | 6,5 s | Muse làm mực dâng đều cả 10 s, vật không đổi dáng; chỉ lệch chỗ dòng đổ rơi (vào ống) ở cuối. Ý của chủ dự án — ưu tiên kiểu này cho bước "biến đổi" |
  | Cận tô/quét chi tiết (quét vàng một đai) | 4,3 s | sau đó đai tự xong cả loạt |
  | Cắm vật nhỏ lặp lại (hoa) | 3 s | dù đếm "never more than six", hoa vẫn tự nhân lên ở ~3 s |
  | Đi keo trong (gờ trong suốt) | ~3,5 s | Muse vẽ sẵn cả đường keo từ đầu; vật trong suốt không thấy tiến triển |
  Nghĩa là: chuỗi 10 s đáng dùng cho việc **một dụng cụ, thay đổi to và rõ**; vật nhỏ lặp lại vẫn chỉ được 3 s.
- **Máy chuyển động trong cảnh không người** (đẩy vào "5 %", lia vòng 60°): Muse đều làm thành **đẩy vào mạnh**, tới cuối
  cắt mất hoa. Cứu cảnh kết: lấy 0–5 s rồi **phát ngược** (`ffmpeg -t 5 -i clip.mp4 -vf reverse` — `-t` phải đặt TRƯỚC
  `-i`, đặt sau thì đảo cả 10 s rồi mới cắt) → thành máy lùi ra, kết đúng khung toàn thành phẩm; giữ tiếng phát xuôi.

## 2. Chuyển cảnh (bảng chuẩn cho mọi series — skill riêng chỉ ghi phần khác)

### 2.1 Giá trị cột `chuyen_canh` (`muse-auto/ghep.py`, nối TỪ clip trước VÀO clip này)
| Giá trị | Hiệu ứng | Ghi chú |
|---|---|---|
| `mo` | hòa 0,25 s (hình + tiếng `acrossfade`) | mặc định cho chỗ nối liền |
| `mo_dai` | hòa 0,5 s | nhảy thời gian, đổi cỡ cảnh, che chỗ cắt sớm |
| `cat` | chồng 1 khung (coi như cắt thẳng) | chỉ dùng cho match-cut ([noi-clip.md](noi-clip.md) §1c) hoặc đổi góc thật sự |
| `trang` / `den` | lóe trắng / mờ qua đen 0,4 s | reel: tránh — lóe trắng ở Elise DIY tập 14 trông như lỗi |
| `kieu:giay` hoặc số giây | kiểu xfade tùy chọn | ví dụ `fade:2` cho trước/sau |
Ô trống thì dùng `--xfade` (mặc định 0,2 s).

### 2.2 Chọn chuyển cảnh theo chỗ nối
| Chỗ nối | Reel dọc ngắn | Phim dài 16:9 |
|---|---|---|
| Hai clip cùng một cảnh, cùng khung hình, hành động chạy liền | `mo` | `mo` |
| Sang shot hoặc góc khác, cùng lúc | `mo` | **Cắt thẳng**, tốt nhất theo động tác |
| Nhảy thời gian / trạng thái lệch nhẹ giữa hai clip | `mo_dai` | Hòa 0,5–1 s hoặc cắt sang cỡ cảnh khác hẳn |
| Cùng tư thế, đổi trang phục/trạng thái (match-cut) | `cat` | `cat` |
| Vào cảnh thành phẩm / lia vòng kết | `mo_dai` | Hòa 0,5–1 s |
| Đổi ngày hoặc chương | — | Mờ qua đen 0,5 s kèm chữ |
| Trước/sau cùng khung hình | — | Hòa khoảng 2 s |

### 2.3 Luật
- Muse không bao giờ dừng đúng khung cuối, nên hai clip cùng khung hình mà cắt cứng thì sẽ giật.
- Phim dài mà hòa ở mọi chỗ thì trông như slideshow. Tránh cắt nhảy, tức hai shot liền nhau cùng góc và cùng cỡ cảnh.
- Phần hòa phải lấy **đuôi dư của clip trước** (Muse tạo 10 s, chỉ dùng khoảng 6 s), nhờ vậy tổng thời lượng không đổi.
- **`mo_dai` giấu được lệch trạng thái nhỏ** bằng cách cho người xem đọc thành "một lúc sau" (Mack & Bucky tập 01:
  clip 1 kết mặt đỏ, clip 2 mặt hết đỏ). **Không giấu được nhân vật đổi mặt/đổi loài** (tập 02: hòa 0,5 s vẫn lộ) —
  gen lại clip đó với khối CHARACTER, đừng tăng độ dài hòa.
- **Clip sau diễn lại đoạn cuối của clip trước** (bước vào khung lần nữa): đặt `cat_tu` qua đoạn lặp (thường
  0,4–0,7 s) rồi mới `mo`. Hòa đè lên đoạn lặp thì người xem thấy "bóng ma" hai con cùng lúc.
- **Hành động đang chạy dở ở cuối clip trước** (đang kéo, đang rượt) là chỗ nối đẹp nhất: giữ trọn đuôi, `mo`
  0,25 s, clip sau mở ngay giữa hành động đó (tập 02 → màn rượt, tập 04 → kéo van).
- Tiếng hòa cùng độ dài với hình. Clip chênh âm lượng lớn thì chuẩn hóa từng clip trước (§4), không thì chỗ nối
  nghe như "mất tiếng" dù hình mượt.

## 3. Render: GIỮ 24 FPS (bài học 2026-11-11)
- Clip Muse là **24 fps** (ngang 1248×704, dọc 704×1248). **Đổi sang 30 fps sẽ lặp 1 trong mỗi 5 khung, làm phim giật đều.** Chủ dự án đã bắt lỗi này.
- Dựng bằng **ffmpeg** ở 24 fps:
  - mỗi clip: `trim` đúng khung, `scale=W:H:flags=lanczos`, `setsar=1`;
  - nối bằng `xfade` (hòa), hoặc `xfade` 1 khung (coi như cắt);
  - dựng từng đoạn rồi nối `-c copy` để tiết kiệm RAM.
- **Tăng tốc: chỉ dùng hệ số "chẵn khung"** (bài học 2026-11-12, Elise Style EP01, chủ dự án bắt lỗi giật).
  Tăng tốc theo hệ số bất kỳ rồi ép về 24 fps sẽ **vứt khung ở những khoảng không đều** → giật rõ hơn cả lỗi 30 fps ở trên.
  Ví dụ 1,55× = 37,2 fps bị lấy mẫu xuống 24 fps. Cách đúng: đổi `setpts` sao cho 24 fps thành đúng một fps chuẩn,
  **mọi khung gốc dùng đúng một lần**, xuất ở fps đó, và **không thêm bộ lọc `fps=`** sau `setpts`:

  | Hệ số | fps xuất | 10 s clip còn |
  |---|---|---|
  | 1× | 24 | 10 s |
  | **1,25×** | **30** | 8 s |
  | 2× | 48 | 5 s |
  | 2,5× | 60 | 4 s |

  Mọi đoạn trong cùng một video phải chung một hệ số (trộn đoạn 1× với đoạn 1,25× thì đoạn 1× phải lấy mẫu lên 30 fps → giật lại).
  **Ngoại lệ đã dùng: trộn 1× với 2× ở 48 fps** (Elise Garden EP33, 2026-11-16). Đoạn 2× dùng mỗi khung gốc một lần
  (`setpts=N/(48*TB)`), đoạn 1× nhân đôi mỗi khung (`setpts=N/(24*TB),fps=48`). 24→48 là bội số nguyên nên đều, không
  giật như 24→30. Hợp khi cảnh tay/timelapse cần tua (Muse trải hành động ra hết 10 s, tua 2× mới lấy được gần trọn
  clip) còn cảnh có mặt người giữ tốc độ thật. Mẫu: `.claude/skills/muse-video/mau/dung_tap33.py`.
  **`ghep.py` chế độ `tang_toc` vẫn tăng tốc theo hệ số bất kỳ** (khớp `dung_giay`) rồi giữ 24 fps → có lỗi này.
  Timelapse tăng tốc mạnh (3×+) ít lộ; cảnh người chuyển động tăng 1,2–1,8× thì lộ rõ. Cần mượt thì dựng bằng script riêng theo bảng trên.
- **Không** đưa clip Muse vào Remotion `OffthreadVideo`/`Html5Video` ở 30 fps. Máy ít RAM thì `OffthreadVideo` báo lỗi "No frame found at position", còn `Html5Video` lặp khung.
- ffmpeg mới: `-filter_complex_script` đã bỏ, dùng `-/filter_complex <file>`.
- Script mẫu:
  - phim dài: `.claude/skills/muse-video/mau/render_ffmpeg.py` (dựng theo SQ, hòa trong slot, hạ tiếng khi có lời dẫn, chữ đè `drawtext`, chuẩn hóa loudnorm);
  - reel: `muse-auto/ghep.py` (cột `cat_tu`, `cat_den`, `chuyen_canh`). Đã sửa 2026-11-11: giữ fps gốc của clip
    đầu (trước đó ép 30 fps nên giật) và chạy loudnorm ở đầu ra.

## 3b. Zoom chậm (Ken Burns): dùng `perspective`, KHÔNG dùng `zoompan` (bài học 2026-11-23)

`zoompan` **làm tròn toạ độ cắt về số nguyên pixel mỗi khung**. Zoom chậm vì thế bị nhích từng bước nhỏ —
trên màn hình thấy là **rung nhẹ**, rõ nhất ở cạnh tương phản cao (khung cửa sổ, mép lò sưởi, nan cửa).
Đo trên series nhạc Giáng sinh: clip Muse gốc rung 0,01 px, qua `zoompan` thành 0,13 px (gấp 13 lần).
Phóng to ảnh trước khi `zoompan` chỉ giảm một nửa mỗi lần gấp đôi — không chữa được gốc.

Dùng `perspective` thay thế: nó lấy mẫu **dưới pixel**, đo lại được 0,01 px, bằng đúng clip gốc.

```
m = ((1-1/(1+<zoom-1>*min(on/<N-1>,1)))/2)      # lề hai bên của khung nguồn
perspective=x0='W*m':y0='H*m':x1='W*(1-m)':y1='H*m':x2='W*m':y2='H*(1-m)':x3='W*(1-m)':y3='H*(1-m)':interpolation=cubic:sense=source:eval=frame
```

Bản chạy được: `content/christmas-music/tools/loop_canh.py`.

**Cách kiểm tra rung** (đừng chỉ nhìn bằng mắt): đo dịch chuyển khung bằng phase correlation, tách phần
thấp tần (máy di chuyển thật) khỏi phần cao tần (rung). Chỉ cần `numpy`, không cần OpenCV. Clip Muse đứng
yên đạt chuẩn là **rung trung bình ≤ 0,02 px**; từ 0,1 px trở lên là mắt thấy.

**Cảnh có máy di chuyển thật thì số đo vô nghĩa** — chuyển động thật lọt vào phần dư. Chỉ đo cảnh máy tĩnh.

## 4. Âm thanh
- Tiếng gốc Muse mờ vào và ra khoảng 0,08 s ở mép mỗi clip.
- Có lời dẫn thì hạ tiếng nền: `sidechaincompress` với lời dẫn làm tín hiệu điều khiển.
- Chuẩn hóa: `loudnorm=I=-16:TP=-1.5:LRA=11`. Clip Muse chênh âm lượng nhiều, chưa chuẩn hóa thì LRA lên tới 26 LU.
- **Chuẩn hóa ở đầu ra không cứu được chênh lệch GIỮA các clip** (Mack & Bucky tập 01: clip yên tĩnh thấp hơn clip
  ồn 9,6 LU → nghe như mất tiếng giữa video). Phải chuẩn hóa từng clip về −18 LUFS trước khi ghép, rồi mới
  loudnorm toàn bài. Mẫu: `content/mack-bucky/scripts/dung_tap.py`.
- Lời dẫn đọc qua vibi.pro (`scripts/vibi_tts.py`, key trong `.env`). **Không lồng giọng tạm.**
- Nhạc chỉ dùng khi có quyền sử dụng rõ ràng.

## 5. Kiểm trước khi giao
```
ffprobe out.mp4                                                   # khung hình, fps, thời lượng
ffmpeg -ss 5 -t 20 -i out.mp4 -vf mpdecimate,showinfo -an -f null - # số khung giữ lại ≈ fps×20 (không lặp khung)
# Có đoạn tăng tốc: hệ số phải nằm trong bảng ở §3, ffprobe ra đúng fps của bảng (24/30/48/60)
ffmpeg -i out.mp4 -af ebur128 -f null -                           # I ≈ -16..-19 LUFS, LRA thấp
ffmpeg -i out.mp4 -vf blackdetect=d=0.2:pix_th=0.08 -an -f null - # khung đen ngoài ý muốn
```
Rồi xem lưới khung của cả video. **Nói rõ đã kiểm bằng cách nào**, ví dụ đo máy hay nghe bằng tai, và nói thẳng lỗi còn lại.
