# EP10: reel goc/style-goc-10.mp4 (23,6 s, đồi cỏ núi mây, áo corset kem + maxi caro tầng bèo xẻ đùi, bỏ mũ). d1 + d2 KHÔNG gửi mẫu
# (nét vẽ có vành mũ). KHÔNG mũ, KHÔNG kính, KHÔNG chữ. Nhạc nhac-goc-02. Ảnh mặt = mina-mat-chuan.png chung.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep10-mountain-gingham")
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, keep her EXACTLY: her face identical to the close-up face reference photo in every frame "
 "(slim V-shaped jawline, dark brown almond eyes, same nose and lips, never rounder), soft red lips, long glossy BLACK hair worn down in big soft loose waves, thin gold hoop earrings and pendant necklace, "
 "NO hat, NO glasses. Dramatic curvy hourglass figure, very large full round bust, very tiny waist, very wide rounded hips, soft feminine arms, not muscular. Outfit, unchanged in every frame: "
 "a fitted butter-cream corset blouse with a deep V neckline edged in cream lace (fully covering), short puff sleeves with tie strings, tiny front buttons and a short ruffled peplum; "
 "a long navy-and-white gingham maxi skirt with four flouncy ruffled tiers and a high front slit that shows one leg as she moves; cream western cowboy boots. Her hands are always empty.\n")
SCENE = ("SCENE: Exactly as the start frame: the top of a grassy hill in the mountains of northern Vietnam, golden dry grass, huge layered green mountains behind her with big white clouds rolling over the peaks, "
 "deep blue sky. A steady mountain breeze lifts her hair and the skirt tiers. No other people.\n"
 "LIGHT: Warm low golden late-afternoon sun from the side; the light does not change.\n"
 "CAMERA: Handheld smartphone at HER EYE LEVEL about three metres away, framing her whole body from head to boots and KEEPING THIS SAME DISTANCE AND FRAMING THE WHOLE TIME "
 "(it never moves closer, never a face close-up), gentle natural handheld sway, no zoom, ONE continuous take with no cuts, no transitions, no zoom effects.\n")
D1 = ("SHOTS (ONE continuous take, no cuts, calm natural real-time pace):\n"
 "  1) Starting as in the start frame, she lifts the side of the ruffled skirt and sways it playfully, looking back over her shoulder with a soft smile.\n"
 "  2) She turns slowly in place, the skirt tiers swirling out and one booted leg showing through the slit.\n"
 "  3) She tilts her face up towards the sky with eyes closed and a happy smile, the breeze blowing her long waves back.\n"
 "  4) She takes a few relaxed steps across the grass, glancing at the camera, still moving in the final frame.\n")
D2 = ("SHOTS (ONE continuous take, no cuts, same hilltop, same framing, calm natural pace):\n"
 "  1) Continuing from the start frame, she spins once, holding the skirt so the gingham tiers fan out wide.\n"
 "  2) She stops three-quarters to the camera and raises one hand to her hair, her other hand on her hip, showing her S-curve silhouette.\n"
 "  3) She steps forward through the slit with one boot, glancing over the mountains, smiling.\n"
 "  4) She turns to face the camera and smiles softly, hair and skirt still moving in the breeze in the final frame.\n")
TAIL = ("PHYSICS: Natural walking and turning, feet never slide, the ruffled tiers swing with real weight, the breeze lifts her hair. Hands keep five fingers.\n"
 "EXPRESSION: Charming and calm, soft closed-mouth smiles with lips together, never showing teeth, never a wide open laugh; the face never changes shape.\n"
 "FACE FIX: her face must match the close-up face reference exactly in every frame: slim V-shaped jaw, narrow cheeks, almond eyes, same nose and lips, never rounder or wider, soft closed-mouth smile only, lips together, never showing teeth, never a big grin.\n"
 "RULES: From the first to the last frame she stays exactly the woman of the start frame and reference photos; the outfit never changes.\n"
 "STYLE: Real smartphone fashion footage, slight sensor grain, natural colours, nothing glossy or CGI.\n"
 "AUDIO: Mountain wind, distant birds, no music, no voice.\n"
 "NEGATIVE: no text, NO HAT EVER, NO GLASSES OR SUNGLASSES, no brown hair, no cuts, no transitions, no zoom or blur effects, no second person, no morphing outfit, no see-through fabric, "
 "no running, no jumping, no muscular body.")
PR = [CHAR + SCENE + D1 + TAIL, CHAR + SCENE + D2 + TAIL]
REF = "mina-mat-chuan.png;mina-style-ep10-truoc.png;mina-style-ep10-sau.png"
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
