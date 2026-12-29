# MẪU CHO TẬP SAU (2026-12-25 chủ dự án: "v1 hơi to quá mất tự nhiên, tập 1 khá ổn") → vòng 1 = đúng cỡ ảnh dáng chuẩn, tự nhiên, không phóng to.
# EP16: ảnh mẫu đồ (set ngà: áo corset hai dây cổ trái tim gấu peplum + chân váy đuôi cá dài ôm xẻ, cao gót mũi nhọn trắng, bản "cháy hơn", BỎ túi + kính cài đầu) + khung đầu d1
# (phòng khách căn hộ sáng, bếp gỗ phía sau, máy đứng yên). Reel goc/style-goc-16.mp4 24,3 s. Bộ nhân vật chuẩn chung.
import csv, os
D = os.path.dirname(os.path.abspath(__file__))
FACE = ("The young East Asian woman is EXACTLY the woman in the FIRST reference photo (close-up): same face, same dark brown almond eyes, same natural brows, same soft lips, "
        "slim V-shaped jawline, natural realistic skin with fine pores, light makeup with soft red lips; long glossy BLACK hair in big soft glamorous waves, the top half pulled back, the rest falling over one shoulder past her chest; "
        "small pearl drop earrings, a thin delicate gold chain necklace, a slim gold bangle; NO hat, NO glasses, NO sunglasses. ")
BODY = ("Body EXACTLY like the woman in the SECOND reference photo (same proportions; IGNORE the black dress of the SECOND reference): curvy hourglass figure. Her bust is full but NATURAL and in proportion, EXACTLY the same size as in the SECOND reference photo, never bigger, never exaggerated, "
        "not the focus of the picture, above a very tiny cinched waist and very wide rounded hips, full round lifted glutes, shapely legs, soft feminine toned arms and shoulders, NOT muscular: "
        "a dramatic, glamorous hourglass, about 166 cm. ")
OUT = ("Outfit, copy exactly, a bold sexy-chic version, both pieces in the SAME soft IVORY / pearl-cream structured crepe: a fitted CORSET top with thin spaghetti straps, "
       "a deep SWEETHEART neckline (a soft natural hint of cleavage, tasteful, fully covering), vertical boning seams, cinched tight at her very tiny waist and ending in a short flared PEPLUM hem; "
       "a long high-waisted MERMAID maxi skirt hugging her wide hips and thighs to the knees, then flaring softly to the floor, with a HIGH front slit up to mid-thigh; "
       "thick, fully opaque fabric. White pointed-toe stiletto heels. Nothing in her hands, NO bag, NO sunglasses. Elegant, seductive, tasteful, fully clothed. ")
TAIL = "Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
HEAD = ("Photorealistic vertical 9:16 full-body fashion reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head to feet in frame "
        "with a little space above and below. Camera at eye level, ")
m = [[1, "mina-style-ep16-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
      HEAD + "straight-on FRONT view. " + FACE + BODY + OUT + "She stands in a relaxed S-curve, hips tilted, one knee forward, one hand lightly touching her hair, one knee forward through the slit, a soft closed-mouth smile. " + TAIL],
     [2, "mina-style-ep16-sau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png",
      HEAD + "three-quarter BACK view: she stands turned mostly away from the camera, her head turned to the side so her face in profile shows. " + FACE + BODY + OUT
      + "Her long wavy black hair falls down her back; the thin straps, the corset back and the mermaid skirt hugging her hips are visible. Relaxed stance. " + TAIL]]
with open(os.path.join(D, "..", "models", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(m)
K = ("Photorealistic vertical 9:16 photo. Her face is EXACTLY the face in the FIRST reference photo (close-up); her body and outfit EXACTLY as in the SECOND and THIRD reference photos: "
 "long wavy black half-up hair, pearl earrings, thin gold necklace, the same hourglass body with a full but natural, proportionate bust exactly as in the SECOND reference, the same ivory corset top with spaghetti straps, sweetheart neckline and peplum, the ivory mermaid maxi skirt with a high slit, white pointed heels. "
 "NO hat, NO glasses, NO sunglasses, NO bag. Use the FOURTH reference ONLY for the pose, place and camera angle, not for the face, body, hair or clothes. "
 "Pose: she stands in a relaxed S-curve, body turned slightly, one hand resting on her hip, the other arm relaxed, one knee forward through the slit; "
 "head turned to the camera, eyes OPEN, a gentle soft closed-mouth smile, face identical to the FIRST reference, never rounder. "
 "Camera on a tripod at chest height about TWO metres away, framing her from the top of her head to her knees (a medium shot, her face clearly visible and not small). "
 "Setting: a bright modern apartment living room: light wood floor, a beige sofa edge at the side, behind her a wooden door and a light wood kitchen with white cabinets and a range hood, a white air conditioner high on the wall, a black ring pendant lamp. No other people. "
 "Light: soft bright daylight from a window, clean and airy. "
 "Look: real smartphone footage, slight sensor grain, natural colours, nothing glossy or CGI. Vertical 9:16. Only one person, no text, no logos, no watermark. "
 "Hands anatomically correct with five fingers. Real photo, natural skin texture.")
with open(os.path.join(D, "..", "ep16-ivory-corset", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "d1-khung-dau.png", "9:16", "mina-mat-chuan.png;mina-style-ep16-truoc.png;mina-style-ep16-sau.png;the-mau-d1.png", K])
