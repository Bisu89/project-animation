# EP04: Mina làm lại reel goc/style-goc-04.mp4 (13,7 s, ban công, kính râm cả bài). d1 mẫu thô 0–9,9 (quay liền, không hiệu ứng chuyển);
# d2 @cuoi:1 KHÔNG gửi video mẫu (cách đạt ở EP02 d3, EP03 d2). Máy ngang tầm mắt. Kính râm suốt video.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep04-blue-balcony")
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, keep her EXACTLY: her face identical to the close-up face reference photo in every frame "
 "(slim V-shaped jawline, same nose and lips, never rounder), ALWAYS wearing the same black rectangular sunglasses with thick black frames in every single frame, pearl drop earrings, "
 "long glossy black hair worn down in big soft loose waves. Dramatic curvy hourglass figure, very large full round bust, very tiny waist, very wide rounded hips. Outfit, unchanged in every frame: "
 "a body-hugging baby-blue long-sleeve knit top with subtle embroidered texture, tucked into a high-waisted silvery-white satin midi skirt; thick, fully opaque fabrics. Empty hands.\n")
SCENE = ("SCENE: Exactly as the start frame: a sunny upper-floor balcony with a black wrought-iron railing with rounded arches at waist height; behind, a sandy plaza, low cream buildings "
 "with red tile roofs, young palm trees, a few parked cars, bright blue sky with big white clouds. A steady breeze. No other people.\n"
 "LIGHT: Bright midday sun, crisp natural light; the light does not change.\n"
 "CAMERA: Handheld smartphone at HER EYE LEVEL about two metres away, framing her from the top of her head to mid-thigh, gentle natural handheld sway, no zoom, no close-up of any body part, "
 "ONE continuous take with no cuts, no transitions, no zoom effects, no picture-in-picture.\n")
D1 = ("SHOTS (in this order, filling the whole clip, follow the attached reference video for timing and body movement only, as one continuous take):\n"
 "  1) Starting as in the start frame, she stands at the railing with her back to the camera, head turned in profile, the breeze blowing her long hair; she slowly turns her head left and right enjoying the wind.\n"
 "  2) She turns around naturally to face the camera and crosses her arms loosely under her bust, a confident smile behind the sunglasses.\n"
 "  3) She uncrosses her arms and flips her long hair over her shoulder with one hand, turning her head.\n"
 "  4) Facing the camera she poses, shoulders back, swaying gently, one hand lightly touching her hair, still moving in the final frame.\n")
D2 = ("SHOTS (ONE continuous take, no cuts, same balcony, eye-level camera, calm natural pace):\n"
 "  1) Continuing from the start frame, she runs her fingers through her long hair, tilting her head with a soft smile.\n"
 "  2) She sways her hips gently and turns her shoulders a little to the left and right, posing confidently for the camera.\n"
 "  3) She rests one hand lightly on the railing beside her, leans slightly and smiles at the camera.\n"
 "  4) She stands relaxed in a soft S-curve facing the camera, smiling, still in the final frame.\n")
TAIL = ("PHYSICS: Natural movement, feet never slide, the knit top and satin skirt move naturally, the breeze lifts her hair. Hands keep five fingers. The sunglasses stay on her face the whole time.\n"
 "EXPRESSION: Confident, charming, soft closed-mouth smiles or a small smile, never a wide open laugh; the face never changes shape.\n"
 "RULES: The attached reference video, if any, is only a black-and-white line drawing of a DIFFERENT woman: copy ONLY her body movement and timing, never her face, hair, clothes, "
 "camera moves, cuts or transition effects. From the first to the last frame she stays exactly the woman of the start frame and reference photos.\n"
 "STYLE: Real smartphone fashion footage, slight sensor grain, natural colours, nothing glossy or CGI.\n"
 "AUDIO: Breeze, distant town ambience, no music, no voice.\n"
 "NEGATIVE: no text, never removing the sunglasses, no cuts, no transitions, no second person, no morphing outfit, no see-through fabric, no objects in her hands, no running, no jumping.")
PR = [CHAR + SCENE + D1 + TAIL, CHAR + SCENE + D2 + TAIL]
REF = "mina-mat-ep04.png;mina-style-ep04-truoc.png;mina-style-ep04-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","d1-khung-dau.png","",REF,"mau-d1-000-099-tho.mp4",PR[0]],
        [2,"d2","video/d2.mp4","@cuoi:1","",REF,"",PR[1]]]
CUT = {1: ("0", "9.9")}  # stt -> (cat_tu, cat_den) sau khi xem clip
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
