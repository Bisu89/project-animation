# EP15 Glute Kickback Machine (reel fb-99 -> goc/gym-goc-15.mp4, 26,3 s: may da mong dung, quay sau lung). Do: ao hai day cham bi + quan biker.
# Anh mau 2 mau (A hong phan cham bi trang nhu reel, B xanh baby cham bi trang). Mat/dang theo bo chung content/mina-chung.
# Khung d1: doi goc may sang nghieng 3/4 truoc (thay mat), toan than, khong quay sau lung.
import csv, os, shutil
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models"); E = os.path.join(D, "..", "ep15-glute-kickback")
FACE = ("The young East Asian woman has EXACTLY the face of the FIRST reference photo (close-up): same face, slim V-shaped jawline, same dark brown almond eyes, "
        "same natural brows, same soft lips, small stud earrings, natural realistic skin with fine pores, light makeup; long glossy black hair worn down, "
        "straight with soft ends, past her shoulders. ")
BODY = ("Body exactly like the SECOND reference (IGNORE its black dress, use only her figure): curvy hourglass figure, large full rounded bust, very small waist, "
        "very wide rounded hips, full round lifted glutes, shapely legs, about 166 cm, smooth skin. ")
SET = {"pinkdot": "dusty pink", "bluedot": "baby blue"}
def outfit(c):
    return (f"Outfit: a fitted {SET[c]} camisole sports top with thin spaghetti straps and a small white polka-dot print, ending at the waistband, thick and fully "
            f"opaque; matching high-waisted {SET[c]} seamless biker shorts, mid-thigh length, thick matte fully opaque fabric (not see-through, not shiny); "
            "white knee-high crew socks and chunky white-and-grey running sneakers. No gloves. ")
STUDIO = ("Photorealistic vertical 9:16 full-body character reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head "
          "to shoes in frame with a little space above and below. Camera at waist height, ")
END = "Sporty, figure-flattering, tasteful, fully clothed. Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
rows = []
for k, c in enumerate(SET):
    rows.append([2*k+1, f"mina-gym-{c}-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
                 STUDIO + "straight-on FRONT view. " + FACE + BODY + outfit(c) + "She stands facing the camera, one hand on her hip, weight on one leg, sweet confident smile. " + END])
    rows.append([2*k+2, f"mina-gym-{c}-sau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png",
                 STUDIO + "three-quarter BACK view: she stands turned mostly away from the camera and looks back over her shoulder toward the camera. "
                 + FACE + BODY + outfit(c) + "Gentle smile over the shoulder. " + END])
with open(os.path.join(M, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(rows)
print("ok mau")

# --- Khung dau d1 (do A pinkdot; neu chu du an chon B thi doi C va gen lai).
C = "pinkdot"
for n in (f"mina-gym-{C}-truoc.png", f"mina-gym-{C}-sau.png"):
    p = os.path.join(M, "anh", n)
    if os.path.exists(p): shutil.copy(p, os.path.join(E, "anh", n))
BASE = ("Photorealistic vertical 9:16 photo. The woman has EXACTLY the face of the FIRST reference photo (close-up) and the hair, body and outfit of the SECOND and THIRD "
        "reference photos: long glossy black hair worn down, curvy hourglass body, " + outfit(C).replace("Outfit: ", "") +
        "Use the FOURTH reference ONLY for the machine and her hand position, NOT for the camera angle, the face, body, clothes, hair, gloves, other people or any text. ")
GYM = ("Setting: a large modern commercial gym, ceiling painted with bold diagonal stripes of coral pink, orange and royal blue with round downlights, rows of black "
       "strength machines, dark rubber floor. Nobody else in the shot. No brand names or logos anywhere. ")
LOOK = ("Look: real smartphone footage from a phone on a tripod about 3 metres away at hip height, natural gym light, slight grain, nothing glossy or CGI. "
        "Vertical 9:16. Only one person, no text, no logos, no watermark. Hands anatomically correct with five fingers. Natural skin texture.")
K1 = (BASE + "Pose and angle: a black standing glute kickback machine with a ridged metal foot platform, padded roller arm and two overhead handles. The camera is exactly at her SIDE, perpendicular to her body "
      "(pure side view, like a gym tutorial filmed from the side): the machine is on the LEFT of the frame, she faces left toward it, her body in clean profile, her "
      "face in profile turned slightly toward the camera so it is clearly visible. She stands on the "
      "platform, both hands gripping the overhead handles, upper body leaning slightly forward with a straight back, the padded roller pressed against the BACK of "
      "her right thigh just above the knee, right knee under her hip, ready to push the roller back, turning her face a little toward the camera with a soft closed-mouth smile. Her whole body from head to "
      "sneakers in frame with space around her, medium-wide shot at hip height, not close-up, the camera never centered on her hips. " + GYM + LOOK)
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "ep15-khung-d1.png", "9:16", f"mina-mat-chuan.png;mina-gym-{C}-truoc.png;mina-gym-{C}-sau.png;the-mau-d1.png", K1])
print("ok khung")
