# Mina Running EP02 6 Running Drills. 3 clip: d1 (khung GPT, khong mau: sai buoc + chay, cat doi lam mo/ket), d2 (khung GPT + mau net, bai 1-3), d3 (@cuoi:2 + mau net, bai 4-6).
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep02-running-drills")
CHAR = ("CHARACTER: The woman in the start frame, an adult in her mid twenties. Whenever her face is visible it is identical to the close-up face reference: slim V-shaped jaw, dark brown almond eyes, natural brows, "
 "same nose and lips, never rounder. Long black hair in a low ponytail under the cap. Same hourglass figure as the reference photos, proportions never change.\n"
 "OUTFIT, the same in every frame: white fitted running top with three-quarter sleeves; blush-pink high-waisted fitted biker shorts to MID-THIGH that never ride up, thick matte fully opaque fabric; blush-pink cap always on "
 "her head; white socks, pink running shoes; black sports watch on her LEFT wrist.\n")
PLACE = "a paved riverside park path at sunrise, dark metal railing, calm river, hazy tree line, green trees, soft golden light. Nobody else, no signs.\n"
END = ("STYLE: photorealistic smartphone footage, vertical 9:16, natural colours, slight grain, nothing glossy or CGI. AUDIO: light footsteps and breathing; no music, no speech.\n"
 "NEGATIVE: identity or face change, rounder face, outfit change, cap falling off, shorts riding up, see-through fabric, body proportion change, extra or missing arms, legs or fingers, legs merging or passing through each "
 "other, foot sliding, floating, turning to face the camera, running backwards, cut, zoom, slow motion, other people, text, logo, watermark.")
PHYS = ("PHYSICS: real-time speed, crisp springy athletic rhythm. Left and right legs strictly alternate; exactly two legs and two arms, each arm swings with the opposite leg; soft landings on the balls of her feet, no sliding; "
 "cap stays on, ponytail swings naturally.\n")
P1 = (CHAR + "SCENE AND LIGHT: exactly the start frame: " + PLACE +
 "CAMERA: a smooth side tracking shot in one continuous take. The camera glides to the left beside her at exactly her speed and constant distance, so she stays in the middle of the frame, whole body always visible, while the "
 "railing, trees and river slide past behind her to the right.\n"
 "ACTION, moving to the left of the frame, without any pause:\n"
 "  1) From the start frame she lands and goes straight into the next long springy running bound, then another, front knee high, back leg stretched, arms driving: four big bounds in all.\n"
 "  2) The bounds flow into a relaxed, fast, natural run with an upright chest.\n"
 "  3) She keeps running smoothly at a steady pace, looking ahead with a soft closed-mouth smile, still running in the final frame.\n" + PHYS + END)
REFV = ("REFERENCE VIDEO: a white outline of a DIFFERENT woman on black; take only her leg and arm movement and timing from it, never her face, hair, body, clothes or the black background.\n")
CAM = ("CAMERA: locked tripod at chest height, one continuous take, the framing of the start frame never changes, whole body and shoes always in frame. She does the drills almost on the spot, staying in the middle of the frame, "
 "always turned toward the left side of the frame as in the start frame.\n")
def drills(l, start): return ("ACTION: follow the attached reference video for steps, arms and rhythm. " + start + " In order, without any pause:\n" + "\n".join(f"  {i}) {x}" for i, x in enumerate(l, 1)) + "\n")
P2 = (CHAR + "SCENE AND LIGHT: exactly the start frame: " + PLACE + CAM + drills([
 "0-4 s: skipping drill: knee up to hip height, then the lower leg flicks out straight in front at hip height and snaps back down; then the other leg.",
 "4-7 s: straight-leg kicks: both knees kept almost straight, quick low kicks forward with the toes pulled up, left, right, left, right, elbows bent.",
 "7-10 s: ankling: very small fast steps, feet barely leaving the ground, ankles rolling from toe to heel, elbows bent; still stepping in the final frame."], "Starting from the raised knee of the start frame.") + REFV + PHYS +
 "EXPRESSION: focused, looking ahead, soft closed mouth.\n" + END)
P3 = (CHAR + "SCENE AND LIGHT: exactly the start frame: " + PLACE + CAM + drills([
 "0-3 s: butt kicks: both hands resting behind her lower back, thighs pointing down, heels flicking up quickly behind her, left, right, left, right.",
 "3-6 s: high knees: bent arms pumping, knees driving up to hip height one after the other, fast and light.",
 "6-10 s: heel taps: she lifts one bent leg in front of her with the knee turned outward and the foot turned in, the opposite hand lightly taps the inside of that shoe, the foot goes down, then the other side; four calm "
 "taps, still moving in the final frame. The hand only touches the shoe for an instant and never sticks to it or passes through it."], "Starting from the small steps of the start frame.") + REFV + PHYS +
 "EXPRESSION: focused, looking ahead, soft closed-mouth smile at the end.\n" + END)
REF = "mina-mat-chuan.png;mina-running-blush-truoc.png;mina-running-blush-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","ep02-khung-d1.png","",REF,"",P1], [2,"d2","video/d2.mp4","ep02-khung-d2.png","",REF,"mau-d2-net.mp4",P2], [3,"d3","video/d3.mp4","@cuoi:2","",REF,"mau-d3-net.mp4",P3]]
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols); [w.writerow(x + [""] * (len(cols) - len(x))) for x in rows]
print("ok", len(P1), len(P2), len(P3))
