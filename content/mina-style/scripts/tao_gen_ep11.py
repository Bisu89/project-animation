# EP11 bản B (chủ dự án chọn quần lụa): reel goc/style-goc-11.mp4 (25,1 s, đỉnh núi biển mây). d1 + d2 KHÔNG gửi mẫu.
# KHÔNG mũ/kính/chữ. Nhạc nhac-goc-01. Ảnh mặt = mina-mat-chuan.png chung. Ảnh mẫu = ep11b.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep11-cloud-sweatpants")
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, keep her EXACTLY: her face identical to the close-up face reference photo in every frame "
 "(slim V-shaped jawline, narrow cheeks, dark brown almond eyes, same nose and lips, small stud earrings, never rounder), soft red lips, EXTREMELY long glossy straight BLACK hair reaching her hips, "
 "thin silver bracelet, NO hat, NO glasses. Dramatic curvy hourglass figure, very large full round bust, very tiny waist, very wide rounded hips, soft feminine arms, not muscular. Outfit, unchanged in every frame: "
 "a snug ivory-white ribbed-knit strapless tube top with a short row of tiny pearl buttons (fully covering), cropped to show a slim band of midriff; "
 "low-slung pearl-grey silk satin wide-leg palazzo trousers with a soft sheen that flow and ripple in the wind, thick fully opaque; white pointed flats. Her hands are always empty.\n")
SCENE = ("SCENE: Exactly as the start frame: the top of a high forested mountain, far below a sea of white clouds filling the valleys, layered blue ridges, dense green forest slopes, "
 "a few tiny white wind turbines on a distant ridge, soft blue sky. A strong steady mountain wind blows her very long hair and the silk trousers. No other people.\n"
 "LIGHT: Bright soft morning sun, fresh and clear; the light does not change.\n"
 "CAMERA: Handheld smartphone at HER EYE LEVEL about two and a half metres away, framing her from the top of her head to the knees and KEEPING THIS SAME DISTANCE AND FRAMING THE WHOLE TIME "
 "(it never moves closer, never a face close-up), gentle natural handheld sway, no zoom, ONE continuous take with no cuts, no transitions, no zoom effects.\n")
D1 = ("SHOTS (ONE continuous take, no cuts, calm natural real-time pace):\n"
 "  1) Starting as in the start frame, she lifts her long hair away from her forehead and lets the wind take it, smiling softly at the camera.\n"
 "  2) She turns slowly away from the camera, her back to it, and the wind blows her hip-length black hair out to the side in a long silky stream over the clouds.\n"
 "  3) She sways gently from side to side with her back to the camera, running one hand through her hair.\n"
 "  4) She turns her head and shoulders back to look over her shoulder at the camera with a soft closed-mouth smile, still moving in the final frame.\n")
D2 = ("SHOTS (ONE continuous take, no cuts, same mountain top, same framing, calm natural pace):\n"
 "  1) Continuing from the start frame, she turns all the way back to face the camera, her long hair swinging around her.\n"
 "  2) She folds her arms loosely and sways her hips playfully, the silk trousers rippling in the wind, smiling.\n"
 "  3) She opens one arm out to the side into the wind, palm open, and looks out over the sea of clouds.\n"
 "  4) She lifts one hand to hold her hair back from her face and smiles softly at the camera, hair still blowing in the final frame.\n")
TAIL = ("PHYSICS: Natural movement, feet never slide, the silk trousers ripple with real weight, her very long hair moves naturally in the wind. Hands keep five fingers.\n"
 "EXPRESSION: Charming and calm, soft closed-mouth smiles with lips together, never showing teeth, never a wide open laugh; the face never changes shape.\n"
 "FACE FIX: her face must match the close-up face reference exactly in every frame: slim V-shaped jaw, narrow cheeks, almond eyes, same nose and lips, never rounder or wider.\n"
 "RULES: From the first to the last frame she stays exactly the woman of the start frame and reference photos; the outfit never changes.\n"
 "STYLE: Real smartphone fashion footage, slight sensor grain, natural colours, nothing glossy or CGI.\n"
 "AUDIO: Strong mountain wind, no music, no voice.\n"
 "NEGATIVE: no text, NO HAT, NO GLASSES OR SUNGLASSES, no brown hair, no short hair, no cuts, no transitions, no zoom or blur effects, no second person, no morphing outfit, no sweatpants, no see-through fabric, "
 "no running, no jumping, no muscular body.")
PR = [CHAR + SCENE + D1 + TAIL, CHAR + SCENE + D2 + TAIL]
REF = "mina-mat-chuan.png;mina-style-ep11b-truoc.png;mina-style-ep11b-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","d1-khung-dau-b.png","",REF,"",PR[0]],
        [2,"d2","video/d2.mp4","@cuoi:1","",REF,"",PR[1]]]
CUT = {1: ("0", "9.9")}  # stt -> (cat_tu, cat_den) sau khi xem clip
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
