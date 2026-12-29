# EP13: ảnh mẫu đồ (áo khoác nỉ xám lửng khóa kéo tay phồng + quần nỉ xám cạp trễ ống loe, bản "cháy hơn") + khung đầu d1
# (ven hồ dưới vách núi đá vôi, gió thổi tóc). Reel goc/style-goc-13.mp4 17,1 s. Bộ nhân vật chuẩn chung.
import csv, os
D = os.path.dirname(os.path.abspath(__file__))
FACE = ("The young East Asian woman is EXACTLY the woman in the FIRST reference photo (close-up): same face, same dark brown almond eyes, same natural brows, same soft lips, "
        "slim V-shaped jawline, natural realistic skin with fine pores, light makeup with soft red lips; long glossy BLACK hair worn down, softly waved, past her chest; "
        "small stud earrings, a slim gold collar necklace; NO hat, NO glasses, NO sunglasses. ")
BODY = ("Body EXACTLY like the woman in the SECOND reference photo (same proportions; IGNORE the black dress of the SECOND reference): curvy hourglass figure. Her bust is VERY large, full, heavy and round, "
        "clearly the most striking part of her silhouette, above a very tiny cinched waist and very wide rounded hips, full round lifted glutes, shapely legs, soft feminine toned arms and shoulders, NOT muscular: "
        "a dramatic, glamorous hourglass, about 166 cm. ")
OUT = ("Outfit, copy exactly, a bold sexy-chic version: a HEATHER-GREY cotton FLEECE cropped zip-up bomber jacket with a small round ribbed collar, a silver front zipper "
       "pulled DOWN to mid-chest so it opens into a deep V showing a fitted heather-grey ribbed bandeau top underneath (deep cleavage, tasteful, fully covering), "
       "two big patch pockets on the chest, huge puffy balloon sleeves gathered into ribbed cuffs, and a fitted ribbed hem cropped HIGH above the navel showing her tiny bare waist; "
       "matching heather-grey fleece LOW-RISE pants with a wide fold-over waistband with a small button tab at each hip and a stitched crease down the front, hugging her hips and thighs and flaring slightly to the floor; "
       "thick, fully opaque fabric. White sneakers. Nothing in her hands. Sporty-chic, seductive, tasteful, fully clothed. ")
TAIL = "Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
HEAD = ("Photorealistic vertical 9:16 full-body fashion reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head to feet in frame "
        "with a little space above and below. Camera at eye level, ")
m = [[1, "mina-style-ep13-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
      HEAD + "straight-on FRONT view. " + FACE + BODY + OUT + "She stands in a relaxed S-curve, hips tilted, one knee forward, one hand lightly running through her hair, a soft closed-mouth smile. " + TAIL],
     [2, "mina-style-ep13-sau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png",
      HEAD + "three-quarter BACK view: she stands turned mostly away from the camera, her head turned to the side so her face in profile shows. " + FACE + BODY + OUT
      + "Her very long straight black hair falls to her hips; the back of the cropped fleece jacket and the low-rise pants are visible. Relaxed stance. " + TAIL]]
with open(os.path.join(D, "..", "models", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(m)
K = ("Photorealistic vertical 9:16 photo. Her face is EXACTLY the face in the FIRST reference photo (close-up); her body and outfit EXACTLY as in the SECOND and THIRD reference photos: "
 "long softly waved black hair, gold collar necklace, the same dramatic hourglass body with a very large full bust, the same heather-grey cropped fleece zip-up jacket unzipped to mid-chest over a grey ribbed bandeau, bare tiny waist, matching grey low-rise fleece pants. "
 "NO hat, NO glasses, NO bag. Use the FOURTH reference ONLY for the pose, place and camera angle, not for the face, body, hair or clothes. "
 "Pose: she stands in a relaxed S-curve, body turned three-quarters to the camera, hips tilted, one hand raised to her forehead shading her eyes from the sun, the other arm relaxed; "
 "the wind blows her long hair; head turned to the camera, eyes OPEN, a gentle soft closed-mouth smile, face identical to the FIRST reference, never rounder. "
 "Camera at eye level about TWO metres away, framing her from the top of her head to mid-thigh (a medium shot, her face clearly visible and not small). "
 "Setting: the grassy bank of a calm green lake, tall dry reeds and wild grass behind her, a huge grey limestone cliff with vertical ridges and green bushes rising behind the lake. No other people. "
 "Light: bright hazy late-morning sun, soft and natural. "
 "Look: real smartphone footage, slight sensor grain, natural colours, nothing glossy or CGI. Vertical 9:16. Only one person, no text, no logos, no watermark. "
 "Hands anatomically correct with five fingers. Real photo, natural skin texture.")
with open(os.path.join(D, "..", "ep13-lake-cliff", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "d1-khung-dau.png", "9:16", "mina-mat-chuan.png;mina-style-ep13-truoc.png;mina-style-ep13-sau.png;the-mau-d1.png", K])
