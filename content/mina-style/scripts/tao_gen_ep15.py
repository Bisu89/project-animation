# EP15: reel goc/style-goc-15.mp4 (đồng lúa chín vàng chiều, đi về phía máy, một cảnh liền). Áo đen trễ vai dài tay viền bèo cổ trái tim + quần đen ôm ống loe, tóc đuôi ngựa cao, xăng-đan đen.
# d1 + d2 KHÔNG gửi mẫu. KHÔNG mũ/kính/túi/chữ. Nhạc nhac-goc-01. Ảnh mặt = mina-mat-chuan.png chung.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep15-rice-field")
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, keep her EXACTLY: her face identical to the close-up face reference photo in every frame "
 "(slim V-shaped jawline, narrow cheeks, dark brown almond eyes, same nose and lips, small stud earrings, never rounder), soft red lips, glossy BLACK hair in a high sleek ponytail with a black scrunchie, "
 "a thin gold necklace, NO hat, NO glasses, NO bag. Dramatic curvy hourglass figure, very large full round bust, very tiny waist, very wide rounded hips, soft feminine arms, not muscular. Outfit, unchanged in every frame: "
 "a black fitted long-sleeve off-the-shoulder knit top with a wide ruffled frill along the neckline, bare shoulders, a soft sweetheart dip (fully covering); black high-waisted fitted flared pants; fully opaque.\n")
SCENE = ("SCENE: Exactly as the start frame: a vast field of ripe golden rice up to her thighs, a flat horizon with distant trees and low houses, a clear pale blue sky. "
 "A light breeze ripples the rice. No other people.\n"
 "LIGHT: Warm golden late-afternoon sun from the side, soft glow on her skin and the rice; the light does not change.\n"
 "CAMERA: Handheld smartphone at eye level about two metres in front of her, walking backward as she walks forward, framing her from the top of her head to mid-thigh (medium shot), "
 "KEEPING THIS SAME DISTANCE AND FRAMING THE WHOLE TIME (never moves closer, never a face close-up, her head never cut off by the frame), ONE continuous take with no cuts, no transitions.\n")
D1 = ("SHOTS (ONE continuous take, no cuts, slow relaxed real-time walking pace):\n"
 "  1) Starting as in the start frame, she walks slowly toward the camera through the rice, one hand trailing lightly over the golden rice heads.\n"
 "  2) She looks down at the rice with a soft smile, her fingers brushing the grains.\n"
 "  3) She lifts her head and smiles gently at the camera, still walking.\n"
 "  4) She turns her head to the side to gaze across the field, her ponytail swinging, still walking slowly in the final frame.\n")
D2 = ("SHOTS (ONE continuous take, no cuts, same field, same framing, slow relaxed walking pace):\n"
 "  1) Continuing from the start frame, she keeps walking slowly toward the camera, turning her face back to the camera.\n"
 "  2) She reaches up and smooths the end of her ponytail over her shoulder.\n"
 "  3) She lowers her hands and clasps them lightly in front of her, hips swaying as she walks.\n"
 "  4) She slows down, tilts her head and smiles softly at the camera, still in the final frame.\n")
TAIL = ("PHYSICS: Natural walking through the rice, the rice stalks bend and sway around her legs, the fabric moves naturally, the ponytail swings softly. Hands keep five fingers.\n"
 "EXPRESSION: Calm, sweet and charming, soft closed-mouth smiles with lips together, never showing teeth, never a wide open laugh; the face never changes shape.\n"
 "FACE FIX: her face must match the close-up face reference exactly in every frame: slim V-shaped jaw, narrow cheeks, almond eyes, same nose and lips, never rounder or wider.\n"
 "RULES: From the first to the last frame she stays exactly the woman of the start frame and reference photos; the outfit never changes, the top stays off the shoulders.\n"
 "STYLE: Real smartphone fashion footage, slight sensor grain, natural colours, nothing glossy or CGI.\n"
 "AUDIO: Soft breeze rustling the rice, no music, no voice.\n"
 "NEGATIVE: no text, NO HAT, NO GLASSES, NO BAG, no hair down, no brown hair, no cuts, no transitions, no zoom-in, no face close-up, no second person, no morphing outfit, no see-through fabric, "
 "no muscular body.")
PR = [CHAR + SCENE + D1 + TAIL, CHAR + SCENE + D2 + TAIL]
REF = "mina-mat-chuan.png;mina-style-ep15-truoc.png;mina-style-ep15-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","d1-khung-dau.png","",REF,"",PR[0]],
        [2,"d2","video/d2.mp4","@cuoi:1","",REF,"",PR[1]]]
CUT = {1: ("0", "8.3")}  # d1 quay lưng từ ~9 s
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
