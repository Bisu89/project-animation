# Mina Action EP02 Bag Work (reel goc/action-goc-03.mp4 = fb-195, 15,1 s da bao solo). 2 clip khung GPT rieng, cung phong tap voi EP01.
# Bo cu lon tay cuoi reel (Muse lam hong). Do giu nguyen EP01.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep02-bag-work")
C = "pinkmt"
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, unchanged in every frame: her face identical to the close-up face reference "
 "photo (slim V-shaped jawline, never rounder, never becoming the woman of the reference video), same dark brown almond eyes, natural brows, soft lips, small stud "
 "earrings, light makeup; black hair in a high ponytail, never loose, never blonde. Curvy hourglass figure: large full rounded bust, very small waist, wide rounded "
 "hips, full round lifted glutes, strong shapely legs. A soft pink STRAPLESS bandeau crop top with no straps and no sleeves, bare shoulders and arms, thick matte "
 "fully opaque fabric that stays firmly in place over her chest and ribs and NEVER slips down or rolls; black Muay Thai shorts with white trim, mid-thigh length, "
 "matte and fully opaque; bare feet, no shoes, no socks, no gloves, no hand wraps, no glasses.\n")
SCENE = ("SCENE: Exactly the gym of the start frame: a Muay Thai gym by day, large wall mirror, a rack of worn red and black boxing gloves and kick pads, grey rubber "
 "mat floor, tall windows with daylight and green trees outside. Nobody else, no bare concrete room, no signs.\n"
 "LIGHT: Natural daylight exactly as the start frame; it does not change.\n"
 "CAMERA: Phone on a tripod about three metres away at chest height, FIXED for the whole clip, no cut, no zoom, no pan, never following her; her whole body and the "
 "whole bag stay in frame. The heavy bag is fully visible in EVERY frame and every kick lands on it, never on empty air.\n"
 "PROP: One single black leather heavy bag hanging on one chain from the ceiling: it keeps the same size, shape and colour, never splits, duplicates, disappears or "
 "passes through her body. It bends and swings away each time she hits it and keeps swinging afterwards.\n")
TAIL = ("PHYSICS: Real-time speed, each kick about 0.8-1.2 seconds; the supporting foot pivots on the ball of the foot and stays planted on the mat, never sliding or "
 "teleporting; the hips turn over with the kick, the other hand stays up guarding her chin, she returns to a fighting stance after every kick; exactly two arms and "
 "two legs, limbs never merge or pass through each other; ponytail swings naturally; fabric stays opaque and in place; body proportions never change.\n"
 "EXPRESSION: Her face is ALIVE and natural, never frozen, stiff, waxy or mannequin-like: she breathes through slightly parted lips between kicks, blinks "
 "naturally, her eyes follow the bag, her brows move with the effort, a quick confident smile after a good kick, cheeks and jaw relaxed. Keep the same "
 "face and features as the reference photo, but let it move and react like a real person filmed on a phone.\n"
 "RULES: No transition effects. She works the bag NON-STOP for the whole 10 seconds in flowing combinations, one technique rolling into the next with no "
 "pause: never standing still in a guard, never waiting, never bouncing on the spot for more than half a second. Fast, loose, athletic, full-power "
 "technique at real training tempo, big range of motion, torso upright. No jumping or flying kick, no cartwheel, both feet stay on the ground. Any attached reference video is only a black-and-white line drawing of a DIFFERENT woman: copy ONLY her movement and timing. Never copy "
 "her face, her long loose blonde hair, her body, her clothes, the bare concrete room, any text or logo, and never her moving camera.\n"
 "STYLE: Photorealistic real smartphone gym footage, natural real-time speed, vertical 9:16, natural colours, slight grain, nothing glossy or CGI.\n"
 "AUDIO: Quiet gym room tone, the thud of each kick on the bag, the chain rattling, her breathing; no music, no speech.\n"
 "NEGATIVE: no top slipping down, no underwear look, no see-through fabric, no loose or blonde hair, no frozen or waxy mannequin face, no blank stare, no facial drift or identity change, no rounder face, no change "
 "of hairstyle or outfit, no body proportion change, no extra or malformed fingers, hands keep five fingers, no extra limbs, no second person, no second bag, no "
 "jumping or flying kick, no cartwheel, no standing idle, no pausing between kicks, no stiff robotic movement, no bending forward at the waist, no camera movement, no cut, no slow motion, no text, no watermark, no logo.")
def shots(l):
    return ("SHOTS (in this order, filling the whole clip; follow the attached reference video for timing and exact movement):\n"
            + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
D1 = shots([
 "Starting exactly as in the start frame, she finishes the high right round kick into the upper third of the bag, shin landing flush, and snaps the leg back down into a fighting stance.",
 "She steps in and throws a second high right round kick at the same height; the bag folds away and swings back.",
 "She switches her feet and throws a high LEFT round kick into the bag, hips turning fully over, right hand guarding her chin.",
 "She brings the leg down into a tight fighting stance, both fists up, bouncing lightly on her feet while the bag swings, still moving in the final frame.",
])
D2 = shots([
 "Starting exactly as in the start frame, she drives the side kick through the middle of the bag with her heel, then pulls the leg back and lands in a fighting stance.",
 "She throws a quick low right round kick into the lower part of the bag, then returns to the stance.",
 "She turns her back to the bag, spins a full turn on the spot and lands a spinning back kick with her heel into the middle of the bag; her feet stay on the ground through the whole turn.",
 "She comes out of the spin into a fighting stance facing the bag, fists up, breathing hard while the bag swings on its chain, still moving in the final frame.",
])
REF = f"mina-mat-chuan.png;mina-action-{C}-truoc.png;mina-action-{C}-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","ep02-khung-d1.png","",REF,"mau-d1-lien-net.mp4",   CHAR+SCENE+D1+TAIL],
        [2,"d2","video/d2.mp4","ep02-khung-d2.png","",REF,"mau-d2-lien-net.mp4",CHAR+SCENE+D2+TAIL]]
CUT = {}
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
print("ok gen-video.csv ep02")
