# EP17 Full Body + Cardio (reel fb-165 -> goc/gym-goc-17.mp4, 59,6 s, 8 bai, moi bai mot phong gym khac). Do reel: bra trang day cheo lung + biker trang, toc tet lech vai.
# Chu du an: "do giong mau nhung doi thanh mau xanh minh hay lam" -> xanh baby (pastel). Mat/dang theo bo chung content/mina-chung.
import csv, os, shutil
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models"); E = os.path.join(D, "..", "ep17-full-body")
FACE = ("The young East Asian woman has EXACTLY the face of the FIRST reference photo (close-up): same face, slim V-shaped jawline, same dark brown almond eyes, "
        "same natural brows, same soft lips, small stud earrings, natural realistic skin with fine pores, light makeup; long glossy black hair in one loose thick braid "
        "falling over her left shoulder, a few soft face-framing strands. ")
BODY = ("Body exactly like the SECOND reference (IGNORE its black dress, use only her figure): curvy hourglass figure, large full rounded bust, very small waist, "
        "very wide rounded hips, full round lifted glutes, shapely legs, about 166 cm, smooth skin. ")
C = "babycb"
def outfit(c=C):
    return ("Outfit: a pastel baby blue sports bra with a scoop neck and thin straps that cross in a strappy criss-cross pattern on her upper back, fitted, fully "
            "covering and supportive, thick and fully opaque; matching high-waisted pastel baby blue seamless biker shorts, short (upper-thigh length), thick matte "
            "fully opaque fabric (not see-through, not shiny); white ankle socks and white sneakers. No glasses, no gloves. ")
STUDIO = ("Photorealistic vertical 9:16 full-body character reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head "
          "to shoes in frame with a little space above and below. Camera at waist height, ")
END = "Sporty, figure-flattering, tasteful, fully clothed. Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
rows = [[1, f"mina-gym-{C}-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
         STUDIO + "straight-on FRONT view. " + FACE + BODY + outfit() + "She stands facing the camera, one hand on her hip, weight on one leg, sweet confident smile. " + END],
        [2, f"mina-gym-{C}-sau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png",
         STUDIO + "three-quarter BACK view showing the criss-cross straps on her back: she stands turned mostly away from the camera and looks back over her "
         "shoulder toward the camera. " + FACE + BODY + outfit() + "Gentle smile over the shoulder. " + END]]
with open(os.path.join(M, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(rows)
print("ok mau")

# --- Khung dau d1 (khoi dong may cheo thuyen). Ca tap mot gym: gym sang toi, go toi + den vang am, cua so vom, may den.
for n in (f"mina-gym-{C}-truoc.png", f"mina-gym-{C}-sau.png"):
    p = os.path.join(M, "anh", n)
    if os.path.exists(p): shutil.copy(p, os.path.join(E, "anh", n))
BASE = ("Photorealistic vertical 9:16 photo. The woman has EXACTLY the face of the FIRST reference photo (close-up) and the hair, body and outfit of the SECOND and THIRD "
        "reference photos: one loose thick black braid over her left shoulder, curvy hourglass body, " + outfit().replace("Outfit: ", ""))
GYM = ("Setting: an upscale boutique gym at night, warm beige walls with soft golden cove lighting, tall arched black-framed windows with city lights outside, black "
       "strength machines, dumbbell racks, dark rubber floor. Nobody else in the shot. No brand names, logos or readable text anywhere. ")
LOOK = ("Look: real smartphone footage from a phone on a tripod about 3 metres away at chest height, warm mixed light, slight grain, nothing glossy or CGI. "
        "Vertical 9:16. Only one person, no text, no logos, no watermark. Hands anatomically correct with five fingers. Natural skin texture.")
K1 = (BASE + "Pose and angle: she sits on a black rowing machine (rower) mid-stroke, feet strapped on the foot plates, knees bent, both hands pulling the handle "
      "toward her lower ribs, back straight. Seen from a three-quarter front angle at chest height, her face clearly visible with a soft closed-mouth smile. "
      "Her whole body and the rower in frame, medium-wide shot, not close-up. " + GYM + LOOK)
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "ep17-khung-d1.png", "9:16", f"mina-mat-chuan.png;mina-gym-{C}-truoc.png;mina-gym-{C}-sau.png", K1])
print("ok khung")

# --- Khung d2..d7: cung gym voi khung d1 (anh tham chieu cuoi "SAME gym"). Reel moi bai mot phong -> moi bai mot clip khung rieng (bai hoc EP14).
SAME = "The LAST reference photo shows the SAME gym: keep the same warm beige walls, golden cove lighting, arched windows with night city lights, black machines and dark floor. "
POSE = "Use the FOURTH reference ONLY for the machine and her pose, NOT for the camera distance, the face, body, clothes, hair, the room or any text. "
FULL = "Her whole body and the machine in frame, medium-wide shot, camera at chest height, never low, not close-up. "
REF3 = f"mina-mat-chuan.png;mina-gym-{C}-truoc.png;mina-gym-{C}-sau.png"
K = {
 2: (True, "Pose and angle: reverse pec deck fly. She sits upright on a black pec deck machine facing the chest pad, both arms opened wide out to her sides at shoulder "
    "height gripping the handles. The camera is BEHIND her and slightly to one side (three-quarter rear view) so we see the criss-cross straps on her back and her face "
    "in profile, turned a little toward the camera with a soft closed-mouth smile. "),
 3: (True, "Pose and angle: chest-supported seated back row. She sits on a black row machine with her chest against the upright pad, both hands on the handles in front, "
    "elbows bent pulling back. The camera is BEHIND her and to one side (three-quarter rear view): her back straps, her waist and hips on the seat, and her face in "
    "profile turned a little toward the camera with a soft closed-mouth smile. "),
 4: (False, "Pose and angle: decline crunch. She lies back on a black decline sit-up bench, her feet hooked under the leg pads, fingertips lightly behind her ears, "
    "curling her upper body halfway up. The camera is exactly at her SIDE (pure side view, bench running across the frame), so we see her full profile and her face "
    "in profile turned slightly toward the camera with a soft closed-mouth smile. "),
 5: (False, "Pose and angle: leg extension. She sits upright on a black leg extension machine, back against the backrest, hands holding the side handles, lower legs "
    "behind the roller pad, legs extended almost straight in front. Seen from a three-quarter front angle, her face clearly visible with a soft closed-mouth smile. "),
 6: (False, "Pose and angle: seated leg press. She sits reclined in a black plate-loaded leg press machine, back flat on the padded backrest, hands on the side handles, "
    "both feet hip-width on the large foot platform, knees bent. The camera is at her SIDE, slightly in front (side view), so we see the whole machine, her legs pressing "
    "and her face in profile turned slightly toward the camera with a soft closed-mouth smile. "),
 7: (True, "Pose and angle: end-of-workout cardio. She stands in a low squat on a low black aerobic step platform with a pink top in an open free-weight area, hands "
    "together at her chest, about to jump; a black kettlebell already sits on the floor beside the step. The camera is behind her and to one side (three-quarter rear "
    "view) at chest height, her face in three-quarter profile looking back toward the camera with a soft closed-mouth smile. "),
}
with open(os.path.join(E, "gen-anh.csv"), "a", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    for k, (pose, txt) in K.items():
        refs = REF3 + (f";the-mau-d{k}.png" if pose else "") + ";ep17-khung-d1.png"
        w.writerow([k, f"ep17-khung-d{k}.png", "9:16", refs, BASE + (POSE if pose else "") + SAME + txt + FULL + GYM + LOOK])
print("ok khung d2-d7")
