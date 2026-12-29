# Mina Action EP05 Wait for the Last Kick (reel goc/action-goc-06.mp4 = fb-224). 3 clip.
# Mau net: d1 0,13-3,13 lat ngang | d2 KHONG mau (net roi, co chu tren bao) | d3 8,25-11,15 lat ngang.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep05-last-kick"); C = "blacksilk"
CHAR = """CHARACTER: The young East Asian adult woman from the start frame and reference photos: same face as the close-up face reference photo (slim V-shaped jawline, dark brown almond eyes, natural brows, soft lips, small stud earrings, light makeup), never becoming the woman of the reference video; black hair in a high ponytail. Curvy hourglass figure. A plain black strapless bandeau crop top, thick matte opaque fabric that stays firmly in place; long BLACK SILK trousers with very wide straight open legs, thin, light and flowing but fully opaque; bare feet, bare hands.
TROUSERS: Always two separate trouser legs, never a skirt, never cuffed. The silk ripples, swings and trails behind every kick with a soft satin shine. When a leg is raised, its open hem slides down no further than the middle of the calf; the knee and thigh always stay covered.
SCENE: Exactly the start frame: a dark training hall, three round glowing disc lamps, dark grey wall with a warm light strip, dark blue mat. Nobody else.
LIGHT: As in the start frame and constant: soft light on her face and body, a cool rim light that keeps the black silk clearly separated from the dark background.
CAMERA: Phone standing low near the mat, fixed for the whole clip, one continuous take, no cut, no zoom, no pan; her whole body stays in frame.
PROP: One single tall black free-standing punching bag on a round base on the right. Solid and heavy: her leg never passes through it; when hit it rocks and settles back; it never moves away, splits or duplicates.
"""
MAU = "RULES: The attached reference video is only a line drawing of a DIFFERENT woman and shows ONE sample of the move: copy ONLY her movement and timing; never loop it, restart it or jump back to its first pose; the clip starts from the start frame and flows on naturally. Ignore her face, hair, clothes, the room, the camera angle and any letters.\n"
LOI = "RULES: Start exactly from the start frame and flow on naturally in one unbroken performance. Her face is turned toward the camera whenever the move allows.\n"
TAIL = """PHYSICS: A real elite martial artist at real-time speed: fast sharp kicks, clean controlled balance, supporting foot pivots on the ball, believable weight, gravity and momentum; hips open naturally; exactly two arms and two legs, never merged, swapped or duplicated, five fingers on each hand; body proportions never change.
EXPRESSION: Cool, calm, alive: focused eyes, blinking, steady breath, a hint of confidence. Never a frozen or mannequin face.
STYLE: Photorealistic cinematic smartphone footage, vertical 9:16, natural skin, slight grain, nothing glossy or CGI.
AUDIO: Quiet hall ambience, silk whooshing with each kick, foot thuds, sharp breaths; no music, no speech.
NEGATIVE: no identity change, no change of outfit or hairstyle, no top slipping, no see-through fabric, no bare thighs, no skirt, no extra limbs, no malformed hands or feet, no leg passing through the bag, no second person, no camera movement, no cut, no text, no logo, no watermark."""
def shots(l): return "SHOTS (one continuous take):\n" + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n"
S = [
 CHAR + shots(["0-1.5 s: from the start frame, standing on her left leg, she lifts the straight right leg higher and higher in one smooth powerful sweep while her torso leans down to the left, until it points straight up to the ceiling in a perfect vertical standing split.",
  "1.5-3.5 s: she HOLDS the vertical split, rock steady, toes pointed at the lamps, only her breath, ponytail and the silk moving; she turns her face to the camera, calm and cool.",
  "3.5-7 s: without ever putting the right foot down she bends the knee and snaps three fast high side kicks in the air at head height, each one sharp, the silk leg cracking like a flag.",
  "7-10 s: she lowers the leg under control, turns smoothly into a loose fighting stance, eyes on the camera, still moving in the final frame."]) + MAU + TAIL,
 CHAR + shots(["0-0.8 s: from the start frame, foot on the bag, she pulls the right leg back and sets the foot down behind her.",
  "0.8-2.5 s: she spins once fast over her back shoulder and whips a high spinning hook kick, the heel slapping the upper bag; the bag rocks, the silk legs flare open.",
  "2.5-4.5 s: she lands, steps, and fires a full-power high roundhouse kick with the right leg into the upper bag with a loud thud, then the foot returns to the mat.",
  "4.5-6 s: she raises the right leg once more in a slow, controlled side kick and rests her heel on the very top of the bag, leg straight.",
  "6-10 s: she holds the leg there with perfect balance, lowers her guard, turns her face to the camera with a small cool smile, then slowly takes the leg down, still moving in the final frame."]) + LOI + TAIL,
 CHAR + shots(["0-0.7 s: from the loaded stance she swings her arms and takes one quick step into the turn.",
  "0.7-2 s: she jumps high off the mat, body spinning one full turn in the air, and whips one leg around in a big jumping spinning kick at head height toward the right, both feet clearly off the ground, silk legs flying in a wide circle, ponytail whipping. She does not touch the bag. ONE jump, ONE spin, ONE kick.",
  "2-3.2 s: she lands softly on both feet, knees bending, arms opening for balance, and straightens up.",
  "3.2-4.5 s: she gives the camera one short cool look over her shoulder.",
  "4.5-10 s: she turns her back and walks calmly away from the camera into the dark back of the hall, silk trousers swaying, never looking back, still walking in the final frame."]) + MAU + TAIL]
REF = f"mina-mat-chuan.png;mina-action-{C}-truoc.png;mina-action-{C}-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for i, p in enumerate(S, 1):
        r = [i, f"d{i}", f"video/d{i}.mp4", f"ep05-khung-d{i}.png", "", REF, "" if i == 2 else f"mau-d{i}-net.mp4", p]
        w.writerow(r + [""] * (len(cols) - len(r)))
print("ok")
