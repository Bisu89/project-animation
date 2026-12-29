# EP04: Mina tập lại bài mẫu goc/taichi-goc-04.mp4 (24,7 s) trên bãi biển lúc chạng vạng xanh. Đồ v6. Khối nhân vật/luật lấy từ EP01.
import csv, os
OUT = ("A long flowing pure-white tai chi overshirt in thin, lightweight, fluid cotton-silk (opaque, not see-through): mandarin collar, white knotted frog buttons down the front, "
 "tailored closely and smoothly over her large, full, rounded bust so its shape shows clearly and nipped in tight at her tiny waist, then opening below the waist into long split panels that "
 "fall to mid-calf and flutter and fly out with every movement, long wide sleeves; underneath, black wide-leg tai chi trousers, high-waisted and smoothly fitted over her rounded hips and glutes, "
 "then loose and flowing, gathered softly at the ankles; white soft cloth shoes.")
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep04-ocean-dusk")
r = list(csv.reader(open(os.path.join(D, "..", "ep01-cloud-cliff", "gen-video.csv"), encoding="utf-8-sig")))
P = r[2][r[0].index("prompt")]
CHAR = P[:P.index("SCENE:")]
CHAR = CHAR[:CHAR.index("Tai chi suit of")].replace("Curvy hourglass figure,", "Curvy hourglass figure, a large full rounded bust,") + OUT + "\n"
CHAR = CHAR.replace("draping softly over the hips and thighs", "softly hugging and draping over her full rounded hips, glutes and thighs").replace(
    "clinging gently to her curves", "clinging gently to her full bust and tiny waist, showing her hourglass curves")
TAIL = P[P.index("PHYSICS"):].replace("Silk fabric and the sash ends react", "The long split panels of the white overshirt, the wide sleeves and the black trousers react").replace("soft mountain wind", "sea breeze, soft waves washing on the sand").replace("Soft mountain wind", "Sea breeze, soft waves washing on the sand")
SCENE = ("SCENE: Exactly as the start frame: a wide, flat, wet sandy beach at blue hour just after sunset, calm sea behind her with soft white waves rolling in, the whole scene in deep cool blue tones, "
         "the wet sand reflecting the sky. The waves roll in slowly.\n"
         "LIGHT: Soft, even blue-hour light, gentle and cool, a soft front fill light on her; the light does not change during the shot.\n"
         "CAMERA: Fixed camera, exactly the framing of the start frame, her whole body always in frame, no zoom, no pan, no tilt. One continuous shot, no internal cut.\n")
def shots(l):
    return ("SHOTS (in this order, filling the whole clip, follow the attached reference video for timing and exact movement):\n"
            + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
D1 = shots([
 "Standing loose and relaxed, she sways and turns slowly from side to side, arms hanging softly, the long split panels of her overshirt flying out in the sea breeze, and turns to face the camera.",
 "She raises her right forearm across above her brow, palm out, as if shading her eyes, then sinks into a wide low stance.",
 "In the low stance, her right arm sweeps up high and the left hand presses down; she shifts her weight from one leg to the other.",
 "She turns quickly in a full spin, one arm sweeping over her head and one knee lifting, the overshirt panels flaring out wide.",
 "She lands into a long low bow stance to her right, arms opening wide, still settling in the final frame.",
])
D2 = shots([
 "From the long low side stance with arms open, she shifts her weight across and sinks into a small crouching turn.",
 "She springs up into one light jumping front kick: one knee drawn up high, the other leg kicking forward in the air, arms spread wide, the overshirt flaring.",
 "She lands softly into a low stance, then raises one hand above her brow, palm out.",
 "She sinks into a very wide, very low stance, both hands pushing slowly forward at chest height.",
 "Rising a little into a wide horse stance facing the camera, she opens both arms wide out to the sides, then draws the hands back in towards her chest, still moving in the final frame.",
])
D3 = shots([
 "She steps into a forward bow stance to her right and pushes both palms forward to the right at chest height.",
 "She shifts her weight back and turns her torso, both arms sweeping across in front of her.",
 "Standing tall with her weight on the back leg, she reaches her left arm high on a diagonal behind her and extends the right hand forward, turning slowly.",
 "Closing: her left arm rises straight up high above her head, palm open, the right hand held out to the side at waist height, weight on the back leg, and she holds this pose calmly, the overshirt panels fluttering in the breeze, until the final frame.",
])
TAIL = TAIL.replace("Only movement is copied from the reference video: face, body, outfit, place, light and camera come from the start frame and reference photos.",
 "The attached reference video is only a black-and-white line drawing of a DIFFERENT person (a man) doing the routine: copy ONLY the body movement and timing from it. "
 "Never copy his face, short dark hair, flat body, clothes or the camera moves. From the first to the last frame she stays exactly the woman of the start frame and reference photos: "
 "same face, high black ponytail with grey scrunchie, curvy hourglass body with large full bust, the long white split overshirt over black trousers. The camera stays fixed and wide, "
 "her whole body always in frame, no zoom-in, no close-up, no motion blur, no water droplets on the lens.").replace("her soft shoes on stone", "her soft shoes on wet sand")
NOHOP = TAIL.replace(", no jumps or kicks", ", only the one light jumping kick")
PR = [CHAR + SCENE + D1 + TAIL, CHAR + SCENE + D2 + NOHOP, CHAR + SCENE + D3 + TAIL]
REF = "mina-taichi-mau-v6-truoc.png;mina-taichi-mau-v6.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","d1-khung-dau.png","",REF,"mau-d1-00-083-net.mp4",PR[0]],
        [2,"d2","video/d2.mp4","@cuoi:1","",REF,"mau-d2-083-165-net.mp4",PR[1]],
        [3,"d3","video/d3.mp4","@cuoi:2","",REF,"mau-d3-165-247-net.mp4",PR[2]]]
CUT = {"1": ("0", "9.9")}  # stt -> (cat_tu, cat_den) sau khi xem clip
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
 "turned slightly to one side, arms hanging softly, weight on one leg, calm face, the long split panels of the overshirt blowing out sideways in the sea breeze. Setting: a wide, flat, wet "
 "sandy beach at blue hour just after sunset, calm sea behind her with soft white waves, the whole scene in deep cool blue tones, wet sand reflecting the sky, soft front fill light on her. Fully clothed, tasteful. Real photo, no text, no logos.")
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows([["stt","ten_file","ty_le","gui_kem","prompt"],
        [1,"d1-khung-dau.png","9:16","mina-taichi-mau-v6-truoc.png;mina-taichi-mau-v6.png;the-mau-0s.png",a]])
print("ok")
