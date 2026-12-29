# Sinh gen-anh.csv + gen-video.csv cho EP01 (Mina tập lại trọn bài mẫu 36 s trên vách núi biển mây)
import csv, json, os, sys
E = os.path.join(os.path.dirname(__file__), "..", "ep01-cloud-cliff")
t = list(csv.reader(open(os.path.join(E, "..", "test-01", "gen-video.csv"), encoding="utf-8-sig")))
P2 = t[1][t[0].index("prompt")]
H = P2[:P2.index("SHOTS")]          # CHARACTER, SCENE, LIGHT, CAMERA dùng chung
T = P2[P2.index("PHYSICS"):]        # PHYSICS..NEGATIVE dùng chung
def shots(lst):
    return "SHOTS (in this order, filling the whole clip, follow the attached reference video for timing and exact movement):\n" + \
        "\n".join(f"  {i}) {s}" for i, s in enumerate(lst, 1)) + "\n"
D1 = shots([
 "Starting low: from a deep low stance turned toward the right, right palm upright in front of her chest and left palm below it, she rises and shifts her weight onto her right leg.",
 "White Crane Spreads Wings with knee lift: she lifts her left knee high to hip height while both arms open wide, right arm rising high above her head and left arm stretched out to the side, balancing on the right leg.",
 "She steps the left foot down far out to the left into a long low lunge, arms sweeping down and circling in front of her chest as she settles into a bow stance.",
 "Snake Creeps Down: she sinks very low over her bent right leg with the left leg stretched long, her left hand sliding down along the inside of the left leg.",
 "Rising forward into a bow stance, her left palm lifts to face height while the right hand pushes forward; then she shifts her weight back, turns toward the right and sinks into a wide low stance with both arms extended forward to the right at chest height, palms down, still extending in the final frame.",
])
D2 = P2[P2.index("SHOTS"):P2.index("PHYSICS")]
D3 = shots([
 "From the wide low horse stance facing the camera, her right hand circles up above her forehead, palm out, as if shielding.",
 "She steps out to the left into a bow stance and extends both arms out toward the left, then turns back toward the right, stepping, and sinks low with both arms pushing forward and down to the right.",
 "Snake Creeps Down to the left: she drops very low over the bent right leg with the left leg stretched long, left arm reaching low along the leg; then rises with both arms spreading wide as she turns.",
 "She steps in, crouches softly, then rises with a small light springy hop, both arms lifting, and lands softly in a low stance.",
 "Rising, her right arm sweeps high in a big arc over her head, then she steps into a wide bow stance pushing the right hand forward, still pushing in the final frame.",
])
D4 = shots([
 "From a wide low stance facing the camera, right hand curved high above her head and left palm at her waist, she slowly lowers the right hand in front of her face.",
 "The right palm sinks to chest height facing outward while the left palm floats in front of her belly, palm down; she settles deeper into a calm wide horse stance.",
 "Closing posture: she breathes slowly, both hands making a tiny soft circle in front of her body, gaze calm toward the camera, still gently moving in the final frame.",
])
P = [H + D1 + T, P2, H + D3 + T.replace(", no jumps or kicks", ", no kicks, only the one small light hop"), H + D4 + T]
REF = "mina-taichi-mau-v4-truoc.png;mina-taichi-mau-v4.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [
 [1,"d1","video/d1.mp4","d1-khung-dau.png","",REF,"mau-d1-00-107.mp4",P[0],"","","","0.3","9.9"],
 [2,"d2","video/d2.mp4","@cuoi:1","",REF,"mau-d2-110-210.mp4",P[1],"","","","0","9.9"],
 [3,"d3","video/d3.mp4","@cuoi:2","",REF,"mau-d3-210-313.mp4",P[2],"","","","0","9.9"],
 [4,"d4","video/d4.mp4","@cuoi:3","",REF,"mau-d4-318-364.mp4",P[3]],
]
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for r in rows: w.writerow(r + [""] * (len(cols) - len(r)))
a = list(csv.reader(open(os.path.join(E, "..", "test-01", "gen-anh.csv"), encoding="utf-8-sig")))[2][4]
a = a[:a.index("Use the THIRD reference")] + ("Use the THIRD reference ONLY for the pose, not for the face, body or clothes: a deep low stance, body turned "
 "three-quarters toward the right of the frame, right leg bent deeply, left leg stretched long behind, right palm held upright in front of her chest, "
 "left palm below it near the waist, calm focused face. ") + a[a.index("Setting:"):]
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows([["stt","ten_file","ty_le","gui_kem","prompt"],
        [1,"d1-khung-dau.png","9:16","mina-taichi-mau-v4-truoc.png;mina-taichi-mau-v4.png;the-mau-0s.png",a]])
print("ok")
