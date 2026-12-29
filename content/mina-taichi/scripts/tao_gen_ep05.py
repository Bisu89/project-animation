# EP05: Mina tập lại bài mẫu goc/taichi-goc-05.mp4 (17,3 s, có cắt cảnh) bên hồ sen cầu đá. Đồ v7. 2 clip. Khối nhân vật/luật lấy từ EP01.
import csv, os
OUT = ("A soft cream-ivory tai chi robe in thin, lightweight, fluid linen-silk (opaque, not see-through) with a soft matte sheen: a crossover wrap top with long wide flowing sleeves, "
 "tailored closely and smoothly over her large, full, rounded bust so its shape shows clearly, wrapped and tied tight at her tiny waist with a long cream fabric tie belt whose ends hang down, "
 "the top's hem falling to the hips; underneath, very wide, long, flowing cream skirt-trousers of the same fabric, high-waisted and smoothly fitted over her rounded hips and glutes, then "
 "falling into very wide floaty legs to the ankles that swirl with every movement; white soft cloth shoes.")
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep05-lotus-bridge")
r = list(csv.reader(open(os.path.join(D, "..", "ep01-cloud-cliff", "gen-video.csv"), encoding="utf-8-sig")))
P = r[2][r[0].index("prompt")]
CHAR = P[:P.index("SCENE:")]
CHAR = CHAR[:CHAR.index("Tai chi suit of")].replace("Curvy hourglass figure,", "Curvy hourglass figure, a large full rounded bust,") + OUT + "\n"
CHAR = CHAR.replace("draping softly over the hips and thighs", "softly hugging and draping over her full rounded hips, glutes and thighs").replace(
    "clinging gently to her curves", "clinging gently to her full bust and tiny waist, showing her hourglass curves")
TAIL = P[P.index("PHYSICS"):].replace("Silk fabric and the sash ends react", "The wide sleeves, the hanging tie-belt ends and the very wide skirt-trousers react").replace("soft mountain wind", "birdsong, soft water lapping, a light breeze").replace("Soft mountain wind", "Birdsong, soft water lapping, a light breeze")
TAIL = TAIL.replace("Only movement is copied from the reference video: face, body, outfit, place, light and camera come from the start frame and reference photos.",
 "The attached reference video is only a black-and-white line drawing of a DIFFERENT woman doing the routine, and it contains camera cuts and a close-up: copy ONLY her body movement and timing, "
 "performed here as ONE continuous take with no cuts. Never copy her face, hair, clothes or the camera moves. From the first to the last frame she stays exactly the woman of the start frame and "
 "reference photos: same face, high black ponytail with grey scrunchie, curvy hourglass body with large full bust, the cream wrap top with tie belt and wide cream skirt-trousers. The camera stays "
 "fixed and wide, her whole body always in frame, no zoom-in, no close-up.").replace("her soft shoes on stone", "her soft shoes on stone")
SCENE = ("SCENE: Exactly as the start frame: a smooth flat stone platform at the edge of a large lotus pond, wide green lotus leaves and pink lotus flowers on the water behind her, an old arched "
         "stone bridge crossing the pond in the background, weeping willows on the far bank. The lotus leaves sway very gently.\n"
         "LIGHT: Soft warm early-morning sunlight from the left, a light haze over the water; the light does not change during the shot.\n"
         "CAMERA: Fixed camera, exactly the framing of the start frame, her whole body always in frame, no zoom, no pan, no tilt. One continuous shot, no internal cut.\n")
def shots(l):
    return ("SHOTS (in this order, filling the whole clip, follow the attached reference video for timing and exact movement):\n"
            + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
D1 = shots([
 "Standing relaxed by the pond, she turns slowly to face the camera, both hands resting lightly at the tie belt.",
 "She lifts her right knee high and sweeps her right arm up in a curve above her head, the left arm out to the side, balancing on one leg.",
 "She steps down into a very low side stance, one leg stretched out long, one arm curved high above her head and the other palm pushing forward.",
 "She rises into a wide low horse stance facing the camera, right palm pushing slowly forward at chest height, left palm at her waist, hands circling slowly.",
 "She shifts her weight and turns her torso to her right, both arms circling with the turn, still moving in the final frame.",
])
D2 = shots([
 "Turning, she sweeps one arm forward and sinks into a low bow stance.",
 "She rises and steps, one arm raised high and back, the other in front of her, turning her body, then lunges low to her left with an arm up.",
 "Facing the camera in a wide stance, she pushes both palms forward at chest height with the wrists crossed.",
 "She drops into a very low side stance, the left leg stretched out long and the arm reaching out along it, then sweeps that arm up high over her head as she rises.",
 "Closing: in a wide low horse stance facing the camera, she slowly opens both arms wide to the sides, palms out, and holds this pose calmly, breathing, until the final frame.",
])
PR = [CHAR + SCENE + D1 + TAIL, CHAR + SCENE + D2 + TAIL]
REF = "mina-taichi-mau-v7-truoc.png;mina-taichi-mau-v7.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","d1-khung-dau.png","",REF,"mau-d1-00-086-net-nho.mp4",PR[0]],
        [2,"d2","video/d2.mp4","@cuoi:1","",REF,"mau-d2-086-173-net-nho.mp4",PR[1]]]
CUT = {}  # stt -> (cat_tu, cat_den) sau khi xem clip
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
a = list(csv.reader(open(os.path.join(D, "..", "ep01-cloud-cliff", "gen-anh.csv"), encoding="utf-8-sig")))[1][4]
a = a[:a.index("Body and outfit")] + ("Body and outfit exactly like the SECOND reference: curvy hourglass figure, a large, full, rounded, prominent bust, very small waist, very wide rounded hips, full round lifted glutes, "
 "strong shapely legs; " + OUT + " "
 "Use the THIRD reference ONLY for the pose, not for the face, body or clothes: standing upright and relaxed, "
 "turned slightly to one side, both hands resting lightly at the tie belt, weight on one leg, calm face. Setting: a smooth flat stone platform at the edge of a large lotus pond, wide green "
 "lotus leaves and pink lotus flowers on the water behind her, an old arched stone bridge crossing the pond in the background, weeping willows on the far bank, soft warm early-morning sunlight "
 "from the left, a light haze over the water. Fully clothed, tasteful. Real photo, no text, no logos.")
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows([["stt","ten_file","ty_le","gui_kem","prompt"],
        [1,"d1-khung-dau.png","9:16","mina-taichi-mau-v7-truoc.png;mina-taichi-mau-v7.png;the-mau-0s.png",a]])
print("ok")
