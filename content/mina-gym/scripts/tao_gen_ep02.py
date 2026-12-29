# EP02: Mina tập lại reel goc/gym-goc-02.mp4 (78 s, back day) — chủ dự án lấy đủ 6 bài, video < 60 s: d1 = 1,8–11,8 s (giãn người, cởi áo thun đen
# ngoài áo bra, buộc tóc), d2 = 17,2–27,2 s (seated row máy chest-supported). Phòng gym vách kính, quay từ sau lưng.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep02-back-day")

CHAR = ("CHARACTER: The young East Asian woman from the reference photos, unchanged in every frame: same face, dark brown almond eyes, natural brows, "
 "soft lips, small stud earrings, light makeup; long straight black hair in a high ponytail with a grey scrunchie that swings as she moves. Curvy hourglass "
 "figure, a large full rounded bust, very small waist, wide rounded hips, full round lifted glutes, strong shapely legs. A WHITE sports bra top in thick, matte, "
 "fully opaque fabric (not see-through) with a thin-strap racer back, her toned back visible; very wide-leg light pink trousers with small black polka dots, "
 "high-waisted and cinched at her tiny waist; white sneakers.\n")
SCENE = ("SCENE: Exactly as the start frame: a real modern commercial gym on a sunny afternoon, a huge floor-to-ceiling glass wall in front of her looking out "
 "onto a street with a pinkish-red apartment block and trees, a curved dark ceiling beam, pale grey concrete floor with sunlight streaks, a black plate-loaded "
 "chest-supported seated row machine, a black gym bag and a spare weight plate on the floor. Nobody else.\n"
 "LIGHT: Bright afternoon daylight through the glass, slight backlight haze, exactly as the start frame; the light does not change.\n"
 "CAMERA: Fixed phone camera on the floor a few metres directly BEHIND her, waist height, exactly the framing of the start frame, her whole body always in "
 "frame, no zoom, no pan, no tilt.\n")
TAIL = ("PHYSICS: Real strength-training mechanics: chest stays on the pad, elbows drive straight back close to the body, shoulder blades squeeze together then stretch forward; feet stay planted and never slide or teleport. The machine and weight plates never move or change. "
 "Every rep is controlled at real gym speed, about 1.5–2 seconds per rep. Fabric stays smooth and opaque, moving only with her body. Body proportions never change.\n"
 "EXPRESSION: Focused, calm, steady breathing, a hint of effort on the hardest part of each rep.\n"
 "RULES: She keeps working through the whole 10 seconds; she never stands idle, waits or sways. The attached reference video is only a black-and-white line "
 "drawing of a DIFFERENT woman doing the workout, and it may contain camera cuts: copy ONLY her exercise order, body movement and rep timing. Never copy her face, "
 "hair, clothes, the room, any animal or any text. From the first to the last frame she stays exactly the woman of the start frame and reference photos: same "
 "face, high black ponytail with grey scrunchie, curvy hourglass body, the white racer-back sports bra top and pink polka-dot wide trousers. The camera stays fixed and wide, "
 "seen from behind, her whole body always in frame, no zoom-in, no close-up.\n"
 "STYLE: Photorealistic real smartphone home-workout footage, natural real-time speed, vertical 9:16, natural colours, slight grain.\n"
 "AUDIO: Quiet room tone, her steady breathing, the machine's weight plates clinking softly, distant gym sounds; no music, no speech.\n"
 "NEGATIVE: no facial drift or identity change, no change of hairstyle or outfit, no see-through fabric, no body proportion change, no extra or malformed fingers, "
 "hands keep five fingers, no extra limbs, no clothing deformation, no nudity, the sports bra stays on and in place the whole time, no objects appearing or vanishing, no second person, "
 "no pets, no camera movement, no slow motion, no jerky moves, no jumps, feet never slide or teleport, no text, no watermark, no logo.")
def shots(l, cut_note):
    return ("SHOTS (in this order, filling the whole clip, follow the attached reference video for timing and exact movement" + cut_note + "):\n"
            + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
D1 = shots([
 "Seen from behind, wearing a loose black T-shirt over the white sports bra, she stretches both arms straight up overhead with her hands clasped, leaning slightly side to side.",
 "She crosses her arms, grabs the hem and pulls the black T-shirt off over her head in one natural move, revealing the white racer-back sports bra already on underneath, and drops the T-shirt onto the gym bag beside her.",
 "She puts her hands on her hips and rolls her shoulders back once.",
 "She raises both arms behind her head and re-ties her high ponytail with the grey scrunchie, elbows out, still tying it in the final frame.",
], "; the reference cuts once, here it is one continuous take")
D2 = shots([
 "Seen from behind, seated on the row machine with her chest on the pad, she pulls both handles back, elbows driving past her ribs, shoulder blades squeezing together so the line of her spine deepens, then extends her arms forward under control.",
 "She repeats the row smoothly, about 2 seconds per rep, four to five reps in total, filling the whole clip.",
 "Final rep: she holds the squeeze for one beat with elbows back in the final frame.",
], "")
D3 = shots([
 "Seen from behind, seated on the same row machine (seat lowered a notch so the pad meets her chest), she takes the wide outer grips and rows with her elbows flared out wide to shoulder height, upper back squeezing, then extends forward under control.",
 "She repeats the wide-grip row smoothly, about 2 seconds per rep, four to five reps, filling the whole clip.",
 "Final rep: she holds the squeeze with elbows wide for one beat in the final frame.",
], "")
D4 = shots([
 "Seen from behind, still seated on the same row machine, she rests her left hand on the machine frame and rows ONE handle with her right arm only, elbow driving back past her ribs, her torso staying square.",
 "She repeats the single-arm row smoothly, about 2 seconds per rep, four to five reps, filling the whole clip.",
 "Final rep: she holds the squeeze for one beat in the final frame.",
], "")
D5 = shots([
 "Seen from behind, standing in front of the row machine, she leans slightly forward, braces her left hand on the frame and pulls one handle with her right arm toward her hip, elbow back, then lowers it under control.",
 "She repeats the standing single-arm row smoothly, about 2 seconds per rep, four to five reps, filling the whole clip.",
 "Final rep: she holds the top for one beat in the final frame.",
], "")
D6 = shots([
 "Seen from behind at a three-quarter angle, kneeling on the pad of the high-row pulldown machine, she pulls both overhead handles down and back until her hands reach her shoulders, shoulder blades squeezing down, then lets them rise under control.",
 "She repeats smoothly, about 2 seconds per rep, four to five reps, filling the whole clip.",
 "Final rep: she holds the pulled-down position for one beat in the final frame.",
], "")
SCENE6 = (SCENE.replace("a huge floor-to-ceiling glass wall in front of her looking out onto a street with a pinkish-red apartment block and trees, a curved dark ceiling beam,",
    "another corner of the same gym next to a floor-to-ceiling glass wall with sunny sky and buildings outside, a white concrete pillar, a grey-and-orange evaporative air cooler on the right,")
  .replace("a black plate-loaded chest-supported seated row machine, a black gym bag and a spare weight plate on the floor.", "a black plate-loaded kneeling high-row pulldown machine.")
  .replace("directly BEHIND her", "behind her at a three-quarter angle"))
PR = [CHAR + SCENE + D1 + TAIL, CHAR + SCENE + D2 + TAIL, CHAR + SCENE + D3 + TAIL, CHAR + SCENE + D4 + TAIL, CHAR + SCENE + D5 + TAIL, CHAR + SCENE6 + D6 + TAIL]
REF = "mina-gym-bra-truoc.png;mina-gym-bra-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","ep02-khung-d1.png","",REF,"mau-d1-1.8-11.8-net.mp4",PR[0]],
        [2,"d2","video/d2.mp4","ep02-khung-d2.png","",REF,"mau-d2-17.2-27.2-net.mp4",PR[1]],
        [3,"d3","video/d3.mp4","@cuoi:2","",REF,"mau-d3-28.2-38.2-net.mp4",PR[2]],
        [4,"d4","video/d4.mp4","@cuoi:3","",REF,"mau-d4-39-49-net.mp4",PR[3]],
        [5,"d5","video/d5.mp4","ep02-khung-d5.png","",REF,"mau-d5-49.3-59.3-net.mp4",PR[4]],
        [6,"d6","video/d6.mp4","ep02-khung-d6.png","",REF,"mau-d6-59.8-69.8-net.mp4",PR[5]]]
CUT = {}  # stt -> (cat_tu, cat_den) sau khi xem clip
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows:
        x = x + [""] * (len(cols) - len(x))
        if x[0] in CUT: x[11], x[12] = CUT[x[0]]
        w.writerow(x)
print("ok")
