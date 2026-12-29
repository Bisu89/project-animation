# Mina Affiliate EP03 — HAI bộ váy trong một video (reel goc/affiliate-goc-03.mp4, 16,9 s, hành lang trước cửa gỗ).
# Bộ 1: váy hai dây lụa xanh olive/chartreuse viền ren trắng. Bộ 2: váy satin trắng kem cổ V cài nút, tay bồng, chân xòe.
# BỎ 0–1,0 s của reel (khung cận nửa người soi vòng 1 — giới hạn cứng của series).
# Vòng 1 + vòng 3 "đủ wow" như EP01/EP02.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep03-two-dresses")

FACE = ("The young East Asian woman is EXACTLY the woman in the FIRST reference photo (close-up): same face, same dark brown almond eyes, "
        "same natural brows, same soft lips, slim V-shaped jawline, natural realistic skin with fine pores, light makeup with soft red lips; "
        "long glossy BLACK hair worn down in soft loose waves past her shoulders; small stud earrings; NO hat, NO glasses. ")
BODY = ("Body EXACTLY like the woman in the SECOND reference photo (same proportions; IGNORE the dress of the SECOND reference): curvy hourglass figure, "
        "about 166 cm. Her bust is VERY large, full, heavy and round, clearly the most striking part of her silhouette, noticeably FULLER, rounder and heavier "
        "than in the SECOND reference photo (follow the SECOND reference for her waist, hips and legs only, NOT for her bust size), above a very tiny cinched waist; "
        "her hips are very wide and her glutes are very full, high, round and lifted, a dramatic, glamorous, seductive hourglass S-curve. "
        "Shapely toned legs, soft feminine shoulders and arms. ")
D1OUT = ("Outfit, copy exactly: a SHORT CHARTREUSE-OLIVE GREEN silk slip dress with a subtle tone-on-tone jacquard floral pattern, thin spaghetti straps, "
         "a V-neckline that is tastefully covering (no cleavage spillage, nothing revealing), gently draped over her bust, a fitted waist and a soft A-line skirt "
         "ending at mid-thigh, finished with a narrow IVORY LACE trim along the hem. Thick, matte, fully opaque lined silk, never see-through. "
         "A slim gold bracelet and a small gold-and-cream quilted handbag on a chain. Nude strappy heeled sandals. ")
D2OUT = ("Outfit, copy exactly: a SHORT IVORY CREAM SATIN dress with a V-neckline fastened with a row of small pearl buttons down the front, "
         "short puffed cap sleeves, a fitted nipped waist and a full flared circle skirt ending just above the knee that swings when she turns. "
         "The neckline is tastefully covering, nothing revealing. Heavy, thick, matte, fully opaque satin, fully lined, never see-through. "
         "A small ivory quilted handbag, a slim gold watch. Nude strappy heeled sandals. ")
TAIL = "Hands anatomically correct with five fingers. Real photo, no text, no logos, no brand names, no watermark."
HEAD = ("Photorealistic vertical 9:16 full-body fashion reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head to feet in frame "
        "with a little space above and below. Camera at eye level, ")

m = [[1, "mina-affiliate-ep03a-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
      HEAD + "straight-on FRONT view. " + FACE + BODY + D1OUT
      + "She stands in a relaxed S-curve, hips tilted, one knee forward, one hand holding the bag at her side, a soft closed-mouth smile. " + TAIL],
     [2, "mina-affiliate-ep03a-sau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png",
      HEAD + "three-quarter BACK view: she stands turned mostly away from the camera, her head turned to the side so her face in profile shows. " + FACE + BODY + D1OUT
      + "The thin straps across her bare upper back and the silk skirt over her very full round hips are visible. Relaxed stance. " + TAIL],
     [3, "mina-affiliate-ep03b-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
      HEAD + "straight-on FRONT view. " + FACE + BODY + D2OUT
      + "She stands in a relaxed S-curve, one hand holding the small bag, the flared skirt settled around her thighs, a soft closed-mouth smile. " + TAIL],
     [4, "mina-affiliate-ep03b-sau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png",
      HEAD + "three-quarter BACK view: she stands turned mostly away from the camera, her head turned to the side so her face in profile shows. " + FACE + BODY + D2OUT
      + "The fitted satin bodice over her tiny waist and the full flared skirt over her very wide hips are visible. Relaxed stance. " + TAIL]]

with open(os.path.join(D, "..", "models", "gen-anh-ep03.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(m)

HALL = ("Setting: the hallway of an apartment just outside the front door: a tall dark walnut wooden door with a plain metal handle set in a cream-painted door frame, "
        "a pale cream wall, light beige floor tiles. Nothing else in the hallway, no other people. NO text, NO logos, NO brand names anywhere. ")
LOOK = ("Light: warm soft indoor ceiling light from above and in front, natural and even, no harsh shadow on her face. "
        "Look: real smartphone footage, slight sensor grain, natural colours, nothing glossy or CGI. Vertical 9:16. Only one person, no text, no logos, no watermark. "
        "Hands anatomically correct with five fingers. Real photo, natural skin texture.")
CAM = ("Camera: a phone held completely still at her eye level about three metres away, framing her WHOLE BODY from the top of her head to her sandals "
       "(a full-body shot, NOT a close-up, never cropped at the chest or waist). ")

K1 = ("Photorealistic vertical 9:16 photo. Her face is EXACTLY the face in the FIRST reference photo (close-up); her body and outfit EXACTLY as in the SECOND and THIRD "
      "reference photos: long black loose waves, the same hourglass body, the same short chartreuse-olive silk slip dress with ivory lace hem, small gold-and-cream bag, "
      "nude strappy heels. Use the FOURTH reference ONLY for the pose, place and camera angle, not for the face, body, hair or clothes. "
      "Pose: she stands beside the wooden door with her weight on one leg, the other knee turned slightly in, one hand holding the small bag at her hip, "
      "the other arm relaxed, chin level, eyes OPEN looking into the camera, a gentle soft closed-mouth smile, face identical to the FIRST reference, never rounder. "
      + CAM + HALL + LOOK)

K2 = ("Photorealistic vertical 9:16 photo. Her face is EXACTLY the face in the FIRST reference photo (close-up); her body and outfit EXACTLY as in the SECOND and THIRD "
      "reference photos: long black loose waves, the same hourglass body, the same short ivory cream satin dress with pearl buttons, cap sleeves and full flared skirt, "
      "small ivory bag, nude strappy heels. Use the FOURTH reference ONLY for the pose, place and camera angle, not for the face, body, hair or clothes. "
      "Pose: she stands in front of the same wooden door facing the camera, weight on one leg, one hand holding the small bag in front of her, the flared skirt settled, "
      "chin level, eyes OPEN looking into the camera, a gentle soft closed-mouth smile, face identical to the FIRST reference, never rounder. "
      + CAM + HALL + LOOK)

with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "d1-khung-dau.png", "9:16", "mina-mat-chuan.png;mina-affiliate-ep03a-truoc.png;mina-affiliate-ep03a-sau.png;the-mau-d1.png", K1])
    w.writerow([2, "d2-khung-dau.png", "9:16", "mina-mat-chuan.png;mina-affiliate-ep03b-truoc.png;mina-affiliate-ep03b-sau.png;the-mau-d2.png", K2])
print("da ghi models/gen-anh-ep03.csv va ep03-two-dresses/gen-anh.csv")
