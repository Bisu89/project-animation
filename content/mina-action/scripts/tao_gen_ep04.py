# Mina Action EP04 Kick Harder in 3 Moves (reel goc/action-goc-05.mp4 = fb-199). 4 clip, moi clip 1 mau net MOT MACH LIEN (khong ghep doan).
# Mau net: d1 0,2-2,6 | d2 5,1-7,75 lat ngang | d3 9,8-11,8 lat ngang | d4 14,6-17,15 lat ngang (moi don huong vao bao ben phai).
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep04-harder-kicks"); C = "whitemt"
CHAR = """CHARACTER: The young East Asian adult woman from the start frame and reference photos: same face as the close-up face reference photo (slim V-shaped jawline, dark brown almond eyes, natural brows, soft lips, small stud earrings, light makeup), never becoming the woman of the reference video; black hair in a high ponytail. Curvy hourglass figure: large full bust, very small waist, wide hips, strong shapely legs. A plain white strapless bandeau crop top, thick matte fully opaque fabric that stays firmly in place; plain black Muay Thai shorts with white waistband and thin white trim, no lettering; bare feet, bare hands, no gloves, no ankle supports.
SCENE: Exactly the start frame: a moody modern MMA gym, concrete wall, black cage fence, one round ceiling lamp, blue mat floor. Nobody else.
LIGHT: As in the start frame; it does not change.
CAMERA: Phone on a tripod, fixed for the whole clip, one continuous take, no cut, no zoom, no pan; her whole body stays in frame.
PROP: One single slate-blue leather heavy bag hanging on its chain on the right. It is heavy and solid: her leg never passes through it. When hit it dents, jolts and swings back; it never splits, duplicates or disappears.
"""
TAIL = """RHYTHM: Fast real-time athletic speed. One move flows straight into the next; she bounces lightly on her feet and never freezes, poses or waits. No slow motion.
PHYSICS: Explosive hips, supporting foot pivots on the ball, believable weight, loose natural body, small imperfect human variations between reps, never stiff or robotic; ponytail and shorts react to every move; exactly two arms and two legs, five fingers on each hand; legs never merge or swap.
EXPRESSION: Alive and natural: focused eyes, blinking, sharp exhales, visible effort, a small satisfied smile between reps. Never a frozen or mannequin face.
RULES: The attached reference video shows just ONE sample rep; never loop it or restart it, never jump back to its first pose; the clip starts from the start frame and flows on naturally. It is only a black-and-white line drawing of a DIFFERENT woman: copy ONLY her movement and speed. Ignore her face, hair, ruffled skirt, clothes, ankle supports, the room, any letters or logos, and its moving camera.
STYLE: Photorealistic real smartphone gym footage, vertical 9:16, natural colours, slight grain, nothing glossy or CGI.
AUDIO: Heavy thuds of the bag, chain rattle, bare feet on the mat, sharp breaths; no music, no speech.
NEGATIVE: no identity change, no change of outfit or hairstyle, no top slipping, no see-through fabric, no extra limbs, no malformed hands, no leg passing through the bag, no second person, no camera movement, no cut, no slow motion, no text, no logo, no watermark."""
def shots(l): return "SHOTS (one continuous take):\n" + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n"
S = [
 shots(["0-0.5 s: starting on the impact of the start frame, she snaps her right leg back from the bag and the foot touches the mat.",
  "0.5-5 s: rapid-fire right roundhouse kicks on the bag: the foot only taps the mat behind her and whips straight back into the bag, about one kick per second, four kicks, each a loud thud, body leaning back, arms swinging for power.",
  "5-7 s: she takes a quick bouncing step, guard up, and throws the biggest, highest right roundhouse kick into the upper part of the bag; the bag swings far away.",
  "7-10 s: she lands in her fighting stance, bounces, and fires two more fast roundhouse kicks, still moving in the final frame."]),
 shots(["0-1.3 s: from the wide stance she drops into a very deep side squat: hips sink low over her bent leg on the left of the picture, the other leg stretched out straight along the mat toward the right, toes up, fists guarding her chin.",
  "1.3-2.8 s: she drives up explosively, turns her body to the right and whips the leg on the left of the picture up into one fast high kick that smacks the upper heavy bag, then pulls the knee back.",
  "2.8-4 s: she steps back into the wide stance and immediately sinks into the same deep side squat.",
  "4-10 s: she repeats this squat-to-high-kick rep two more times at the same lively rhythm, still moving in the final frame. Each kick uses one leg only; the other foot stays on the mat."]),
 shots(["0-0.8 s: from the fighting stance facing the right she steps one leg far back and drops into a deep lunge, the back knee almost touching the mat, front knee bent 90 degrees over the foot, both fists guarding her chin.",
  "0.8-1.5 s: she explodes back up, feet together under her, bouncing in guard.",
  "1.5-10 s: she repeats the fast drop-and-explode lunge, about one rep every 1.3 seconds, six more reps, the same front leg every time, head and torso staying upright, still moving in the final frame."]),
 shots(["0-1 s: balancing on one leg as in the start frame, knee high, guard up, small balance adjustments.",
  "1-2 s: she hops, switches her legs in the air and with the other leg throws one fast high roundhouse kick that thuds into the heavy bag, body leaning back.",
  "2-3.3 s: the kicking leg comes down, and she lifts the first knee high again, balancing in guard.",
  "3.3-8 s: she repeats this knee-hold, hop-switch and high kick on the bag two more times, each kick stronger, the bag swinging.",
  "8-10 s: she lands in a loose fighting stance, bounces, breathes out hard and gives the camera a small proud smile, fists still up."])]
KHONG_MAU = {1}   # d1 luot 1: Muse lap mau net 4 lan, nhay hinh, bo khung dau -> bo mau, chi ta bang loi
import re
REF = f"mina-mat-chuan.png;mina-action-{C}-truoc.png;mina-action-{C}-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for i, s in enumerate(S, 1):
        T = re.sub(r"RULES:.*\n", "RULES: Start exactly from the start frame and flow on naturally. Her face stays turned three-quarters toward the camera, clearly visible, not pure profile and never from behind.\n", TAIL) if i in KHONG_MAU else TAIL
        r = [i, f"d{i}", f"video/d{i}.mp4", f"ep04-khung-d{i}.png", "", REF, "" if i in KHONG_MAU else f"mau-d{i}-net.mp4", CHAR + s + T]
        w.writerow(r + [""] * (len(cols) - len(r)))
print("ok")
