# EP12 Cable Kickback (reel fb-105 -> goc/gym-goc-12.mp4, 11,3 s: kickback cap co dai co chan, quay nghieng). Do: bra the thao + quan short chay bo xe ta + day co chan.
# Anh mau 2 mau (A den nhu reel, B trang + short hong phan). Mat/dang theo bo chung content/mina-chung.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models")
FACE = ("The young East Asian woman has EXACTLY the face of the FIRST reference photo (close-up): same face, slim V-shaped jawline, same dark brown almond eyes, "
        "same natural brows, same soft lips, small stud earrings, natural realistic skin with fine pores, light makeup; long glossy black hair with soft loose waves, "
        "worn down past her shoulders. ")
BODY = ("Body exactly like the SECOND reference (IGNORE its black dress, use only her figure): curvy hourglass figure, large full rounded bust, very small waist, "
        "very wide rounded hips, full round lifted glutes, shapely legs, about 166 cm, smooth skin. ")
SET = {"black": ("black", "black"), "pink": ("white", "soft baby-pink")}
def outfit(c):
    top, sh = SET[c]
    return (f"Outfit: a {top} racerback sports bra top, fully opaque; loose {sh} lightweight running shorts with side slits over built-in liner shorts, high-waisted, "
            "fully opaque; white crew socks and white-and-grey running sneakers. ")
STUDIO = ("Photorealistic vertical 9:16 full-body character reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head "
          "to shoes in frame with a little space above and below. Camera at waist height, ")
END = "Sporty, figure-flattering, tasteful, fully clothed. Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
rows = []
for k, c in enumerate(SET):
    rows.append([2*k+1, f"mina-gym-{c}run-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
                 STUDIO + "straight-on FRONT view. " + FACE + BODY + outfit(c) + "She stands facing the camera, one hand on her hip, weight on one leg, sweet confident smile. " + END])
    rows.append([2*k+2, f"mina-gym-{c}run-sau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png",
                 STUDIO + "three-quarter BACK view: she stands turned mostly away from the camera and looks back over her shoulder toward the camera. "
                 + FACE + BODY + outfit(c) + "Gentle smile over the shoulder. " + END])
with open(os.path.join(M, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(rows)
print("ok")



# --- Khung dau d1 (do A den, chu du an chon 2026-12-25). Quay nghieng ngang hong nhu reel, khong quay sau lung.
E = os.path.join(D, "..", "ep12-cable-kickback"); C = "black"
K1 = ("Photorealistic vertical 9:16 photo. The woman has EXACTLY the face of the FIRST reference photo (close-up) and the hair, body and outfit of the SECOND and THIRD "
      "reference photos: long glossy black wavy hair worn down, curvy hourglass body, " + outfit(C).replace("Outfit: ", "") +
      "A black padded ankle strap on her left ankle, clipped to the low pulley of the cable machine by one thin black cable. "
      "Use the FOURTH reference ONLY for the pose, the machine and the camera angle, not for the face, body, clothes, hair, other people or any text. "
      "Pose: seen from her side, she stands facing a tall black cable machine on the right, leaning forward slightly with both arms straight holding the machine frame, "
      "the strapped leg slightly behind her, turning her head to look at the camera with a playful sweet smile. Setting: a bright modern gym, a long glowing blue LED band "
      "along the wall and an orange stripe near the ceiling, black racks and machines, dark rubber floor. Nobody else in the gym. "
      "Look: real smartphone footage from a phone on a tripod a few metres away at waist height, natural gym light, slight grain, nothing glossy or CGI. Her whole body "
      "in frame from head to shoes with space around, vertical 9:16. Only one person, no text, no logos, no watermark. Hands anatomically correct with five fingers. Natural skin texture.")
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "ep12-khung-d1.png", "9:16", f"mina-mat-chuan.png;mina-gym-{C}run-truoc.png;mina-gym-{C}run-sau.png;the-mau-d1.png", K1])
print("ok khung")
