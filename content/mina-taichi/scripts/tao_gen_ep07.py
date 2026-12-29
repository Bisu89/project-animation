# EP07: Mina tập lại bài mẫu goc/taichi-goc-07.mp4 (27,5 s, liền một cảnh) ở sân đình đá giữa rừng hoa đào. Đồ v5b. 3 clip. Khối nhân vật/luật lấy từ EP01.
import csv, os
OUT = 'Flowing pure-white tai chi suit in thin, lightweight, fluid silk (opaque, not see-through) with a soft sheen: long-sleeved jacket with mandarin collar and white knotted frog buttons, tailored closely and smoothly over her large, full, rounded bust so its shape shows clearly, and nipped in tight at her tiny waist, hem flaring softly over her hips, sleeves wide and flowing at the wrists; very wide-leg flowing palazzo trousers of the same thin silk, high-waisted and smoothly fitted over her rounded hips and glutes, then falling into very wide floaty legs that sweep the ground and swirl with every movement; no sash, no belt; white soft cloth shoes.'
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep07-peach-pavilion")
r = list(csv.reader(open(os.path.join(D, "..", "ep01-cloud-cliff", "gen-video.csv"), encoding="utf-8-sig")))
P = r[2][r[0].index("prompt")]
CHAR = P[:P.index("SCENE:")]
CHAR = CHAR[:CHAR.index("Tai chi suit of")].replace("Curvy hourglass figure,", "Curvy hourglass figure, a large full rounded bust,") + OUT + "\n"
CHAR = CHAR.replace("draping softly over the hips and thighs", "softly hugging and draping over her full rounded hips, glutes and thighs").replace(
    "clinging gently to her curves", "clinging gently to her full bust and tiny waist, showing her hourglass curves")
TAIL = P[P.index("PHYSICS"):].replace("Silk fabric and the sash ends react", "The thin silk, the wide sleeves and the very wide trouser legs react").replace("soft mountain wind", "soft spring breeze, birdsong, petals rustling").replace("Soft mountain wind", "Soft spring breeze, birdsong, petals rustling")
TAIL = TAIL.replace("Only movement is copied from the reference video: face, body, outfit, place, light and camera come from the start frame and reference photos.",
 "The attached reference video is only a black-and-white line drawing of a DIFFERENT woman doing the routine, copy ONLY her body movement and timing, "
 "performed as ONE continuous take with no cuts. Never copy her face, hair, clothes or the camera moves. From the first to the last frame she stays exactly the woman of the start frame and "
 "reference photos: same face, high black ponytail with grey scrunchie, curvy hourglass body with large full bust, the pure-white silk tai chi jacket with frog buttons and very wide white trousers. The camera stays "
 "fixed and wide, her whole body always in frame, no zoom-in, no close-up.").replace("her soft shoes on stone", "her soft shoes on stone")
SCENE = ("SCENE: Exactly as the start frame: a wide courtyard of smooth grey stone slabs on a hillside, a small old Chinese pavilion with a curved dark-tiled roof and red pillars to one side behind her, "
         "peach trees in full pink blossom around the courtyard, a low white stone balustrade and soft blue spring hills far behind. A few pink petals drift slowly down through the air.\n"
         "LIGHT: Soft, bright, clear spring morning sunlight, gentle warm light; the light does not change during the shot.\n"
         "CAMERA: Fixed camera, exactly the framing of the start frame, her whole body always in frame, no zoom, no pan, no tilt. One continuous shot, no internal cut.\n")
def shots(l):
    return ("SHOTS (in this order, filling the whole clip, follow the attached reference video for timing and exact movement):\n"
            + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
D1 = shots([
 "Starting in a wide stance facing the camera, hands low and relaxed, she turns to her right, gathering both hands in front of her chest.",
 "She opens both arms wide, the left arm stretching out to the side, then turns, pushing her right palm forward while the left arm curves up behind her head.",
 "She rises onto her right leg, left knee lifted high, the right arm curved high above her head, the left hand low at her hip, balancing calmly.",
 "She steps down and turns low, crossing her hands in front of her chest.",
 "She steps out into a wide stance, arms spreading low to the sides, then lifts one knee again with both hands held at her chest, still moving in the final frame.",
])
D2 = shots([
 "She steps down into a very wide low stance facing the camera, both arms stretched out to the sides at shoulder height.",
 "She sinks into a low horse stance and slowly circles both hands crossing in front of her chest, turning her waist.",
 "She shifts into a low bow stance to her left, hands guarding in front of her chest.",
 "In a long wide stance she opens her arms, one forward and one back, then pushes both palms forward low.",
 "She turns, stretching one arm far out to her left, the other hand at her chest, then sinks back into a wide low stance pushing both hands forward, still moving in the final frame.",
])
D3 = shots([
 "From the wide low stance she sinks very low into a long bow stance, one palm pressing down toward the stone, the other arm behind.",
 "She rises, both arms reaching forward, and steps through, turning her back slightly to the camera with one arm sweeping up high.",
 "She lifts one knee and balances on one leg, both arms rising and curving upward.",
 "Closing: standing on her left leg with the right knee lifted, the right arm curved high above her head and the left hand held in front of her chest, she turns to face the camera and holds this pose calmly, breathing, until the final frame.",
])
PR = [CHAR + SCENE + D1 + TAIL, CHAR + SCENE + D2 + TAIL, CHAR + SCENE + D3 + TAIL]
REF = "mina-taichi-mau-v5b-truoc.png;mina-taichi-mau-v5.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","d1-khung-dau.png","",REF,"mau-d1-000-092-net.mp4",PR[0]],
        [2,"d2","video/d2.mp4","@cuoi:1","",REF,"mau-d2-092-184-net.mp4",PR[1]],
        [3,"d3","video/d3.mp4","@cuoi:2","",REF,"mau-d3-184-275-net.mp4",PR[2]]]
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
 "turned slightly to one side, both hands resting lightly in front of her waist, weight on one leg, calm face. Setting: a wide courtyard of smooth grey stone slabs on a hillside, a small old Chinese pavilion with a curved dark-tiled roof and red pillars to one side behind her, "
 "peach trees in full pink blossom around the courtyard, a low white stone balustrade and soft blue spring hills far behind, a few pink petals in the air, soft bright clear spring morning sunlight. Fully clothed, tasteful. Real photo, no text, no logos.")
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows([["stt","ten_file","ty_le","gui_kem","prompt"],
        [1,"d1-khung-dau.png","9:16","mina-taichi-mau-v5b-truoc.png;mina-taichi-mau-v5.png;the-mau-0s.png",a]])
print("ok")
