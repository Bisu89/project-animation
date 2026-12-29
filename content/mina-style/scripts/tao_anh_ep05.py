# EP05: ảnh mẫu đồ (váy hai dây satin vàng bơ dài tới bắp chân, tóc bob đen, không kính) + khung đầu d1 (ruộng sen).
# Reel goc/style-goc-05.mp4 28,6 s, không kính → NEGATIVE kính. Vòng 1 như EP02–04 (ảnh dáng mina-dang-v1-ref).
import csv, os
D = os.path.dirname(os.path.abspath(__file__))
FACE = ("The young East Asian woman is EXACTLY the woman in the FIRST reference photo: same face shape (slim V-shaped jawline), same natural brows, same soft lips, "
        "natural realistic skin with fine pores, light makeup; glossy BLACK hair in a sleek chin-length bob with soft volume, tucked behind one ear; "
        "a thin gold chain necklace and a thin gold bangle; NO glasses, NO sunglasses. ")
BODY = ("Body EXACTLY like the woman in the SECOND reference photo (same proportions; ignore her clothes and hair): curvy hourglass figure. Her bust is VERY large, full, heavy and round, "
        "clearly the most striking part of her silhouette, above a very tiny cinched waist and very wide rounded hips: a dramatic, glamorous hourglass, about 166 cm. ")
OUT = ("Outfit: a butter-yellow silk-satin slip dress with thin spaghetti straps, a soft draped V neckline that stays fully covering (tasteful), bias cut so it skims "
       "her very full bust, tiny waist and rounded hips, falling to mid-calf with a soft sheen; thick, fully opaque satin (not see-through); nude flat sandals. "
       "Elegant, feminine, summery, figure-flattering, tasteful, fully clothed. ")
TAIL = "Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
HEAD = ("Photorealistic vertical 9:16 full-body fashion reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head to feet in frame "
        "with a little space above and below. Camera at eye level, ")
m = [[1, "mina-style-ep05-truoc.png", "9:16", "mina-mat-ref.png;mina-dang-v1-ref.png",
      HEAD + "straight-on FRONT view. " + FACE + BODY + OUT + "She stands in a relaxed S-curve, one hand lightly touching her hair, a soft closed-mouth smile. " + TAIL],
     [2, "mina-style-ep05-sau.png", "9:16", "mina-mat-ref.png;mina-style-ep01-sau.png",
      HEAD + "three-quarter BACK view: she stands turned mostly away from the camera, her head turned to the side so her face in profile shows. " + FACE + BODY + OUT
      + "The thin straps and the smooth satin over her back and hips are visible. Relaxed stance. " + TAIL]]
with open(os.path.join(D, "..", "models", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(m)
K = ("Photorealistic vertical 9:16 photo. The woman is EXACTLY the woman in the FIRST and SECOND reference photos: same face, same sleek black chin-length bob, thin gold necklace and bangle, "
 "the same dramatic hourglass body with a very large full bust, the same butter-yellow silk-satin slip dress with thin straps and a fully covering soft V neckline (thick, fully opaque satin). "
 "NO glasses, NO sunglasses. Use the THIRD reference ONLY for the pose and camera angle, not for the face, body, hair or clothes. "
 "Pose: she stands on a narrow earth path at the edge of a lotus pond, body three-quarters to the camera, her face turned a little to the side and up towards the morning sun, "
 "a soft closed-mouth smile, arms relaxed. Camera at her eye level about two metres away, framing her from the top of her head to mid-thigh. "
 "Setting: a lotus pond in the Vietnamese countryside: a dense field of big round green lotus leaves behind and beside her, a tall leafy green tree on the right, "
 "a low line of bushes and red earth in the distance, clear pale-blue sky. Light: warm early-morning sun from the side, soft golden glow on her skin and the satin. "
 "Look: real smartphone footage, slight sensor grain, natural colours, nothing glossy or CGI. Vertical 9:16. Only one person, no text, no logos, no watermark. "
 "Hands anatomically correct with five fingers. Real photo, natural skin texture.")
with open(os.path.join(D, "..", "ep05-lotus-satin", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "d1-khung-dau.png", "9:16", "mina-style-ep05-truoc.png;mina-style-ep05-sau.png;the-mau-d1.png", K])
