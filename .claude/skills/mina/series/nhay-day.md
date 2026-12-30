# Mina Jump Rope — ghi chú riêng (`content/mina-nhay-day/`)

**Dáng chung (2026-12-30):** dùng BODY + CURVE + câu CHARACTER/NEGATIVE ở SKILL.md §2 — đồng hồ cát đầy đặn, cao 170 cm, chân dài, đầu nhỏ ~7,5 đầu, EO THẬT (không "tiny/cinched waist"), ảnh dáng `mina-dang-dai-*`. Luật riêng bên dưới (chân dài, vòng 1…) cộng thêm, không được ép eo bé.

Mina nhảy dây, làm lại từ reel mẫu. Mở 2026-12-28. Phần chung: [../SKILL.md](../SKILL.md). Trạng thái: `content/mina-nhay-day/STATUS.md`.

| Tập | Thư mục | Reel | Bối cảnh | Đồ | Kết quả |
|---|---|---|---|---|---|
| EP01 Court Jump Rope | `ep01-court-jump-rope/` | `nhay-day-goc-01` (fb-171) 10,5 s | sân mái vòm sàn xanh | đồ Running EP01: áo dusty blue + short navy | **chốt** 2026-12-29, 9,1 s, nhạc gốc |
| EP02 Coral Court | `ep02-coral-court/` | `nhay-day-goc-02` (fb-212) 10,6 s | sân mái tôn xanh, bậc bê tông, nắng chiều | croptop thể thao không tay cam san hô + short đen | **chốt** 2026-12-29, 14,3 s từ 1 clip, đạt lượt đầu; mặt ~0,33 |
| EP03 Seaside | `ep03-seaside/` | `nhay-day-goc-03` (fb-173) 10,5 s | lối đi ven biển, hoàng hôn | váy tennis trắng không tay + quần short trong | **chốt** 2026-12-29, 14,1 s từ 1 clip, đạt lượt đầu; mặt ~0,32 |
| EP04 Night Gym Flow | `ep04-night-gym-flow/` | `nhay-day-goc-04` (fb-179) 31,5 s, lấy 14,3–24,3 s | phòng gym tối, đèn dài | croptop kem dài tay quai hồng + legging cobalt, dây hồng đậm | **chốt** 2026-12-29, 14,6 s từ 1 clip, đạt lượt đầu; mặt ~0,28 |
| EP05 Morning Loft Flow | `ep05-morning-loft-flow/` | `nhay-day-goc-05` (fb-236) 35,9 s, ghép 13,0–19,8 + 26,4–29,6 s | loft sáng, cửa kính, sàn gỗ | croptop racerback + quần đạp xe đỏ rượu, dây đen | **chốt** 2026-12-29, 13,9 s từ 1 clip, đạt lượt đầu; mặt ~0,33 |

## Khác các series khác
- **1 clip 10 s liền cảnh**, khung GPT + video gốc bản nét vẽ (nén cả bài vào 10 s).
- **Làm mờ mặt người mẫu trong bản nét** (`boxblur=3:2` quanh đầu trước edgedetect): không làm thì mặt tròn, trẻ đi (EP01 lượt 1).
- Cắt reel gần lại, Mina 65–75 % khung (chủ dự án chê xa); để trống bên phải cho cú đá chân cuối.
- Soi 1 s cuối 12 fps: EP01 có đầu dây lơ lửng không tay cầm ở cú đá → cắt trước đó.
- **Ít clip nhất** (chủ dự án dặn): 1 clip Muse 10 s; cần ~15 s thì nối lặp ở cặp khung trùng tư thế (`scripts/dung_ep02.py`), so 5 khung lân cận, chênh ≈ mức hai khung liền kề là nối cứng được.
- Prompt gọn (~2.700 ký tự): mỗi tay một cán dây tới khung cuối, để trống bên phải → hết lỗi cú đá của EP01.
- Có chữ: hook 2,4 s + một dòng kết.
- **Mặc váy thì bỏ cú đá chân**: EP03 váy tốc, quần trong co ngắn → cắt đoạn đó, mở bằng cú bắt chéo tay. Dây sáng màu bị chìm trên nền trời nhạt → tập sau chọn dây màu đậm.
- **Reel freestyle dài** (EP04): chọn đoạn 10 s quay mặt về máy, tránh xoay người; vung dây một tay thì Muse làm mất cán, đứt dây → bỏ đoạn đó.
- **Nền reel rối/tối**: edgedetect thường không đọc được → `scripts/net_tach_nen.py` (tách người + dây, che mặt). Ngưỡng màu trong đó đang chỉnh cho quần xanh + dây hồng, reel khác phải sửa. Tham số cuối `xanh` / `vang` chọn bộ màu; chiều cao khung cắt phải là số chẵn.
- **Ghép 2 đoạn reel thành 10 s mẫu** được, nếu chỗ ghép cùng tư thế (EP05).
- **Khung GPT quay ngược hướng reel** → lật ngang bản nét vẽ, không cần gen lại ảnh.
- **Không có chỗ nối khớp** → mở bằng khung gần 1,16 lần rồi đổi sang toàn cảnh đúng pha dây/chân; đoạn nhìn thẳng vào máy làm hook.
- Prompt ảnh/clip tả dáng thể thao tự nhiên; không nhấn vòng 1/vòng 3, không tả dao động ngực, áo luôn có quai chắc.

## Muse
profile-9 / 9344, chat `https://muse.ai/thread/0528ab48-bc57-4883-b1fe-521684a53bf9` (`muse/muse-chat.json`). "Lỗi máy chủ" → chạy lại trực tiếp trong chat, đừng hẹn giờ.
