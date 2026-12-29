# EP08: Mina tập lại bài mẫu goc/taichi-goc-08.mp4 (21,5 s, liền một cảnh, người mẫu tóc dài) trước thác nước giữa rừng đá. Đồ v6. 3 clip nét vẽ. Chép từ EP04.
import csv, os
OUT = ("A long flowing pure-white tai chi overshirt in thin, lightweight, fluid cotton-silk (opaque, not see-through): mandarin collar, white knotted frog buttons down the front, "
 "tailored closely and smoothly over her large, full, rounded bust so its shape shows clearly and nipped in tight at her tiny waist, then opening below the waist into long split panels that "
 "fall to mid-calf and flutter and fly out with every movement, long wide sleeves; underneath, black wide-leg tai chi trousers, high-waisted and smoothly fitted over her rounded hips and glutes, "
 "then loose and flowing, gathered softly at the ankles; white soft cloth shoes.")
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep08-waterfall-rocks")
r = list(csv.reader(open(os.path.join(D, "..", "ep01-cloud-cliff", "gen-video.csv"), encoding="utf-8-sig")))
P = r[2][r[0].index("prompt")]
CHAR = P[:P.index("SCENE:")]
CHAR = CHAR[:CHAR.index("Tai chi suit of")].replace("Curvy hourglass figure,", "Curvy hourglass figure, a large full rounded bust,") + OUT + "\n"
CHAR = CHAR.replace("draping softly over the hips and thighs", "softly hugging and draping over her full rounded hips, glutes and thighs").replace(
    "clinging gently to her curves", "clinging gently to her full bust and tiny waist, showing her hourglass curves")
TAIL = P[P.index("PHYSICS"):].replace("Silk fabric and the sash ends react", "The long split panels of the white overshirt, the wide sleeves and the black trousers react").replace("soft mountain wind", "cool misty air from the waterfall").replace("Soft mountain wind", "The deep steady roar of the waterfall, splashing water, cool misty air")
SCENE = ("SCENE: Exactly as the start frame: she stands on a wide flat ledge of dark wet stone at the foot of a tall white waterfall that pours down a sheer dark rock cliff behind her, "
         "big dark mossy boulders around the pool, green ferns and trees on the rocky slopes at the sides, fine white mist drifting up from the falling water. The water falls continuously.\n"
         "LIGHT: Soft, even, cool overcast daylight, gentle and diffuse, a soft front fill light on her; the light does not change during the shot.\n"
         "CAMERA: Fixed camera, exactly the framing of the start frame, her whole body always in frame, no zoom, no pan, no tilt. One continuous shot, no internal cut.\n")
def shots(l):
    return ("SHOTS (in this order, filling the whole clip, follow the attached reference video for timing and exact movement):\n"
            + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
D1 = shots([
 "Starting in a wide low horse stance facing the camera, both arms stretched out wide to the sides, palms open and facing outward.",
 "She slowly draws both hands in and raises them in front of her face, palms facing forward, sinking a little lower.",
 "She rises slightly and pushes both palms slowly forward at chest height.",
 "She turns her waist to her right, the right hand leading forward and the left hand drawing back, then sinks into a long deep bow stance turned to her right side, one arm sweeping out.",
 "She turns back toward the camera into a wide low stance, both hands circling in front of her chest, still moving in the final frame.",
])
D2 = shots([
 "She shifts into a bow stance turned to her left, the right arm extended forward at shoulder height, the left hand near her chest.",
 "Facing the camera in a wide stance, she turns her waist and pushes one palm out to the side, the other hand guarding at her chest, her ponytail swinging.",
 "She sinks into a low stance to her left, pushing one palm far out.",
 "She turns around in one smooth continuous spin, ponytail and overshirt panels flying out, arms swinging around her body.",
 "Out of the spin she does one light turning hop, the left knee lifted high in front and both arms spread wide like wings, then lands softly into a long low bow stance with arms spread wide, still settling in the final frame.",
])
D3 = shots([
 "From the low bow stance she rises and steps in, the right arm sweeping up high above her head, the left hand low at her hip.",
 "She steps out wide, the high arm curving over her head, the other arm extended low to the side.",
 "She sinks into a wide low horse stance facing the camera and opens both arms wide out to the sides at shoulder height.",
 "Closing: she shifts into a wide bow stance, one arm extended out to the side and the other palm raised in front of her chest, and holds this pose calmly, breathing, the overshirt panels fluttering, until the final frame.",
])
TAIL = TAIL.replace("Only movement is copied from the reference video: face, body, outfit, place, light and camera come from the start frame and reference photos.",
 "The attached reference video is only a black-and-white line drawing of a DIFFERENT person (a man with long loose hair) doing the routine: copy ONLY the body movement and timing from it. "
 "Never copy his face, long loose hair, flat body, clothes or the camera moves. From the first to the last frame she stays exactly the woman of the start frame and reference photos: "
 "same face, high black ponytail with grey scrunchie, curvy hourglass body with large full bust, the long white split overshirt over black trousers. The camera stays fixed and wide, "
 "her whole body always in frame, no zoom-in, no close-up, no motion blur, no water droplets on the lens.").replace("her soft shoes on stone", "her soft shoes on wet stone")
NOHOP = TAIL.replace(", no jumps or kicks", ", only the one light turning hop")
PR = [CHAR + SCENE + D1 + TAIL, CHAR + SCENE + D2 + NOHOP, CHAR + SCENE + D3 + TAIL]
REF = "mina-taichi-mau-v6-truoc.png;mina-taichi-mau-v6.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","d1-khung-dau.png","",REF,"mau-d1-000-072-net.mp4",PR[0]],
        [2,"d2","video/d2.mp4","@cuoi:1","",REF,"mau-d2-072-156-net.mp4",PR[1]],
        [3,"d3","video/d3.mp4","@cuoi:2","",REF,"mau-d3-156-215-net.mp4",PR[2]]]
CUT = {"1": ("0", "9.9"), "2": ("0", "9.9"), "3": ("0", "9.0")}  # stt -> (cat_tu, cat_den) sau khi xem clip
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
a = list(csv.reader(open(os.path.join(D, "..", "ep01-cloud-cliff", "gen-anh.csv"), encoding="utf-8-sig")))[1][4]
a = a[:a.index("Body and outfit")] + ("Body and outfit exactly like the SECOND reference: curvy hourglass figure, a large, full, rounded, prominent bust, very small waist, very wide rounded hips, full round lifted glutes, "
 "strong shapely legs; " + OUT + " "
 "Use the THIRD reference ONLY for the pose, not for the face, body or clothes: a wide low horse stance facing the camera, both arms stretched out wide to the sides, "
 "palms open and facing outward, calm focused face. Setting: a wide flat ledge of dark wet stone at the foot of a tall white waterfall pouring down a sheer dark rock cliff behind her, "
 "big dark mossy boulders, green ferns and trees on the rocky slopes at the sides, fine white mist, soft even cool overcast daylight with a soft front fill light on her. Fully clothed, tasteful. Real photo, no text, no logos.")
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows([["stt","ten_file","ty_le","gui_kem","prompt"],
        [1,"d1-khung-dau.png","9:16","mina-taichi-mau-v6-truoc.png;mina-taichi-mau-v6.png;the-mau-0s.png",a]])
print("ok")
