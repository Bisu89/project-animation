# EP10: Mina tập lại bài võ thái cực nhanh goc/taichi-goc-10.mp4 (8,0 s liền cảnh, đồ trắng, đá cao) trên ruộng bậc thang sương sớm. Đồ v9. 1 clip nét vẽ.
# Khóa nhân vật theo skill mina §2 (mina-mat-chuan đứng đầu). Chạy chat Tai Chi profile-7 (tài khoản mới).
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep10-rice-terraces")
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, keep her EXACTLY: her face identical to the close-up face reference photo in every frame "
 "(same eye shape, dark brown almond eyes, natural brows, same nose and lips, slim V-shaped jawline, never rounder, never becoming the woman of the reference video), small stud earrings, "
 "light makeup; long straight black hair in a high ponytail with a grey scrunchie that swings with her moves. A dramatic, glamorous hourglass figure exactly as in the reference photos: "
 "a very large, full, round bust, a very tiny waist, very wide hips, very full round lifted glutes, shapely legs; soft feminine arms and shoulders, NOT muscular. "
 "Outfit: a pure-white tai chi suit: long-sleeved jacket with a small mandarin collar and white knotted frog buttons, tailored closely over her very large full bust and nipped in tight "
 "at her tiny waist, sleeves loose and flowing; white high-waisted wide-leg trousers fitted over her hips, loose and gathered softly at the ankles; white soft cloth shoes; thick, matte, "
 "fully opaque cotton-linen (not see-through, not shiny).\n")
SCENE = ("SCENE: Exactly as the start frame: a wide flat grassy stone terrace edge high on a hillside of layered green rice terraces filled with water that reflect the sky, "
 "soft white morning mist drifting in the valleys below, misty blue mountains far behind, a small old wooden Chinese farmhouse with a dark tiled roof on one side. The mist drifts slowly.\n"
 "LIGHT: Soft bright early-morning light, a soft front fill so her face stays clearly lit; the light does not change during the shot.\n"
 "CAMERA: Fixed camera at chest height about 3 m away, exactly the framing of the start frame, her whole body always in frame including her raised foot during the high kick, "
 "no zoom, no pan, no tilt. One continuous shot, no internal cut.\n")
def shots(l):
    return ("SHOTS (in this order, filling the whole clip, follow the attached reference video for timing and exact movement):\n"
            + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
D1 = shots([
 "Standing turned to her right, she does one small light hop forward.",
 "She swings one straight leg up in a high front kick, the leg rising straight up beside her head, then brings it down into a high knee lift.",
 "She sweeps one arm up high, then drops into a low stance with both hands raised in front of her face, palms forward.",
 "She springs up with one knee drawn high, lands into a bow stance and strikes forward with one hand.",
 "She sinks into a long low lunge, lifts one knee, steps into a bow stance with a small hop, then pushes one palm forward in a deep bow stance.",
 "Closing: in a low wide stance with both hands guarding in front of her chest, she holds the pose calmly until the final frame.",
])
TAIL = ("PHYSICS: Feet only move when she steps or hops; the standing foot stays planted, never slides or teleports. The loose sleeves and the very wide trouser legs swing and snap "
 "with her movements. Body proportions never change. Hands keep five fingers.\n"
 "EXPRESSION: Calm, focused, a soft closed-mouth smile, never a wide open laugh; eyes follow the leading hand.\n"
 "RULES: This is fast, athletic tai chi wushu: crisp kicks, hops and deep stances with bursts of power, at natural real speed, filling the whole 10 seconds; she never stands idle, "
 "waits or sways. The attached reference video is only a black-and-white line drawing of a DIFFERENT woman: copy ONLY her movement and timing, performed as ONE continuous take, "
 "never her face, hair, clothes, the dark stage, camera moves, cuts or any text. From the first to the last frame she stays exactly the woman of the start frame and reference photos. "
 "The camera stays fixed and wide, her whole body always in frame, no zoom-in, no close-up, no motion blur.\n"
 "STYLE: Photorealistic real live-action footage, natural real-time speed, vertical 9:16, natural colours, slight grain, nothing glossy or CGI.\n"
 "AUDIO: Soft morning breeze, distant birds, her cloth shoes on stone, the snap of her sleeves; no music, no speech.\n"
 "NEGATIVE: no facial drift or identity change, no rounder face, no change of hairstyle or outfit, no body proportion change, no muscular body, no see-through fabric, "
 "no extra or malformed fingers, no extra limbs, no clothing deformation, no objects appearing or vanishing, no second person, no camera movement, no internal cut, no slow motion, "
 "HOP, feet never slide or teleport, no text, no watermark, no logo.")
NOHOP = TAIL.replace("HOP", "no jumps or kicks"); ONEHOP = TAIL.replace("HOP", "only the one small light hop, no kicks")
PR = [CHAR + SCENE + D1 + TAIL.replace("HOP", "only the hops and the one high kick of the reference, legs keep natural length and shape")]
REF = "mina-mat-chuan.png;mina-taichi-mau-v9-truoc.png;mina-taichi-mau-v9.png"
MAU = ["mau-d1-000-080-net.mp4"]
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
CUT = {"1": ("0", "9.3")}  # stt -> (cat_tu, cat_den) sau khi xem clip
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for k in range(1):
        x = [k+1, f"d{k+1}", f"video/d{k+1}.mp4", "d1-khung-dau.png" if k == 0 else f"@cuoi:{k}", "", REF, MAU[k], PR[k]]
        x = x + [""] * (len(cols) - len(x))
        if str(k+1) in CUT: x[11], x[12] = CUT[str(k+1)]
        w.writerow(x)
print("ok")
