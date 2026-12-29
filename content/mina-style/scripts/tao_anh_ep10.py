# EP10: ảnh mẫu đồ (áo corset kem cổ V sâu viền ren tay bồng + chân váy maxi tầng bèo kẻ caro xanh than xẻ đùi + bốt cao bồi kem, KHÔNG mũ — chủ dự án:
# "không đội mũ, trang phục cháy hơn") + khung đầu d1 (đỉnh đồi cỏ núi mây vùng cao). Reel goc/style-goc-10.mp4 23,6 s. Bộ nhân vật chuẩn chung (mina-chung).
import csv, os
D = os.path.dirname(os.path.abspath(__file__))
FACE = ("The young East Asian woman is EXACTLY the woman in the FIRST reference photo (close-up): same face, same dark brown almond eyes, same natural brows, same soft lips, "
        "slim V-shaped jawline, natural realistic skin with fine pores, light makeup with soft red lips; long glossy BLACK hair worn down in big soft loose waves past her chest; "
        "thin gold hoop earrings and a thin gold pendant necklace; NO hat, NO glasses, NO sunglasses. ")
BODY = ("Body EXACTLY like the woman in the SECOND reference photo (same proportions; IGNORE the black dress of the SECOND reference): curvy hourglass figure. Her bust is VERY large, full, heavy and round, "
        "clearly the most striking part of her silhouette, above a very tiny cinched waist and very wide rounded hips, full round lifted glutes, shapely legs, soft feminine toned arms and shoulders, NOT muscular: "
        "a dramatic, glamorous hourglass, about 166 cm. ")
OUT = ("Outfit, copy exactly, a bold sexy-chic version: a fitted BUTTER-CREAM corset blouse in thick opaque cotton-chiffon with a DEEP plunging V neckline edged in delicate cream lace "
       "(deep cleavage, tasteful, fully covering), short PUFF sleeves gathered with thin tie strings, a tightly boned corset waist with a row of tiny buttons down the front and a short ruffled peplum hem, "
       "tucked into a high-waisted LONG tiered ruffle maxi skirt in navy-and-white gingham check, four flouncy tiers, with a HIGH front slit up to the upper thigh that reveals one leg as she moves. "
       "Cream leather western cowboy boots. Nothing in her hands. Romantic country-chic, flirty, figure-hugging, tasteful, fully clothed. ")
TAIL = "Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
HEAD = ("Photorealistic vertical 9:16 full-body fashion reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head to feet in frame "
        "with a little space above and below. Camera at eye level, ")
m = [[1, "mina-style-ep10-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
      HEAD + "straight-on FRONT view. " + FACE + BODY + OUT + "She stands in a relaxed S-curve, one knee forward through the slit, one hand lightly touching her hair, a soft closed-mouth smile. " + TAIL],
     [2, "mina-style-ep10-sau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png",
      HEAD + "three-quarter BACK view: she stands turned mostly away from the camera, her head turned to the side so her face in profile shows. " + FACE + BODY + OUT
      + "Her long black waves fall down her back; the corset back and the tiered gingham skirt are clearly visible. Relaxed stance. " + TAIL]]
with open(os.path.join(D, "..", "models", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(m)
K = ("Photorealistic vertical 9:16 photo. Her face is EXACTLY the face in the FIRST reference photo (close-up); her body and outfit EXACTLY as in the SECOND and THIRD reference photos: "
 "long loose black waves, gold hoops and pendant, the same dramatic hourglass body with a very large full bust, the same butter-cream lace-trimmed deep-V corset blouse with puff tie sleeves, "
 "the same navy-and-white gingham tiered ruffle maxi skirt with high front slit, cream cowboy boots, nothing in her hands. NO hat, NO glasses. "
 "Use the FOURTH reference ONLY for the pose and camera angle, not for the face, body, hair, hat or clothes. "
 "Pose: she stands on a grassy mountain ridge, body three-quarters turned, one hand lifting the side of the ruffled skirt so one booted leg shows through the slit, looking back over her shoulder towards the camera, "
 "the breeze lifting her hair and the skirt tiers; eyes OPEN, a gentle soft closed-mouth smile, face identical to the FIRST reference, never rounder. "
 "Camera at her eye level about three metres away, framing her whole body from head to boots. "
 "Setting: the top of a grassy hill in the mountains of northern Vietnam: golden dry grass, huge layered green mountains behind her with big white clouds rolling over the peaks, deep blue sky. "
 "No other people. Light: warm low golden late-afternoon sun from the side, glowing on her skin and the cream blouse. "
 "Look: real smartphone footage, slight sensor grain, natural colours, nothing glossy or CGI. Vertical 9:16. Only one person, no text, no logos, no watermark. "
 "Hands anatomically correct with five fingers. Real photo, natural skin texture.")
with open(os.path.join(D, "..", "ep10-mountain-gingham", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "d1-khung-dau.png", "9:16", "mina-mat-chuan.png;mina-style-ep10-truoc.png;mina-style-ep10-sau.png;the-mau-d1.png", K])
