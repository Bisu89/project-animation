# EP06 Mobility Barbell (reel fb-10 -> goc/gym-goc-06.mp4): anh mau do 2 mau (A xanh xam nhu reel, B trang) + khung dau d1.
# Ghi models/gen-anh.csv (anh mau do) va ep06-mobility-barbell/gen-anh.csv (khung d1, do A).
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models"); E = os.path.join(D, "..", "ep06-mobility-barbell")

FACE = ("The young East Asian woman is EXACTLY the woman in the FIRST reference photo: same face, same dark brown almond eyes, same natural brows, "
        "same soft lips, small stud earrings, natural realistic skin with fine pores, light makeup; long straight black hair twisted up into a loose "
        "messy bun held by a black claw clip, a few loose strands around her face. ")
BODY = ("Body exactly like the SECOND reference: curvy hourglass figure, large full rounded bust, very small toned waist, very wide rounded hips, "
        "full round lifted glutes, strong shapely toned legs, about 166 cm. ")
DO = {
 "blue": ("Outfit: a cosy matching loungewear gym set in thick, soft, matte, fully opaque cotton fleece (not see-through, not shiny): a fitted cropped "
          "long-sleeve crewneck sweatshirt in pale dusty blue with a subtle faded white abstract print, ending just above her tiny waist and hugging her full bust, "
          "and high-waisted light heather-grey wide-leg sweatpants that sit snug over her hips and glutes and fall loose and straight to the floor; "
          "white ankle socks and white low-top sneakers. "),
 "white": ("Outfit: a cosy matching loungewear gym set in thick, soft, matte, fully opaque cotton fleece (not see-through, not shiny): a fitted cropped "
           "long-sleeve crewneck sweatshirt in clean off-white, ending just above her tiny waist and hugging her full bust, and high-waisted off-white "
           "wide-leg sweatpants that sit snug over her hips and glutes and fall loose and straight to the floor; white ankle socks and white low-top sneakers. "),
}
STUDIO = ("Photorealistic vertical 9:16 full-body character reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head "
          "to shoes in frame with a little space above and below. Camera at waist height, ")
END = "Sporty, cosy, figure-flattering, tasteful, fully clothed. Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
rows = []
for k, (mau, do) in enumerate(DO.items()):
    rows.append([2*k+1, f"mina-gym-{mau}-truoc.png", "9:16", "mina-mat-ref.png;mina-dang-ref.png",
                 STUDIO + "straight-on FRONT view. " + FACE + BODY + do + "She stands upright facing the camera, weight on one leg, arms relaxed, confident gentle smile. " + END])
    rows.append([2*k+2, f"mina-gym-{mau}-sau.png", "9:16", "mina-mat-ref.png;mina-dang-sau-ref.png",
                 STUDIO + "three-quarter BACK view: she stands turned mostly away from the camera and looks back over her shoulder toward the camera. "
                 + FACE + BODY + do + "Relaxed confident stance, gentle smile over the shoulder. " + END])
with open(os.path.join(M, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(rows)

GYM = ("Setting: a real big warehouse-style strength gym: high dark ceiling with exposed steel beams, silver ventilation ducts and long fluorescent tube lights, "
       "rows of black squat racks and weight machines along the back wall, a wall painted with a green and pink abstract mural, a few red and yellow "
       "plyo boxes and kettlebells on the polished grey concrete floor, a large black rubber lifting mat under her. No brand names or logos, nobody else. ")
K1 = ("Photorealistic vertical 9:16 photo. The woman is EXACTLY the woman in the FIRST and SECOND reference photos: same face, long black hair in a loose messy bun "
      "with a black claw clip, same curvy hourglass body, the same outfit: " + DO["blue"].replace("Outfit: ", "") +
      "Use the THIRD reference ONLY for the body pose, the barbell position and the camera angle, not for the face, body, clothes, room or any text. "
      "Pose: seen from her right side, she stands tall on the black mat a step behind a barbell lying on the floor, the bar crossing in front of her shins, "
      "rolling her shoulders to warm up, elbows bent in front of her chest, her head turned a little toward the camera so her face is clearly seen in three-quarter view, "
      "calm focused look. The barbell: one long steel Olympic bar with one large matte dark navy-blue bumper plate on each end, resting on the mat. " + GYM +
      "Look: real smartphone footage from a phone on a tripod a few metres away at waist height, cool fluorescent gym light, slight grain, nothing glossy or CGI. "
      "Her whole body and the whole barbell in frame with plenty of space above her head (she will lift the bar overhead), vertical 9:16. Only one person, no text, "
      "no logos, no watermark. Hands anatomically correct with five fingers. Real photo, natural skin texture.")
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "ep06-khung-d1.png", "9:16", "mina-gym-blue-truoc.png;mina-gym-blue-sau.png;the-mau-d1.png", K1])
print("ok")
