# EP14 Upper Body: Mina lam lai reel goc/gym-goc-14.mp4 (fb-110, 26 s, moi bai mot gym khac -> Mina cung 1 gym cua kinh cay xanh). Bo kinh, bo selfie guong.
# d1 khung GPT (lat pulldown) + mau 0,3-6 + 8,55-11,55 (pulldown -> may day vai); d2 khung GPT rieng (keo cap ngoi, kem khung d1 SAME gym) + mau 11,65-16,45 + 16,55-21,6 (keo cap -> duoi tay day thung) + cuoi.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep14-upper-body")
C = "white"
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, unchanged in every frame: her face identical to the close-up face reference photo "
 "(slim V-shaped jawline, never rounder, never becoming the woman of the reference video), same dark brown almond eyes, natural brows, soft lips, small stud earrings, light makeup; "
 "long glossy black wavy hair worn down. Curvy hourglass figure: large full rounded bust, very small waist, wide rounded hips, full round lifted glutes, shapely legs. "
 "An off-white ribbed scoop-neck cross-back sports bra top (fully opaque) and high-waisted black seamless flare leggings, thick and fully opaque; "
 "white crew socks and white sneakers. No glasses, no headphones.\n")
SCENE = ("SCENE: The same gym as the start frame: tall floor-to-ceiling windows looking out onto green trees and a lawn, bright natural daylight, black strength "
 "machines, dark rubber floor. Every machine she moves to is in this same gym. Nobody else.\n"
 "LIGHT: Natural daylight exactly as the start frame; it does not change.\n"
 "CAMERA: Phone on a tripod a couple of metres away at chest height; it may cut to the next machine like the attached reference video, always showing her from the "
 "front or side, never from behind and never low.\n"
 "PROP: Each machine is solid and keeps its shape; bars, handles, ropes and cables stay rigid and in her hands, never pass through her body, never double or disappear.\n")
TAIL = ("PHYSICS: Controlled reps about 1.5-2 seconds each; feet planted, never sliding or teleporting. "
 "Hair moves naturally. Fabric stays opaque. Body proportions never change.\n"
 "EXPRESSION: Focused, steady breathing, a small confident smile at the top of each rep.\n"
 "RULES: No transition effects. She keeps moving through the whole 10 seconds; she never stands idle or waits. Any attached reference video "
 "is only a black-and-white line drawing of a DIFFERENT woman: copy ONLY her movement and timing. Never copy her face, hair, braid, body, clothes, the room, other people "
 "or any text, and never its low rear camera angle. From the first to the last frame she stays exactly the woman of the start frame and reference photos.\n"
 "STYLE: Photorealistic real smartphone gym footage, natural real-time speed, vertical 9:16, natural colours, slight grain.\n"
 "AUDIO: Gym room tone, the cable whirring, weight stack clinks, her breathing; no music, no speech.\n"
 "NEGATIVE: no glasses, no cable passing through her body, no second cable, no other people, no low angle, no rear close-up, no facial drift or identity change, no braid, no change of hairstyle or outfit, no see-through fabric, "
 "no body proportion change, no extra or malformed fingers, hands keep five fingers, no extra limbs, no second person, no camera movement, "
 "no slow motion, no jerky moves, no text, no watermark, no logo.")
def shots(l):
    return ("SHOTS (in this order, filling the whole clip; if a reference video is attached, follow it for timing and movement):\n"
            + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
D1 = shots([
 "Starting as in the start frame, lat pulldowns: she pulls the wide bar down to her upper chest, squeezing her back, then lets it rise with control. About three reps, a small smile at the camera.",
 "Cut to a plate-loaded shoulder press machine in the same gym: seated, she presses both handles overhead and lowers them to shoulder height. Two or three reps, still moving in the final frame.",
])
D2 = shots([
 "Starting as in the start frame, seated cable rows: she pulls the V-handle to her stomach with a tall chest, squeezing her shoulder blades, then extends her arms with control. About three reps.",
 "Cut to a cable machine in the same gym: standing facing away from the machine in a split stance, holding a rope attachment behind her head with both hands, she extends her arms overhead and bends them back. About three reps.",
 "She lets go of the rope, turns to the camera and gives a sweet proud smile, still moving in the final frame.",
])
D3 = shots([
 "Starting as in the start frame, in one continuous take with no cuts: seated shoulder presses, she presses both handles straight up overhead and lowers them back to shoulder height with control. About four reps, a small smile at the camera between reps, still moving in the final frame.",
])
D4 = shots([
 "Starting as in the start frame, in one continuous take with no cuts: overhead cable tricep extensions, she extends her arms straight up overhead with the rope, then bends her elbows to lower it behind her head. About four reps.",
 "She lets go of the rope, turns toward the camera and gives a sweet proud smile, still moving in the final frame.",
])
ONE = ("CAMERA OVERRIDE: one continuous take; the camera stays fixed exactly like the start frame, no cuts, no change of place.\n")
REF = f"mina-mat-chuan.png;mina-gym-{C}fl-truoc.png;mina-gym-{C}fl-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","ep14-khung-d1.png","",REF,"mau-d1-net.mp4",CHAR+SCENE+D1+TAIL],
        [2,"d2","video/d2.mp4","ep14-khung-d2.png","",REF,"mau-d2-net.mp4",CHAR+SCENE+D2+TAIL],
        [3,"d3","video/d3.mp4","ep14-khung-d3.png","",REF,"",CHAR+SCENE+ONE+D3+TAIL],
        [4,"d4","video/d4.mp4","ep14-khung-d4.png","",REF,"",CHAR+SCENE+ONE+D4+TAIL]]
CUT = {}
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
print("ok")
