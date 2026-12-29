# EP11 RDL (reel fb-103 -> goc/gym-goc-11.mp4, 18,6 s: tao dang truoc may Smith + RDL ta don). Do: ao bra the thao lien + quan biker cap cao lien mau + giay.
# Anh mau 2 mau (A be latte nhu reel, B nau mocha). Mat/dang theo bo chung content/mina-chung.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models")
FACE = ("The young East Asian woman has EXACTLY the face of the FIRST reference photo (close-up): same face, slim V-shaped jawline, same dark brown almond eyes, "
        "same natural brows, same soft lips, small stud earrings, natural realistic skin with fine pores, light makeup; long glossy black hair with soft loose waves, "
        "worn down past her shoulders. ")
BODY = ("Body exactly like the SECOND reference (IGNORE its black dress, use only her figure): curvy hourglass figure, large full rounded bust, very small waist, "
        "very wide rounded hips, full round lifted glutes, shapely legs, about 166 cm, smooth skin. ")
SET = {"latte": "soft latte-beige", "mocha": "warm mocha-brown"}
def outfit(c):
    return (f"Outfit: a matching {SET[c]} seamless ribbed set: a supportive scoop-neck sports bra top with wide straps, fully opaque, and high-waisted "
            "seamless matte biker shorts, mid-thigh length, thick and fully opaque, hugging her hips and glutes; white crew socks and white low-top training sneakers. ")
STUDIO = ("Photorealistic vertical 9:16 full-body character reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head "
          "to shoes in frame with a little space above and below. Camera at waist height, ")
END = "Sporty, figure-flattering, tasteful, fully clothed. Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
rows = []
for k, c in enumerate(SET):
    rows.append([2*k+1, f"mina-gym-{c}set-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
                 STUDIO + "straight-on FRONT view. " + FACE + BODY + outfit(c) + "She stands facing the camera, one hand on her hip, weight on one leg, sweet confident smile. " + END])
    rows.append([2*k+2, f"mina-gym-{c}set-sau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png",
                 STUDIO + "three-quarter BACK view: she stands turned mostly away from the camera and looks back over her shoulder toward the camera. "
                 + FACE + BODY + outfit(c) + "Gentle smile over the shoulder. " + END])
with open(os.path.join(M, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(rows)
print("ok")


# --- Khung dau d1 (do A latte, chu du an chon 2026-12-25). Goc nghieng 3/4 truoc, may ngang hong, khung rong (tranh bi Muse chan nhu EP10).
E = os.path.join(D, "..", "ep11-rdl"); C = "latte"
K1 = ("Photorealistic vertical 9:16 photo. The woman has EXACTLY the face of the FIRST reference photo (close-up) and the hair, body and outfit of the SECOND and THIRD "
      "reference photos: long glossy black wavy hair worn down, curvy hourglass body, " + outfit(C).replace("Outfit: ", "") +
      "Use the FOURTH reference ONLY for the gym type and the dumbbells, not for the face, body, clothes, hair, camera angle, people or any text. "
      "Pose: she stands tall in three-quarter FRONT view, her side mostly toward the camera and turned slightly toward it, holding a hex dumbbell in each hand at the front "
      "of her thighs, feet hip-width apart, looking at the camera with a sweet confident smile. Setting: a modern bright gym, black Smith machine and racks behind her, "
      "white ceiling with round downlights and a black ceiling fan, mirrors, dark rubber floor. Nobody else. "
      "Look: real smartphone footage from a phone on a tripod a few metres away at waist height, wide shot, natural gym light, slight grain, nothing glossy or CGI. "
      "Her whole body in frame from head to shoes with space around, vertical 9:16. Only one person, no text, no logos, no watermark. Hands anatomically correct with five fingers. Natural skin texture.")
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "ep11-khung-d1.png", "9:16", f"mina-mat-chuan.png;mina-gym-{C}set-truoc.png;mina-gym-{C}set-sau.png;the-mau-d1.png", K1])
print("ok khung")
