# EP06: Mina làm lại reel goc/style-goc-06.mp4 (13,9 s, bờ hồ thông, quay liền, máy đi vòng). d1 mẫu thô 0–9,9;
# d2 @cuoi:1 KHÔNG gửi video mẫu. Kính mắt mèo SUỐT video, áo len kem cầm tay suốt. Nhạc nhac-goc-02 (nhạc gốc reel là bài hát thương mại).
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep06-lakeside-cream")
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, keep her EXACTLY: her face identical to the close-up face reference photo in every frame "
 "(slim V-shaped jawline, same nose and lips, never rounder), red lips, ALWAYS wearing the same black cat-eye sunglasses in every single frame, thin gold pendant necklace, "
 "long glossy black hair worn down in big soft loose waves. Dramatic curvy hourglass figure, very large full round bust, very tiny waist, very wide rounded hips. Outfit, unchanged in every frame: "
 "a cream-white bodycon dress in thick ribbed knit with thin spaghetti straps and a modest scoop neckline, hem just above the knee; thick, fully opaque fabric; tan suede ankle boots. "
 "She ALWAYS carries the same chunky cream cable-knit cardigan folded over her left forearm, in every frame; it never disappears or changes shape. Nothing else in her hands.\n")
SCENE = ("SCENE: Exactly as the start frame: the grassy shore of a still mountain lake in Da Lat, deep-blue water with mirror reflections, a far shore of tall dark-green pine trees and lawn, "
 "clear deep-blue sky. A light breeze. No other people.\n"
 "LIGHT: Bright clear morning sun, crisp, high contrast; the light does not change.\n"
 "CAMERA: Handheld smartphone at HER EYE LEVEL about two to three metres away, framing her from the top of her head to just above the knee, stepping back as she walks closer, gentle natural handheld sway, "
 "no zoom, no close-up of any body part, ONE continuous take with no cuts, no transitions, no zoom effects, no picture-in-picture.\n")
D1 = ("SHOTS (in this order, filling the whole clip, follow the attached reference video for timing and body movement only, as one continuous take):\n"
 "  1) Starting as in the start frame, she walks slowly towards the camera along the lake shore, hips swaying, the cardigan over her forearm, smiling.\n"
 "  2) The camera circles slowly around her as she turns away, showing her back and her long black waves against the lake.\n"
 "  3) She keeps turning and walks a few steps with her back three-quarters to the camera, glancing over her shoulder.\n"
 "  4) She turns back to face the camera and walks towards it again with a confident smile, still moving in the final frame.\n")
D2 = ("SHOTS (ONE continuous take, no cuts, same lake shore, eye-level camera, calm natural pace):\n"
 "  1) Continuing from the start frame, she slows down and stops, standing three-quarters to the camera, the cardigan over her forearm.\n"
 "  2) She turns her body slowly to the side, showing her S-curve silhouette in the ribbed dress, and looks out over the lake.\n"
 "  3) She glances back over her shoulder at the camera with a soft smile, touching her hair lightly with her free hand.\n"
 "  4) She turns to face the camera in a relaxed S-curve, smiling, still in the final frame.\n")
TAIL = ("PHYSICS: Natural walking, feet never slide, the knit dress moves naturally, the breeze lifts her hair. Hands keep five fingers. The sunglasses stay on her face and the cardigan stays over her forearm the whole time.\n"
 "EXPRESSION: Confident, charming, soft closed-mouth smiles or a small smile, never a wide open laugh; the face never changes shape.\n"
 "RULES: The attached reference video, if any, is only a black-and-white line drawing of a DIFFERENT woman: copy ONLY her body movement and timing, never her face, hair, clothes, "
 "camera moves, cuts or transition effects. From the first to the last frame she stays exactly the woman of the start frame and reference photos.\n"
 "STYLE: Real smartphone fashion footage, slight sensor grain, natural colours, nothing glossy or CGI.\n"
 "AUDIO: Light breeze, birds, calm lake ambience, no music, no voice.\n"
 "NEGATIVE: no text, never removing the sunglasses, never dropping the cardigan, no cuts, no transitions, no zoom or blur effects, no second person, no morphing outfit, no see-through fabric, "
 "no running, no jumping.")
PR = [CHAR + SCENE + D1 + TAIL, CHAR + SCENE + D2 + TAIL]
REF = "mina-mat-ep06.png;mina-style-ep06-truoc.png;mina-style-ep06-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","d1-khung-dau.png","",REF,"mau-d1-000-099-tho.mp4",PR[0]],
        [2,"d2","video/d2.mp4","@cuoi:1","",REF,"",PR[1]]]
CUT = {1: ("0", "9.9")}  # stt -> (cat_tu, cat_den) sau khi xem clip
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
