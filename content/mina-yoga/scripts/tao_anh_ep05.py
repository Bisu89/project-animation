# EP05 Strength & Surrender Flow (reel fb-72 -> goc/yoga-goc-05.mp4, 20,8 s, 1 canh lien, studio toi).
# Do B = unitard den sat nach dai chan (kin bung: bai hoc EP04 bung ho bien dang khi chuc dau). Anh goc theo bo chuan chung (skill mina §2, 2026-12-25):
# mina-mat-chuan.png dung dau; mina-dang-chuan-truoc/sau.png (mac vay den -> IGNORE the dress).
# Ghi models/gen-anh.csv (anh mau do) va ep05-strength-surrender/gen-anh.csv (khung dau d1).
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models"); E = os.path.join(D, "..", "ep05-strength-surrender")
os.makedirs(os.path.join(E, "anh"), exist_ok=True)

HAIR = "long straight black hair worn loose past her shoulders with a soft natural wave"
FACE = ("The young East Asian woman is EXACTLY the woman in the FIRST reference photo: same face, same dark brown almond eyes, same natural brows, "
        "same soft lips, slim V-shaped jawline, small stud earrings, natural realistic skin with fine pores, light makeup; " + HAIR + ". ")
BODY = ("Body exactly like the SECOND reference: curvy hourglass figure, large full rounded bust, very small toned waist, very wide rounded hips, "
        "full round lifted glutes, shapely toned legs, about 166 cm; soft feminine toned arms and shoulders, smooth skin, NOT muscular, no visible muscle definition. "
        "Her bust is VERY large, full and round, exactly as full as in the SECOND reference photo, with tasteful covered cleavage, above a very tiny waist; "
        "her hips are very wide and her glutes very full, high and round, a dramatic, glamorous hourglass S-curve that the fitted outfit hugs closely. "
        "IGNORE the black dress of the SECOND reference, use it only for her body. ")
DO = ("Outfit: a sleek BLACK sleeveless one-piece yoga UNITARD (jumpsuit) with a modest scoop neckline and wide shoulder straps giving full secure coverage of her full bust, "
      "one seamless piece fully covering her stomach and back, full-length legs to the ankles, hugging her tiny waist, hips and glutes; thick, soft, matte, fully opaque "
      "fabric (not see-through, not shiny). Barefoot. ")
STUDIO = ("Photorealistic vertical 9:16 full-body character reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head "
          "to her bare feet in frame with a little space above and below. Camera at waist height, ")
END = "No watch, no bracelet, no rings, no jewellery except the small stud earrings. Sporty, glamorous, seductive yet tasteful, fully clothed. Hands and feet anatomically correct. Real photo, no text, no logos, no watermark."
with open(os.path.join(M, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "mina-yoga-black-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
                STUDIO + "straight-on FRONT view. " + FACE + BODY + DO + "She stands in a confident S-curve facing the camera, hips cocked, one hand lightly on her hip, confident alluring half-smile. " + END])
    w.writerow([2, "mina-yoga-black-sau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png",
                STUDIO + "three-quarter BACK view: she stands turned mostly away from the camera and looks back over her shoulder toward the camera. "
                + FACE + BODY + DO + "Confident S-curve stance, hips cocked, alluring half-smile over the shoulder. " + END])

ROOM = ("Setting: a real dim, moody evening yoga studio: a long plain matte pale sage-grey wall behind her (NO mirror), a slim wooden ballet barre along the wall, "
        "a warm white LED light strip glowing along the base of the wall just above the floor and a soft cove light along the top of the wall, "
        "a tall potted leafy plant at the right edge; warm honey wooden floorboards with a soft glossy reflection of the light strip; she is on a dark grey yoga mat. "
        "Low warm ambient light, the room mostly in soft shadow, the woman softly lit and clearly visible. No mirrors, no reflections of people, no brand names or logos, nobody else. ")
K1 = ("Photorealistic vertical 9:16 photo. The woman is EXACTLY the woman in the FIRST, SECOND and THIRD reference photos: same face (FIRST reference), " + HAIR + ", "
      "same dramatic hourglass body and the same outfit as the SECOND and THIRD reference photos: " + DO.replace("Outfit: ", "") +
      "Use the FOURTH reference ONLY for the body pose, her position in the frame and the camera angle, not for the face, body, clothes, room, the mirror reflection or any text. "
      "Pose seen from her SIDE: a yoga THREE-LEGGED DOWNWARD DOG starting from plank: both palms flat on the mat shoulder-width apart, fingers spread, arms straight, "
      "one foot planted on the mat, the other leg lifted straight back and up behind her about level with her hips, toes pointed; her hair falls forward, her face turned slightly "
      "toward the camera, calm focused closed-mouth expression. Torso a straight, smooth line, stomach flat. Soft feminine toned arms, NOT muscular. A wholesome fitness photo. " + ROOM +
      "Camera: a phone standing on the floor about 4 metres away at knee height, level, fixed, seeing her from the side. Composition: her whole body and the lifted foot in frame, "
      "her hands on the mat at about 72% of the frame height, the mat across the lower-middle of the frame, with clear space above her for the leg to rise straight up; "
      "the dim wall and ceiling fill the upper part. Look: real smartphone footage in low warm light, slight sensor grain, nothing glossy or CGI. "
      "No watch, no bracelet, no jewellery except the small stud earrings. Only one person, exactly two arms and two legs, no text, no logos, no watermark. Hands and feet anatomically correct. Real photo, natural skin texture.")
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "ep05-khung-d1.png", "9:16", "mina-mat-chuan.png;mina-yoga-black-truoc.png;mina-yoga-black-sau.png;the-mau-0s.png", K1])
print("ok")
