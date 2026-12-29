# EP07 Leg Day: Mina lam lai reel goc/gym-goc-07.mp4 (fb-62, 13,1 s, 5 canh). 2 clip, moi clip khung GPT rieng:
# d1 ep07-khung-d1.png + mau-d1-net.mp4 (tao dang 0-1,6 + Bulgarian split squat 4,7-7,4 x2); d2 ep07-khung-d2.png + mau-d2-net.mp4 (RDL 7,6-11,3 x2). Do A babyblue.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep07-leg-day")
MAU = "babyblue"
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, unchanged in every frame: her face identical to the close-up face reference photo "
 "(slim V-shaped jawline, never rounder, never becoming the woman of the reference video), same dark brown almond eyes, natural brows, soft lips, small stud earrings, "
 "light makeup; long straight black hair worn loose past her shoulders. Curvy hourglass figure, a large full rounded bust, very small waist, wide rounded hips, "
 "full round lifted glutes, strong shapely legs. An oversized soft white cotton T-shirt with short dropped sleeves and one red-and-blue hand-drawn smiling star print on the front, "
 "front hem loosely tucked at one side; high-waisted baby-blue seamless matte biker shorts, thick and fully opaque; white crew socks and white canvas low-top sneakers.\n")
SCENE = ("SCENE: Exactly as the start frame: a real modern city gym on a high floor, floor-to-ceiling windows with soft daylight and city buildings outside, dark ceiling "
 "with LED strip lights, black power racks with green bumper plates, dark rubber floor tiles, cardio machines in the background. No brand names or logos, nobody else.\n"
 "LIGHT: Soft natural daylight from the windows exactly as the start frame; it does not change.\n"
 "CAMERA: Fixed phone on a tripod a few metres away at waist height, exactly like the start frame, her whole body always in frame, no zoom-in, no close-up, the camera never moves.\n")
P1 = ("PROP: One black flat weight bench and TWO identical black hex dumbbells (one in each hand once she picks them up); they never multiply, change size or disappear.\n")
P2 = ("PROP: ONE steel Olympic barbell with ONE large green bumper plate on each end, lying on the floor at the start. A single rigid bar: always straight, same length, "
 "same two plates; it never bends, duplicates or disappears, it only moves with both her hands and stays in front of her legs.\n")
TAIL = ("PHYSICS: Moderate weight lifted with control, about 2 seconds per rep; flat back and neutral neck when she hinges; front knee tracks over the toes; "
 "the back foot rests on the bench laces-down and stays there during the split squats; feet planted, never sliding or teleporting. Hair and T-shirt move naturally with her body; "
 "fabric stays opaque. Body proportions never change.\n"
 "EXPRESSION: Focused, steady breathing, a hint of effort at the bottom of each rep, a small proud smile at the end.\n"
 "RULES: One continuous take, no cuts, no transition effects. She keeps moving through the whole 10 seconds; she never stands idle or waits. The attached reference video "
 "is only a black-and-white line drawing of a DIFFERENT woman: copy ONLY her movement and timing. Never copy her face, hair, clothes, the room, camera moves, cuts or any text. "
 "From the first to the last frame she stays exactly the woman of the start frame and reference photos.\n"
 "STYLE: Photorealistic real smartphone gym footage, natural real-time speed, vertical 9:16, natural colours, slight grain.\n"
 "AUDIO: Gym room tone, her steady breathing, dumbbells or plates touching the floor; no music, no speech.\n"
 "NEGATIVE: no facial drift or identity change, no change of hairstyle or outfit, no see-through fabric, no body proportion change, no extra or malformed fingers, "
 "hands keep five fingers, no extra limbs, no extra or vanishing weights, no bending bar, the weights never pass through her body, no second person, no camera movement, "
 "no slow motion, no jerky moves, feet never slide or teleport, no text, no watermark, no logo.")
def shots(l):
    return ("SHOTS (in this order, filling the whole clip, follow the attached reference video for timing and exact movement):\n"
            + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
D1 = shots([
 "Starting as in the start frame, arms crossed, she gives the camera a confident little smile and uncrosses her arms.",
 "She bends down with a flat back, picks up one dumbbell in each hand, turns her back to the bench and places the top of her left foot on the bench behind her.",
 "Bulgarian split squat: holding the dumbbells at her sides, leaning her torso slightly forward, she lowers slowly until the back knee nearly touches the floor and drives up through the front heel. Three smooth reps, still moving in the final frame.",
])
D2 = shots([
 "Starting as in the start frame, she steps up to the barbell, hinges and grips it with both hands just outside her legs, and stands up tall holding it at her hips.",
 "Romanian deadlift: soft knees, flat back, she pushes her hips far back and slides the bar down the front of her legs to just below the knees, then squeezes her glutes and stands tall. Three slow reps.",
 "She sets the bar down on the floor with control, stands up, brushes her hair back with one hand and smiles proudly at the camera, still moving in the final frame.",
])
REF = f"mina-mat-ep07.png;mina-gym-{MAU}-truoc.png;mina-gym-{MAU}-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","ep07-khung-d1.png","",REF,"mau-d1-net.mp4",CHAR+SCENE+P1+D1+TAIL],
        [2,"d2","video/d2.mp4","ep07-khung-d2.png","",REF,"mau-d2-net.mp4",CHAR+SCENE+P2+D2+TAIL]]
CUT = {}
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
print("ok")
