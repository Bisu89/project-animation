# EP06: ảnh mẫu đồ (váy body hai dây màu kem dài trên gối, kính mắt mèo đen SUỐT video, áo khoác len kem cầm tay) + khung đầu d1 (bờ hồ thông).
# Reel goc/style-goc-06.mp4 13,9 s, quay liền, kính cả bài → kính từ ảnh mẫu. Vòng 1 như EP02–05.
import csv, os
D = os.path.dirname(os.path.abspath(__file__))
FACE = ("The young East Asian woman is EXACTLY the woman in the FIRST reference photo: same face shape (slim V-shaped jawline), same natural brows, same soft lips, "
        "natural realistic skin with fine pores, light makeup with red lips; long glossy BLACK hair worn down in big soft loose waves past her chest; "
        "wearing black cat-eye sunglasses; a thin gold chain necklace with a small pendant and a thin gold bangle. ")
BODY = ("Body EXACTLY like the woman in the SECOND reference photo (same proportions; ignore her clothes and hair): curvy hourglass figure. Her bust is VERY large, full, heavy and round, "
        "clearly the most striking part of her silhouette, above a very tiny cinched waist and very wide rounded hips: a dramatic, glamorous hourglass, about 166 cm. ")
OUT = ("Outfit: a cream-white bodycon dress in thick ribbed stretch knit with thin spaghetti straps and a modest scoop neckline, hugging her very full bust, tiny waist "
       "and rounded hips, hem just above the knee; thick, fully opaque fabric (not see-through); tan suede ankle boots. In one hand she carries a chunky cream knit cardigan "
       "folded over her forearm. Elegant, feminine, figure-flattering, tasteful, fully clothed. ")
TAIL = "Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
HEAD = ("Photorealistic vertical 9:16 full-body fashion reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head to feet in frame "
        "with a little space above and below. Camera at eye level, ")
m = [[1, "mina-style-ep06-truoc.png", "9:16", "mina-mat-ref.png;mina-dang-v1-ref.png",
      HEAD + "straight-on FRONT view. " + FACE + BODY + OUT + "She stands in a relaxed S-curve, the cardigan over her left forearm, her right hand relaxed, a soft confident smile. " + TAIL],
     [2, "mina-style-ep06-sau.png", "9:16", "mina-mat-ref.png;mina-style-ep01-sau.png",
      HEAD + "three-quarter BACK view: she stands turned mostly away from the camera, her head turned to the side so her face in profile shows. " + FACE + BODY + OUT
      + "Her long black waves fall down her back; the cardigan hangs from her hand. Relaxed stance. " + TAIL]]
with open(os.path.join(D, "..", "models", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(m)
K = ("Photorealistic vertical 9:16 photo. The woman is EXACTLY the woman in the FIRST and SECOND reference photos: same face, same black cat-eye sunglasses, red lips, gold pendant necklace, "
 "long glossy loose black waves, the same dramatic hourglass body with a very large full bust, the same cream-white ribbed bodycon dress with thin straps and modest scoop neckline, hem just above the knee "
 "(thick, fully opaque knit), carrying the chunky cream knit cardigan over her left forearm. Use the THIRD reference ONLY for the pose and camera angle, not for the face, body, hair or clothes. "
 "Pose: she walks towards the camera along the grassy shore of a calm lake, body three-quarters to the camera, her face turned slightly to her right, a soft confident smile, her right arm swinging naturally. "
 "Camera at her eye level about two to three metres away, framing her from the top of her head to mid-thigh. "
 "Setting: the shore of a still mountain lake in Da Lat, Vietnam: deep-blue water with mirror reflections behind her, a far shore of tall dark-green pine trees and green lawn, clear deep-blue sky. "
 "Light: bright clear morning sun, crisp, high contrast. Look: real smartphone footage, slight sensor grain, natural colours, nothing glossy or CGI. Vertical 9:16. Only one person, no text, no logos, no watermark. "
 "Hands anatomically correct with five fingers. Real photo, natural skin texture.")
with open(os.path.join(D, "..", "ep06-lakeside-cream", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "d1-khung-dau.png", "9:16", "mina-style-ep06-truoc.png;mina-style-ep06-sau.png;the-mau-d1.png", K])
