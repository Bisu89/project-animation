# EP10 Front Split in 3 Steps: Mina tap lai reel goc/yoga-goc-10.mp4 (fb-145, 22,4 s, 1 canh lien), 3 clip noi @cuoi.
# d1 mau 0,1-8 (lunge thap), d2 mau 8-16 (keo ban chan sau), d3 mau 16-22,4 (xoac doc).
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep10-front-split")

CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, keep her EXACTLY: her face identical to the close-up face reference "
 "photo in every frame (same eye shape, dark brown almond eyes, natural brows, same nose and lips, slim V-shaped jawline, never rounder, never becoming the woman "
 "of the reference video), small stud earrings, light makeup, no watch or bracelet; long straight black hair worn loose, tucked behind her shoulders so her face stays clear. "
 "A dramatic, glamorous hourglass figure exactly as in the reference photos: a large, full, natural bust with tasteful covered cleavage, a very tiny waist, "
 "very wide hips and strikingly full, high, round glutes that stand out clearly in profile in every pose, shapely legs; soft feminine toned arms and shoulders, smooth skin, NOT muscular. "
 "A fitted soft WHITE long-sleeve wrap V-neck top fully covering her bust, its hem meeting the waistband so her stomach stays covered (no bare midriff at any time), "
 "high-waisted soft LAVENDER wide-leg lounge pants clinging over her wide hips and full round glutes, then falling loose to the ankle, barefoot; thick, matte, fully opaque fabric (not see-through, not shiny).\n")
SCENE = ("SCENE: Exactly as the start frame: a real bright minimal white room, floor-length sheer white curtains glowing with morning sun, a tall slender potted tree, a pale-grey zigzag-textured rug, a pink yoga block at the lower left that never moves. "
 "No brand names or logos, no text, nobody else.\n"
 "LIGHT: Low warm morning sun through the curtains exactly as the start frame, soft light patches on the floor; it does not change.\n"
 "CAMERA: A fixed phone on the floor at knee height seeing her from the side, exactly the framing of the start frame. Her whole body, both hands and both feet always in frame. "
 "No zoom-in, no close-up, no camera movement.\n")
TAIL = ("PHYSICS: Real yoga mechanics: hands and forearms stay planted when they bear weight where they are placed, wrists straight, fingers spread; feet only move when the shot says so; "
 "exactly two arms and two legs at all times; limbs never merge, bend the wrong way or pass through each other, the body, the floor or the yoga block. Her torso stays one smooth line, "
 "the top covers her stomach and her stomach looks flat and natural, never bulging, pinched or twisted. Every move is slow, fluid and controlled with steady breathing. "
 "Her long hair hangs and moves naturally with gravity. Fabric stays smooth, moving only with her body. Body proportions never change.\n"
 "EXPRESSION: Calm, focused, peaceful, eyes soft, closed mouth, never a wide open laugh.\n"
 "RULES: She keeps moving or holding a real pose; she never stops to adjust clothes, wait or sway. "
 "From the first to the last frame she stays exactly the woman of the start frame and reference photos: same face, long loose black hair, dramatic hourglass body with very full round glutes, "
 "the white wrap top and lavender wide-leg pants, barefoot. Same room, same camera and same framing all the time.\n"
 "STYLE: Photorealistic real smartphone home-yoga footage in soft daylight, natural real-time speed, vertical 9:16, slight grain, nothing glossy or CGI.\n"
 "AUDIO: Quiet room tone and her slow calm breathing; no music, no speech.\n"
 "NEGATIVE: no facial drift or identity change, no rounder face, no change of hairstyle or outfit, no bare midriff, no see-through fabric, no body proportion change, hips and glutes never become smaller or flatter, no muscular or ripped body, "
 "no second person, no extra or missing arms or legs, no merged or twisted limbs, no backward-bent wrists, elbows or knees, no extra or malformed fingers or toes, "
 "no bulging or deformed stomach, no clothing deformation, no watch or jewellery appearing, no objects appearing, vanishing or moving by themselves, no camera movement, no slow motion, "
 "no fast or jerky moves, no jumps, hands and feet never slide or teleport, no text, no watermark, no logo.")
REFV = ("The attached reference video is only a black-and-white line drawing of a DIFFERENT woman doing the same move: copy ONLY her body movement and timing. Never copy her face, hair, clothes, "
 "the room or any text; the white empty areas of the drawing are NOT part of the scene.\n")
def shots(l):
    return ("SHOTS (in this order, follow the attached reference video for timing and exact movement):\n" + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
SH = [
 ["0–1.5 s: exactly as the start frame: a deep low lunge facing left, hands on the front thigh.",
  "1.5–5 s: 01 LOW LUNGE: she slowly lowers her back knee to the rug and slides her back leg further back, long and straight behind her, sinking her hips low toward the rug, front knee bent over the front foot.",
  "5–10 s: she holds the deep low lunge, one hand on her front knee and the other hand on the rug, chest leaning forward, breathing slowly with a small gentle rock of the hips; still holding in the final frame."],
 ["0–2 s: continuing exactly from the start frame, holding the low lunge.",
  "2–5 s: 02 LUNGE QUAD STRETCH: she bends her back knee, lifting her back foot up, twists her chest slightly back and reaches her back arm behind her to catch the back foot with her hand.",
  "5–8 s: she gently pulls the foot toward her hip, opening the front of the thigh, chest lifted, and holds it, breathing.",
  "8–10 s: she slowly releases the foot and lays the back leg long on the rug again, hands to the rug; still in the low lunge in the final frame."],
 ["0–2 s: continuing exactly from the start frame, in the low lunge with hands on the rug.",
  "2–6 s: 03 FRONT SPLIT: supporting herself on both hands, she slowly slides her front heel forward and straightens her front leg, lowering her hips all the way down to the rug into a full front split, legs long in a straight line.",
  "6–10 s: she holds the full front split, hands lightly on the rug at her sides, chest lifted, breathing calmly; still holding the split in the final frame."],
]
PR = [CHAR + SCENE + shots(s) + REFV + TAIL for s in SH]
REF = "mina-mat-chuan.png;mina-yoga-lavender-trang-truoc.png;mina-yoga-lavender-trang-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1, "d1", "video/d1.mp4", "ep10-khung-d1.png", "", REF, "mau-d1-net.mp4", PR[0]],
        [2, "d2", "video/d2.mp4", "@cuoi:1", "", REF, "mau-d2-net.mp4", PR[1]],
        [3, "d3", "video/d3.mp4", "@cuoi:2", "", REF, "mau-d3-net.mp4", PR[2]]]
CUT = {}
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
print("ok")
