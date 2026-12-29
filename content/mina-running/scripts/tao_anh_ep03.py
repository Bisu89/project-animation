# Mina Running EP03 "Run Like You Fly" (reel fb-223 -> goc/running-goc-03.mp4). Lam lai kieu moi: chay tien len, 3 dong tac. Canh: duong ven song hoang hon.
# Do ao trang + biker hong, ban CHAN DAI (gen dung thang -> chan_dai.py).
import csv, os, shutil
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models"); E = os.path.join(D, "..", "ep03-run-like-you-fly")
FACE = ("The young East Asian woman, an adult in her mid twenties, has EXACTLY the face of the FIRST reference photo (close-up): same face, slim V-shaped jawline, same dark brown almond eyes, "
        "same natural brows, same soft lips, small stud earrings, natural realistic skin with fine pores, light makeup; long glossy black hair in a low ponytail coming out under the back of her cap. ")
BODY = ("Body shape like the SECOND reference (IGNORE its black dress, use only her figure): curvy hourglass figure, large full rounded bust, very small waist, wide rounded hips, full round lifted glutes. "
        "Her legs are noticeably LONG and slender-toned, clearly longer than in the SECOND reference: high waistline, legs from hip to heel a little over half of her total height, long thighs and long lower "
        "legs, a tall model-like runner's proportion of about 172 cm, head small in proportion; natural and realistic, never stretched or distorted. ")
OUT = ("a white body-hugging running top with three-quarter sleeves and a round crew neckline, contour seams that nip in at her small waist, hem ending exactly at the waistband so no midriff shows, thick matte fully "
       "opaque stretch fabric; soft blush-pink high-waisted fitted biker shorts with a wide smooth waistband sitting high on her waist, hem flat around the upper-middle of her thighs, no split, thick matte fully opaque "
       "fabric; a plain blush-pink baseball cap; low white ankle socks; pink running shoes with white soles; a black round sports watch on her LEFT wrist. No glasses, no necklace, no logos, no letters, no print. ")
STUDIO = ("Photorealistic vertical 9:16 full-body character reference photo, plain medium-grey studio backdrop, soft even light, whole body from cap to shoes in frame with a little space above and below. "
          "Camera at hip height, straight and level, far enough away that there is no perspective distortion, ")
END = "Athletic, figure-flattering, tasteful. The cap brim never shades her face. Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
rows = [[1, "mina-running-pink-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png", STUDIO + "straight-on FRONT view. " + FACE + BODY + "Outfit: " + OUT +
         "She stands tall with both legs straight, one hand on her hip, soft closed-mouth smile. " + END],
        [2, "mina-running-pink-sau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png", STUDIO + "three-quarter BACK view, she looks back over her shoulder at the camera. " + FACE + BODY +
         "Outfit: " + OUT + "She stands tall with both legs straight, gentle closed-mouth smile. " + END]]
def write(p, rs):
    with open(p, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(rs)
write(os.path.join(M, "gen-anh-ep03.csv"), rows)
for s in ("truoc", "sau"):
    p = os.path.join(M, "anh", f"mina-running-pink-{s}.png")
    if os.path.exists(p): shutil.copy(p, os.path.join(E, "anh"))
K1 = ("Photorealistic vertical 9:16 frame of a slow-motion sports video. The woman has EXACTLY the face of the FIRST reference photo (close-up) and the hair, body and outfit of the SECOND and THIRD reference photos, "
      "with the same LONG legs, never shortened: low black ponytail under a cap, hourglass body, " + OUT +
      "Use the FOURTH reference (a rough line drawing of a different woman) ONLY for the leg and arm pose, not for face, body, clothes, socks or place. "
      "Pose: frozen at the highest point of a long flying running bound toward the LEFT: BOTH feet clearly off the ground with a soft shadow below, front knee driven up to hip height with the lower leg hanging down, back leg "
      "stretched long and almost straight behind her, front arm bent, other arm reaching back, relaxed hands, chest upright, ponytail floating behind. The biker shorts stay flat and smooth around both thighs, never riding up. She is "
      "seen from her side but turned about 25 degrees toward the camera, her face clearly visible, bright and sharp, eyes looking ahead, calm soft closed-mouth smile. Whole body from cap to both shoes in frame with space "
      "all around, the figure in the middle, camera at hip height about 6 metres away with a telephoto lens. "
      "Setting: a wide smooth paved riverside path at golden sunset, low dark metal railing and calm river shimmering gold behind her, hazy tree line, a few green trees strongly blurred, warm low sun behind her making a golden "
      "rim light on her hair, shoulders and legs, with soft fill light keeping her face bright. Nobody else, no signs. "
      "Look: real camera footage, shallow depth of field, natural skin texture and natural colours, nothing glossy or CGI. Exactly two arms and two legs, hands with five fingers. No text, no logos, no watermark.")
write(os.path.join(E, "gen-anh.csv"), [[1, "ep03-khung-d1.png", "9:16", "mina-mat-chuan.png;mina-running-pink-truoc.png;mina-running-pink-sau.png;running-fly-d1.png", K1]])
print("ok")
