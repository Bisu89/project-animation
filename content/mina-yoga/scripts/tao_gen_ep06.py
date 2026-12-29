# EP06 Up Dog <-> Down Dog: Mina tap lai reel goc/yoga-goc-06.mp4 (fb-71, 14,7 s, 1 canh lien), 2 clip noi @cuoi, ~20 s.
# d1: mau net ve reel 1,0-11,0 (bo 1 s dau dau nguoi ngoai khung; to trang troi+chu, san duoi). d2: khong mau (reel het o cho ngua) -> ta bang loi, ket dung day.
# Anh goc theo bo chuan chung (skill mina §2): mina-mat-chuan.png dung dau anh_tham_chieu moi clip.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep06-up-down-dog")

CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, keep her EXACTLY: her face identical to the close-up face reference "
 "photo in every frame (same eye shape, dark brown almond eyes, natural brows, same nose and lips, slim V-shaped jawline, never rounder, never becoming the woman "
 "of the reference video), small stud earrings, light makeup, no watch or bracelet; long straight black hair in a sleek low ponytail. "
 "A dramatic, glamorous hourglass figure exactly as in the reference photos: a very large, full, round bust with tasteful covered cleavage, a very tiny waist, "
 "very wide hips, very full round lifted glutes, shapely legs; soft feminine toned arms and shoulders, smooth skin, NOT muscular. "
 "A fitted soft IVORY ribbed sleeveless long-line tank top with a modest scoop neck, fully covering her bust and her whole stomach down to the waistband (no bare midriff at any time, it never rides up), "
 "high-waisted fitted GREY-AND-WHITE GINGHAM-check shorts ending at upper thigh, black ankle grip socks; thick, matte, fully opaque fabric (not see-through, not shiny).\n")
SCENE = ("SCENE: Exactly as the start frame: a real bright open-air tropical veranda yoga room, long sheer white curtains at the left, a low smooth white wall and big banana trees "
 "and lush green plants under a soft cloudy sky behind her, warm glossy wooden floorboards, a pale pink yoga mat. No brand names or logos, no text, nobody else.\n"
 "LIGHT: Soft bright natural overcast daylight exactly as the start frame; it does not change. The banana leaves sway only very gently in the breeze.\n"
 "CAMERA: A fixed phone standing on the floor about 3 metres away at knee height, seeing her from the side, exactly the framing of the start frame. Her whole body, both hands "
 "and both feet always in frame, also when she stands up at the end. No zoom-in, no close-up, no camera movement.\n")
TAIL = ("PHYSICS: Real yoga mechanics: palms flat on the mat under her shoulders, fingers spread, wrists straight, hands never slide; her feet roll over her toes between upward and downward dog "
 "and otherwise stay planted; exactly two arms and two legs at all times; limbs never merge, bend the wrong way or pass through each other or the body. Her torso stays one smooth line, "
 "the tank top covers her stomach and her stomach looks flat and natural, never bulging, pinched or twisted. Every transition is slow, fluid and controlled, about 1.5–2 seconds, with steady breathing. "
 "Her ponytail swings naturally with gravity. Fabric stays smooth, moving only with her body. Body proportions never change.\n"
 "EXPRESSION: Calm, focused, peaceful, eyes soft, soft closed-mouth smile when her face is toward the camera, never a wide open laugh.\n"
 "RULES: She keeps flowing or holding a real pose through the whole 10 seconds; she never stops to adjust clothes, wait or sway. "
 "From the first to the last frame she stays exactly the woman of the start frame and reference photos: same face, black low ponytail, dramatic hourglass body, "
 "the ivory tank top, gingham shorts and black socks. Same room, same camera and same framing all the time.\n"
 "STYLE: Photorealistic real smartphone home-yoga footage in soft daylight, natural real-time speed, vertical 9:16, slight grain, nothing glossy or CGI.\n"
 "AUDIO: Quiet room tone, birds and a soft breeze outside, her slow calm breathing; no music, no speech.\n"
 "NEGATIVE: no facial drift or identity change, no rounder face, no change of hairstyle or outfit, no bare midriff, no see-through fabric, no body proportion change, no muscular or ripped body, no visible abs, "
 "no second person, no extra or missing arms or legs, no merged or twisted limbs, no backward-bent wrists, elbows or knees, no extra or malformed fingers or toes, "
 "no bulging or deformed stomach, no clothing deformation, no watch or jewellery appearing, no objects appearing or vanishing, no camera movement, no slow motion, "
 "no fast or jerky moves, no jumps, hands and feet never slide or teleport, no text, no watermark, no logo.")
REFV = ("The attached reference video is only a black-and-white line drawing of a DIFFERENT woman doing the same flow: copy ONLY her body movement and timing. Never copy her face, hair, clothes, "
 "the room or any text; the white empty areas of the drawing are NOT part of the scene.\n")
def shots(l, note=""):
    return ("SHOTS (in this order, filling the whole clip" + note + "):\n" + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
SH = [
 (["0–1.5 s: exactly as the start frame, lying on her front, she presses her palms down and begins lifting her chest into cobra.",
   "1.5–4 s: 01 UPWARD DOG: she straightens her arms and lifts her chest high and open, shoulders back, thighs lifting off the mat, looking forward and slightly up.",
   "4–5.5 s: she rolls over her toes and pushes her hips up and back.",
   "5.5–10 s: 02 DOWNWARD DOG: hips high, arms and back long in one straight line, legs straight, heels sinking toward the mat, head relaxed between her arms; she holds and breathes; still holding in the final frame."],
  ", follow the attached reference video for timing and exact movement"),
 (["0–3.5 s: 03 FLOW THROUGH: continuing exactly from the start frame, from downward dog she shifts her shoulders forward over her hands, lowers her hips and rolls over her toes into upward dog, chest open, looking forward.",
   "3.5–5 s: she rolls back over her toes and lifts her hips into downward dog again.",
   "5–7 s: she walks her feet forward toward her hands into a relaxed standing forward fold, knees softly bent, head hanging.",
   "7–10 s: 04 ROLL UP TO STAND: she slowly rolls up one vertebra at a time to standing tall on the mat, brings her palms together at her chest, turns her face toward the camera and smiles softly, calm and proud, until the final frame."],
  ""),
]
PR = [CHAR + SCENE + shots(*SH[0]) + REFV + TAIL, CHAR + SCENE + shots(*SH[1]) + TAIL]
REF = "mina-mat-chuan.png;mina-yoga-gingham-truoc.png;mina-yoga-gingham-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","ep06-khung-d1.png","",REF,"mau-d1-net.mp4",PR[0]],
        [2,"d2","video/d2.mp4","@cuoi:1","",REF,"",PR[1]]]
CUT = {1: ("1.5", "9.9")}  # d1: 0-1,4 s anh dung yen + nhoe chong doi (Muse anh->video) -> cat dau 1,5 s
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
print("ok")
