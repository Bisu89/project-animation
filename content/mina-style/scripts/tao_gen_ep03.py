# EP03: Mina làm lại reel goc/style-goc-03.mp4 (28,2 s, showroom). Lấy 0–19,5 s (bỏ cận tay chỉ mô hình 19,5–26 và đoạn cuối). 2 clip: d1 mẫu 0–9,9; d2 @cuoi:1 mẫu 9,9–19,5.
# Cách giữ mặt Mina (học từ EP02 lần 2): máy ngang tầm mắt cách ~3 m + mẫu nét vẽ thô (-tho.mp4).
# Nhạc: nhac-goc-02 (reel có lời nói). Ảnh mặt gửi kèm, vòng 1 theo ảnh mẫu v3. Mina không nói, chỉ cười.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep03-office-chic")
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, keep her EXACTLY: her face must stay identical to the close-up face reference photo in every frame "
 "(same eye shape, nose, lips, slim V-shaped jawline, never rounder), dark brown almond eyes, natural brows, small stud earrings, polished light makeup, long straight black hair in a sleek high ponytail. "
 "Dramatic curvy hourglass figure, very large full round bust, very tiny waist, very wide rounded hips, long legs. Outfit, unchanged in every frame: a cropped olive-brown tailored blazer with puffed shoulders "
 "and sleeves pushed below the elbows, cinched at the waist and worn open; under it a body-hugging khaki-taupe stretch-knit midi pencil dress with a low wide square neckline, back slit, reaching mid-calf; "
 "thick, fully opaque fabrics; nude pointed pumps. Empty hands, nothing in her hands.\n")
SCENE = ("SCENE: Exactly as the start frame: the bright, modern, empty lobby of a new apartment sales gallery: glossy pale grey marble floor, warm wooden slat ceiling with spotlights, tall glass doors and glass walls, "
 "a large backlit city map on the wall, and a big glass-cased architectural scale model of white high-rise towers on a low wooden stand. No other people.\n"
 "LIGHT: Bright even daylight from the glass walls plus warm ceiling spots; the light does not change.\n"
 "CAMERA: Handheld smartphone held at HER EYE LEVEL (never a low angle looking up at her), always about three metres away: when she walks toward the camera the camera walks backward at the same pace, "
 "so her face never gets close or distorted; it may turn with her like the reference video but stays at eye level. Her body from head to at least the knees in frame, never a close-up of any body part, no zoom, no wide-angle distortion.\n")
def shots(l):
    return ("SHOTS (in this order, filling the whole clip, follow the attached reference video for timing and exact body movement, but keep the eye-level camera described above):\n"
            + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
D1 = shots([
 "Starting as in the start frame, looking back over her shoulder at the camera, she turns around to face the camera and takes a step toward it with a confident smile.",
 "Facing the camera, she opens both arms wide to the sides at waist height, palms up, presenting the grand lobby around her like a hostess, swaying her hips slightly.",
 "She gestures to her left with an open hand, then turns her body to her left toward the big backlit wall map, glancing back at the camera over her shoulder with a smile.",
 "She walks a few steps toward the map, pointing at it with her right hand, still moving in the final frame.",
])
D2 = ("SHOTS (ONE continuous take, no cuts, no scene changes, eye-level camera following her, calm natural pace):\n"
 "  1) Continuing from the start frame in front of the backlit wall map, she sweeps her right hand gracefully across the map, presenting it, and glances back at the camera with a smile.\n"
 "  2) She turns and walks a few steps to the glass-cased architectural scale model of white high-rise towers nearby, the camera following at eye level about three metres away.\n"
 "  3) She leans forward slightly over the model from her side, admiring the towers, then points at the tallest tower with an open hand.\n"
 "  4) She straightens up, turns to the camera and presents the model with both hands at chest height, a confident charming closed-mouth smile, still in the final frame.\n")
TAIL = ("PHYSICS: Real walking in high heels on marble, feet never slide or teleport, the knit dress clings and moves naturally, the ponytail swings with her turns. Hands keep five fingers.\n"
 "EXPRESSION: Confident, charming, soft closed-mouth smiles or a small smile, never talking, lips not moving as if speaking, never a wide open laugh; the face never changes shape.\n"
 "RULES: The attached reference video is only a black-and-white line drawing of a DIFFERENT woman, copy ONLY her body movement, timing and the camera path. Never copy her face, hair or clothes. "
 "From the first to the last frame she stays exactly the woman of the start frame and reference photos: same face, sleek high black ponytail, the olive-brown cropped blazer and khaki pencil dress. "
 "Never frame a close-up on any body part.\n"
 "STYLE: Real smartphone footage, slight sensor grain, natural colours, nothing glossy or CGI.\n"
 "AUDIO: Quiet lobby ambience, her heels clicking on marble, no music, no voice.\n"
 "NEGATIVE: no text, no talking, no second person, no morphing outfit, no see-through fabric, no objects appearing in her hands, no running, no jumping.")
D2_TAIL = TAIL.replace("The attached reference video is only a black-and-white line drawing of a DIFFERENT woman, copy ONLY her body movement, timing and the camera path. Never copy her face, hair or clothes. ", "").replace("NEGATIVE: no text,", "NEGATIVE: no text, no glasses, no cuts, no scene change,")
PR = [CHAR + SCENE + D1 + TAIL, CHAR + SCENE + D2 + D2_TAIL]
REF = "mina-mat-ep03.png;mina-style-ep03-truoc-v3.png;mina-style-ep03-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","d1-khung-dau-v3.png","",REF,"mau-d1-000-099-tho.mp4",PR[0]],
        [2,"d2","video/d2.mp4","@cuoi:1","",REF,"",PR[1]]]
CUT = {1: ("0", "9.9")}  # stt -> (cat_tu, cat_den) sau khi xem clip
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
