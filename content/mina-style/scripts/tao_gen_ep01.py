# EP01: Mina đi lại reel OOTD goc/style-goc-01.mp4 (bỏ 1,5 s đầu quay sát lưng). 2 clip: d1 mẫu 1,55–11,55; d2 @cuoi:1 mẫu 11,5–18,2.
import csv, os, json
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep01-white-wide-leg")
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, keep her EXACTLY: same face, dark brown almond eyes, natural brows, soft lips, "
 "small stud earrings, light makeup, long straight black hair in a high ponytail pulled through the back of a plain black baseball cap. Curvy hourglass figure, large full "
 "rounded bust, very small waist, wide rounded hips, long legs. Outfit, unchanged in every frame: black fitted spaghetti-strap cami crop top in thick matte opaque fabric; "
 "high-waisted very wide-leg creamy WHITE tailored trousers in thick, matte, fully opaque fabric (never see-through) with pressed creases, hems almost touching the ground; "
 "black strappy high-heel sandals. A black smartphone in her right hand the whole time, one phone only, never appearing or disappearing.\n")
SCENE = ("SCENE: Exactly as the start frame: a brand-new empty asphalt road with white dashed lane markings, a kerb with red-and-white paint, green grass strips, young palm trees "
 "and classic multi-globe black street lamps along the roadside, flat open land and a green fence far away. No cars, no other people.\n"
 "LIGHT: Soft overcast late afternoon, pale grey-blue sky, diffuse light, the light does not change during the shot.\n")
CAM1 = "CAMERA: Handheld smartphone held by a friend walking behind her at the same pace, chest height, keeping her whole body from cap to heels in frame at about the same size, gentle natural handheld sway, no zoom, no cuts.\n"
CAM2 = "CAMERA: Handheld smartphone at chest height, slowly stopping as she stops, her whole body from cap to heels always in frame, gentle natural handheld sway, no zoom, no cuts.\n"
def shots(l):
    return ("SHOTS (in this order, filling the whole clip, follow the attached reference video for timing and exact movement):\n"
            + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
D1 = shots([
 "Seen from behind, she walks slowly and elegantly away down the middle of the road in her heels, one foot placed in front of the other, hips swaying softly, the very wide white trouser legs swinging and flowing with each step.",
 "She keeps walking at the same relaxed pace, arms swinging lightly, the phone in her right hand.",
 "Still walking, she lifts her left hand and lightly touches the side of her hair under the cap, then lowers it.",
 "She keeps walking away calmly, still walking in the final frame.",
])
D2 = shots([
 "Seen from behind, she takes a few more slow steps down the road, then slows down.",
 "She stops, raises the phone in front of her chest and looks down at it, slowly turning her body to her left so she is seen in profile.",
 "She keeps turning gently until she is three-quarters toward the camera, head lowered to the phone, a soft relaxed smile, her free hand resting at her waist.",
 "She lifts her head slightly, then slowly turns her shoulders back to her right, standing still and relaxed with the phone in her hands in the final frame.",
])
TAIL = ("PHYSICS: Real walking in high heels, heels land and roll naturally, feet never slide or teleport, the trouser fabric is heavy and swings and settles naturally with each step, "
 "the ponytail sways gently. Hands keep five fingers, the phone keeps its shape.\n"
 "EXPRESSION: Calm, confident, natural, not posing at the camera.\n"
 "RULES: The attached reference video is only a black-and-white line drawing of a DIFFERENT woman, copy ONLY her body movement, walking rhythm and timing, as ONE continuous take "
 "with no cuts or dissolves. Never copy her face, hair, clothes or the background. From the first to the last frame she stays exactly the woman of the start frame and reference photos: "
 "same face, black cap with high black ponytail, black cami crop top, very wide white trousers. Camera never zooms in, never frames close-up on any body part.\n"
 "STYLE: Real smartphone street-style OOTD footage, slight sensor grain, natural colours, nothing glossy or CGI.\n"
 "AUDIO: Light breeze, her heels clicking softly on asphalt, no music, no voice.\n"
 "NEGATIVE: no text, no logo on the cap, no second person, no cars, no cuts, no morphing outfit, no see-through fabric, no extra phone, no jumping, no running.")
PR = [CHAR + SCENE + CAM1 + D1 + TAIL, CHAR + SCENE + CAM2 + D2 + TAIL]
REF = "mina-style-ep01-truoc.png;mina-style-ep01-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","d1-khung-dau.png","",REF,"mau-d1-015-115-net.mp4",PR[0]],
        [2,"d2","video/d2.mp4","@cuoi:1","",REF,"mau-d2-115-182-net.mp4",PR[1]]]
CUT = {1: ("0", "9.9")}  # stt -> (cat_tu, cat_den) sau khi xem clip
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
mc = os.path.join(E, "muse-chat.json")
if not os.path.exists(mc):
    json.dump({"series": "Mina Style", "profile": "chrome-profile-7", "port": 9342, "browser": "chrome",
     "intro": "Chat riêng cho series Mina Style (reel dọc 9:16, phối đồ OOTD). Tôi sẽ gửi từng yêu cầu tạo video kèm ảnh khung đầu, ảnh nhân vật và một video mẫu động tác. Tin này chỉ mở chat, hãy trả lời OK, chưa tạo video.",
     "video_spec": "Photorealistic vertical 9:16 street-style fashion video, 10 seconds, real live-action speed. Only one adult woman. No generated text or watermark.",
     "clip_qa": "", "url": "", "upload_wait_ms": 30000}, open(mc, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
