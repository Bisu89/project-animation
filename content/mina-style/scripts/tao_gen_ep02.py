# EP02 (lần 2, 2026-12-23: lần 1 mặt không phải Mina + vòng 1 chưa đủ → khung đầu v3 thấy mặt, ảnh mặt gửi kèm, mẫu từ 2,0 s).
# EP02: Mina đi lại reel goc/style-goc-02.mp4 (18,3 s, váy satin kem, đường quê dưới núi). 2 clip: d1 mẫu 0–9,9; d2 @cuoi:1 mẫu 9,9–18,3. Chat chung series (muse-chat.json chép từ EP01).
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep02-satin-mountain")
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, keep her EXACTLY: her face must stay identical to the close-up face reference photo in every frame (same eye shape, nose, lips, slim V-shaped jawline, never rounder), same face, dark brown almond eyes, natural brows, soft lips, "
 "small stud earrings, light makeup, long loose black hair in soft waves falling down her back, no cap, no sunglasses. Dramatic curvy hourglass figure, very large full round bust, very tiny waist, "
 "wide rounded hips, long legs. Outfit, unchanged in every frame: a long cream-champagne satin slip maxi dress with a tiny pale floral print, thin spaghetti straps and a draped cowl "
 "neckline, thick and fully opaque (never see-through), hem at her ankles; flat beige sandals. A pastel-pink insulated tumbler in her right hand the whole time, one tumbler only, never appearing or disappearing.\n")
SCENE = ("SCENE: Exactly as the start frame: a quiet narrow asphalt country road in southern Vietnam with faded yellow centre dashes, tall dry golden grass and green shrubs and trees on both sides, "
 "wooden utility poles with wires, a big green forested mountain behind, bright blue sky with white clouds. No cars, no other people.\n"
 "LIGHT: Bright sunny late morning, warm natural sunlight, crisp real shadows; the light does not change.\n"
 "CAMERA: Handheld smartphone held by a friend at HER EYE LEVEL (never a low angle looking up at her), always about three metres away: when she walks toward the camera the camera walks backward at the same pace, "
 "so her face never gets close or distorted; it may circle to her side like the reference video but stays at eye level. Her body from head to at least the knees in frame, never a close-up of any body part, no zoom, no wide-angle distortion.\n")
def shots(l):
    return ("SHOTS (in this order, filling the whole clip, follow the attached reference video for timing and exact body movement, but keep the eye-level camera described above):\n"
            + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
D1 = shots([
 "Starting as in the start frame, looking back over her shoulder at the camera, she turns her body to face the camera as the camera circles to her front, and walks toward it with a soft smile.",
 "She stretches her left arm out wide to the side playfully while walking, the tumbler held low in her right hand, then twirls slowly half around, the satin dress swinging.",
 "She walks on along the road edge in profile, then turns toward the camera, lifts her left hand and runs it through her hair at the top of her head, smiling, still moving in the final frame.",
])
D1 = D1.replace(", still moving in the final frame.\n", ".\n") + "  4) She lowers her hand and walks toward the camera, then lifts her face up to the sky with eyes half closed, still moving in the final frame.\n"
D2 = ("SHOTS (ONE continuous take, no cuts, no scene changes, same stretch of road as the start frame, eye-level camera, calm natural pace):\n"
 "  1) Continuing from the start frame, she lets her hair settle, turns around to face the camera and walks slowly toward it along the road, a soft closed-mouth smile.\n"
 "  2) She stops at the grassy roadside, turns her head to look out over the golden field and the trees, the breeze moving her hair.\n"
 "  3) She turns back to the camera, tucks a strand of hair behind her ear with her left hand and smiles gently.\n"
 "  4) She takes two slow steps toward the camera and stands relaxed in a soft S-curve, the tumbler at her side, smiling at the camera in the final frame.\n")
TAIL = ("PHYSICS: Real relaxed walking in flat sandals, feet never slide or teleport, the satin dress drapes and swings naturally and catches the sunlight, the loose hair moves in a light breeze. "
 "Hands keep five fingers, the tumbler keeps its shape and colour.\n"
 "EXPRESSION: Happy and confident: soft closed-mouth smiles or a small gentle smile showing a little teeth, never a wide open laugh, never squinting; the face never changes shape.\n"
 "RULES: The attached reference video is only a black-and-white line drawing of a DIFFERENT woman, copy ONLY her body movement, walking rhythm, timing and the camera path. "
 "Never copy her face, hair colour, sunglasses or clothes. From the first to the last frame she stays exactly the woman of the start frame and reference photos: same face, long loose black hair, "
 "the cream satin slip maxi dress, the pink tumbler. Never frame a close-up on any body part.\n"
 "STYLE: Real smartphone summer OOTD footage, slight sensor grain, natural colours, nothing glossy or CGI.\n"
 "AUDIO: Light breeze in the grass, birds, her soft footsteps, no music, no voice.\n"
 "NEGATIVE: no text, no sunglasses, no cap, no second person, no cars, no morphing dress, no see-through fabric, no extra tumbler, no running, no jumping.")
D2_TAIL = TAIL.replace("The attached reference video is only a black-and-white line drawing of a DIFFERENT woman, copy ONLY her body movement, walking rhythm, timing and the camera path. Never copy her face, hair colour, sunglasses or clothes. ", "")
PR = [CHAR + SCENE + D1 + TAIL, CHAR + SCENE + D2 + D2_TAIL.replace('NEGATIVE: no text, no sunglasses,', 'NEGATIVE: no text, NO GLASSES OR SUNGLASSES EVER, bare eyes, no cuts, no scene change,')]
REF = "mina-mat-ep02.png;mina-style-ep02-truoc-v3.png;mina-style-ep02-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
D3 = ("SHOTS (ONE continuous take, no cuts, no scene changes, same road as the start frame, eye-level camera about three metres away, calm natural pace):\n"
 "  1) Continuing from the start frame, she walks along the road edge in profile, then turns toward the camera, lifts her left hand and runs it through her hair at the top of her head, smiling softly.\n"
 "  2) She lowers her hand, turns and walks a few steps down the road, tossing her head so her long hair flips in the breeze, then glances back over her shoulder with a smile.\n"
 "  3) She turns around and walks slowly toward the camera, then stops at the grassy roadside, looking out over the golden field for a moment.\n"
 "  4) She turns back to the camera and stands relaxed in a soft S-curve, the tumbler at her side, a gentle closed-mouth smile at the camera in the final frame.\n")
rows = [[1,"d1","video/d1-v4.mp4","d1-khung-dau-v3.png","",REF,"mau-d1-020-119-tho.mp4",PR[0]],
        [2,"d2","video/d2-v5.mp4","@cuoi:1","",REF,"",PR[1]],
        [3,"d3","video/d3.mp4","@cuoi:1","",REF,"",CHAR + SCENE + D3 + D2_TAIL.replace('NEGATIVE: no text, no sunglasses,', 'NEGATIVE: no text, NO GLASSES OR SUNGLASSES EVER, bare eyes, no cuts, no scene change,')]]
CUT = {1: ("0", "4.0")}  # d3 nối từ d1 giây 4,0 (sau đó d1 có kính)
CUT_D1_DUNG = ("0", "4.0")
CUT.update({})  # stt -> (cat_tu, cat_den) sau khi xem clip
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
