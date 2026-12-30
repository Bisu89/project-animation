# Viết prompt: ảnh khung (GPT) và video (Muse)

Prompt viết bằng tiếng Anh. Nên viết bằng script sinh từ dữ liệu, các khối dùng chung đặt thành hằng số. Không sửa CSV bằng tay.

## 1. Ảnh khung (GPT, `gpt_anh.py`)
- **Gửi kèm** (`gui_kem`): ảnh nhân vật **trực diện** (không gửi model sheet nhiều góc vì bộ lọc hay chặn) và **ảnh của clip trước hoặc ảnh nền** để khóa phòng, sàn và góc máy.
  Chỉ ghi "cùng phòng" bằng lời thì không đủ, phải có ảnh mẫu kèm theo.
- **Khóa máy** (bắt buộc từ khung thứ 2 trở đi): "Keep exactly the camera position, distance and framing of the SECOND reference: … keep exactly the same size and position in the frame." Thiếu câu này GPT hay lùi máy ra xa.
- **Khóa hình vật** có dáng riêng: "has exactly the shape, proportions and size of … in the reference". Thiếu câu này mỗi khung ra một dáng.
- **Nhiều trạng thái của cùng một bối cảnh:** gen **thành phẩm trước**, rồi lùi ngược về trước bằng "Recreate exactly… Only change: …". Kiến trúc và góc máy giữ ổn định hơn nhiều so với gen xuôi.
- Tiến độ tả bằng vị trí ("only the left third is covered"), không ghi phần trăm. Nhảy thời gian thì mở câu bằng "Later: …" và nói rõ thứ gì đã xong, thứ gì đã cất đi.
- Da: "natural realistic skin texture with fine pores, no airbrushing". Không dùng "smooth skin".
- **Bộ lọc OpenAI** (hay chặn khi nhân vật mặc quần short, váy ngắn):
  - không tả cúi người, ngồi xổm hay quỳ **chính diện**; quay ngang hông, hoặc cận chỉ thấy tay và đồ vật;
  - thêm "She does not bend over", "modest, wholesome family-friendly look".
- GPT hay **tự thêm tay áo len, áo khoác, ba lô** và **đổi màu găng tay**, nên ghi rõ "bare forearms, no sleeves", "no backpack", màu găng.
- Không bắt AI vẽ chữ: nhãn, bao bì quay nghiêng hoặc ghi "no letters"; chữ thật thêm lúc dựng.

## 2. Video Muse: cấu trúc chia mục (chuẩn từ 2026-11-10)
Học từ khoảng 200 prompt Muse thật. Viết theo các mục, không viết một đoạn văn dài:
```
CHARACTER: <khối nhân vật khóa cứng: tóc, mặt, thân hình, da, trang phục, găng/tay trần — không đổi trong cả tập>
SCENE: <bối cảnh như khung đầu (và khung cuối), giữ mọi vật đúng cỡ, màu, vị trí>
LIGHT: <ánh sáng + "the light does not change during the shot">
CAMERA: Fixed camera, exactly the framing of the start frame, no zoom, no pan, no tilt. One continuous shot, no internal cut.
SHOTS (in this order, filling the whole clip):
  1) <động tác 1>;  2) <động tác 2>;  3) <động tác 3>;  4) <động tác cuối, vẫn đang làm>, as in the end frame.
PHYSICS: <vật đổi trạng thái chỉ ở chỗ tay/dụng cụ chạm; vật đã xong không đổi; vật không đổi dáng/cỡ>
EXPRESSION: <biểu cảm, tách riêng khỏi chuyển động>
RULES: The actions follow one another without pause and fill the whole 10 seconds; the last action is still going on
in the final frame. Every object that moves is moved by her/his own hands. Never stands idle, waits or sways.
STYLE: Photorealistic real live-action footage, natural real-time speed, <khung 16:9 / 9:16>, natural colours.
AUDIO: <âm thanh cụ thể của hành động>; hoặc ghi thẳng "no music, no speech" nếu cần im.
NEGATIVE: <khối chuẩn bên dưới + lỗi riêng của cảnh>
Duration: 10 seconds.
```

### SHOTS: giao Muse một chuỗi động tác lấp đủ 10 s (chuẩn từ 2026-11-18, chủ dự án yêu cầu)
Muse luôn trải hành động ra hết 10 s và không nghe mốc giây (`loi.md`). Vì vậy thay vì viết một hành động ngắn rồi
"giữ yên/làm tiếp, không có gì mới" (3–6 s chết phải vứt), **giao hẳn 3–4 động tác nối nhau** của cùng một việc:
- SHOTS là danh sách đánh số theo thứ tự, **không ghi mốc giây**. Mỗi động tác có tiến triển nhìn thấy được
  (rạch → cắt vòng → nhấc ra → bỏ thùng).
- Động tác cuối khớp khung cuối và **vẫn đang làm** ở khung cuối. Không có câu "hold", "keeps working, nothing new".
- Vẫn **một việc một clip**: chuỗi là các nhịp của một việc, không nhồi hai bước làm khác nhau (cắt chai + sơn).
- Vật nhỏ lặp lại: chuỗi đếm từng cái ("the second and third lily, one at a time … never more than six").
- Thêm mục `PHYSICS` khóa cách vật đổi trạng thái (sơn chỉ lan nơi chảy tới, keo chỉ hiện dưới đầu súng).
- Khi dựng giữ **6–7 s ở tốc độ thật** (chọn cửa sổ sạch nhất), bỏ đoạn lỗi: [dung-render.md](dung-render.md) §1b.
Mẫu: `.claude/skills/muse-video/mau/tao_gen_tap17.py`.

### Khối NEGATIVE chuẩn (thêm vào mọi prompt video)
```
no facial drift or identity change between frames, no change of hairstyle or outfit, no body proportion change,
no extra or malformed fingers, no extra limbs, no clothing deformation, no tool changing shape, colour or size,
no objects appearing, multiplying or vanishing by themselves, no second person, no camera movement unless stated,
no internal cut, no slow motion, no text, no watermark, no logo
```
Thêm theo cảnh:
- đồ vật nhỏ lặp lại (hạt, đá, móc): "appears only where her fingers place it";
- đất, cỏ, cây: "no soil/plants growing or moving by themselves";
- thăng bằng, đứng một chân: "his left foot never lifts, slides or teleports";
- găng tay: "no gloves appearing or disappearing".

Mẫu tool tự đổi prompt cũ sang dạng chia mục: `.claude/skills/muse-video/mau/muse_prompt.py`.

## 2b. Hoạt hình 3D và cảnh có nhiều nhân vật (rút từ Mack & Bucky tập 01–04)
Cấu trúc chia mục giữ nguyên; khác ở mấy điểm:
- **STYLE** đổi thành: "Stylized 3D cartoon feature-film look (Pixar/Illumination), soft fur shading, saturated
  natural colours, vertical 9:16". Không để lọt chữ "photorealistic / live-action" từ mẫu người thật.
- **Mỗi nhân vật một khối `CHARACTER A / B`**, kể cả nhân vật chỉ đứng xem. Mack ở tập 01–03 chỉ được gọi tên,
  còn Bucky được tả kỹ → Bucky giữ hình, Mack trôi sang chồn hôi / lửng châu Âu, có khi trôi ngay trong một clip.
- **Câu chặn trôi loài** cho con vật dễ lẫn: "he is a honey badger, never a skunk, never a raccoon". Muse trôi về
  con vật **phổ biến hơn** có cùng bảng màu.
- **Khóa nét nhận diện** bằng một câu đo được: "two oversized upper front teeth with a small gap… keep exactly the
  same shape, size and spacing in every shot". Nét đặc trưng là thứ người xem nhận ra đầu tiên khi trôi.
- **Hai nhân vật thì lần lượt:** mỗi mốc SHOTS chỉ một con làm việc mới, con kia phản ứng (nhìn, cười). Hai con cùng
  làm hai việc mới trong một mốc thì một trong hai việc sẽ mất hoặc lẫn sang con kia.
- **Hiệu ứng hoạt hình chỉ một nguồn:** "only the zebra breathes fire", "it plucks that exact chili". Không ghi
  thì Muse cho cả hai cùng phun, hoặc ớt tự mọc thêm.
- **Mốc cuối phải còn chuyển động** ("keeps laughing, shoulders bouncing, to the last frame"), không viết
  "hold … to the end" — đó là 3–4 s chết phải cắt bỏ.
- **Clip sau mở ở tư thế đã đứng sẵn** ("is already standing beside Mack… does not walk in"). Không ghi thì Muse
  diễn lại đoạn bước vào khung mà clip trước vừa chiếu → phải cắt 0,4–0,7 s đầu.
- **Vật bơm hơi / bóng bay không xẹp được.** Muse giữ nguyên thể tích (tập 04: hơi xì ào ào mà thân vịt vẫn căng).
  Muốn xẹp thì khung cuối phải là đống cao su xẹp hẳn, hoặc đổi sang chọc nổ.
- **Tận dụng điểm yếu làm gag:** vật nhỏ tự nhân lên hàng loạt là lỗi ở cảnh người thật, nhưng là gag hợp lệ ở
  hoạt hình (bỏng ngô trào, bọt xà phòng tràn) — viết hẳn vào SHOTS để nó thành ý đồ.
- **Mặt in phẳng (avatar khối, mặt vẽ decal) bị Muse biến thành biểu cảm thật** (Blocky Rules tập 01, 2026-12-01):
  nhân vật đầu khối mặt in "hai mắt + nụ cười" méo thành mặt cau có, há miệng từ giây ~5 ở mọi clip. Khóa bằng một
  câu tả **chất liệu**, không chỉ tả hình: "His face is a FLAT PAINTED DECAL on the front of the box head … it
  never frowns, never opens, never shows teeth", kèm NEGATIVE "the printed face never frowns or opens its mouth".
  Sau khi thêm, mặt giữ đúng tới ~7,5 s thay vì ~5 s.
- **Chuỗi nhiều cửa/cánh giống nhau mở lần lượt là bất khả** (Blocky Rules tập 01): "sáu cánh cửa bật mở thành đợt
  sóng từ xa về gần" trượt QA cả hai lượt (cửa sai màu, chỉ cửa sát nhân vật mở). Hạ xuống **hai cánh, tả riêng từng
  cánh** (vị trí, tường nào, thứ tự) thì ra được. Cùng nhóm lỗi với "vật nhỏ lặp lại" ở §2.

- Khối khóa cứng của một series hoạt hình đặt ở một file riêng (`content/mack-bucky/PROMPT.md`), dán nguyên vào mọi
  prompt. Chế độ B (chủ dự án tự gen): đưa cho chủ dự án **prompt hoàn chỉnh đã ghép khối**, không đưa từng mảnh.

- **Ảnh tham chiếu nhân vật phải là ảnh mẫu sạch, không phải khung cắt từ video** (Mack & Bucky tập 05, 07,
  2026-11-19). Khung cắt 704×1248, nhân vật nghiêng, cầm đồ, nền rối → dù gửi kèm cả 6 clip, Mack vẫn trôi sang lửng
  châu Âu/gấu trúc. Gen bằng GPT từ khung đó: **một ảnh chính diện toàn thân, nền trơn xám ấm, ánh sáng studio đều**
  (gửi Muse) + **một bảng 4 góc** (chính diện, ¾, nghiêng, cận mặt — chỉ để duyệt, không gửi Muse vì Muse hiểu thành
  nhiều con). Ghi rõ cái "không phải" bằng đặc điểm nhìn thấy được ("NOT a panda: no round black eye patches").
  Kết quả: 2/2 clip đầu tiên dùng ảnh mới đạt QA lượt 1, mặt đúng mẫu. Mẫu: `content/mack-bucky/models/gen-anh.csv`.

- **Muse có "mặt riêng" cho nhân vật thì theo mặt đó** (Mack & Bucky tập 08, chủ dự án chốt 2026-11-19): dù gửi ảnh mẫu
  sạch, Muse vẫn đổi mặt Mack sau ~2 s sang một kiểu cố định (mõm + má dưới trắng) ở mọi clip tập 05/07/08. Cách xử lý:
  trích khung Muse đó → GPT vẽ lại ảnh mẫu theo đúng mặt ấy → sửa khối CHARACTER. Sau đó hết cú đổi mặt đầu clip.
- **GPT ảnh khung: ảnh mẫu nhân vật phải đứng ĐẦU danh sách `gui_kem`** và prompt ghi "exactly like the FIRST reference";
  để ảnh bối cảnh đứng đầu thì GPT kéo mặt về con vật thật ngoài đời (tập 08 lần 1).
- **Câu phủ định trong CHARACTER làm QA GPT chấm nhầm**: câu "never round patches around the eyes" khiến QA thấy dải mặt
  nạ nào cũng gọi là "gấu trúc" → trượt oan 2 lượt/clip. Tả cái **có**, đừng tả cái "không phải" bằng chính đặc điểm
  dễ lẫn.

## 3. Tiêu đề prompt kèm theo của muse_auto
`muse_auto` tự thêm `video_spec` từ `muse-chat.json` (khung, thời lượng, tốc độ). Video ngang 16:9 phải ghi rõ trong `video_spec`; nếu để trống, tool mặc định dọc 9:16.
