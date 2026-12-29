# EP08 Back Day (reel fb-70 -> goc/gym-goc-08.mp4): jumpsuit hở lưng dây chéo + áo khoác crop + tất len bó ống. Mina KHÔNG cơ bắp.
# Anh mau 2 mau (A tím mận như reel, B đen). Mặt/dáng theo bộ chung content/mina-chung (mina-mat-chuan + mina-dang-chuan-*).
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models")
FACE = ("The young East Asian woman has EXACTLY the face of the FIRST reference photo (close-up): same face, slim V-shaped jawline, same dark brown almond eyes, "
        "same natural brows, same soft lips, small stud earrings, natural realistic skin with fine pores, light makeup; very long straight glossy black hair "
        "in a high sleek ponytail. ")
BODY = ("Body exactly like the SECOND reference (IGNORE its black dress, use only her figure): curvy hourglass figure, large full rounded bust, very small waist, "
        "very wide rounded hips, full round lifted glutes, shapely legs, about 166 cm. Soft feminine slender arms, shoulders and back with smooth skin, lightly toned, "
        "NOT muscular, no visible muscle definition, no visible abs. ")
JS = {"plum": "deep plum-purple", "black": "matte black"}
def outfit(c):
    return (f"Outfit: a {JS[c]} seamless one-piece long-sleeveless gym jumpsuit with full-length leggings, thick matte fully opaque fabric (not see-through, not shiny), "
            "a scoop neckline, an open back with two thin straps crossing in an X between her shoulder blades, hugging her figure; a short black cropped zip-up jacket "
            "worn open over it; fluffy brown knitted leg warmers scrunched over white chunky sneakers. ")
STUDIO = ("Photorealistic vertical 9:16 full-body character reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head "
          "to shoes in frame with a little space above and below. Camera at waist height, ")
END = "Sporty, figure-flattering, tasteful, fully clothed. Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
rows = []
for k, c in enumerate(JS):
    rows.append([2*k+1, f"mina-gym-{c}js-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
                 STUDIO + "straight-on FRONT view. " + FACE + BODY + outfit(c) + "She stands facing the camera, weight on one leg, one hand on her hip, confident gentle smile. " + END])
    rows.append([2*k+2, f"mina-gym-{c}js-sau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png",
                 STUDIO + "three-quarter BACK view without the jacket (holding the jacket in one hand) so the open X-strap back shows: she stands turned mostly away from the camera "
                 "and looks back over her shoulder toward the camera. " + FACE + BODY.replace("SECOND reference (IGNORE its black dress","SECOND reference (IGNORE its black dress") + outfit(c) + "Gentle smile over the shoulder. " + END])
with open(os.path.join(M, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(rows)
print("ok")

# --- Khung dau 4 clip (do B den, chu du an chon). d3, d4 gui kem khung d2 lam anh thu 5 "SAME gym".
E = os.path.join(D, "..", "ep08-back-day"); C = "black"
WHO = ("Photorealistic vertical 9:16 photo. The woman has EXACTLY the face of the FIRST reference photo (close-up) and the hair, body and outfit of the SECOND and THIRD "
       "reference photos: very long black hair in a high sleek ponytail, curvy hourglass body with soft feminine NOT muscular arms, shoulders and back, " + outfit(C).replace("Outfit: ", "") +
       "Use the FOURTH reference ONLY for the pose and camera angle, not for the face, body, muscles, clothes, room, people or any text. ")
GYM = ("Setting: a big real industrial gym: dark ceiling with exposed silver ducts and warm round pendant lights, black strength machines and cable towers, rubber floor, "
       "wood-framed mirrors on a stone wall, large windows with daylight. No brand names, no logos, no text, nobody else. ")
LOOK = ("Look: real smartphone footage from a phone on a tripod a few metres behind her at waist height, natural warm light, slight grain, nothing glossy or CGI. "
        "Her whole body in frame, vertical 9:16. Only one person, no text, no logos, no watermark. Hands anatomically correct with five fingers. Natural skin texture.")
SAME = "Use the FIFTH reference for the room: SAME gym, same machines, same light. "
K = {
 1: ("the-mau-2.0.png", "Pose: in a gym locker room with tall light wood-grain lockers and a light tiled floor, she stands at an open locker in three-quarter back view, "
     "the black cropped jacket on, a small black shoulder bag on her shoulder, one hand on the locker door, turning her head to look back over her shoulder at the camera with a sweet smile. "
     "No brand names, no text, nobody else. "),
 2: ("the-mau-7.5.png", "Pose: jacket off, seen from behind, she sits on a black seated shoulder-press machine, back against the pad, gripping both handles at shoulder height, "
     "the open X-strap back of the jumpsuit visible, her head turned to glance back over her shoulder at the camera so her face shows in profile. " + GYM),
 3: ("the-mau-12.0.png", "Pose: jacket off, seen in three-quarter rear view from her side, she sits on a long black flat bench at a low cable row station, feet on the foot plate, "
     "holding a V-handle with both hands, torso upright, face visible in profile looking ahead. " + SAME + GYM),
 4: ("the-mau-20.5.png", "Pose: jacket off, seen in three-quarter back view, she stands under the pull-up bar of a black cable tower, both hands reaching up to grip the bar, "
     "looking back over her shoulder at the camera with a confident little smile. " + SAME + GYM),
}
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    for i, (tm, p) in K.items():
        refs = f"mina-mat-chuan.png;mina-gym-{C}js-truoc.png;mina-gym-{C}js-sau.png;{tm}" + (";ep08-khung-d2.png" if i in (3, 4) else "")
        w.writerow([i, f"ep08-khung-d{i}.png", "9:16", refs, WHO + p + LOOK])
print("ok khung")
