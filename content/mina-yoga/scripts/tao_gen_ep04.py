# EP04 Forearm Stand Split: Mina tap lai reel goc/yoga-goc-04.mp4 (fb-07, 14,6 s, mot canh lien), 2 clip noi @cuoi, ~20 s.
# d1: mau net ve reel 0,1-10,1 (to trang tranh kinh mau, san duoi, con cho + ghe). d2: khong mau (reel khong co doan xuong) -> ta bang loi.
# Khoa nhan vat theo skill mina §2: mat mau mina-mat-ep04.png (= ep02, cung do kem) dung dau anh_tham_chieu.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep04-forearm-split")

CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, keep her EXACTLY: her face identical to the close-up face reference "
 "photo in every frame (same eye shape, dark brown almond eyes, natural brows, same nose and lips, slim V-shaped jawline, never rounder, never becoming the woman "
 "of the reference video), small stud earrings, light makeup; long straight black hair in a neat high bun that stays in place even upside down. "
 "A dramatic, glamorous hourglass figure exactly as in the reference photos: a very large, full, round bust with tasteful covered cleavage, a slim toned waist, "
 "very wide hips, very full round lifted glutes, strong shapely legs. A skin-tight soft warm CREAM ribbed sleeveless tank top with a modest scoop neck, fully covering her bust and stomach, "
 "TUCKED INTO high-waisted BLACK biker shorts ending mid-thigh, no bare midriff at any time; the top stays tucked and smooth upside down, never falls or rides up; thick, matte, fully opaque fabric (not see-through, not shiny). Barefoot.\n")
SCENE = ("SCENE: Exactly as the start frame: a real bright apartment living room, tall white-framed glass balcony door and big windows with blue sky and trees, "
 "a hanging ivy plant, a black ladder bookshelf and a low white cabinet on the left, a grey armchair edge on the right, a soft pink yoga mat on light oak floorboards. "
 "No pets, no brand names or logos, nobody else.\n"
 "LIGHT: Warm afternoon sunlight slanting in through the windows, long bright window-shaped patches on the mat exactly as the start frame; it does not change.\n"
 "CAMERA: A fixed phone standing on the floor about 3 metres away at knee height, exactly the framing of the start frame. Her whole body, both forearms "
 "and both feet always in frame. No zoom-in, no close-up, no camera movement.\n")
TAIL = ("PHYSICS: Real inversion mechanics: both forearms stay flat, parallel and planted on the mat, shoulder-width apart, palms flat, fingers spread; elbows stay under her shoulders and never slide; "
 "her shoulders stay stacked over her elbows and she balances with tiny natural micro-adjustments. Exactly two arms and two legs at all times; limbs never merge, bend the wrong way or pass through each other or the body. "
 "Every leg movement is slow and controlled, about 2 seconds, with steady breathing. Upside down her torso stays one straight, long, smooth line from shoulders to hips like an athletic gymnast: core engaged, stomach pulled in flat and firm (hollow body), the front of her body a straight even line, NEVER a belly bulge or rounded stomach, never pinched, twisted or creased; Her hair bun and outfit stay in place and fabric never slips. Body proportions never change.\n"
 "EXPRESSION: Calm, focused, peaceful, soft closed-mouth smile when her face is toward the camera, never a wide open laugh.\n"
 "RULES: She keeps moving or holding a real pose through the whole 10 seconds; she never stops to adjust clothes, wait or sway. "
 "From the first to the last frame she stays exactly the woman of the start frame and reference photos: same face, black high bun, dramatic hourglass body, "
 "the tucked-in cream tank top and black biker shorts. Same room, same camera and same framing all the time.\n"
 "STYLE: Photorealistic real smartphone home-yoga footage, natural real-time speed, vertical 9:16, warm natural sunlit colours, slight grain, nothing glossy or CGI.\n"
 "AUDIO: Quiet room tone, her slow calm breathing, soft skin sounds on the mat; no music, no speech.\n"
 "NEGATIVE: no facial drift or identity change, no rounder face, no change of hairstyle or outfit, no see-through fabric, no body proportion change, no pinched, twisted, bulging, rounded or deformed waist or stomach, no pregnant-looking belly, no extra or missing arms "
 "or legs, no merged or twisted limbs, no backward-bent wrists, elbows or knees, no extra or malformed fingers or toes, no clothing deformation, no objects or animals appearing or vanishing, "
 "no second person, no camera movement, no slow motion, no fast or jerky moves, no falling, no jumps, forearms never slide or teleport, no text, no watermark, no logo.")
REFV = ("The attached reference video is only a black-and-white line drawing of a DIFFERENT woman doing the same pose: copy ONLY her body movement and timing. Never copy her face, hair, clothes, "
 "the room or any object; the white empty areas of the drawing are NOT part of the scene.\n")
def shots(l, note=""):
    return ("SHOTS (in this order, filling the whole clip" + note + "):\n" + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
SH = [
 (["0–4.5 s: FOREARM STAND: exactly as the start frame, upside down on her forearms, her body and both legs together straight and vertical, toes pointed to the ceiling; "
   "she holds it steady with tiny balancing movements and calm breathing.",
   "4.5–8.5 s: OPEN TO SPLIT: very slowly she lowers one straight leg forward over her head toward level, while the other leg bends at the knee and reaches back, "
   "opening into an upside-down split, hips stacked over her shoulders.",
   "8.5–10 s: she holds the inverted split steady, still balanced on her forearms in the final frame."],
  ", follow the attached reference video for timing and exact movement"),
 (["0–3.5 s: HOLD & BREATHE: continuing exactly from the start frame, she holds the upside-down split on her forearms, steady and calm, breathing slowly.",
   "3.5–5.5 s: she slowly brings both legs back together, straight and vertical, toes pointed to the ceiling.",
   "5.5–7.5 s: with control she lowers her legs one at a time down to the mat behind her, toes landing softly, then sets her knees down on the mat.",
   "7.5–10 s: she rests back into child's pose for a breath, then rises to sit upright on her heels, hands resting on her thighs, and smiles softly at the camera, proud and calm, until the final frame."],
  ""),
]
PR = [CHAR + SCENE + shots(*SH[0]) + REFV + TAIL, CHAR + SCENE + shots(*SH[1]) + TAIL]
REF = "mina-mat-ep04.png"  # chi mat: anh mau do la ao bra, tap nay doi ao ba lo so vin (bung bien dang khi lon nguoc)
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","ep04-khung-d1.png","",REF,"mau-d1-net.mp4",PR[0]],
        [2,"d2","video/d2.mp4","@cuoi:1","",REF,"",PR[1]]]
CUT = {1: ("0", "9.9")}  # stt -> (cat_tu, cat_den) sau khi xem clip
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
print("ok")
