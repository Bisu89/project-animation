# Mina Affiliate EP04 — váy đen 3 tầng, nhảy vui tại chỗ. d1 khung GPT + mẫu nét 0-9,6 | d2 @cuoi:1 + mẫu nét 9,6-15,1.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep04-black-ruffle")
HEAD = ("CHARACTER: The young East Asian adult woman from the start frame and reference photos, keep her EXACTLY: her face identical to the close-up face reference photo whenever it is "
 "visible (slim V-shaped jawline, narrow cheeks, dark brown almond eyes, same nose and lips, never rounder, never becoming the woman of the reference video), light makeup, soft red lips, "
 "small stud earrings, glossy BLACK hair in a high bun with loose face-framing strands and a black organza bow, NO hat, NO glasses. The same dramatic hourglass figure as in the "
 "reference photos: very full round bust, very tiny waist, very wide hips, shapely legs, never slimmer.\n"
 "OUTFIT, unchanged in every frame: black party mini dress, smooth plain opaque fitted bodice, ruched waist with black fabric roses and ribbon tails on her left hip, long puffed "
 "chiffon sleeves with ruffled cuffs, skirt of three ruffled tiers to mid-thigh over opaque black under-shorts, black ankle-strap heels, fine silver necklace. Thick lined fabric; "
 "the neckline and the hem stay in place the whole time.\n"
 "SCENE: Exactly as the start frame: cream wall, pale oak door on the left, light wooden floor. Nothing else, nobody else.\nLIGHT: Warm soft indoor light, unchanged.\n"
 "CAMERA: The phone stands COMPLETELY STILL on a tripod, straight-on, her whole body in frame exactly as in the start frame, both hands always inside the frame. No zoom, no pan, "
 "no cuts, one continuous take.\n")
S1 = ("SHOTS (follow the attached reference video for the timing and movement; a cheerful, light social-media hand dance on the spot, on a steady beat):\n"
 "  1) She sways her hips lightly side to side, hands flicking softly beside her skirt, first one, then the other.\n"
 "  2) Both arms open and float up beside her head with soft wrists, then lower into a wide open line at hip height while she bounces gently on the beat.\n"
 "  3) Her right hand rises beside her face with an open palm and gives a little wave, the left hand brushes past her skirt and rises too.\n"
 "  4) Both open palms are up beside her head, a small bounce, still moving in the final frame.\n")
S2 = ("SHOTS (continue the same dance without a pause; follow the attached reference video for the timing and movement):\n"
 "  1) From raised hands she brings both arms down across her chest and turns her body slightly to one side.\n"
 "  2) She steps side to side in a playful groove, shoulders and hips turning together, arms swinging low, the ruffled skirt bouncing with each step.\n"
 "  3) She comes back to face the camera, hands making small lively circles in front of her waist.\n"
 "  4) She finishes with one hand on her hip and the other lightly touching her skirt, a soft smile, still breathing and moving slightly in the final frame.\n")
TAIL = ("PHYSICS: Real-time natural speed, loose relaxed arms, clear weight shifts, her feet step lightly and never slide; the skirt tiers and ribbon tails swing and settle with her body. "
 "Exactly two arms and two legs, five fingers on each hand, hands stay sharp and never melt when they move fast.\n"
 "HEAD AND TURNS: Her head always turns together with her body.\n"
 "EXPRESSION: Bright and playful, soft closed-mouth smile, never a wide open laugh; the face never changes shape.\n"
 "RULES: The attached reference video is only a black-and-white line drawing of a DIFFERENT woman: copy ONLY her movement and timing, never her face, hair, clothes, body, framing or room. "
 "She keeps dancing the whole time, never stands still waiting.\n"
 "STYLE: Real smartphone footage, slight grain, natural colours, nothing glossy or CGI.\nAUDIO: Quiet room tone, soft steps, no music, no voice.\n"
 "NEGATIVE: no text, no logos, no camera movement, no zoom, no close-up, no cuts, no second person, no facial drift, no rounder face, no body change, no change of hair or outfit, "
 "no see-through bodice or skirt, no skirt flying up, no extra or missing fingers, no stiff arms, no line-drawing look.\n")
REF = "mina-mat-chuan.png;mina-affiliate-ep04-truoc.png;mina-affiliate-ep04-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1, "d1", "video/d1.mp4", "d1-khung-dau.png", "", REF, "mau-d1-0-9.6-tho.mp4", HEAD + S1 + TAIL],
        [2, "d2", "video/d2.mp4", "@cuoi:1", "", REF, "mau-d2-9.6-15.1-tho.mp4", HEAD + S2 + TAIL]]
CUT = {}
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x += [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
print("da ghi", [len(r[7]) for r in rows])
