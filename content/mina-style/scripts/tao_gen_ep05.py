# EP05: Mina làm lại reel goc/style-goc-05.mp4 (28,6 s, ruộng sen, váy satin vàng bơ, không kính). d1 mẫu thô ghép 0–4,6 + 10,0–15,4 (2 cảnh ruộng sen);
# d2 @cuoi:1 KHÔNG gửi video mẫu: đi chậm trên bờ đất, khoanh tay, chắp tay. Máy ngang tầm mắt. Cấm kính.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep05-lotus-satin")
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, keep her EXACTLY: her face identical to the close-up face reference photo in every frame "
 "(slim V-shaped jawline, same nose and lips, never rounder), sleek glossy BLACK chin-length bob, thin gold chain necklace and thin gold bangle, NO glasses or sunglasses ever. "
 "Dramatic curvy hourglass figure, very large full round bust, very tiny waist, very wide rounded hips. Outfit, unchanged in every frame: a butter-yellow silk-satin slip dress with thin "
 "spaghetti straps and a soft draped V neckline that stays fully covering, bias cut, skimming her curves to mid-calf; thick, fully opaque satin. Empty hands.\n")
SCENE = ("SCENE: Exactly as the start frame: a narrow red-earth path at the edge of a lotus pond in the Vietnamese countryside, a dense field of big round green lotus leaves, "
 "a tall leafy green tree on the right, low bushes in the distance, clear pale-blue sky. Still air, a very light breeze. No other people.\n"
 "LIGHT: Warm early-morning side sun, soft golden glow on her skin and the satin; the light does not change.\n"
 "CAMERA: Handheld smartphone at HER EYE LEVEL about two to three metres away, framing her from the top of her head to mid-thigh, stepping back gently if she moves closer, gentle natural handheld sway, "
 "no zoom, no close-up of any body part, ONE continuous take with no cuts, no transitions, no zoom effects, no picture-in-picture.\n")
D1 = ("SHOTS (in this order, filling the whole clip, follow the attached reference video for timing and body movement only, as one continuous take in the same place):\n"
 "  1) Starting as in the start frame, she looks up towards the sun, then turns her face to the camera with a soft smile.\n"
 "  2) She raises one hand and slides her fingers into her hair behind her ear, turning her head to the side in profile, enjoying the morning.\n"
 "  3) She lowers her hand and faces the camera, standing relaxed, swaying her hips gently with a small smile.\n"
 "  4) She turns her body slowly to the side, showing her S-curve silhouette in the satin dress, glancing back over her shoulder at the camera, still moving in the final frame.\n")
D2 = ("SHOTS (ONE continuous take, no cuts, same lotus pond path, eye-level camera, calm natural pace):\n"
 "  1) Continuing from the start frame, she turns back to face the camera and takes a few slow, graceful steps along the earth path towards it; the camera steps back to keep the same framing.\n"
 "  2) She stops and crosses her arms loosely under her bust, tilting her head with a soft smile.\n"
 "  3) She uncrosses her arms and clasps her hands lightly in front of her dress, shoulders relaxed, looking at the camera.\n"
 "  4) She stands in a soft S-curve facing the camera, smiling, still in the final frame.\n")
TAIL = ("PHYSICS: Natural movement, feet never slide, the satin dress moves and catches the light naturally, her bob sways slightly. Hands keep five fingers.\n"
 "EXPRESSION: Calm, charming, soft closed-mouth smiles or a small smile, never a wide open laugh; the face never changes shape.\n"
 "RULES: The attached reference video, if any, is only a black-and-white line drawing of a DIFFERENT woman: copy ONLY her body movement and timing, never her face, hair, clothes, "
 "camera moves, cuts or transition effects. From the first to the last frame she stays exactly the woman of the start frame and reference photos, in the same place.\n"
 "STYLE: Real smartphone fashion footage, slight sensor grain, natural colours, nothing glossy or CGI.\n"
 "AUDIO: Birdsong, soft countryside ambience, no music, no voice.\n"
 "NEGATIVE: no text, NO GLASSES OR SUNGLASSES EVER, no cuts, no transitions, no zoom or blur effects, no change of location, no second person, no morphing outfit, no see-through fabric, "
 "no objects in her hands, no running, no jumping.")
PR = [CHAR + SCENE + D1 + TAIL, CHAR + SCENE + D2 + TAIL]
REF = "mina-mat-ep05.png;mina-style-ep05-truoc.png;mina-style-ep05-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","d1-khung-dau.png","",REF,"mau-d1-tho.mp4",PR[0]],
        [2,"d2","video/d2.mp4","@cuoi:1","",REF,"",PR[1]]]
CUT = {1: ("0", "9.9")}  # stt -> (cat_tu, cat_den) sau khi xem clip
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
