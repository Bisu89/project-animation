# Ảnh mẫu đồ EP01 (áo hai dây đen + quần ống rộng trắng + mũ đen), giống đồ reel goc/style-goc-01.mp4
import csv, os
D = os.path.dirname(os.path.abspath(__file__))
FACE = ("The young East Asian woman is EXACTLY the woman in the FIRST reference photo: same face, same dark brown almond eyes, same natural brows, "
        "same soft lips, small stud earrings, natural realistic skin with fine pores, light makeup; long straight black hair in a high ponytail "
        "pulled through the back opening of a black baseball cap. ")
BODY = ("Body exactly like the SECOND reference: curvy hourglass figure, large full rounded bust, very small toned waist, very wide rounded hips, "
        "full round lifted glutes, long shapely legs, about 166 cm. ")
OUT = ("Outfit (street-style OOTD look): a plain black fitted spaghetti-strap cami crop top in thick, matte, fully opaque knit fabric with a straight "
       "neckline, snug over her full bust, ending just above her tiny waist, with a sliver of bare midriff; high-waisted, very wide-leg tailored trousers "
       "in creamy WHITE thick, matte, fully opaque suiting fabric (not see-through, not shiny), cinched at her tiny waist, smoothly fitted over her rounded "
       "hips, then falling straight and very wide to the floor with soft front pleats and a long pressed crease, hems almost covering her shoes; "
       "a plain black baseball cap with no logo; black strappy high-heel sandals. Chic, clean, figure-flattering, tasteful, fully clothed. ")
HEAD = ("Photorealistic vertical 9:16 full-body fashion reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body "
        "from cap to shoes in frame with a little space above and below. Camera at waist height, ")
TAIL = "Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
rows = [
 [1, "mina-style-ep01-truoc.png", "9:16", "mina-mat-ref.png;mina-dang-ref.png",
  HEAD + "straight-on FRONT view. " + FACE + BODY + OUT + "She stands upright facing the camera, weight on one leg, one hand lightly in her trouser pocket, confident gentle smile. " + TAIL],
 [2, "mina-style-ep01-sau.png", "9:16", "mina-mat-ref.png;mina-dang-sau-ref.png",
  HEAD + "three-quarter BACK view: she stands turned mostly away from the camera and looks back over her shoulder toward the camera. " + FACE + BODY + OUT
  + "Her bare upper back shows between the thin black straps. Relaxed stance, weight on one leg, gentle smile over the shoulder. " + TAIL],
]
with open(os.path.join(D, "..", "models", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(rows)
