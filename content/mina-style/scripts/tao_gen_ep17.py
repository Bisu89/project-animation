# MẪU CHO TẬP SAU: vòng 1 tự nhiên đúng cỡ ảnh tham chiếu (chủ dự án 2026-12-25).
# EP17: reel goc/style-goc-17.mp4 (cầu thang xoắn sảnh khách sạn). Đầm ren gân nude ôm ngắn giữa đùi, tay bồng trễ vai + dây mảnh, cao gót nude. Vòng 1 TỰ NHIÊN.
# d1 + d2 KHÔNG gửi mẫu. KHÔNG mũ/kính/túi/chữ, KHÔNG góc thấp. Nhạc nhac-goc-01. Ảnh mặt = mina-mat-chuan.png chung.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep17-grand-stairs")
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, keep her EXACTLY: her face identical to the close-up face reference photo in every frame "
 "(slim V-shaped jawline, narrow cheeks, dark brown almond eyes, same nose and lips, small stud earrings, never rounder), soft red lips, very long glossy straight BLACK hair worn down to her waist, "
 "NO hat, NO glasses, NO bag. Curvy hourglass figure, full but natural proportionate bust exactly as in the reference photos (never bigger, never exaggerated), very tiny waist, wide rounded hips, soft feminine arms. Outfit, unchanged in every frame: "
 "a nude-beige bodycon mini dress in thick textured ruched lace-knit with a raised floral pattern, ending at mid-thigh, small puffed off-the-shoulder sleeves and thin straps over her shoulders (fully covering); "
 "nude pointed stiletto heels; fully opaque with a nude lining.\n")
SCENE = ("SCENE: Exactly as the start frame: an elegant hotel lobby with a grand curved staircase, polished dark brown marble steps, an ornate black wrought-iron scroll railing with a smooth curved polished wooden handrail, "
 "a cream curved wall above with a framed floral painting and trailing green plants. No other people.\n"
 "LIGHT: Warm soft indoor light, glamorous; the light does not change.\n"
 "CAMERA: Handheld smartphone at HER EYE LEVEL (never a low angle, never looking up from below) about two metres away on the stairs, framing her from the top of her head to her knees (medium shot), "
 "KEEPING THIS SAME DISTANCE AND FRAMING THE WHOLE TIME, gently following her up the stairs (never moves closer, never a close-up of the face or body, her head never cut off by the frame), ONE continuous take with no cuts, no transitions.\n")
D1 = ("SHOTS (ONE continuous take, no cuts, graceful real-time pace):\n"
 "  1) Starting as in the start frame, her hand on the curved wooden handrail, she slowly walks up two steps in her heels, hips swaying.\n"
 "  2) She stops on the step and turns her head back over her shoulder, smiling softly at the camera.\n"
 "  3) She turns her body sideways and leans lightly against the handrail with one hand.\n"
 "  4) She runs her other hand through her long hair and smiles at the camera, still moving slightly in the final frame.\n")
D2 = ("SHOTS (ONE continuous take, no cuts, same staircase, same eye-level framing, graceful pace):\n"
 "  1) Continuing from the start frame, she turns on the step to face the camera, one hand resting on the handrail.\n"
 "  2) She sweeps her long hair back over her shoulder.\n"
 "  3) She shifts her weight with a gentle sway of her hips, one foot on the step above.\n"
 "  4) She tilts her head and smiles softly at the camera, relaxed, still in the final frame.\n")
TAIL = ("PHYSICS: Natural movement, feet land firmly on the marble steps in the heels, the lace-knit fabric moves naturally, the hem stays at mid-thigh, hair moves softly. Hands keep five fingers.\n"
 "EXPRESSION: Elegant and charming, soft closed-mouth smiles with lips together, never showing teeth, never a wide open laugh; the face never changes shape.\n"
 "FACE FIX: her face must match the close-up face reference exactly in every frame: slim V-shaped jaw, narrow cheeks, almond eyes, same nose and lips, never rounder or wider.\n"
 "RULES: From the first to the last frame she stays exactly the woman of the start frame and reference photos; the outfit never changes, the off-shoulder sleeves stay in place.\n"
 "STYLE: Real smartphone fashion footage, slight sensor grain, natural colours, nothing glossy or CGI.\n"
 "AUDIO: Soft lobby ambience, footsteps on marble, no music, no voice.\n"
 "NEGATIVE: no text, NO HAT, NO GLASSES, NO SUNGLASSES, NO BAG, no low angle, no upskirt view, no walking out of frame, no brown hair, no cuts, no transitions, no zoom-in, no face close-up, no second person, no morphing outfit, no see-through fabric, "
 "no muscular body.")
PR = [CHAR + SCENE + D1 + TAIL, CHAR + SCENE + D2 + TAIL]
REF = "mina-mat-chuan.png;mina-style-ep17-truoc.png;mina-style-ep17-sau.png"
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
