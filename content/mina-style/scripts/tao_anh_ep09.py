# EP09: ảnh mẫu đồ (váy maxi lụa satin đen hai dây, cổ V, lưng khoét, đồng hồ dây da nâu, tóc dài thẳng xõa, không kính)
# LƯU Ý: ảnh EP09 (09:50) đã thành bộ nhân vật chuẩn chung content/mina-chung/anh/ — KHÔNG chạy lại script này cho EP09. Tập sau chép script, prompt ảnh sau thêm "IGNORE the black dress of the SECOND reference".
# + khung đầu d1 (phố Hà Nội trước tòa nhà Pháp vàng kem cửa chớp xanh). Reel goc/style-goc-09.mp4 42,4 s, bài hát tiếng Việt → nhạc cũ.
import csv, os
D = os.path.dirname(os.path.abspath(__file__))
FACE = ("The young East Asian woman is EXACTLY the woman in the FIRST reference photo: same face, same dark brown almond eyes, same natural brows, same soft lips, slim V-shaped jawline, small stud earrings, "
        "natural realistic skin with fine pores, light makeup with soft pink lips; long glossy BLACK hair worn down, straight and silky with a soft side part, reaching below her shoulder blades; "
        "a slim brown leather strap watch on her left wrist; NO glasses, NO sunglasses, NO necklace. ")
BODY = ("Body EXACTLY like the woman in the SECOND reference photo (same proportions; ignore her clothes and hair): curvy hourglass figure. Her bust is VERY large, full, heavy and round, "
        "clearly the most striking part of her silhouette, above a very tiny cinched waist and very wide rounded hips, full round lifted glutes, shapely legs, soft feminine toned arms and shoulders, NOT muscular: a dramatic, glamorous hourglass, about 166 cm. ")
OUT = ("Outfit, copy exactly: a long BLACK SATIN slip dress (liquid sheen, bias cut) with very thin spaghetti straps and a soft V neckline (fully covering, tasteful), "
       "smoothly skimming her curves, ankle length, with a modest scooped low back. The satin is thick and fully opaque. Simple black flat sandals. Nothing in her hands. "
       "Elegant, minimal, feminine, tasteful, fully clothed. ")
TAIL = "Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
HEAD = ("Photorealistic vertical 9:16 full-body fashion reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head to feet in frame "
        "with a little space above and below. Camera at eye level, ")
m = [[1, "mina-style-ep09-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
      HEAD + "straight-on FRONT view. " + FACE + BODY + OUT + "She stands in a relaxed S-curve, one hand lightly touching her hair, the other relaxed, a soft closed-mouth smile. " + TAIL],
     [2, "mina-style-ep09-sau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png",
      HEAD + "three-quarter BACK view: she stands turned mostly away from the camera, her head turned to the side so her face in profile shows. " + FACE + BODY + OUT
      + "Her long straight black hair falls down her back; the low scooped back of the satin dress is visible. Relaxed stance. " + TAIL]]
with open(os.path.join(D, "..", "models", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(m)
K = ("Photorealistic vertical 9:16 photo. Her face is EXACTLY the face in the FIRST reference photo (close-up); her body and outfit EXACTLY as in the SECOND and THIRD reference photos: soft pink lips, long straight glossy black hair worn down, "
 "the same dramatic hourglass body with a very large full bust, the same long black satin slip dress with thin straps and soft V neckline, brown leather watch, nothing in her hands. "
 "NO glasses, NO sunglasses. Use the FOURTH reference ONLY for the pose and camera angle, not for the face, body, hair or clothes. "
 "Pose: she walks towards the camera in the middle of a quiet street, one hand brushing her hair back from her forehead, the other relaxed by her side, "
 "eyes OPEN looking towards the camera, a gentle soft closed-mouth smile, her slim V-shaped jawline clearly visible, face identical to the FIRST reference, never rounder. "
 "Camera at her eye level about two to three metres away, framing her from the top of her head to the knees. "
 "Setting: an old French colonial street in Hanoi: behind her a big cream-yellow colonial building with tall dark-green wooden louvred shutters and arched windows, a grey asphalt street with white road markings. "
 "No other people. Light: warm low golden late-afternoon sun from the side, soft long shadows. "
 "Look: real smartphone footage, slight sensor grain, natural colours, nothing glossy or CGI. Vertical 9:16. Only one person, no text, no logos, no watermark. "
 "Hands anatomically correct with five fingers. Real photo, natural skin texture.")
with open(os.path.join(D, "..", "ep09-black-satin", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "d1-khung-dau.png", "9:16", "mina-mat-chuan.png;mina-style-ep09-truoc.png;mina-style-ep09-sau.png;the-mau-d1.png", K])
