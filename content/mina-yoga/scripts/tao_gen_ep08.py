# EP08 Feel-Good Stretch: Mina tap lai reel goc/yoga-goc-08.mp4 (fb-114, 14,9 s, 1 canh lien), 2 clip noi @cuoi.
# d1 mau reel 0-8 (cobra tren goi + gian dui -> ngoi xoay van), d2 mau reel 8-14,9 (frog -> ngoi vuon tay cheo).
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep08-feel-good-stretch")

CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, keep her EXACTLY: her face identical to the close-up face reference "
 "photo in every frame (same eye shape, dark brown almond eyes, natural brows, same nose and lips, slim V-shaped jawline, never rounder, never becoming the woman "
 "of the reference video), small stud earrings, light makeup, no watch or bracelet; long straight black hair in a sleek low ponytail. "
 "A dramatic, glamorous hourglass figure exactly as in the reference photos: a large, full, natural bust with tasteful covered cleavage, a very tiny waist, "
 "very wide hips, very full round lifted glutes, shapely legs; soft feminine toned arms and shoulders, smooth skin, NOT muscular. "
 "A fitted soft DUSTY-BLUE ribbed sleeveless long-line tank top with a modest scoop neck, fully covering her bust and her whole stomach down over the waistband "
 "(no bare midriff at any time, it never rides up), matching high-waisted fitted DUSTY-BLUE biker shorts ending at mid-thigh, barefoot; thick, matte, fully opaque fabric (not see-through, not shiny).\n")
SCENE = ("SCENE: Exactly as the start frame: a real bright modern apartment living room, matte grey kitchen cabinets, a soft mint-green accent wall at the right, light oak floor, a thin light-grey yoga mat. "
 "No brand names or logos, no text, nobody else.\n"
 "LIGHT: Soft warm natural daylight exactly as the start frame; it does not change.\n"
 "CAMERA: A fixed phone on the floor at knee height seeing her from the side, exactly the framing of the start frame. Her whole body, both hands and both feet always in frame. "
 "No zoom-in, no close-up, no camera movement.\n")
TAIL = ("PHYSICS: Real yoga mechanics: hands and forearms stay planted when they bear weight where they are placed, wrists straight, fingers spread; feet only move when the shot says so; "
 "exactly two arms and two legs at all times; limbs never merge, bend the wrong way or pass through each other, the body, the wall or the chair. Her torso stays one smooth line, "
 "the top covers her stomach and her stomach looks flat and natural, never bulging, pinched or twisted. Every move is slow, fluid and controlled with steady breathing. "
 "Her ponytail hangs and swings naturally with gravity. Fabric stays smooth, moving only with her body. Body proportions never change.\n"
 "EXPRESSION: Calm, focused, peaceful, eyes soft, closed mouth, never a wide open laugh.\n"
 "RULES: She keeps moving or holding a real pose; she never stops to adjust clothes, wait or sway. "
 "From the first to the last frame she stays exactly the woman of the start frame and reference photos: same face, black low ponytail, dramatic hourglass body, "
 "the dusty-blue tank top and biker shorts, barefoot. Same room, same camera and same framing all the time.\n"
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
 ["0–1.5 s: exactly as the start frame: on hands and feet, hips high, knees bent.",
  "1.5–3.5 s: 01 KNEELING COBRA: she sweeps her hips forward and down, knees to the mat, opening her chest into a cobra on her knees, arms straight, looking forward and up.",
  "3.5–4.5 s: QUAD STRETCH: she bends one knee and lifts that foot up behind her toward her head, chest open.",
  "4.5–6 s: she lowers the foot and swings her legs through to the side to sit on the mat, one knee bent up.",
  "6–10 s: 02 SEATED TWIST: sitting with one knee up, she sweeps one arm wide open and back, hooks her other elbow outside the bent knee and twists her spine, looking back over her shoulder; she holds the twist breathing; still twisting in the final frame."],
 ["0–2 s: continuing exactly from the start frame, she unwinds the twist and comes forward onto her hands and knees.",
  "2–5 s: 03 FROG POSE: knees wide apart, she lowers her chest and forearms toward the mat, hips sinking back, then rocks gently forward and back twice.",
  "5–7 s: she comes up and sits to one side, one leg bent in front of her and the other bent behind her.",
  "7–10 s: 04 SIDE REACH: she sweeps one arm up overhead and then reaches it long and low across the mat diagonally, stretching her side and back, head following the hand; still reaching in the final frame."],
]
PR = [CHAR + SCENE + shots(s) + REFV + TAIL for s in SH]
REF = "mina-mat-chuan.png;mina-yoga-dustyblue-truoc.png;mina-yoga-dustyblue-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1, "d1", "video/d1.mp4", "ep08-khung-d1.png", "", REF, "mau-d1-net.mp4", PR[0]],
        [2, "d2", "video/d2.mp4", "@cuoi:1", "", REF, "mau-d2-net.mp4", PR[1]]]
CUT = {}
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
print("ok")
