# Mina Affiliate EP03 — hai bộ váy, mỗi bộ một clip, KHUNG GPT RIÊNG, nối bằng chớp trắng (như EP02).
# Bài học EP01: CAMERA đứng yên, PHYSICS cấm bước tại chỗ. Reel quay cận nửa người ở 0–1 s -> không gửi video mẫu.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep03-two-dresses")

FACE = ("CHARACTER: The young East Asian woman from the start frame and reference photos, keep her EXACTLY: her face identical to the close-up face reference photo "
 "whenever it is visible (slim V-shaped jawline, narrow cheeks, dark brown almond eyes, same nose and lips, never rounder), soft red lips, light makeup, "
 "long glossy BLACK hair down in soft loose waves, small stud earrings, NO hat, NO glasses. "
 "A dramatic, glamorous hourglass figure exactly as in the reference photos: a very large, full, round bust, a very tiny waist, very wide hips, "
 "very full round lifted glutes, shapely legs. ")

D1OUT = ("OUTFIT, unchanged in every frame: a SHORT CHARTREUSE-OLIVE GREEN silk slip dress with a tone-on-tone jacquard floral pattern, thin spaghetti straps, "
 "a tastefully covering V-neckline, fitted waist, soft A-line skirt to mid-thigh with a narrow IVORY LACE trim at the hem; thick, matte, fully opaque lined silk, "
 "never see-through. A small gold-and-cream quilted bag on a chain in one hand, a slim gold bracelet, nude strappy heeled sandals.\n")

D2OUT = ("OUTFIT, unchanged in every frame: a SHORT IVORY CREAM SATIN dress with a tastefully covering V-neckline fastened by a row of small pearl buttons, "
 "short puffed cap sleeves, a nipped fitted waist and a FULL FLARED circle skirt just above the knee that swings and lifts when she turns; "
 "heavy, thick, matte, fully opaque lined satin, never see-through. A small ivory quilted bag in one hand, a slim gold watch, nude strappy heeled sandals.\n")

HALL = ("SCENE: Exactly as the start frame: the hallway of an apartment just outside the front door — a tall dark walnut wooden door with a plain metal handle in a "
 "cream door frame, pale cream walls, light beige floor tiles. Nothing else, no other people, nobody enters the frame. NO text, NO logos, NO brand names anywhere.\n"
 "LIGHT: Warm soft indoor ceiling light, even, no harsh shadow on her face; the light does not change.\n"
 "CAMERA: The phone is HELD COMPLETELY STILL in one place at her eye level about three metres away, resting steady like on a tripod, framing her WHOLE BODY from the "
 "top of her head to her sandals. THE CAMERA NEVER MOVES, never walks, never follows her, never pans, never zooms, NEVER cuts to a close-up and never crops her at the "
 "chest or waist. ONE continuous take with no cuts, no transitions.\n")

S1 = ("SHOTS (ONE continuous take, no cuts, calm natural real-time pace):\n"
 "  1) The shot OPENS exactly as the start frame, already in the middle of the action: her back three-quarters to the camera, her hand behind her back holding the zip "
 "pull at her waist. Right away, in the very first moment, she draws the zip slowly UPWARDS along the centre of her back, up between her shoulder blades, closing the "
 "dress. The zip only ever goes UP and the dress only ever becomes more closed; nothing is ever opened, loosened or taken off.\n"
 "  2) She lets her hand fall back to her side and smooths the silk down over her hip with her palm.\n"
 "  3) She turns her whole body around to face the camera, her head turning together with her body, and takes two unhurried steps forward toward the camera, "
 "really covering ground so she grows a little larger in the frame.\n"
 "  4) She stops and sweeps her long hair back behind her shoulder, a soft closed-mouth smile, still moving in the final frame.\n")

S2 = ("SHOTS (ONE continuous take, no cuts, calm natural real-time pace):\n"
 "  1) Standing in front of the door as in the start frame, she shifts her weight and lifts the little bag in front of her with both hands.\n"
 "  2) She turns her whole body a full turn on the spot so the full satin skirt lifts and flares out around her thighs, then settles again as she stops.\n"
 "  3) She takes two unhurried steps forward toward the camera, really covering ground so she grows a little larger in the frame.\n"
 "  4) She stops, rests her free hand on her hip and looks into the camera with a soft closed-mouth smile, still moving slightly in the final frame.\n")

TAIL = ("PHYSICS: Real-time natural movement. When she steps she REALLY COVERS GROUND and her size in the frame changes accordingly; she NEVER walks on the spot as if on a "
 "treadmill, never glides or slides without stepping, never drifts backwards. Clear heel-to-toe steps in the heels, each foot lands firmly on the tiles and stays planted; "
 "her arms swing naturally; the skirt swings and settles with her legs; the straps stay on her shoulders and the neckline never slips. "
 "Hands anatomically correct with five fingers, exactly two arms and two legs; the bag keeps the same size, colour and shape and never duplicates or disappears.\n"
 "HEAD AND TURNS: Her head always turns together with her body; when she turns away the camera sees her back and her hair; she never twists her head back over her "
 "shoulder to look at the camera.\n"
 "EXPRESSION: Bright and charming, soft closed-mouth smile with lips together, never showing teeth, never a wide open laugh; the face never changes shape.\n"
 "FACE FIX: whenever her face is visible it must match the close-up face reference exactly: slim V-shaped jaw, narrow cheeks, almond eyes, same nose and lips, never rounder.\n"
 "RULES: From the first to the last frame she stays exactly the woman of the start frame and reference photos; the outfit never changes. She is always moving or turning; "
 "she never just stands still waiting, never sways on the spot doing nothing.\n"
 "STYLE: Real smartphone fashion footage, slight sensor grain, natural colours, nothing glossy or CGI.\n"
 "AUDIO: Quiet indoor hallway tone, heels on floor tiles, soft rustle of fabric, no music, no voice.\n"
 "NEGATIVE: no text, no logos, no brand names, no close-up, no chest close-up, no cropping at the waist, no walking on the spot, no treadmill walking, no sliding or "
 "gliding, no camera movement, no camera following her, no zoom, no cuts, no transitions, no second person, no morphing outfit, no see-through fabric, "
 "no body proportion change, no facial drift or identity change, no rounder face, no change of hairstyle, no strap slipping off the shoulder, no undressing, no unzipping, no zip going down, nothing taken off.\n")

PR = [FACE + D1OUT + HALL + S1 + TAIL, FACE + D2OUT + HALL + S2 + TAIL]
REF1 = "mina-mat-chuan.png;mina-affiliate-ep03a-truoc.png;mina-affiliate-ep03a-sau.png"
REF2 = "mina-mat-chuan.png;mina-affiliate-ep03b-truoc.png;mina-affiliate-ep03b-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1, "d1", "video/d1.mp4", "d1-khung-dau-zip.png", "", REF1, "", PR[0]],
        [2, "d2", "video/d2.mp4", "d2-khung-dau.png", "", REF2, "", PR[1]]]
CUT = {}
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
print("da ghi ep03-two-dresses/gen-video.csv")
