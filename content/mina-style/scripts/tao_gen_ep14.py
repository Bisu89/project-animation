# EP14: reel goc/style-goc-14.mp4 (tối ven sông, máy cầm tay gần). Áo dài tay đen ôm cổ nơ nhung khoét giọt nước, gấu nhọn corset hở eo + quần đen cạp gập ống loe, đồng hồ bạc, bốt đen.
# d1 + d2 KHÔNG gửi mẫu. KHÔNG mũ/KÍNH/chữ. Nhạc nhac-goc-02. Ảnh mặt = mina-mat-chuan.png chung.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep14-night-pier")
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, keep her EXACTLY: her face identical to the close-up face reference photo in every frame "
 "(slim V-shaped jawline, narrow cheeks, dark brown almond eyes, same nose and lips, small stud earrings, never rounder), soft red lips, long glossy softly waved BLACK hair past her chest, "
 "NO hat, NO GLASSES. Dramatic curvy hourglass figure, very large full round bust, very tiny waist, very wide rounded hips, soft feminine arms, not muscular. Outfit, unchanged in every frame: "
 "a black fitted long-sleeve ribbed knit top with a small mock neck tied in a black velvet bow at the throat, a deep narrow teardrop keyhole below the bow (fully covering), "
 "a pointed V corset-style hem with small cut-outs showing her bare waist at both sides; black high-waisted fold-over waistband flared pants; a slim silver smartwatch on her left wrist; fully opaque.\n")
SCENE = ("SCENE: Exactly as the start frame: a riverside promenade at NIGHT, grey brick paving, a white metal railing with small warm lamp posts behind her, "
 "the dark river, distant city lights and a long bridge on the horizon, dark blue night sky. A light breeze. No other people.\n"
 "LIGHT: Night; she is lit by a soft warm phone light from the front, her face and outfit clearly visible, the background dark with warm lamp dots; the light does not change.\n"
 "CAMERA: Handheld smartphone at eye level about two metres away, framing her from the top of her head to mid-thigh (medium shot), KEEPING THIS SAME DISTANCE AND FRAMING THE WHOLE TIME "
 "(never moves closer, never a face close-up, her head never cut off by the frame), slight natural hand sway, ONE continuous take with no cuts, no transitions.\n")
D1 = ("SHOTS (ONE continuous take, no cuts, playful real-time pace):\n"
 "  1) Starting as in the start frame, arms loosely crossed under her bust, she tilts her head and smiles at the camera.\n"
 "  2) She uncrosses her arms and gives a small playful wave with one hand toward the camera, swaying her hips.\n"
 "  3) She crosses both arms over her chest, hands on her shoulders, tilting her head to the side with a shy smile.\n"
 "  4) She drops her arms and smiles softly at the camera, still moving slightly in the final frame.\n")
D2 = ("SHOTS (ONE continuous take, no cuts, same place, same framing, playful pace):\n"
 "  1) Continuing from the start frame, she rests her chin on her loosely closed fist and looks at the camera with a cute thoughtful smile.\n"
 "  2) She lowers her hand and runs it through her hair, sweeping it over one shoulder.\n"
 "  3) She turns half away from the camera, hips swaying, and looks back over her shoulder at the camera.\n"
 "  4) She turns back to face the camera and smiles softly, relaxed, still in the final frame.\n")
TAIL = ("PHYSICS: Natural movement, feet stay on the ground, the knit fabric moves naturally, hair moves softly. Hands keep five fingers.\n"
 "EXPRESSION: Playful and charming, soft closed-mouth smiles with lips together, never showing teeth, never a wide open laugh; the face never changes shape.\n"
 "FACE FIX: her face must match the close-up face reference exactly in every frame: slim V-shaped jaw, narrow cheeks, almond eyes, same nose and lips, never rounder or wider.\n"
 "RULES: From the first to the last frame she stays exactly the woman of the start frame and reference photos; the outfit never changes, the bow stays tied at the throat.\n"
 "STYLE: Real smartphone fashion footage, slight sensor grain, natural colours, nothing glossy or CGI.\n"
 "AUDIO: Soft night breeze and distant city ambience, no music, no voice.\n"
 "NEGATIVE: no text, NO HAT, NO GLASSES, NO EYEWEAR, no bag, no brown hair, no cuts, no transitions, no zoom-in, no face close-up, no second person, no morphing outfit, no see-through fabric, "
 "no muscular body.")
PR = [CHAR + SCENE + D1 + TAIL, CHAR + SCENE + D2 + TAIL]
REF = "mina-mat-chuan.png;mina-style-ep14-truoc.png;mina-style-ep14-sau.png"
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
