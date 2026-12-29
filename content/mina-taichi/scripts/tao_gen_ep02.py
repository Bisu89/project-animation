# EP02: Mina tập lại bài mẫu goc/taichi-goc-02.mp4 (25,8 s) trong rừng trúc sương sớm. Khối nhân vật/luật lấy từ EP01.
import csv, os
OUT = 'Flowing pure-white tai chi suit in thin, lightweight, fluid silk (opaque, not see-through) with a soft sheen: long-sleeved jacket with mandarin collar and white knotted frog buttons, tailored closely and smoothly over her large, full, rounded bust so its shape shows clearly, and nipped in tight at her tiny waist, hem flaring softly over her hips, sleeves wide and flowing at the wrists; very wide-leg flowing palazzo trousers of the same thin silk, high-waisted and smoothly fitted over her rounded hips and glutes, then falling into very wide floaty legs that sweep the ground and swirl with every movement; no sash, no belt; white soft cloth shoes.'
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep02-bamboo-mist")
r = list(csv.reader(open(os.path.join(D, "..", "ep01-cloud-cliff", "gen-video.csv"), encoding="utf-8-sig")))
P = r[2][r[0].index("prompt")]
CHAR = P[:P.index("SCENE:")]
CHAR = CHAR[:CHAR.index("Tai chi suit of")].replace("Curvy hourglass figure,", "Curvy hourglass figure, a large full rounded bust,") + OUT + "\n"
CHAR = CHAR.replace("draping softly over the hips and thighs", "softly hugging and draping over her full rounded hips, glutes and thighs").replace(
    "clinging gently to her curves", "clinging gently to her full bust and tiny waist, showing her hourglass curves")
TAIL = P[P.index("PHYSICS"):].replace("Silk fabric and the sash ends react", "The thin silk, the wide sleeves and the very wide trouser legs react").replace("soft mountain wind", "soft forest breeze, birdsong, bamboo leaves rustling").replace("Soft mountain wind", "Soft forest breeze, birdsong, bamboo leaves rustling")
SCENE = ("SCENE: Exactly as the start frame: a smooth stone-paved clearing in a tall green bamboo forest, slender bamboo trunks rising on both sides, "
         "a soft morning mist drifting between the trunks, a few bamboo leaves on the stones. The mist drifts very slowly.\n"
         "LIGHT: Soft morning light with gentle sunbeams slanting through the bamboo from the upper right; the light does not change during the shot.\n"
         "CAMERA: Fixed camera, exactly the framing of the start frame, her whole body always in frame, no zoom, no pan, no tilt. One continuous shot, no internal cut.\n")
def shots(l):
    return ("SHOTS (in this order, filling the whole clip, follow the attached reference video for timing and exact movement):\n"
            + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
D1 = shots([
 "Starting in a wide low horse stance facing the camera, one palm raised beside her face and the other palm at her waist, she circles both hands slowly in front of her body (Cloud Hands), shifting her weight from side to side.",
 "She raises the right palm forward at face height and turns her torso to the left, sinking low into a side stance.",
 "Rising, she crosses both forearms in front of her chest, then turns to her right and opens both arms wide, front palm pushing out and rear arm stretched back, in a long bow stance.",
 "She swings her arms as she turns and draws her feet together, standing tall for a moment on one leg with both hands together in front of her chest.",
 "She sinks into a wide low horse stance facing the camera, both arms opening wide to the sides, palms down, still opening in the final frame.",
])
D2 = shots([
 "From the wide low horse stance, her right arm extends out to the right, palm out, left hand at her chest; she shifts her weight from right to left as both hands circle.",
 "She lunges to her left with the left arm extended far out to the left, then rises back to centre, crossing both hands in front of her chest, facing the camera.",
 "She turns to her left, then steps forward to the right, spreading both arms wide as she walks two slow steps.",
 "She lifts her right knee to hip height with both hands at her chest, lowers it and turns sideways.",
 "A small light springy hop on one leg with the right arm swinging up high above her head and the other leg lifted, still in the air in the final frame.",
])
D3 = shots([
 "She lands softly on one foot with the other knee lifted, then steps down as both arms spread wide.",
 "Her right arm rises straight up above her head, then she drops into a very wide low stance with both arms spread wide, one low to the left and one high to the right.",
 "Rising into a wide horse stance facing the camera, she crosses her hands at her chest, then lifts her right hand above her forehead, palm out, left hand at her chest.",
 "Closing: she slowly lowers the right hand to face height, palm out, while the left palm settles at her waist, sinking deeper into the calm horse stance, still gently settling in the final frame.",
])
NOHOP = TAIL.replace(", no jumps or kicks", ", no kicks, only the one small light hop")
PR = [CHAR + SCENE + D1 + TAIL, CHAR + SCENE + D2 + NOHOP, CHAR + SCENE + D3 + NOHOP]
REF = "mina-taichi-mau-v5b-truoc.png;mina-taichi-mau-v5.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","d1b-khung-dau.png","",REF,"mau-d1-00-087.mp4",PR[0]],
        [2,"d2","video/d2.mp4","@cuoi:1","",REF,"mau-d2-087-177.mp4",PR[1]],
        [3,"d3","video/d3.mp4","@cuoi:2","",REF,"mau-d3-177-258.mp4",PR[2]]]
CUT = {"1": ("0", "9.9"), "2": ("0", "9.9")}  # stt -> (cat_tu, cat_den) sau khi xem clip
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
a = list(csv.reader(open(os.path.join(D, "..", "ep01-cloud-cliff", "gen-anh.csv"), encoding="utf-8-sig")))[1][4]
a = a[:a.index("Body and outfit")] + ("Body and outfit exactly like the SECOND reference: curvy hourglass figure, a large, full, rounded, prominent bust, very small waist, very wide rounded hips, full round lifted glutes, "
 "strong shapely legs; " + OUT + " "
 "Use the THIRD reference ONLY for the pose, not for the face, body or clothes: a wide low horse stance "
 "facing the camera, knees bent and turned out, one palm raised beside her face, the other palm at her waist, calm focused face. Setting: a smooth stone-paved clearing in a tall green "
 "bamboo forest, slender bamboo trunks on both sides, soft morning mist drifting between them, a few bamboo leaves on the stones, soft morning light with sunbeams slanting from the "
 "upper right. Fully clothed, tasteful. Real photo, no text, no logos.")
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows([["stt","ten_file","ty_le","gui_kem","prompt"],
        [1,"d1b-khung-dau.png","9:16","mina-taichi-mau-v5b-truoc.png;mina-taichi-mau-v5.png;the-mau-0s.png",a]])
print("ok")
