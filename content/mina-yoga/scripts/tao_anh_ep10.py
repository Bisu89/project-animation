# EP10 Front Split in 3 Steps (reel fb-145 -> goc/yoga-goc-10.mp4, 22,4 s, 1 canh lien: lunge thap -> half split, keo ban chan sau, xoac doc).
# Do giong reel: ao trang dai tay om co V + quan ong rong lavender; chu du an: vong 3 an tuong.
# Anh goc theo bo chuan chung (skill mina §2): mina-mat-chuan.png dung dau; mina-dang-chuan-truoc/sau.png (vay den -> IGNORE).
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models")

HAIR = "long straight black hair worn loose, tucked behind her shoulders so her face stays clear"
FACE = ("The young East Asian woman is EXACTLY the woman in the FIRST reference photo: same face, same dark brown almond eyes, same natural brows, "
        "same soft lips, slim V-shaped jawline, small stud earrings, natural realistic skin with fine pores, light makeup; " + HAIR + ". ")
BODY = ("Body exactly like the SECOND reference: curvy hourglass figure, large full rounded bust, very small toned waist, very wide rounded hips, "
        "full round lifted glutes, shapely toned legs, about 166 cm; soft feminine toned arms and shoulders, smooth skin, NOT muscular, no visible muscle definition. "
        "Her bust is large and full but NATURAL and in proportion, never bigger or exaggerated, exactly as full as in the SECOND reference photo, with tasteful covered cleavage, above a very tiny waist; "
        "her hips are VERY wide and her glutes are strikingly full, high, round and prominent, the most eye-catching feature of her silhouette, a dramatic, glamorous hourglass S-curve; the soft fabric clings to her hips and glutes so their full round shape is clearly visible. "
        "IGNORE the black dress of the SECOND reference, use it only for her body. ")
DO = ("Outfit: a fitted soft WHITE long-sleeve top with a wrap-style V-neckline, hugging her bust and tiny waist, giving full secure coverage of her full bust with tasteful covered cleavage, "
      "its hem meeting the high waistband of her pants so her stomach stays covered; high-waisted soft LAVENDER (pale lilac-purple) wide-leg lounge pants in a fluid drapey jersey, "
      "snug and clinging over her wide hips and full round glutes, then falling loose and wide to the ankle; barefoot. Thick, soft, matte, fully opaque fabric (not see-through, not shiny). ")
STUDIO = ("Photorealistic vertical 9:16 full-body character reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head "
          "to her bare feet in frame with a little space above and below. Camera at waist height, ")
NOJ = "No watch, no bracelet, no rings, no jewellery except the small stud earrings. "
END = NOJ + "Sporty, glamorous, seductive yet tasteful, fully clothed. Hands and feet anatomically correct. Real photo, no text, no logos, no watermark."
with open(os.path.join(M, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "mina-yoga-lavender-trang-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
                STUDIO + "straight-on FRONT view. " + FACE + BODY + DO + "She stands in a confident S-curve facing the camera, hips cocked, one hand lightly on her hip, confident alluring half-smile. " + END])
    w.writerow([2, "mina-yoga-lavender-trang-sau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png",
                STUDIO + "three-quarter BACK view: she stands turned mostly away from the camera and looks back over her shoulder toward the camera. "
                + FACE + BODY + DO + "Confident S-curve stance, hips cocked, alluring half-smile over the shoulder. " + END])
print("ok")




# ---- Khung dau d1 (chu du an chot do lavender-trang 2026-12-28) ----
E = os.path.join(D, "..", "ep10-front-split")
ROOM = ("Setting: a real bright minimal white apartment room: a large window wall behind her covered by floor-length sheer WHITE curtains glowing with morning sun, "
        "a tall slender potted olive-like tree in a white pot behind her, plain white walls, a light-grey floor with a large pale-grey and white zigzag-textured rug, "
        "a PINK foam yoga block on the rug at the lower left. Low warm morning sunlight slanting through the curtains, casting soft long light patches and shadows on the floor. "
        "No brand names or logos, no text, nobody else. ")
K1 = ("Photorealistic vertical 9:16 photo. The woman is EXACTLY the woman in the FIRST, SECOND and THIRD reference photos: same face (FIRST reference), " + HAIR + ", "
      "same dramatic hourglass body with very wide hips and strikingly full, round, high glutes, and the same outfit as the SECOND and THIRD reference photos: " + DO.replace("Outfit: ", "") +
      "Use the FOURTH reference ONLY for the body pose, her position in the frame and the camera angle, not for the face, body, clothes, room or any text. "
      "Pose seen from her SIDE (NOT from the front), facing LEFT: a deep low lunge on the rug, her front foot flat at the LEFT with the front knee bent, her back leg stretched long "
      "behind her to the RIGHT with the back knee lifted and the toes tucked; both hands resting on her front thigh, chest leaning forward and down, head at the left, face in profile "
      "looking down, clearly visible (hair tucked behind her shoulders, not covering her face); calm closed-mouth expression. Her full round glutes and wide hips are clearly visible in profile, "
      "the soft lavender fabric clinging to them. Torso smooth, stomach covered by the top, flat and natural. Soft feminine arms. A wholesome fitness photo. " + ROOM +
      "Camera: a phone on the floor about 2 metres away at knee height, level, fixed, seeing her exactly from the side. Composition: a full-body shot, her body filling most of the frame width, "
      "her hips at about 62% of the frame height, her feet at about 77%, her head at about 50% near the left edge; the upper part of the frame shows the curtains and the tree. "
      "Look: real smartphone footage in morning sun, slight sensor grain, nothing glossy or CGI. "
      + NOJ + "Only one person, exactly two arms and two legs, no text, no logos, no watermark. Hands and feet anatomically correct. Real photo, natural skin texture.")
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "ep10-khung-d1.png", "9:16", "mina-mat-chuan.png;mina-yoga-lavender-trang-truoc.png;mina-yoga-lavender-trang-sau.png;the-mau-0s.png", K1])
print("ok khung")
