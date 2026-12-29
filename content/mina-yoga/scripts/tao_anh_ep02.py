# EP02 Stretch Flow (reel fb-67 -> goc/yoga-goc-02.mp4, 8 phut, 6 dong tac gian co). Do A (chu du an chon 2026-12-24): ao bra ong kem + biker den.
# Ghi models/gen-anh.csv (anh mau do) va ep02-stretch-flow/gen-anh.csv (khung dau d1). Khoa nhan vat theo skill mina §2.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models"); E = os.path.join(D, "..", "ep02-stretch-flow")
os.makedirs(os.path.join(E, "anh"), exist_ok=True)

FACE = ("The young East Asian woman is EXACTLY the woman in the FIRST reference photo: same face, same dark brown almond eyes, same natural brows, "
        "same soft lips, slim V-shaped jawline, small stud earrings, natural realistic skin with fine pores, light makeup; long straight black hair twisted up "
        "into a neat high bun, a few loose strands around her face. ")
BODY = ("Body exactly like the SECOND reference: curvy hourglass figure, large full rounded bust, very small toned waist, very wide rounded hips, "
        "full round lifted glutes, strong shapely toned legs, about 166 cm. "
        "Her bust is VERY large, full, heavy and round, clearly the most striking part of her silhouette, exactly as full as in the SECOND reference photo, "
        "with visible deep cleavage (tasteful, fully covered), above a very tiny cinched waist; her hips are very wide and her glutes are very full, high, round "
        "and lifted, a dramatic, glamorous, seductive hourglass S-curve that the fitted outfit hugs closely. ")
DO = ("Outfit: a soft warm CREAM-coloured bandeau-style sports bra top, a wide straight-cut band of thick ribbed fabric with thin matching shoulder straps, "
      "giving full secure coverage of her full bust, ending above her tiny waist; high-waisted BLACK biker shorts ending mid-thigh, hugging her hips and glutes; "
      "thick, soft, matte, fully opaque fabric (not see-through, not shiny). Barefoot. ")
STUDIO = ("Photorealistic vertical 9:16 full-body character reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head "
          "to bare feet in frame with a little space above and below. Camera at waist height, ")
END = "Sporty, glamorous, seductive yet tasteful, fully clothed. Hands and feet anatomically correct. Real photo, no text, no logos, no watermark."
with open(os.path.join(M, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "mina-yoga-cream-truoc.png", "9:16", "mina-mat-ref.png;mina-dang-v1-ref.png",
                STUDIO + "straight-on FRONT view. " + FACE + BODY + DO + "She stands in a confident S-curve facing the camera, hips cocked, one hand lightly on her hip, confident alluring half-smile. " + END])
    w.writerow([2, "mina-yoga-cream-sau.png", "9:16", "mina-mat-ref.png;mina-dang-v1-ref.png",
                STUDIO + "three-quarter BACK view: she stands turned mostly away from the camera and looks back over her shoulder toward the camera. "
                + FACE + BODY + DO + "Confident S-curve stance, hips cocked, alluring half-smile over the shoulder. " + END])

ROOM = ("Setting: a real bright bedroom-corner in an ordinary apartment: a whole wall of floor-to-ceiling sheer white curtains glowing with soft morning daylight, "
        "a plain off-white side wall with a power socket near the floor, a small potted plant in the corner, light natural wooden floorboards with tiny scuffs, "
        "a soft cream yoga mat with a faint grey pattern lying diagonally on the floor. No brand names or logos, nobody else. ")
K1 = ("Photorealistic vertical 9:16 photo. The woman is EXACTLY the woman in the FIRST and SECOND reference photos: same face, black hair in a neat high bun, "
      "same dramatic hourglass body: very large full round bust with tasteful covered cleavage, very tiny waist, very wide hips and very full round lifted glutes; "
      "the same outfit: " + DO.replace("Outfit: ", "") +
      "Use the THIRD reference ONLY for the body pose, her position on the mat and the camera angle, not for the face, body, clothes, room or any text. "
      "Pose: she kneels on the mat sitting back on her heels, knees together, back straight, hands resting on her thighs, her body turned toward the right of the frame "
      "in a three-quarter side view, her head turned toward the camera so her face is clearly seen, calm soft closed-mouth smile. " + ROOM +
      "Camera: a phone on a low tripod about 3 metres away at waist height of a kneeling person, slightly to the front-left of her, level, not looking up at her. "
      "Composition: she and the mat in the LOWER half of the frame (her head at about 50% of the frame height, the mat between 65% and 90%), the bright curtain wall "
      "filling the upper half. Her whole body and the whole mat in frame. "
      "Look: real smartphone footage, soft bright natural window light, slight sensor grain, imperfect framing, nothing glossy or CGI. "
      "Only one person, no text, no logos, no watermark. Hands and feet anatomically correct. Real photo, natural skin texture.")
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "ep02-khung-d1.png", "9:16", "mina-yoga-cream-truoc.png;mina-yoga-cream-sau.png;the-mau-0s.png", K1])
print("ok")
