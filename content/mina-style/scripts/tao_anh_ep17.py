# MẪU CHO TẬP SAU (2026-12-25 chủ dự án: "v1 hơi to quá mất tự nhiên, tập 1 khá ổn") → vòng 1 = đúng cỡ ảnh dáng chuẩn, tự nhiên, không phóng to.
# EP17: ảnh mẫu đồ (đầm ren gân màu nude ôm body ngắn giữa đùi, tay bồng trễ vai + dây mảnh bắt chéo vai, cao gót nude mũi nhọn, tóc đen dài thẳng) + khung đầu d1
# (cầu thang xoắn sảnh sang trọng: lan can sắt uốn hoa, tay vịn gỗ bóng, bậc đá nâu). Reel goc/style-goc-17.mp4 10,1 s, có chữ (che khi làm mẫu tư thế). Vòng 1 TỰ NHIÊN.
import csv, os
D = os.path.dirname(os.path.abspath(__file__))
FACE = ("The young East Asian woman is EXACTLY the woman in the FIRST reference photo (close-up): same face, same dark brown almond eyes, same natural brows, same soft lips, "
        "slim V-shaped jawline, natural realistic skin with fine pores, light makeup with soft red lips; very long glossy straight BLACK hair worn down past her waist; "
        "small stud earrings; NO hat, NO glasses, NO sunglasses. ")
BODY = ("Body EXACTLY like the woman in the SECOND reference photo (same proportions; IGNORE the black dress of the SECOND reference): curvy hourglass figure. Her bust is full but NATURAL and in proportion, EXACTLY the same size as in the SECOND reference photo, never bigger, never exaggerated, "
        "not the focus of the picture, above a very tiny cinched waist and very wide rounded hips, full round lifted glutes, shapely legs, soft feminine toned arms and shoulders, NOT muscular: "
        "a dramatic, glamorous hourglass, about 166 cm. ")
OUT = ("Outfit, copy exactly, a bold sexy-chic version: a NUDE-BEIGE bodycon MINI dress in thick textured ruched lace-knit fabric with a raised floral pattern, "
       "hugging her bust, tiny waist and hips and ending at mid-thigh, a straight neckline with small puffed OFF-THE-SHOULDER sleeves and thin spaghetti straps crossing over her shoulders "
       "(a soft natural hint of cleavage, tasteful, fully covering); thick, fully opaque fabric with a nude lining. Nude pointed-toe stiletto heels. Nothing in her hands, NO bag. "
       "Glamorous, seductive, tasteful, fully clothed. ")
TAIL = "Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
HEAD = ("Photorealistic vertical 9:16 full-body fashion reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head to feet in frame "
        "with a little space above and below. Camera at eye level, ")
m = [[1, "mina-style-ep17-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
      HEAD + "straight-on FRONT view. " + FACE + BODY + OUT + "She stands in a relaxed S-curve, hips tilted, one knee forward, one hand lightly touching her hair, one knee forward, a soft closed-mouth smile. " + TAIL],
     [2, "mina-style-ep17-sau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png",
      HEAD + "three-quarter BACK view: she stands turned mostly away from the camera, her head turned to the side so her face in profile shows. " + FACE + BODY + OUT
      + "Her very long straight black hair falls to her waist; the puffed off-shoulder sleeves, crossing straps and the fitted lace mini dress are visible. Relaxed stance. " + TAIL]]
with open(os.path.join(D, "..", "models", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(m)
K = ("Photorealistic vertical 9:16 photo. Her face is EXACTLY the face in the FIRST reference photo (close-up); her body and outfit EXACTLY as in the SECOND and THIRD reference photos: "
 "very long straight black hair, the same hourglass body with a full but natural, proportionate bust exactly as in the SECOND reference, the same nude-beige textured lace bodycon mini dress with puffed off-shoulder sleeves and crossing straps, nude pointed heels. "
 "NO hat, NO glasses, NO bag. Use the FOURTH reference ONLY for the pose, place and camera angle, not for the face, body, hair or clothes, and ignore any text in it. "
 "Pose: she stands on a step of a grand curved staircase, body turned sideways three-quarters, one hand resting on the curved wooden handrail, one foot on the step above, "
 "her head turned back over her shoulder toward the camera, eyes OPEN, a gentle soft closed-mouth smile, face identical to the FIRST reference, never rounder. "
 "Camera at her eye level on the stairs about TWO metres away (NOT a low angle), framing her from the top of her head to her knees (a medium shot, her face clearly visible and not small). "
 "Setting: an elegant hotel lobby with a grand curved staircase: polished dark brown marble steps, an ornate black wrought-iron railing with scroll patterns and a smooth curved polished wooden handrail, "
 "a cream curved wall above with a framed floral painting and trailing green plants. No other people. "
 "Light: warm soft indoor light, glamorous and cosy. "
 "Look: real smartphone footage, slight sensor grain, natural colours, nothing glossy or CGI. Vertical 9:16. Only one person, no text, no logos, no watermark. "
 "Hands anatomically correct with five fingers. Real photo, natural skin texture.")
with open(os.path.join(D, "..", "ep17-grand-stairs", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "d1-khung-dau.png", "9:16", "mina-mat-chuan.png;mina-style-ep17-truoc.png;mina-style-ep17-sau.png;the-mau-d1.png", K])
