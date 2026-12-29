# Mina Action EP06 He said girls can't kick (reel goc/action-goc-07.mp4 = fb-174). 3 clip, moi clip 1 mau net mot mach lien, khong lat.
# Mau net: d1 0,05-4,15 | d2 6,2-8,65 | d3 10,9-13,75 (che chu KORYO).
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep06-he-said"); C = "blacksilk"
CHAR = """CHARACTER: The young East Asian adult woman from the start frame and reference photos: same face as the close-up face reference photo (slim V-shaped jawline, dark brown almond eyes, natural brows, soft lips, small stud earrings, light makeup), never becoming the woman of the reference video; black hair in a high ponytail. Curvy hourglass figure. A plain black strapless bandeau crop top, thick matte opaque fabric that stays firmly in place; long BLACK SILK trousers with very wide straight open legs, thin, light and flowing but fully opaque; bare feet, bare hands.
TROUSERS: Always two separate trouser legs, never a skirt, never cuffed. The silk ripples and trails behind every kick. When a leg is raised, its open hem slides down no further than the middle of the calf; knee and thigh always stay covered.
SCENE: Exactly the start frame: a bright training hall, plain teal wall, wooden bench, blue foam mats with a pink border. No mirrors. She is the only person.
LIGHT: Bright and even as in the start frame; it does not change.
CAMERA: Phone on a tripod, fixed for the whole clip, one continuous take, no cut, no zoom, no pan; her whole body and the whole dummy stay in frame.
PROP: One free-standing training dummy: a lifeless solid grey RUBBER torso with a smooth faceless egg-shaped head, no arms, on a black post and heavy round base. It is a dead object: it never moves by itself, never grows a face, arms, legs or hair, never turns. Only when a kick lands does it rock away on its post and spring back upright; the base stays on the floor in the same place. Her leg never passes through it.
"""
RULES = "RULES: The attached reference video is only a line drawing of a DIFFERENT woman and shows ONE sample of the move: copy ONLY her movement, speed and rhythm; never loop it, restart it or jump back to its first pose; the clip starts from the start frame and flows on naturally. Ignore her face, hair, T-shirt, trousers, the straps on her dummy, the room, the mirror and any letters.\n"
TAIL = """PHYSICS: A real taekwondo athlete at real-time speed: quick light footwork, snapping kicks, supporting foot pivots on the ball, believable weight and momentum; loose natural body, never stiff; exactly two arms and two legs, never merged, swapped or duplicated, five fingers on each hand; body proportions never change.
EXPRESSION: Alive, playful and confident: focused eyes, blinking, sharp exhales, a cheeky hint of a smile. Never a frozen or mannequin face.
STYLE: Photorealistic real smartphone footage, vertical 9:16, natural colours and skin, slight grain, nothing glossy or CGI.
AUDIO: Loud rubber smacks as kicks land, the post creaking, bare feet squeaking on foam mats, sharp breaths; no music, no speech.
NEGATIVE: no identity change, no change of outfit or hairstyle, no top slipping, no see-through fabric, no bare thighs, no skirt, no extra limbs, no malformed hands or feet, no leg passing through the dummy, no living dummy, no second person, no camera movement, no cut, no slow motion, no text, no logo, no watermark."""
def shots(l): return "SHOTS (one continuous take):\n" + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n"
S = [shots(["0-0.6 s: from the start frame she bounces the raised knee once, looks from the camera to the dummy and sets the foot down.",
   "0.6-3.4 s: light bouncing footwork and three fast roundhouse kicks with the front leg to the dummy's side, one after another, each a loud smack that rocks the dummy.",
   "3.4-4.6 s: she drops low, ducking under an imaginary punch with fists up, then springs back up.",
   "4.6-7 s: she fires two more quick roundhouse kicks, the second one higher, at the dummy's chest.",
   "7-10 s: she hops back into her bouncing stance, flicks her ponytail, gives the camera a quick cheeky look and fires one last kick, still moving in the final frame."]),
 shots(["0-0.5 s: from the start frame, foot on the dummy's chest, she snaps the leg back and sets it down; the dummy springs upright.",
   "0.5-2 s: she steps back into a long low stance, then turns once fast over her back shoulder and drives a powerful spinning back kick, heel first, into the dummy's belly; it rocks far back.",
   "2-5 s: without a pause she throws a chain of kicks with the same leg, never putting it down: low to the side of the body, middle to the chest, then high at shoulder height, smack, smack, smack.",
   "5-7.5 s: she switches feet with a quick hop and fires two fast roundhouse kicks with the other leg.",
   "7.5-10 s: she bounces back on her toes, breathing out, fists up, still moving in the final frame."]),
 shots(["0-1 s: from the low stance she fires one quick front-leg kick to the dummy's body and sets the foot down.",
   "1-2.4 s: she turns and jumps, body spinning one full turn in the air, silk legs flying in a circle, and lands lightly on both feet facing the dummy. ONE jump, ONE spin.",
   "2.4-3.4 s: she freezes for a heartbeat in her stance, eyes on the dummy's head, then whips one huge high roundhouse kick: the top of her foot smacks the side of the dummy's smooth grey head; the dummy slams far over to the right on its post.",
   "3.4-5 s: her foot returns to the mat while the dummy swings back and wobbles.",
   "5-7.5 s: she stands up tall and relaxed, turns to the camera and dusts her palms off against each other twice.",
   "7.5-10 s: she puts one hand on her hip, raises an eyebrow and gives the camera a small winning smile, breathing, weight shifting naturally, while the dummy behind her slowly stops wobbling."])]
# d1 luot 1 hong: chan quet ngang TRUOC hinh nom, nom khong rung -> bo mau net, ta cu va that ro
LOI = "RULES: Start exactly from the start frame and flow on naturally in one unbroken performance. Her face stays turned three-quarters to the camera whenever possible.\n"
VA = "IMPACT (very important): every kick really HITS the dummy: her shin and foot slam into the NEAR side of its rubber torso (the side facing her) and STOP there, then bounce back the way they came. The leg never swings across in front of the dummy, never goes past it or behind it. At each hit the dummy jolts and tilts away to the right, then springs back.\n"
REF = f"mina-mat-chuan.png;mina-action-{C}-truoc.png;mina-action-{C}-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for i, s in enumerate(S, 1):
        r = [i, f"d{i}", f"video/d{i}.mp4", f"ep06-khung-d{i}.png", "", REF, "" if i == 1 else f"mau-d{i}-net.mp4", CHAR + s + (VA + LOI if i == 1 else RULES) + TAIL]
        w.writerow(r + [""] * (len(cols) - len(r)))
print("ok")
