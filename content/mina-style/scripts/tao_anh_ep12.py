# EP12: ảnh mẫu đồ (váy maxi quây vải nhăn crinkle kem ôm body xẻ đùi, vòng cổ vàng, đi chân trần, tóc đen dài) + khung đầu d1
# (nằm tựa gối trên nệm trắng ở bè gỗ ven sông, đèn lồng đen, núi). Reel goc/style-goc-12.mp4 15,4 s (13,67 s sau là quảng cáo). Bản "cháy hơn". Bộ nhân vật chuẩn chung.
import csv, os
D = os.path.dirname(os.path.abspath(__file__))
FACE = ("The young East Asian woman is EXACTLY the woman in the FIRST reference photo (close-up): same face, same dark brown almond eyes, same natural brows, same soft lips, "
        "slim V-shaped jawline, natural realistic skin with fine pores, light makeup with soft red lips; long glossy BLACK hair worn down, softly waved, past her chest; "
        "small stud earrings, a slim gold collar necklace; NO hat, NO glasses, NO sunglasses. ")
BODY = ("Body EXACTLY like the woman in the SECOND reference photo (same proportions; IGNORE the black dress of the SECOND reference): curvy hourglass figure. Her bust is VERY large, full, heavy and round, "
        "clearly the most striking part of her silhouette, above a very tiny cinched waist and very wide rounded hips, full round lifted glutes, shapely legs, soft feminine toned arms and shoulders, NOT muscular: "
        "a dramatic, glamorous hourglass, about 166 cm. ")
OUT = ("Outfit, copy exactly, a bold sexy-chic version: a long CREAM strapless bodycon maxi dress in thick textured CRINKLE (plissé) knit fabric, "
       "a soft SWEETHEART neckline (deep cleavage, tasteful, fully covering), hugging her bust, tiny waist and wide hips like a mermaid silhouette, a HIGH side slit up to the upper thigh, "
       "and a softly ruffled hem at the ankles; thick, fully opaque fabric. BAREFOOT. Nothing in her hands. Dreamy, romantic, seductive, tasteful, fully clothed. ")
TAIL = "Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
HEAD = ("Photorealistic vertical 9:16 full-body fashion reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head to feet in frame "
        "with a little space above and below. Camera at eye level, ")
m = [[1, "mina-style-ep12-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
      HEAD + "straight-on FRONT view. " + FACE + BODY + OUT + "She stands in a relaxed S-curve, hips tilted, one knee forward through the slit, one hand lightly running through her hair, a soft closed-mouth smile. " + TAIL],
     [2, "mina-style-ep12-sau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png",
      HEAD + "three-quarter BACK view: she stands turned mostly away from the camera, her head turned to the side so her face in profile shows. " + FACE + BODY + OUT
      + "Her very long straight black hair falls to her hips; the smooth strapless back of the crinkle dress is visible. Relaxed stance. " + TAIL]]
with open(os.path.join(D, "..", "models", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(m)
K = ("Photorealistic vertical 9:16 photo. Her face is EXACTLY the face in the FIRST reference photo (close-up); her body and outfit EXACTLY as in the SECOND and THIRD reference photos: "
 "long softly waved black hair, gold collar necklace, the same dramatic hourglass body with a very large full bust, the same cream strapless crinkle-knit sweetheart maxi dress with a high side slit, barefoot. "
 "NO hat, NO glasses. Use the FOURTH reference ONLY for the pose, place and camera angle, not for the face, body, hair or clothes. "
 "Pose: she reclines on a big white fluffy duvet, leaning back against two large white pillows, her legs stretched out together and slightly bent, one bare leg showing through the slit, "
 "one hand lifting her hair, the other resting on the bed, her body making a soft S-curve; head turned to the camera, eyes OPEN, a gentle soft closed-mouth smile, face identical to the FIRST reference, never rounder. "
 "Camera at chest height about TWO metres away, slightly above her, framing her from the top of her head to her knees (a medium shot, her face clearly visible and not small). "
 "Setting: a floating wooden deck on a wide calm river: the white duvet and pillows fill the deck, a woven rope edge, two tall black metal lanterns with candles and a small wooden tray with red roses at the side, "
 "the grey-green river behind, green trees and leaves hanging over the top of the frame, a forested hill and a far bank in the distance. No other people. "
 "Light: soft cloudy late-afternoon daylight, calm and dreamy. "
 "Look: real smartphone footage, slight sensor grain, natural colours, nothing glossy or CGI. Vertical 9:16. Only one person, no text, no logos, no watermark. "
 "Hands and feet anatomically correct with five fingers and five toes. Real photo, natural skin texture.")
with open(os.path.join(D, "..", "ep12-river-bed", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "d1-khung-dau.png", "9:16", "mina-mat-chuan.png;mina-style-ep12-truoc.png;mina-style-ep12-sau.png;the-mau-d1.png", K])
