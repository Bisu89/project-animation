# EP09: Mina tập lại bài Trần thức nhanh goc/taichi-goc-09.mp4 (37,2 s liền cảnh, đồ đen) trước cổng thành sa mạc. Đồ v8. 4 clip nét vẽ (nguồn tăng sáng).
# Khóa nhân vật theo skill mina §2 (mina-mat-chuan đứng đầu). Chạy chat Mina Style profile-7.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep09-desert-gate")
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, keep her EXACTLY: her face identical to the close-up face reference photo in every frame "
 "(same eye shape, dark brown almond eyes, natural brows, same nose and lips, slim V-shaped jawline, never rounder, never becoming the woman of the reference video), small stud earrings, "
 "light makeup; long straight black hair in a high ponytail with a grey scrunchie that swings with her moves. A dramatic, glamorous hourglass figure exactly as in the reference photos: "
 "a very large, full, round bust, a very tiny waist, very wide hips, very full round lifted glutes, shapely legs; soft feminine arms and shoulders, NOT muscular. "
 "Outfit: a matte black tai chi set: long-sleeved top with a small mandarin collar and black knotted frog buttons, tailored closely over her very large full bust and nipped in tight "
 "at her tiny waist, sleeves loose at the wrists; black high-waisted very wide-leg flowing trousers fitted over her hips; black soft cloth shoes; thick, matte, fully opaque fabric "
 "(not see-through, not shiny).\n")
SCENE = ("SCENE: Exactly as the start frame: a wide flat square of sandy stone slabs in front of a huge ancient Chinese city gate of weathered ochre rammed earth with a dark arched gateway "
 "and a tiered tower with curved grey-tiled roofs, golden desert dunes on both sides, clear pale sky. A little fine sand drifts in the breeze.\n"
 "LIGHT: Warm low late-afternoon sunlight from the side with long soft shadows, a soft front fill so her face stays clearly lit; the light does not change during the shot.\n"
 "CAMERA: Fixed camera at chest height about 3 m away, exactly the framing of the start frame, her whole body always in frame, no zoom, no pan, no tilt. One continuous shot, no internal cut.\n")
def shots(l):
    return ("SHOTS (in this order, filling the whole clip, follow the attached reference video for timing and exact movement):\n"
            + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
D1 = shots([
 "Standing relaxed facing the camera, she swings both arms out wide to the sides with a quick turn of the waist.",
 "She sinks into a wide horse stance, both hands raised in front of her chest, palms forward, then circles them slowly, turning her waist side to side.",
 "She turns to her right, one hand guarding her face, and does one small light hop, landing on her left leg with the right knee lifted high, arms open, balancing.",
 "She stamps down and sinks into a long low bow stance to her left, one hand pressing low and the other guarding at her chest, still moving in the final frame.",
])
D2 = shots([
 "From the long low bow stance she twists her waist and strikes out crisply with one forearm, then pulls back.",
 "She swings round into a very wide low horse stance facing the camera and pushes both arms out to the sides at shoulder height, palms out.",
 "In the horse stance she circles both arms in front of her body, turning her waist left and right with crisp bursts of power.",
 "She draws her feet together and rises, hands gathering in front of her chest, then lifts one knee, still moving in the final frame.",
])
D3 = shots([
 "Standing on one leg, hands crossed in front of her chest, she steps down and turns, sweeping one arm round.",
 "She steps out long into a deep bow stance to her right, arms opening wide, one hand thrusting forward.",
 "She shifts into a wide low horse stance facing the camera, both forearms circling in front of her chest.",
 "She turns into a bow stance to her left, one palm pushing out to the side at shoulder height, the other hand at her chest, still moving in the final frame.",
])
D4 = shots([
 "From the bow stance she turns her body with a quick whipping swing of both arms and does one small light hop.",
 "She lands into a long low bow stance and switches to the other side, arms circling crisply.",
 "She turns, swinging one arm high over her head and the other low, then sinks into a deep bow stance.",
 "Closing: in a deep bow stance facing slightly to her left, one arm stretched straight forward with the palm pushing out, the other hand drawn back at her waist, she holds this pose calmly, breathing, until the final frame.",
])
TAIL = ("PHYSICS: Feet only move when she steps or hops; the standing foot stays planted, never slides or teleports. The loose sleeves and the very wide trouser legs swing and snap "
 "with her movements. Body proportions never change. Hands keep five fingers.\n"
 "EXPRESSION: Calm, focused, a soft closed-mouth smile, never a wide open laugh; eyes follow the leading hand.\n"
 "RULES: This is fast Chen-style tai chi: slow circling moves mixed with crisp, explosive bursts of power, at natural real speed, filling the whole 10 seconds; she never stands idle, "
 "waits or sways. The attached reference video is only a black-and-white line drawing of a DIFFERENT woman: copy ONLY her movement and timing, performed as ONE continuous take, "
 "never her face, hair, clothes, the dark stage, camera moves, cuts or any text. From the first to the last frame she stays exactly the woman of the start frame and reference photos. "
 "The camera stays fixed and wide, her whole body always in frame, no zoom-in, no close-up, no motion blur.\n"
 "STYLE: Photorealistic real live-action footage, natural real-time speed, vertical 9:16, natural colours, slight grain, nothing glossy or CGI.\n"
 "AUDIO: Soft desert wind, her cloth shoes on stone, the snap of her sleeves; no music, no speech.\n"
 "NEGATIVE: no facial drift or identity change, no rounder face, no change of hairstyle or outfit, no body proportion change, no muscular body, no see-through fabric, "
 "no extra or malformed fingers, no extra limbs, no clothing deformation, no objects appearing or vanishing, no second person, no camera movement, no internal cut, no slow motion, "
 "HOP, feet never slide or teleport, no text, no watermark, no logo.")
NOHOP = TAIL.replace("HOP", "no jumps or kicks"); ONEHOP = TAIL.replace("HOP", "only the one small light hop, no kicks")
PR = [CHAR + SCENE + D1 + ONEHOP, CHAR + SCENE + D2 + NOHOP, CHAR + SCENE + D3 + NOHOP, CHAR + SCENE + D4 + ONEHOP]
REF = "mina-mat-chuan.png;mina-taichi-mau-v8-truoc.png;mina-taichi-mau-v8.png"
MAU = ["mau-d1-000-090-net.mp4", "mau-d2-090-180-net.mp4", "mau-d3-180-270-net.mp4", "mau-d4-270-372-net.mp4"]
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
CUT = {"1": ("0", "9.9"), "2": ("0.04", "9.9"), "3": ("0.04", "9.9"), "4": ("0.04", "9.5")}  # stt -> (cat_tu, cat_den) sau khi xem clip
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for k in range(4):
        x = [k+1, f"d{k+1}", f"video/d{k+1}.mp4", "d1-khung-dau.png" if k == 0 else f"@cuoi:{k}", "", REF, MAU[k], PR[k]]
        x = x + [""] * (len(cols) - len(x))
        if str(k+1) in CUT: x[11], x[12] = CUT[str(k+1)]
        w.writerow(x)
print("ok")
