# EP07: ảnh mẫu đồ (váy maxi voan trắng hai dây đính hoa nhỏ, có lót dày, tóc dài xõa bay, không kính) + khung đầu d1 (bờ kè biển lộng gió).
# Reel goc/style-goc-07.mp4 22,2 s, cắt 16,0 s, không kính → NEGATIVE kính. Vòng 1 như EP02–06.
import csv, os
D = os.path.dirname(os.path.abspath(__file__))
FACE = ("The young East Asian woman is EXACTLY the woman in the FIRST reference photo: same face shape (slim V-shaped jawline), same natural brows, same soft lips, "
        "natural realistic skin with fine pores, light makeup with soft red lips; long glossy BLACK hair worn down in big soft loose waves past her chest; "
        "a thin gold chain necklace with a small pendant; NO glasses, NO sunglasses. ")
BODY = ("Body EXACTLY like the woman in the SECOND reference photo (same proportions; ignore her clothes and hair): curvy hourglass figure. Her bust is VERY large, full, heavy and round, "
        "clearly the most striking part of her silhouette, above a very tiny cinched waist and very wide rounded hips: a dramatic, glamorous hourglass, about 166 cm. ")
OUT = ("Outfit, copy this dress exactly: a long IVORY (warm off-white) chiffon maxi sundress. Bodice: two soft triangle V-neck cups with a tiny ruffled edge, neckline fully covering (tasteful), "
       "and a thin ruffle trim running horizontally right under the bust. Thin spaghetti straps, each with ONE large 3D ivory fabric flower sewn on the front of the strap near the shoulder, "
       "and a long thin ivory tie string hanging loose from each strap down to the waist. From under the bust to the hips: a long fitted section of fine VERTICAL pin-tuck pleats hugging her tiny waist and hips. "
       "Below the hips: a long airy flowing chiffon skirt to the ankles with just ONE soft gathered seam, over a THICK fully opaque ivory lining (never see-through, even in bright sun). "
       "White flat sandals. Romantic, feminine, summery, figure-flattering, tasteful, fully clothed. ")
TAIL = "Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
HEAD = ("Photorealistic vertical 9:16 full-body fashion reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head to feet in frame "
        "with a little space above and below. Camera at eye level, ")
m = [[1, "mina-style-ep07-truoc.png", "9:16", "mina-mat-ref.png;mina-dang-v1-ref.png",
      HEAD + "straight-on FRONT view. " + FACE + BODY + OUT + "She stands in a relaxed S-curve, one hand lightly touching her hair, the other relaxed, a soft closed-mouth smile. " + TAIL],
     [2, "mina-style-ep07-sau.png", "9:16", "mina-mat-ref.png;mina-style-ep01-sau.png",
      HEAD + "three-quarter BACK view: she stands turned mostly away from the camera, her head turned to the side so her face in profile shows. " + FACE + BODY + OUT
      + "Her long black waves fall down her back; the long skirt falls in soft layers. Relaxed stance. " + TAIL]]
with open(os.path.join(D, "..", "models", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(m)
K = ("Photorealistic vertical 9:16 photo. The woman is EXACTLY the woman in the FIRST and SECOND reference photos: same face, soft red lips, gold pendant necklace, "
 "long glossy loose black waves, the same dramatic hourglass body with a very large full bust, the same long ivory chiffon maxi sundress: triangle V-neck cups with tiny ruffle edge (fully covering), ruffle trim under the bust, one large 3D flower on each thin strap with long hanging tie strings, "
 "long vertical pin-tuck pleated section from under the bust to the hips, then a flowing chiffon skirt over a thick opaque lining. NO glasses, NO sunglasses. Use the THIRD reference ONLY for the pose and camera angle, not for the face, body, hair or clothes. "
 "Pose: she stands facing the camera on a seaside stone pier, a strong sea wind blowing her long black hair out to one side and lifting the long skirt and the strap tie strings, her hands relaxed behind her back, "
 "head tilted slightly, eyes OPEN looking towards the camera, a gentle soft closed-mouth smile (not a big grin), her slim V-shaped jawline clearly visible, face never rounder than in the FIRST reference. Camera at her eye level about two to three metres away, framing her from the top of her head to the knees. "
 "Setting: a bay in Nha Trang, Vietnam: choppy deep-teal sea right behind her, a few small colourful wooden fishing boats, distant green hills and a hazy city skyline on the far shore, "
 "bright blue sky with thin wispy clouds. Light: warm late-afternoon sun from the side, golden light on her skin and the white dress. "
 "Look: real smartphone footage, slight sensor grain, natural colours, nothing glossy or CGI. Vertical 9:16. Only one person, no text, no logos, no watermark. "
 "Hands anatomically correct with five fingers. Real photo, natural skin texture.")
with open(os.path.join(D, "..", "ep07-sea-breeze", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "d1-khung-dau.png", "9:16", "mina-style-ep07-truoc.png;mina-style-ep07-sau.png;the-mau-d1.png", K])
