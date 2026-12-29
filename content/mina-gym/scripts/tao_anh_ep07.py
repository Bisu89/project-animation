# EP07 Leg Day (reel fb-62 -> goc/gym-goc-07.mp4): anh mau do 2 mau (A ao thun trang + biker xanh baby nhu reel, B ao thun trang + biker hong pastel)
# + khung dau d1 (ghe + ta don, Bulgarian split squat) va d2 (san tap ta don canh cua kinh, Romanian deadlift), do A.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models"); E = os.path.join(D, "..", "ep07-leg-day")
FACE = ("The young East Asian woman is EXACTLY the woman in the FIRST reference photo: same face, slim V-shaped jawline, same dark brown almond eyes, "
        "same natural brows, same soft lips, small stud earrings, natural realistic skin with fine pores, light makeup; long straight black hair worn loose "
        "past her shoulders with soft face-framing strands. ")
BODY = ("Body exactly like the SECOND reference: curvy hourglass figure, large full rounded bust, very small toned waist, very wide rounded hips, "
        "full round lifted glutes, strong shapely toned legs, about 166 cm. ")
TEE = ("an oversized soft white cotton crewneck T-shirt with short dropped sleeves, thick and fully opaque, with one playful abstract hand-drawn print on the front "
       "(a loose red and blue doodle of a smiling cartoon star, no famous character, no letters), the front hem tucked loosely into one side of the waistband so her small waist "
       "and the curve of her hips show")
DO = {
 "babyblue": f"Outfit: {TEE}; high-waisted baby-blue seamless matte biker shorts, thick and opaque, mid-thigh length, hugging her hips and glutes; white crew socks and white canvas low-top sneakers. ",
 "pink":     f"Outfit: {TEE}; high-waisted pastel-pink seamless matte biker shorts, thick and opaque, mid-thigh length, hugging her hips and glutes; white crew socks and white canvas low-top sneakers. ",
}
STUDIO = ("Photorealistic vertical 9:16 full-body character reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head "
          "to shoes in frame with a little space above and below. Camera at waist height, ")
END = "Sporty, casual, figure-flattering, tasteful, fully clothed. Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
rows = []
for k, (mau, do) in enumerate(DO.items()):
    rows.append([2*k+1, f"mina-gym-{mau}-truoc.png", "9:16", "mina-mat-ref.png;mina-dang-ref.png",
                 STUDIO + "straight-on FRONT view. " + FACE + BODY + do + "She stands upright facing the camera, weight on one leg, one hand on her hip, confident gentle smile. " + END])
    rows.append([2*k+2, f"mina-gym-{mau}-sau.png", "9:16", "mina-mat-ref.png;mina-dang-sau-ref.png",
                 STUDIO + "three-quarter BACK view: she stands turned mostly away from the camera and looks back over her shoulder toward the camera. "
                 + FACE + BODY + do + "Relaxed confident stance, gentle smile over the shoulder. " + END])
with open(os.path.join(M, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(rows)

MAU = "babyblue"
GYM = ("Setting: a real modern city gym on a high floor: big floor-to-ceiling windows with soft daylight and blurred city buildings outside, dark ceiling with "
       "long LED strip lights, black power racks with green and dark navy bumper plates, rubber floor tiles, a few cardio machines in the background. "
       "No brand names, no logos, no text, nobody else. ")
LOOK = ("Look: real smartphone footage from a phone on a tripod a few metres away at waist height, natural mixed daylight, slight grain, nothing glossy or CGI. "
        "Her whole body in frame from head to shoes, vertical 9:16. Only one person, no text, no logos, no watermark. Hands anatomically correct with five fingers. "
        "Real photo, natural skin texture.")
WHO = ("Photorealistic vertical 9:16 photo. The woman is EXACTLY the woman in the FIRST and SECOND reference photos: same face, long loose black hair, same curvy "
       "hourglass body, the same outfit: " + DO[MAU].replace("Outfit: ", "") +
       "Use the THIRD reference ONLY for the body pose and the camera angle, not for the face, body, clothes, room or any text. ")
K1 = (WHO + "Pose: she stands in three-quarter view toward the camera with her arms crossed under her chest, weight on one leg, a calm confident little smile, "
      "next to a black flat weight bench; two black hex dumbbells rest on the floor beside the bench. " + GYM + LOOK)
K2 = (WHO + "Pose: seen from her side in three-quarter view, she stands tall with feet hip-width just behind a barbell lying on the floor (one steel Olympic bar with "
      "one large green bumper plate on each end, exactly one plate per end), arms relaxed, looking down at the bar, "
      "ready to lift, her face clearly seen in profile. " + GYM + LOOK)
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "ep07-khung-d1.png", "9:16", f"mina-gym-{MAU}-truoc.png;mina-gym-{MAU}-sau.png;the-mau-d1.png", K1])
    w.writerow([2, "ep07-khung-d2.png", "9:16", f"mina-gym-{MAU}-truoc.png;mina-gym-{MAU}-sau.png;the-mau-d2.png", K2])
print("ok")
