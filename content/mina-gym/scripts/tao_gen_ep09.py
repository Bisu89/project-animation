# EP09 Cable Legs: Mina lam lai reel goc/gym-goc-09.mp4 (fb-83, 29,7 s, 5 bai may cap). 3 clip noi @cuoi, mau net min (che chu + logo).
# d1 khung GPT + mau 0,6-10,6 (pose, goblet squat, B-stance RDL); d2 @cuoi:1 + mau 12-22 (step-ups, sumo); d3 @cuoi:2 + mau 23,15-26,6 (kickbacks) + pose.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep09-cable-legs")
C = "teal"
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, unchanged in every frame: her face identical to the close-up face reference photo "
 "(slim V-shaped jawline, never rounder, never becoming the woman of the reference video), same dark brown almond eyes, natural brows, soft lips, small stud earrings, light makeup; "
 "long glossy black wavy hair worn down. Curvy hourglass figure: large full rounded bust, very small waist, wide rounded hips, full round lifted glutes, shapely legs; "
 "shapely toned arms and legs. An oversized cropped deep teal-green fleece pullover hoodie (thick, opaque) ending above her waist; high-waisted light grey seamless "
 "matte biker shorts, thick and fully opaque; white crew socks and white chunky sneakers.\n")
SCENE = ("SCENE: Exactly as the start frame: a big dark warehouse gym at night, polished dark concrete floor, a black wall with an abstract orange and cream brush-stroke mural "
 "(no letters, no logo), mirrors, dumbbell racks and bright work lights behind. Nobody else.\n"
 "LIGHT: Exactly as the start frame; it does not change.\n"
 "CAMERA: Fixed phone on a tripod a few metres away at waist height exactly like the start frame, her whole body always in frame, no zoom, the camera never moves.\n"
 "PROP: ONE grey single-column cable machine with ONE black steel cable and the attachment named in each shot; the cable always runs in a straight line from the low pulley "
 "to her hands or ankle, never through her body, never doubles or disappears. One black flat bench for the step-ups.\n")
TAIL = ("PHYSICS: Controlled reps about 2 seconds each; flat back when she hinges; knees track over toes; feet planted, never sliding or teleporting; the cable stays taut "
 "and straight. Hair and hoodie move naturally. Fabric stays opaque. Body proportions never change.\n"
 "EXPRESSION: Focused, steady breathing, a small confident smile between moves.\n"
 "RULES: One continuous take, no cuts, no transition effects. She keeps moving through the whole 10 seconds; she never stands idle or waits. The attached reference video "
 "is only a black-and-white line drawing of a DIFFERENT woman: copy ONLY her movement and timing. Never copy her face, hair, body, clothes, the room, other people, the logo "
 "or any text. From the first to the last frame she stays exactly the woman of the start frame and reference photos.\n"
 "STYLE: Photorealistic real smartphone gym footage, natural real-time speed, vertical 9:16, natural colours, slight grain.\n"
 "AUDIO: Gym room tone, the cable whirring, weight stack clinks, her breathing; no music, no speech.\n"
 "NEGATIVE: no cable passing through her body, no second cable, no facial drift or identity change, no change of hairstyle or outfit, "
 "no see-through fabric, no body proportion change, no extra or malformed fingers, hands keep five fingers, no extra limbs, no second person, no camera movement, "
 "no slow motion, no jerky moves, no text, no letters on the wall, no watermark, no logo.")
def shots(l):
    return ("SHOTS (in this order, filling the whole clip, follow the attached reference video for timing and movement):\n"
            + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
D1 = shots([
 "Starting as in the start frame, she smiles at the camera, lets go of the hood strings and turns to the cable machine.",
 "Goblet squat: holding the single D-handle from the low pulley with both hands at her chest, facing the machine, she squats down deep and stands up. Three reps.",
 "B-stance RDL: holding the handle in one hand, one foot slightly behind on its toes, she hinges at the hips with a flat back, lowering the handle along her front leg, and stands up. Two reps, still moving in the final frame.",
])
D2 = shots([
 "Continuing from the start frame, holding the cable handle, she steps up onto the flat bench in front of the machine with one foot, drives up to stand on the bench, and steps back down. Three reps.",
 "Sumo squat: she stands wide with toes turned out, holding the handle with both hands between her legs, squats down deep and rises, squeezing her glutes. Three reps, still moving in the final frame.",
])
D3 = shots([
 "Continuing from the start frame, with a padded ankle strap from the low pulley on one ankle, holding the machine frame with both hands and leaning forward slightly, she kicks that leg straight back and up, squeezing her glutes, then returns. Four reps.",
 "She unclips the strap, stands up, turns to the camera, puts a hand on her hip and gives a proud sweet smile over her shoulder, still moving in the final frame.",
])
REF = f"mina-mat-chuan.png;mina-gym-{C}hd-truoc.png;mina-gym-{C}hd-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","ep09-khung-d1.png","",REF,"mau-d1-net.mp4",CHAR+SCENE+D1+TAIL],
        [2,"d2","video/d2.mp4","@cuoi:1","",REF,"mau-d2-net.mp4",CHAR+SCENE+D2+TAIL],
        [3,"d3","video/d3.mp4","@cuoi:2","",REF,"mau-d3-net.mp4",CHAR+SCENE+D3+TAIL]]
CUT = {1: (0, 9.9), 2: (0, 9.9)}
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
print("ok")
