# EP14: ảnh mẫu đồ (áo dài tay đen ôm cổ nơ, khoét giọt nước sâu, gấu nhọn kiểu corset hở eo hai bên + quần đen cạp gập ống loe, bản "cháy hơn", BỎ kính) + khung đầu d1
# (sân lát gạch ven sông ban đêm, lan can trắng, đèn thành phố xa). Reel goc/style-goc-14.mp4 8,8 s, máy cầm tay gần. Bộ nhân vật chuẩn chung.
import csv, os
D = os.path.dirname(os.path.abspath(__file__))
FACE = ("The young East Asian woman is EXACTLY the woman in the FIRST reference photo (close-up): same face, same dark brown almond eyes, same natural brows, same soft lips, "
        "slim V-shaped jawline, natural realistic skin with fine pores, light makeup with soft red lips; long glossy BLACK hair worn down, softly waved, past her chest; "
        "small stud earrings; NO hat, NO glasses, NO sunglasses. ")
BODY = ("Body EXACTLY like the woman in the SECOND reference photo (same proportions; IGNORE the black dress of the SECOND reference): curvy hourglass figure. Her bust is VERY large, full, heavy and round, "
        "clearly the most striking part of her silhouette, above a very tiny cinched waist and very wide rounded hips, full round lifted glutes, shapely legs, soft feminine toned arms and shoulders, NOT muscular: "
        "a dramatic, glamorous hourglass, about 166 cm. ")
OUT = ("Outfit, copy exactly, a bold sexy-chic version: a BLACK fitted long-sleeve ribbed knit top with a small high mock neck tied in a soft black velvet bow at the throat, "
       "a deep narrow teardrop KEYHOLE opening down the chest below the bow (deep cleavage, tasteful, fully covering), the top hugging her bust and ending in a pointed V corset-style hem "
       "with small curved cut-outs showing her bare tiny waist at both sides; black high-waisted fold-over waistband pants, smooth and hugging her hips and thighs, flaring slightly to the floor; "
       "a slim silver smartwatch on her left wrist; thick, fully opaque fabric. Black heeled ankle boots. Nothing in her hands. Chic, seductive, tasteful, fully clothed. ")
TAIL = "Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
HEAD = ("Photorealistic vertical 9:16 full-body fashion reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head to feet in frame "
        "with a little space above and below. Camera at eye level, ")
m = [[1, "mina-style-ep14-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
      HEAD + "straight-on FRONT view. " + FACE + BODY + OUT + "She stands in a relaxed S-curve, hips tilted, one knee forward, one hand lightly running through her hair, a soft closed-mouth smile. " + TAIL],
     [2, "mina-style-ep14-sau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png",
      HEAD + "three-quarter BACK view: she stands turned mostly away from the camera, her head turned to the side so her face in profile shows. " + FACE + BODY + OUT
      + "Her very long straight black hair falls to her hips; the smooth back of the black top and the fitted black pants are visible. Relaxed stance. " + TAIL]]
with open(os.path.join(D, "..", "models", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(m)
K = ("Photorealistic vertical 9:16 photo. Her face is EXACTLY the face in the FIRST reference photo (close-up); her body and outfit EXACTLY as in the SECOND and THIRD reference photos: "
 "long softly waved black hair, the same dramatic hourglass body with a very large full bust, the same black ribbed long-sleeve top with the velvet bow at the throat, the deep keyhole, the pointed corset hem with waist cut-outs, black fitted flared pants, silver smartwatch. "
 "NO hat, NO glasses. Use the FOURTH reference ONLY for the pose, place and camera angle, not for the face, body, hair or clothes. "
 "Pose: she stands facing the camera in a relaxed S-curve, hips tilted, arms loosely crossed under her bust, head slightly tilted, eyes OPEN looking into the camera, "
 "a playful soft closed-mouth smile, face identical to the FIRST reference, never rounder. "
 "Camera handheld at eye level about TWO metres away, framing her from the top of her head to mid-thigh (a medium shot, her face clearly visible and not small). "
 "Setting: a riverside promenade at NIGHT: grey brick paving, a white metal railing behind her with small warm lamp posts, the dark river and distant city lights and a long bridge on the horizon, a dark blue night sky. No other people. "
 "Light: night time, she is lit by a soft warm phone light from the front, her face and outfit clearly visible, the background dark with warm lamp dots. "
 "Look: real smartphone night footage, slight sensor grain, natural colours, nothing glossy or CGI. Vertical 9:16. Only one person, no text, no logos, no watermark. "
 "Hands anatomically correct with five fingers. Real photo, natural skin texture.")
with open(os.path.join(D, "..", "ep14-night-pier", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "d1-khung-dau.png", "9:16", "mina-mat-chuan.png;mina-style-ep14-truoc.png;mina-style-ep14-sau.png;the-mau-d1.png", K])
