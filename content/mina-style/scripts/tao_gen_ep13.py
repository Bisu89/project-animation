# EP13: reel goc/style-goc-13.mp4 (ven hồ dưới vách núi đá vôi, gió thổi tóc). Áo khoác nỉ xám lửng kéo khóa giữa ngực + áo quây gân xám, quần nỉ xám cạp trễ ống loe, sneaker trắng.
# d1 + d2 KHÔNG gửi mẫu. KHÔNG mũ/kính/túi/chữ. Nhạc nhac-goc-01. Ảnh mặt = mina-mat-chuan.png chung.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep13-lake-cliff")
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, keep her EXACTLY: her face identical to the close-up face reference photo in every frame "
 "(slim V-shaped jawline, narrow cheeks, dark brown almond eyes, same nose and lips, small stud earrings, never rounder), soft red lips, long glossy softly waved BLACK hair past her chest, slim gold necklace, "
 "NO hat, NO glasses, NO bag. Dramatic curvy hourglass figure, very large full round bust, very tiny waist, very wide rounded hips, soft feminine arms, not muscular. Outfit, unchanged in every frame: "
 "a heather-grey fleece cropped zip-up jacket with a small round collar, the silver zipper open to mid-chest over a fitted grey ribbed bandeau top (fully covering), two chest patch pockets, huge puffy balloon sleeves, "
 "ribbed hem cropped high above her bare tiny waist; matching grey fleece low-rise flared pants with a fold-over waistband and button tabs; white sneakers; fully opaque.\n")
SCENE = ("SCENE: Exactly as the start frame: the grassy bank of a calm green lake, tall dry reeds and wild grass, a huge grey limestone cliff with vertical ridges and green bushes behind the lake, "
 "a pale dirt path along the bank. A steady breeze blows her hair. No other people.\n"
 "LIGHT: Bright hazy late-morning sun, soft and natural; the light does not change.\n"
 "CAMERA: Handheld smartphone at eye level about two metres away, framing her from the top of her head to mid-thigh (medium shot), KEEPING THIS SAME DISTANCE AND FRAMING THE WHOLE TIME "
 "(never moves closer, never a face close-up), gently following her, ONE continuous take with no cuts, no transitions.\n")
D1 = ("SHOTS (ONE continuous take, no cuts, graceful real-time pace):\n"
 "  1) Starting as in the start frame, hand shading her eyes from the sun, she looks out at the lake, then lowers her hand and smiles at the camera.\n"
 "  2) The wind blows her long hair across her face; she runs her hand through her hair and sweeps it back.\n"
 "  3) She turns slowly half away from the camera, hips swaying, and looks back over her shoulder, her hair flowing.\n"
 "  4) She turns back to face the camera in a relaxed S-curve and gives a gentle closed-mouth smile, still moving slightly in the final frame.\n")
D2 = ("SHOTS (ONE continuous take, no cuts, same place, same framing, graceful pace):\n"
 "  1) Continuing from the start frame, she walks slowly along the dirt path by the lake, hips swaying, the camera moving back with her at the same distance.\n"
 "  2) She lifts one hand into her hair while the breeze lifts it.\n"
 "  3) She stops, turns her body sideways and looks back over her shoulder at the camera.\n"
 "  4) She turns to face the camera and smiles softly, relaxed, still in the final frame.\n")
TAIL = ("PHYSICS: Natural movement and walking, feet stay on the ground, the fleece fabric moves naturally, hair blows in the wind. Hands keep five fingers.\n"
 "EXPRESSION: Bright and charming, soft closed-mouth smiles with lips together, never showing teeth, never a wide open laugh; the face never changes shape.\n"
 "FACE FIX: her face must match the close-up face reference exactly in every frame: slim V-shaped jaw, narrow cheeks, almond eyes, same nose and lips, never rounder or wider.\n"
 "RULES: From the first to the last frame she stays exactly the woman of the start frame and reference photos; the outfit never changes, the jacket zipper stays at mid-chest.\n"
 "STYLE: Real smartphone fashion footage, slight sensor grain, natural colours, nothing glossy or CGI.\n"
 "AUDIO: Soft wind and reeds, no music, no voice.\n"
 "NEGATIVE: no text, NO HAT, NO GLASSES, NO BAG, no brown hair, no cuts, no transitions, no zoom-in, no face close-up, no second person, no morphing outfit, no see-through fabric, "
 "no muscular body.")
PR = [CHAR + SCENE + D1 + TAIL, CHAR + SCENE + D2 + TAIL]
REF = "mina-mat-chuan.png;mina-style-ep13-truoc.png;mina-style-ep13-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","d1-khung-dau.png","",REF,"",PR[0]],
        [2,"d2","video/d2.mp4","@cuoi:1","",REF,"",PR[1]]]
CUT = {1: ("0", "9.9")}
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
