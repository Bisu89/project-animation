# Mina Action EP01 "Hip Mobility for High Kicks" (reel fb-176 -> goc/action-goc-01.mp4, 23,9 s, 4 bai gian hong).
# Chu du an doi reel 2026-12-28: bo reel doi dich fb-160 (de danh EP02), lam reel gian hong cho da cao - mot minh, khong HLV.
# Do: croptop ong hong KHONG DAY, KHONG TAY (chu du an doi 2026-12-28) + short Muay Thai den vien trang, chan tran, toc duoi ngua cao.
import csv, os, shutil
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models"); E = os.path.join(D, "..", "ep01-first-round")
FACE = ("The young East Asian woman has EXACTLY the face of the FIRST reference photo (close-up): same face, slim V-shaped jawline, same dark brown almond eyes, "
        "same natural brows, same soft lips, small stud earrings, natural realistic skin with fine pores, light makeup; long glossy black hair pulled back in a "
        "high ponytail tied with a black elastic, a few soft face-framing strands. ")
BODY = ("Body exactly like the SECOND reference (IGNORE its black dress, use only her figure): curvy hourglass figure, large full rounded bust, very small waist, "
        "very wide rounded hips, full round lifted glutes, strong shapely toned legs, about 166 cm, smooth skin. ")
C = "pinkmt"
OUTFIT = ("Outfit: a soft pink STRAPLESS bandeau crop top (tube top) with NO straps and NO sleeves, a straight neckline straight across her chest well above any "
          "cleavage, shoulders and arms completely bare, the top fitted and firmly supportive like a sports bandeau, ending just below her ribs so a strip of her "
          "midriff shows, plain with no print, thick matte fully opaque fabric (not see-through, not shiny), sitting securely in place and never slipping; black "
          "Muay Thai shorts with white trim and a white waistband, mid-thigh length, loose-cut athletic fabric, matte and fully opaque; bare feet, no shoes, no "
          "socks. No gloves, no hand wraps, no glasses, no jewellery except the small stud earrings. ")
STUDIO = ("Photorealistic vertical 9:16 full-body character reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head "
          "to bare feet in frame with a little space above and below. Camera at waist height, ")
END = "Athletic, figure-flattering, tasteful, fully clothed. Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
rows = [[1, f"mina-action-{C}-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
         STUDIO + "straight-on FRONT view. " + FACE + BODY + OUTFIT + "She stands facing the camera in a relaxed fighting stance, one hand on her hip, weight on one leg, calm confident closed-mouth smile. " + END],
        [2, f"mina-action-{C}-sau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png",
         STUDIO + "three-quarter BACK view showing her bare shoulders, the straight back edge of the bandeau top and the shorts: she stands turned mostly away from the camera and looks back over her "
         "shoulder toward the camera. " + FACE + BODY + OUTFIT + "Gentle closed-mouth smile over the shoulder, high ponytail falling down her back. " + END]]
with open(os.path.join(M, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(rows)
print("ok mau")

# --- Khung dau 4 clip: d1 hook da cao canh bao, d2 ngoi san bai 1+2, d3 squat sau bai 3, d4 ngoi 90-90 bai 4.
for n in (f"mina-action-{C}-truoc.png", f"mina-action-{C}-sau.png"):
    p = os.path.join(M, "anh", n)
    if os.path.exists(p): shutil.copy(p, os.path.join(E, "anh", n))
BASE = ("Photorealistic vertical 9:16 photo. The woman has EXACTLY the face of the FIRST reference photo (close-up) and the hair, body and outfit of the SECOND and "
        "THIRD reference photos: high black ponytail, curvy hourglass body, " + OUTFIT.replace("Outfit: ", ""))
GYM = ("Setting: a real Muay Thai gym by day. A large wall mirror on the left, a wall rack of worn red and black boxing gloves and kick pads behind her, grey rubber "
       "mat floor, tall windows with daylight and green trees outside, a black leather heavy bag hanging on a chain. Nobody else in the shot. No brand names, logos, "
       "numbers or readable text anywhere. ")
LOOK = ("Look: real smartphone footage from a phone on a tripod about 3 metres away, natural daylight, slight grain, nothing glossy or CGI. "
        "Vertical 9:16. Only one person, no text, no logos, no watermark. Hands anatomically correct with five fingers. Natural skin texture. "
        "The bandeau top stays firmly in place covering her chest and ribs, never slipping.")
SAME = ("The LAST reference photo shows the SAME gym and the SAME camera position: keep the same mirror, glove rack, grey mat floor, windows and hanging heavy bag. ")
REF3 = f"mina-mat-chuan.png;mina-action-{C}-truoc.png;mina-action-{C}-sau.png"
K1 = (BASE + "Pose and angle: she stands side-on to the camera (three-quarter front angle) one step from the hanging black heavy bag, her left hand resting lightly "
      "on the bag for balance, her right leg lifted high in a straight front kick, knee almost straight, foot at her own head height, torso upright, right arm back "
      "for balance. Her face clearly visible, focused, mouth closed. Her whole body and the bag in frame, medium-wide shot, camera at chest height, never low, "
      "not close-up. " + GYM + LOOK)
FLOOR = ("Camera on a tripod on the floor at hip height looking straight across the mat (NOT from above, NOT tilted up), her whole body in frame from head to feet, "
         "medium-wide shot, not close-up. Her face clearly visible, turned toward the camera, calm focused look with a soft closed-mouth smile. ")
K2 = (BASE + "Pose and angle: she sits on the grey mat seen from her SIDE, leaning back on both hands planted behind her, her left leg bent with the foot flat on "
      "the mat, her right knee lifted high toward her chest with the foot off the floor, hip flexor working. " + FLOOR + SAME + GYM + LOOK)
K3 = (BASE + "Pose and angle: a deep wide sumo squat on the grey mat, seen from the FRONT: feet much wider than her shoulders, toes turned out, hips sunk low, "
      "knees pushed open, back upright, both hands pressing on the inside of her thighs. " + FLOOR.replace('seen from her SIDE, ', '') + SAME + GYM + LOOK)
K4 = (BASE + "Pose and angle: she sits on the grey mat in the 90-90 hip position seen from her SIDE: front leg bent 90 degrees in front of her, back leg bent 90 "
      "degrees behind her, both shins flat on the mat, torso upright, hands resting lightly on the mat beside her. A wider shot with plenty of mat and the gym "
      "around her. " + FLOOR + SAME + GYM + LOOK)
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "ep01-khung-d1.png", "9:16", REF3, K1])
    for i, k in ((2, K2), (3, K3), (4, K4)):
        w.writerow([i, f"ep01-khung-d{i}.png", "9:16", REF3 + ";ep01-khung-d1.png", k])
print("ok khung")
