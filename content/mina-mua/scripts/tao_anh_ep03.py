# -*- coding: utf-8 -*-
"""Sinh ep03-ao-do/gen-anh.csv (Mina Dance EP03 - ao nhung do, san khau spotlight)."""
import csv, io, os

FACE = ("The young East Asian woman is EXACTLY the woman in the FIRST reference photo: same face, dark brown almond "
        "eyes, natural brows, soft lips, small stud earrings, natural realistic skin with fine pores, light makeup "
        "with a soft red lip; long straight black hair pulled into a high ponytail with a grey scrunchie, smooth at "
        "the front. Body exactly like the SECOND reference: curvy hourglass figure, large full rounded bust, very "
        "small toned waist, very wide rounded hips, full round lifted glutes, strong shapely legs, about 166 cm.")

OUTFIT = ("Outfit, a simple modern Chinese classical-dance costume cut to show off her hourglass figure: a deep "
          "wine-red stretch velvet top with a plain high mandarin collar and long close-fitting sleeves, cut like a "
          "second skin, smooth and tight over her large full bust with a clear bust line and no loose drapery, and "
          "nipped in very tight at her tiny waist; a plain narrow black silk sash tied snugly around her narrow waist, "
          "no buckle and no pendants; a long high-waisted black skirt of light chiffon with only two thin layers, cut "
          "on the bias so it lies smooth and close over her rounded hips and thighs, showing their curve, then flaring "
          "from mid-thigh into a wide floaty hem that sweeps the floor and flies when she turns; soft black dance "
          "shoes. NO jewellery at all: no crown, no headpiece, no hair ornament, no necklace, no armlets, no bracelets, "
          "no gold, nothing shiny; her hair is simply tied in a high ponytail with a plain dark elastic. Fully "
          "clothed, opaque fabric, clean, elegant, graceful, figure-flattering, tasteful. Hands anatomically correct "
          "with five fingers. Real photo, no text, no logos, no watermark.")

STUDIO = ("Photorealistic vertical 9:16 full-body character reference photo, clean plain light-grey studio backdrop, "
          "soft even studio light, whole body from head to shoes in frame with a little space above and below.")

rows = [
    (1, "mina-do-mau-truoc.png", "mina-mat-ref.png;mina-taichi-mau-v4-truoc.png",
     STUDIO + " Camera straight-on at waist height, front view. " + FACE + " " + OUTFIT +
     " She stands upright facing the camera, weight on one leg, arms relaxed at her sides, calm gentle smile."),
    (2, "mina-do-mau-sau.png", "mina-mat-ref.png;mina-dang-sau-ref.png",
     STUDIO + " Camera at waist height, three-quarter BACK view: she stands turned mostly away from the camera and "
     "looks back over her shoulder toward the camera. " + FACE + " " + OUTFIT +
     " Relaxed confident stance, weight on one leg, the wide black skirt falling in soft folds, gentle smile over the "
     "shoulder."),
    (3, "khung-d1.png", "mina-mat-ref.png;mina-do-mau-truoc.png;the-mau-0s.png",
     "Photorealistic vertical 9:16 cinematic film still of a Chinese classical dance performance on a dark empty "
     "stage. " + FACE + " She wears EXACTLY the costume of the SECOND reference photo. " + OUTFIT +
     " Her figure reads clearly through the costume: the velvet top is tight and smooth over her large full bust, the "
     "black sash is cinched on her tiny waist, and the black chiffon skirt lies close over her wide rounded hips and "
     "upper thighs before flaring from mid-thigh. "
     " SCENE: a completely dark theatre stage with a brightly lit glossy white circular dance floor; a single cool white spotlight "
     "comes down from high above behind her and lights her and a bright pool on the floor, her shadow stretching "
     "across it; the background is deep black with a faint haze, no audience visible, no furniture, no props. "
     "She stands in the middle of the lit circle in the opening pose of the THIRD reference image: her right arm "
     "raised high beside her head with the palm open and fingers spread in a classical dance hand, her left arm down "
     "along her body with the hand resting on her hip, chin level, eyes looking calmly straight at the camera. "
     "Camera: static full-body wide shot at waist height, her whole body and the whole skirt hem in frame. "
     "Cinematic, photorealistic, real human dancer, shallow haze, no text, no watermark."),
]

here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = os.path.join(here, "ep03-ao-do", "gen-anh.csv")
with io.open(out, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    for stt, ten, kem, prompt in rows:
        w.writerow([stt, ten, "9:16", kem, prompt])
print("da ghi", out, len(rows), "anh")
