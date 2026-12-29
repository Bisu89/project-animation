# Mina Running EP01 Night Track Run. 2 clip lien canh: d1 khung GPT, d2 @cuoi:1.
# KHONG gui video mau: reel selfie sat mat (bai hoc Style EP09: Muse chep mat nguoi mau) + vet mo toi tren ao chay theo nguoi.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep01-night-track")
CHAR = ("CHARACTER: The adult young East Asian woman from the start frame and reference photos, keep her EXACTLY: her face identical to the close-up face reference photo "
 "(slim V-shaped jawline, never rounder, dark brown almond eyes, natural brows, same nose and lips), light makeup; long black hair in a high ponytail. Curvy hourglass figure "
 "exactly as in the reference photos, proportions never change. ALWAYS wearing, in every single frame: the dusty blue short-sleeve fitted running T-shirt with a small collar "
 "notch, thick matte fully opaque fabric covering her chest and midriff; navy split running shorts over fitted inner shorts; white running shoes; white wireless earbuds in "
 "both ears; a black square sports watch with a white strap on her left wrist.\n")
SCENE = ("SCENE: Exactly the start frame: an outdoor athletics stadium at night, brick-red running track with white lane lines, green infield, tall floodlights, black sky, dim "
 "empty stands, two tiny blurred runners very far behind who never come closer. No numbers or signs.\n"
 "LIGHT: White stadium floodlights as in the start frame.\n"
 "CAMERA: One continuous selfie-video take. She films herself: her RIGHT arm stays stretched out to the lower left edge of the frame holding the camera at her eye level, and the "
 "phone is never visible. The camera travels with her at exactly her running speed, so her head and torso stay about the same size and place in the frame while the track, lane "
 "lines and floodlights steadily recede behind her. Small natural handheld bounce with each step. Never closer than the start frame, never a face close-up, never from below, no cut.\n")
TAIL = ("PHYSICS: Real running at natural real-time speed, about three light steps per second; knees drive forward one after the other, each foot lands and pushes off the track with no "
 "sliding or floating; her shoulders rise and fall slightly with each step; the ponytail swings with the rhythm; the supportive top stays firmly in place. Exactly two arms: the "
 "right one always holds the camera, only the left one is free; five fingers.\n"
 "EXPRESSION: Fresh, happy, lightly out of breath, eyes on the lens or the track ahead, soft closed-mouth smile, never a wide open laugh.\n"
 "RULES: She keeps running through all 10 seconds; she never stops, walks or waits. The actions follow one another without pause.\n"
 "STYLE: Photorealistic real smartphone selfie footage, vertical 9:16, natural colours, slight grain, nothing glossy or CGI.\n"
 "AUDIO: Light footsteps on the track and soft breathing; no music, no speech.\n"
 "NEGATIVE: no facial drift or identity change, no rounder face, no change of hairstyle or outfit, no missing earbuds or watch, no body proportion change, no see-through fabric, no "
 "visible phone or selfie stick, no third arm, no extra or malformed fingers, no foot sliding, no running backwards, no second person near her, no cut, no zoom-in, no slow motion, no "
 "text, no numbers, no watermark, no logo.")
def shots(l): return "SHOTS (in this order, filling the whole clip):\n" + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n"
D1 = shots(["Starting exactly as in the start frame, already in full stride, she runs at a steady easy pace toward the camera, left arm pumping bent at her side, looking into the lens with a soft smile.",
 "Still running, she turns her eyes and face slightly toward the track ahead for a moment, ponytail swinging, then looks back into the lens.",
 "Still running, she brushes a loose strand of hair off her cheek with her left hand, then the left arm goes back to pumping.",
 "She lifts her pace a little, knees driving higher, smiling at the lens, still running in the final frame."])
D2 = shots(["Continuing exactly from the start frame in the same stride, she runs on and raises her free left hand beside her shoulder, giving the lens a quick friendly wave with an open palm, the hand never covering her face.",
 "The left arm drops back to pumping and she stretches her right arm out a little further, so her running legs show more clearly in the frame, still at eye level.",
 "She speeds up for several quick strides, focused, the lane lines streaming away behind her.",
 "She eases back to a light jog, breathes out and smiles softly at the lens, still running in the final frame."])
REF = "mina-mat-chuan.png;mina-running-blue-truoc.png;mina-running-blue-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","ep01-khung-d1.png","",REF,"",CHAR+SCENE+D1+TAIL], [2,"d2","video/d2.mp4","@cuoi:1","",REF,"",CHAR+SCENE+D2+TAIL]]
CUT = {}
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x += [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
print("ok gen-video.csv")
