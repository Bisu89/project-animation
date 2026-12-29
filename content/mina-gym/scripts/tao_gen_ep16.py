# EP16 Incline Walk: Mina lam lai reel goc/gym-goc-16.mp4 (fb-157, 20,7 s, di bo may chay doc). Doi goc may sang cheo 3/4 truoc ngang nguc.
# Do A creambd (croptop quay kem ho ron + quan ong rong vai mong be, lot kin). KHONG video mau (mau quay thap sau lung).
# Lan 2 (chu du an: goc truoc "ko focus duoc v3", giu canh cu de ket hop): goc 3/4 SAU LUNG ngang hong, mo dau dung xoac tren 2 thanh may.
# Clip goc truoc cu o video/goc-truoc/. d1 khung GPT; d2 @cuoi:1.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep16-incline-walk")
C = "creambd"
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, unchanged in every frame: her face identical to the close-up face reference photo "
 "(same eye shape, dark brown almond eyes, natural brows, same nose and lips, slim V-shaped jawline, never rounder), small stud earrings, light makeup; glossy black hair "
 "in a sleek high ponytail with a cream scrunchie. A dramatic, glamorous hourglass figure exactly as in the reference photos: a very large, full, round bust, a very "
 "tiny waist, very wide hips, very full round lifted glutes, strong shapely legs. A soft cream strapless ribbed bandeau crop top (no straps, no sleeves, bare shoulders, "
 "bare slim midriff), fully covering, it never slips; high-waisted light oatmeal beige lightweight flowy wide-leg trousers with a full opaque lining (never see-through), "
 "matte; clean white chunky sneakers; ALWAYS a thin brown leather watch on her left wrist. No glasses.\n")
SCENE = ("SCENE: Exactly as the start frame: a modern gym, a row of black treadmills in front of tall floor-to-ceiling windows with green trees outside, dark ceiling with "
 "square panel lights, dark floor. Nobody else in the gym, no other people anywhere.\n"
 "LIGHT: Exactly as the start frame; it does not change.\n"
 "CAMERA: Fixed phone on a tripod BEHIND her and to one side, about 3 metres away at hip height, exactly like the start frame (three-quarter rear view: "
 "her back, hips and flowing trouser legs, her face visible whenever she looks back over her shoulder). Her whole body always in frame, no zoom, the camera never "
 "moves, never goes low, never moves closer.\n"
 "PROP: ONE treadmill, set to a gentle, realistic incline like a real commercial gym treadmill: the deck only slightly raised at the front (about 8 to 10 degrees), the belt almost flat, never a steep ramp. The belt runs steadily backward under her feet; once on the belt she walks FORWARD toward the console (away from the camera) and stays in the "
 "same spot on the belt, never walks off it, never turns around. The machine never changes shape or position. Its screen shows no readable text.\n")
TAIL = ("PHYSICS: Natural brisk uphill walking at real speed, about two steps per second, heel to toe, slight forward lean, arms swinging in opposition to the legs; feet "
 "always land on the moving belt. Her wide trouser legs sway and ripple softly with each step. Ponytail swings. Body proportions never change. Five fingers on each hand.\n"
 "EXPRESSION: Relaxed and confident, a soft closed-mouth smile, never a wide open laugh.\n"
 "RULES: One continuous take, no cuts, no transition effects. She keeps walking for the whole 10 seconds; she never stops or stands still. From the first to the last "
 "frame she stays exactly the woman of the start frame and reference photos.\n"
 "STYLE: Photorealistic real smartphone gym footage, natural real-time speed, vertical 9:16, natural colours, slight grain, nothing glossy or CGI.\n"
 "AUDIO: Treadmill motor hum and footsteps on the belt, gym room tone; no music, no speech.\n"
 "NEGATIVE: no facial drift or identity change, no rounder face, no change of hairstyle or outfit, no straps or sleeves appearing, no top slipping, no see-through fabric, "
 "no steep ramp, no walking backward, no turning around to face the camera, no rear close-up, no stepping off the treadmill, no other people, no low angle, no camera movement, no cuts, no slow motion, no moonwalk or sliding feet, "
 "no extra or malformed fingers, no extra limbs, no text, no watermark, no logo.")
def shots(l):
    return ("SHOTS (in this order, filling the whole clip):\n" + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
D1 = shots([
 "Starting as in the start frame, she stands straddling the belt with one foot on each side rail, hands on the console, looking back over her shoulder with a soft smile; the belt starts moving slowly under her.",
 "She steps down onto the moving belt one foot after the other and starts walking uphill toward the console, hands still lightly on the handlebar.",
 "She lets go and walks with both arms swinging naturally, hips swaying with each step, her wide trouser legs flowing, still walking in the final frame.",
])
D2 = shots([
 "Continuing from the start frame, she keeps walking uphill with both arms swinging, ponytail swinging, hips swaying, trousers flowing.",
 "Still walking, she looks back over her shoulder toward the camera with a soft confident closed-mouth smile, then faces forward again.",
 "She keeps walking steadily, still walking in the final frame.",
])
REF = f"mina-mat-chuan.png;mina-gym-{C}-truoc.png;mina-gym-{C}-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","ep16-khung-d1.png","",REF,"",CHAR+SCENE+D1+TAIL],
        [2,"d2","video/d2.mp4","@cuoi:1","",REF,"",CHAR+SCENE+D2+TAIL]]
CUT = {1: (0, 9.9)}
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
print("ok")
