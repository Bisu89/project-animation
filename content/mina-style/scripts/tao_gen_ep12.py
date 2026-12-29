# EP12: reel goc/style-goc-12.mp4 (bè gỗ ven sông, nệm trắng, máy đứng yên). Váy maxi quây vải nhăn kem cổ trái tim xẻ đùi, chân trần.
# d1 + d2 KHÔNG gửi mẫu. KHÔNG mũ/kính/chữ. Nhạc nhac-goc-02. Ảnh mặt = mina-mat-chuan.png chung.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep12-river-bed")
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, keep her EXACTLY: her face identical to the close-up face reference photo in every frame "
 "(slim V-shaped jawline, narrow cheeks, dark brown almond eyes, same nose and lips, small stud earrings, never rounder), soft red lips, long glossy softly waved BLACK hair past her chest, slim gold necklace, "
 "NO hat, NO glasses. Dramatic curvy hourglass figure, very large full round bust, very tiny waist, very wide rounded hips, soft feminine arms, not muscular. Outfit, unchanged in every frame: "
 "a long cream strapless bodycon maxi dress in thick textured crinkle knit, sweetheart neckline (fully covering), mermaid silhouette with a high side slit and a softly ruffled hem; fully opaque; barefoot.\n")
SCENE = ("SCENE: Exactly as the start frame: a big white fluffy duvet with two large white pillows on a floating wooden deck on a wide calm river, a woven rope edge, two tall black lanterns with candles "
 "and a small wooden tray of red roses at the side, the grey-green river behind, green leaves hanging over the top of the frame, a forested hill in the distance. A gentle breeze. No other people.\n"
 "LIGHT: Soft cloudy late-afternoon daylight, calm and dreamy; the light does not change.\n"
 "CAMERA: Smartphone on a tripod, STATIC, slightly above her at about two metres, framing her from the top of her head to her knees (medium shot), the SAME framing the whole time, never moving closer, never a face close-up, "
 "no zoom, ONE continuous take with no cuts, no transitions.\n")
D1 = ("SHOTS (ONE continuous take, no cuts, slow graceful real-time pace):\n"
 "  1) Starting as in the start frame, reclining against the pillows, she slowly runs her hand through her hair and smiles softly at the camera.\n"
 "  2) She shifts her weight onto one hip, bending her knees together to the side so her bare leg shows through the slit, making an S-curve.\n"
 "  3) She leans back on one straight arm and turns her face to look out over the river, the breeze lifting her hair.\n"
 "  4) She turns her head back to the camera with a gentle closed-mouth smile, still moving slightly in the final frame.\n")
D2 = ("SHOTS (ONE continuous take, no cuts, same bed, same static framing, slow graceful pace):\n"
 "  1) Continuing from the start frame, she sits up slowly sideways on the duvet in a soft S-curve, legs folded to one side.\n"
 "  2) She lifts both hands into her hair and lets it fall over one shoulder.\n"
 "  3) She rests one hand lightly on her thigh by the slit and glances out at the river with a dreamy look.\n"
 "  4) She turns back to the camera and smiles softly, relaxed, still in the final frame.\n")
TAIL = ("PHYSICS: Slow natural movement, the body stays on the bed, the duvet dents and wrinkles realistically under her, the dress fabric moves naturally. Hands keep five fingers, feet five toes.\n"
 "EXPRESSION: Dreamy and charming, soft closed-mouth smiles with lips together, never showing teeth, never a wide open laugh; the face never changes shape.\n"
 "FACE FIX: her face must match the close-up face reference exactly in every frame: slim V-shaped jaw, narrow cheeks, almond eyes, same nose and lips, never rounder or wider.\n"
 "RULES: From the first to the last frame she stays exactly the woman of the start frame and reference photos; the outfit never changes.\n"
 "STYLE: Real smartphone fashion footage, slight sensor grain, natural colours, nothing glossy or CGI.\n"
 "AUDIO: Soft river water and breeze, no music, no voice.\n"
 "NEGATIVE: no text, NO HAT, NO GLASSES, no brown hair, no cuts, no transitions, no zoom, no camera movement, no second person, no morphing outfit, no see-through fabric, no shoes, "
 "no standing up, no lying flat, no muscular body.")
PR = [CHAR + SCENE + D1 + TAIL, CHAR + SCENE + D2 + TAIL]
REF = "mina-mat-chuan.png;mina-style-ep12-truoc.png;mina-style-ep12-sau.png"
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
