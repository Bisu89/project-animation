# MẪU CHO TẬP SAU: vòng 1 tự nhiên đúng cỡ ảnh tham chiếu (chủ dự án 2026-12-25).
# EP16: reel goc/style-goc-16.mp4 (phòng khách căn hộ, máy đứng yên). Set ngà: áo corset hai dây cổ trái tim peplum + chân váy đuôi cá dài xẻ cao, cao gót trắng.
# d1 + d2 KHÔNG gửi mẫu. KHÔNG mũ/kính/túi/chữ. Nhạc nhac-goc-02. Ảnh mặt = mina-mat-chuan.png chung.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep16-ivory-corset")
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, keep her EXACTLY: her face identical to the close-up face reference photo in every frame "
 "(slim V-shaped jawline, narrow cheeks, dark brown almond eyes, same nose and lips, small pearl drop earrings, never rounder), soft red lips, long glossy BLACK hair in big soft waves, half-up, "
 "a thin gold necklace and a slim gold bangle, NO hat, NO glasses, NO sunglasses, NO bag. Curvy hourglass figure, full but natural proportionate bust exactly as in the reference photos (never bigger, never exaggerated), very tiny waist, very wide rounded hips, soft feminine arms, not muscular. Outfit, unchanged in every frame: "
 "an ivory structured corset top with thin spaghetti straps, deep sweetheart neckline (fully covering), boning seams and a short peplum hem; a matching ivory long high-waisted mermaid maxi skirt with a high front slit to mid-thigh; "
 "white pointed stiletto heels; fully opaque.\n")
SCENE = ("SCENE: Exactly as the start frame: a bright modern apartment living room, light wood floor, a beige sofa edge at the side, a wooden door and a light wood kitchen with white cabinets behind her, "
 "a white air conditioner on the wall, a black ring pendant lamp. No other people.\n"
 "LIGHT: Soft bright window daylight, clean and airy; the light does not change.\n"
 "CAMERA: Smartphone on a tripod, STATIC, at chest height about two metres away, framing her from the top of her head to her knees (medium shot), "
 "KEEPING THIS SAME DISTANCE AND FRAMING THE WHOLE TIME (never moves closer, never a face close-up, her head never cut off by the frame), no zoom, ONE continuous take with no cuts, no transitions.\n")
D1 = ("SHOTS (ONE continuous take, no cuts, graceful real-time pace):\n"
 "  1) Starting as in the start frame, hand on her hip, she shifts her weight into an S-curve and smiles at the camera.\n"
 "  2) She lifts one hand and runs it slowly through her wavy hair, tilting her head.\n"
 "  3) She turns slowly three-quarters away from the camera, showing the corset back and the mermaid curve of the skirt, and looks back over her shoulder at the camera.\n"
 "  4) She turns back to face the camera, places a hand on her hip and gives a soft closed-mouth smile, face to the camera, still moving slightly in the final frame.\n")
D2 = ("SHOTS (ONE continuous take, no cuts, same room, same static framing, graceful pace):\n"
 "  1) Continuing from the start frame, she takes one small slow step toward the camera, her leg showing through the slit, staying at the same distance in frame.\n"
 "  2) She rests both hands on her tiny waist and sways her hips gently.\n"
 "  3) She turns half sideways to show her hourglass silhouette, glancing at the camera.\n"
 "  4) She turns back to the camera, touches her hair and smiles softly, still in the final frame.\n")
TAIL = ("PHYSICS: Natural movement, feet stay on the floor in the heels, the structured crepe moves naturally, the skirt slit opens and closes naturally, hair moves softly. Hands keep five fingers.\n"
 "EXPRESSION: Elegant and charming, soft closed-mouth smiles with lips together, never showing teeth, never a wide open laugh; the face never changes shape.\n"
 "FACE FIX: her face must match the close-up face reference exactly in every frame: slim V-shaped jaw, narrow cheeks, almond eyes, same nose and lips, never rounder or wider.\n"
 "RULES: From the first to the last frame she stays exactly the woman of the start frame and reference photos; the outfit never changes, the straps stay on her shoulders.\n"
 "STYLE: Real smartphone fashion footage, slight sensor grain, natural colours, nothing glossy or CGI.\n"
 "AUDIO: Quiet room tone, no music, no voice.\n"
 "NEGATIVE: no text, NO HAT, NO GLASSES, NO SUNGLASSES, NO BAG, no camera movement, no walking out of frame, no brown hair, no cuts, no transitions, no zoom-in, no face close-up, no second person, no morphing outfit, no see-through fabric, "
 "no muscular body.")
PR = [CHAR + SCENE + D1 + TAIL, CHAR + SCENE + D2 + TAIL]
REF = "mina-mat-chuan.png;mina-style-ep16-truoc.png;mina-style-ep16-sau.png"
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
