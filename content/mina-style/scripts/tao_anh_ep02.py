# EP02: ảnh mẫu đồ (váy satin kem hai dây) + khung đầu d1. Body như EP01 (gửi ảnh mẫu EP01 làm ảnh dáng).
import csv, os
D = os.path.dirname(os.path.abspath(__file__))
FACE = ("The young East Asian woman is EXACTLY the woman in the FIRST reference photo: same face, same dark brown almond eyes, same natural brows, same soft lips, "
        "small stud earrings, natural realistic skin with fine pores, light makeup; her long black hair worn DOWN, loose, falling past her shoulder blades in soft natural waves, no cap. ")
BODY = ("Body EXACTLY like the woman in the SECOND reference photo (same proportions; ignore her clothes and cap): curvy hourglass figure, large full rounded bust, very small waist, "
        "very wide rounded hips, full round lifted glutes, long shapely legs, about 166 cm. ")
OUT = ("Outfit: a long cream-champagne SATIN slip maxi dress with a delicate tiny pale floral print, thin spaghetti straps, a soft draped cowl neckline, bias-cut so it skims her full bust, "
       "tiny waist and rounded hips then falls straight to her ankles; thick, matte-sheen, fully opaque satin (not see-through); flat beige sandals. Elegant, feminine, tasteful, fully clothed. ")
TAIL = "Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
HEAD = ("Photorealistic vertical 9:16 full-body fashion reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head to feet in frame "
        "with a little space above and below. Camera at waist height, ")
m = [[1, "mina-style-ep02-truoc.png", "9:16", "mina-mat-ref.png;mina-style-ep01-truoc.png",
      HEAD + "straight-on FRONT view. " + FACE + BODY + OUT + "She stands upright facing the camera, weight on one leg, holding a pastel-pink insulated tumbler in her right hand, soft smile. " + TAIL],
     [2, "mina-style-ep02-sau.png", "9:16", "mina-mat-ref.png;mina-style-ep01-sau.png",
      HEAD + "three-quarter BACK view: she stands turned mostly away from the camera and looks back over her shoulder toward the camera. " + FACE + BODY + OUT
      + "Her long loose black hair falls down her back. Holding a pastel-pink tumbler. Gentle smile over the shoulder. " + TAIL]]
with open(os.path.join(D, "..", "models", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(m)
K = ("Photorealistic vertical 9:16 photo. The woman is EXACTLY the woman in the FIRST and SECOND reference photos: same face, same curvy hourglass body, long loose black hair in soft waves, "
 "the same long cream-champagne satin slip maxi dress with tiny pale floral print and thin spaghetti straps (thick, fully opaque satin, not see-through), flat beige sandals, a pastel-pink "
 "insulated tumbler in her right hand. Use the THIRD reference ONLY for the pose and camera angle, not for the face, body, hair or clothes. "
 "Pose: seen from BEHIND, slightly from her left, she walks away from the camera along the middle of a narrow country road, mid-stride, her long loose black hair hanging down her back, "
 "the tumbler held low at her right side, the satin dress catching the sunlight. Camera low at waist height, close behind her, looking slightly up, her body from head to below the knees in frame. "
 "Setting: a quiet narrow asphalt country road in southern Vietnam with faded yellow centre dashes, tall dry golden grass and green shrubs on both sides, a wooden utility pole with wires, "
 "a big green forested mountain rising on the left behind her, bright blue sky with a few white clouds. Light: bright sunny late morning, warm natural sunlight from the side, crisp real shadows. "
 "Look: real smartphone footage, slight sensor grain, natural colours, nothing glossy or CGI. Vertical 9:16. Only one person, no text, no logos, no watermark. "
 "Hands anatomically correct with five fingers. Real photo, natural skin texture.")
with open(os.path.join(D, "..", "ep02-satin-mountain", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "d1-khung-dau.png", "9:16", "mina-style-ep02-truoc.png;mina-style-ep02-sau.png;the-mau-d1.png", K])
