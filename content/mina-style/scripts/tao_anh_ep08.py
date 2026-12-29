# EP08: ảnh mẫu đồ (áo cúp ngực đen + chân váy mini kẻ caro be cài 4 cúc đen + giày cao gót quai trong, tóc đuôi ngựa cao, không kính)
# + khung đầu d1 (đài ngắm cảnh kính Sa Pa). Reel goc/style-goc-08.mp4 13,6 s, nhiều nhát cắt. Không cầm cốc (phụ kiện thống nhất = không có).
import csv, os
D = os.path.dirname(os.path.abspath(__file__))
FACE = ("The young East Asian woman is EXACTLY the woman in the FIRST reference photo: same face shape (slim V-shaped jawline), same natural brows, same soft lips, "
        "natural realistic skin with fine pores, light makeup with soft pink-red lips; glossy BLACK hair pulled up in a HIGH sleek ponytail that falls past her shoulder blades, "
        "with soft wispy see-through bangs and two thin face-framing strands; a thin gold bracelet on one wrist; NO glasses, NO sunglasses, NO necklace. ")
BODY = ("Body EXACTLY like the woman in the SECOND reference photo (same proportions; ignore her clothes and hair): curvy hourglass figure. Her bust is VERY large, full, heavy and round, "
        "clearly the most striking part of her silhouette, above a very tiny cinched waist and very wide rounded hips, long legs: a dramatic, glamorous hourglass, about 166 cm. ")
OUT = ("Outfit, copy exactly: a BLACK strapless bustier top in thick matte stretch fabric with a soft sweetheart neckline (fully covering, tasteful) and fine vertical princess seams, "
       "fitted and ending at the natural waist. A high-waisted MINI skirt, mid-thigh length, in a classic BEIGE tartan check (camel and cream base with thin black and white lines), "
       "slightly A-line, with an asymmetric front wrap panel fastened by FOUR large round BLACK buttons in two pairs down the front. "
       "Clear transparent PVC strap high-heeled mules. Nothing in her hands. Chic, feminine, travel outfit, tasteful, fully clothed. ")
TAIL = "Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
HEAD = ("Photorealistic vertical 9:16 full-body fashion reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head to feet in frame "
        "with a little space above and below. Camera at eye level, ")
m = [[1, "mina-style-ep08-truoc.png", "9:16", "mina-mat-ref.png;mina-dang-v1-ref.png",
      HEAD + "straight-on FRONT view. " + FACE + BODY + OUT + "She stands in a relaxed S-curve, one hand resting at her waist, the other relaxed, a soft closed-mouth smile. " + TAIL],
     [2, "mina-style-ep08-sau.png", "9:16", "mina-mat-ref.png;mina-style-ep01-sau.png",
      HEAD + "three-quarter BACK view: she stands turned mostly away from the camera, her head turned to the side so her face in profile shows. " + FACE + BODY + OUT
      + "Her high black ponytail falls down her back; the back of the strapless top and the tartan skirt are clearly visible. Relaxed stance. " + TAIL]]
with open(os.path.join(D, "..", "models", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(m)
K = ("Photorealistic vertical 9:16 photo. The woman is EXACTLY the woman in the FIRST and SECOND reference photos: same face, soft pink-red lips, high sleek black ponytail with wispy bangs, "
 "the same dramatic hourglass body with a very large full bust, the same black strapless sweetheart bustier top and high-waisted beige tartan mini skirt with four big black buttons, clear PVC heeled mules, nothing in her hands. "
 "NO glasses, NO sunglasses. Use the THIRD reference ONLY for the pose and camera angle, not for the face, body, hair or clothes. "
 "Pose: she stands three-quarters turned away from the camera at a curved glass balustrade, one hand resting on the top of the glass, her head turned back over her shoulder so her face shows in three-quarter view, "
 "eyes OPEN looking towards the camera, a gentle soft closed-mouth smile, her slim V-shaped jawline clearly visible, face never rounder than in the FIRST reference. "
 "Camera at her eye level about three metres away, framing her whole body from head to feet. "
 "Setting: a high mountain viewing deck in Sa Pa, Vietnam: light wooden deck floor, a curved frameless glass railing with round steel clamps, beyond it huge layered green mountains of the Hoang Lien range, "
 "white clouds wrapped around the peaks, a valley far below with a small old steel railway bridge. Light: soft bright overcast daylight, cool and fresh. "
 "Look: real smartphone footage, slight sensor grain, natural colours, nothing glossy or CGI. Vertical 9:16. Only one person, no text, no logos, no watermark. "
 "Hands anatomically correct with five fingers. Real photo, natural skin texture.")
with open(os.path.join(D, "..", "ep08-sapa-plaid", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "d1-khung-dau.png", "9:16", "mina-style-ep08-truoc.png;mina-style-ep08-sau.png;the-mau-d1.png", K])
