# EP16 Incline Walk (reel fb-157 -> goc/gym-goc-16.mp4, 20,7 s: di bo may chay doc, quay thap sau lung, gym toi). Do reel: ao thun om nau + quan ni ong rong xanh xam.
# Chu du an: "do sang", sau doi: croptop quay khong day ho ron + quan ong rong vai mong (lot kin). Anh mau 2 mau (A ao kem + quan ong rong be sang, B ao trang + quan ong rong xam nhat). Mat/dang theo bo chung content/mina-chung.
# Khung d1: doi goc may sang cheo 3/4 truoc ngang nguc (thay mat), toan than tren may chay; khong goc thap sau lung.
import csv, os, shutil
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models"); E = os.path.join(D, "..", "ep16-incline-walk")
FACE = ("The young East Asian woman has EXACTLY the face of the FIRST reference photo (close-up): same face, slim V-shaped jawline, same dark brown almond eyes, "
        "same natural brows, same soft lips, small stud earrings, natural realistic skin with fine pores, light makeup; glossy black hair in a sleek high ponytail "
        "with a thin cream scrunchie, a few soft face-framing strands. ")
BODY = ("Body exactly like the SECOND reference (IGNORE its black dress, use only her figure): curvy hourglass figure, large full rounded bust, very small waist, "
        "very wide rounded hips, full round lifted glutes, shapely legs, about 166 cm, smooth skin. ")
SET = {"creambd": ("a soft cream", "light oatmeal beige"), "whitebd": ("a clean white", "very light pearl grey")}
def outfit(c):
    top, pant = SET[c]
    return (f"Outfit: {top} strapless bandeau crop top (a fitted ribbed tube top, no straps, no sleeves, bare shoulders and arms), cropped just under the bust so her "
            "slim bare midriff and navel show, fully covering and supportive, thick and fully opaque; high-waisted " + pant + " lightweight flowy wide-leg trousers "
            "in a soft thin drapey fabric with a full opaque lining (never see-through), a smooth wide waistband sitting at the natural waist, fitted over the hips, "
            "falling loose and floaty to the floor and swaying as she moves, matte; clean white chunky sneakers. No glasses, no gloves. ")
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

# --- Khung dau d1 (do C; doi C neu chu du an chon ban kia roi gen lai).
C = "creambd"
for n in (f"mina-gym-{C}-truoc.png", f"mina-gym-{C}-sau.png"):
    p = os.path.join(M, "anh", n)
    if os.path.exists(p): shutil.copy(p, os.path.join(E, "anh", n))
BASE = ("Photorealistic vertical 9:16 photo. The woman has EXACTLY the face of the FIRST reference photo (close-up) and the hair, body and outfit of the SECOND and THIRD "
        "reference photos: sleek high black ponytail, curvy hourglass body, " + outfit(C).replace("Outfit: ", ""))
GYM = ("Setting: a modern gym in the evening, a row of black treadmills facing tall floor-to-ceiling windows with soft daylight and green trees outside, a dark ceiling "
       "with a few square panel lights, dark floor. Nobody else in the shot. No brand names or logos anywhere, the treadmill screens show no readable text. ")
LOOK = ("Look: real smartphone footage from a phone on a tripod about 3 metres away at hip height, natural mixed light, slight grain, nothing glossy or CGI. "
        "Vertical 9:16. Only one person, no text, no logos, no watermark. Hands anatomically correct with five fingers. Natural skin texture.")
# Chu du an 2026-12-28: goc 3/4 truoc "chua on, ko focus duoc v3" -> doi sang 3/4 SAU LUNG ngang hong, toan than (khong cam thap sat san, khong can),
# mo dau bang dung xoac 2 chan len 2 thanh ben may nhu reel 0,9-2,5 s; Mina ngoai lai qua vai de thay mat.
K1 = (BASE + "Pose and angle: a black treadmill set to a gentle, realistic incline like a real commercial gym treadmill: the deck only slightly raised at the front (about 8 to 10 degrees), the belt almost flat, never a steep ramp. She stands STRADDLING the belt with her feet "
      "wide apart, one foot on each of the two flat side rails of the treadmill, both hands on the console handlebar in front of her, upright, facing the console "
      "and the windows. The camera is BEHIND her and to one side (three-quarter rear view), about 3 metres away at hip height, never low, never close: we see her "
      "back, her curvy hips and the flowing wide trouser legs, and she looks back over her shoulder toward the camera with a soft closed-mouth smile so her face "
      "is clearly visible in three-quarter view. Her whole body from head to sneakers and the whole treadmill in frame, medium-wide shot, not close-up. " + GYM + LOOK)
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "ep16-khung-d1.png", "9:16", f"mina-mat-chuan.png;mina-gym-{C}-truoc.png;mina-gym-{C}-sau.png", K1])
print("ok khung")
