# -*- coding: utf-8 -*-
"""Sinh ep01-donhoang/gen-video.csv cho Mina Dance EP01 (bai Don Hoang ngoi don go).
Sua CUT roi chay lai sau moi clip. Chay: python scripts/tao_gen_ep01.py"""
import csv, io, os

KHUNG_D1 = "khung-d1e.png"          # anh khung dau clip 1 (chu du an chot)
CUT = {1: ("0", "8.6"), 2: ("0", "8.0"), 3: ("0", "8.1")}   # cat_tu, cat_den sau khi xem clip

CHARACTER = (
    "CHARACTER: one adult young East Asian woman, exactly the woman in the start frame and the reference photos: "
    "same face, dark brown almond eyes, small stud earrings, long black hair in a high ponytail with a grey scrunchie; "
    "curvy hourglass figure, full bust, very small waist, wide rounded hips. She wears the same outfit as the start frame: "
    "ivory-white silk cross-collar hanfu top with very long white water sleeves hanging past her hands, wide red silk sash "
    "knotted at the side, high-waisted pleated ivory silk skirt sweeping the floor, soft white shoes. "
    "Her face, body, age, hair, outfit and the room never change during the clip."
)
SCENE = ("SCENE: the hall of an old Dunhuang cave temple, tall pale plaster wall with faded Buddhist murals behind her, "
         "worn stone floor, a carved dark-wood Chinese drum stool beside her that she sits on and dances from.")
LIGHT = ("LIGHT: one warm shaft of late afternoon sun from the side; her body and the long sleeves throw a large sharp "
         "shadow across the mural wall behind her, the shadow moving with her; soft dust in the beam.")
CAMERA = ("CAMERA: completely static full-body shot, camera at waist height, whole body, the stool and the shadow on the "
          "wall stay in frame the whole time. No zoom, no pan.")
PHYSICS = ("PHYSICS: she really sits on the stool and it carries her weight; the stool never moves or changes size. "
           "The long water sleeves stay attached at her wrists, unroll and coil back with each throw and settle with real "
           "cloth weight; the pleated skirt follows her legs. Feet only move when she steps; a planted foot never slides "
           "or teleports. Body proportions never change.")
EXPRESSION = "EXPRESSION: calm, absorbed, eyes following her own hands, a faint serene smile; no talking."
RULES = ("RULES: only the movement, timing and order of moves are copied from the attached reference video. Face, body, "
         "age, outfit, place, light and camera come from the start frame and the reference photos. The dancer is the adult "
         "woman of the photos, never a child and never anyone else.")
STYLE = "STYLE: photorealistic live-action footage, cinematic, real human dancer, real cloth, 9:16 vertical."
AUDIO = "AUDIO: no music, no voice, only faint room tone."
NEGATIVE = ("NEGATIVE: no extra people, no animals, no ring light, no modern furniture, no text or watermark, "
            "no spinning more than one full turn, face stays sharp and never blurs or changes, feet never slide or "
            "teleport, sleeves never detach or change length, hands keep five fingers, no jumps, no camera movement.")

SHOTS = {
 1: ("SHOTS, follow the attached reference video for timing and exact movement: "
     "1) she starts with her back to the camera facing the mural wall, then turns to her left to face the camera, both arms "
     "opening low and away from her body, the long sleeves trailing after her hands; "
     "2) she steps back to the stool and sinks down onto it, sitting upright with knees apart, the sleeves and skirt falling "
     "to both sides; "
     "3) seated, her right arm lifts overhead and bends into a Dunhuang S-curve while her left hand comes to her chest with "
     "orchid fingers, head tilting to the right, torso curving; "
     "4) still seated she leans to her left as her right leg extends forward with a pointed foot and both arms sweep down and "
     "across her body in long arcs, the sleeves following; she holds that leaning seated pose, still, in the final frame."),
 2: ("SHOTS, follow the attached reference video for timing and exact movement: "
     "1) seated on the stool she gathers both hands low in front of her waist, torso twisting to her left, right foot sliding "
     "out along the floor; "
     "2) she pushes up off the stool to half standing, her right arm shooting straight up so the sleeve snaps upward, left leg "
     "stretched back behind her; "
     "3) she lowers back onto the edge of the stool, both palms rising in front of her chest in an orchid-finger gesture, head "
     "tilted down toward her hands; "
     "4) both arms open wide to her right in a slow arc, left arm high and torso arching slightly back, the sleeves sweeping "
     "across the wall shadow; she holds that pose, still, in the final frame."),
 3: ("SHOTS, follow the attached reference video for timing and exact movement: "
     "1) seated, both hands come up beside her head with elbows high in the Dunhuang flower gesture, head tilting from side to "
     "side with the hands; "
     "2) her right leg extends far out to the side along the floor with a pointed foot and her torso leans deep over it, both "
     "arms sweeping low and the sleeves dragging on the stone; "
     "3) she gathers back in, torso rising upright on the stool, both arms curling up above her head, chin lifted; "
     "4) she settles slowly: one hand with orchid fingers near her chin, the other arm reaching out low to the side, breathing "
     "out; she holds that final seated pose, completely still, in the final frame."),
}

rows = []
for i in (1, 2, 3):
    prompt = " ".join([CHARACTER, SCENE, LIGHT, CAMERA, SHOTS[i], PHYSICS, EXPRESSION, RULES, STYLE, AUDIO, NEGATIVE])
    rows.append({
        "stt": i,
        "doan": "d%d" % i,
        "luu_tai": "video/ep01-clip%d.mp4" % i,
        "khung_dau": KHUNG_D1 if i == 1 else "@cuoi:%d" % (i - 1),
        "khung_cuoi": "",
        "anh_tham_chieu": "mina-mua-mau-truoc.png;mina-mua-mau-sau.png",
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
out = os.path.join(here, "ep01-donhoang", "gen-video.csv")
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt",
        "am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
with io.open(out, "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    for r in rows:
        w.writerow(r)
print("da ghi", out)
