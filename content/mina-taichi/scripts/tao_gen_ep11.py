# EP11: Mina tập lại bài thái cực nhanh goc/taichi-goc-11.mp4 (13,2 s liền cảnh, đêm) ở sân trúc đêm đèn lồng. Đồ v10 xanh nhạt (dáng chuẩn EP06). 2 clip nét vẽ.
# Khóa nhân vật theo skill mina §2 (mina-mat-chuan đứng đầu). Chạy chat Tai Chi profile-7 (tài khoản mới).
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep11-lantern-bamboo")
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, keep her EXACTLY: her face identical to the close-up face reference photo whenever it is visible "
 "(same eye shape, dark brown almond eyes, natural brows, same nose and lips, slim V-shaped jawline, never rounder, never becoming the woman of the reference video), small stud earrings, "
 "light makeup; long straight black hair in a high ponytail with a grey scrunchie that swings with her moves. A dramatic, glamorous hourglass figure exactly as in the reference photos: "
 "a very large, full, round bust, a very tiny waist, very wide hips, very full round lifted glutes, shapely legs; soft feminine arms and shoulders, NOT muscular. "
 "Outfit: a very pale powder-blue linen tai chi set exactly as in the outfit reference photos: a long relaxed shirt-jacket with a soft turned-down collar and button front, long loose sleeves, "
 "tailored smoothly over her full bust, tied tight at her tiny waist with two long thin linen ties whose ends hang to the knees and swing as she moves; very wide, long, high-waisted "
 "palazzo trousers of the same pale blue linen fitted over her hips then falling in wide floaty legs to the ankles; white soft cloth shoes; soft, matte, fully opaque linen (not see-through).\n")
SCENE = ("SCENE: Exactly as the start frame: at night in a quiet traditional Chinese courtyard paved with smooth dark grey stone, tall dense green bamboo on both sides and behind, "
 "glowing round red paper lanterns hanging from a dark wooden pavilion eave behind her. The bamboo leaves sway gently, the lanterns sway very slightly.\n"
 "LIGHT: Warm lantern glow mixed with soft cool moonlight, a soft front fill so her face and pale blue outfit stay clearly lit; the light does not change during the shot.\n"
 "CAMERA: Fixed camera at chest height about 3 m away, exactly the framing of the start frame, her whole body always in frame including her raised foot during kicks and her whole body in the jump, "
 "no zoom, no pan, no tilt. One continuous shot, no internal cut.\n")
def shots(l):
    return ("SHOTS (in this order, filling the whole clip, follow the attached reference video for timing and exact movement):\n"
            + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
D1 = shots([
 "From the deep low side lunge with both arms open, she rises, gathers her arms, and leaps up off one foot with the other knee drawn high and one arm swept up, landing softly.",
 "She sinks low, rises on one leg with a high knee lift and snaps a side kick out, then sets the foot down.",
 "She steps into a long bow stance, then launches one turning jump with arms flung wide and the loose trousers flaring, landing in a wide lunge.",
 "She drops into a low bow stance with arms crossed, lifts one knee with a forward hand strike, then turns into a long lunge sweeping one arm out.",
])
D2 = shots([
 "From the wide lunge she draws both arms back, shifts into a bow stance and raises one arm high.",
 "Standing on one leg, she turns with both arms sweeping up high over her head, steps down and turns, one arm waving softly through the air.",
 "She sinks all the way down into a very deep low side stance, one leg bent deeply and the other stretched long to the side, one arm sweeping low along the extended leg.",
 "Closing: staying in that deep low side stance, her hands flow slowly in soft circles and settle with one palm pushing forward and the other guarding, then she holds calmly until the final frame.",
])
TAIL = ("PHYSICS: Feet only move when she steps or hops; the standing foot stays planted, never slides or teleports. The loose sleeves and the very wide trouser legs swing and snap "
 "with her movements. Body proportions never change. Hands keep five fingers.\n"
 "EXPRESSION: Calm, focused, a soft closed-mouth smile, never a wide open laugh; eyes follow the leading hand.\n"
 "HEAD AND TURNS: Her head always turns together with her body. When a move turns her body sideways or away from the camera, her head turns with it and the camera sees her profile, her back and the back of her head with the ponytail, exactly like the reference video; she never twists her head back over her shoulder to look at the camera and never keeps her face toward the camera while her body faces away. Her face is only shown where the reference faces the camera.\n"
 "RULES: This is fast, athletic tai chi wushu: crisp kicks, jumps and deep stances with bursts of power, at natural real speed, filling the whole 10 seconds; she never stands idle, "
 "waits or sways. The attached reference video is only a black-and-white line drawing of a DIFFERENT woman: copy ONLY her movement and timing, performed as ONE continuous take, "
 "never her face, hair, clothes, the dark stage, camera moves, cuts or any text. From the first to the last frame she stays exactly the woman of the start frame and reference photos. "
 "The camera stays fixed and wide, her whole body always in frame, no zoom-in, no close-up, no motion blur.\n"
 "STYLE: Photorealistic real live-action footage, natural real-time speed, vertical 9:16, natural colours, slight grain, nothing glossy or CGI.\n"
 "AUDIO: Soft night breeze in the bamboo, crickets, her cloth shoes on stone, the snap of her sleeves; no music, no speech.\n"
 "NEGATIVE: no facial drift or identity change, no rounder face, no change of hairstyle or outfit, no body proportion change, no muscular body, no see-through fabric, "
 "no extra or malformed fingers, no extra limbs, no clothing deformation, no objects appearing or vanishing, no second person, no camera movement, no internal cut, no slow motion, "
 "HOP, feet never slide or teleport, no text, no watermark, no logo.")
NOHOP = TAIL.replace("HOP", "no jumps or kicks"); ONEHOP = TAIL.replace("HOP", "only the one small light hop, no kicks")
PR = [CHAR + SCENE + D1 + TAIL.replace("HOP", "only the jumps and kicks of the reference, legs keep natural length and shape"),
      CHAR + SCENE + D2 + TAIL.replace("HOP", "no jumps, legs keep natural length and shape")]
REF = "mina-mat-chuan.png;mina-taichi-mau-v10-truoc.png;mina-taichi-mau-v10.png"
MAU = ["mau-d1-000-066-net.mp4", "mau-d2-066-132-net.mp4"]
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
CUT = {"1": ("0", "9.9"), "2": ("0.04", "9.2")}  # stt -> (cat_tu, cat_den) sau khi xem clip
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for k in range(2):
        x = [k+1, f"d{k+1}", f"video/d{k+1}.mp4", "d1-khung-dau.png" if k == 0 else f"@cuoi:{k}", "", REF, MAU[k], PR[k]]
        x = x + [""] * (len(cols) - len(x))
        if str(k+1) in CUT: x[11], x[12] = CUT[str(k+1)]
        w.writerow(x)
print("ok")
