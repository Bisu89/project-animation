# Lỗi Muse/GPT hay gặp: phòng và cứu

Mỗi dòng: lỗi → cách phòng khi viết prompt hoặc ảnh → cách cứu khi dựng. Bản chi tiết theo từng tập Elise: `.claude/skills/muse-video/mau/loi-chi-tiet-elise.md`.

## Muse (video)
| Lỗi | Phòng | Cứu |
|---|---|---|
| Vật nhỏ tự hiện hàng loạt (hạt, đá, dây, gói hạt) | Quay cận tay, mỗi clip 2–3 vật; "appears only where her fingers place it" | Cắt trước mốc (thường giây 5–7) |
| Vật tự biến mất (gói hạt, thước dây, dụng cụ) | NEGATIVE "no objects vanishing"; vật nằm xa tay ít bị hơn | Lấy đoạn trước khi biến |
| Dụng cụ đổi dáng hoặc màu (khoan đổi màu, khung thành tấm ván, máy cắt cỏ đẩy tay thành máy xăng) | Tả dáng và màu dụng cụ trong CHARACTER/SCENE; NEGATIVE "no tool changing shape" | Lấy đoạn đầu; hỏng ngay từ đầu clip thì gen lại, khung hình chỉ có đúng vật đó |
| Mặt hay trang phục trôi, găng tay mất, tay áo mọc ra | Khối CHARACTER khóa cứng; ảnh tham chiếu trực diện | Cắt; trôi giữa nhiều clip thì giảm số điểm nối |
| Bề mặt đổi đồng loạt (đất tự phẳng, cỏ mọc trên đất trống) | "only the soil under the rake changes" | Cắt trước mốc |
| Muse tự cắt cảnh hoặc đổi góc giữa clip, QA không bắt | "One continuous shot, no internal cut" | Dò `scene>0.18`; dùng phần sau như một góc mới, nối bằng cắt thẳng |
| Đứng hình ở đầu clip 0,2–1 s | — | `freezedetect`, đặt điểm vào sau mốc đó |
| Đứng không, đung đưa ở cuối clip | Khung cuối là lúc còn làm; "never stands idle or sways" | Cắt đuôi |
| Kéo máy vào cận mặt, máy trôi | "Fixed camera, no zoom, no pan" | Cắt; cảnh cần thấy đồ thì quay cận đồ |
| Đi tới lui, đổi hướng | SHOTS theo giây, nói rõ một hướng đi | Lấy đoạn đi một mạch |
| Lặp lại hành động thay vì chuyển sang việc khác | Khung đầu là tư thế tĩnh, không phải đang giữa hành động | — |
| Người lạ xuất hiện | "Only this one woman/man is ever in the scene" | Cắt |
| **Vật rắn nhỏ tự phình to khi tay xoay hoặc nâng nó lên gần máy** (Garden EP28, 2026-11-11: quả bí mini thành gần kín bàn tay ở giây 3,5; QA GPT cho qua ở một clip khác cùng lỗi) | **Bỏ động tác xoay/nâng**: tay chỉ chạm rồi rời khỏi khung, vật nằm yên tại chỗ. Thêm NEGATIVE "is a rigid solid object… never grows, swells or changes size relative to the hand, and is NEVER lifted or brought closer to the camera" | Lấy đoạn trước mốc phình (thường 3–5 s). Thêm câu FIX suông thì vô ích — phải đổi cách quay |
| **Muse vẽ chữ nhảm lên bao bì, nhãn, gói giấy** dù ảnh khung đã khóa là gói trơn (Garden EP28, 2026-11-11) | Để bao bì **ra ngoài khung** hẳn, đừng chỉ ghi "no letters"; NEGATIVE thêm "no packet, label, paper, writing, letters or printed text ever appears" | Gen lại ảnh khung không có vật đó rồi gen lại clip |
| **Muse bỏ qua mốc giây trong SHOTS, luôn trải đều hành động ra hết 10 s** (Elise Style EP01, 2026-11-12: viết "xong việc ở 3,8 s, giữ tư thế từ 4,8 s", cả 4/4 clip đều xoay tới 6–7 s và về tư thế tận ~8,5 s; gửi lại kèm FIX cũng y nguyên) | **Coi mốc giây chỉ là thứ tự, không phải thời lượng.** Khi lên kế hoạch, giả định mỗi hành động chiếm `10 s ÷ số hành động`. Cần đoạn ngắn thì **giảm số hành động**, đừng ghi mốc giây nhỏ hơn | Lấy gần trọn clip rồi tăng tốc **đúng 1,25× / 2×** (bảng ở `dung-render.md` §3; hệ số khác thì giật). Đừng tốn lượt gen lại chỉ để ép mốc giây — Muse không nghe |
| **Nhân vật không có khối CHARACTER trôi sang loài/mặt khác**, cả giữa các clip lẫn trong một clip (Mack & Bucky tập 01–03: lửng mật thành chồn hôi, rồi lửng châu Âu mặt trắng; nhân vật được tả kỹ thì giữ hình) | Khối CHARACTER cho **mọi** nhân vật trong khung, câu chặn loài ("never a skunk"), ảnh tham chiếu trực diện của đúng mẫu ([prompt.md](prompt.md) §2b) | Cắt trước mốc trôi; trôi từ đầu clip thì gen lại. Hòa không giấu được |
| **Kết clip bằng "hold to the end" / đứng cạnh nhau** (Mack & Bucky tập 01 clip 2, tập 03 clip 1: 3,5–6 s chết) | Mốc cuối là hành động đang diễn ra | `cat_den` ngay sau hành động cuối |
| **Clip sau diễn lại đoạn vào khung** của clip trước (tập 01 clip 3, tập 02 clip 2) | "is already standing beside…, does not walk in" | `cat_tu` 0,4–0,7 s |
| **Vật bơm hơi không xẹp** dù có tiếng xì (tập 04: chỉ cái mỏ rũ, thân vịt vẫn căng) | Khung cuối là đống cao su xẹp hẳn, hoặc đổi sang chọc nổ | Viết gag quanh phần đã xẹp |
| **Âm lượng giữa các clip chênh tới 10–20 LU** (tập 03: −24 / −34 / −14,5 LUFS) | — | Chuẩn hóa từng clip về −18 LUFS rồi loudnorm hai lượt (`content/mack-bucky/scripts/dung_tap.py`) |
| **Nhân vật dáng người "hóp bụng, ưỡn ngực" bị vẽ thành cơ bắp lực sĩ, lông vỡ ra lộ da trần** (Yuna's Alley EP03, 2026-11-16: chó đứng hai chân, cả 2 lần gen đều phình cơ từ giây 1,0–1,5 và lộ mảng da hồng ở bụng dưới) | **Đóng băng thân**: SHOTS chỉ cho đầu và tay cử động, ghi "the chest, shoulders and body stay completely still and keep the same size and shape for the whole clip". Dáng hóp bụng để sẵn trong ẢNH khung đầu, đừng bắt Muse diễn. Khung ảnh **cắt ngang hông** để Muse có zoom cũng không lộ thân dưới. NEGATIVE thêm "no muscles growing, flexing or bulging, no bare pink skin appearing anywhere, no zoom or push-in" | Chỉ ~1 s đầu dùng được — không đủ, phải đổi cách quay rồi gen lại |
| **Muse từ chối tạo clip, rồi từ chối mãi trong cùng chat** (Yuna's Alley EP03, 2026-11-16: "mình đã thử một lần với cùng nội dung này rồi nên không thể thử lại, dù đổi cách viết") | Bộ lọc bắt cụm **"no clothes" / "no trousers"** khi thân hình dáng người — chính câu viết để *ngăn* Muse mặc đồ lại làm nó từ chối. Tả bằng câu khẳng định: "completely covered in thick ordinary tan fur, plain animal anatomy", thêm "wholesome family-safe comedy shot". Không nhắc quần áo, genitals, nipples | **Chuyển chat mới** (`url` → `url_cu`, `url` để trống): Muse nhớ lần từ chối trong chat đó nên bản viết lại không bao giờ được thử thật. Đổi chat xong là gen được ngay |
| **Vật nhỏ đeo/cầm (túi nhỏ, ví) biến mất sau khi nhân vật xoay người** (Elise Style EP01: túi vàng mất từ ~6 s, gen lại 3 lần kèm FIX vẫn mất) | Look có vật nhỏ thì bỏ cú xoay khỏi SHOTS; vật to (túi tote) thì giữ được | Cắt trước cú xoay |
| **Vật cầm tay bị cắt dở mọc lại hình gốc** (Elise DIY tập 17, 2026-11-18: đáy chai đã cắt, cảnh rộng, khi Elise nhấc lên xoay thì mọc lại vai + cổ chai; gen lại kèm FIX vẫn mọc) | Quay **cận**, phần bị cắt (miệng rộng) luôn trong khung; PHYSICS "ALWAYS has the wide open cut mouth… NEVER grows a neck" | Bản cận đạt ngay lần đầu, giữ 6,5 s |
| **Đáy chai cắt nhỏ dùng làm lõi/khuôn phụ biến thành chai có cổ** (Elise DIY tập 18, 2026-11-19: ấn lõi vào hồ, kéo lõi ra — hỏng 3/3 lần dù PHYSICS cấm cổ chai) | Đổi vật thành thứ **không gợi chai**: cốc nhựa trong ("it is a cup, not a bottle") | Lõi cốc giữ dáng ngay lần đầu, giữ 6,3 s |
| **Châm lửa bằng diêm: lửa hiện sai chỗ** (Elise DIY tập 19, 2026-11-19: lửa bùng ở đầu kéo, trên hộp diêm, trên que gỗ; nến bắt lửa khi diêm chưa chạm — 2/2 lần) | Không cho Muse diễn cú quẹt/châm. Cảnh nến cháy dùng khung đầu **đã cháy sẵn**; nếu cần cú châm thì quay cận, chỉ một que diêm cháy sẵn, không có kéo/hộp diêm trong khung (chưa thử) | Bỏ cảnh châm, chuyển thẳng sang thành phẩm đang cháy |
| **Rót chất lỏng vào khuôn bị tràn** (Elise DIY tập 20, 2026-11-19: SHOTS bắt rót suốt 10 s → Muse rót mãi, hồ tràn từ ~2,5–4 s, cả khuôn hở lẫn khuôn kín, 4/4 lần) | Chuỗi **"rót MỘT dòng ngắn (~2 s) → đặt cốc xuống → gõ nhẹ thành khuôn cho mặt phẳng"** lấp đủ 10 s mà không tràn (clip 2c/3c đạt). Khuôn kín các mặt, chỉ hở miệng. Có lõi giữa thì Muse hay rót cả vào lõi | Lấy 0–4 s |
| **Nhân vật "bé tí" bị Muse vẽ theo cỡ thật** (Mack & Bucky tập 07, 2026-11-19: gà mẹ "cao tới đầu gối" ra cao tới ngực con lửng, 2/2 lượt; cửa chuồng to tối om trong khung đầu càng làm gà to ra cho vừa cửa) | **Đưa nhân vật nhỏ vào ngay khung đầu** (ló đầu khỏi một lỗ nhỏ) để khóa cỡ; bỏ mọi khoảng trống lớn mà nó có thể "lấp" (cửa to); câu cỡ so với khung đầu ("exactly the size she has in the start frame"). Sau khi sửa: gà còn cao tới gối — Muse vẫn phóng to ~2×, nên **đặt cỡ trong ảnh nhỏ hơn cỡ muốn có** | Cắt trước mốc phình. Clip sau nối `@cuoi` thì cỡ đã khóa theo khung thật |
| **Mọc thêm bản sao của vật đã có** khi prompt cho một vật cùng loại "lăn vào / đi vào" khung (Mack & Bucky tập 05: nắp nồi lăn vào → mọc nồi thứ hai ở tiền cảnh, 2/2 lượt; còn mọc thêm đầu ngựa vằn) | Đừng cho vật đi vào khung khi trong cảnh đã có vật cùng loại; vật cần xuất hiện thì để sẵn trong khung từ đầu | Cắt trước mốc mọc; bỏ nhịp đó, đổi kết |
| **Nhân vật ngồi/đứng trên vật trôi dần vào trong vật** (tập 05: Mack ngồi trên nắp nồi tụt vào trong nồi từ ~8 s, 2/2 lượt) | Cho hành động kết thúc trước giây 7; "his bottom always stays on top of the closed lid" | Cắt ~7,5 s |
| **Con vật bốn chân đứng lên hai chân như người** khi được tả động tác tay (tập 05: Bucky há miệng hứng bỏng ngô → đứng hai chân, khua hai chân trước) | "stays on four legs, only tilts his head and neck"; không tả động tác bằng chân trước | Cắt trước mốc |
| **Hành động chạm (mổ, đấm, cắn) bị che hoặc trượt ra đất** trong cảnh toàn (tập 07: chân Mack bị thùng che, gà mổ xuống đất) | Cảnh toàn không đủ: lên sẵn **cảnh chèn cận** (noi-clip.md §1 d) | Gen cảnh cận riêng, chèn bằng `cat` |

| **Nhiều bộ phận giống hệt nhau tự nhân đôi, dính vào nhau hoặc đổi màu** (Garden EP34, 2026-11-23: tháp vòng ống PVC — lồng vòng thứ 3 thì mọc thêm vòng, có lượt ra 6 vòng xám; vòng đỉnh hạ xuống dính chập vào vòng dưới, 4/4 lượt) | Chọn cấu trúc là **một khối lớn** (giàn, thùng, khung), tránh xếp chồng nhiều mảnh giống nhau. Bắt buộc có thì mỗi clip chỉ một mảnh di chuyển, ghi "exactly N rings for the whole shot" | Lấy đoạn trước lúc mảnh chạm chỗ (thường 2,5–3,5 s); cắt sang cảnh cấu trúc đã xong |
| **Timelapse quả chín dần trên cấu trúc nhiều tầng đổi luôn loài cây** (Garden EP34: tầng xà lách biến thành dâu, cả tháp đổi thành tháp khác, 2/2 lượt) | Đừng bắt Muse cho quả lớn/chín dần. Mốc "x months later" dùng **cảnh thành quả đứng yên, chỉ gió lay lá**, khung đầu là ảnh thành quả. Cảnh này đạt ngay lượt 1 | Cảnh đứng yên vẫn hay tự hỏng sau ~6 s (EP35: quả tuột khỏi võng rơi dồn xuống) — chỉ lấy 3–4 s đầu |
| **Làm sai thứ tự thao tác** (Garden EP35, 2026-11-25: nhấc quả dưa ra khỏi võng rồi mới cắt cuống) | Ghi rõ trong PHYSICS: "ORDER IS STRICT: … never … before …", và chia SHOTS sao cho bước trước kết thúc hẳn ("with the fruit STILL in the sling, she snips…; only now, after the stem is cut, she lifts…") | Không cắt được thì gen lại với câu FIX nói đúng thứ tự |
| **Thao tác "chỉ cắt sát đất" bị diễn thành nhổ cả gốc** (Garden EP35 tỉa cây con, 2/2 lượt) | Chưa có cách chắc; chủ dự án đã bỏ cảnh này | Lấy đúng nhát kéo khép (0–2,8 s) |
| **Hạt gieo không được lấp kín** — hạt vẫn nằm lộ trên mặt đất khi tay đã chuyển sang việc khác (Garden EP35, 2/2 lượt) | Chưa thử: quay cận một chậu, mỗi clip một hạt | Tua 2× để không lộ |
| **Cảnh timelapse nảy mầm làm được rất đẹp** khi đủ điều kiện (Garden EP35 `c2-nay-mam`, đạt lượt 1: đất nứt, thân móc đội vỏ hạt, vỏ rơi, lá mầm xòe) | Cận **một chậu**, máy cố định, không tay; khung đầu = đất phẳng có vết lõm đúng số hạt, khung cuối = cây mầm + vỏ hạt rơi trên đất; SHOTS đếm đúng số cây ("exactly TWO seedlings, only at the two dimples") | — |

| **Con vật thứ hai cùng loài đi vào khung** dù prompt chỉ bảo con có sẵn quay lại (Wild Doodles 01, 2026-11-23: linh dương có sẵn ở xa đứng yên, một con mới đi vào từ mép trái ở 3,5 s và làm thay việc; lượt kia không mọc thêm nhưng con báo nằm lại ngẩng đầu 1–3 s) | Câu "only ONE gazelle exists; the same gazelle that is already in the start frame walks back" (chưa thử) | **Ghép hai lượt từ cùng khung đầu** qua một nhát chèn/cắt: lấy đoạn sạch đầu của lượt này + đoạn sạch sau của lượt kia, cú nhảy vị trí bị nhát chèn che |

| **Tuyết rơi tràn vào TRONG nhà** — Muse phủ một lớp tuyết lên cả khung thay vì chỉ sau ô kính (Christmas Music: bản test T5 trượt 4 lần; tập 1 giờ 7/16 clip dính, trong đó s09 và s12 trượt cả 2 lượt QA, còn s19 thì QA GPT **cho qua** dù tuyết rơi rõ trên lò sưởi và sàn) | **Đừng cấm bằng lời.** Ba kiểu cấm theo vị trí ("chỉ ngoài trời", "chỉ sau ô kính", "không khí trong phòng phải hoàn toàn sạch") đều thất bại. Cách chữa duy nhất ăn chắc: **bỏ hẳn tuyết rơi khỏi cảnh đó** — gen lại ảnh khung với bên ngoài là đêm đông *tĩnh*, tuyết đã phủ dày nhưng không rơi, prompt không nhắc tới tuyết rơi một lần nào, NEGATIVE ghi "NO FALLING SNOW ANYWHERE". Giữ tuyết rơi cho cảnh ngoài trời | Tuyết thường hiện **tăng dần** chứ không đột ngột, nên cắt ngắn ít khi cứu được. **Tự kiểm bằng mắt ở giây 8–9**, đừng tin QA: lỗi này QA hay bỏ sót |

## GPT (ảnh)
| Lỗi | Phòng |
|---|---|
| Máy lùi xa hoặc tiến gần giữa hai khung | Câu khóa máy với ảnh thứ hai |
| Vật đổi dáng, đổi cỡ, xoay hướng (luống bị xoay 90°) | Câu khóa hình + hướng ("runs left-to-right across the frame") |
| Bộ lọc chặn "sexual" (quần short + cúi, xổm, quỳ chính diện) | Quay ngang hông hoặc cận tay; "She does not bend over"; "modest, wholesome" |
| Tự thêm tay áo len, áo khoác, ba lô; đổi màu găng | "bare forearms, no sleeves", "no backpack", ghi màu găng |
| Chữ méo trên nhãn, bao bì | Quay nghiêng, ghi "no letters"; chữ thật thêm lúc dựng |
| Gen lại mà nhận về y ảnh cũ | Xóa file trước khi gen; ảnh đã gửi Muse thì đặt tên mới |
| **Ảnh ra khung 3:4 dù CSV ghi 9:16** (Garden EP35, 2026-11-25, ảnh thành phẩm đầu tiên ra 1086×1448) | Ghi trong prompt "TALL VERTICAL 9:16 PORTRAIT image (much taller than wide, like a phone screen)"; luôn `ffprobe` kích thước ảnh thành phẩm |
| **Khung chuỗi (cùng góc máy) bị lệch bố cục, vật phình to** khi gửi kèm thêm ảnh khác ngoài ảnh mốc (Garden EP34: K5 gửi kèm cả K4 và ảnh thành phẩm → tháp dời sang phải, to ra; 2 lượt) | Khung chuỗi chỉ gửi kèm **một** ảnh mốc khung máy; mô tả phần thay đổi bằng lời. Sửa mật độ quả thì "Recreate the reference exactly. Only change: …" từ **chính bản cũ** — khung máy giữ nguyên |
| Đếm vật trong ảnh sai (thiếu một vòng/tầng) dù prompt ghi số | Tả theo phép trừ từ ảnh mốc: "Recreate the reference, then REMOVE ONLY THE TWO UPPER RINGS" — đạt ngay sau 2 lượt tả trực tiếp trượt |

## Prompt clip KHÔNG có người (cảnh nền, trước/sau)
- Không được để lọt câu về nhân vật ("she keeps working", "her own hands"): Muse sẽ **tự thêm một người lạ** vào giữa clip (Garden SH001, 2026-11-11).
- Ghi rõ: "Nobody ever enters the frame: no person, no hands"; NEGATIVE thêm "no person, figure or silhouette appearing".
- Cảnh "trước khi làm" phải tả bối cảnh đúng trạng thái đó (sân hoang), không dùng câu SCENE chung có luống/đất đã xới.

## Muse quá tải: ô video kẹt "Loading"
Muse báo đã giao nhưng ô video không tải xong. Link file `muse.ai/files/...<job>...mp4` (thẻ `<a href>`) vẫn có:
`muse_auto.py run ... --chi-gui` tải qua link đó bằng `fetch` trong trang (gọi thẳng từ Python bị chặn mạng).

## Muse báo tin "chỉ có chữ, không kèm ảnh" (2026-11-13)
- Trang Muse có **2 input file**: ô tải vào thư viện và ô đính kèm của khung soạn tin. `muse_auto` nay chọn input gần khung soạn tin nhất, và chỉ bấm gửi khi đủ ảnh đính kèm.
- Không chạy 2 `muse_auto` cùng lúc. Không chạy bằng `&` trong shell: tiến trình vẫn sống, gửi trùng tin. Dùng chạy nền của công cụ, và kiểm tra tiến trình trước khi chạy lại.
- Muse chỉ tải video ở **tab đang hiển thị**. Tab nền thì ô video kẹt "Loading".

## Đọc lỗi trước khi gen lại
1. Lỗi nằm ở **ảnh khung** (dáng sai, máy lệch)? Sửa ảnh trước. Gen lại clip mà ảnh vẫn sai thì vô ích.
2. Lỗi là **Muse làm hộ hàng loạt**? Đổi cách quay (cận hơn, ít vật hơn), đừng chỉ thêm câu FIX.
3. Lỗi chỉ ở **một đoạn** của clip? Cắt, không gen lại.

## Khung cuối phải là trạng thái CUỐI của chính clip đó (rút 2026-11-30, Elise DIY EP26 + Garden EP39)
Lỗi đã lặp ở hai series trong cùng một ngày: lấy **khung đầu của clip sau** làm `khung_cuoi` của clip trước.
Trong chuỗi mà mỗi cảnh thêm đạo cụ mới hoặc đổi găng tay, khung đầu của clip sau gần như luôn mâu thuẫn
với prompt clip trước:
- DIY EP26 clip 4: prompt bắt đeo găng đen suốt clip, NEGATIVE cấm tay trần; khung cuối lại là tay trần
  cầm bàn chải vẩy chấm (bước của clip 5). Muse **dừng lại hỏi**, không gen.
- Garden EP39 clip 3: prompt kết ở "đất san phẳng", NEGATIVE cấm cây; khung cuối đã có ba cành rễ trần,
  bình tưới và kéo cắt cành.
- Garden EP39 clip 2: khung cuối là thùng **đã lót vải** → Muse bị kéo sang bước lót vải, trượt QA cả 2 lượt,
  chính lời QA ghi "without introducing fabric or starting to line it".

**Luật:** `khung_cuoi` chỉ điền khi nó đúng là trạng thái cuối clip này — cùng găng tay, cùng bộ đạo cụ,
không có vật nào của bước sau. Nghi ngờ thì **để trống**: khung đầu một mình dẫn đường vẫn tốt hơn một
khung cuối mâu thuẫn.

**Muse hỏi lại là tín hiệu tốt, không phải lỗi tool.** Nó phát hiện mâu thuẫn prompt–ảnh mà QA không bắt được
(QA chỉ chấm clip đã gen). Gặp màn hình Muse hỏi A/B: đọc kỹ lý do, sửa CSV rồi chạy lại, đừng chọn bừa.
