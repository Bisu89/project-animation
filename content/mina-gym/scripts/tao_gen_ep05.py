# EP05: Mina tập lại reel goc/gym-goc-05.mp4 (reel fb-02, 26,4 s, "chân không cần máy": dây mini + 1 tạ tay). Đồ A đen.
# 3 clip: d1 0–9 (goblet sumo squat, goblet squat, lunge lùi), d2 9–17,4 (donkey kick, glute bridge), d3 17,4–26,4 (squat hẹp có dây, kết).
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep05-legs-no-machine")

CHAR = ("CHARACTER: The young East Asian woman from the reference photos, unchanged in every frame: same face, dark brown almond eyes, natural brows, "
 "soft lips, small stud earrings, light makeup; long straight black hair in a high ponytail with a grey scrunchie that swings as she moves. Curvy hourglass "
 "figure, a large full rounded bust, very small waist, wide rounded hips, full round lifted glutes, strong shapely legs. A BLACK cropped long-sleeve zip-up workout jacket "
 "zipped to the collarbone and high-waisted BLACK biker shorts, thick, matte, fully opaque fabric (not see-through, not shiny); black sneakers.\n")
SCENE = ("SCENE: Exactly as the start frame: a real boutique fitness studio by day, a huge black-framed window looking out at red-brick apartment buildings, part of the "
 "glass covered with a translucent pink-to-violet gradient film, a dark wall panel, a violet rubber floor, a black workout mat, a red jump rope and resistance bands on the floor. "
 "No brand names or logos, nobody else.\n"
 "LIGHT: Natural daylight from the window exactly as the start frame; it does not change.\n"
 "CAMERA: Fixed phone on a tripod a few metres in front of her at waist height, exactly the framing of the start frame, her whole body always in frame, no zoom-in, no close-up.\n"
 "PROPS: One black hex dumbbell, the same size all the time; one blue fabric mini loop band around her legs just above the knees, it stays in place, same colour, never multiplies or disappears.\n")
TAIL = ("PHYSICS: Real strength-training mechanics: knees push out against the band, chest up, flat back, heels stay flat on squats, feet planted and never slide or teleport; the dumbbell has real weight and only moves with her hands or rests on the floor. "
 "Every rep is controlled at real gym speed, about 1.5–2 seconds per rep. Fabric stays smooth and opaque, moving only with her body. Body proportions never change.\n"
 "EXPRESSION: Focused, calm, steady breathing, a hint of effort on the hardest part of each rep.\n"
 "RULES: She keeps working through the whole 10 seconds; she never stands idle, waits or sways. The attached reference video is only a black-and-white line "
 "drawing of a DIFFERENT woman doing the workout, and it may contain camera cuts: copy ONLY her exercise order, body movement and rep timing. Never copy her face, "
 "hair, clothes, the room, any animal or any text. From the first to the last frame she stays exactly the woman of the start frame and reference photos: same "
 "face, high black ponytail with grey scrunchie, curvy hourglass body, the black zip-up jacket and black biker shorts. The camera stays fixed and wide, "
 "seen from the front, her whole body always in frame, no zoom-in, no close-up.\n"
 "STYLE: Photorealistic real smartphone home-workout footage, natural real-time speed, vertical 9:16, natural colours, slight grain.\n"
 "AUDIO: Quiet room tone, her steady breathing, sneakers on the rubber floor, quiet studio ambience; no music, no speech.\n"
 "NEGATIVE: no facial drift or identity change, no change of hairstyle or outfit, no see-through fabric, no body proportion change, no extra or malformed fingers, "
 "hands keep five fingers, no extra limbs, no clothing deformation, no objects appearing or vanishing, no second person, "
 "no pets, no camera movement, no slow motion, no jerky moves, no jumps, feet never slide or teleport, no text, no watermark, no logo.")
def shots(l, cut_note):
    return ("SHOTS (in this order, filling the whole clip, follow the attached reference video for timing and exact movement" + cut_note + "):\n"
            + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
D1 = shots([
 "Goblet sumo squat: feet wide, toes out, dumbbell held vertically at her chest, she squats deep with knees pushing out against the band and stands up. Two reps.",
 "Goblet squat: she brings her feet a little closer and does one more deep squat, elbows inside her knees.",
 "Reverse lunge: holding the dumbbell in her right hand at her side, she steps her left leg far back into a lunge, back knee toward the floor, then drives up and lifts that knee in front. Two reps, still moving in the final frame.",
], "; the reference cuts between exercises, here she flows from one into the next in one continuous take")
D2 = shots([
 "Donkey kicks: on all fours on the mat, the band around her thighs, she kicks one bent leg back and up until the sole faces the ceiling, then lowers the knee. Three reps.",
 "She rolls onto her back, knees bent, feet flat, and places the dumbbell across her hips holding it with both hands.",
 "Glute bridge: she drives her hips up until her body is a straight line from knees to shoulders, squeezes, and lowers under control. Three reps, hips up in the final frame.",
], "; the reference cuts between exercises, here she changes position naturally in one continuous take")
D3 = shots([
 "Narrow band squat: feet hip-width, the band above her knees, dumbbell held vertically at her chest, she squats down, pushing her knees out against the band, and stands up. Four reps.",
 "She bends down and sets the dumbbell on the floor.",
 "Closing: she rests both hands on her knees, catching her breath, then looks up at the camera with a tired proud smile and holds it until the final frame.",
], "")
PR = [CHAR + SCENE + D1 + TAIL, CHAR + SCENE + D2 + TAIL, CHAR + SCENE + D3 + TAIL]
REF = "mina-gym-black-truoc.png;mina-gym-black-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","ep05-khung-d1.png","",REF,"mau-d1-0-9-net.mp4",PR[0]],
        [2,"d2","video/d2.mp4","ep05-khung-d2.png","",REF,"mau-d2-9-17.4-net.mp4",PR[1]],
        [3,"d3","video/d3.mp4","ep05-khung-d3.png","",REF,"mau-d3-17.4-26.4-net.mp4",PR[2]]]
CUT = {}  # stt -> (cat_tu, cat_den) sau khi xem clip
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
print("ok")
