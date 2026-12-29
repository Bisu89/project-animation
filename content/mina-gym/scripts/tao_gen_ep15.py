# EP15 Glute Kickback Machine: Mina lam lai reel goc/gym-goc-15.mp4 (fb-99, 26,3 s, quay sau lung). Doi goc may sang cheo truoc mat (khung GPT).
# d1 khung GPT + mau net 2,0-12,0 (che chu reel); d2 @cuoi:1 + mau net 16,3-26,3 (da tiep, buoc xuong, quay ra cuoi).
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep15-glute-kickback")
C = "pinkdot"
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, unchanged in every frame: her face identical to the close-up face reference photo "
 "(same eye shape, dark brown almond eyes, natural brows, same nose and lips, slim V-shaped jawline, never rounder, never becoming the woman of the reference video), "
 "small stud earrings, light makeup; long glossy black hair worn down. A dramatic, glamorous hourglass figure exactly as in the reference photos: a very large, full, round "
 "bust with tasteful covered cleavage, a very tiny waist, very wide hips, very full round lifted glutes, strong shapely legs. A fitted dusty pink camisole sports top with "
 "thin spaghetti straps and a small white polka-dot print, and matching high-waisted dusty pink seamless biker shorts, thick, matte, fully opaque fabric (not see-through, "
 "not shiny); white knee-high crew socks and white-and-grey running sneakers; ALWAYS a thin brown leather watch on her left wrist. No gloves.\n")
SCENE = ("SCENE: Exactly as the start frame: a large modern gym with a ceiling of bold diagonal coral pink, orange and royal blue stripes and round downlights, rows of black "
 "strength machines, dark rubber floor, a black standing glute kickback machine with a ridged metal foot platform, a padded roller arm and overhead handles. "
 "Nobody else in the gym, no other people anywhere.\n"
 "LIGHT: Exactly as the start frame; it does not change.\n"
 "CAMERA: Fixed phone on a tripod about 3 metres away at hip height exactly like the start frame: a pure SIDE view, perpendicular to her body, the machine on the left, she faces left in profile, her face visible in profile, her whole body always in frame, "
 "no zoom, the camera never moves, never goes low, never behind her.\n"
 "PROP: The machine is one solid object and stays in place. The padded roller stays pressed against the BACK of her right thigh just above the knee in EVERY frame: "
 "her right thigh pushes the roller arm straight back and up, the arm swings back WITH her thigh and returns with it. The leg never leaves the pad, never kicks free, "
 "never bends into a donkey kick with the foot up; the right knee stays only slightly bent. The roller never passes through her leg, never doubles or disappears. Her hands hold the overhead handles.\n")
TAIL = ("PHYSICS: Controlled reps about 1.5 seconds each; her left standing foot stays planted on the platform, never sliding; the working right leg pushes straight back and "
 "up behind her with the roller pad, then returns under her hip; back straight, core tight. Hair moves naturally. Fabric stays opaque. Five fingers on each hand. "
 "Body proportions never change.\n"
 "EXPRESSION: Focused, steady breathing, a soft closed-mouth smile toward the camera now and then, never a wide open laugh.\n"
 "RULES: Follow the attached reference video for timing and exact movement. The attached reference video is only a black-and-white line drawing of a DIFFERENT woman: "
 "copy ONLY her movement and timing, never her face, hair, clothes, gloves, the room, other people, any text, camera moves, cuts or transition effects, and never its "
 "rear camera angle. One continuous take. She keeps working the whole 10 seconds; she never stands idle or waits. From the first to the last frame she stays exactly "
 "the woman of the start frame and reference photos.\n"
 "STYLE: Photorealistic real smartphone gym footage, natural real-time speed, vertical 9:16, natural colours, slight grain, nothing glossy or CGI.\n"
 "AUDIO: Gym room tone, weight stack clinks, her breathing; no music, no speech.\n"
 "NEGATIVE: no facial drift or identity change, no rounder face, no change of hairstyle or outfit, no gloves, no other people, no low angle, no rear close-up, no camera "
 "behind her, no diagonal or front angle, no leg kicking free of the roller pad, no donkey kick, no roller pad passing through her leg, no see-through fabric, no body proportion change, no extra or malformed fingers, no extra limbs, no camera movement, "
 "no cuts, no slow motion, no jerky moves, no text, no watermark, no logo.")
def shots(l):
    return ("SHOTS (in this order, filling the whole clip; follow the attached reference video for timing and exact movement):\n"
            + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
D1 = shots([
 "Starting as in the start frame, she settles on the platform, grips the overhead handles and leans her upper body slightly forward with a straight back.",
 "Machine glute kickbacks with her right leg: with the back of her thigh she pushes the roller pad straight back and up behind her, the leg almost straight, squeezes her glutes at the top, then slowly brings the leg back under her hip.",
 "About five controlled reps, glancing at the camera with a small smile on one of them, still kicking back in the final frame.",
])
D2 = shots([
 "Continuing from the start frame, she does four more controlled right-leg kickbacks on the machine.",
 "She lowers her leg, lets go of the handles and stands up straight on the platform.",
 "She turns toward the camera, puts one hand on her hip and gives a proud soft closed-mouth smile, still moving slightly in the final frame.",
])
REF = f"mina-mat-chuan.png;mina-gym-{C}-truoc.png;mina-gym-{C}-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","ep15-khung-d1.png","",REF,"mau-d1-net.mp4",CHAR+SCENE+D1+TAIL],
        [2,"d2","video/d2.mp4","@cuoi:1","",REF,"mau-d2-net.mp4",CHAR+SCENE+D2+TAIL]]
CUT = {1: (0, 9.9)}
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
print("ok")
