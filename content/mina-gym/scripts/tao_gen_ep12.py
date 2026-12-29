# EP12 Cable Kickback: Mina lam lai reel goc/gym-goc-12.mp4 (fb-105, 11,3 s, quay nghieng). Bo nguoi thu hai + chu dua cua reel.
# d1 khung GPT + mau net 0-10 (che chu); d2 @cuoi:1 khong mau: them vai cu da + thao day + cuoi.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep12-cable-kickback")
C = "black"
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, unchanged in every frame: her face identical to the close-up face reference photo "
 "(slim V-shaped jawline, never rounder, never becoming the woman of the reference video), same dark brown almond eyes, natural brows, soft lips, small stud earrings, light makeup; "
 "long glossy black wavy hair worn down. Curvy hourglass figure: large full rounded bust, very small waist, wide rounded hips, full round lifted glutes, shapely legs. "
 "A black racerback sports bra top (fully opaque) and loose black lightweight running shorts with side slits over built-in liner shorts, high-waisted, fully opaque; "
 "white crew socks and white-and-grey running sneakers; a black padded ankle strap on her left ankle.\n")
SCENE = ("SCENE: Exactly as the start frame: a bright modern gym, a long glowing blue LED band along the wall and an orange stripe near the ceiling, a tall black cable "
 "machine, black racks, dark rubber floor. Nobody else in the gym, no other people anywhere.\n"
 "LIGHT: Exactly as the start frame; it does not change.\n"
 "CAMERA: Fixed phone on a tripod a few metres away at waist height exactly like the start frame (side view of her), her whole body always in frame, no zoom, "
 "the camera never moves, never goes low, never behind her.\n"
 "PROP: ONE thin black cable runs in a straight line from the low pulley of the machine to the ankle strap on her left ankle; it stays taut, never passes through her "
 "legs or body, never doubles or disappears. Her hands hold the machine frame.\n")
TAIL = ("PHYSICS: Controlled reps about 1.5 seconds each; standing leg slightly bent and planted, never sliding; the strapped leg kicks straight back and up, then returns. "
 "Hair moves naturally. Fabric stays opaque. Body proportions never change.\n"
 "EXPRESSION: Focused, steady breathing, a small confident smile at the top of each rep.\n"
 "RULES: One continuous take, no cuts, no transition effects. She keeps moving through the whole 10 seconds; she never stands idle or waits. Any attached reference video "
 "is only a black-and-white line drawing of a DIFFERENT woman: copy ONLY her movement and timing. Never copy her face, hair, braid, body, clothes, the room, other people "
 "or any text, and never its low rear camera angle. From the first to the last frame she stays exactly the woman of the start frame and reference photos.\n"
 "STYLE: Photorealistic real smartphone gym footage, natural real-time speed, vertical 9:16, natural colours, slight grain.\n"
 "AUDIO: Gym room tone, the cable whirring, weight stack clinks, her breathing; no music, no speech.\n"
 "NEGATIVE: no cable passing through her body, no second cable, no other people, no low angle, no rear close-up, no facial drift or identity change, no braid, no change of hairstyle or outfit, no see-through fabric, "
 "no body proportion change, no extra or malformed fingers, hands keep five fingers, no extra limbs, no second person, no camera movement, "
 "no slow motion, no jerky moves, no text, no watermark, no logo.")
def shots(l):
    return ("SHOTS (in this order, filling the whole clip; if a reference video is attached, follow it for timing and movement):\n"
            + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
D1 = shots([
 "Starting as in the start frame, she smiles at the camera, then faces the machine, leans forward slightly holding the frame with straight arms.",
 "Cable glute kickbacks: she kicks her strapped left leg straight back and up behind her, squeezing her glutes at the top, then brings it back under her hip. About six controlled reps, still moving in the final frame.",
])
D2 = shots([
 "Continuing from the start frame, she does two more cable kickbacks with her strapped left leg.",
 "She lets go of the machine, bends to unclip the ankle strap, stands up, turns toward the camera, puts a hand on her hip and gives a proud playful smile, still moving in the final frame.",
])
REF = f"mina-mat-chuan.png;mina-gym-{C}run-truoc.png;mina-gym-{C}run-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","ep12-khung-d1.png","",REF,"mau-d1-net.mp4",CHAR+SCENE+D1+TAIL],
        [2,"d2","video/d2.mp4","@cuoi:1","",REF,"",CHAR+SCENE+D2+TAIL]]
CUT = {1: (0, 9.9)}
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
print("ok")
