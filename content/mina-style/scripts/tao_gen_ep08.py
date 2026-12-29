# EP08: reel goc/style-goc-08.mp4 (13,6 s, đài ngắm cảnh kính Sa Pa, áo cúp ngực đen + mini caro be). d1 mẫu thô 0–9,9; d2 @cuoi:1 không mẫu.
# KHÔNG kính, KHÔNG cốc nước, KHÔNG chữ. Nhạc nhac-goc-02.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep08-sapa-plaid")
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, keep her EXACTLY: her face identical to the close-up face reference photo in every frame "
 "(slim V-shaped jawline, same nose and lips, never rounder), soft pink-red lips, NO glasses, glossy BLACK hair in a HIGH sleek ponytail with wispy bangs, thin gold bracelet. "
 "Dramatic curvy hourglass figure, very large full round bust, very tiny waist, very wide rounded hips, long legs. Outfit, unchanged in every frame: "
 "a BLACK strapless sweetheart bustier top in thick matte fabric (fully covering), a high-waisted mid-thigh MINI skirt in beige tartan check with an asymmetric front wrap panel and FOUR big round black buttons, "
 "clear transparent PVC heeled mules. Her hands are ALWAYS EMPTY: no cup, no drink, no phone, no bag.\n")
SCENE = ("SCENE: Exactly as the start frame: a high mountain viewing deck in Sa Pa with a light wooden floor and a curved frameless glass railing with round steel clamps; beyond it huge layered green mountains "
 "with white clouds around the peaks and a valley far below with an old steel railway bridge. A light mountain breeze. No other people.\n"
 "LIGHT: Soft bright overcast daylight, cool and fresh; the light does not change.\n"
 "CAMERA: Handheld smartphone at HER EYE LEVEL about three metres away, framing her whole body from head to feet, gentle natural handheld sway, "
 "no zoom, no close-up of any body part, ONE continuous take with no cuts, no transitions, no zoom effects, no picture-in-picture.\n")
D1 = ("SHOTS (in this order, filling the whole clip, follow the attached reference video for timing and body movement only, as one continuous take):\n"
 "  1) Starting as in the start frame, one hand on the glass railing, she looks back over her shoulder at the camera, then turns around to face it.\n"
 "  2) Facing the camera she poses in an S-curve, both hands lightly at her waist, shifting her weight from one leg to the other, a soft smile.\n"
 "  3) She turns sideways and takes a few slow steps along the railing, looking out at the mountains, her ponytail swinging.\n"
 "  4) She turns back to the camera and leans lightly with one hand on the glass, one knee bent, smiling, still moving in the final frame.\n")
D2 = ("SHOTS (ONE continuous take, no cuts, same viewing deck, eye-level camera, calm natural pace):\n"
 "  1) Continuing from the start frame, she turns away from the camera and rests both hands on the top of the glass railing, looking out at the clouds and mountains.\n"
 "  2) She shifts her weight to one hip, her ponytail moving in the breeze, showing the back of the outfit.\n"
 "  3) She glances back over her shoulder at the camera with a soft smile.\n"
 "  4) She turns to face the camera in a relaxed S-curve, one hand touching her ponytail, smiling softly, still in the final frame.\n")
TAIL = ("PHYSICS: Natural movement, feet never slide, the skirt moves naturally, the breeze lifts loose strands of hair. Hands keep five fingers. The glass railing stays solid and straight.\n"
 "EXPRESSION: Charming and relaxed, soft closed-mouth smiles or a small smile, never a wide open laugh, never squinting; the face never changes shape.\n"
 "RULES: The attached reference video, if any, is only a black-and-white line drawing of a DIFFERENT woman: copy ONLY her body movement and timing, never her face, hair, clothes, objects in her hands, "
 "camera moves, cuts or transition effects. From the first to the last frame she stays exactly the woman of the start frame and reference photos.\n"
 "STYLE: Real smartphone fashion footage, slight sensor grain, natural colours, nothing glossy or CGI.\n"
 "AUDIO: Light mountain wind, distant birds, no music, no voice.\n"
 "NEGATIVE: no text, NO GLASSES OR SUNGLASSES EVER, no cup or drink in her hands, no cuts, no transitions, no zoom or blur effects, no second person, no morphing outfit, no see-through fabric, "
 "no running, no jumping.")
PR = [CHAR + SCENE + D1 + TAIL, CHAR + SCENE + D2 + TAIL]
REF = "mina-mat-ep08.png;mina-style-ep08-truoc.png;mina-style-ep08-sau.png"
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
