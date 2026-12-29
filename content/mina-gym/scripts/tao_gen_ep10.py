# EP10 Hip Mobility: Mina lam lai reel goc/gym-goc-10.mp4 (fb-88, 15 s, gian hong voi ghe dai). 2 clip noi @cuoi, mau net min (che chu).
# d1 khung GPT + mau 0-10 (lunge tren ghe -> buoc len ghe nang goi; doi goc sau lung: tay sau dau, day hong sang ngang); d2 @cuoi:1 + mau 10-15 (xoay hong tay chong hong) + dang ket.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep10-hip-mobility")
C = "sage"
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, unchanged in every frame: her face identical to the close-up face reference photo "
 "(slim V-shaped jawline, never rounder, never becoming the woman of the reference video), same dark brown almond eyes, natural brows, soft lips, small stud earrings, light makeup; "
 "long glossy black wavy hair worn down. Curvy hourglass figure: large full rounded bust, very small waist, wide rounded hips, full round lifted glutes, shapely legs. "
 "A fitted white ribbed long-sleeve crop top (opaque) ending above her waist; high-waisted soft sage-green seamless matte full-length leggings with a scrunch-butt seam, "
 "thick and fully opaque; white ankle socks, no shoes.\n")
SCENE = ("SCENE: Exactly as the start frame: a minimalist modern apartment corner, smooth warm-white walls with a soft wall-light glow, a long low dark-grey bench along the wall, "
 "a dark grey sofa at the left edge, a dark grey floor mat on light tiles. Nobody else.\n"
 "LIGHT: Exactly as the start frame; it does not change.\n"
 "CAMERA: Fixed phone on a tripod a few metres away at waist height exactly like the start frame (wide shot), her whole body always in frame, no zoom, the camera never moves.\n"
 "PROP: The same long low bench, always in the same place, solid; her foot rests ON the bench top, never sinks into it; nothing appears or disappears.\n")
TAIL = ("PHYSICS: Slow controlled mobility reps about 2 seconds each; feet planted, never sliding or teleporting; when a foot is on the bench it stays on top of it. "
 "Hair moves naturally. Fabric stays opaque. Body proportions never change.\n"
 "EXPRESSION: Calm and focused, steady breathing, a small sweet smile.\n"
 "RULES: One continuous take, no cuts, no transition effects. She keeps moving through the whole 10 seconds; she never stands idle or waits. The attached reference video "
 "is only a black-and-white line drawing of a DIFFERENT woman: copy ONLY her movement and timing. Never copy her face, hair, braid, body, clothes, the room, other people "
 "or any text. From the first to the last frame she stays exactly the woman of the start frame and reference photos.\n"
 "STYLE: Photorealistic real smartphone home workout footage, natural real-time speed, vertical 9:16, natural colours, slight grain.\n"
 "AUDIO: Quiet room tone, soft footsteps, her breathing; no music, no speech.\n"
 "NEGATIVE: no foot passing through the bench, no facial drift or identity change, no braid, no change of hairstyle or outfit, no see-through fabric, "
 "no body proportion change, no extra or malformed fingers, hands keep five fingers, no extra limbs, no second person, no camera movement, "
 "no slow motion, no jerky moves, no text, no watermark, no logo.")
def shots(l):
    return ("SHOTS (in this order, filling the whole clip, follow the attached reference video for timing and movement):\n"
            + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
D1 = shots([
 "Starting as in the start frame, one hand on the wall, she sinks into a deep lunge with her front foot on the bench and her back leg straight behind her on the floor, stretching the front of her hip.",
 "She drives up onto the bench, standing on it with one leg and lifting the other knee high, then steps back down into the lunge. Two slow reps.",
 "She turns her back to the camera, laces her hands behind her head, places one foot sideways on the bench with that leg straight, and shifts her hips side to side toward the bench, bending the bench knee, stretching the inner thigh. Two reps, still moving in the final frame.",
])
D2 = shots([
 "Starting as in the start frame, turned three-quarters toward the camera with both hands on her hips and one foot resting on the bench to her side, she bends the bench knee and leans her hips gently toward the bench, then returns, opening her hips. Three slow reps.",
 "She steps down from the bench, faces the camera, puts a hand on her hip and gives a proud sweet smile, still moving in the final frame.",
])
REF = f"mina-mat-chuan.png;mina-gym-{C}ls-truoc.png;mina-gym-{C}ls-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","ep10-khung-d1.png","",REF,"mau-d1-net.mp4",CHAR+SCENE+D1+TAIL],
        [2,"d2","video/d2.mp4","ep10-khung-d2.png","",REF,"mau-d2-net.mp4",CHAR+SCENE+D2+TAIL]]
CUT = {1: (0, 9.9)}
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
print("ok")
