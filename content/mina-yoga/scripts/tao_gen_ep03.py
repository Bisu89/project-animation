# EP03 Middle Split: Mina tap lai reel goc/yoga-goc-03.mp4 (fb-57, 40 s, 6 bai + xoac ngang), 4 clip noi @cuoi, ~38 s.
# Mau net ve: d1 4,9-14,9 · d2 14,9-24,9 · d3 24,9-33,4 · d4 33,45-40,2 (bo doan mo reel cui nguoi: khung GPT bi bo loc chan). Reel co nhat cat giua bai: Muse chep thi de nguyen.
# Khoa nhan vat theo skill mina §2: mat mau mina-mat-ep03.png dung dau anh_tham_chieu moi clip.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep03-middle-split")

CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, keep her EXACTLY: her face identical to the close-up face reference "
 "photo in every frame (same eye shape, dark brown almond eyes, natural brows, same nose and lips, slim V-shaped jawline, never rounder, never becoming the woman "
 "of the reference video), small stud earrings, light makeup; long straight black hair in a high ponytail tied with a soft grey scrunchie, no headband, a few loose strands around her face. "
 "A dramatic, glamorous hourglass figure exactly as in the reference photos: a very large, full, round bust with tasteful covered cleavage, a very tiny waist, "
 "very wide hips, very full round lifted glutes, strong shapely legs. A fitted sleeveless soft DUSTY ROSE (muted pinkish mauve) one-piece romper with a modest scoop neckline and wide straps, fully covering, "
 "short fitted shorts at upper thigh; thick, matte, fully opaque fabric (not see-through, not shiny). Soft CREAM-WHITE ankle grip socks.\n")
SCENE = ("SCENE: Exactly as the start frame: a real bright home yoga room, a whole back wall of floor-to-ceiling sheer white curtains glowing with soft daylight, "
 "a row of small potted pink flowers and a little wooden stool along the bottom of the curtains, light honey wooden floorboards with a soft sheen. No brand names or logos, nobody else.\n"
 "LIGHT: Soft bright natural daylight through the curtains exactly as the start frame; it does not change.\n"
 "CAMERA: A fixed phone on a tripod about 3 metres in front of her at hip height, straight-on, level, exactly the framing of the start frame. Her whole body, both hands "
 "and both feet always in frame, even in the widest split. No zoom-in, no close-up, no camera movement.\n")
TAIL = ("PHYSICS: Real flexibility-training mechanics: knees track over toes, back long, feet turned out in squats. Exactly two arms and two legs at all times; limbs never merge, bend the wrong way or pass through each other or the body. "
 "Hands and knees press into the mat and never slide; feet stay where she places them. She stays in the centre of the frame and never drifts toward or out of the frame edge. Every transition is slow and controlled, about 2 seconds, with steady deep breathing; "
 "stretch holds are calm with only tiny natural breathing movement. Fabric stays smooth and opaque, moving only with her body. Body proportions never change.\n"
 "EXPRESSION: Calm, relaxed, peaceful, eyes soft, soft closed-mouth smile when her face is toward the camera, never a wide open laugh.\n"
 "RULES: She keeps moving or holding a real stretch through the whole 10 seconds; she never stops to adjust clothes, wait or sway. The attached reference video is only "
 "a black-and-white line drawing of a DIFFERENT woman doing the stretches: copy ONLY her pose order, body movement and timing. Never copy her face, hair, clothes, the room "
 "or any text; the white empty areas of the drawing are NOT part of the scene. From the first to the last frame she stays exactly the woman of the start frame and "
 "reference photos: same face, high black ponytail, dramatic hourglass body, the dusty rose romper and cream-white socks. Same room, same camera and same framing all the time.\n"
 "STYLE: Photorealistic real smartphone home-yoga footage, natural real-time speed, vertical 9:16, natural soft bright colours, slight grain, nothing glossy or CGI.\n"
 "AUDIO: Quiet room tone, her slow calm breathing, soft skin and fabric sounds on the mat; no music, no speech.\n"
 "NEGATIVE: no facial drift or identity change, no rounder face, no change of hairstyle or outfit, no see-through fabric, no body proportion change, no extra or missing arms "
 "or legs, no merged or twisted limbs, no backward-bent wrists or knees, no extra or malformed fingers or toes, no clothing deformation, no objects appearing or vanishing, "
 "no second person, no camera movement, no slow motion, no fast or jerky moves, no jumps, hands and feet never slide or teleport except her feet sliding slowly apart in the split, no text, no watermark, no logo.")
def shots(l):
    return ("SHOTS (in this order, filling the whole clip, follow the attached reference video for timing and exact movement; if the reference cuts between moves, she may change move with a clean cut at the same moment):\n"
            + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
SH = [
 ["0–4.7 s: 01 GODDESS SQUAT PULSES: from the wide stance exactly as the start frame, toes turned out, palms pressed together at her chest, she pulses up and down: "
  "bends her knees deeply over her toes into a low squat and rises, about four slow pulses.",
  "4.7–7.4 s: 02 DEEP SQUAT HOLD: she sinks into the lowest goddess squat, thighs near parallel, hands together at the chest, and holds it steady.",
  "7.4–10 s: 03 SIDE-TO-SIDE LUNGE begins: hands clasped at her chest, she shifts her weight into one deeply bent knee while the other leg stays straight out to the side; still moving in the final frame."],
 ["0–3.7 s: 03 SIDE-TO-SIDE LUNGE: first she smoothly turns her torso and hips back to FACE THE CAMERA straight-on in a very wide stance (feet wide apart to the left and right of the frame), then she slowly shifts across to the other side and back, the straight leg always long, hands clasped at the chest.",
  "3.7–10 s: 04 KNEELING SIDE LUNGE: she lowers one knee to the floor with the other leg extended straight out to the side, hands at her chest, rises and switches sides, about three times; still moving in the final frame."],
 ["0–1.4 s: she finishes the kneeling side lunge and stands up with her feet together.",
  "1.4–5.6 s: 05 FOLD TO SQUAT: feet together, she folds forward holding her ankles, then bends her knees down into a deep squat and rises back into the fold, twice.",
  "5.6–10 s: 06 WIDE-LEG FOLD: she steps her feet very wide apart and folds forward until the crown of her head comes toward the floor, hands on the floor, and holds it; still holding in the final frame."],
 ["0–1.5 s: on hands and feet she walks back to the CENTRE of the frame and turns to FACE THE CAMERA straight-on, feet wide apart to the left and right of the frame.",
  "1.5–4.5 s: MIDDLE SPLIT: facing the camera, she places both palms on the floor in front of her and slowly slides her feet further apart along the floor, lowering her hips until she sits in a full middle split, both legs straight out to the sides, toes up.",
  "4.5–6 s: she walks her hands back and lifts her torso upright in the split.",
  "6–10 s: she brings her palms together at her chest and smiles softly at the camera, proud and calm, holding the split until the final frame."],
]
PR = [CHAR + SCENE + shots(s) + TAIL for s in SH]
REF = "mina-mat-ep03.png;mina-yoga-rose-truoc.png;mina-yoga-rose-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","ep03-khung-d1.png","",REF,"mau-d1-net.mp4",PR[0]]]
rows += [[k,f"d{k}",f"video/d{k}.mp4",f"@cuoi:{k-1}","",REF,f"mau-d{k}-net.mp4",PR[k-1]] for k in range(2, 5)]
CUT = {1: ("0", "9.9"), 2: ("0", "9.9"), 3: ("0", "9.9")}  # stt -> (cat_tu, cat_den) sau khi xem clip
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
print("ok")
