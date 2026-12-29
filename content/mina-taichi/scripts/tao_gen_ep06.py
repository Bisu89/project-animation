# EP06: Mina tập lại bài mẫu goc/taichi-goc-06.mp4 (15,9 s) ở sân Tử Cấm Thành sau tuyết. Đồ v7 (giống EP05). 2 clip. Khối nhân vật/luật lấy từ EP01.
import csv, os
OUT = ("A soft cream-ivory tai chi robe in thin, lightweight, fluid linen-silk (opaque, not see-through) with a soft matte sheen: a crossover wrap top with long wide flowing sleeves, "
 "tailored closely and smoothly over her large, full, rounded bust so its shape shows clearly, wrapped and tied tight at her tiny waist with a long cream fabric tie belt whose ends hang down, "
 "the top's hem falling to the hips; underneath, very wide, long, flowing cream skirt-trousers of the same fabric, high-waisted and smoothly fitted over her rounded hips and glutes, then "
 "falling into very wide floaty legs to the ankles that swirl with every movement; white soft cloth shoes.")
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep06-snow-palace")
r = list(csv.reader(open(os.path.join(D, "..", "ep01-cloud-cliff", "gen-video.csv"), encoding="utf-8-sig")))
P = r[2][r[0].index("prompt")]
CHAR = P[:P.index("SCENE:")]
CHAR = CHAR[:CHAR.index("Tai chi suit of")].replace("Curvy hourglass figure,", "Curvy hourglass figure, a large full rounded bust,") + OUT + "\n"
CHAR = CHAR.replace("draping softly over the hips and thighs", "softly hugging and draping over her full rounded hips, glutes and thighs").replace(
    "clinging gently to her curves", "clinging gently to her full bust and tiny waist, showing her hourglass curves")
TAIL = P[P.index("PHYSICS"):].replace("Silk fabric and the sash ends react", "The wide sleeves, the hanging tie-belt ends and the very wide skirt-trousers react").replace("soft mountain wind", "quiet winter air, a distant bell, a crow far away").replace("Soft mountain wind", "Quiet winter air, a distant bell, a crow far away")
TAIL = TAIL.replace("Only movement is copied from the reference video: face, body, outfit, place, light and camera come from the start frame and reference photos.",
 "The attached reference video is only a black-and-white line drawing of a DIFFERENT woman doing the routine, and it contains one camera cut: copy ONLY her body movement and timing, "
 "performed here as ONE continuous take with no cuts. Never copy her face, hair, clothes or the camera moves. From the first to the last frame she stays exactly the woman of the start frame and "
 "reference photos: same face, high black ponytail with grey scrunchie, curvy hourglass body with large full bust, the cream wrap top with tie belt and wide cream skirt-trousers. The camera stays "
 "fixed and wide, her whole body always in frame, no zoom-in, no close-up.").replace("her soft shoes on stone", "her soft shoes on stone")
SCENE = ("SCENE: Exactly as the start frame: a wide palace courtyard of grey stone paving in the Forbidden City on a crisp winter morning after a snowfall, the paving swept clean "
         "around her with soft white snow lying along the edges, tall deep-red palace walls and a hall with golden-yellow glazed roof tiles capped with snow behind her, white marble balustrades. "
         "The air is still.\n"
         "LIGHT: Soft, bright winter morning daylight, cool white light with a gentle warm glow on the red walls; the light does not change during the shot.\n"
         "CAMERA: Fixed camera, exactly the framing of the start frame, her whole body always in frame, no zoom, no pan, no tilt. One continuous shot, no internal cut.\n")
def shots(l):
    return ("SHOTS (in this order, filling the whole clip, follow the attached reference video for timing and exact movement):\n"
            + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
D1 = shots([
 "Turning to the camera, she lifts her left knee high to hip height, right fist raised beside her shoulder, balancing on one leg.",
 "She steps down and turns low, crossing both hands in front of her chest.",
 "She steps forward into a stance, right palm pushing straight forward at chest height, left hand at her waist.",
 "She sweeps both arms open, turning, the right arm stretching out far behind her.",
 "She sinks into a very wide low horse stance facing the camera, both hands crossed in front of her chest, slowly circling them.",
 "She turns to her left into a low bow stance, both palms pressing forward and down, still moving in the final frame.",
])
D2 = shots([
 "From the low bow stance, she extends one arm forward, then draws it back to her chest.",
 "She lifts one knee and turns in a small crouching turn, hands held at her chest.",
 "She rises and stands tall, one forearm raised across in front of her face, the other hand near her chin.",
 "She sinks into a low stance and pushes both hands forward at waist height.",
 "She turns and sweeps one arm up behind her.",
 "Closing: she sinks into a low sitting stance, the left arm raised high on a diagonal, palm up, the right hand held forward at waist height, and holds this pose calmly, breathing, until the final frame.",
])
PR = [CHAR + SCENE + D1 + TAIL, CHAR + SCENE + D2 + TAIL]
REF = "mina-taichi-mau-v7-truoc.png;mina-taichi-mau-v7.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","d1-khung-dau.png","",REF,"mau-d1-00-080-net.mp4",PR[0]],
        [2,"d2","video/d2.mp4","@cuoi:1","",REF,"mau-d2-080-159-net.mp4",PR[1]]]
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
 "turned slightly to one side, both hands resting lightly at the tie belt, weight on one leg, calm face. Setting: a wide palace courtyard of grey stone paving in the Forbidden City on a "
 "crisp winter morning after a snowfall, the paving swept clean around her with soft white snow lying along the edges, tall deep-red palace walls and a hall with golden-yellow glazed roof "
 "tiles capped with snow behind her, white marble balustrades, soft bright winter morning daylight. Fully clothed, tasteful. Real photo, no text, no logos.")
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows([["stt","ten_file","ty_le","gui_kem","prompt"],
        [1,"d1-khung-dau.png","9:16","mina-taichi-mau-v7-truoc.png;mina-taichi-mau-v7.png;the-mau-0s.png",a]])
print("ok")
