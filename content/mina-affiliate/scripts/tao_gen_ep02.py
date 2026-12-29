# Mina Affiliate EP02 — gen-video.csv. Set tweed đỏ dự tiệc, phòng thay đồ.
# d1 = MẶC VÀO (từ đồ trong nude kín, không có cảnh cởi) + chỉnh váy + soi gương; d2 = set hoàn chỉnh tạo dáng, KHUNG GPT RIÊNG.
# KHÔNG gửi video mẫu cho cả 2 clip: đoạn reel tương ứng chỉ 4–5 s (không đủ cho clip 10 s), reel quay nửa người/cận mặt
# (luật style.md: cận mặt -> Muse vẽ lại mặt to, trôi khỏi ảnh mặt chuẩn) và reel có chữ + logo thương hiệu.
# Bài học EP01: CAMERA phải ĐỨNG YÊN, PHYSICS cấm bước tại chỗ.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep02-red-tweed")

FACE = ("CHARACTER: The young East Asian woman from the start frame and reference photos, keep her EXACTLY: her face identical to the close-up face reference photo "
 "whenever it is visible (slim V-shaped jawline, narrow cheeks, dark brown almond eyes, same nose and lips, never rounder), soft red lips, light makeup, "
 "glossy BLACK hair in a soft low updo with a few loose strands, small pearl drop earrings, NO hat, NO glasses, NO necklace. "
 "A dramatic, glamorous hourglass figure exactly as in the reference photos: a very large, full, round bust, a very tiny waist, very wide hips, "
 "very full round lifted glutes, shapely legs. ")

DRESS = ("The dress is a SHORT fitted CRIMSON RED TWEED dress with fine sparkling thread, a straight square neckline, WIDE shoulder straps about four fingers wide, "
 "a small flat tweed bow centred at the neckline, moulded tight over her bust, tiny waist and wide hips, ending just above the knee, the back cut low and open "
 "between the straps; thick, structured, fully opaque tweed, never see-through, fully lined. ")

ROOM = ("SCENE: Exactly as the start frame: a walk-in dressing room at home in the evening, tall dark-framed glass cabinets along the wall filled with handbags, shoes "
 "and perfume bottles, a full-length mirror, pale floor. No other people, nobody else enters the frame. NO brand names, NO logos, NO text anywhere in the scene.\n"
 "LIGHT: Warm soft indoor lighting, glamorous and cosy; the light does not change.\n"
 "CAMERA: The phone is HELD COMPLETELY STILL in one place at her eye level about three metres away, resting steady like on a tripod, framing her WHOLE BODY from the "
 "top of her head to her feet. THE CAMERA NEVER MOVES, never walks, never follows her, never pans, never zooms, never cuts to a close-up. "
 "ONE continuous take with no cuts, no transitions.\n")

D1 = ("OUTFIT IN THIS SHOT: she starts exactly as in the start frame, still in her modest base layer — a fitted nude-beige ribbed tank top with a round neck covering her "
 "chest completely and matching nude-beige fitted shorts to mid-thigh, barefoot — with the red tweed dress already pulled up to her waist in both hands. "
 "During the shot she finishes PUTTING THE DRESS ON; she never takes anything off, nothing is ever removed. " + DRESS
 + "By the middle of the shot the dress is fully on over the base layer and stays unchanged to the end.\n"
 "SHOTS (ONE continuous take, no cuts, calm natural real-time pace):\n"
 "  1) Holding the dress at her waist she draws it up over her body, slips one arm then the other under the wide straps and lifts the straps onto her shoulders.\n"
 "  2) With both hands she settles the square neckline straight across her bust, then smooths the tweed down over her waist and hips with flat palms.\n"
 "  3) She turns her back to the camera to check herself in the tall mirror in front of her, reaching one hand behind her shoulder to straighten the strap and the "
 "back seam; her head stays turned toward the mirror, she does NOT twist her head back toward the camera.\n"
 "  4) She turns her whole body back to face the camera, lifts one hand and touches her pearl earring, a soft closed-mouth smile, still moving in the final frame.\n")

D2 = ("OUTFIT IN THIS SHOT, unchanged in every frame: the complete party set exactly as the start frame and reference photos — " + DRESS
 + "worn with a matching CROPPED CRIMSON TWEED JACKET open at the front, round collarless neckline trimmed with small pearl beads, long pearl-trimmed sleeves; "
 "LONG BLACK SATIN OPERA GLOVES above her elbows; a small white boxy clutch in one hand; silver strappy stiletto sandals. "
 "Nothing is ever put on or taken off in this shot.\n"
 "SHOTS (ONE continuous take, no cuts, calm natural real-time pace):\n"
 "  1) Standing as in the start frame she shifts her weight onto the other leg, the free knee turning slightly in, and lifts the white clutch a little in her gloved hand.\n"
 "  2) Still in the same spot she turns her whole body three-quarters to one side so the fitted tweed follows her waist and hips, her free gloved hand smoothing the "
 "open front of the jacket.\n"
 "  3) She keeps turning until her back is three-quarters to the camera, showing the line of the dress over her hips, her head turning together with her body, "
 "never twisting back over her shoulder toward the camera.\n"
 "  4) She turns back to face the camera, rests her free hand on her hip and settles her weight, a soft closed-mouth smile, still moving in the final frame.\n")

TAIL = ("PHYSICS: Real-time natural movement. She stays on the same spot on the floor: she pivots and steps in place, her feet land firmly and never slide, "
 "she NEVER walks on the spot as if on a treadmill, never glides, never drifts backwards. The tweed is thick and structured: it holds its shape, creases softly and "
 "never flows like silk; the hem stays just above the knee; the straps stay on her shoulders. Hands anatomically correct with five fingers, exactly two arms and two legs; "
 "the gloves keep five fingers each.\n"
 "HEAD AND TURNS: Her head always turns together with her body; when she turns away from the camera the camera sees her back and her updo; "
 "she never twists her head back over her shoulder to look at the camera.\n"
 "EXPRESSION: Elegant, pleased with the outfit, soft closed-mouth smile with lips together, never showing teeth, never a wide open laugh; the face never changes shape.\n"
 "FACE FIX: whenever her face is visible it must match the close-up face reference exactly: slim V-shaped jaw, narrow cheeks, almond eyes, same nose and lips, never rounder.\n"
 "RULES: From the first to the last frame she stays exactly the woman of the start frame and reference photos. She is always doing something with her hands or turning; "
 "she never just stands still waiting, never sways on the spot doing nothing.\n"
 "STYLE: Real smartphone fashion footage, slight sensor grain, natural colours, nothing glossy or CGI.\n"
 "AUDIO: Quiet indoor room tone, soft rustle of fabric, heels on the floor, no music, no voice.\n"
 "NEGATIVE: no text, no logos, no brand names, no undressing, nothing taken off, no bare underwear shot, no walking on the spot, no treadmill walking, no sliding or "
 "gliding, no camera movement, no camera following her, no zoom, no face close-up, no cuts, no transitions, no second person, no reflection of a camera operator, "
 "no morphing outfit, no see-through fabric, no body proportion change, no facial drift or identity change, no rounder face, no change of hairstyle.\n")

PR = [FACE + D1 + ROOM + TAIL, FACE + D2 + ROOM + TAIL]
REF = "mina-mat-chuan.png;mina-affiliate-ep02-truoc.png;mina-affiliate-ep02-sau.png"
REF2 = "mina-mat-chuan.png;mina-affiliate-ep02-set.png;mina-affiliate-ep02-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1, "d1", "video/d1.mp4", "d1-khung-dau.png", "", REF,  "", PR[0]],
        [2, "d2", "video/d2.mp4", "d2-khung-dau.png", "", REF2, "", PR[1]]]
CUT = {}
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
print("da ghi ep02-red-tweed/gen-video.csv")
