# -*- coding: utf-8 -*-
"""Sinh ep02-lua-xanh/gen-video.csv (Mina Dance EP02 - mua dai lua xanh san chua).
Sua CUT sau moi clip roi chay lai. Chay: python scripts/tao_gen_ep02.py"""
import csv, io, os

KHUNG_D1 = "khung-d1.png"
CUT = {1: ("0", "9.14"), 2: ("0", "9.14"), 3: ("0", "9.14"), 4: ("0", "9.14"), 5: ("0", "10.0")}

CHARACTER = (
    "CHARACTER: one adult young East Asian woman, exactly the woman in the start frame and the reference photos: same face, "
    "dark brown almond eyes, small stud earrings, long black hair in a high ponytail with a grey scrunchie; curvy hourglass "
    "figure, full bust, very small waist, wide rounded hips. She wears the same outfit as the start frame: a fitted "
    "cream-ivory silk top with mandarin collar, cap sleeves and a short peplum flaring over her hips, high-waisted wide "
    "flared black silk trousers, white soft dance shoes, and she dances with one very long sky-blue silk ribbon several "
    "metres long. Her face, body, age, hair, outfit and the place never change during the clip."
)
SCENE = ("SCENE: the wide reddish stone courtyard of an old Chinese temple; behind her a long red lacquered wooden gallery "
         "with carved railings, red pillars and hanging red lanterns. The gallery is empty: no spectators anywhere.")
LIGHT = "LIGHT: warm late afternoon sunlight, soft shadows of the dancer and the ribbon on the stone floor."
CAMERA = ("CAMERA: completely static wide full-body shot at waist height; her whole body and the whole ribbon stay in frame. "
          "No zoom, no pan, no handheld shake.")
PHYSICS = ("PHYSICS: the blue ribbon is one continuous piece of light silk held in her hands; it never detaches, never "
           "changes colour or length, and it flows, loops and settles with real cloth weight, following her arms a beat "
           "later. Her feet only move when she steps; a planted foot never slides or teleports. Body proportions never change.")
EXPRESSION = "EXPRESSION: calm, absorbed, a faint proud smile, eyes following the ribbon; no talking."
RULES = ("RULES: only the movement, timing and order of moves are copied from the attached reference video. Face, body, "
         "outfit, place, light and camera come from the start frame and the reference photos; there is no audience and no "
         "stage furniture in our scene.")
STYLE = "STYLE: photorealistic live-action footage, cinematic, real human dancer, real silk, 9:16 vertical."
AUDIO = "AUDIO: no music, no voice, only faint outdoor room tone."
NEGATIVE = ("NEGATIVE: no extra people, no crowd, no animals, no text or watermark, no spinning more than one full turn, "
            "face stays sharp and never blurs or changes, feet never slide or teleport, the ribbon never splits into two or "
            "disappears, hands keep five fingers, no camera movement.")

SHOTS = {
 1: ("SHOTS, follow the attached reference video for timing and exact movement: "
     "1) she stands in the middle of the courtyard facing the camera, both hands holding the gathered blue ribbon against "
     "her chest, and slowly opens her arms so the ribbon unwinds across her body; "
     "2) she winds the ribbon around her right forearm with small circular wrist turns while her torso turns slightly to "
     "her left; "
     "3) she steps to her left and spreads both arms out at shoulder height so the ribbon stretches wide across the frame; "
     "4) she draws her arms back in, gathering the ribbon at her chest, head tilting to one side; she holds that standing "
     "pose, still, in the final frame."),
 2: ("SHOTS, follow the attached reference video for timing and exact movement: "
     "1) she turns half away from the camera and circles both arms so the ribbon loops above her head; "
     "2) she opens both arms wide to her sides with the ribbon stretched taut between her hands; "
     "3) she steps into a deep side lunge, torso leaning over the front leg while the ribbon sweeps low across the stone "
     "floor; "
     "4) she rises and lifts both arms overhead so the ribbon arcs high; she holds that pose, still, in the final frame."),
 3: ("SHOTS, follow the attached reference video for timing and exact movement: "
     "1) she throws the ribbon upward with her right arm so it arcs high over her head and falls around her; "
     "2) she steps forward into a lunge, left arm extended, sweeping the ribbon in a wide circle in front of her body; "
     "3) she makes one single turn on the spot and the ribbon spirals around her; "
     "4) she lands and extends one leg forward with a pointed toe, both arms open wide; she holds that pose, still, in the "
     "final frame."),
 4: ("SHOTS, follow the attached reference video for timing and exact movement: "
     "1) she lifts her right leg high to the side in a slow controlled extension while the ribbon loops overhead; "
     "2) she arches her upper back, both arms opening behind her, the ribbon falling in a big curve; "
     "3) she travels two steps across the courtyard and the ribbon trails behind her in a long S; "
     "4) she gathers the ribbon in both hands at her chest and turns to face the camera; she holds that pose, still, in the "
     "final frame."),
 5: ("SHOTS, follow the attached reference video for timing and exact movement: "
     "1) she swings the ribbon in big overhead circles with alternating arms while stepping from side to side; "
     "2) she bends deep backwards, head dropping back, the ribbon streaming above her; "
     "3) she sweeps the ribbon low around her feet in a full circle, turning once with it; "
     "4) she pulls the ribbon up across her body, one arm raised high, chin lifted; she holds that final pose, completely "
     "still, in the final frame."),
}

rows = []
for i in sorted(SHOTS):
    prompt = " ".join([CHARACTER, SCENE, LIGHT, CAMERA, SHOTS[i], PHYSICS, EXPRESSION, RULES, STYLE, AUDIO, NEGATIVE])
    rows.append({
        "stt": i,
        "doan": "d%d" % i,
        "luu_tai": "video/ep02-clip%d.mp4" % i,
        "khung_dau": KHUNG_D1 if i == 1 else "@cuoi:%d" % (i - 1),
        "khung_cuoi": "",
        "anh_tham_chieu": "mina-lua-mau-truoc.png;mina-lua-mau-sau.png",
        "video_mau": "mau-d%d.mp4" % i,
        "prompt": prompt,
        "am_thanh": "",
        "dung_giay": 10,
        "che_do": "",
        "cat_tu": CUT[i][0],
        "cat_den": CUT[i][1],
        "chuyen_canh": "",
    })

here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = os.path.join(here, "ep02-lua-xanh", "gen-video.csv")
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt",
        "am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
with io.open(out, "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    for r in rows:
        w.writerow(r)
print("da ghi", out, len(rows), "clip")
