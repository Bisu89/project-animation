# EP08 Feel-Good Stretch (reel fb-114 -> goc/yoga-goc-08.mp4, 14,9 s, 1 canh lien: cobra tren goi, xoay van ngoi, frog, vuon tay cheo).
# Do B = bo dusty blue: ao ba lo dang dai kin bung + short om cung mau, chan tran.
# Anh goc theo bo chuan chung (skill mina §2): mina-mat-chuan.png dung dau; mina-dang-chuan-truoc/sau.png (vay den -> IGNORE).
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models")

HAIR = "long straight black hair in a sleek low ponytail"
FACE = ("The young East Asian woman is EXACTLY the woman in the FIRST reference photo: same face, same dark brown almond eyes, same natural brows, "
        "same soft lips, slim V-shaped jawline, small stud earrings, natural realistic skin with fine pores, light makeup; " + HAIR + ". ")
BODY = ("Body exactly like the SECOND reference: curvy hourglass figure, large full rounded bust, very small toned waist, very wide rounded hips, "
        "full round lifted glutes, shapely toned legs, about 166 cm; soft feminine toned arms and shoulders, smooth skin, NOT muscular, no visible muscle definition. "
        "Her bust is large and full but NATURAL and in proportion, never bigger or exaggerated, exactly as full as in the SECOND reference photo, with tasteful covered cleavage, above a very tiny waist; "
        "her hips are very wide and her glutes very full, high and round, a dramatic, glamorous hourglass S-curve that the fitted outfit hugs closely. "
        "IGNORE the black dress of the SECOND reference, use it only for her body. ")
DO = ("Outfit: a fitted soft DUSTY-BLUE (muted greyish pastel blue) ribbed sleeveless long-line tank top with a modest scoop neck and wide straps, giving full secure coverage of her full bust, "
      "long enough to fully cover her stomach and overlap the waistband of her shorts (NO bare midriff); matching high-waisted fitted DUSTY-BLUE biker shorts ending at mid-thigh, "
      "hugging her hips and glutes; barefoot. Thick, soft, matte, fully opaque fabric (not see-through, not shiny). ")
STUDIO = ("Photorealistic vertical 9:16 full-body character reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head "
          "to her bare feet in frame with a little space above and below. Camera at waist height, ")
NOJ = "No watch, no bracelet, no rings, no jewellery except the small stud earrings. "
END = NOJ + "Sporty, glamorous, seductive yet tasteful, fully clothed. Hands and feet anatomically correct. Real photo, no text, no logos, no watermark."
with open(os.path.join(M, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "mina-yoga-dustyblue-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
                STUDIO + "straight-on FRONT view. " + FACE + BODY + DO + "She stands in a confident S-curve facing the camera, hips cocked, one hand lightly on her hip, confident alluring half-smile. " + END])
    w.writerow([2, "mina-yoga-dustyblue-sau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png",
                STUDIO + "three-quarter BACK view: she stands turned mostly away from the camera and looks back over her shoulder toward the camera. "
                + FACE + BODY + DO + "Confident S-curve stance, hips cocked, alluring half-smile over the shoulder. " + END])
print("ok")


# ---- Khung dau d1 (chu du an duyet do dusty blue 2026-12-28) ----
E = os.path.join(D, "..", "ep08-feel-good-stretch")
ROOM = ("Setting: a real bright modern apartment living room: matte grey kitchen cabinets behind her, a soft MINT-GREEN painted accent wall at the right, "
        "light oak wooden floor, a thin light-grey yoga mat. Soft natural daylight. No brand names or logos, no text, nobody else. ")
K1 = ("Photorealistic vertical 9:16 photo. The woman is EXACTLY the woman in the FIRST, SECOND and THIRD reference photos: same face (FIRST reference), " + HAIR + ", "
      "same dramatic hourglass body and the same outfit as the SECOND and THIRD reference photos: " + DO.replace("Outfit: ", "") +
      "Use the FOURTH reference ONLY for the body pose, her position in the frame and the camera angle, not for the face, body, clothes, room or any text. "
      "Pose seen from her SIDE (NOT from the front): on her hands and feet on the mat, palms flat under her shoulders at the RIGHT, knees bent and just off the mat, "
      "hips lifted high at the LEFT-center, about to sweep her hips forward and down into a kneeling cobra; head at the right, face in profile looking down at the mat and clearly visible, "
      "calm closed-mouth expression. Torso smooth, stomach fully covered by the top, stomach flat and natural. Soft feminine toned arms. A wholesome fitness photo. " + ROOM +
      "Camera: a phone on the floor about 1.8 metres away at knee height, level, fixed, seeing her exactly from the side. Composition: a close full-body shot, her body filling the frame width, "
      "her hips at about 38% of the frame height, her hands at about 80%, her head near the right edge; the upper part of the frame shows the cabinets and wall. "
      "Look: real smartphone footage in soft daylight, slight sensor grain, nothing glossy or CGI. "
      + NOJ + "Only one person, exactly two arms and two legs, no text, no logos, no watermark. Hands and feet anatomically correct. Real photo, natural skin texture.")
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "ep08-khung-d1.png", "9:16", "mina-mat-chuan.png;mina-yoga-dustyblue-truoc.png;mina-yoga-dustyblue-sau.png;the-mau-0s.png", K1])
print("ok khung")
