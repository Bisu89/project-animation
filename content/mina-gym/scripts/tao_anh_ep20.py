# EP20 Full Body 2 (reel fb-170 -> goc/gym-goc-20.mp4, 60,4 s, 7 bai: Smith staggered squat, Smith squat, Smith shoulder press dung, Smith bench press,
# seated cable row, bench crunch, dumbbell sit-up to press). Do reel: bra navy day cheo lung + biker navy. Toc dai buoc duoi ngua cao (chu du an thich toc dai).
import csv, os, shutil
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models"); E = os.path.join(D, "..", "ep20-full-body-2")
FACE = ("The young East Asian woman has EXACTLY the face of the FIRST reference photo (close-up): same face, slim V-shaped jawline, same dark brown almond eyes, "
        "same natural brows, same soft lips, small stud earrings, natural realistic skin with fine pores, light makeup; long glossy black hair in a high sleek ponytail "
        "falling past her shoulder blades, a few soft face-framing strands. ")
BODY = ("Body exactly like the SECOND reference (IGNORE its black dress, use only her figure): curvy hourglass figure, large full rounded bust, very small waist, "
        "very wide rounded hips, full round lifted glutes, shapely legs, about 166 cm, smooth skin. ")
C = "navycb"
def outfit(c=C):
    return ("Outfit: a deep navy blue sports bra with a scoop neck and thin straps that cross in a strappy criss-cross pattern on her upper back, fitted, fully "
            "covering and supportive, thick and fully opaque; matching high-waisted deep navy blue seamless biker shorts, short (upper-thigh length), thick matte "
            "fully opaque fabric (not see-through, not shiny); white ankle socks and cream white sneakers. No glasses, no watch, no earphones, no gloves. ")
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

for n in (f"mina-gym-{C}-truoc.png", f"mina-gym-{C}-sau.png"):
    p = os.path.join(M, "anh", n)
    if os.path.exists(p): shutil.copy(p, os.path.join(E, "anh", n))
BASE = ("Photorealistic vertical 9:16 photo. The woman has EXACTLY the face of the FIRST reference photo (close-up) and the hair, body and outfit of the SECOND and THIRD "
        "reference photos: long black high ponytail, curvy hourglass body, " + outfit().replace("Outfit: ", ""))
GYM = ("Setting: a big bright modern gym in daytime, floor-to-ceiling windows with a city view, warm wood-slat ceiling with long linear lights, black Smith machines "
       "and strength machines, dark rubber floor. Nobody else in the shot. No brand names, logos or readable text anywhere. ")
LOOK = ("Look: real smartphone footage from a phone on a tripod about 3 metres away at chest height, natural daylight, slight grain, nothing glossy or CGI. "
        "Vertical 9:16. Only one person, no text, no logos, no watermark. Hands anatomically correct with five fingers. Natural skin texture.")
K1 = (BASE + "Pose and angle: HOOK pose. She stands just in front of a black Smith machine, facing the camera at a three-quarter FRONT angle, one hand "
      "gripping the racked bar beside her shoulder, the other hand resting on her hip, weight shifted onto one leg in a confident hourglass S-curve, chin slightly "
      "down, looking straight at the camera with a soft confident closed-mouth smile. Her face clearly visible, front three-quarter. Her whole body from head to "
      "sneakers and the Smith machine in frame, medium-wide shot, camera at chest height, not close-up. " + GYM + LOOK)
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "ep20-khung-d1.png", "9:16", f"mina-mat-chuan.png;mina-gym-{C}-truoc.png;mina-gym-{C}-sau.png", K1])
print("ok khung")

SAME = "The LAST reference photo shows the SAME gym: keep the same floor-to-ceiling windows with city view, wood-slat ceiling with linear lights, black machines and dark floor. "
POSE = "Use the FOURTH reference ONLY for the machine and her pose, NOT for the camera distance, the face, body, clothes, hair, the room or any text. "
FULL = "Her whole body and the machine in frame, medium-wide shot, camera at chest height, never low, not close-up, nothing centred on her hips. "
REF3 = f"mina-mat-chuan.png;mina-gym-{C}-truoc.png;mina-gym-{C}-sau.png"
K = {
 4: "Pose and angle: Smith machine bench press. A flat black bench sits INSIDE a black Smith machine, between its two upright rails. She lies flat on her back "
    "along the bench, head and shoulders on the pad, both feet flat on the floor. ONE long straight steel Smith bar runs between the two rails, with round black plates "
    "on BOTH ends, crossing directly above her MID-CHEST; both hands grip it slightly wider than her shoulders, elbows bent. The camera is at chest height at a "
    "THREE-QUARTER angle from the foot end of the bench, so the whole long bar with plates on both sides is visible across the frame, together with the rails and her "
    "whole body; her face in three-quarter profile looking up at the bar, calm and focused, not looking at the camera. ",
 5: "Pose and angle: seated cable row. She sits upright on a low black seated-row machine, feet on the foot plates, knees slightly bent, both hands pulling the V-handle "
    "toward her waist, back straight, chest up. The camera is at her SIDE, slightly in front (side view), so we see her whole body in profile and her face in profile "
    "looking straight ahead at the machine, focused, NOT turned toward the camera. ",
 6: "Pose and angle: bench crunch. She lies back on a black decline sit-up bench, her feet hooked under the leg pads, fingertips lightly behind her ears, curling her "
    "upper body halfway up. The camera is at her SIDE, slightly in front, so we see her full profile and her face turned slightly toward the camera with a soft "
    "closed-mouth smile. ",
 7: "Pose and angle: dumbbell sit-up to overhead press. She sits on a black exercise mat on the gym floor, legs straight out in front, sitting fully up, both hands "
    "holding ONE black hex dumbbell by its ends pressed straight up overhead, arms extended. Seen from a three-quarter front angle at chest height, her face clearly "
    "visible with a soft closed-mouth smile. ",
}
with open(os.path.join(E, "gen-anh.csv"), "a", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    for k, txt in K.items():
        refs = REF3 + ("" if k == 5 else f";the-mau-d{k}.png") + ";ep20-khung-d1.png"
        w.writerow([k, f"ep20-khung-d{k}.png", "9:16", refs, BASE + POSE + SAME + txt + FULL + GYM + LOOK])
print("ok khung d4-d7")
