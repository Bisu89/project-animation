# EP01: Mina tập lại reel goc/gym-goc-01.mp4 (17,8 s, Home Glute Workout có dây kháng lực) ở phòng khách nhà thường.
# 2 clip: d1 = 0–10,7 s (split squat, RDL, sumo squat), d2 = 10,7–17,8 s (hip thrust, Bulgarian split squat).
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep01-home-glute")

CHAR = ("CHARACTER: The young East Asian woman from the reference photos, unchanged in every frame: same face, dark brown almond eyes, natural brows, "
 "soft lips, small stud earrings, light makeup; long straight black hair in a high ponytail with a grey scrunchie that swings as she moves. Curvy hourglass "
 "figure, a large full rounded bust, very small waist, wide rounded hips, full round lifted glutes, strong shapely legs. A matching WHITE workout set in thick, "
 "matte, fully opaque performance fabric (not see-through, not shiny): fitted long-sleeve crop top ending just above her waist, high-waisted white biker shorts "
 "to mid-thigh, white ankle socks, white high-top canvas sneakers.\n")
SCENE = ("SCENE: Exactly as the start frame: an ordinary lived-in living room, warm beige painted wall with a white baseboard, a light switch and one framed family "
 "photo, a grey sofa edge with a folded blanket on the left, a laundry basket and two dumbbells by the wall, medium-brown laminate floor, a black rubber gym mat, "
 "a low olive-green upholstered bench with dark turned wooden legs on the right whose cushioned top is level with her knee. No pets, nobody else.\n"
 "LIGHT: Soft daylight from a window off-frame left plus a warm ceiling light, exactly as the start frame; the light does not change.\n"
 "CAMERA: Fixed phone camera at hip height, side view, exactly the framing of the start frame, her whole body always in frame, no zoom, no pan, no tilt.\n")
BAND = ("PROP: One lime-green flat latex resistance loop band, a single continuous piece. It stretches and relaxes with each rep with real elastic tension, "
 "stays the same colour, width and length, never splits, never detaches from her hands or feet, never disappears.\n")
TAIL = ("PHYSICS: Real strength-training mechanics: flat neutral back on hinges, knees track over toes, feet planted flat on the mat and never slide or teleport. "
 "Every rep is controlled at real gym speed, about 1.5–2 seconds per rep. Fabric stays smooth and opaque, moving only with her body. Body proportions never change.\n"
 "EXPRESSION: Focused, calm, steady breathing, a hint of effort on the hardest part of each rep.\n"
 "RULES: She keeps working through the whole 10 seconds; she never stands idle, waits or sways. The attached reference video is only a black-and-white line "
 "drawing of a DIFFERENT woman doing the workout, and it may contain camera cuts: copy ONLY her exercise order, body movement and rep timing. Never copy her face, "
 "hair, clothes, the room, any animal or any text. From the first to the last frame she stays exactly the woman of the start frame and reference photos: same "
 "face, high black ponytail with grey scrunchie, curvy hourglass body, the white long-sleeve crop top and white biker shorts. The camera stays fixed and wide, "
 "side view, her whole body always in frame, no zoom-in, no close-up.\n"
 "STYLE: Photorealistic real smartphone home-workout footage, natural real-time speed, vertical 9:16, natural colours, slight grain.\n"
 "AUDIO: Quiet room tone, her steady breathing, sneakers on the rubber mat, the band snapping softly; no music, no speech.\n"
 "NEGATIVE: no facial drift or identity change, no change of hairstyle or outfit, no see-through fabric, no body proportion change, no extra or malformed fingers, "
 "hands keep five fingers, no extra limbs, no clothing deformation, the band never multiplies or vanishes, no objects appearing or vanishing, no second person, "
 "no pets, no camera movement, no slow motion, no jerky moves, no jumps, feet never slide or teleport, no text, no watermark, no logo.")
def shots(l, cut_note):
    return ("SHOTS (in this order, filling the whole clip, follow the attached reference video for timing and exact movement" + cut_note + "):\n"
            + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
D1 = shots([
 "Split squat with band, side-on, facing frame-left: from the start pose (left foot forward standing on the band, both hands holding it), she lowers straight down "
 "into a lunge, back knee toward the mat, then rises — one smooth rep.",
 "Romanian deadlift: she brings her feet together hip-width on the band, holds it in both hands in front of her thighs and stands tall; then, knees soft, she pushes "
 "her hips far back and hinges forward with a flat back, hands sliding down to mid-shin, the band stretching; she drives her hips forward to stand and squeezes her "
 "glutes at the top. Two reps.",
 "Sumo squat: she steps her feet out wide, toes turned out, the band under both feet, hands holding it together in front of her; she sits her hips down and back "
 "into a deep wide squat, chest up, knees pushing out, then stands and squeezes. Two reps, and she is standing tall again in the final frame.",
], "; the reference cuts between exercises, here she flows from one exercise straight into the next in one continuous take")
D2 = shots([
 "Hip thrust: from the start pose, upper back against the front edge of the bench, feet flat, the band across her hips held down by her hands, she drives through her "
 "heels and lifts her hips until her torso and thighs form a flat tabletop, chin tucked, pauses one beat, then lowers under control. Two reps.",
 "She sits up, stands, turns to face frame-left with the bench behind her and places the top of her right foot on the bench cushion behind her, the band under her "
 "left (front) foot, both hands holding it at her hips. Quick and natural, no extra pause.",
 "Bulgarian split squat: she lowers straight down on the front leg until the front thigh is about parallel to the mat, torso slightly forward, back knee toward the "
 "mat, then drives up through the front heel. Two reps, and she is in the top position, steady, in the final frame.",
], "; the reference cuts from the hip thrust to the split squat, here she gets up and moves into position quickly in one continuous take")
PR = [CHAR + SCENE + BAND + D1 + TAIL, CHAR + SCENE + BAND + D2 + TAIL]
REF = "mina-gym-mau-truoc.png;mina-gym-mau-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","ep01-khung-d1-v2.png","",REF,"mau-d1-0-10.7-net.mp4",PR[0]],
        [2,"d2","video/d2.mp4","ep01-khung-d2-v2.png","",REF,"mau-d2-10.7-17.8-net.mp4",PR[1]]]
CUT = {}  # stt -> (cat_tu, cat_den) sau khi xem clip
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
print("ok")
