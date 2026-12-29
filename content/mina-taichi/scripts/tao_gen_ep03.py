# EP03: Mina tập lại bài mẫu goc/taichi-goc-03.mp4 (23,3 s) ở sân chùa mái cong trong sương. Khối nhân vật/luật lấy từ EP01.
import csv, os
OUT = 'Flowing pure-white tai chi suit in thin, lightweight, fluid silk (opaque, not see-through) with a soft sheen: long-sleeved jacket with mandarin collar and white knotted frog buttons, tailored closely and smoothly over her large, full, rounded bust so its shape shows clearly, and nipped in tight at her tiny waist, hem flaring softly over her hips, sleeves wide and flowing at the wrists; very wide-leg flowing palazzo trousers of the same thin silk, high-waisted and smoothly fitted over her rounded hips and glutes, then falling into very wide floaty legs that sweep the ground and swirl with every movement; no sash, no belt; white soft cloth shoes.'
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep03-temple-mist")
r = list(csv.reader(open(os.path.join(D, "..", "ep01-cloud-cliff", "gen-video.csv"), encoding="utf-8-sig")))
P = r[2][r[0].index("prompt")]
CHAR = P[:P.index("SCENE:")]
CHAR = CHAR[:CHAR.index("Tai chi suit of")].replace("Curvy hourglass figure,", "Curvy hourglass figure, a large full rounded bust,") + OUT + "\n"
CHAR = CHAR.replace("draping softly over the hips and thighs", "softly hugging and draping over her full rounded hips, glutes and thighs").replace(
    "clinging gently to her curves", "clinging gently to her full bust and tiny waist, showing her hourglass curves")
TAIL = P[P.index("PHYSICS"):].replace("Silk fabric and the sash ends react", "The thin silk, the wide sleeves and the very wide trouser legs react").replace("soft mountain wind", "soft mountain breeze, a distant temple bell, wind chimes").replace("Soft mountain wind", "Soft mountain breeze, a distant temple bell, wind chimes")
SCENE = ("SCENE: Exactly as the start frame: a wide courtyard of smooth grey stone slabs in front of an old Chinese mountain temple, a temple hall with sweeping curved eaves, red pillars and red lanterns "
         "behind her, half hidden in soft white fog, a bronze incense burner to one side with a thin thread of incense smoke. The fog drifts very slowly.\n"
         "LIGHT: Soft, even, misty morning daylight; the light does not change during the shot.\n"
         "CAMERA: Fixed camera, exactly the framing of the start frame, her whole body always in frame, no zoom, no pan, no tilt. One continuous shot, no internal cut.\n")
def shots(l):
    return ("SHOTS (in this order, filling the whole clip, follow the attached reference video for timing and exact movement):\n"
            + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
D1 = shots([
 "Starting in a wide low stance facing the camera, arms slightly open, she rises and stands tall on her left leg, right knee lifted, right arm sweeping up high in a curve above her head, left palm down at her hip.",
 "She sweeps down into a very low, long side stance to her right, weight sunk on the bent left leg, the right leg stretched out long, one arm reaching along the stretched leg and the other curved high.",
 "Shifting her weight, she rises into a wide horse stance facing the camera: right arm raised high and curved above her head, left palm pressing down at her waist, holding it calmly.",
 "Both arms open wide to the sides at shoulder height as she sinks low, then the left hand rises above her brow, palm out, while she turns her torso.",
 "She settles into the wide horse stance facing the camera, right palm forward at face height, left palm at her belly, still settling in the final frame.",
])
D2 = shots([
 "From the wide horse stance, she turns to her left and pushes the left palm low and forward into a long left bow stance.",
 "She shifts her weight back to the right, both hands crossing in front of her chest, then pushes both palms forward and out to the right.",
 "She opens both arms wide in the wide stance, then draws her feet together and raises both hands to face height, palms framing her face, standing tall.",
 "She lowers her hands to her chest and takes a slow step forward and to the side, hands low.",
 "Standing on her left leg, she raises her right arm high on a diagonal, then sinks down on the bent supporting leg with both hands drawn in at her chest, still sinking in the final frame.",
])
D3 = shots([
 "She sweeps down into a very low, long side stance to her left, the left arm reaching far out to the left along the stretched leg.",
 "Rising into a wide low horse stance facing the camera, her left arm extends out to the left, palm out, right hand at her chest; she shifts her weight slowly from side to side.",
 "Both arms reach forward and to the left, then the left palm comes up beside her face while the right arm opens out to the right.",
 "Closing: in the wide low horse stance facing the camera, she slowly opens both arms wide to the sides at shoulder height, palms out, and holds this pose calmly, breathing, until the final frame.",
])
PR = [CHAR + SCENE + D1 + TAIL, CHAR + SCENE + D2 + TAIL, CHAR + SCENE + D3 + TAIL]
REF = "mina-taichi-mau-v5b-truoc.png;mina-taichi-mau-v5.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","d1-khung-dau.png","",REF,"mau-d1-00-080.mp4",PR[0]],
        [2,"d2","video/d2.mp4","@cuoi:1","",REF,"mau-d2-080-158.mp4",PR[1]],
        [3,"d3","video/d3.mp4","@cuoi:2","",REF,"mau-d3-158-233.mp4",PR[2]]]
CUT = {"1": ("0.5", "9.9")}  # stt -> (cat_tu, cat_den) sau khi xem clip
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
a = list(csv.reader(open(os.path.join(D, "..", "ep01-cloud-cliff", "gen-anh.csv"), encoding="utf-8-sig")))[1][4]
a = a[:a.index("Body and outfit")] + ("Body and outfit exactly like the SECOND reference: curvy hourglass figure, a large, full, rounded, prominent bust, very small waist, very wide rounded hips, full round lifted glutes, "
 "strong shapely legs; " + OUT + " "
 "Use the THIRD reference ONLY for the pose, not for the face, body or clothes: a wide low stance "
 "facing the camera, knees bent and turned out, both arms slightly open and relaxed, calm focused face. Setting: a wide courtyard of smooth grey stone slabs in front of an old Chinese "
 "mountain temple, a temple hall with sweeping curved eaves, red pillars and red lanterns behind her, half hidden in soft white fog, a bronze incense burner to one side with a thin thread "
 "of incense smoke, soft even misty morning daylight. Fully clothed, tasteful. Real photo, no text, no logos.")
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows([["stt","ten_file","ty_le","gui_kem","prompt"],
        [1,"d1-khung-dau.png","9:16","mina-taichi-mau-v5b-truoc.png;mina-taichi-mau-v5.png;the-mau-0s.png",a]])
print("ok")
