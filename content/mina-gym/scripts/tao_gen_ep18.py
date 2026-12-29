# EP18 Night Treadmill: Mina lam lai reel goc/gym-goc-18.mp4 (fb-155, 11,1 s). Do moto (ao khoac zip crop den tay trang + bra kem + legging den cap cheo), toc dai.
# Chu du an: giu toc dai, bo doan uong nuoc cuoi, hook 3 s. Khong video mau (reel can mat nguoi mau). d1 khung GPT; d2 @cuoi:1.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep18-night-treadmill")
C = "moto"
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, unchanged in every frame: her face identical to the close-up face reference photo "
 "(same eye shape, dark brown almond eyes, natural brows, same nose and lips, slim V-shaped jawline, never rounder), small stud earrings, light makeup; long glossy black "
 "hair worn down with wispy bangs. A dramatic, glamorous hourglass figure exactly as in the reference photos: a very large, full, round bust with tasteful covered "
 "cleavage, a very tiny waist, very wide hips, very full round lifted glutes, strong shapely legs. An open cropped zip-up racing jacket (black body, white sleeves and "
 "white shoulder yoke, small plain patches, no lettering) over a cream ribbed sports bra; high-waisted black crossover-waist leggings, thick, matte, fully opaque "
 "(not see-through, not shiny); white knee-high socks and chunky white sneakers. No glasses, no watch.\n")
SCENE = ("SCENE: Exactly as the start frame: a small moody gym at night, a black treadmill in front of glass walls with lush tropical banana leaves lit softly outside. "
 "Nobody else, no other people anywhere.\n"
 "LIGHT: Exactly as the start frame; it does not change.\n"
 "CAMERA: Fixed phone on a tripod about 3 metres away at chest height exactly like the start frame, her whole body always in frame, no zoom, the camera never moves, "
 "never goes low, never moves closer.\n"
 "PROP: ONE treadmill at a gentle realistic incline (deck only slightly raised at the front, never a steep ramp). Once she is on it, the belt runs backward under her "
 "feet and she walks FORWARD toward the console, staying in the same spot. The machine never changes shape or position. Its screen shows only coloured lights, no text.\n")
TAIL = ("PHYSICS: Natural brisk walking at real speed, about two steps per second, heel to toe, feet always land on the belt. Long hair and open jacket sway naturally. "
 "Hand gestures have exactly five fingers. Body proportions never change.\n"
 "EXPRESSION: Playful and confident, a soft closed-mouth smile, never a wide open laugh.\n"
 "RULES: One continuous take, no cuts, no transition effects. She never stands idle or waits beyond what the shots say. From the first to the last frame she stays "
 "exactly the woman of the start frame and reference photos.\n"
 "STYLE: Photorealistic real smartphone gym footage at night, natural real-time speed, vertical 9:16, slight grain, nothing glossy or CGI.\n"
 "AUDIO: Treadmill hum and footsteps, gym room tone; no music, no speech.\n"
 "NEGATIVE: no facial drift or identity change, no rounder face, no short hair, no change of hairstyle or outfit, no text on clothes, no see-through fabric, no walking "
 "backward, no steep ramp, no other people, no low angle, no camera movement, no cuts, no slow motion, no sliding feet, no extra or malformed fingers, no extra limbs, "
 "no text, no watermark, no logo.")
def shots(l):
    return ("SHOTS (in this order, filling the whole clip):\n" + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
D1 = shots([
 "For the first three seconds, as in the start frame, she leans casually against the treadmill side rail, shifts her hip, tucks her hair behind her ear and smiles at the camera.",
 "She steps up onto the treadmill and starts walking forward toward the console, her back and the open jacket toward the camera.",
 "Still walking, she looks back over her shoulder and makes a playful finger-frame gesture with both hands (thumbs and index fingers forming a little picture frame) toward the camera, then faces forward again, still walking in the final frame.",
])
D2 = shots([
 "Continuing from the start frame, she keeps walking forward on the treadmill, arms swinging lightly, hair swaying.",
 "Still walking, she turns her head and upper body toward the camera and gives a cute peace sign with one hand next to her face and a soft smile.",
 "She faces forward again and keeps walking steadily, still walking in the final frame.",
])
REF = f"mina-mat-chuan.png;mina-gym-{C}-truoc.png;mina-gym-{C}-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","ep18-khung-d1.png","",REF,"",CHAR+SCENE+D1+TAIL],
        [2,"d2","video/d2.mp4","@cuoi:1","",REF,"",CHAR+SCENE+D2+TAIL]]
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows: w.writerow(x + [""] * (len(cols) - len(x)))
print("ok")
