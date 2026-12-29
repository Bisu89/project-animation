# EP11 bản B (quần lụa, chủ dự án: "thêm 1 bản quần lụa"): ảnh mẫu đồ (áo quây gân trắng ngà croptop hàng cúc nhỏ + quần nỉ ống rộng xám cạp trễ, tóc đen thẳng rất dài tới hông, vòng tay bạc,
# đồ "cháy hơn" reel) + khung đầu d1 (đỉnh núi trên biển mây, rừng, tua-bin gió xa). Reel goc/style-goc-11.mp4 25,1 s. Bộ nhân vật chuẩn chung.
import csv, os
D = os.path.dirname(os.path.abspath(__file__))
FACE = ("The young East Asian woman is EXACTLY the woman in the FIRST reference photo (close-up): same face, same dark brown almond eyes, same natural brows, same soft lips, "
        "slim V-shaped jawline, natural realistic skin with fine pores, light makeup with soft red lips; EXTREMELY long glossy straight BLACK hair worn down, silky, reaching her hips; "
        "small stud earrings, a thin silver bracelet; NO hat, NO glasses, NO sunglasses, NO necklace. ")
BODY = ("Body EXACTLY like the woman in the SECOND reference photo (same proportions; IGNORE the black dress of the SECOND reference): curvy hourglass figure. Her bust is VERY large, full, heavy and round, "
        "clearly the most striking part of her silhouette, above a very tiny cinched waist and very wide rounded hips, full round lifted glutes, shapely legs, soft feminine toned arms and shoulders, NOT muscular: "
        "a dramatic, glamorous hourglass, about 166 cm. ")
OUT = ("Outfit, copy exactly, a bold sexy-chic version: a snug IVORY-WHITE strapless tube top in thick ribbed knit with a straight neckline (deep cleavage, tasteful, fully covering) "
       "and a short row of tiny pearl buttons down the centre front, CROPPED to show a slim band of bare toned midriff; "
       "PEARL-GREY SILK SATIN wide-leg palazzo trousers with a soft liquid sheen, sitting LOW on her hips with a smooth fitted waistband, long fluid legs that flow and ripple in the wind down to the floor, thick fully opaque satin; "
       "simple white pointed flats. Nothing in her hands. Effortless silky-chic, figure-hugging on top, tasteful, fully clothed. ")
TAIL = "Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
HEAD = ("Photorealistic vertical 9:16 full-body fashion reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head to feet in frame "
        "with a little space above and below. Camera at eye level, ")
m = [[1, "mina-style-ep11b-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
      HEAD + "straight-on FRONT view. " + FACE + BODY + OUT + "She stands in a relaxed S-curve, hips tilted, one hand lightly running through her long hair, a soft closed-mouth smile. " + TAIL],
     [2, "mina-style-ep11b-sau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png",
      HEAD + "three-quarter BACK view: she stands turned mostly away from the camera, her head turned to the side so her face in profile shows. " + FACE + BODY + OUT
      + "Her very long straight black hair falls to her hips; the back of the tube top and the low waistband of the silk trousers are visible. Relaxed stance. " + TAIL]]
with open(os.path.join(D, "..", "models", "gen-anh-ep11b.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(m)
K = ("Photorealistic vertical 9:16 photo. Her face is EXACTLY the face in the FIRST reference photo (close-up); her body and outfit EXACTLY as in the SECOND and THIRD reference photos: "
 "extremely long straight black hair to her hips, the same dramatic hourglass body with a very large full bust, the same ivory ribbed strapless cropped tube top with tiny front buttons, "
 "the same low-slung pearl-grey silk satin wide-leg trousers, nothing in her hands. NO hat, NO glasses. "
 "Use the FOURTH reference ONLY for the pose and camera angle, not for the face, body, hair or clothes. "
 "Pose: she stands three-quarters to the camera on a mountain top, one hand lifting her long hair from her forehead, the wind blowing the rest of her hair to the side, "
 "eyes OPEN looking towards the camera, a gentle soft closed-mouth smile, face identical to the FIRST reference, never rounder. "
 "Camera at her eye level about two and a half metres away, framing her from the top of her head to the knees. "
 "Setting: the top of a high forested mountain at sunrise: far below a sea of white clouds filling the valleys, layered blue mountain ridges, dense green forest slopes, a few tiny white wind turbines on a distant ridge, "
 "soft blue sky with white clouds. No other people. Light: bright soft morning sun, fresh and clear. "
 "Look: real smartphone footage, slight sensor grain, natural colours, nothing glossy or CGI. Vertical 9:16. Only one person, no text, no logos, no watermark. "
 "Hands anatomically correct with five fingers. Real photo, natural skin texture.")
with open(os.path.join(D, "..", "ep11-cloud-sweatpants", "gen-anh-b.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "d1-khung-dau-b.png", "9:16", "mina-mat-chuan.png;mina-style-ep11b-truoc.png;mina-style-ep11b-sau.png;the-mau-d1.png", K])
