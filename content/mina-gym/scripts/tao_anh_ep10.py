# EP10 Hip Mobility (reel fb-88 -> goc/gym-goc-10.mp4, 15 s, gian hong voi ghe dai). Do: ao crop dai tay om + legging liền + tat trang (khong giay).
# Anh mau 2 mau (A trang + legging xanh xo thom nhu reel, B ca bo hong phan). Mat/dang theo bo chung content/mina-chung.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models")
FACE = ("The young East Asian woman has EXACTLY the face of the FIRST reference photo (close-up): same face, slim V-shaped jawline, same dark brown almond eyes, "
        "same natural brows, same soft lips, small stud earrings, natural realistic skin with fine pores, light makeup; long glossy black hair with soft loose waves, "
        "worn down past her shoulders. ")
BODY = ("Body exactly like the SECOND reference (IGNORE its black dress, use only her figure): curvy hourglass figure, large full rounded bust, very small waist, "
        "very wide rounded hips, full round lifted glutes, shapely legs, about 166 cm, smooth skin. ")
SET = {"sage": ("a fitted white ribbed long-sleeve crop top with thumbholes", "soft sage-green"),
       "blush": ("a fitted blush-pink ribbed long-sleeve crop top with thumbholes", "matching blush-pink")}
def outfit(c):
    top, leg = SET[c]
    return (f"Outfit: {top}, opaque, ending just above her tiny waist; high-waisted {leg} seamless matte full-length leggings with a scrunch-butt seam, "
            "thick and fully opaque, hugging her hips and glutes; white ankle socks, no shoes. ")
STUDIO = ("Photorealistic vertical 9:16 full-body character reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head "
          "to feet in frame with a little space above and below. Camera at waist height, ")
END = "Sporty, figure-flattering, tasteful, fully clothed. Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
rows = []
for k, c in enumerate(SET):
    rows.append([2*k+1, f"mina-gym-{c}ls-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
                 STUDIO + "straight-on FRONT view. " + FACE + BODY + outfit(c) + "She stands facing the camera, one hand on her hip, weight on one leg, sweet confident smile. " + END])
    rows.append([2*k+2, f"mina-gym-{c}ls-sau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png",
                 STUDIO + "three-quarter BACK view: she stands turned mostly away from the camera and looks back over her shoulder toward the camera. "
                 + FACE + BODY + outfit(c) + "Gentle smile over the shoulder. " + END])
with open(os.path.join(M, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(rows)
print("ok")

# --- Khung dau d1 (do A sage, chu du an chon 2026-12-25)
E = os.path.join(D, "..", "ep10-hip-mobility"); C = "sage"
K1 = ("Photorealistic vertical 9:16 photo. The woman has EXACTLY the face of the FIRST reference photo (close-up) and the hair, body and outfit of the SECOND and THIRD "
      "reference photos: long glossy black wavy hair worn down, curvy hourglass body, " + outfit(C).replace("Outfit: ", "") +
      "Use the FOURTH reference ONLY for the pose, the bench position and the camera angle, not for the face, body, clothes, hair, people or any text. "
      "Pose: seen in three-quarter back view, she stands beside a long low dark-grey bench along the wall, one foot planted up on the bench, one hand resting on the white wall, "
      "looking back over her shoulder at the camera with a sweet smile. Setting: a minimalist modern apartment corner, smooth warm-white walls with a soft wall-light glow, "
      "a long low dark-grey bench along the wall, a dark grey sofa at the left edge, a dark grey floor mat on light tiles. Nobody else. "
      "Look: real smartphone footage from a phone on a tripod a few metres away at waist height, soft warm indoor light, slight grain, nothing glossy or CGI. Her whole body "
      "in frame from head to feet with space around, vertical 9:16. Only one person, no text, no logos, no watermark. Hands anatomically correct with five fingers. Natural skin texture.")
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "ep10-khung-d1.png", "9:16", f"mina-mat-chuan.png;mina-gym-{C}ls-truoc.png;mina-gym-{C}ls-sau.png;the-mau-d1.png", K1])
print("ok khung")

# --- Khung dau d2 rieng (clip 2 tu @cuoi bi Muse chan vi canh quay lung sat): nghieng 3/4 truoc, khung rong
K2 = ("Photorealistic vertical 9:16 photo. The woman has EXACTLY the face of the FIRST reference photo (close-up) and the hair, body and outfit of the SECOND and THIRD "
      "reference photos: long glossy black wavy hair worn down, curvy hourglass body, " + outfit(C).replace("Outfit: ", "") +
      "The FOURTH reference shows the SAME room: keep the same walls, wall light, long low dark-grey bench, sofa and mat exactly. "
      "Pose: seen in three-quarter FRONT view, turned mostly toward the camera, she stands beside the bench with one foot resting on top of the bench to her side, "
      "both hands on her hips, a calm sweet smile at the camera. Wide shot from a few metres away so the room is visible around her. "
      "Look: real smartphone footage from a phone on a tripod at waist height, soft warm indoor light, slight grain, nothing glossy or CGI. Her whole body in frame "
      "from head to feet with space around, vertical 9:16. Only one person, no text, no logos, no watermark. Hands anatomically correct with five fingers. Natural skin texture.")
with open(os.path.join(E, "gen-anh.csv"), "a", newline="", encoding="utf-8-sig") as f:
    csv.writer(f).writerow([2, "ep10-khung-d2.png", "9:16", f"mina-mat-chuan.png;mina-gym-{C}ls-truoc.png;mina-gym-{C}ls-sau.png;ep10-khung-d1.png", K2])
print("ok khung d2")
