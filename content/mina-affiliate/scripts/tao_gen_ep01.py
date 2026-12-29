# Mina Affiliate EP01 — gen-video.csv. Reel goc/affiliate-goc-01.mp4 (đường nhựa đời thường, nắng chiều).
# Váy maxi satin trắng ngà CÚP NGỰC lưng trần, BỎ cape lụa + dải lụa của reel → NEGATIVE cấm cape rất mạnh
# (bản nét vẽ mẫu vẫn còn đường cape). d1 có mẫu nét vẽ thô 1,6–11,5 s; d2 @cuoi:1 KHÔNG mẫu, tả bằng lời.
# Vòng 1 + vòng 3 "đủ wow" (chủ dự án 2026-12-28) → KHÔNG dùng câu "natural" của Style.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep01-ivory-satin")

CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, keep her EXACTLY: her face identical to the close-up face reference photo "
 "whenever it is visible (slim V-shaped jawline, narrow cheeks, dark brown almond eyes, same nose and lips, small stud earrings, never rounder, "
 "never becoming the woman of the reference video), soft red lips, glossy BLACK hair in a smooth low chignon bun at the nape, NO hat, NO glasses, NO bag, NO necklace. "
 "A dramatic, glamorous hourglass figure exactly as in the reference photos: a very large, full, round bust, a very tiny waist, very wide hips, very full round lifted glutes, shapely legs. "
 "Outfit, unchanged in every frame: a floor-length IVORY SATIN column gown, STRAPLESS with a straight neckline across the top of her bust, her shoulders, collarbones and arms completely BARE, "
 "the back cut low and open, fitted tight over bust, waist and hips then falling to the floor; heavy, thick, matte, fully opaque satin, never see-through; nude pointed stiletto heels.\n")

SCENE = ("SCENE: Exactly as the start frame: a wide everyday Vietnamese city road in late afternoon, dark grey asphalt with faded white dashed lane markings, a row of parked cars along the right edge, "
 "a few scooters far away in the background, low pastel houses and a wall with a gate on the far side. No other people near her, nobody else enters the frame.\n"
 "LIGHT: Warm low late-afternoon sun from the side, long soft shadow on the asphalt; the light does not change.\n"
 "CAMERA: The phone is HELD COMPLETELY STILL in one place at her eye level, resting steady like on a tripod, framing a stretch of the road. THE CAMERA NEVER MOVES, never walks backwards, never follows her, never pans, never zooms. She really travels through the frame: she starts far away and gets visibly BIGGER as she walks closer, and gets visibly SMALLER as she walks away. ONE continuous take with no cuts, no transitions.\n")

D1 = ("SHOTS (ONE continuous take, no cuts, real walking speed — follow the attached reference video for timing and exact movement):\n"
 "  1) She is already mid-stride when the clip starts, walking straight toward the still camera from far down the road, arms swinging naturally, "
 "the satin skirt opening and swinging around her legs with every step, her heels audibly meeting the asphalt.\n"
 "  2) She keeps covering ground toward the camera and grows clearly larger in the frame; while still walking she lifts one hand and tucks a loose strand "
 "of hair behind her ear, then lets the hand drop back to her side.\n"
 "  3) A few steps later, now close to the camera and large in the frame, she slows over two steps and comes to a stop, weight settling on one hip.\n"
 "  4) She turns her whole body a full 180 degrees away from the camera, her head turning together with her body, and walks off down the road, "
 "getting smaller, still walking in the final frame.\n")

D2 = ("SHOTS (ONE continuous take, no cuts, same road, same still camera, real walking speed):\n"
 "  1) Continuing from the start frame she keeps walking away down the road, seen from behind, getting clearly SMALLER in the frame, "
 "the satin skirt swinging over her hips, one hand brushing the side of the skirt.\n"
 "  2) Far down the road she slows, stops, and turns her whole body a full 180 degrees back toward the camera, her head turning together with her body, "
 "the hem of the skirt sweeping around her feet as she turns.\n"
 "  3) She walks back toward the still camera and grows clearly LARGER in the frame, arms swinging naturally, hips swaying, a soft closed-mouth smile.\n"
 "  4) Close to the camera she slows to a stop, rests one hand lightly on her hip and shifts her weight onto the other leg, still moving slightly in the final frame.\n")

TAIL = ("PHYSICS: She REALLY COVERS GROUND — she moves several metres through the scene during the clip and her size in the frame changes accordingly; she NEVER walks on the spot, never marches in place like on a treadmill, never glides or slides without stepping, never drifts backwards. Clear heel-to-toe steps at a natural unhurried pace, each foot lands firmly on the asphalt and stays planted while her weight passes over it; her arms swing loosely and naturally with the opposite leg; her hips and shoulders counter-rotate the way a real woman walks in heels; the heavy satin skirt swings open and settles with each stride, the hem brushing the asphalt; the strapless bodice stays exactly in place and never slips. Hands keep five fingers. Exactly two arms and two legs.\n"
 "HEAD AND TURNS: Her head always turns together with her body; when she turns away or walks away, the camera sees her back and her chignon bun exactly like the reference video; "
 "she never twists her head back over her shoulder to look at the camera.\n"
 "EXPRESSION: Elegant and confident, soft closed-mouth smile with lips together, never showing teeth, never a wide open laugh; the face never changes shape.\n"
 "FACE FIX: whenever her face is visible it must match the close-up face reference exactly: slim V-shaped jaw, narrow cheeks, almond eyes, same nose and lips, never rounder or wider.\n"
 "RULES: From the first to the last frame she stays exactly the woman of the start frame and reference photos; she keeps walking the whole time, never stands waiting, never sways on the spot. "
 "The outfit never changes. HER SHOULDERS STAY COMPLETELY BARE THE WHOLE TIME.\n"
 "STYLE: Real smartphone fashion footage, slight sensor grain, natural colours, nothing glossy or CGI.\n"
 "AUDIO: Quiet street ambience, heels on asphalt, a distant scooter, no music, no voice.\n"
 "NEGATIVE: no walking on the spot, no treadmill walking, no moonwalking, no sliding or gliding without steps, no drifting or floating backwards, no camera movement, no camera following her, no zoom, no stiff robotic motionless arms, NO CAPE, NO CAPELET, NO SHAWL, NO SCARF, NO SILK PANEL OR WRAP OVER HER SHOULDERS OR NECK, NO SLEEVES, NO STRAPS, no shoulder covering of any kind — her shoulders and arms stay bare; "
 "no text, no hat, no glasses, no bag, no low angle, no cuts, no transitions, no zoom-in, no face close-up, no second person, no morphing outfit, no see-through fabric, no body proportion change, "
 "no facial drift or identity change, no rounder face, no change of hairstyle.\n")

RULES_MAU = ("REFERENCE VIDEO RULES: The attached reference video is only a black-and-white line drawing of a DIFFERENT woman in a DIFFERENT dress — her dress has a cape over the shoulders and long "
 "hanging silk panels. COPY ONLY her walking movement, her turn and the timing. NEVER copy her face, her hair, her clothes, the cape, the silk panels, the road, the cars, any camera move, cut or "
 "transition effect. The woman in the video you generate wears the STRAPLESS ivory satin gown of the start frame with completely bare shoulders.\n")

PR = [CHAR + SCENE + D1 + TAIL + RULES_MAU, CHAR + SCENE + D2 + TAIL]
REF = "mina-mat-chuan.png;mina-affiliate-ep01-truoc.png;mina-affiliate-ep01-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1, "d1", "video/d1.mp4", "d1-khung-dau.png", "", REF, "mau-d1-1.6-11.5-tho.mp4", PR[0]],
        [2, "d2", "video/d2.mp4", "@cuoi:1", "", REF, "", PR[1]]]
CUT = {1: ("0", "9.9"), 2: ("0.04", "10.0")}   # noi bang xfade 0,3 s
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
print("da ghi ep01-ivory-satin/gen-video.csv")
