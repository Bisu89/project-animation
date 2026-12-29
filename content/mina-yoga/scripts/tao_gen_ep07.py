# EP07 3 Moves Against Gravity: Mina tap lai reel goc/yoga-goc-07.mp4 (fb-115, 23 s, 3 canh cat): d1 mo vai voi ghe (mau 0-10 s),
# d2 dolphin (mau 12,15-17,55), d3 chan len tuong chu L (mau 17,7-23,2). Moi clip mot khung dau GPT rieng, noi xfade 0,3 s.
# Chay tren profile-7 (profile-5 ban Gym) -> side chat rieng trong ep07 muse-chat.json.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep07-against-gravity")

CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, keep her EXACTLY: her face identical to the close-up face reference "
 "photo in every frame (same eye shape, dark brown almond eyes, natural brows, same nose and lips, slim V-shaped jawline, never rounder, never becoming the woman "
 "of the reference video), small stud earrings, light makeup, no watch or bracelet; long straight black hair in a sleek low ponytail. "
 "A dramatic, glamorous hourglass figure exactly as in the reference photos: a large, full, natural bust with tasteful covered cleavage, a very tiny waist, "
 "very wide hips, very full round lifted glutes, shapely legs; soft feminine toned arms and shoulders, smooth skin, NOT muscular. "
 "A fitted soft pastel LAVENDER sleeveless long-line sports top with a modest square neck, fully covering her bust and her whole stomach down over the waistband "
 "(no bare midriff at any time, it never rides up, also when she is upside down), high-waisted fitted WHITE full-length leggings, barefoot; thick, matte, fully opaque fabric (not see-through, not shiny).\n")
SCENE = ("SCENE: Exactly as the start frame: a real bright minimalist home yoga room corner, warm-cream walls, light-wood skirting board, light beige carpet, a potted green bamboo plant. "
 "No brand names or logos, no text, nobody else.\n"
 "LIGHT: Soft warm natural daylight exactly as the start frame; it does not change.\n"
 "CAMERA: A fixed phone on a tripod seeing her from the side, exactly the framing of the start frame. Her whole body, both hands and both feet always in frame. "
 "No zoom-in, no close-up, no camera movement.\n")
TAIL = ("PHYSICS: Real yoga mechanics: hands and forearms stay planted where they are placed, wrists straight, fingers spread; feet only move when the shot says so; "
 "exactly two arms and two legs at all times; limbs never merge, bend the wrong way or pass through each other, the body, the wall or the chair. Her torso stays one smooth line, "
 "the top covers her stomach and her stomach looks flat and natural, never bulging, pinched or twisted. Every move is slow, fluid and controlled with steady breathing. "
 "Her ponytail hangs and swings naturally with gravity. Fabric stays smooth, moving only with her body. Body proportions never change.\n"
 "EXPRESSION: Calm, focused, peaceful, eyes soft, closed mouth, never a wide open laugh.\n"
 "RULES: She keeps moving or holding a real pose; she never stops to adjust clothes, wait or sway. "
 "From the first to the last frame she stays exactly the woman of the start frame and reference photos: same face, black low ponytail, dramatic hourglass body, "
 "the lavender top, white leggings, barefoot. Same room, same camera and same framing all the time.\n"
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
 ["0–2 s: exactly as the start frame: hips back against the wall, legs straight, arms resting straight on the seat of the grey folding chair, head between her arms.",
  "2–7 s: SHOULDER OPENER: she slowly sinks her chest down toward the floor, pressing her armpits down, her back long and flat, shoulders opening, head relaxed between her arms; the chair stays still.",
  "7–10 s: she breathes and sinks a little deeper, holding the deep stretch, still holding in the final frame."],
 ["0–2 s: exactly as the start frame: kneeling on all fours, forearms flat on the carpet, hands clasped, head down.",
  "2–4 s: DOLPHIN POSE: she tucks her toes, lifts her knees off the carpet and pushes her hips high up, legs nearly straight, forearms and clasped hands planted, head hanging relaxed between her arms.",
  "4–10 s: she holds dolphin pose, hips high, slowly walking her feet a little closer to her elbows, breathing calmly; still holding in the final frame."],
 ["0–1.5 s: exactly as the start frame: downward dog, heels at the base of the side wall, palms planted on the carpet.",
  "1.5–3.5 s: she lifts one foot and presses its sole flat on the wall at hip height.",
  "3.5–5.5 s: she lifts the other foot to the same height: WALL L-HOLD: both legs straight and horizontal, soles flat on the wall, arms straight under her shoulders, "
  "her body making an upside-down L, head relaxed between her arms, ponytail hanging down.",
  "5.5–10 s: she holds the L, steady and calm, breathing; still holding in the final frame."],
]
PR = [CHAR + SCENE + shots(s) + REFV + TAIL for s in SH]
REF = "mina-mat-chuan.png;mina-yoga-lavender-truoc.png;mina-yoga-lavender-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[k, f"d{k}", f"video/d{k}.mp4", f"ep07-khung-d{k}.png", "", REF, f"mau-d{k}-net.mp4", PR[k-1]] for k in (1, 2, 3)]
CUT = {}
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
print("ok")
