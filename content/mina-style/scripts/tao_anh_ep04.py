# EP04: ảnh mẫu đồ (áo dài tay ôm xanh baby + chân váy satin trắng bạc + kính râm đen suốt video) + khung đầu d1.
# Reel đeo kính cả bài → kính có từ ảnh mẫu (luật chủ dự án: phụ kiện phải thống nhất cả video). Vòng 1 như EP02/03 v3.
import csv, os
D = os.path.dirname(os.path.abspath(__file__))
FACE = ("The young East Asian woman is EXACTLY the woman in the FIRST reference photo: same face shape (slim V-shaped jawline), same natural brows, same soft lips, "
        "natural realistic skin with fine pores, light makeup; long glossy black hair worn DOWN in big soft loose waves past her chest; wearing black rectangular "
        "sunglasses with thick black frames; pearl drop earrings. ")
BODY = ("Body EXACTLY like the woman in the SECOND reference photo (same proportions; ignore her clothes and hair): curvy hourglass figure. Her bust is VERY large, full, heavy and round, "
        "clearly the most striking part of her silhouette, above a very tiny cinched waist and very wide rounded hips: a dramatic, glamorous hourglass, about 166 cm. ")
OUT = ("Outfit (soft-glam look): a body-hugging baby-blue long-sleeve top in thick stretch knit with a subtle tone-on-tone embroidered texture, round neckline, clinging tightly "
       "to her very full bust and tiny waist, tucked in; a high-waisted silvery-white satin midi skirt, fitted over her rounded hips then falling softly to mid-calf; "
       "thick, fully opaque fabrics (not see-through); white strappy heels. Elegant, feminine, figure-flattering, tasteful, fully clothed. ")
TAIL = "Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
HEAD = ("Photorealistic vertical 9:16 full-body fashion reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head to feet in frame "
        "with a little space above and below. Camera at eye level, ")
m = [[1, "mina-style-ep04-truoc.png", "9:16", "mina-mat-ref.png;mina-dang-v1-ref.png",
      HEAD + "straight-on FRONT view. " + FACE + BODY + OUT + "She stands in a confident S-curve, arms loosely crossed under her bust, a soft confident smile. " + TAIL],
     [2, "mina-style-ep04-sau.png", "9:16", "mina-mat-ref.png;mina-style-ep01-sau.png",
      HEAD + "three-quarter BACK view: she stands turned mostly away from the camera, her head turned to the side so her profile with the sunglasses shows. " + FACE + BODY + OUT
      + "Her long loose black waves fall down her back. Relaxed stance. " + TAIL]]
with open(os.path.join(D, "..", "models", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(m)
K = ("Photorealistic vertical 9:16 photo. The woman is EXACTLY the woman in the FIRST and SECOND reference photos: same face, same black rectangular sunglasses, pearl drop earrings, "
 "long glossy loose black waves, the same dramatic hourglass body with a very large full bust, the same body-hugging baby-blue embroidered long-sleeve knit top tucked into the "
 "silvery-white satin midi skirt (thick, fully opaque fabrics). Use the THIRD reference ONLY for the pose and camera angle, not for the face, body, hair or clothes. "
 "Pose: she stands at a black wrought-iron balcony railing with her back three-quarters to the camera, her head turned to her right so her profile with the sunglasses shows, "
 "a strong breeze blowing her long black hair out to the left, her hands resting on the railing. Camera at her eye level about two metres away, framing her from the top of her head to mid-thigh. "
 "Setting: a sunny upper-floor balcony of a seaside resort town in southern Vietnam: the black iron railing with rounded arches at waist height, below and behind a wide sandy plaza, "
 "low cream buildings with red tile roofs, young palm and green trees, a few parked cars, a bright blue sky with big white fluffy clouds. Light: bright midday sun, crisp natural light. "
 "Look: real smartphone footage, slight sensor grain, natural colours, nothing glossy or CGI. Vertical 9:16. Only one person, no text, no logos, no watermark. "
 "Hands anatomically correct with five fingers. Real photo, natural skin texture.")
with open(os.path.join(D, "..", "ep04-blue-balcony", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "d1-khung-dau.png", "9:16", "mina-style-ep04-truoc.png;mina-style-ep04-sau.png;the-mau-d1.png", K])
