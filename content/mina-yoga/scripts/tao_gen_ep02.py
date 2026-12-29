# EP02 Stretch Flow: Mina tap lai reel goc/yoga-goc-02.mp4 (fb-67, 8 phut, 6 dong tac) gon thanh 6 clip 10 s noi lien (@cuoi), ~58 s.
# Mau net ve (anh/mau-dN-net.mp4): d1 0-5+62-67, d2 127-137, d3 164-174, d4 204-214, d5 271-281, d6 340-344.5+410-415.5.
# Khoa nhan vat theo skill mina §2: mat mau mina-mat-ep02.png dung dau anh_tham_chieu moi clip.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep02-stretch-flow")

CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, keep her EXACTLY: her face identical to the close-up face reference "
 "photo in every frame (same eye shape, dark brown almond eyes, natural brows, same nose and lips, slim V-shaped jawline, never rounder, never becoming the woman "
 "of the reference video), small stud earrings, light makeup; long straight black hair twisted up into a neat high bun, a few loose strands around her face. "
 "A dramatic, glamorous hourglass figure exactly as in the reference photos: a very large, full, round bust with tasteful covered cleavage, a very tiny waist, "
 "very wide hips, very full round lifted glutes, strong shapely legs. A soft warm CREAM ribbed bandeau-style sports bra top with thin straps, fully covering, and "
 "high-waisted BLACK biker shorts to mid-thigh; thick, matte, fully opaque fabric (not see-through, not shiny). Barefoot.\n")
SCENE = ("SCENE: Exactly as the start frame: a real bright room in an ordinary apartment, a whole wall of floor-to-ceiling sheer white curtains glowing with soft "
 "daylight, a plain off-white side wall, a small potted plant, light wooden floorboards, a soft cream yoga mat with a faint grey pattern. No brand names or logos, nobody else.\n"
 "LIGHT: Soft bright natural daylight through the curtains exactly as the start frame; it does not change.\n"
 "CAMERA: A fixed phone on a low tripod about 3 metres away, slightly to her front-left, level at the height of a kneeling person, exactly the framing of the start "
 "frame. Her whole body, both hands and both feet always in frame. No zoom-in, no close-up, no camera movement.\n")
TAIL = ("PHYSICS: Real slow stretching mechanics. Exactly two arms and two legs at all times; limbs never merge, bend the wrong way or pass through each other or the body. "
 "Hands and knees press into the mat and never slide; feet stay where she places them. She stays on the mat in the centre of the frame and never drifts toward or out of the frame edge; when she sits down she sits back toward the middle of the mat. Every transition is slow and controlled, about 2 seconds, with steady deep breathing; "
 "stretch holds are calm with only tiny natural breathing movement. Fabric stays smooth and opaque, moving only with her body. Body proportions never change.\n"
 "EXPRESSION: Calm, relaxed, peaceful, eyes soft, soft closed-mouth smile when her face is toward the camera, never a wide open laugh.\n"
 "RULES: She keeps moving or holding a real stretch through the whole 10 seconds; she never stops to adjust clothes, wait or sway. The attached reference video is only "
 "a black-and-white line drawing of a DIFFERENT woman doing the stretches: copy ONLY her pose order, body movement and timing. Never copy her face, hair, clothes, the room "
 "or any text; the white empty areas of the drawing are NOT part of the scene. From the first to the last frame she stays exactly the woman of the start frame and "
 "reference photos: same face, high black bun, dramatic hourglass body, the cream bandeau top and black biker shorts. One continuous take, no cuts, no scene changes.\n"
 "STYLE: Photorealistic real smartphone home-yoga footage, natural real-time speed, vertical 9:16, natural soft bright colours, slight grain, nothing glossy or CGI.\n"
 "AUDIO: Quiet room tone, her slow calm breathing, soft skin and fabric sounds on the mat; no music, no speech.\n"
 "NEGATIVE: no facial drift or identity change, no rounder face, no change of hairstyle or outfit, no see-through fabric, no body proportion change, no extra or missing arms "
 "or legs, no merged or twisted limbs, no backward-bent wrists or knees, no extra or malformed fingers or toes, no clothing deformation, no objects appearing or vanishing, "
 "no second person, no camera movement, no slow motion, no fast or jerky moves, no jumps, hands and feet never slide or teleport, no text, no watermark, no logo.")
def shots(l):
    return ("SHOTS (in this order, filling the whole clip, follow the attached reference video for timing and exact movement):\n"
            + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
SH = [
 ["0–2.5 s: from kneeling on her heels exactly as the start frame, she leans forward and walks her hands out along the mat into CHILD'S POSE: hips resting on her heels, "
  "forehead down toward the mat, arms stretched long in front, palms down.",
  "2.5–5 s: she holds child's pose, breathing slowly, back softly rising and falling.",
  "5–7.5 s: she lifts her hips and comes up onto hands and knees, knees under hips, hands under shoulders.",
  "7.5–10 s: PUPPY STRETCH: keeping her hips high above her knees, she walks her hands forward and melts her chest down toward the mat, arms long, forehead low; still holding it in the final frame."],
 ["0–2 s: she holds the puppy stretch exactly as the start frame.",
  "2–5 s: she walks her hands back under her shoulders onto hands and knees, then steps her front foot forward to between her hands, the back knee resting on the mat.",
  "5–7 s: she sinks her hips forward into a LOW LUNGE and lifts her torso upright, both hands resting on the front knee, chest open.",
  "7–10 s: she holds the low lunge, breathing slowly, gaze forward; still holding it in the final frame."],
 ["0–1.5 s: she holds the low lunge exactly as the start frame.",
  "1.5–4.5 s: she places both hands on the mat beside the front foot and steps that foot back, briefly passing through a long plank with knees down.",
  "4.5–7 s: she steps the OTHER foot forward between her hands, rests the back knee on the mat and sinks into a low lunge on the other side.",
  "7–10 s: she lifts her torso upright, both hands on the front knee, and holds this second low lunge, breathing slowly; still holding it in the final frame."],
 ["0–2 s: from the low lunge exactly as the start frame, she places her hands on the mat and swings her back leg forward to sit down on the mat.",
  "2–5 s: she opens both straight legs wide into a V (seated wide-angle), toes pointing up, sitting tall with hands on the mat in front of her.",
  "5–8 s: WIDE-LEG FORWARD FOLD: she walks her hands forward between her legs and folds her chest down toward the mat, back long.",
  "8–10 s: she holds the wide-leg fold, breathing slowly; still holding it in the final frame."],
 ["0–2 s: from the wide-leg fold exactly as the start frame, she walks her hands back and sits up tall.",
  "2–4.5 s: she brings both straight legs together in front of her, toes up, and sits tall, hands beside her hips.",
  "4.5–7.5 s: SEATED FORWARD FOLD: she reaches both arms forward and folds over her straight legs, hands reaching toward her feet, back long.",
  "7.5–10 s: she holds the forward fold, chest low over her legs, breathing slowly; still holding it in the final frame."],
 ["0–2 s: from the forward fold exactly as the start frame, she rolls up to sit tall with straight legs.",
  "2–4.5 s: SEATED SPINAL TWIST: she bends one knee and sets that foot flat beside the other knee, places one hand on the mat behind her hip, wraps the other arm around the bent knee and twists her torso toward the back hand, chest open.",
  "4.5–7.5 s: she slowly unwinds, switches legs and twists to the other side in the same way.",
  "7.5–10 s: holding the twist, she turns her face to the camera with a calm soft smile; still holding it in the final frame."],
]
PR = [CHAR + SCENE + shots(s) + TAIL for s in SH]
REF = "mina-mat-ep02.png;mina-yoga-cream-truoc.png;mina-yoga-cream-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","ep02-khung-d1.png","",REF,"mau-d1-net.mp4",PR[0]]]
rows += [[k,f"d{k}",f"video/d{k}.mp4",f"@cuoi:{k-1}","",REF,f"mau-d{k}-net.mp4",PR[k-1]] for k in range(2, 7)]
CUT = {1: ("0", "9.9"), 2: ("3.6", "9.9"), 3: ("0", "9.9"), 4: ("3.0", "9.9"), 5: ("0", "9.9")}  # stt -> (cat_tu, cat_den) sau khi xem clip
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
print("ok")
