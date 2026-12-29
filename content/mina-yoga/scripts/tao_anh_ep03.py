# EP03 Middle Split (reel fb-57 -> goc/yoga-goc-03.mp4, 40 s, 6 bai + xoac ngang). Do: lien than DUSTY ROSE + tat trang kem (chu du an 2026-12-24: do choi qua -> dusty rose; ban do de danh mina-yoga-rose-*).
# Ghi models/gen-anh.csv (anh mau do) va ep03-middle-split/gen-anh.csv (khung dau d1). Khoa nhan vat theo skill mina §2.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models"); E = os.path.join(D, "..", "ep03-middle-split")
os.makedirs(os.path.join(E, "anh"), exist_ok=True)

FACE = ("The young East Asian woman is EXACTLY the woman in the FIRST reference photo: same face, same dark brown almond eyes, same natural brows, "
        "same soft lips, slim V-shaped jawline, small stud earrings, natural realistic skin with fine pores, light makeup; long straight black hair twisted up "
        "into a high ponytail with a thin white sports headband, a few loose strands around her face. ")
BODY = ("Body exactly like the SECOND reference: curvy hourglass figure, large full rounded bust, very small toned waist, very wide rounded hips, "
        "full round lifted glutes, strong shapely toned legs, about 166 cm. "
        "Her bust is VERY large, full, heavy and round, clearly the most striking part of her silhouette, exactly as full as in the SECOND reference photo, "
        "with visible deep cleavage (tasteful, fully covered), above a very tiny cinched waist; her hips are very wide and her glutes are very full, high, round "
        "and lifted, a dramatic, glamorous, seductive hourglass S-curve that the fitted outfit hugs closely. ")
DO = ("Outfit: a fitted sleeveless one-piece workout ROMPER in a soft muted DUSTY ROSE (soft pinkish mauve), a modest scoop neckline with wide shoulder straps giving full secure coverage of her full bust, "
      "a seamless fitted bodice hugging her tiny waist, flowing into short fitted shorts ending at upper thigh that hug her hips and glutes; thick, soft, matte, fully opaque "
      "fabric (not see-through, not shiny); soft CREAM-WHITE ankle grip socks. ")
STUDIO = ("Photorealistic vertical 9:16 full-body character reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head "
          "to her socks in frame with a little space above and below. Camera at waist height, ")
END = "Sporty, glamorous, seductive yet tasteful, fully clothed. Hands and feet anatomically correct. Real photo, no text, no logos, no watermark."
with open(os.path.join(M, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "mina-yoga-rose-truoc.png", "9:16", "mina-mat-ref.png;mina-dang-v1-ref.png",
                STUDIO + "straight-on FRONT view. " + FACE + BODY + DO + "She stands in a confident S-curve facing the camera, hips cocked, one hand lightly on her hip, confident alluring half-smile. " + END])
    w.writerow([2, "mina-yoga-rose-sau.png", "9:16", "mina-mat-ref.png;mina-dang-v1-ref.png",
                STUDIO + "three-quarter BACK view: she stands turned mostly away from the camera and looks back over her shoulder toward the camera. "
                + FACE + BODY + DO + "Confident S-curve stance, hips cocked, alluring half-smile over the shoulder. " + END])

ROOM = ("Setting: a real bright home yoga room in an ordinary apartment: a whole back wall of floor-to-ceiling sheer white curtains glowing with soft daylight, "
        "a row of small potted pink flowers and a little wooden stool along the bottom of the curtains, light honey wooden floorboards with a soft natural sheen and small scuffs, "
        "no yoga mat. No brand names or logos, nobody else. ")
K1 = ("Photorealistic vertical 9:16 photo. The woman is EXACTLY the woman in the FIRST and SECOND reference photos: same face, black high ponytail with a thin white headband, "
      "same body and proportions as in those reference photos, the same dusty rose romper fully covering her, white headband and cream-white socks. " +
      "Use the THIRD reference ONLY for the body pose, her position and the camera angle, not for the face, body, clothes, room or any text. "
      "Pose: a yoga warm-up seen straight from the front: she stands tall in a wide stance, feet about twice shoulder-width apart with toes turned out, knees softly bent, "
      "palms pressed together in front of her chest (prayer hands), looking at the camera, face clearly seen, calm closed-mouth smile. A wholesome fitness photo. " + ROOM +
      "Camera: a phone on a tripod about 3 metres in front of her at hip height, straight-on, level, not looking up at her. Composition: her whole body centred in the "
      "LOWER half of the frame (her head at about 38% of the frame height, her feet at about 82%), wide feet fully in frame with space on both sides for a full split, the bright curtain "
      "wall filling the upper half. Look: real smartphone footage, soft bright natural window light, slight sensor grain, nothing glossy or CGI. "
      "Only one person, no text, no logos, no watermark. Hands and feet anatomically correct. Real photo, natural skin texture.")
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "ep03-khung-d1.png", "9:16", "mina-yoga-rose-truoc.png;mina-yoga-rose-sau.png;the-mau-0s.png", K1])
print("ok")
