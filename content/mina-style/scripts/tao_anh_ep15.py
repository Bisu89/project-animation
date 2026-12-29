# EP15: ảnh mẫu đồ (áo trễ vai đen bèo nhún dài tay ôm + quần đen ôm ống loe, tóc buộc đuôi ngựa cao, bản "cháy hơn", BỎ túi) + khung đầu d1
# (đồng lúa chín vàng lúc hoàng hôn, đi về phía máy). Reel goc/style-goc-15.mp4 21 s, một cảnh liền. Bộ nhân vật chuẩn chung.
import csv, os
D = os.path.dirname(os.path.abspath(__file__))
FACE = ("The young East Asian woman is EXACTLY the woman in the FIRST reference photo (close-up): same face, same dark brown almond eyes, same natural brows, same soft lips, "
        "slim V-shaped jawline, natural realistic skin with fine pores, light makeup with soft red lips; long glossy BLACK hair pulled up in a HIGH sleek PONYTAIL tied with a black satin scrunchie, the long ponytail falling down her back, a few soft face-framing strands; "
        "small stud earrings, a thin delicate gold chain necklace; NO hat, NO glasses, NO sunglasses. ")
BODY = ("Body EXACTLY like the woman in the SECOND reference photo (same proportions; IGNORE the black dress of the SECOND reference): curvy hourglass figure. Her bust is VERY large, full, heavy and round, "
        "clearly the most striking part of her silhouette, above a very tiny cinched waist and very wide rounded hips, full round lifted glutes, shapely legs, soft feminine toned arms and shoulders, NOT muscular: "
        "a dramatic, glamorous hourglass, about 166 cm. ")
OUT = ("Outfit, copy exactly, a bold sexy-chic version: a BLACK fitted long-sleeve OFF-THE-SHOULDER knit top with a wide ruffled frill edge along the neckline, "
       "baring both shoulders and collarbones, the neckline dipping into a soft sweetheart curve (deep cleavage, tasteful, fully covering), the top hugging her bust and very tiny waist; "
       "black high-waisted stretch pants, smooth and hugging her hips and thighs, flaring slightly to the floor; thick, fully opaque fabric. Black flat sandals. Nothing in her hands, NO bag. "
       "Chic, seductive, tasteful, fully clothed. ")
TAIL = "Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
HEAD = ("Photorealistic vertical 9:16 full-body fashion reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head to feet in frame "
        "with a little space above and below. Camera at eye level, ")
m = [[1, "mina-style-ep15-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
      HEAD + "straight-on FRONT view. " + FACE + BODY + OUT + "She stands in a relaxed S-curve, hips tilted, one knee forward, one hand lightly touching her ponytail, a soft closed-mouth smile. " + TAIL],
     [2, "mina-style-ep15-sau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png",
      HEAD + "three-quarter BACK view: she stands turned mostly away from the camera, her head turned to the side so her face in profile shows. " + FACE + BODY + OUT
      + "Her long black high ponytail falls down her back; the bare shoulders, the ruffled off-shoulder edge and the fitted black pants are visible. Relaxed stance. " + TAIL]]
with open(os.path.join(D, "..", "models", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(m)
K = ("Photorealistic vertical 9:16 photo. Her face is EXACTLY the face in the FIRST reference photo (close-up); her body and outfit EXACTLY as in the SECOND and THIRD reference photos: "
 "black hair in a high sleek ponytail with a black scrunchie, thin gold necklace, the same dramatic hourglass body with a very large full bust, the same black off-the-shoulder ruffled long-sleeve top, black fitted flared pants. "
 "NO hat, NO glasses, NO bag. Use the FOURTH reference ONLY for the pose, place and camera angle, not for the face, body, hair or clothes. "
 "Pose: she walks toward the camera through the rice field, mid-step, hips swaying, one hand trailing lightly over the tops of the golden rice, the other arm relaxed; "
 "head up, eyes OPEN looking into the camera, a gentle soft closed-mouth smile, face identical to the FIRST reference, never rounder. "
 "Camera handheld at eye level about TWO metres in front of her, framing her from the top of her head to mid-thigh (a medium shot, her face clearly visible and not small). "
 "Setting: a vast field of ripe golden rice, the rice up to her thighs, a flat horizon with a line of distant trees and low houses, a clear pale blue sky. No other people. "
 "Light: warm golden late-afternoon sun from the side, soft glow on her skin and the rice. "
 "Look: real smartphone footage, slight sensor grain, natural colours, nothing glossy or CGI. Vertical 9:16. Only one person, no text, no logos, no watermark. "
 "Hands anatomically correct with five fingers. Real photo, natural skin texture.")
with open(os.path.join(D, "..", "ep15-rice-field", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "d1-khung-dau.png", "9:16", "mina-mat-chuan.png;mina-style-ep15-truoc.png;mina-style-ep15-sau.png;the-mau-d1.png", K])
