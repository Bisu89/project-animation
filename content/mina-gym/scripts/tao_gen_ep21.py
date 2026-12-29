# EP21 Squat Machine: reel goc/gym-goc-21.mp4 (fb-154, 9,3 s). Do redtee (ao phong trang phoi do buoc vat + biker den), toc duoi ngua cao.
# d1 khung GPT 3/4 truoc: hook tao dang 3 s -> buoc len buc, nam tay cam, squat. d2 khung GPT 3/4 sau rong: squat sau, KHONG ngoai lai. Khong video mau (reel goc thap soi mong).
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep21-squat-machine")
C = "redtee"
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, unchanged in every frame: her face identical to the close-up face reference photo "
 "(same eye shape, dark brown almond eyes, natural brows, same nose and lips, slim V-shaped jawline, never rounder), small stud earrings, light makeup; long glossy black "
 "hair in a high sleek ponytail. A dramatic, glamorous hourglass figure exactly as in the reference photos: a very large, full, round bust, a very tiny waist, very wide "
 "hips, very full round lifted glutes, strong shapely legs. An oversized white sports T-shirt with red color-block panels (no lettering), knotted at the waist; fitted "
 "black high-waisted biker shorts, thick, matte, fully opaque (not see-through, not shiny); white crew socks and black sneakers. No glasses, no watch, no earphones.\n")
SCENE = ("SCENE: Exactly as the start frame: a big modern industrial gym in the evening, dark ceiling with zig-zag LED strips, mezzanine railing, black plate-loaded machines, "
 "dark rubber floor. Nobody else, no other people anywhere.\nLIGHT: Exactly as the start frame; it does not change.\n"
 "CAMERA: Fixed phone on a tripod exactly where the start frame was taken, her whole body and the machine always in frame, no zoom, the camera never moves, never goes "
 "low, never moves closer.\n"
 "PROP: ONE black standing hip abduction machine exactly as in the start frame: flat black foot platform, two tall curved J-shaped handles in front, two upright "
 "padded leg pads at knee height on swing arms at both sides, weight plates on the side. It never changes shape, never moves, never duplicates.\n")
TAIL = ("PHYSICS: Controlled real-speed squats, about one rep every 1.5-2 seconds, hands keep five fingers wrapped on the handles, feet stay flat on the platform, the "
 "outside of her knees stays on the pads. Body proportions never change. The knotted T-shirt and ponytail move naturally.\n"
 "EXPRESSION: Focused and confident, calm closed mouth, never a wide open laugh.\n"
 "RULES: One continuous take, no cuts, no transition effects. She never stands idle beyond what the shots say. While squatting she looks forward at the machine and "
 "NEVER turns her head back toward the camera. From the first to the last frame she stays exactly the woman of the start frame and reference photos.\n"
 "STYLE: Photorealistic real smartphone gym footage, natural real-time speed, vertical 9:16, slight grain, nothing glossy or CGI.\n"
 "AUDIO: Machine clanks and gym room tone; no music, no speech.\n"
 "NEGATIVE: no facial drift or identity change, no rounder face, no looking back at the camera, no change of hairstyle or outfit, no see-through fabric, no other "
 "people, no low angle, no camera movement, no close-up of her hips, no cuts, no slow motion, no extra or malformed fingers, no extra limbs, no text, no watermark, no logo.")
def shots(l):
    return "SHOTS (in this order, filling the whole clip):\n" + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n"
D1 = shots([
 "For the first three seconds, as in the start frame, she poses for the camera beside the machine: hand on the handle, she sways her hips into a confident S-curve, smooths her ponytail and gives the camera one soft confident smile.",
 "She steps onto the platform facing the handles, grips both handles and sets the outside of her knees against the two leg pads.",
 "Squat abductions: she sits down into a half squat pushing her knees outward against the pads, then rises, two smooth reps, still moving in the final frame.",
])
D2 = shots([
 "As in the start frame, she stands on the platform gripping both handles, knees against the leg pads, her back to the camera.",
 "Squat abductions: she sits her hips back and down into a deep squat while pushing her knees outward so the pads swing open, then rises and lets the pads come back in, steady reps one after another, head facing forward, still moving in the final frame.",
])
REF = f"mina-mat-chuan.png;mina-gym-{C}-truoc.png;mina-gym-{C}-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","ep21-khung-d1.png","",REF,"",CHAR+SCENE+D1+TAIL],
        [2,"d2","video/d2.mp4","ep21-khung-d2.png","",REF,"",CHAR+SCENE+D2+TAIL]]
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows: w.writerow(x + [""] * (len(cols) - len(x)))
print("ok")
