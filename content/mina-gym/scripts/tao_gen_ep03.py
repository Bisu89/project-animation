# EP03: Mina tập lại reel goc/gym-goc-03.mp4 (60 s, squat máy Smith, phòng gym lớn, quay sau lưng). Đồ A đỏ mận.
# 4 clip ~38 s: d1 0–9,5 (đi tới máy, quay lại khoanh tay), d2 14–24 (chui vào dưới đòn, nhấc tạ), d3 24–34 squat, d4 34–42+52–60 squat + kết.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep03-smith-squat")

CHAR = ("CHARACTER: The young East Asian woman from the reference photos, unchanged in every frame: same face, dark brown almond eyes, natural brows, "
 "soft lips, small stud earrings, light makeup; long straight black hair in a high ponytail with a grey scrunchie that swings as she moves. Curvy hourglass "
 "figure, a large full rounded bust, very small waist, wide rounded hips, full round lifted glutes, strong shapely legs. A one-piece DEEP MAROON long-sleeve workout romper in "
 "thick, matte, fully opaque fabric (not see-through, not shiny), snug shorts at the upper thigh; white crew socks to mid-calf, white sneakers.\n")
SCENE = ("SCENE: Exactly as the start frame: a big busy real commercial gym in the evening, a row of black Smith machines with yellow safety stops and loaded "
 "barbells, dark rubber floor with red rubber strips, fluorescent ceiling lights on a low dark ceiling, a couple of people training far in the background, out of focus. "
 "No brand names or logos.\n"
 "LIGHT: Mixed fluorescent gym light exactly as the start frame; it does not change.\n"
 "CAMERA: Phone held by a friend a few metres behind her at chest height, almost still with only a slight natural handheld sway, exactly the framing of the start "
 "frame, her whole body and the machine always in frame, no zoom-in, no close-up.\n")
TAIL = ("PHYSICS: Real strength-training mechanics: the barbell slides only straight up and down on the Smith machine rails, it never bends, floats or detaches; chest up, knees track over toes, heels stay flat, feet never slide or teleport. The machine and plates never change. "
 "Every rep is controlled at real gym speed, about 1.5–2 seconds per rep. Fabric stays smooth and opaque, moving only with her body. Body proportions never change.\n"
 "EXPRESSION: Focused, calm, steady breathing, a hint of effort on the hardest part of each rep.\n"
 "RULES: She keeps working through the whole 10 seconds; she never stands idle, waits or sways. The attached reference video is only a black-and-white line "
 "drawing of a DIFFERENT woman doing the workout, and it may contain camera cuts: copy ONLY her exercise order, body movement and rep timing. Never copy her face, "
 "hair, clothes, the room, any animal or any text. From the first to the last frame she stays exactly the woman of the start frame and reference photos: same "
 "face, high black ponytail with grey scrunchie, curvy hourglass body, the maroon long-sleeve romper and white socks. The camera stays fixed and wide, "
 "mostly seen from behind, her whole body always in frame, no zoom-in, no close-up.\n"
 "STYLE: Photorealistic real smartphone home-workout footage, natural real-time speed, vertical 9:16, natural colours, slight grain.\n"
 "AUDIO: Quiet room tone, her steady breathing, the barbell clanking on the rails, gym music faint and distant, other people far away; no music, no speech.\n"
 "NEGATIVE: no facial drift or identity change, no change of hairstyle or outfit, no see-through fabric, no body proportion change, no extra or malformed fingers, "
 "hands keep five fingers, no extra limbs, no clothing deformation, no objects appearing or vanishing, no second person, "
 "no pets, no camera movement, no slow motion, no jerky moves, no jumps, feet never slide or teleport, no text, no watermark, no logo.")
def shots(l, cut_note):
    return ("SHOTS (in this order, filling the whole clip, follow the attached reference video for timing and exact movement" + cut_note + "):\n"
            + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
D1 = shots([
 "Seen from behind, she stands in front of the Smith machine, then turns around to face the camera.",
 "Facing the camera, she crosses her arms over her chest and gives a confident little smile, shifting her weight from foot to foot.",
 "She uncrosses her arms, turns her back to the camera again and steps up to the machine, still moving in the final frame.",
], "; the reference may cross-fade once, here it is one continuous take")
D2 = shots([
 "Seen from behind, inside the Smith machine, she ducks under the racked bar, grips it wide and sets it across her upper back.",
 "She stands up tall to unrack the bar, twists it off the hooks and steps her feet to shoulder width, toes slightly out.",
 "She does the first slow squat: hips back and down until her thighs are parallel to the floor, then drives up.",
], "")
D3 = shots([
 "Seen from behind, the bar on her upper back, she squats deep and controlled, about 2 seconds per rep, hips back, chest up, knees out, then stands and squeezes at the top.",
 "She keeps repeating the squats smoothly for four to five reps, filling the whole clip.",
 "In the final frame she is standing at the top of a rep.",
], "")
D4 = shots([
 "Seen from behind, she does three more deep controlled Smith machine squats, about 2 seconds per rep.",
 "She racks the bar on the hooks with a twist, ducks out from under it and stands, catching her breath.",
 "Closing: she rests both hands on the racked bar, shoulders relaxed, and looks back over her shoulder at the camera with a tired proud smile, holding it until the final frame.",
], "; the reference skips a rest break, here it flows in one continuous take")
PR = [CHAR + SCENE + D1 + TAIL, CHAR + SCENE + D2 + TAIL, CHAR + SCENE + D3 + TAIL, CHAR + SCENE + D4 + TAIL]
REF = "mina-gym-maroon-truoc.png;mina-gym-maroon-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","ep03-khung-d1.png","",REF,"mau-d1-0-9.5-net.mp4",PR[0]],
        [2,"d2","video/d2.mp4","ep03-khung-d2.png","",REF,"mau-d2-14-24-net.mp4",PR[1]],
        [3,"d3","video/d3.mp4","@cuoi:2","",REF,"mau-d3-24-34-net.mp4",PR[2]],
        [4,"d4","video/d4.mp4","@cuoi:3","",REF,"mau-d4-34-42+52-60-net.mp4",PR[3]]]
CUT = {}  # stt -> (cat_tu, cat_den) sau khi xem clip
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
print("ok")
