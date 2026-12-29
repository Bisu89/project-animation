# EP21 Squat Machine (reel fb-154 -> goc/gym-goc-21.mp4, 9,3 s: dung tren buc may squat (belt/pendulum), nam 2 tay cam, squat sau, quay sau lung goc thap).
# Do giong reel: ao phong oversize trang phoi do (khong chu) + biker den, tat trang, giay den. Toc dai duoi ngua cao. Hook tao dang 3/4 truoc; bai squat quay 3/4 sau, KHONG ngoai lai.
import csv, os, shutil
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models"); E = os.path.join(D, "..", "ep21-squat-machine")
FACE = ("The young East Asian woman has EXACTLY the face of the FIRST reference photo (close-up): same face, slim V-shaped jawline, same dark brown almond eyes, "
        "same natural brows, same soft lips, small stud earrings, natural realistic skin with fine pores, light makeup; long glossy black hair in a high sleek ponytail "
        "falling past her shoulder blades, a few soft face-framing strands. ")
BODY = ("Body exactly like the SECOND reference (IGNORE its black dress, use only her figure): curvy hourglass figure, large full rounded bust, very small waist, "
        "very wide rounded hips, full round lifted glutes, shapely legs, about 166 cm, smooth skin. ")
C = "redtee"
def outfit(c=C):
    return ("Outfit: an oversized white short-sleeve sports T-shirt with bold red color-block panels on the shoulders and side, plain with no lettering, numbers or "
            "logos, the front hem loosely knotted at her waist so it ends at the waistline; underneath fitted black high-waisted biker shorts, mid-thigh length, thick "
            "matte fully opaque fabric (not see-through, not shiny); white crew socks and black sneakers. No glasses, no watch, no earphones, no gloves. ")
STUDIO = ("Photorealistic vertical 9:16 full-body character reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head "
          "to shoes in frame with a little space above and below. Camera at waist height, ")
END = "Sporty, figure-flattering, tasteful, fully clothed. Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
rows = [[1, f"mina-gym-{C}-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
         STUDIO + "straight-on FRONT view. " + FACE + BODY + outfit() + "She stands facing the camera, one hand on her hip, weight on one leg, sweet confident smile. " + END],
        [2, f"mina-gym-{C}-sau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png",
         STUDIO + "three-quarter BACK view: she stands turned mostly away from the camera and looks back over her "
         "shoulder toward the camera. " + FACE + BODY + outfit() + "Gentle smile over the shoulder. " + END]]
with open(os.path.join(M, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(rows)
print("ok mau")

for n in (f"mina-gym-{C}-truoc.png", f"mina-gym-{C}-sau.png"):
    p = os.path.join(M, "anh", n)
    if os.path.exists(p): shutil.copy(p, os.path.join(E, "anh", n))
BASE = ("Photorealistic vertical 9:16 photo. The woman has EXACTLY the face of the FIRST reference photo (close-up) and the hair, body and outfit of the SECOND and THIRD "
        "reference photos: long black high ponytail, curvy hourglass body, " + outfit().replace("Outfit: ", ""))
GYM = ("Setting: a big modern industrial gym in the evening, dark grey high ceiling with zig-zag LED light strips, rows of black plate-loaded machines, a mezzanine "
       "railing in the background, dark rubber floor. Nobody else in the shot. No brand names, logos or readable text anywhere. ")
LOOK = ("Look: real smartphone footage from a phone on a tripod about 3 metres away at chest height, cool evening gym light, slight grain, nothing glossy or CGI. "
        "Vertical 9:16. Only one person, no text, no logos, no watermark. Hands anatomically correct with five fingers. Natural skin texture.")
K1 = (BASE + "Pose and angle: HOOK pose. She stands beside a black plate-loaded STANDING HIP ABDUCTION machine exactly like the machine in the FOURTH reference photo: a flat textured black foot platform at the front-bottom, two tall curved J-shaped black handles rising high in front of the platform, and on each side of the platform an upright black padded leg pad on a swing arm at knee height (the two pads face each other), with black weight plates on a horn at the side, one hand resting on a handle, the other hand on her hip, weight on one leg in a confident hourglass "
      "S-curve, looking straight at the camera with a soft confident closed-mouth smile. Use the FOURTH reference photo ONLY for the machine. Camera at a three-quarter FRONT angle at chest height, her face clearly "
      "visible. Her whole body from head to sneakers and the machine in frame, medium-wide shot, not close-up. " + GYM + LOOK)
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "ep21-khung-d1.png", "9:16", f"mina-mat-chuan.png;mina-gym-{C}-truoc.png;mina-gym-{C}-sau.png;the-may.png", K1])
print("ok khung")

SAME = "The LAST reference photo shows the SAME gym and the SAME machine: keep them identical. "
POSE = "Use the FOURTH reference ONLY for the machine and her squat pose, NOT for the camera distance or height, the face, body, clothes, hair, the room or any text. "
REF3 = f"mina-mat-chuan.png;mina-gym-{C}-truoc.png;mina-gym-{C}-sau.png"
K2 = (BASE + "The FOURTH reference photo shows the exact machine; use it ONLY for the machine, not for the room, people or camera. " + SAME +
      "Pose and angle: she stands on the platform of the hip abduction machine facing the handles, both hands gripping the two tall handles, sitting into a half squat "
      "with the OUTSIDE of her knees pressed against the two leg pads, pushing her knees outward. The camera is DIRECTLY BEHIND her at waist height, about 2.5 metres "
      "away: her whole body from head to the platform fills most of the frame height, the handles visible on both sides; her head faces forward toward the machine, "
      "NOT turned to the camera. Full-body shot, not close-up. " + GYM + LOOK)
with open(os.path.join(E, "gen-anh.csv"), "a", newline="", encoding="utf-8") as f:
    csv.writer(f).writerow([2, "ep21-khung-d2.png", "9:16", REF3 + ";the-may.png;ep21-khung-d1.png", K2])
print("ok khung d2")
