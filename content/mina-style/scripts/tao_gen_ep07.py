# EP07: reel goc/style-goc-07.mp4 (bờ kè biển, váy maxi voan trắng ngà). d1 mẫu thô 0–9,9; d2 @cuoi:1 không mẫu. KHÔNG kính. Nhạc nhac-goc-01.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep07-sea-breeze")
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, keep her EXACTLY: her face identical to the close-up face reference photo in every frame "
 "(slim V-shaped jawline, same nose and lips, never rounder), red lips, NO glasses, thin gold pendant necklace, long glossy BLACK hair worn down in big soft loose waves. "
 "Dramatic curvy hourglass figure, very large full round bust, very tiny waist, very wide rounded hips. Outfit, unchanged in every frame: a long ivory chiffon maxi sundress, "
 "two soft triangle V-neck cups with a tiny ruffled edge (fully covering), a thin ruffle trim under the bust, thin spaghetti straps each with ONE large 3D ivory fabric flower and a long thin "
 "ivory tie string hanging loose, a fitted section of fine vertical pin-tuck pleats from under the bust to the hips, then a long airy chiffon skirt to the ankles over a THICK fully opaque ivory lining; "
 "white flat sandals. Nothing in her hands.\n")
SCENE = ("SCENE: Exactly as the start frame: a stone pier on Nha Trang bay, deep-blue choppy sea, small colourful fishing boats, green hills on the far shore, blue sky with thin clouds. "
 "A STRONG sea wind blows constantly from one side: her hair, the chiffon skirt and the tie strings fly in the wind the whole time. No other people.\n"
 "LIGHT: Warm late-afternoon sun, bright and golden; the light does not change.\n"
 "CAMERA: Handheld smartphone at HER EYE LEVEL about two to three metres away, framing her from the top of her head to the knees, following her gently, natural handheld sway, "
 "no zoom, no close-up of any body part, ONE continuous take with no cuts, no transitions, no zoom effects, no picture-in-picture.\n")
D1 = ("SHOTS (in this order, filling the whole clip, follow the attached reference video for timing and body movement only, as one continuous take):\n"
 "  1) Starting as in the start frame, hands behind her back, she sways playfully in the wind and turns her head to look out over the sea, smiling.\n"
 "  2) She lifts one hand into her hair and lets the wind blow her long waves back as she turns slowly sideways.\n"
 "  3) She walks slowly along the pier in profile, touching her hair by her ear, the skirt flying out behind her.\n"
 "  4) She keeps walking slowly, glancing down and then towards the camera with a soft smile, still moving in the final frame.\n")
D2 = ("SHOTS (ONE continuous take, no cuts, same pier, eye-level camera, calm natural pace):\n"
 "  1) Continuing from the start frame, she walks slowly along the pier, the chiffon skirt and tie strings flying in the wind.\n"
 "  2) She stops and turns three-quarters to the camera, one hand lightly holding the skirt, showing her S-curve silhouette.\n"
 "  3) She raises one hand into her hair as the wind blows it back, eyes half closed, a soft smile.\n"
 "  4) She turns to face the camera in a relaxed S-curve, smiling softly, hair and skirt still blowing in the final frame.\n")
TAIL = ("PHYSICS: Natural walking, feet never slide, the chiffon skirt and tie strings flutter naturally in the wind, the wind lifts her hair. Hands keep five fingers. The two strap flowers stay on the straps the whole time.\n"
 "EXPRESSION: Charming and relaxed, soft closed-mouth smiles or a small smile, never a wide open laugh, never squinting; the face never changes shape.\n"
 "RULES: The attached reference video, if any, is only a black-and-white line drawing of a DIFFERENT woman: copy ONLY her body movement and timing, never her face, hair, clothes, "
 "camera moves, cuts or transition effects. From the first to the last frame she stays exactly the woman of the start frame and reference photos.\n"
 "STYLE: Real smartphone fashion footage, slight sensor grain, natural colours, nothing glossy or CGI.\n"
 "AUDIO: Strong sea wind, waves, no music, no voice.\n"
 "NEGATIVE: no text, NO GLASSES OR SUNGLASSES EVER, no cuts, no transitions, no zoom or blur effects, no second person, no morphing outfit, no see-through fabric, "
 "no brown hair, no running, no jumping.")
PR = [CHAR + SCENE + D1 + TAIL, CHAR + SCENE + D2 + TAIL]
REF = "mina-mat-ep07.png;mina-style-ep07-truoc.png;mina-style-ep07-sau.png"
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
