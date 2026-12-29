# EP05 Strength & Surrender Flow: Mina tap lai reel goc/yoga-goc-05.mp4 (fb-72, 20,8 s, 1 canh lien), 2 clip noi @cuoi, ~20 s.
# Mau net ve: d1 reel 0-10, d2 reel 10-20 (xoa chu bang delogo, to trang tran/san). Reel co tuong guong -> net ve co vien bong phan chieu: prompt bao bo qua.
# Anh goc theo bo chuan chung (skill mina §2): mina-mat-chuan.png dung dau anh_tham_chieu moi clip.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep05-strength-surrender")

CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, keep her EXACTLY: her face identical to the close-up face reference "
 "photo in every frame (same eye shape, dark brown almond eyes, natural brows, same nose and lips, slim V-shaped jawline, never rounder, never becoming the woman "
 "of the reference video), small stud earrings, light makeup, no watch or bracelet; long straight black hair worn loose past her shoulders with a soft natural wave. "
 "A dramatic, glamorous hourglass figure exactly as in the reference photos: a very large, full, round bust with tasteful covered cleavage, a very tiny waist, "
 "very wide hips, very full round lifted glutes, shapely legs; soft feminine toned arms and shoulders, smooth skin, NOT muscular. "
 "A sleek BLACK sleeveless one-piece yoga unitard with a modest scoop neckline and wide straps, one seamless piece fully covering her bust, stomach and back, full-length legs to the ankles; "
 "thick, matte, fully opaque fabric (not see-through, not shiny). Barefoot.\n")
SCENE = ("SCENE: Exactly as the start frame: a real dim, moody evening yoga studio, a long plain matte pale sage-grey wall (NO mirror), a slim wooden ballet barre, "
 "a warm LED light strip glowing along the base of the wall and a soft cove light at the top, a tall potted leafy plant at the right, warm honey wooden floorboards with a soft glossy "
 "reflection of the light strip, a dark grey yoga mat. No mirrors, no brand names or logos, nobody else.\n"
 "LIGHT: Low warm ambient light exactly as the start frame, she stays softly lit and clearly visible; it does not change.\n"
 "CAMERA: A fixed phone standing on the floor about 4 metres away at knee height, seeing her from the side, exactly the framing of the start frame. Her whole body, both hands "
 "and both feet always in frame, even with the leg raised straight up. No zoom-in, no close-up, no camera movement.\n")
TAIL = ("PHYSICS: Real yoga mechanics: palms flat on the mat, fingers spread, wrists straight, hands and planted foot never slide; exactly two arms and two legs at all times; "
 "limbs never merge, bend the wrong way or pass through each other or the body. Her torso stays one smooth line, stomach flat and natural under the unitard, never bulging, pinched or twisted. "
 "Every transition is slow, fluid and controlled, about 1–2 seconds, with steady breathing. Her loose hair falls and swings naturally with gravity. The unitard stays smooth, moving only with her body. Body proportions never change.\n"
 "EXPRESSION: Calm, absorbed, sensual and peaceful, eyes soft or closed, soft closed-mouth smile when her face is toward the camera, never a wide open laugh.\n"
 "RULES: She keeps flowing or holding a real pose through the whole 10 seconds; she never stops to adjust clothes, wait or sway. The attached reference video is only "
 "a black-and-white line drawing of a DIFFERENT woman doing the flow in front of a mirror: copy ONLY her pose order, body movement and timing. The doubled outlines beside her in "
 "the drawing are only her mirror reflection: there is ONLY ONE woman and NO mirror. Never copy her face, hair, clothes, the room or any text; the white empty areas of the drawing are NOT "
 "part of the scene. From the first to the last frame she stays exactly the woman of the start frame and reference photos: same face, loose black hair, dramatic hourglass body, the black unitard. "
 "Same room, same camera and same framing all the time.\n"
 "STYLE: Photorealistic real smartphone footage of a home-studio yoga flow in low warm light, natural real-time speed, vertical 9:16, slight grain, nothing glossy or CGI.\n"
 "AUDIO: Quiet room tone, her slow calm breathing, soft skin and fabric sounds on the mat; no music, no speech.\n"
 "NEGATIVE: no facial drift or identity change, no rounder face, no change of hairstyle or outfit, no see-through fabric, no body proportion change, no muscular or ripped body, no visible abs, "
 "no second person, no mirror, no reflection of a person, no extra or missing arms or legs, no merged or twisted limbs, no backward-bent wrists, elbows or knees, "
 "no extra or malformed fingers or toes, no bulging or deformed stomach, no clothing deformation, no watch or jewellery appearing, no objects appearing or vanishing, "
 "no camera movement, no slow motion, no fast or jerky moves, no jumps, hands and feet never slide or teleport, no text, no watermark, no logo.")
def shots(l):
    return ("SHOTS (in this order, filling the whole clip, follow the attached reference video for timing and exact movement):\n"
            + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
SH = [
 ["0–2.5 s: 01 THREE-LEGGED DOG: from the plank with one leg lifted exactly as the start frame, she pushes her hips up and back into downward dog while the lifted leg sweeps "
  "slowly high, straight up toward the ceiling, toes pointed.",
  "2.5–4.5 s: 02 KNEE TO CHEST: she brings her hips forward over her hands into plank and draws the lifted knee in toward her chest, then steps that foot forward between her hands.",
  "4.5–6 s: she slowly lowers her hips down to the mat, the back leg long behind her.",
  "6–10 s: 03 HEART OPENER: with her hips resting low and her arms straight, she lifts and opens her chest toward the ceiling, gently rolls her head back with her eyes closed, "
  "her loose hair falling down her back, a slow soft wave through her spine; still flowing in the final frame."],
 ["0–2 s: continuing exactly from the start frame, she slowly releases the heart opener and lowers her chest down toward the mat.",
  "2–5 s: 04 SURRENDER: she rests lying on her front on the mat, cheek on the mat, arms soft, eyes closed, breathing slowly.",
  "5–6.5 s: 05 PLANK LEG LIFT: she presses up through her hands into a straight plank and lifts one straight leg behind her.",
  "6.5–8 s: she pushes her hips up and back into downward dog while the lifted leg rises.",
  "8–10 s: THREE-LEGGED DOG SPLIT: the lifted leg reaches straight up toward the ceiling, toes pointed, and she holds it steady and calm until the final frame."],
]
PR = [CHAR + SCENE + shots(s) + TAIL for s in SH]
REF = "mina-mat-chuan.png;mina-yoga-black-truoc.png;mina-yoga-black-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","ep05-khung-d1.png","",REF,"mau-d1-net.mp4",PR[0]],
        [2,"d2","video/d2.mp4","@cuoi:1","",REF,"mau-d2-net.mp4",PR[1]]]
CUT = {1: ("0", "9.9")}  # stt -> (cat_tu, cat_den) sau khi xem clip
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
print("ok")
