# EP18 Night Treadmill (reel fb-155 -> goc/gym-goc-18.mp4, 11,1 s: tua thanh may chay tao dang, di bo, quay ra lam tay khung hinh / chu V, uong hop nuoc).
# Chu du an: bo doan cuoi uong hop nuoc. "lay outfit giong lun" -> ao khoac zip crop den tay trang + bra kem + legging den cap cheo + tat trang cao co, toc DAI tha + mai thua (chu du an: "giu toc dai").
import csv, os, shutil
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models"); E = os.path.join(D, "..", "ep18-night-treadmill")
FACE = ("The young East Asian woman has EXACTLY the face of the FIRST reference photo (close-up): same face, slim V-shaped jawline, same dark brown almond eyes, "
        "same natural brows, same soft lips, small stud earrings, natural realistic skin with fine pores, light makeup; long glossy black hair worn down past "
        "her shoulders with soft wispy face-framing bangs. ")
BODY = ("Body exactly like the SECOND reference (IGNORE its black dress, use only her figure): curvy hourglass figure, large full rounded bust, very small waist, "
        "very wide rounded hips, full round lifted glutes, shapely legs, about 166 cm, smooth skin. ")
C = "moto"
def outfit():
    return ("Outfit: a cropped zip-up sporty racing jacket ending just under the bust, black body with white sleeves and a white shoulder yoke, a few small plain "
            "black-and-white patches with no lettering, worn unzipped and open; underneath a cream ribbed sports bra, fully covering; high-waisted black leggings "
            "with a crossover V-shaped waistband, calf length, thick matte fully opaque fabric (not see-through, not shiny); white knee-high socks and chunky white "
            "sneakers. No glasses, no gloves, no text or logos on any clothing. ")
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
        "reference photos: long glossy black hair worn down with wispy bangs, curvy hourglass body, " + outfit().replace("Outfit: ", ""))
GYM = ("Setting: a small moody gym at night, a black treadmill in front of tall black-framed glass walls with lush tropical banana leaves and plants outside lit softly "
       "from below, dark ceiling, dim warm light on her face. Nobody else in the "
       "shot. No brand names, logos or readable text anywhere, the treadmill screen shows only simple coloured lights. ")
LOOK = ("Look: real smartphone footage from a phone on a tripod about 3 metres away at chest height, night light, slight grain, nothing glossy or CGI. "
        "Vertical 9:16. Only one person, no text, no logos, no watermark. Hands anatomically correct with five fingers. Natural skin texture.")
K1 = (BASE + "Pose and angle: she stands at the side of the treadmill, leaning back casually against its side handrail with one hand resting on the rail and the "
      "other hand on her hip, one knee bent, playful confident pose, looking at the camera with a soft closed-mouth smile. Three-quarter front view, her face "
      "clearly visible. Her whole body from head to sneakers and the treadmill in frame, medium-wide shot, not close-up. " + GYM + LOOK)
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "ep18-khung-d1.png", "9:16", f"mina-mat-chuan.png;mina-gym-{C}-truoc.png;mina-gym-{C}-sau.png", K1])
print("ok khung")
