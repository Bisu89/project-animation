# Mina Action EP01 Hip Mobility (reel goc/action-goc-01.mp4 = fb-176, 23,9 s, hook da cao + 4 bai gian hong).
# 4 clip khung GPT rieng, cung mot phong tap (anh khung d1 lam moc "SAME gym"). Mau net ve da che chu Exercise + logo.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep01-first-round")
C = "pinkmt"
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, unchanged in every frame: her face identical to the close-up face reference "
 "photo (slim V-shaped jawline, never rounder, never becoming the woman of the reference video), same dark brown almond eyes, natural brows, soft lips, small stud "
 "earrings, light makeup; black hair in a high ponytail. Curvy hourglass figure: large full rounded bust, very small waist, wide rounded hips, full round lifted "
 "glutes, strong shapely legs. A soft pink STRAPLESS bandeau crop top with no straps and no sleeves, bare shoulders and arms, thick matte fully opaque fabric that "
 "stays firmly in place over her chest and ribs and NEVER slips down or rolls; black Muay Thai shorts with white trim, mid-thigh length, matte and fully opaque; "
 "bare feet, no shoes, no socks, no gloves, no hand wraps, no ankle wraps, no glasses.\n")
SCENE = ("SCENE: Exactly the gym of the start frame: a Muay Thai gym by day, large wall mirror, a rack of worn red and black boxing gloves and kick pads, grey rubber "
 "mat floor, tall windows with daylight and green trees outside, a black leather heavy bag hanging on a chain. Nobody else, no cage fence, no signs.\n"
 "LIGHT: Natural daylight exactly as the start frame; it does not change.\n"
 "CAMERA: Phone on a tripod about three metres away, fixed for the whole clip, no cut, no zoom, no pan; her whole body stays in frame.\n")
FLOORCAM = ("CAMERA: Phone on a tripod on the floor at hip height about three metres away looking straight across the mat (never from above, never tilted up), fixed "
 "for the whole clip, no cut, no zoom, no pan; her whole body stays in frame.\n")
TAIL = ("PHYSICS: Real-time speed, controlled moves about 1.5-2 seconds each; the supporting hand is flat on the mat with the wrist straight and fingers spread; her "
 "feet and hands stay planted, never sliding or teleporting; exactly two arms and two legs, limbs never merge or pass through each other; knees track over the toes; "
 "hair moves naturally; fabric stays opaque and in place; body proportions never change.\n"
 "EXPRESSION: Focused athlete, steady breathing, soft closed-mouth smile between reps, never a wide open laugh.\n"
 "RULES: No transition effects. She keeps moving through the whole 10 seconds; she never stands idle or waits. Any attached reference video is only a "
 "black-and-white line drawing of a DIFFERENT woman: copy ONLY her movement and timing. Never copy her face, hair, body, clothes, the room, the cage fence, other "
 "people or any text, letter, number or logo, and never its camera cuts.\n"
 "STYLE: Photorealistic real smartphone gym footage, natural real-time speed, vertical 9:16, natural colours, slight grain, nothing glossy or CGI.\n"
 "AUDIO: Quiet gym room tone and her breathing; no music, no speech.\n"
 "NEGATIVE: no top slipping down, no underwear look, no bare chest, no see-through fabric, no facial drift or identity change, no rounder face, no change of "
 "hairstyle or outfit, no body proportion change, no extra or malformed fingers, hands keep five fingers, no extra limbs, no second person, no cage fence, no camera "
 "movement, no cut, no slow motion, no jerky moves, no text, no watermark, no logo.")
def shots(l):
    return ("SHOTS (in this order, filling the whole clip; follow the attached reference video for timing and exact movement):\n"
            + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
D1 = shots([
 "Starting exactly as in the start frame, she keeps her left hand on the heavy bag for balance and snaps a high straight front kick with her right leg up to her own head height, toes pulled back, then lowers it under control.",
 "She repeats the same high front kick a second time, a little higher, torso upright.",
 "She steps back half a step, pivots on her left foot and throws a high round kick with her right shin across the upper part of the bag; the bag swings away from the kick.",
 "She brings the leg down into a fighting stance, both fists up, still moving in the final frame.",
])
D2 = shots([
 "Starting exactly as in the start frame, seated on the mat leaning back on both hands: she lifts her right knee high toward her chest, foot off the floor, then lowers it almost to the mat. Three controlled reps.",
 "She does the same lift with her left knee, three controlled reps, back tall.",
 "She sits up, gathers her right shin in both arms and hugs it across her chest like a cradle, knee and ankle at the same height, and holds the stretch, back tall.",
 "Still holding the cradle stretch, she rocks it gently from side to side, still moving in the final frame.",
])
D3 = shots([
 "Starting exactly as in the start frame, in a deep wide sumo squat with her hands pressing the inside of her thighs: she pushes her knees open and sinks a little lower, chest tall.",
 "She rises halfway up, then sinks back down into the deep squat. Three slow controlled reps.",
 "She shifts her weight onto her right leg into a deep side lunge, the left leg straight out to the side, the left hand reaching down to the mat.",
 "She shifts back through the middle onto her left leg into the same deep side lunge on the other side, still moving in the final frame.",
])
D4 = shots([
 "Starting exactly as in the start frame, sitting on the mat in the 90-90 position: she turns her chest over the front knee and leans forward over it, both hands on the mat, then comes back up tall.",
 "She lifts both knees, sweeps them across the floor to the other side into the mirrored 90-90 position, shins staying low on the mat.",
 "She leans forward over the new front knee, holds a moment, then comes back up tall.",
 "She sweeps her knees back to the first side and sits tall with one hand on the mat, breathing out, still moving in the final frame.",
])
REF = f"mina-mat-chuan.png;mina-action-{C}-truoc.png;mina-action-{C}-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","ep01-khung-d1.png","",REF,"mau-d1-0-4.8x2-net.mp4",      CHAR+SCENE+D1+TAIL],
        [2,"d2","video/d2.mp4","ep01-khung-d2.png","",REF,"mau-d2-5-14-net.mp4",         CHAR+SCENE.replace("CAMERA: Phone on a tripod about three metres away, fixed for the whole clip, no cut, no zoom, no pan; her whole body stays in frame.\n", FLOORCAM)+D2+TAIL],
        [3,"d3","video/d3.mp4","ep01-khung-d3.png","",REF,"mau-d3-14-18.4x2-net.mp4",    CHAR+SCENE.replace("CAMERA: Phone on a tripod about three metres away, fixed for the whole clip, no cut, no zoom, no pan; her whole body stays in frame.\n", FLOORCAM)+D3+TAIL],
        [4,"d4","video/d4.mp4","ep01-khung-d4.png","",REF,"mau-d4-18.4-23.9x2-net.mp4",  CHAR+SCENE.replace("CAMERA: Phone on a tripod about three metres away, fixed for the whole clip, no cut, no zoom, no pan; her whole body stays in frame.\n", FLOORCAM)+D4+TAIL]]
CUT = {}
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
print("ok gen-video.csv")
