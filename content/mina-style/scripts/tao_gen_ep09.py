# EP09 (làm lại 2026-12-25: bản mẫu nét vẽ có nhát cắt → Muse đổi mặt từ 1,2 s; giờ d1 KHÔNG gửi mẫu, máy giữ khoảng cách): reel goc/style-goc-09.mp4 (42,4 s, phố Pháp Hà Nội, váy maxi satin đen). d1 mẫu thô 1,4–11,3; d2 @cuoi:1 không mẫu.
# KHÔNG kính, KHÔNG chữ. Nhạc nhac-goc-01. Ảnh mặt = mina-mat-chuan.png chung (= mặt EP09).
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep09-black-satin")
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, keep her EXACTLY: her face identical to the close-up face reference photo in every frame "
 "(slim V-shaped jawline, dark brown almond eyes, same nose and lips, small stud earrings, never rounder), soft pink lips, NO glasses, long glossy straight BLACK hair worn down with a soft side part, "
 "slim brown leather watch on her left wrist. Dramatic curvy hourglass figure, very large full round bust, very tiny waist, very wide rounded hips, soft feminine arms, not muscular. Outfit, unchanged in every frame: "
 "a long BLACK SATIN slip dress with very thin spaghetti straps and a soft V neckline (fully covering), bias cut, skimming her curves to the ankles, modest scooped low back; thick fully opaque satin; "
 "black flat sandals. Her hands are always empty.\n")
SCENE = ("SCENE: Exactly as the start frame: a quiet old French colonial street in Hanoi, a big cream-yellow colonial building with tall dark-green louvred shutters and arched windows, "
 "grey asphalt with white road markings. No other people.\n"
 "LIGHT: Warm low golden late-afternoon sun from the side, soft long shadows, the satin catching the light; the light does not change.\n"
 "CAMERA: Handheld smartphone at HER EYE LEVEL about two to three metres away, framing her from the top of her head to the knees and KEEPING THIS SAME DISTANCE AND FRAMING THE WHOLE TIME (the camera steps back as she walks, it never moves closer, never a face close-up), gentle natural handheld sway, "
 "no zoom, no close-up of any body part, ONE continuous take with no cuts, no transitions, no zoom effects, no picture-in-picture.\n")
D1 = ("SHOTS (ONE continuous take, no cuts, calm natural real-time pace):\n"
 "  1) Starting as in the start frame, she walks slowly towards the camera, brushing her hair back from her forehead, smiling.\n"
 "  2) She sways playfully as she walks, glancing to the side, one hand lightly holding the side of the dress.\n"
 "  3) She slows down and turns her shoulders left and right in a relaxed S-curve, the satin shimmering, a soft smile at the camera.\n"
 "  4) She lifts one hand into her hair and tilts her head with a charming smile, still moving in the final frame.\n")
D2 = ("SHOTS (ONE continuous take, no cuts, same street, eye-level camera, calm natural pace):\n"
 "  1) Continuing from the start frame, she turns away from the camera in a slow spin, her long black hair swinging out in a wide arc.\n"
 "  2) For a moment her back is to the camera, showing the low scooped back of the satin dress and her long straight hair.\n"
 "  3) She keeps turning and comes back round to face the camera, her hair settling, laughing softly with a closed-mouth smile.\n"
 "  4) She walks a step towards the camera and brushes her hair behind her ear, smiling softly, still in the final frame.\n")
TAIL = ("PHYSICS: Natural walking and turning, feet never slide, the satin dress flows and catches the light naturally, her hair swings with real weight. Hands keep five fingers.\n"
 "EXPRESSION: Charming and playful, soft closed-mouth smiles or a small smile, never a wide open laugh, never squinting; the face never changes shape.\n"
 "RULES: The attached reference video, if any, is only a black-and-white line drawing of a DIFFERENT woman: copy ONLY her body movement and timing, never her face, hair, clothes, "
 "camera moves, cuts or transition effects. From the first to the last frame she stays exactly the woman of the start frame and reference photos.\n"
 "STYLE: Real smartphone fashion footage, slight sensor grain, natural colours, nothing glossy or CGI.\n"
 "AUDIO: Quiet city street ambience, no music, no voice.\n"
 "NEGATIVE: no text, NO GLASSES OR SUNGLASSES EVER, no brown hair, no cuts, no transitions, no zoom or blur effects, no second person, no passers-by, no morphing outfit, no see-through fabric, "
 "no running, no jumping, no muscular body.")
PR = [CHAR + SCENE + D1 + TAIL, CHAR + SCENE + D2 + TAIL]
REF = "mina-mat-chuan.png;mina-style-ep09-truoc.png;mina-style-ep09-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","d1-khung-dau.png","",REF,"",PR[0]],
        [2,"d2","video/d2.mp4","@cuoi:1","",REF,"",PR[1]]]
CUT = {1: ("0", "9.9")}  # stt -> (cat_tu, cat_den) sau khi xem clip
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
