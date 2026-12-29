# EP06 Mobility Barbell: Mina lam lai reel goc/gym-goc-06.mp4 (fb-10, 28,9 s, "Mobility challenge", MOT canh lien, may dung yen nhin ngang).
# 3 clip noi lien: d1 khung GPT (mau 0-10), d2 @cuoi:1 (mau 10-19), d3 @cuoi:2 (mau 19-27,5). Moi clip gui mau net ve cua dung doan reel.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep06-mobility-barbell")
MAU = "blue"  # doi thanh "white" neu chu du an chon do trang

DO = {"blue": "a fitted cropped long-sleeve pale dusty-blue crewneck sweatshirt with a subtle faded white print and high-waisted light heather-grey wide-leg sweatpants",
      "white": "a fitted cropped long-sleeve off-white crewneck sweatshirt and high-waisted off-white wide-leg sweatpants"}[MAU]
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, unchanged in every frame: her face identical to the close-up face reference photo (slim V-shaped jawline, never rounder, never becoming the woman of the reference video), same dark brown almond eyes, natural brows, "
 "soft lips, small stud earrings, light makeup; long black hair in a loose messy bun with a black claw clip. Curvy hourglass figure, a large full rounded bust, "
 f"very small waist, wide rounded hips, full round lifted glutes, strong shapely legs. {DO}, thick, matte, fully opaque cotton fleece (not see-through, not shiny); "
 "white ankle socks and white low-top sneakers.\n")
SCENE = ("SCENE: Exactly as the start frame: a big warehouse-style strength gym, high dark ceiling with steel beams, silver ducts and fluorescent tubes, black squat racks "
 "along the back wall, a green and pink mural, plyo boxes and kettlebells on the grey concrete floor, a large black rubber mat under her. No brand names or logos, nobody else.\n"
 "LIGHT: Cool even fluorescent gym light exactly as the start frame; it does not change.\n"
 "CAMERA: Fixed phone on a tripod a few metres away at waist height, seen from her side exactly like the start frame, her whole body AND the whole barbell always in frame "
 "even when the bar is overhead, no zoom-in, no close-up, the camera never moves.\n"
 "PROP: ONE long steel Olympic barbell with ONE large matte dark navy-blue bumper plate on each end. It is a single rigid bar: always straight, the same length and the same "
 "two plates, it never bends, splits, duplicates, shrinks or disappears; it only moves with both of her hands or rests on the mat.\n")
TAIL = ("PHYSICS: A light technique barbell moved slowly and smoothly with real weight; arms stay locked out and the bar stays level when overhead; flat back when she bends; "
 "knees track over toes; feet planted and never slide or teleport; she lowers into and rises out of the split under control, mobility-flow speed. "
 "Fabric stays smooth and opaque, moving only with her body. Body proportions never change.\n"
 "EXPRESSION: Calm, focused, steady breathing, a hint of effort in the deepest positions.\n"
 "RULES: One continuous take, no cuts. She keeps moving through the whole 10 seconds; she never stands idle or waits. The attached reference video is only a black-and-white "
 "line drawing of a DIFFERENT woman doing this mobility flow: copy ONLY her movement, the path of the barbell and the timing. Never copy her face, hair, clothes, the room or "
 "any text. From the first to the last frame she stays exactly the woman of the start frame and reference photos. The camera stays fixed and wide, her whole body always in frame, no close-up.\n"
 "STYLE: Photorealistic real smartphone gym footage, natural real-time speed, vertical 9:16, natural colours, slight grain.\n"
 "AUDIO: Big gym room tone, her steady breathing, the plates touching the rubber mat; no music, no speech.\n"
 "NEGATIVE: no facial drift or identity change, no change of hairstyle or outfit, no see-through fabric, no body proportion change, no extra or malformed fingers, "
 "hands keep five fingers, no extra limbs, no second barbell, no bending or broken bar, the barbell never passes through her head, neck or body, no plates appearing or vanishing, no second person, no camera movement, "
 "no slow motion, no jerky moves, no jumps, feet never slide or teleport, no text, no watermark, no logo.")
def shots(l):
    return ("SHOTS (in this order, filling the whole clip, follow the attached reference video (if any) for timing and exact movement):\n"
            + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
D1 = shots([
 "Starting as in the start frame, she swings her arms and rolls her shoulders to warm up, standing behind the barbell on the mat.",
 "She hinges at the hips with a flat back, grips the bar wide with both hands and lifts it smoothly up her legs to standing.",
 "She pulls the bar up past her chest and presses it straight overhead, arms locked out.",
 "Holding the bar overhead, she steps one leg forward into a deep lunge, back knee down, then slides her front foot forward and lowers slowly toward a front split, still moving in the final frame.",
])
D2 = shots([
 "Continuing from the start frame, she sinks all the way down into a full front split on the mat, holding the barbell overhead with straight arms, and holds the deep split for a breath.",
 "Still in the split, she bends her elbows and lowers the barbell straight down IN FRONT of her face to rest on the front of her shoulders and collarbones (front-rack position, elbows pointing forward, the bar just under her chin). Her head stays above and behind the bar.",
 "Keeping the bar resting on the front of her shoulders, she turns her hips and swings her legs around to sit, then comes up onto both knees, kneeling tall on the mat, the bar still on the front of her shoulders.",
 "From kneeling she steps one foot forward and stands up with the bar on the front of her shoulders, then presses it straight up overhead again, arms locked, still moving in the final frame.",
 "BAR PATH RULE: once the bar is on the front of her shoulders it stays IN FRONT of her neck until the final press; it never moves behind her head and never passes through her head, face or neck.",
])
D3 = shots([
 "Continuing from the start frame, with the barbell locked out overhead and feet shoulder-width, she does a slow deep overhead squat and stands back up. Two reps.",
 "She lowers the bar to her shoulders, then down past her chest to her hips with control.",
 "She hinges forward with a flat back and sets the barbell down on the mat in front of her.",
 "She stands up, shakes out her arms, turns to the camera with a proud relieved smile and starts to step away, still moving in the final frame.",
])
REF = f"mina-mat-ep06.png;mina-gym-{MAU}-truoc.png;mina-gym-{MAU}-sau.png"  # anh can mat dung dau (luat chung Mina)
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","ep06-khung-d1.png","",REF,"mau-d1-0-10-net.mp4",CHAR+SCENE+D1+TAIL],
        [2,"d2","video/d2.mp4","@cuoi:1","",REF,"",CHAR+SCENE+D2+TAIL],
        [3,"d3","video/d3.mp4","@cuoi:2","",REF,"mau-d3-19-27.5-net.mp4",CHAR+SCENE+D3+TAIL]]
CUT = {1: (0, 9.9)}  # stt -> (cat_tu, cat_den) sau khi xem clip
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
print("ok")
