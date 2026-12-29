# EP20 Full Body 2: Mina lam lai reel goc/gym-goc-20.mp4 (fb-170, 60,4 s, 7 bai). Do navycb (bra navy day cheo lung + biker navy), toc duoi ngua cao.
# d1 khung GPT (hook tao dang 3/4 truoc nhin camera -> squat chan truoc sau), d2 @cuoi:1 Smith squat, d3 @cuoi:2 Smith shoulder press dung,
# d4 khung GPT bench press Smith (3/4 tu phia chan), d5 khung GPT cable row (ngang), d6 khung GPT bench crunch, d7 khung GPT sit-up + day ta don.
# Luat series 2026-12-29: quay sau lung / nghieng thi KHONG quay dau lai nhin camera. Chi hook d1 nhin camera.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep20-full-body-2")
C = "navycb"
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, unchanged in every frame: her face identical to the close-up face reference photo "
 "(same eye shape, dark brown almond eyes, natural brows, same nose and lips, slim V-shaped jawline, never rounder), small stud earrings, light makeup; long glossy black "
 "hair in a high sleek ponytail. A dramatic, glamorous hourglass figure exactly as in the reference photos: a very large, full, round bust with tasteful covered cleavage, "
 "a very tiny waist, very wide hips, very full round lifted glutes, strong shapely legs. A deep navy blue sports bra with thin criss-cross back straps and matching "
 "high-waisted navy biker shorts, thick, matte, fully opaque (not see-through, not shiny); white ankle socks and cream white sneakers. No glasses, no watch, no earphones.\n")
SCENE = ("SCENE: Exactly as the start frame: a big bright modern gym in daytime, floor-to-ceiling windows with a city view, wood-slat ceiling with linear lights, black "
 "machines, dark rubber floor. Nobody else, no other people anywhere.\nLIGHT: Exactly as the start frame; it does not change.\n"
 "CAMERA: Fixed phone on a tripod exactly where the start frame was taken, her whole body and the equipment always in frame, no zoom, the camera never moves, never "
 "goes low, never moves closer.\n")
SMITH = ("PROP: ONE black Smith machine; its ONE straight steel bar with the same black plates on both ends is locked in the two vertical rails and only slides straight up "
 "and down along them. It never bends, splits, duplicates, disappears or passes through her body.\n")
TAIL = ("PHYSICS: Controlled real-speed reps, about one rep every 1.5-2 seconds, hands keep five fingers wrapped on the equipment, feet stay planted, joints bend "
 "naturally. Body proportions never change.\n"
 "EXPRESSION: Focused and confident, calm closed mouth, never a wide open laugh.\n"
 "RULES: One continuous take, no cuts, no transition effects. She never stands idle or waits beyond what the shots say. She keeps looking where the exercise needs; "
 "she NEVER turns her head back toward the camera. From the first to the last frame she stays exactly the woman of the start frame and reference photos.\n"
 "STYLE: Photorealistic real smartphone gym footage in daylight, natural real-time speed, vertical 9:16, slight grain, nothing glossy or CGI.\n"
 "AUDIO: Gym equipment sounds and room tone; no music, no speech.\n"
 "NEGATIVE: no facial drift or identity change, no rounder face, no looking back at the camera, no change of hairstyle or outfit, no see-through fabric, no props "
 "through the body, no bent or extra bar, no other people, no low angle, no camera movement, no close-up of her hips or chest, no cuts, no slow motion, no extra or "
 "malformed fingers, no extra limbs, no text, no watermark, no logo.")
MAU = ("REFERENCE VIDEO: The attached reference video is only a black-and-white line drawing of a DIFFERENT woman: copy ONLY her movement and timing, never her face, "
 "hair, clothes, the room, the people in the background, any text, the camera angle, camera moves, cuts or transition effects.\n")
def shots(l, mau=False):
    head = "SHOTS (in this order, filling the whole clip" + ("; follow the attached reference video for timing and exact movement" if mau else "") + "):\n"
    return head + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n"
D1 = SMITH + shots([
 "For the first three seconds, as in the start frame, she poses for the camera: hand on the racked bar, she sways her hips into a confident S-curve, smooths her ponytail and gives the camera one soft confident smile.",
 "She steps under the bar, sets it across her upper back holding it with both hands, unhooks it and steps into a staggered stance, one foot forward and one foot back.",
 "Staggered-stance Smith squats: she bends both knees and lowers straight down, then drives back up, smooth reps, looking straight ahead, still squatting in the final frame.",
])
D2 = SMITH + shots([
 "Continuing from the start frame, she steps her feet together under the bar, then out to shoulder width with toes slightly turned out, bar across her upper back.",
 "Smith machine squats: she sits her hips back and down until her thighs are about parallel, knees tracking over her toes, then stands back up, steady reps, looking straight ahead, still squatting in the final frame.",
], True) + MAU
D3 = SMITH + shots([
 "Continuing from the start frame, she racks the bar at shoulder height, ducks out and stands facing the bar, hands gripping it just wider than her shoulders at chin height.",
 "Standing Smith shoulder press: she presses the bar straight up overhead until her arms are straight, then lowers it back to chin height, steady reps, looking straight ahead, still pressing in the final frame.",
], True) + MAU
D4 = SMITH + shots([
 "As in the start frame, she lies flat on the bench inside the Smith machine with the bar above her mid-chest.",
 "Smith bench press: she lowers the bar slowly to her mid-chest and presses it straight back up until her arms are straight, steady reps, her eyes on the bar, still pressing in the final frame.",
], True) + MAU
D5 = ("PROP: ONE seated cable row machine with ONE V-handle on ONE cable; the cable stays straight and attached, never duplicates or disappears.\n") + shots([
 "As in the start frame, she sits upright with her feet on the foot plates, holding the V-handle with both hands.",
 "Seated cable row: she pulls the handle to her waist, squeezing her shoulder blades together with a tall chest, then lets her arms extend forward again under control, steady reps, looking straight ahead at the machine, still rowing in the final frame.",
])
D6 = ("PROP: ONE black decline sit-up bench with leg pads; it never changes shape or moves.\n") + shots([
 "As in the start frame, her feet are hooked under the leg pads and her fingertips are lightly behind her ears.",
 "Bench crunches: she curls her upper body up halfway, breathing out, then lowers back under control, steady reps, her eyes looking forward toward her knees, still crunching in the final frame.",
], True) + MAU
D7 = ("PROP: ONE black dumbbell held with both hands; it never duplicates, bends or disappears.\n") + shots([
 "As in the start frame, she sits on the mat with legs straight out, the dumbbell pressed overhead.",
 "Sit-up to overhead press: she lowers the dumbbell to her chest and rolls back down to lie on the mat, then sits all the way back up and presses the dumbbell straight overhead again, steady reps, still moving in the final frame.",
], True) + MAU
REF = f"mina-mat-chuan.png;mina-gym-{C}-truoc.png;mina-gym-{C}-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","ep20-khung-d1.png","",REF,"",CHAR+SCENE+D1+TAIL],
        [2,"d2","video/d2.mp4","@cuoi:1","",REF,"mau-d2-net.mp4",CHAR+SCENE+D2+TAIL],
        [3,"d3","video/d3.mp4","@cuoi:2","",REF,"mau-d3-net.mp4",CHAR+SCENE+D3+TAIL],
        [4,"d4","video/d4.mp4","ep20-khung-d4.png","",REF,"mau-d4-net.mp4",CHAR+SCENE+D4+TAIL],
        [5,"d5","video/d5.mp4","ep20-khung-d5.png","",REF,"",CHAR+SCENE+D5+TAIL],
        [6,"d6","video/d6.mp4","ep20-khung-d6.png","",REF,"mau-d6-net.mp4",CHAR+SCENE+D6+TAIL],
        [7,"d7","video/d7.mp4","ep20-khung-d7.png","",REF,"mau-d7-net.mp4",CHAR+SCENE+D7+TAIL]]
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows: w.writerow(x + [""] * (len(cols) - len(x)))
print("ok")
