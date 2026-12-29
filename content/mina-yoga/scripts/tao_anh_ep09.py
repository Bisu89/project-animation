# EP09 Seated Split to Reverse Balance (reel fb-117 -> goc/yoga-goc-09.mp4, 10,1 s, 1 canh lien: ngoi xoac doc -> ban ngua mot tay).
# Do B = bo nau mocha: ao ba lo dang dai kin bung (ban ngua bung cang ngua len) + legging cung mau, chan tran.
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
DO = ("Outfit: a fitted soft warm MOCHA (milky light coffee-brown) ribbed sleeveless long-line tank top with a modest scoop neck and wide straps, giving full secure coverage of her full bust, "
      "long enough to fully cover her stomach and overlap the waistband of her leggings (NO bare midriff); matching high-waisted fitted MOCHA full-length leggings "
      "hugging her hips, glutes and legs; barefoot. Thick, soft, matte, fully opaque fabric (not see-through, not shiny). ")
STUDIO = ("Photorealistic vertical 9:16 full-body character reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head "
          "to her bare feet in frame with a little space above and below. Camera at waist height, ")
NOJ = "No watch, no bracelet, no rings, no jewellery except the small stud earrings. "
END = NOJ + "Sporty, glamorous, seductive yet tasteful, fully clothed. Hands and feet anatomically correct. Real photo, no text, no logos, no watermark."
with open(os.path.join(M, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "mina-yoga-mocha-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
                STUDIO + "straight-on FRONT view. " + FACE + BODY + DO + "She stands in a confident S-curve facing the camera, hips cocked, one hand lightly on her hip, confident alluring half-smile. " + END])
    w.writerow([2, "mina-yoga-mocha-sau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png",
                STUDIO + "three-quarter BACK view: she stands turned mostly away from the camera and looks back over her shoulder toward the camera. "
                + FACE + BODY + DO + "Confident S-curve stance, hips cocked, alluring half-smile over the shoulder. " + END])
print("ok")


# ---- Khung dau d1 (chu du an duyet do mocha 2026-12-28). Reel: khung 0 la anh bia tu the cuoi -> mau net ve bat dau 0,1 s. ----
E = os.path.join(D, "..", "ep09-reverse-balance")
ROOM = ("Setting: a real bright modern yoga studio: tall warm honey-wood wall panels behind her, a dark glass wall section at the left, smooth light oak wooden floor. "
        "Soft warm indoor light. No brand names or logos, no pictures, no text, nobody else. ")
K1 = ("Photorealistic vertical 9:16 photo. The woman is EXACTLY the woman in the FIRST, SECOND and THIRD reference photos: same face (FIRST reference), " + HAIR + ", "
      "same dramatic hourglass body and the same outfit as the SECOND and THIRD reference photos: " + DO.replace("Outfit: ", "") +
      "Use the FOURTH reference ONLY for the body pose, her position in the frame and the camera angle, not for the face, body, clothes, room or any text. "
      "Pose: she sits on the wooden floor, leaning back lightly on her straight right arm with the palm on the floor behind her at the LEFT, her legs stretched out long to the RIGHT, "
      "one knee slightly bent, pointed feet; her torso and face turned toward the camera, soft closed-mouth smile, face clearly visible. Stomach fully covered by the top, flat and natural. "
      "Soft feminine toned arms. A wholesome fitness photo. " + ROOM +
      "Camera: a phone on a tripod about 3 metres away at chest height, slightly above her, level, fixed. Composition: her whole body in frame in the lower half, her head at about 55% "
      "of the frame height, her body and legs at about 72–82%, her feet near the right edge; clear empty wall space above her for her leg to rise high. "
      "Look: real smartphone footage, slight sensor grain, nothing glossy or CGI. "
      + NOJ + "Only one person, exactly two arms and two legs, no text, no logos, no watermark. Hands and feet anatomically correct. Real photo, natural skin texture.")
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "ep09-khung-d1.png", "9:16", "mina-mat-chuan.png;mina-yoga-mocha-truoc.png;mina-yoga-mocha-sau.png;the-mau-0s.png", K1])
print("ok khung")
