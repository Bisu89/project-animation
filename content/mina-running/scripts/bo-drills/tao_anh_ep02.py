# Mina Running EP02 "6 Running Drills" (reel fb-223 -> goc/running-goc-02.mp4, 16,5 s). Doi canh dem -> binh minh cong vien ven song.
# Do kieu reel, may ton dang (chu du an dan 2026-12-29).
import csv, os, shutil
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models"); E = os.path.join(D, "..", "ep02-running-drills")
FACE = ("The young East Asian woman, an adult in her mid twenties, has EXACTLY the face of the FIRST reference photo (close-up): same face, slim V-shaped jawline, same dark brown almond eyes, "
        "same natural brows, same soft lips, small stud earrings, natural realistic skin with fine pores, light makeup; long glossy black hair in a low ponytail coming out under the back of her cap. ")
BODY = ("Body exactly like the SECOND reference (IGNORE its black dress, use only her figure): curvy hourglass figure, large full rounded bust, very small waist, "
        "very wide rounded hips, full round lifted glutes, strong shapely toned legs, about 166 cm. ")
OUT = ("a white body-hugging running top with three-quarter sleeves and a round crew neckline, contour seams that follow her bust and nip in at her tiny waist, hem ending exactly at the waistband "
       "so no midriff shows, thick matte fully opaque stretch fabric (not see-through, not shiny); soft blush-pink high-waisted sculpting biker shorts with a wide smooth waistband, hugging her waist, hips and thighs, "
       "inseam about 18 cm so the hem ends at MID-THIGH, no side split, thick matte fully opaque compression fabric; a plain blush-pink baseball cap; short white socks; pink running shoes with white soles; a small black sports watch on her "
       "LEFT wrist. No glasses, no earbuds, no logos, no print. ")
STUDIO = ("Photorealistic vertical 9:16 full-body character reference photo, plain light-grey studio backdrop, soft even light, whole body from cap to shoes in frame. Camera at waist height, ")
END = "Athletic, figure-flattering, tasteful, fully clothed. The cap brim never shades or hides her face. Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
rows = [[1, "mina-running-blush-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png", STUDIO + "straight-on FRONT view. " + FACE + BODY + "Outfit: " + OUT +
         "She stands relaxed, one hand on her hip, weight on one leg, soft closed-mouth smile. " + END],
        [2, "mina-running-blush-sau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png", STUDIO + "three-quarter BACK view, she looks back over her shoulder at the camera. " + FACE + BODY +
         "Outfit: " + OUT + "Gentle closed-mouth smile. " + END]]
def write(p, rs):
    with open(p, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(rs)
write(os.path.join(M, "gen-anh-ep02.csv"), rows)
for s in ("truoc", "sau"):
    p = os.path.join(M, "anh", f"mina-running-blush-{s}.png")
    if os.path.exists(p): shutil.copy(p, os.path.join(E, "anh"))
BASE = ("Photorealistic vertical 9:16 photo. The woman has EXACTLY the face of the FIRST reference photo (close-up) and the hair, body and outfit of the SECOND and THIRD reference photos: "
        "low black ponytail under a cap, curvy hourglass body, " + OUT + "Use the FOURTH reference (a rough line drawing of a different woman) ONLY for the leg and arm pose, not for face, body, clothes or place. ")
CAM = ("She moves toward the LEFT of the frame, seen from her side but turned about 25 degrees toward the camera, so her face under the cap is clearly visible, bright and sharp, looking ahead, calm focused "
       "soft closed-mouth smile. Eye-level camera at chest height about 4 metres away, her whole body from cap to shoes in frame filling about 70 percent of the frame height. ")
PLACE = ("Setting: a smooth paved riverside park running path at sunrise, a low dark metal railing along the path behind her, calm river and a hazy tree line beyond, a few green trees, soft golden light on "
         "her face and body, pale peach sky. Nobody else, no signs, no readable text. ")
LOOK = "Look: real smartphone footage, natural colours, slight grain, nothing glossy or CGI. Exactly two arms and two legs, hands with five fingers. No text, no logos, no watermark."
REF = "mina-mat-chuan.png;mina-running-blush-truoc.png;mina-running-blush-sau.png"
K1 = BASE + "Pose: a long powerful running bound just leaving the ground: front knee driven up and bent, back leg extended behind her in a natural, moderately long stride, opposite arm forward, relaxed hands. The biker shorts stay flat and smooth in place, both hems wrapped around the middle of her thighs, never riding up. " + CAM + PLACE + LOOK
K2 = (BASE + "Pose: a running A-skip drill almost on the spot: standing tall on one leg, the other knee lifted to hip height with the toes pulled up, opposite arm bent forward. " + CAM +
      "The LAST reference photo shows the SAME place and light: keep the same path, railing, river, trees and sky. " + PLACE + LOOK)
write(os.path.join(E, "gen-anh.csv"), [[1, "ep02-khung-d1.png", "9:16", REF + ";running-the-ep02-d1.png", K1],
      [2, "ep02-khung-d2.png", "9:16", REF + ";running-the-ep02-d2.png;ep02-khung-d1.png", K2]])
print("ok")
