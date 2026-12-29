# Mina Running EP02 "Lakeside Run" (reel fb-235 -> goc/running-goc-02.mp4, 12,2 s, chay that lien canh, quay cham, may tele di ngang).
# Luat series: MINA CHAN DAI. Do: ao lung lech vai trang/den + quan om trang tren giua dui, tat co thap (reel tat den cao -> bo).
import csv, os, shutil
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models"); E = os.path.join(D, "..", "ep02-lakeside-run")
FACE = ("The young East Asian woman, an adult in her mid twenties, has EXACTLY the face of the FIRST reference photo (close-up): same face, slim V-shaped jawline, same dark brown almond eyes, "
        "same natural brows, same soft lips, small stud earrings, natural realistic skin with fine pores, light makeup; long glossy black hair in a low ponytail coming out under the back of her cap. ")
BODY = ("Body shape like the SECOND reference (IGNORE its black dress, use only her figure): curvy hourglass figure, large full rounded bust, very small waist, wide rounded hips, full round lifted glutes. "
        "Her legs are noticeably LONG and slender-toned, clearly longer than in the SECOND reference: high waistline, legs from hip to heel a little over half of her total height, long thighs and long lower "
        "legs, a tall model-like runner's proportion of about 172 cm, head small in proportion; natural and realistic, never stretched or distorted. ")
OUT = ("a white asymmetric one-shoulder-style sports crop top with secure straps on BOTH shoulders: a wide white strap on her right shoulder and a wide plain black strap on her left shoulder with a black contrast panel "
       "at the upper left chest, modest high neckline without cleavage, firm supportive thick matte opaque fabric, hem just below her ribs with her toned waist showing; white high-waisted fitted sculpting "
       "shorts, wide smooth waistband, hugging her waist and hips, hem flat around the upper-middle of her thighs, thick matte fully opaque fabric, no split; a plain charcoal-grey baseball cap; white low ankle "
       "socks; white running shoes; a black round sports watch on her LEFT wrist. No glasses, no necklace, no logos, no letters, no print. ")
STUDIO = ("Photorealistic vertical 9:16 full-body character reference photo, plain medium-grey studio backdrop, soft even light, whole body from cap to shoes in frame with a little space above and below. "
          "Camera at hip height, straight and level, far enough away that there is no perspective distortion, ")
END = "Athletic, figure-flattering, tasteful. The cap brim never shades her face. Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
rows = [[1, "mina-running-white-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png", STUDIO + "straight-on FRONT view. " + FACE + BODY + "Outfit: " + OUT +
         "She stands tall with both legs straight, one hand on her hip, soft closed-mouth smile. " + END],
        [2, "mina-running-white-sau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png", STUDIO + "three-quarter BACK view, she looks back over her shoulder at the camera. " + FACE + BODY +
         "Outfit: " + OUT + "She stands tall with both legs straight, gentle closed-mouth smile. " + END]]
def write(p, rs):
    with open(p, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(rs)
write(os.path.join(M, "gen-anh-ep02.csv"), rows)
for s in ("truoc", "sau"):
    p = os.path.join(M, "anh", f"mina-running-white-{s}.png")
    if os.path.exists(p): shutil.copy(p, os.path.join(E, "anh"))
K1 = ("Photorealistic vertical 9:16 frame of a slow-motion sports video. The woman has EXACTLY the face of the FIRST reference photo (close-up) and the hair, body and outfit of the SECOND and THIRD reference photos, "
      "with the same LONG legs, never shortened: low black ponytail under a cap, hourglass body, " + OUT +
      "Use the FOURTH reference (a rough line drawing of a different woman) ONLY for the running pose, not for face, body, clothes or socks. "
      "Pose: caught mid-stride in a relaxed natural run toward the LEFT and slightly toward the camera, front three-quarter view: front leg long and reaching to the ground, back leg bent behind her with the heel "
      "lifted, elbows bent with loose fists, torso upright and leaning very slightly forward, shoulders relaxed, ponytail streaming back. Her face is clearly visible, bright and sharp, eyes looking ahead, calm "
      "closed-mouth expression. Whole body from cap to shoes in frame with space around, camera at hip height about 6 metres away with a telephoto lens. "
      "Setting: a paved lakeside park path in bright soft daylight, fresh green grass bank behind her, a calm green lake with reflections, lush willows and trees strongly blurred in the background; one out-of-focus "
      "pale tree trunk stands close to the camera at the far right edge of the frame, not covering her. Nobody else, no signs. "
      "Look: real camera footage, shallow depth of field, natural skin texture and natural colours, nothing glossy or CGI. Exactly two arms and two legs, hands with five fingers. No text, no logos, no watermark.")
write(os.path.join(E, "gen-anh.csv"), [[1, "ep02-khung-d1.png", "9:16", "mina-mat-chuan.png;mina-running-white-truoc.png;mina-running-white-sau.png;running-the-lake-d1.png", K1]])
print("ok")
