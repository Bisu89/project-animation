# EP09 Cable Legs (reel fb-83 -> goc/gym-goc-09.mp4): hoodie crop rong + biker xam. Mina KHÔNG cơ bắp.
# Anh mau 2 mau (A xanh teal nhu reel, B tim lilac). Mặt/dáng theo bộ chung content/mina-chung (mina-mat-chuan + mina-dang-chuan-*).
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models")
FACE = ("The young East Asian woman has EXACTLY the face of the FIRST reference photo (close-up): same face, slim V-shaped jawline, same dark brown almond eyes, "
        "same natural brows, same soft lips, small stud earrings, natural realistic skin with fine pores, light makeup; long glossy black hair with soft loose waves, "
        "worn down past her shoulders. ")
BODY = ("Body exactly like the SECOND reference (IGNORE its black dress, use only her figure): curvy hourglass figure, large full rounded bust, very small waist, "
        "very wide rounded hips, full round lifted glutes, shapely legs, about 166 cm. Soft feminine slender arms, shoulders and back with smooth skin, lightly toned, "
        "NOT muscular, no visible muscle definition, no visible abs. ")
HD = {"teal": "deep teal-green", "lilac": "soft lilac"}
def outfit(c):
    return (f"Outfit: an oversized cropped {HD[c]} cotton fleece pullover hoodie, thick and opaque, ending just above her tiny waist; high-waisted light grey seamless "
            "matte biker shorts, mid-thigh length, thick and fully opaque, hugging her hips and glutes; white crew socks and white chunky sneakers. ")
JS = HD
STUDIO = ("Photorealistic vertical 9:16 full-body character reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head "
          "to shoes in frame with a little space above and below. Camera at waist height, ")
END = "Sporty, figure-flattering, tasteful, fully clothed. Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
rows = []
for k, c in enumerate(JS):
    rows.append([2*k+1, f"mina-gym-{c}hd-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
                 STUDIO + "straight-on FRONT view. " + FACE + BODY + outfit(c) + "She stands facing the camera, both hands lightly holding the hood strings, weight on one leg, sweet confident smile. " + END])
    rows.append([2*k+2, f"mina-gym-{c}hd-sau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png",
                 STUDIO + "three-quarter BACK view: she stands turned mostly away from the camera "
                 "and looks back over her shoulder toward the camera. " + FACE + BODY.replace("SECOND reference (IGNORE its black dress","SECOND reference (IGNORE its black dress") + outfit(c) + "Gentle smile over the shoulder. " + END])
with open(os.path.join(M, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(rows)
print("ok")


# --- Khung dau d1 (do A teal, chu du an chon)
E = os.path.join(D, "..", "ep09-cable-legs"); C = "teal"
K1 = ("Photorealistic vertical 9:16 photo. The woman has EXACTLY the face of the FIRST reference photo (close-up) and the hair, body and outfit of the SECOND and THIRD "
      "reference photos: long glossy black wavy hair worn down, curvy hourglass body with soft feminine NOT muscular arms and legs, " + outfit(C).replace("Outfit: ", "") +
      "Use the FOURTH reference ONLY for the pose and camera angle, not for the face, body, clothes, room, people or any text. "
      "Pose: she stands facing the camera a step in front of a tall grey dual cable crossover machine, both hands lifting the hood strings near her chin, weight on one leg, "
      "a sweet confident smile. Setting: a big dark warehouse gym at night, polished dark concrete floor with reflections, a black wall behind with a large abstract graffiti mural "
      "in orange and cream brush strokes (NO letters, NO words, NO logo), racks of dumbbells and bright white work lights in the background. Nobody else. "
      "Look: real smartphone footage from a phone on a tripod a few metres away at waist height, natural gym light, slight grain, nothing glossy or CGI. Her whole body in frame "
      "from head to shoes with space around, vertical 9:16. Only one person, no text, no logos, no watermark. Hands anatomically correct with five fingers. Natural skin texture.")
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "ep09-khung-d1.png", "9:16", f"mina-mat-chuan.png;mina-gym-{C}hd-truoc.png;mina-gym-{C}hd-sau.png;the-mau-d1.png", K1])
print("ok khung")
