# EP14 Upper Body (reel fb-110 -> goc/gym-goc-14.mp4, 26 s: lat pulldown, may day vai, keo cap ngoi, duoi tay sau dau day thung + selfie guong). Do: bra + legging ong loe.
# Anh mau 2 mau (A bra trang + legging loe den nhu reel, B bra tim lilac + legging loe den). Mat/dang theo bo chung content/mina-chung.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models")
FACE = ("The young East Asian woman has EXACTLY the face of the FIRST reference photo (close-up): same face, slim V-shaped jawline, same dark brown almond eyes, "
        "same natural brows, same soft lips, small stud earrings, natural realistic skin with fine pores, light makeup; long glossy black hair with soft loose waves, "
        "worn down past her shoulders. ")
BODY = ("Body exactly like the SECOND reference (IGNORE its black dress, use only her figure): curvy hourglass figure, large full rounded bust, very small waist, "
        "very wide rounded hips, full round lifted glutes, shapely legs, about 166 cm, smooth skin. ")
SET = {"white": "off-white", "lilac": "soft lilac"}
def outfit(c):
    return (f"Outfit: an {SET[c]} ribbed scoop-neck sports bra top with a cross-back, fully opaque, and high-waisted black seamless flare leggings (yoga flares, "
            "fitted through the hips and thighs, flaring at the ankles), thick and fully opaque; white crew socks and white sneakers. ").replace("an soft", "a soft")
STUDIO = ("Photorealistic vertical 9:16 full-body character reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head "
          "to shoes in frame with a little space above and below. Camera at waist height, ")
END = "Sporty, figure-flattering, tasteful, fully clothed. Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
rows = []
for k, c in enumerate(SET):
    rows.append([2*k+1, f"mina-gym-{c}fl-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
                 STUDIO + "straight-on FRONT view. " + FACE + BODY + outfit(c) + "She stands facing the camera, one hand on her hip, weight on one leg, sweet confident smile. " + END])
    rows.append([2*k+2, f"mina-gym-{c}fl-sau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png",
                 STUDIO + "three-quarter BACK view: she stands turned mostly away from the camera and looks back over her shoulder toward the camera. "
                 + FACE + BODY + outfit(c) + "Gentle smile over the shoulder. " + END])
with open(os.path.join(M, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(rows)
print("ok")





# --- Khung dau d1 + d2 (do A white, chu du an chon 2026-12-25). Ca 4 bai trong CUNG mot gym cua kinh nhin ra cay xanh.
E = os.path.join(D, "..", "ep14-upper-body"); C = "white"
BASE = ("Photorealistic vertical 9:16 photo. The woman has EXACTLY the face of the FIRST reference photo (close-up) and the hair, body and outfit of the SECOND and THIRD "
        "reference photos: long glossy black wavy hair worn down, curvy hourglass body, " + outfit(C).replace("Outfit: ", "") +
        "No glasses. Use the FOURTH reference ONLY for the pose, the machine and the camera angle, not for the face, body, clothes, hair, glasses, other people or any text. ")
GYM = ("Setting: a modern gym with tall floor-to-ceiling windows looking out onto green trees and a lawn, bright natural daylight, black strength machines, dark "
       "rubber floor. Nobody else. ")
LOOK = ("Look: real smartphone footage from a phone on a tripod a couple of metres away at chest height, natural light, slight grain, nothing glossy or CGI. "
        "Vertical 9:16. Only one person, no text, no logos, no watermark. Hands anatomically correct with five fingers. Natural skin texture.")
K1 = (BASE + "Pose: seen from a three-quarter front angle, she sits on a black lat pulldown machine with her thighs under the pads, both hands gripping the wide "
      "bar overhead with straight arms, looking at the camera with a sweet smile. Framed from above the bar to her knees. " + GYM + LOOK)
K2 = (BASE + "The FIFTH reference shows the SAME gym: keep the same windows, trees, light and floor. Pose: seen from her side, she sits upright on a low seated cable "
      "row bench, feet on the foot plate, knees slightly bent, both hands holding a V-handle attached to one cable in front of her chest, looking at the camera "
      "with a sweet smile. Her whole body in frame. " + GYM + LOOK)
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "ep14-khung-d1.png", "9:16", f"mina-mat-chuan.png;mina-gym-{C}fl-truoc.png;mina-gym-{C}fl-sau.png;the-mau-d1.png", K1])
    w.writerow([2, "ep14-khung-d2.png", "9:16", f"mina-mat-chuan.png;mina-gym-{C}fl-truoc.png;mina-gym-{C}fl-sau.png;the-mau-d2.png;ep14-khung-d1.png", K2])
print("ok khung")

# --- Khung d3 (may day vai) + d4 (duoi tay day thung): d1/d2 nua sau Muse chep reel -> nhay gym khac + troi mat. Lam clip rieng, khong mau.
K3 = (BASE.replace("Use the FOURTH reference ONLY for the pose, the machine and the camera angle, not for the face, body, clothes, hair, glasses, other people or any text. ",
      "The FOURTH reference shows the SAME gym: keep the same windows, trees, light and floor. ") +
      "Pose: seen from a three-quarter front angle, she sits upright on a black plate-loaded shoulder press machine, both hands on the handles at shoulder height, "
      "looking at the camera with a sweet confident smile. Framed from above the handles to her knees. " + GYM + LOOK)
K4 = (BASE.replace("Use the FOURTH reference ONLY for the pose, the machine and the camera angle, not for the face, body, clothes, hair, glasses, other people or any text. ",
      "The FOURTH reference shows the SAME gym: keep the same windows, trees, light and floor. ") +
      "Pose: seen from a three-quarter front angle, she stands in a split stance facing away from a black cable machine, holding a black rope attachment behind her "
      "head with both hands, elbows pointing up, the cable running from the high pulley behind her, looking at the camera with a sweet smile. Framed from above "
      "her hands to her knees. " + GYM + LOOK)
with open(os.path.join(E, "gen-anh.csv"), "a", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow([3, "ep14-khung-d3.png", "9:16", f"mina-mat-chuan.png;mina-gym-{C}fl-truoc.png;mina-gym-{C}fl-sau.png;ep14-khung-d1.png", K3])
    w.writerow([4, "ep14-khung-d4.png", "9:16", f"mina-mat-chuan.png;mina-gym-{C}fl-truoc.png;mina-gym-{C}fl-sau.png;ep14-khung-d2.png", K4])
print("ok khung d3 d4")
