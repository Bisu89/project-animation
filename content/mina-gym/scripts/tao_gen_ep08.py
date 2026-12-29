# EP08 Back Day: Mina lam lai reel goc/gym-goc-08.mp4 (fb-70, 23,9 s). 4 clip, moi clip khung GPT rieng + mau net min. Do B (jumpsuit den). Mina KHONG co bap.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep08-back-day")
C = "black"
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, unchanged in every frame: her face identical to the close-up face reference photo "
 "(slim V-shaped jawline, never rounder, never becoming the woman of the reference video), same dark brown almond eyes, natural brows, soft lips, small stud earrings, light makeup; "
 "very long straight black hair in a high sleek ponytail. Curvy hourglass figure: large full rounded bust, very small waist, wide rounded hips, full round lifted glutes. "
 "Soft feminine slender arms, shoulders and back with smooth skin, lightly toned, NOT muscular, no visible muscle definition. A matte black seamless sleeveless one-piece gym jumpsuit "
 "with full-length leggings and an open back with thin straps crossing in an X, thick and fully opaque; fluffy brown knitted leg warmers over white chunky sneakers.\n")
GYM = ("SCENE: Exactly as the start frame: a big real industrial gym, dark ceiling with exposed silver ducts and warm round pendant lights, black machines and cable towers, rubber floor, "
 "wood-framed mirrors, large windows. No brand names or logos, nobody else in the gym.\n")
LOCK = ("SCENE: Exactly as the start frame: a gym locker room with tall light wood-grain lockers and a light tiled floor. No brand names, no text, nobody else.\n")
CAM = ("LIGHT: Exactly as the start frame; it does not change.\n"
 "CAMERA: Fixed phone on a tripod behind her at waist height exactly like the start frame, her whole body always in frame, no zoom, the camera never moves.\n")
TAIL = ("PHYSICS: Controlled real gym reps, about 2 seconds each; straight back, shoulders down; feet planted, never sliding or teleporting; ponytail swings naturally. "
 "Fabric stays smooth and opaque. Body proportions never change, her back and arms stay soft and smooth, never muscular.\n"
 "EXPRESSION: Calm and focused, a small confident smile when she glances back.\n"
 "RULES: One continuous take, no cuts, no transition effects. She keeps moving through the whole 10 seconds; she never stands idle or waits. The attached reference video "
 "is only a black-and-white line drawing of a DIFFERENT woman: copy ONLY her movement and timing. Never copy her face, hair, muscles, clothes, the room, other people, "
 "camera moves or any text. From the first to the last frame she stays exactly the woman of the start frame and reference photos.\n"
 "STYLE: Photorealistic real smartphone gym footage, natural real-time speed, vertical 9:16, natural colours, slight grain.\n"
 "AUDIO: Gym room tone, cable and weight-stack clinks, her steady breathing; no music, no speech.\n"
 "NEGATIVE: no muscular or ripped body, no visible back or arm muscle definition, no facial drift or identity change, no change of hairstyle or outfit, no see-through fabric, "
 "no body proportion change, no extra or malformed fingers, hands keep five fingers, no extra limbs, no second person, no camera movement, no slow motion, no jerky moves, "
 "no text, no watermark, no logo.")
def shots(l):
    return ("SHOTS (in this order, filling the whole clip, follow the attached reference video for timing and movement):\n"
            + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
J = "PROP: Exactly the equipment of the start frame; handles and bars stay rigid, never multiply or disappear.\n"
D1 = LOCK + CAM + ("PROP: One small black shoulder bag and one white water bottle; they never multiply.\n") + shots([
 "Starting as in the start frame, she opens the locker door wider, takes the bag off her shoulder and puts it inside.",
 "She takes a white water bottle from the locker, drinks a sip, and puts it back.",
 "She zips the black cropped jacket off her shoulders a little, closes the locker door, and turns to look back over her shoulder at the camera with a sweet smile, still moving in the final frame.",
])
D2 = GYM + CAM + J + shots([
 "Starting as in the start frame, seated with her back to the camera, she presses both handles straight up overhead and lowers them back to shoulder height with control. Three smooth reps.",
 "After the last rep she rests the handles, rolls her shoulders and turns her head to glance back over her shoulder at the camera with a small confident smile, still moving in the final frame.",
])
D3 = GYM + CAM + J + shots([
 "Starting as in the start frame, sitting tall on the bench, she pulls the V-handle to her lower ribs, squeezing her shoulder blades together, then extends her arms forward with control. Three smooth reps.",
 "She keeps her chest up and her back straight on every rep; on the last rep she holds the squeeze for a second, then slowly extends, still moving in the final frame.",
])
D4 = GYM + CAM + J + shots([
 "Starting as in the start frame, she grips the pull-up bar and does two slow controlled pull-ups, chin over the bar, legs slightly bent and crossed, then lowers to the floor.",
 "She kneels on the floor facing the cable tower, takes the rope handle overhead with both hands and pulls it down in front of her face to her upper chest, elbows wide, then lets it rise with control. Two reps, still moving in the final frame.",
])
REF = f"mina-mat-chuan.png;mina-gym-{C}js-truoc.png;mina-gym-{C}js-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[i, f"d{i}", f"video/d{i}.mp4", f"ep08-khung-d{i}.png", "", REF, f"mau-d{i}-net.mp4", CHAR + p + TAIL] for i, p in enumerate([D1, D2, D3, D4], 1)]
CUT = {}
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
print("ok")
