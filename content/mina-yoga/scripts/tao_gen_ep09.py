# EP09 Seated Split to Reverse Balance: reel goc/yoga-goc-09.mp4 (fb-117, 10,1 s, 1 canh lien; khung 0 la anh bia -> mau tu 0,1 s).
# d1 mau reel 0,1-10,1 (ngoi -> xoac doc ngoi -> ban ngua nhac chan), d2 @cuoi ta bang loi (giu ngan, ha xuong, lam ben kia).
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep09-reverse-balance")

CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, keep her EXACTLY: her face identical to the close-up face reference "
 "photo in every frame (same eye shape, dark brown almond eyes, natural brows, same nose and lips, slim V-shaped jawline, never rounder, never becoming the woman "
 "of the reference video), small stud earrings, light makeup, no watch or bracelet; long straight black hair in a sleek low ponytail. "
 "A dramatic, glamorous hourglass figure exactly as in the reference photos: a large, full, natural bust with tasteful covered cleavage, a very tiny waist, "
 "very wide hips, very full round lifted glutes, shapely legs; soft feminine toned arms and shoulders, smooth skin, NOT muscular. "
 "A fitted soft warm MOCHA-brown ribbed sleeveless long-line tank top with a modest scoop neck, fully covering her bust and her whole stomach down over the waistband "
 "(no bare midriff at any time, it never rides up, also when her hips lift with her chest to the ceiling), matching high-waisted fitted MOCHA full-length leggings, barefoot; thick, matte, fully opaque fabric (not see-through, not shiny).\n")
SCENE = ("SCENE: Exactly as the start frame: a real bright modern yoga studio, tall warm honey-wood wall panels, a dark glass wall section at the left, smooth light oak wooden floor. "
 "No brand names or logos, no text, nobody else.\n"
 "LIGHT: Soft warm natural daylight exactly as the start frame; it does not change.\n"
 "CAMERA: A fixed phone on a tripod at chest height, exactly the framing of the start frame. Her whole body, both hands and both feet always in frame. "
 "No zoom-in, no close-up, no camera movement.\n")
TAIL = ("PHYSICS: Real yoga mechanics: hands and forearms stay planted when they bear weight where they are placed, wrists straight, fingers spread; feet only move when the shot says so; "
 "exactly two arms and two legs at all times; limbs never merge, bend the wrong way or pass through each other, the body, the wall or the chair. Her torso stays one smooth line, "
 "the top covers her stomach and her stomach looks flat and natural, never bulging, pinched or twisted. Every move is slow, fluid and controlled with steady breathing. "
 "Her ponytail hangs and swings naturally with gravity. Fabric stays smooth, moving only with her body. Body proportions never change.\n"
 "EXPRESSION: Calm, focused, peaceful, eyes soft, closed mouth, never a wide open laugh.\n"
 "RULES: She keeps moving or holding a real pose; she never stops to adjust clothes, wait or sway. "
 "From the first to the last frame she stays exactly the woman of the start frame and reference photos: same face, black low ponytail, dramatic hourglass body, "
 "the mocha tank top and mocha leggings, barefoot. Same room, same camera and same framing all the time.\n"
 "STYLE: Photorealistic real smartphone home-yoga footage in soft daylight, natural real-time speed, vertical 9:16, slight grain, nothing glossy or CGI.\n"
 "AUDIO: Quiet room tone and her slow calm breathing; no music, no speech.\n"
 "NEGATIVE: no facial drift or identity change, no rounder face, no change of hairstyle or outfit, no bare midriff, no see-through fabric, no body proportion change, no muscular or ripped body, "
 "no second person, no extra or missing arms or legs, no merged or twisted limbs, no backward-bent wrists, elbows or knees, no extra or malformed fingers or toes, "
 "no bulging or deformed stomach, no clothing deformation, no watch or jewellery appearing, no objects appearing, vanishing or moving by themselves, no camera movement, no slow motion, "
 "no fast or jerky moves, no jumps, hands and feet never slide or teleport, no text, no watermark, no logo.")
REFV = ("The attached reference video is only a black-and-white line drawing of a DIFFERENT woman doing the same move: copy ONLY her body movement and timing. Never copy her face, hair, clothes, "
 "the room or any text; the white empty areas of the drawing are NOT part of the scene.\n")
def shots(l):
    return ("SHOTS (in this order, follow the attached reference video for timing and exact movement):\n" + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
SH = [
 ["0–1.5 s: exactly as the start frame: sitting, leaning lightly on one hand, legs long.",
  "1.5–4 s: 01 SEATED SPLIT: she sits up tall, takes hold of one foot with both hands and draws that straight leg up beside her head, the other leg long on the floor, chest open, calm.",
  "4–6 s: she releases the leg, lowers it, leans back onto her hands behind her and plants one foot with the knee bent.",
  "6–10 s: 02 REVERSE TABLE LEG LIFT: pressing through her hands and the planted foot she lifts her hips high, chest open to the ceiling, head gently back, "
  "and extends the other leg long and straight out in the air at hip height, toes pointed; she holds the lifted pose steady; still holding in the final frame."],
 ["0–2.5 s: continuing exactly from the start frame, she holds the reverse table leg lift, then slowly reaches one arm up and back over her head in a graceful arc, chest open.",
  "2.5–4.5 s: she brings the arm back, lowers the extended leg and sits her hips down softly onto the floor.",
  "4.5–7 s: 03 OTHER SIDE: she swaps legs, plants the other foot and lifts her hips again into the reverse table, extending the other leg long in the air.",
  "7–10 s: she holds it steady and calm, chest to the ceiling; still holding in the final frame."],
]
PR = [CHAR + SCENE + shots(SH[0]) + REFV + TAIL, CHAR + SCENE + shots(SH[1]).replace(', follow the attached reference video for timing and exact movement', '') + TAIL]
REF = "mina-mat-chuan.png;mina-yoga-mocha-truoc.png;mina-yoga-mocha-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1, "d1", "video/d1.mp4", "ep09-khung-d1.png", "", REF, "mau-d1-net.mp4", PR[0]],
        [2, "d2", "video/d2.mp4", "@cuoi:1", "", REF, "", PR[1]]]
CUT = {}
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
print("ok")
