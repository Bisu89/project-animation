# EP13 Hourglass Cable (reel fb-98 -> goc/gym-goc-13.mp4, 25,2 s: hook tua gia ta + kickback cap + lunge cap + squat cap). Do: bra + legging dai lien mau.
# Anh mau 2 mau (A xam tro nhu reel, B xanh da troi nhat). Mat/dang theo bo chung content/mina-chung.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models")
FACE = ("The young East Asian woman has EXACTLY the face of the FIRST reference photo (close-up): same face, slim V-shaped jawline, same dark brown almond eyes, "
        "same natural brows, same soft lips, small stud earrings, natural realistic skin with fine pores, light makeup; long glossy black hair with soft loose waves, "
        "worn down past her shoulders. ")
BODY = ("Body exactly like the SECOND reference (IGNORE its black dress, use only her figure): curvy hourglass figure, large full rounded bust, very small waist, "
        "very wide rounded hips, full round lifted glutes, shapely legs, about 166 cm, smooth skin. ")
SET = {"ash": "light ash-grey", "sky": "pale sky-blue"}
def outfit(c):
    return (f"Outfit: a matching {SET[c]} seamless set: a scoop-neck sports bra top with thin double straps, fully opaque, and high-waisted seamless matte full-length "
            "leggings with a contour seam, thick and fully opaque, hugging her hips and glutes; white crew socks and cream chunky sneakers. ")
STUDIO = ("Photorealistic vertical 9:16 full-body character reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head "
          "to shoes in frame with a little space above and below. Camera at waist height, ")
END = "Sporty, figure-flattering, tasteful, fully clothed. Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
rows = []
for k, c in enumerate(SET):
    rows.append([2*k+1, f"mina-gym-{c}lg-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
                 STUDIO + "straight-on FRONT view. " + FACE + BODY + outfit(c) + "She stands facing the camera, one hand on her hip, weight on one leg, sweet confident smile. " + END])
    rows.append([2*k+2, f"mina-gym-{c}lg-sau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png",
                 STUDIO + "three-quarter BACK view: she stands turned mostly away from the camera and looks back over her shoulder toward the camera. "
                 + FACE + BODY + outfit(c) + "Gentle smile over the shoulder. " + END])
with open(os.path.join(M, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(rows)
print("ok")




# --- Khung dau d1 (do B sky, chu du an chon 2026-12-25): hook chong tay len gia ta, quay chinh dien.
E = os.path.join(D, "..", "ep13-hourglass-cable"); C = "sky"
K1 = ("Photorealistic vertical 9:16 photo. The woman has EXACTLY the face of the FIRST reference photo (close-up) and the hair, body and outfit of the SECOND and THIRD "
      "reference photos: long glossy black wavy hair worn down, curvy hourglass body, " + outfit(C).replace("Outfit: ", "") +
      "Use the FOURTH reference ONLY for the pose and the camera angle, not for the face, body, clothes, hair, headphones, other people or any text. "
      "Pose: she faces the camera, leaning forward slightly with both hands resting on a black dumbbell rack in front of her, looking into the camera with a confident "
      "sweet smile. Setting: a bright modern gym with tall windows and warm daylight, mirrors, black cable machines and racks, dark floor tiles, a warm-lit wall sign "
      "with NO letters. Nobody else. Look: real smartphone footage from a phone on a tripod at chest height about two metres away, natural light, slight grain, "
      "nothing glossy or CGI. Framed from her head to her knees, vertical 9:16. Only one person, no text, no logos, no watermark. Hands anatomically correct "
      "with five fingers. Natural skin texture.")
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "ep13-khung-d1.png", "9:16", f"mina-mat-chuan.png;mina-gym-{C}lg-truoc.png;mina-gym-{C}lg-sau.png;the-mau-d1.png", K1])
print("ok khung")
