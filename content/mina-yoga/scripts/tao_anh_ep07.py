# EP07 3 Moves Against Gravity (reel fb-115 -> goc/yoga-goc-07.mp4, 23 s, 3 canh: mo vai voi ghe, dolphin, chan len tuong chu L).
# Do B = ao lavender dang dai kin bung (bai hoc EP04: dao nguoc ma ho bung -> Muse phinh bung) + legging trang om, chan tran.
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
DO = ("Outfit: a fitted soft pastel LAVENDER sleeveless long-line sports top with a modest square neck and wide straps, giving full secure coverage of her full bust, "
      "long enough to fully cover her stomach and overlap the waistband of her leggings (NO bare midriff); high-waisted fitted soft WHITE full-length leggings "
      "hugging her hips, glutes and legs; barefoot. Thick, soft, matte, fully opaque fabric (not see-through, not shiny). ")
STUDIO = ("Photorealistic vertical 9:16 full-body character reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head "
          "to her bare feet in frame with a little space above and below. Camera at waist height, ")
NOJ = "No watch, no bracelet, no rings, no jewellery except the small stud earrings. "
END = NOJ + "Sporty, glamorous, seductive yet tasteful, fully clothed. Hands and feet anatomically correct. Real photo, no text, no logos, no watermark."
with open(os.path.join(M, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "mina-yoga-lavender-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
                STUDIO + "straight-on FRONT view. " + FACE + BODY + DO + "She stands in a confident S-curve facing the camera, hips cocked, one hand lightly on her hip, confident alluring half-smile. " + END])
    w.writerow([2, "mina-yoga-lavender-sau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png",
                STUDIO + "three-quarter BACK view: she stands turned mostly away from the camera and looks back over her shoulder toward the camera. "
                + FACE + BODY + DO + "Confident S-curve stance, hips cocked, alluring half-smile over the shoulder. " + END])
print("ok")

# d3 v2: v1 khong co tuong ben trai cho chan buoc len -> them SIDE WALL.
# ---- Khung dau 3 canh (sau khi chu du an duyet do B, 2026-12-25) ----
E = os.path.join(D, "..", "ep07-against-gravity")
ROOM = ("Setting: a real bright minimalist home yoga room corner: smooth warm-cream painted walls meeting in a corner, a thin light-wood skirting board, a light beige "
        "carpet floor, a tall potted green bamboo plant at the far left edge. Soft warm natural daylight from a window out of frame. No brand names or logos, no text, nobody else. ")
CAM = ("Camera: a phone on a tripod about 2.5 metres away at hip height, level, fixed, seeing her exactly from the SIDE (NOT from the front). "
       "Look: real smartphone footage in soft daylight, slight sensor grain, nothing glossy or CGI. ")
PRE = ("Photorealistic vertical 9:16 photo. The woman is EXACTLY the woman in the FIRST, SECOND and THIRD reference photos: same face (FIRST reference), " + HAIR + ", "
       "same dramatic hourglass body and the same outfit as the SECOND and THIRD reference photos: " + DO.replace("Outfit: ", "") +
       "Use the FOURTH reference ONLY for the body pose, her position in the frame and the camera angle, not for the face, body, clothes, room or any text. ")
POST = ("Torso smooth, stomach fully covered by the lavender top, stomach flat and natural. Soft feminine toned arms, NOT muscular. A wholesome fitness photo. "
        + NOJ + "Only one person, exactly two arms and two legs, no text, no logos, no watermark. Hands and feet anatomically correct. Real photo, natural skin texture.")
K = [
 ("ep07-khung-d1.png", "the-mau-d1.png",
  "Pose: a yoga shoulder opener with a chair: her hips rest back against the cream wall at the LEFT, legs straight and wide apart, bare feet on the carpet; she folds forward "
  "from the hips with a long flat back, both arms straight forward resting on the seat of a simple grey metal folding chair standing at the RIGHT, head between her arms, "
  "face turned slightly toward the camera and clearly visible, calm closed-mouth expression. " + ROOM + CAM +
  "Composition: her whole body and the chair in frame, her body in the lower half of the frame (hips at about 55% of the frame height, feet at about 80%), "
  "the empty cream wall filling the upper part. "),
 ("ep07-khung-d2.png", "the-mau-d2.png",
  "Pose: the start of a yoga DOLPHIN pose: she kneels on the carpet on all fours near the wall at the LEFT, knees under her hips, toes tucked, both forearms flat on the floor "
  "at the RIGHT with her hands clasped together, head down between her forearms, face in profile and visible, calm closed-mouth expression. " + ROOM + CAM +
  "Composition: her whole body in frame, in the lower half of the frame (hips at about 62% of the frame height, forearms at about 85%), the empty cream wall above. "),
 ("ep07-khung-d3.png", "the-mau-d3.png",
  "IMPORTANT: a cream SIDE WALL runs vertically along the whole LEFT edge of the frame (we look into the room corner, the side wall is perpendicular to the camera view), "
  "and the soles of her bare feet press flat against the bottom of that LEFT side wall so she can walk her feet up it. "
  "Pose: a yoga DOWNWARD DOG with her heels touching the base of the LEFT side wall: hips high, legs straight, palms flat on the carpet at the RIGHT, arms and back in one long line, "
  "head relaxed between her arms, face in profile and visible, calm closed-mouth expression; ready to walk her feet up the wall. " + ROOM + CAM +
  "Composition: her whole body in frame, her hips at about 50% of the frame height, hands at about 88%, with clear empty wall space above her hips for her legs to go up the wall. "),
]
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    for i, (ten, mau, p) in enumerate(K, 1):
        w.writerow([i, ten, "9:16", "mina-mat-chuan.png;mina-yoga-lavender-truoc.png;mina-yoga-lavender-sau.png;" + mau, PRE + p + POST])
print("ok khung")
