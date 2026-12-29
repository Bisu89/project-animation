# EP19 Smith Press (reel fb-156 -> goc/gym-goc-19.mp4, 15,4 s: di vao may Smith, ngoi ghe, day vai thanh Smith, quay sau lung + guong phia truoc).
# Do giong reel: ao ong (bandeau) the thao xanh reu + quan ni ong rong kem cap cao, toc buoi thap.
import csv, os, shutil
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models"); E = os.path.join(D, "..", "ep19-smith-press")
FACE = ("The young East Asian woman has EXACTLY the face of the FIRST reference photo (close-up): same face, slim V-shaped jawline, same dark brown almond eyes, "
        "same natural brows, same soft lips, small stud earrings, natural realistic skin with fine pores, light makeup; glossy black hair tied in a neat low messy bun "
        "at the nape with a few loose face-framing strands, no bangs. ")
BODY = ("Body exactly like the SECOND reference (IGNORE its black dress, use only her figure): curvy hourglass figure, large full rounded bust, very small waist, "
        "very wide rounded hips, full round lifted glutes, shapely legs, about 166 cm, smooth skin. ")
C = "sagewl"
def outfit():
    return ("Outfit: a sage-green strapless bandeau sports top with a thick supportive band, snug and fully covering the bust, ending above the navel; "
            "high-waisted cream wide-leg sweatpants with a soft drawstring waistband, fitted over the hips and flowing wide to the ankles, thick matte fully "
            "opaque fabric (not see-through, not shiny); chunky white-and-silver sneakers. No glasses, no watch, no gloves, no text or logos on any clothing. ")
STUDIO = ("Photorealistic vertical 9:16 full-body character reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head "
          "to shoes in frame with a little space above and below. Camera at waist height, ")
END = "Sporty, figure-flattering, tasteful, fully clothed. Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
rows = [[1, f"mina-gym-{C}-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
         STUDIO + "straight-on FRONT view. " + FACE + BODY + outfit() + "She stands facing the camera, one hand on her hip, weight on one leg, sweet confident smile. " + END],
        [2, f"mina-gym-{C}-sau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png",
         STUDIO + "three-quarter BACK view: she stands turned mostly away from the camera and looks back over her shoulder toward the camera. "
         + FACE + BODY + outfit() + "Gentle smile over the shoulder. " + END]]
with open(os.path.join(M, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(rows)
print("ok mau")

# --- Khung dau d1: tua thanh may chay tao dang (nhu reel 0-1 s), gym toi ban dem, cay nhiet doi sau kinh.
for n in (f"mina-gym-{C}-truoc.png", f"mina-gym-{C}-sau.png"):
    p = os.path.join(M, "anh", n)
    if os.path.exists(p): shutil.copy(p, os.path.join(E, "anh", n))
BASE = ("Photorealistic vertical 9:16 photo. The woman has EXACTLY the face of the FIRST reference photo (close-up) and the hair, body and outfit of the SECOND and THIRD "
        "reference photos: glossy black hair in a low messy bun, curvy hourglass body, " + outfit().replace("Outfit: ", ""))
GYM = ("Setting: a bright modern industrial gym in daytime, a black Smith machine with a flat padded bench with no backrest, a straight bar with a few black "
       "plates resting in the hooks at her shoulder height, a big wall mirror right in front of the machine, grey corrugated ceiling with red trim, black rubber "
       "floor, other machines in the background. Nobody else in the shot. No brand names, logos or readable text anywhere. ")
LOOK = ("Look: real smartphone footage from a phone on a tripod about 3 metres away at chest height, daylight, slight grain, nothing glossy or CGI. "
        "Vertical 9:16. Only one person, no text, no logos, no watermark. Hands anatomically correct with five fingers. Natural skin texture.")
K1 = (BASE + "Use the FOURTH reference ONLY for the place: SAME Smith machine, SAME flat padded bench WITHOUT any backrest, same mirror, same gym, same "
      "camera position, keep them identical (ignore the woman's pose in it). Pose and angle: she stands inside the Smith machine just beside the flat bench, "
      "a glamorous confident pose: one arm raised gripping the bar above her head, the other hand resting on her hip, weight shifted onto one leg so her "
      "hourglass S-curve shows, looking back over her shoulder at the camera with a soft confident closed-mouth smile. Camera behind her at a three-quarter "
      "back-side angle at chest height, her face clearly visible in three-quarter view. Her whole body from head to sneakers, the bench and the Smith machine "
      "in frame, medium-wide shot, not close-up, nothing centred on her hips. " + GYM + LOOK)
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "ep19-khung-d1.png", "9:16", f"mina-mat-chuan.png;mina-gym-{C}-truoc.png;mina-gym-{C}-sau.png;ep19-d2-dau.png", K1])
print("ok khung")
