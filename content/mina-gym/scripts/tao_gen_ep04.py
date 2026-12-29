# EP04: Mina tập lại reel goc/gym-goc-04.mp4 (11,4 s, hip abduction 4 biến thể, máy ngồi mở đùi). Đồ áo kem + legging xanh rêu.
# 2 clip: d1 = 0–5,3 (biến thể 1 ngồi thẳng, 2 ngồi mép ghế), d2 = 5,3–11,4 (3 nghiêng trước, 4 gập sâu tay vịn khung máy).
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep04-hip-abduction")

CHAR = ("CHARACTER: The young East Asian woman from the reference photos, unchanged in every frame: same face, dark brown almond eyes, natural brows, "
 "soft lips, small stud earrings, light makeup; long straight black hair in a high ponytail with a grey scrunchie that swings as she moves. Curvy hourglass "
 "figure, a large full rounded bust, very small waist, wide rounded hips, full round lifted glutes, strong shapely legs. A fitted CREAM long-sleeve crew-neck top in thick, "
 "matte, fully opaque ribbed fabric; high-waisted DARK FOREST-GREEN full-length leggings, thick and fully opaque (not see-through, not shiny); white sneakers.\n")
SCENE = ("SCENE: Exactly as the start frame: a bright real gym on a sunny morning, a seated hip abduction machine with a white steel frame, black padded seat and "
 "backrest, black thigh pads on swinging arms and a tall weight stack in front of her, a large window showing a parking lot and sunny sky, a red-brick pillar, dark rubber floor. "
 "No brand names or logos, nobody else.\n"
 "LIGHT: Natural morning daylight from the window exactly as the start frame; it does not change.\n"
 "CAMERA: Fixed phone on a tripod behind her and to her left at a three-quarter angle, chest height, exactly the framing of the start frame, her whole body and the "
 "whole machine always in frame, no zoom-in, no close-up.\n")
TAIL = ("PHYSICS: Real machine mechanics: the outsides of her knees stay against the thigh pads, the pad arms swing open and closed together on their pivots, the weight stack rises and lowers with each rep; feet stay on the footrests, never slide or teleport. The machine never changes. "
 "Every rep is controlled at real gym speed, about 1.5–2 seconds per rep. Fabric stays smooth and opaque, moving only with her body. Body proportions never change.\n"
 "EXPRESSION: Focused, calm, steady breathing, a hint of effort on the hardest part of each rep.\n"
 "RULES: She keeps working through the whole 10 seconds; she never stands idle, waits or sways. The attached reference video is only a black-and-white line "
 "drawing of a DIFFERENT woman doing the workout, and it may contain camera cuts: copy ONLY her exercise order, body movement and rep timing. Never copy her face, "
 "hair, clothes, the room, any animal or any text. From the first to the last frame she stays exactly the woman of the start frame and reference photos: same "
 "face, high black ponytail with grey scrunchie, curvy hourglass body, the cream long-sleeve top and dark green leggings. The camera stays fixed and wide, "
 "seen from behind at a three-quarter angle, her whole body always in frame, no zoom-in, no close-up.\n"
 "STYLE: Photorealistic real smartphone home-workout footage, natural real-time speed, vertical 9:16, natural colours, slight grain.\n"
 "AUDIO: Quiet room tone, her steady breathing, the weight stack clinking softly, quiet gym ambience; no music, no speech.\n"
 "NEGATIVE: no facial drift or identity change, no change of hairstyle or outfit, no see-through fabric, no body proportion change, no extra or malformed fingers, "
 "hands keep five fingers, no extra limbs, no clothing deformation, no objects appearing or vanishing, no second person, "
 "no pets, no camera movement, no slow motion, no jerky moves, no jumps, feet never slide or teleport, no text, no watermark, no logo.")
def shots(l, cut_note):
    return ("SHOTS (in this order, filling the whole clip, follow the attached reference video for timing and exact movement" + cut_note + "):\n"
            + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
D1 = shots([
 "Variation 1, seated upright: back against the backrest, she pushes her knees wide apart against the pads, pauses, and brings them back together under control. Three reps.",
 "She slides forward to the front edge of the seat, sitting tall away from the backrest, hands on the side handles.",
 "Variation 2, sitting tall on the edge: she pushes her knees wide apart and back together. Three reps, still moving in the final frame.",
], "; the reference cuts between variations, here she switches position naturally in one continuous take")
D2 = shots([
 "Variation 3, leaning forward: sitting on the front edge, torso leaning forward about 30 degrees with a straight back, hands on the side handles low by her hips, she pushes her knees wide apart and back together. Three reps.",
 "She leans much further forward and reaches both arms straight ahead to grip the front frame of the machine.",
 "Variation 4, deep lean: chest low over her thighs, arms straight holding the frame, she pushes her knees wide apart and back together. Three reps, holding the last one open for one beat in the final frame.",
], "; the reference cuts between variations, here she switches position naturally in one continuous take")
PR = [CHAR + SCENE + D1 + TAIL, CHAR + SCENE + D2 + TAIL]
REF = "mina-gym-green-truoc.png;mina-gym-green-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","ep04-khung-d1.png","",REF,"mau-d1-0-5.3-net.mp4",PR[0]],
        [2,"d2","video/d2.mp4","ep04-khung-d2.png","",REF,"mau-d2-5.3-11.4-net.mp4",PR[1]]]
CUT = {}  # stt -> (cat_tu, cat_den) sau khi xem clip
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
print("ok")
