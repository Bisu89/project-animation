# Mina Tai Chi — ghi chú riêng (`content/mina-taichi/`)

Mina tập lại trọn bài thái cực ở một bối cảnh Trung Hoa mới, đúng thứ tự, đúng độ dài, nhạc gốc reel. Phần chung: [../SKILL.md](../SKILL.md).

| Tập | Thư mục | Reel | Bối cảnh | Đồ |
|---|---|---|---|---|
| EP01 | `ep01-cloud-cliff/` | 36,4 s, 4 đoạn | mỏm đá vách núi, biển mây, tùng, bình minh | v4: lụa ngà ôm + đai đỏ |
| EP02 | `ep02-bamboo-mist/` | 25,8 s, 3 đoạn | sân đá trong rừng trúc sương sớm | v5b: trắng ống rộng như mẫu |
| EP03 | `ep03-temple-mist/` | 23,3 s, 3 đoạn, che chữ "TaiChi" 0–8 s | sân chùa mái cong, cột đỏ, đèn lồng, sương | v5b |
| EP04 | `ep04-ocean-dusk/` | 24,7 s, 3 đoạn, nam, máy zoom → mẫu nét vẽ | bãi cát ướt chạng vạng | v6: áo trắng dài xẻ tà + quần đen |
| EP05 | `ep05-lotus-bridge/` | 17,3 s, 4 cắt cảnh, 2 clip | hồ sen, cầu đá vòm, liễu | v7: áo vạt chéo kem đai nơ + quần váy rộng |
| EP06 | `ep06-snow-palace/` | 15,9 s, 2 clip | Tử Cấm Thành sau tuyết | v7; d1 0–9,9 + d2 0–9,0, ×1,19 |
| EP07 | `ep07-peach-pavilion/` | 27,5 s liền cảnh, che chữ `crop=600:300:60:180` 0–6,3 s, 3 clip | đình cột đỏ, hoa đào, núi xuân | v5b; ×1,07 → 27,4 s |
| EP08 | `ep08-waterfall-rocks/` | 21,5 s liền cảnh, chữ tô trắng `drawbox=x=70:y=230:w=580:h=260` 0–2,8 s, đoạn 0–7,2/7,2–15,6/15,6–21,5 tránh giữa cú bật | thác nước, gờ đá ướt | v6; ×1,38 → 21,4 s |
| EP09 | `ep09-desert-gate/` | 37,2 s liền cảnh, Trần thức nhanh, đồ đen sân khấu tối → nét vẽ từ nguồn tăng sáng `eq=gamma=2.2:contrast=1.3`, logo tô trắng `drawbox=x=30:y=40:w=330:h=130` 0,8–7 s, 4 đoạn 0–9/9–18/18–27/27–37,2 | cổng thành sa mạc, nắng chiều | v8 đen (mới, bộ mặt chuẩn); ×1,03 → 37,2 s; điểm soi_mat thấp (~0,2) do nhòe/nghiêng, không phải đổi người |
| EP10 | `ep10-rice-terraces/` | 8,0 s liền cảnh, võ nhanh có đá chân thẳng đứng, 1 clip nét vẽ | ruộng bậc thang sương sớm, nhà gỗ | v9 trắng (mới, bộ mặt chuẩn); 1 lượt gen đạt, mặt 0,47; Muse tự chèn 1 nhát cắt gần ở cú đá (1,42 s) → để nguyên; d1 0–9,3 ×1,18 → 7,84 s |
| EP11 | `ep11-lantern-bamboo/` | 13,2 s liền cảnh, thái cực nhanh đêm (fb 143), chữ "TaiChi" góc trái trên | sân trúc đêm đèn lồng | v10 xanh nhạt (kiểu đồ reel, dáng chuẩn EP06/v7) — 2 clip (reel 0–6,6 / 6,6–13,2), mỗi clip 1 lượt đạt; d2 thêm luật HEAD AND TURNS (chủ dự án chê ngoái đầu khi quay lưng); d1 0–9,9 + d2 0,04–9,2, ×1,43 → 13,2 s; **chốt 2026-12-28** |

Bối cảnh chưa dùng: mưa dưới mái đình. Đăng: `dang/mina-taichi-ep0N-<tên>.mp4`.

## Khác các series khác
- Ảnh mẫu đồ (`models/anh/`): v3 (dáng 3/4 sau gốc, lụa ngà đai đỏ), v4 + v4-truoc (lụa satin, đai đỏ), v5b-truoc + v5 (trắng tay loe + palazzo),
  v6-truoc + v6 (áo dài xẻ tà + quần đen), v7. v5 thường bị chê "chưa đủ wow" — vòng 1 phải đầy như v4/v5b.
- Tóc đuôi ngựa cao chun xám.
- Đoạn có cú bật nhảy: SHOTS ghi "only the one small light hop"; NEGATIVE "no fast or jerky moves, no jumps or kicks". Cú bật nhòe mặt ~0,6 s → để nguyên.
- Tăng tốc cả video cho khớp nhạc nhìn vẫn tự nhiên tới ×1,2–1,38 (thái cực chậm).

## Dựng (ghep.py)
`ghep-v1.csv` (copy gen-video, điền `cat_tu/cat_den`, `chuyen_canh=mo`) → `muse-auto/ghep.py` → `video/ghep-hinh.mp4` →
`ffmpeg -i ghep-hinh.mp4 -i ../nhac/nhac-goc-0N.m4a -map 0:v -map 1:a -c:v copy -af "apad,afade=…,loudnorm=…" -t <dài>`;
cần tăng tốc thì `-filter:v "setpts=PTS/<tỉ lệ>,fps=24"` và mã hóa lại. Có thể dùng cách ffmpeg một lệnh của SKILL.md.

## Muse
Các tập dùng **chung một chat** (chủ dự án chốt 2026-12-22). Profile-5 bị đăng xuất 2026-12-23; chat profile-7 `ce27f391…` mất 2026-12-24
→ chủ dự án bảo chạy trên **chat Mina Gym profile-7** `https://muse.ai/thread/fb067ee2-b276-4dcc-99e1-99b55247955d` (EP08 3/3 đạt lượt đầu). **EP09 (2026-12-25): profile-7 đổi tài khoản mới** → chat 00037cf4…; **2026-12-28 profile-7 lại đổi tài khoản** → chat Tai Chi mới `https://muse.ai/thread/5e441df6-862b-4251-a8df-ff6d3f9fe3d1` — dùng cho tập sau.
muse_auto đính kèm từng file một (đẩy cả lô có lúc Muse chỉ giữ 1/4 file).
