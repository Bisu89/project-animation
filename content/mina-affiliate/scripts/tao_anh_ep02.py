# Mina Affiliate EP02 — set tweed đỏ dự tiệc. Reel goc/affiliate-goc-02.mp4 (14,0 s, phòng thay đồ, có chữ + logo).
# Chủ dự án 2026-12-28: BỎ đoạn cởi đồ, thay bằng đoạn MẶC VÀO từ bộ đồ trong đã mặc sẵn (kín).
# Vòng 1 + vòng 3 "đủ wow" như EP01: câu BUST đầy đủ, KHÔNG ràng buộc "đúng cỡ ảnh dáng chuẩn" cho vòng 1.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep02-red-tweed")

FACE = ("The young East Asian woman is EXACTLY the woman in the FIRST reference photo (close-up): same face, same dark brown almond eyes, "
        "same natural brows, same soft lips, slim V-shaped jawline, natural realistic skin with fine pores, light makeup with soft red lips; "
        "glossy BLACK hair pulled up into a soft low-volume updo with a few loose strands at the temples; small pearl drop earrings; "
        "NO hat, NO glasses, NO necklace. ")
BODY = ("Body EXACTLY like the woman in the SECOND reference photo (same proportions; IGNORE the dress of the SECOND reference): curvy hourglass figure, "
        "about 166 cm. Her bust is VERY large, full, heavy and round, clearly the most striking part of her silhouette, noticeably FULLER, rounder and heavier "
        "than in the SECOND reference photo (follow the SECOND reference for her waist, hips and legs only, NOT for her bust size), the fabric visibly moulded "
        "tight over its round shape, above a very tiny cinched waist; her hips are very wide and her glutes are very full, high, round and lifted, "
        "a dramatic, glamorous, seductive hourglass S-curve. Shapely toned legs, soft feminine shoulders and arms. ")
DRESS = ("Outfit, copy exactly: a SHORT fitted dress in rich CRIMSON RED tweed with a fine sparkling metallic thread through the weave, "
         "a straight square neckline across the top of her bust with WIDE shoulder straps about four fingers wide, a small flat tweed bow centred at the neckline, "
         "the dress moulded tight over her bust, tiny waist and wide hips and ending just above the knee; the back is cut low and open between the wide straps "
         "with a centre seam. Thick, structured, fully opaque tweed, never see-through, fully lined. ")
HEELS = "Silver metallic strappy stiletto sandals with a small bow at the toe. "
TAIL = "Hands anatomically correct with five fingers. Real photo, no text, no logos, no brand names, no watermark."
HEAD = ("Photorealistic vertical 9:16 full-body fashion reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head to feet in frame "
        "with a little space above and below. Camera at eye level, ")

m = [[1, "mina-affiliate-ep02-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
      HEAD + "straight-on FRONT view. " + FACE + BODY + DRESS + HEELS
      + "Nothing in her hands, no bag, no gloves, no jacket. She stands in a relaxed S-curve, hips tilted, one knee forward, one hand lightly on her hip, a soft closed-mouth smile. " + TAIL],
     [2, "mina-affiliate-ep02-sau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png",
      HEAD + "three-quarter BACK view: she stands turned mostly away from the camera, her head turned to the side so her face in profile shows. " + FACE + BODY + DRESS + HEELS
      + "The low open back between the wide tweed straps and the centre seam are visible, the tweed moulded over her very full round hips. Relaxed stance. " + TAIL],
     [3, "mina-affiliate-ep02-set.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
      HEAD + "straight-on FRONT view, the COMPLETE party set. " + FACE + BODY + DRESS + HEELS
      + "Over the dress she wears a matching CROPPED CRIMSON TWEED JACKET, open at the front, round collarless neckline trimmed with small pearl beads, long sleeves with pearl-trimmed cuffs, "
        "two small jewelled buttons on each side; LONG BLACK SATIN OPERA GLOVES up over her elbows; a small white boxy clutch bag held in one hand. "
      + "She stands in a relaxed S-curve, a soft closed-mouth smile. " + TAIL]]

with open(os.path.join(D, "..", "models", "gen-anh-ep02.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(m)

ROOM = ("Setting: a walk-in dressing room at home in the evening: tall dark-framed glass cabinets along the wall filled with handbags, shoes and perfume bottles, "
        "a full-length mirror, warm soft indoor lighting, pale floor. No other people. NO brand names, NO logos, NO text anywhere. ")
LOOK = ("Light: warm soft indoor light, glamorous and cosy. "
        "Look: real smartphone footage, slight sensor grain, natural colours, nothing glossy or CGI. Vertical 9:16. Only one person, no text, no logos, no watermark. "
        "Hands anatomically correct with five fingers. Real photo, natural skin texture.")

K1 = ("Photorealistic vertical 9:16 photo. Her face is EXACTLY the face in the FIRST reference photo (close-up); her body EXACTLY as in the SECOND reference photo "
      "(very large full round bust, tiny waist, very wide hips). Black hair in a soft low-volume updo, small pearl drop earrings. "
      "She is getting dressed and is still wearing only her modest base layer: a fitted NUDE-BEIGE ribbed tank top with a round neck covering her chest completely, "
      "and matching nude-beige fitted shorts ending mid-thigh; everything thick, opaque and fully covering, nothing revealing, barefoot. "
      "In her hands she holds a SHORT CRIMSON RED TWEED DRESS with sparkling metallic thread, a square neckline and wide shoulder straps, already pulled up over her hips to her waist, "
      "both hands holding it at her waist as she starts to pull it up over her body. "
      "Pose: she stands facing the camera three-quarters on in front of the full-length mirror, looking down at the dress with a small focused smile, her face clearly visible. "
      "Camera: a phone held completely still at her eye level about three metres away, framing her whole body from the top of her head to her feet. " + ROOM + LOOK)

K2 = ("Photorealistic vertical 9:16 photo. Her face is EXACTLY the face in the FIRST reference photo (close-up); her body and outfit EXACTLY as in the SECOND and THIRD reference photos: "
      "the complete crimson tweed party set — the short fitted tweed dress with square neckline and wide straps, the matching cropped pearl-trimmed tweed jacket worn open over it, "
      "long black satin opera gloves above the elbows, a small white boxy clutch in one hand, silver strappy stiletto sandals. Black hair in a soft low updo, pearl drop earrings. "
      "Use the FOURTH reference ONLY for the pose, place and camera angle, not for the face, body, hair or clothes, and IGNORE ANY TEXT in it. "
      "Pose: she stands facing the camera, weight on one leg with the other knee slightly bent and turned in, one hand holding the clutch at her hip, chin level, "
      "eyes OPEN looking into the camera, a gentle soft closed-mouth smile, face identical to the FIRST reference, never rounder. "
      "Camera: a phone held completely still at her eye level about three metres away, framing her whole body from the top of her head to her heels. " + ROOM + LOOK)

with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "d1-khung-dau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png", K1])
    w.writerow([2, "d2-khung-dau.png", "9:16", "mina-mat-chuan.png;mina-affiliate-ep02-truoc.png;mina-affiliate-ep02-set.png;the-mau-d2.png", K2])
print("da ghi models/gen-anh-ep02.csv va ep02-red-tweed/gen-anh.csv")
