# EP13 Hourglass Cable: Mina lam lai reel goc/gym-goc-13.mp4 (fb-98, 25,2 s). Bo tai nghe, bo 5 s squat cuoi.
# d1 khung GPT (hook tua gia ta) + mau net 0-10 (che chu/logo, mo mat nguoi reel o hook): hook -> kickback cap; d2 @cuoi:1 + mau 10-20: lunge cap -> squat cap + cuoi.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep13-hourglass-cable")
C = "sky"
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, unchanged in every frame: her face identical to the close-up face reference photo "
 "(slim V-shaped jawline, never rounder, never becoming the woman of the reference video), same dark brown almond eyes, natural brows, soft lips, small stud earrings, light makeup; "
 "long glossy black wavy hair worn down. Curvy hourglass figure: large full rounded bust, very small waist, wide rounded hips, full round lifted glutes, shapely legs. "
 "A matching pale sky-blue seamless set: scoop-neck sports bra top with thin double straps (fully opaque) and high-waisted seamless matte full-length leggings, "
 "thick and fully opaque; white crew socks and cream chunky sneakers. No headphones.\n")
SCENE = ("SCENE: Exactly as the start frame: a bright modern gym with tall windows and warm daylight, mirrors, black cable machines and racks, a dumbbell rack, "
 "dark floor tiles, a warm-lit wall sign with no letters. Nobody else in the gym.\n"
 "LIGHT: Exactly as the start frame; it does not change.\n"
 "CAMERA: Phone on a tripod at waist to chest height a few metres away; it may cut between angles like the attached reference video, but always shows her from the side "
 "or the front, never from behind and never low; her whole body in frame during the exercises.\n"
 "PROP: ONE black cable machine; ONE thin black cable from its low pulley to the ankle strap or the handle she uses; it stays taut and straight, never passes through "
 "her body, never doubles or disappears.\n")
TAIL = ("PHYSICS: Controlled reps about 1.5-2 seconds each; feet planted, never sliding or teleporting. "
 "Hair moves naturally. Fabric stays opaque. Body proportions never change.\n"
 "EXPRESSION: Focused, steady breathing, a small confident smile at the top of each rep.\n"
 "RULES: No transition effects. She keeps moving through the whole 10 seconds; she never stands idle or waits. Any attached reference video "
 "is only a black-and-white line drawing of a DIFFERENT woman: copy ONLY her movement and timing. Never copy her face, hair, braid, body, clothes, the room, other people "
 "or any text, and never its low rear camera angle. From the first to the last frame she stays exactly the woman of the start frame and reference photos.\n"
 "STYLE: Photorealistic real smartphone gym footage, natural real-time speed, vertical 9:16, natural colours, slight grain.\n"
 "AUDIO: Gym room tone, the cable whirring, weight stack clinks, her breathing; no music, no speech.\n"
 "NEGATIVE: no cable passing through her body, no second cable, no other people, no low angle, no rear close-up, no facial drift or identity change, no braid, no change of hairstyle or outfit, no see-through fabric, "
 "no body proportion change, no extra or malformed fingers, hands keep five fingers, no extra limbs, no second person, no camera movement, "
 "no slow motion, no jerky moves, no text, no watermark, no logo.")
def shots(l):
    return ("SHOTS (in this order, filling the whole clip; if a reference video is attached, follow it for timing and movement):\n"
            + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
D1 = shots([
 "Starting as in the start frame, she leans on the dumbbell rack, looking into the camera with a confident smile, about 2 seconds.",
 "At the cable machine with a padded ankle strap on one ankle, holding the machine frame, she does cable glute kickbacks: kicking the strapped leg straight back and up, squeezing her glutes. About four reps.",
 "She steps back into a reverse lunge holding the cable handle low in both hands, still moving in the final frame.",
])
D2 = shots([
 "Continuing from the start frame, cable reverse lunges: holding the single cable handle in both hands, she steps one leg back into a deep lunge and drives back up. Three reps.",
 "Cable squat: facing the machine side-on, holding the handle in both hands at arm's length, she squats down deep with her hips back and stands up, squeezing her glutes. Three reps.",
 "She stands up tall, turns toward the camera and gives a sweet proud smile, still moving in the final frame.",
])
REF = f"mina-mat-chuan.png;mina-gym-{C}lg-truoc.png;mina-gym-{C}lg-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","ep13-khung-d1.png","",REF,"mau-d1-net.mp4",CHAR+SCENE+D1+TAIL],
        [2,"d2","video/d2.mp4","@cuoi:1","",REF,"mau-d2-net.mp4",CHAR+SCENE+D2+TAIL]]
CUT = {1: (0, 9.9)}
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
print("ok")
