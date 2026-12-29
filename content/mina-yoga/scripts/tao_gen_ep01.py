# EP01 Side Plank Tree: Mina tap lai reel goc/yoga-goc-01.mp4 (fb-60, 10,3 s, mot canh lien). Do sage v2 (chu du an chot 2026-12-24).
# d1 = ca reel (mau net ve 0,1-10,1 s); d2 = @cuoi:1, khong gui mau: tra thuong — bat ngon chan cai, duoi chan len troi (side plank day du), giu.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep01-side-plank-tree")

# Khoa nhan vat theo skill mina (khoa nhan vat): anh can mat dung dau anh_tham_chieu + cau "face identical to the close-up face reference".
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, keep her EXACTLY: her face identical to the close-up face reference "
 "photo in every frame (same eye shape, dark brown almond eyes, natural brows, same nose and lips, slim V-shaped jawline, never rounder, never becoming the woman "
 "of the reference video), small stud earrings, light makeup; long straight black hair twisted up into a neat high bun, a few loose strands around her face. "
 "A dramatic, glamorous hourglass figure exactly as in the reference photos: a very large, full, round bust with tasteful covered cleavage, a very tiny waist, "
 "very wide hips, very full round lifted glutes, strong shapely legs. A soft muted SAGE-GREEN seamless yoga set: a supportive scoop-neck sports bra top with wide straps "
 "and high-waisted full-length leggings, thick, matte, fully opaque fabric (not see-through, not shiny). Barefoot.\n")
SCENE = ("SCENE: Exactly as the start frame: a real small yoga room in an ordinary apartment, honey-coloured wooden floorboards, a plain warm-beige wall with a light switch, "
 "a tall window on the left with a sheer white curtain, a potted monstera, a low wooden shelf with rolled towels and a small candle, one small framed leaf print on the wall, "
 "a bright mustard-yellow yoga mat lying horizontally across the floor. No brand names or logos, nobody else.\n"
 "LIGHT: Soft natural daylight from the window exactly as the start frame; it does not change.\n"
 "CAMERA: A fixed phone standing on the floor about 3 metres away at mat height, straight-on side view, exactly the framing of the start frame: she and the mat in the "
 "lower-middle of the frame, plain wall above. Her whole body, both hands and both feet always in frame. No zoom-in, no close-up, no camera movement.\n")
TAIL = ("PHYSICS: Real yoga mechanics. Exactly two arms and two legs at all times; limbs never merge, bend the wrong way or pass through each other or the body. "
 "The supporting hand is flat on the mat under her shoulder, fingers spread, wrist straight, it never slides. The edge of the bottom foot stays planted on the mat. "
 "Every transition is slow and controlled, about 1–2 seconds, with steady breathing; balance holds are steady with only tiny natural micro-adjustments. "
 "Fabric stays smooth and opaque, moving only with her body. Body proportions never change. Her head and face stay on the right side of the frame and the feet on the left.\n"
 "EXPRESSION: Calm, graceful and confident, soft closed-mouth smile toward the camera, relaxed face even in the hard balance, never a wide open laugh.\n"
 "RULES: She keeps moving or holding a real yoga pose through the whole 10 seconds; she never stops to adjust clothes, wait or sway. ")
RULE_REF = ("The attached reference video is only a black-and-white line drawing of a DIFFERENT woman doing the sequence: copy ONLY her pose order, body movement "
 "and timing. Never copy her face, hair, clothes, the room, any picture or any text; the white empty areas of the drawing are NOT part of the scene. ")
RULE_END = ("From the first to the last frame she stays exactly the woman of the start frame and reference photos: same face, high black bun, dramatic hourglass body, "
 "the sage-green sports bra and leggings. One continuous take, no cuts, no scene changes.\n"
 "STYLE: Photorealistic real smartphone yoga footage, natural real-time speed, vertical 9:16, natural soft colours, slight grain, nothing glossy or CGI.\n"
 "AUDIO: Quiet room tone, her slow calm breathing, soft skin and fabric sounds on the mat; no music, no speech.\n"
 "NEGATIVE: no facial drift or identity change, no change of hairstyle or outfit, no see-through fabric, no body proportion change, no extra or missing arms or legs, "
 "no merged or twisted limbs, no backward-bent wrists or knees, no extra or malformed fingers or toes, no clothing deformation, no objects appearing or vanishing, "
 "no second person, no pictures or posters changing on the wall, no camera movement, no slow motion, no fast or jerky moves, no jumps, hands and feet never slide or teleport, "
 "no text, no watermark, no logo.")
def shots(l, note):
    return ("SHOTS (in this order, filling the whole clip" + note + "):\n" + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
D1 = shots([
 "0–0.5 s: she lies on her side on the mat exactly as the start frame, propped on her lower elbow with that hand cupping her head, upper hand on her hip, legs straight and stacked.",
 "0.5–1.5 s: she lifts her top leg straight up toward the ceiling in one smooth sweep and her top hand catches that ankle.",
 "1.5–4.0 s: she bends the top knee and draws that foot back behind her, holding the foot with her top hand (side-lying thigh stretch), chest open, and holds it.",
 "4.0–4.5 s: she releases the foot and lowers the leg back onto the bottom leg.",
 "4.5–6.0 s: she places her lower hand flat on the mat under her shoulder, straightens that arm and lifts her hips into a straight side plank, body one long line from head to feet.",
 "6.0–7.0 s: she bends her top knee and places the sole of that foot on the inner thigh of her straight bottom leg (side plank tree pose).",
 "7.0–10 s: she reaches her top arm straight up to the ceiling, fingers in a gentle mudra (thumb and index finger touching), hips lifted high, and holds the pose with a soft smile; still holding it in the final frame.",
], ", follow the attached reference video for timing and exact movement")
D2 = shots([
 "0–2 s: she holds the side plank tree pose exactly as the start frame, supporting hand flat on the mat, top foot on her inner thigh, top arm reaching up, breathing calmly.",
 "2–5 s: slowly, she lowers her top hand, catches the big toe of her top foot with two fingers and extends that leg straight up toward the ceiling, top arm and top leg "
 "forming one long straight line pointing upward, the bottom leg straight on the mat, hips lifted high (full side plank with the leg raised).",
 "5–9 s: she holds this full pose steadily, chest open, breathing slowly, a tiny natural balance adjustment.",
 "9–10 s: still holding the full pose, she turns her face to the camera with a proud soft smile; still holding it in the final frame.",
], "; no reference video for this clip, follow these words")
PR = [CHAR + SCENE + D1 + TAIL + RULE_REF + RULE_END, CHAR + SCENE + D2 + TAIL + RULE_END]
REF = "mina-mat-ep01.png;mina-yoga-sage-truoc-v2.png;mina-yoga-sage-sau-v2.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","ep01-khung-d1-sage-v2.png","",REF,"mau-d1-0.1-10.1-net.mp4",PR[0]],
        [2,"d2","video/d2.mp4","@cuoi:1","",REF,"",PR[1]]]
CUT = {1: ("0", "9.9")}  # stt -> (cat_tu, cat_den) sau khi xem clip
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
print("ok")
