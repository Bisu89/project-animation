# -*- coding: utf-8 -*-
"""Sinh ep03-ao-do/gen-video.csv (Mina Dance EP03 - mua Don Hoang ao do, san khau spotlight).
Sua CUT sau moi clip roi chay lai. Chay: python scripts/tao_gen_ep03.py"""
import csv, io, os

KHUNG_D1 = "khung-d1.png"
CUT = {1: ("0", "7.0"), 2: ("0", "6.5"), 3: ("0", "6.8")}

CHARACTER = (
    "CHARACTER: one adult young East Asian woman, exactly the woman in the start frame and the reference photos: same "
    "face, dark brown almond eyes, small stud earrings, long black hair in a high ponytail. She wears the same costume "
    "as the start frame: a plain deep wine-red velvet top with a high mandarin collar and long close-fitting sleeves, "
    "tight over her bust and waist, a narrow black silk sash at her waist, a long black chiffon skirt smooth over her "
    "hips then flaring from mid-thigh to the floor, and soft black dance shoes. She wears NO jewellery at all: no "
    "crown, no headpiece, no necklace, no armlets, no gold; her hair is simply in a high ponytail. Curvy hourglass "
    "figure, full bust, very small waist, wide rounded hips. Her face, body, age, hair, costume and the place never "
    "change during the clip."
)
SCENE = ("SCENE: a completely dark empty theatre stage with a glossy white circular dance floor. The background is deep "
         "black with faint haze; there is no audience, no furniture and no props anywhere.")
LIGHT = ("LIGHT: one cool white spotlight from high above behind her, lighting her and a bright pool on the white floor, "
         "with her long shadow stretching across it; the rest of the stage stays black.")
CAMERA = ("CAMERA: completely static wide full-body shot at waist height; her whole body and the whole skirt hem stay in "
          "frame. No zoom, no pan, no handheld shake.")
PHYSICS = ("PHYSICS: the light black chiffon skirt swings, flares and settles with real cloth weight, following her body a "
           "beat later and flying out into a wide circle when she turns. Her feet only move when she steps; a planted foot never slides or teleports. Body proportions, "
           "costume and jewellery never change.")
EXPRESSION = "EXPRESSION: calm, absorbed, serene and proud, eyes following her hands; no talking."
RULES = ("RULES: only the movement, timing and order of moves are copied from the attached reference video. Face, body, "
         "costume, place, light and camera come from the start frame and the reference photos.")
STYLE = "STYLE: photorealistic live-action footage, cinematic stage film still look, real human dancer, 9:16 vertical."
AUDIO = "AUDIO: no music, no voice, only faint room tone."
NEG_BASE = ("NEGATIVE: no extra people, no crowd, no audience, no animals, no text or watermark, face stays sharp and "
            "never blurs or changes, feet never slide or teleport, hands keep five fingers, the skirt never changes "
            "colour or length, no jewellery, no crown or headpiece, no camera movement, no stage props appearing.")
NEG_1TURN = " No spinning more than one full turn."
NEG_SMEAR = " No uncontrolled spinning and her body never blurs into a smear."

SHOTS = {
 1: ("SHOTS, follow the attached reference video for timing and exact movement: "
     "1) she starts in the pose of the start frame, right arm raised high beside her head, then sweeps that arm down "
     "and folds deep forward from the waist, back rounded, both arms hanging and swinging past her feet; "
     "2) she uncurls slowly and rises, turning a quarter away from the camera, both forearms lifting in front of her "
     "chest; "
     "3) she opens both arms up and out into a wide high V above her head, chin lifting, the black skirt settling "
     "around her; "
     "4) she bends both elbows and brings her hands in beside her head with open classical dance palms; she holds that "
     "standing pose, still, in the final frame."),
 2: ("SHOTS, follow the attached reference video for timing and exact movement: "
     "1) from hands beside her head she opens both arms wide out to her sides at shoulder height, torso turning "
     "slightly; "
     "2) she draws both palms together in front of her chest and lifts one knee high in a slow controlled balance, the "
     "skirt falling off the raised thigh; "
     "3) she lowers the foot, steps across the lit circle and makes one single smooth turn on the spot so the black "
     "skirt flares out in a full circle around her; "
     "4) she stops facing three-quarters to the camera and extends one arm forward and up, the other low behind her; "
     "she holds that pose, still, in the final frame."),
 3: ("SHOTS, follow the attached reference video for timing and exact movement: "
     "1) she reaches her left arm high on a diagonal and leans her torso away under it, the skirt trailing; "
     "2) she travels two gliding steps across the white circle with her back half to the camera, both arms rising "
     "overhead, then opens them wide as she turns to face front; "
     "3) she brings both hands down in front of her face and out to the sides at hip height, eyes straight at the "
     "camera, then steps forward reaching one hand toward the camera; "
     "4) she pushes into two quick turns on the spot, the wide black skirt flying out in a circle, and lands facing "
     "the camera with one arm raised and the other across her body; she holds that final pose, completely still, in "
     "the final frame."),
}

rows = []
for i in sorted(SHOTS):
    neg = NEG_BASE + (NEG_SMEAR if i == 3 else NEG_1TURN)
    prompt = " ".join([CHARACTER, SCENE, LIGHT, CAMERA, SHOTS[i], PHYSICS, EXPRESSION, RULES, STYLE, AUDIO, neg])
    rows.append({
        "stt": i,
        "doan": "d%d" % i,
        "luu_tai": "video/ep03-clip%d.mp4" % i,
        "khung_dau": KHUNG_D1 if i == 1 else "@cuoi:%d" % (i - 1),
        "khung_cuoi": "",
        "anh_tham_chieu": "mina-do-mau-truoc.png;mina-do-mau-sau.png",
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
out = os.path.join(here, "ep03-ao-do", "gen-video.csv")
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt",
        "am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
with io.open(out, "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    for r in rows:
        w.writerow(r)
print("da ghi", out, len(rows), "clip")
