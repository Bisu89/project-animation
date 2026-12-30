# Mina Dance (múa Trung Hoa) — ghi chú riêng (`content/mina-mua/`)

**Dáng chung (2026-12-30):** dùng BODY + CURVE + câu CHARACTER/NEGATIVE ở SKILL.md §2 — đồng hồ cát đầy đặn, cao 170 cm, chân dài, đầu nhỏ ~7,5 đầu, EO THẬT (không "tiny/cinched waist"), ảnh dáng `mina-dang-dai-*`. Luật riêng bên dưới (chân dài, vòng 1…) cộng thêm, không được ép eo bé.

Mina múa lại trọn bài (thủy tụ, dải lụa, Đôn Hoàng) ở bối cảnh Trung Hoa mới, đúng thứ tự, đúng độ dài, nhạc gốc. Phần chung: [../SKILL.md](../SKILL.md).
Việc dở: `content/mina-mua/STATUS.md`.

| Tập | Thư mục | Reel | Bối cảnh | Đồ | Kết quả |
|---|---|---|---|---|---|
| EP01 Đôn Hoàng | `ep01-donhoang/` | `mua-goc-01` 24,7 s, 3 đoạn | hang Đôn Hoàng, bích họa, đôn gỗ | thủy tụ trắng ngà + đai đỏ | chốt 2026-12-22 |
| EP02 Lụa xanh | `ep02-lua-xanh/` | `mua-goc-02` (bỏ 7 s đầu) 45,7 s, 5 đoạn | sân chùa đỏ, hành lang đèn lồng, không khán giả | áo kem ôm + quần đen + dải lụa xanh | chốt 2026-12-22 |
| EP03 Áo đỏ | (đã xóa) | (đã xóa) | — | đồ đỏ `mina-do-mau-truoc/sau.png` (còn) | **bỏ 2026-12-28** |
| EP04 Phố đêm | `ep04-pho-dem/` | `mua-goc-04` 29 s, 3 đoạn | phố đêm ven sông, 3 nền | polo lửng vàng + chân váy đen `mina-pho-mau-truoc/sau.png` | chốt 2026-12-29 |

Bối cảnh để dành: cầu đá hồ sen, rừng phong đỏ, tuyết Tử Cấm Thành, hồ đóng băng, sân thượng mái ngói phố cổ, đình mưa, sảnh đèn lồng đỏ.
Ảnh mẫu: `mina-mua-mau-truoc/sau.png` (thủy tụ), `mina-lua-mau-truoc/sau.png` (kem + quần đen), `mina-mua-the-thuytu.png` (thế múa).
Mặc định nếu chủ dự án không nói khác: hán phục giao lĩnh lụa trắng ngà + thủy tụ dài + đai lụa đỏ + váy mã diện xếp ly. Khung mẫu tốt nhất: EP02 (`tao_gen_ep02.py`).

## Khác các series khác
- Múa nhanh, xoay nhiều → Muse **nhòe mặt khi xoay**, **trượt chân**: mỗi clip 3–4 động tác lớn, **mỗi cú xoay tối đa 1 vòng**, động tác cuối
  "holds that pose, still, in the final frame" (khung cuối sạch để nối). NEGATIVE: "no spinning more than one full turn, face stays sharp and
  never blurs, feet never slide or teleport, hands keep five fingers, no camera movement". Giữ tốc độ thật.
- **Đạo cụ vải tả trong PHYSICS**: thủy tụ "the long silk sleeves stay attached at her wrists, unroll and coil back with each throw, ripple and
  settle with real cloth weight"; dải lụa "one continuous piece of light silk held in her hands; it never detaches, never changes colour or length"
  + NEGATIVE "the ribbon never splits into two or disappears".
- Đôn (EP01 bị chê 2 lần vì thấp): "its round padded top is level with her mid-thigh, so when she sits her thighs are horizontal and her feet rest flat".
- Reel có **trẻ em / khán giả / sân khấu** → RULES khóa: nhân vật là Mina người lớn, "there is no audience and no stage furniture in our scene".
- Có thể gửi đoạn mẫu bản màu nếu người mẫu nhỏ/xa (EP01–02), nhưng mặc định theo SKILL.md là nét vẽ.

## Dựng (ghep.py)
`ghep.csv` (copy gen-video, `cat_tu/cat_den`, `chuyen_canh=mo`) → `ghep.py` → lồng nhạc như Tai Chi.
- **`dung_giay` khi ghép = độ dài đoạn cắt**, để 10 thì ghep.py kéo giãn (EP01 ra 29,5 s thay vì 24,7 s).
- `chuyen_canh=mo` ăn **0,25 s mỗi mối nối** → nới `cat_den` clip cuối cho khớp nhạc.

## Muse
EP01–02 chạy profile-7 / 9342 (tài khoản cũ không tạo được side chat → `url: https://muse.ai/`). Tài khoản đã đổi từ đó — xem `muse-chat.json`
của tập mới nhất và STATUS. 8/8 clip EP01+02 đạt lượt đầu.
