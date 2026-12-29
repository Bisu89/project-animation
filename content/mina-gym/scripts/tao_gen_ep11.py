# EP11 Dumbbell RDL: Mina lam lai reel goc/gym-goc-11.mp4 (fb-103, 18,6 s). Bo 8,5 s dung tao dang cua reel.
# d1 khung GPT (nghieng 3/4 truoc, may ngang hong) + mau net 8,55-18,55 (RDL); d2 @cuoi:1 khong mau: them RDL + dat ta + cuoi.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep11-rdl")
C = "latte"
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, unchanged in every frame: her face identical to the close-up face reference photo "
 "(slim V-shaped jawline, never rounder, never becoming the woman of the reference video), same dark brown almond eyes, natural brows, soft lips, small stud earrings, light makeup; "
 "long glossy black wavy hair worn down. Curvy hourglass figure: large full rounded bust, very small waist, wide rounded hips, full round lifted glutes, shapely legs. "
 "A matching soft latte-beige seamless ribbed set: scoop-neck sports bra top with wide straps (fully opaque) and high-waisted matte biker shorts, mid-thigh length, "
 "thick and fully opaque; white crew socks and white low-top training sneakers.\n")
SCENE = ("SCENE: Exactly as the start frame: a modern bright gym, black Smith machine and racks behind her, white ceiling with round downlights and a black ceiling fan, "
 "mirrors, dark rubber floor. Nobody else.\n"
 "LIGHT: Exactly as the start frame; it does not change.\n"
 "CAMERA: Fixed phone on a tripod a few metres away at waist height exactly like the start frame (wide shot, three-quarter front-side view of her), her whole body always "
 "in frame, no zoom, the camera never moves, never goes low, never behind her.\n"
 "PROP: Exactly two hex dumbbells, one in each hand, solid and rigid, same size the whole time; they stay in her hands and never pass through her legs.\n")
TAIL = ("PHYSICS: Slow controlled reps about 2.5 seconds each; flat back, slight knee bend, hips push back; feet planted, never sliding or teleporting. "
 "Hair moves naturally. Fabric stays opaque. Body proportions never change.\n"
 "EXPRESSION: Focused, steady breathing, a small confident smile at the top of each rep.\n"
 "RULES: One continuous take, no cuts, no transition effects. She keeps moving through the whole 10 seconds; she never stands idle or waits. Any attached reference video "
 "is only a black-and-white line drawing of a DIFFERENT woman: copy ONLY her movement and timing. Never copy her face, hair, braid, body, clothes, the room, other people "
 "or any text, and never its low rear camera angle. From the first to the last frame she stays exactly the woman of the start frame and reference photos.\n"
 "STYLE: Photorealistic real smartphone gym footage, natural real-time speed, vertical 9:16, natural colours, slight grain.\n"
 "AUDIO: Gym room tone, soft clink of dumbbells, her breathing; no music, no speech.\n"
 "NEGATIVE: no dumbbell passing through her body, no extra dumbbells, no low angle, no rear close-up, no facial drift or identity change, no braid, no change of hairstyle or outfit, no see-through fabric, "
 "no body proportion change, no extra or malformed fingers, hands keep five fingers, no extra limbs, no second person, no camera movement, "
 "no slow motion, no jerky moves, no text, no watermark, no logo.")
def shots(l):
    return ("SHOTS (in this order, filling the whole clip; if a reference video is attached, follow it for timing and movement):\n"
            + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
D1 = shots([
 "Starting as in the start frame, she smiles at the camera, then sets her feet and begins dumbbell Romanian deadlifts: soft knees, flat back, she pushes her hips back and lowers the dumbbells along the front of her legs to just below her knees, then drives her hips forward and stands tall, squeezing her glutes.",
 "She keeps going with slow controlled reps, about four reps in total, still moving in the final frame.",
])
D2 = shots([
 "Continuing from the start frame, she does two more slow dumbbell Romanian deadlifts with a flat back, hips pushing back and standing tall.",
 "She sets both dumbbells down on the floor beside her feet, stands up, turns toward the camera, puts a hand on her hip and gives a proud sweet smile, still moving in the final frame.",
])
REF = f"mina-mat-chuan.png;mina-gym-{C}set-truoc.png;mina-gym-{C}set-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","ep11-khung-d1.png","",REF,"mau-d1-net.mp4",CHAR+SCENE+D1+TAIL],
        [2,"d2","video/d2.mp4","@cuoi:1","",REF,"",CHAR+SCENE+D2+TAIL]]
CUT = {1: (0, 9.9)}
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
print("ok")
