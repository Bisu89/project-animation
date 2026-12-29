# EP17 Full Body + Cardio: Mina lam lai reel goc/gym-goc-17.mp4 (fb-165, 59,6 s, 8 bai moi bai mot phong). Do xanh baby babycb.
# 7 clip, moi clip khung GPT rieng cung mot gym. Video mau net (da che chu) chi cho bai quay sau lung (d2, d3, d7); bai thay mat reel -> khong mau.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep17-full-body")
C = "babycb"
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, unchanged in every frame: her face identical to the close-up face reference photo "
 "(same eye shape, dark brown almond eyes, natural brows, same nose and lips, slim V-shaped jawline, never rounder, never becoming the woman of the reference video), "
 "small stud earrings, light makeup; long glossy black hair in one loose thick braid over her left shoulder. A dramatic, glamorous hourglass figure exactly as in the "
 "reference photos: a very large, full, round bust with tasteful covered cleavage, a very tiny waist, very wide hips, very full round lifted glutes, strong shapely legs. "
 "A pastel baby blue sports bra with thin straps crossing on her upper back and matching high-waisted pastel baby blue biker shorts, thick, matte, fully opaque fabric "
 "(not see-through, not shiny); white ankle socks and white sneakers; ALWAYS a thin brown leather watch on her left wrist. No glasses, no gloves.\n")
SCENE = ("SCENE: Exactly as the start frame: an upscale boutique gym at night, warm beige walls with golden cove lighting, arched windows with night city lights, black "
 "machines, dark floor. Nobody else in the gym, no other people anywhere.\n"
 "LIGHT: Exactly as the start frame; it does not change.\n")
def cam(view):
    return (f"CAMERA: Fixed phone on a tripod about 3 metres away at chest height exactly like the start frame ({view}), her whole body always in frame, no zoom, "
            "the camera never moves, never goes low, never moves closer.\n")
def tail(mau):
    rules = ("RULES: One continuous take, no cuts, no transition effects. She keeps working the whole 10 seconds; she never stands idle or waits. ")
    if mau:
        rules += ("Follow the attached reference video for timing and exact movement. The attached reference video is only a black-and-white line drawing of a DIFFERENT "
                  "woman: copy ONLY her movement and timing, never her face, hair, clothes, the room, any text, camera moves or cuts. ")
    return (rules + "From the first to the last frame she stays exactly the woman of the start frame and reference photos.\n"
     "PHYSICS: Controlled real-speed reps about 1.5 to 2 seconds each, steady breathing; the machine is one solid object that stays in place and only its moving arm or "
     "carriage moves with her; nothing passes through her body. Five fingers on each hand. Fabric stays opaque. Body proportions never change.\n"
     "EXPRESSION: Focused, a soft closed-mouth smile now and then, never a wide open laugh.\n"
     "STYLE: Photorealistic real smartphone gym footage, natural real-time speed, vertical 9:16, natural colours, slight grain, nothing glossy or CGI.\n"
     "AUDIO: Gym room tone, weight stack clinks, her breathing; no music, no speech.\n"
     "NEGATIVE: no facial drift or identity change, no rounder face, no change of hairstyle or outfit, no other people, no low angle, no close-up of body parts, "
     "no see-through fabric, no body proportion change, no extra or malformed fingers, no extra limbs, no camera movement, no cuts, no slow motion, no jerky moves, "
     "no text, no watermark, no logo.")
def shots(l, mau):
    head = "SHOTS (in this order, filling the whole clip" + ("; follow the attached reference video for timing and exact movement" if mau else "") + "):\n"
    return head + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n"
CLIP = {
 1: ("three-quarter front view, her face visible", False, "",
     ["Starting as in the start frame, she rows on the rowing machine at a steady warm-up pace: legs push, lean back slightly, pull the handle to her lower ribs, then arms out, knees bend and she slides forward.",
      "About five smooth strokes, the cord and handle always connected to the machine, glancing at the camera with a small smile, still rowing in the final frame."]),
 2: ("three-quarter rear view, her back and her face in profile", True, "mau-d2-net.mp4",
     ["Starting as in the start frame, reverse pec deck fly: from the handles in front of her chest she sweeps both straight arms out wide to her sides and slightly back, squeezing her shoulder blades, then slowly returns.",
      "About five controlled reps, chest staying on the pad, still moving in the final frame."]),
 3: ("three-quarter rear view, her back and her face in profile", True, "mau-d3-net.mp4",
     ["Starting as in the start frame, chest-supported seated row: chest on the pad, she pulls both handles back, elbows close to her body, squeezes her back for a second, then extends her arms slowly.",
      "About five controlled reps, still pulling in the final frame."]),
 4: ("pure side view, her full profile and face visible", False, "",
     ["Starting as in the start frame, decline crunches: fingertips lightly behind her ears, she curls her upper body up toward her knees, then lowers back down slowly with control.",
      "About five reps, feet staying hooked under the pads, still crunching in the final frame."]),
 5: ("three-quarter front view, her face visible", False, "",
     ["Starting as in the start frame, leg extensions: she straightens both legs, lifting the roller pad until her legs are straight, holds one second, then lowers slowly.",
      "About five controlled reps, back against the backrest, hands on the handles, glancing at the camera with a small smile, still moving in the final frame."]),
 6: ("side view, the whole machine, her face in profile", False, "",
     ["Starting as in the start frame, seated leg press: she pushes the foot platform away until her legs are almost straight (never locking the knees), then slowly bends her knees back toward her chest.",
      "About four controlled reps, back flat on the pad, feet staying on the platform, still pressing in the final frame."]),
 7: ("three-quarter rear view, her face in three-quarter profile", True, "mau-d7-net.mp4",
     ["Starting as in the start frame, cardio finisher: she does squat jumps onto and off the low step platform, landing softly, three or four times.",
      "She steps off, grabs the black kettlebell from the floor with both hands and does kettlebell swings: hinge at the hips, then snap the hips forward swinging it to chest height, about three swings, still swinging in the final frame."]),
}
REF = f"mina-mat-chuan.png;mina-gym-{C}-truoc.png;mina-gym-{C}-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = []
for k, (view, mau, vid, sh) in CLIP.items():
    rows.append([k, f"d{k}", f"video/d{k}.mp4", f"ep17-khung-d{k}.png", "", REF, vid, CHAR + SCENE + cam(view) + shots(sh, mau) + tail(mau)])
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows: w.writerow(x + [""] * (len(cols) - len(x)))
print("ok")
