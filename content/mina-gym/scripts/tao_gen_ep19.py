# EP19 Smith Press: Mina lam lai reel goc/gym-goc-19.mp4 (fb-156, 15,4 s): di vao may Smith, ngoi ghe, day vai thanh Smith; may quay sau lung, guong phia truoc.
# Do sagewl (ao ong xanh reu + quan ni ong rong kem), toc buoi thap. d1 khung GPT (hook 3 s dung canh ghe), khong video mau; d2 @cuoi:1 + mau net 5,4-15,4.
# Rut kinh nghiem EP18: chi 1 lan nhin camera (hook), khong quay lai nhieu lan.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep19-smith-press")
C = "sagewl"
CHAR = ("CHARACTER: The young East Asian woman from the start frame and reference photos, unchanged in every frame: her face identical to the close-up face reference photo "
 "(same eye shape, dark brown almond eyes, natural brows, same nose and lips, slim V-shaped jawline, never rounder), small stud earrings, light makeup; glossy black "
 "hair in a low messy bun at the nape with a few loose face-framing strands. A dramatic, glamorous hourglass figure exactly as in the reference photos: a very large, "
 "full, round bust with tasteful covered cleavage, a very tiny waist, very wide hips, very full round lifted glutes, strong shapely legs. A sage-green strapless bandeau "
 "sports top with a thick band, fully covering; high-waisted cream wide-leg sweatpants with a drawstring waist, thick, matte, fully opaque (not see-through, not shiny); "
 "chunky white-and-silver sneakers. No glasses, no watch.\n")
SCENE = ("SCENE: Exactly as the start frame: a bright modern industrial gym in daytime, a black Smith machine with a flat padded bench with NO backrest, a big wall mirror in "
 "front of the machine. Nobody else, no other people anywhere.\n"
 "LIGHT: Exactly as the start frame; it does not change.\n"
 "CAMERA: Fixed phone on a tripod behind her at a three-quarter back-side angle at chest height exactly like the start frame, her whole body and the bench always in "
 "frame, no zoom, the camera never moves, never goes low, never moves closer.\n"
 "PROP: ONE flat padded bench with NO backrest; it never changes shape, never grows a backrest, never moves. ONE Smith machine bar, a single straight rigid steel bar with the same black plates on both ends, locked in the machine's two vertical rails. It only slides "
 "straight up and down along the rails, between chin height and arms fully extended overhead, always in front of her face, never behind her head, never through her "
 "head or hands. It never bends, splits, duplicates or disappears. The mirror shows her true reflection, matching her exactly.\n")
TAIL = ("PHYSICS: Controlled real-speed reps, about one press every 1.5 seconds, her hands stay wrapped on the bar with five fingers, elbows bend and straighten naturally, "
 "she stays seated firmly, feet flat on the floor. Body proportions never change.\n"
 "EXPRESSION: Focused and confident, a soft closed-mouth smile, never a wide open laugh.\n"
 "RULES: One continuous take, no cuts, no transition effects. She never stands idle or waits beyond what the shots say. From the first to the last frame she stays "
 "exactly the woman of the start frame and reference photos.\n"
 "STYLE: Photorealistic real smartphone gym footage in daylight, natural real-time speed, vertical 9:16, slight grain, nothing glossy or CGI.\n"
 "AUDIO: Smith bar sliding and clinking, gym room tone; no music, no speech.\n"
 "NEGATIVE: no facial drift or identity change, no rounder face, no change of hairstyle or outfit, no text on clothes, no see-through fabric, no bar through the head, "
 "no bent or extra bar, no other people, no low angle, no camera movement, no close-up of her hips, no cuts, no slow motion, no extra or malformed fingers, no extra "
 "limbs, no text, no watermark, no logo.")
def shots(l):
    return ("SHOTS (in this order, filling the whole clip):\n" + "\n".join(f"  {i}) {s}" for i, s in enumerate(l, 1)) + "\n")
D1 = shots([
 "For the first three and a half seconds she poses for the camera, as in the start frame: holding the bar overhead with one hand, she sways her hips into a confident S-curve, slides her free hand from her hip up to smooth her bun, and gives the camera a soft smile over her shoulder.",
 "She turns to face the mirror, sits down on the flat bench with her back toward the camera, and grips the bar with both hands a little wider than her shoulders.",
 "She presses the bar straight up overhead and lowers it to chin height, smooth reps, ending exactly in the end frame: seated, arms pressing the bar up.",
])
D2 = shots([
 "Follow the attached reference video for timing and exact movement: continuing from the start frame, seated with her back to the camera, she presses the Smith bar straight up overhead and lowers it to chin height, steady reps one after another.",
 "Near the end she presses one last rep, lowers the bar and hooks it back on the rails.",
 "She rolls her shoulders and looks at her reflection in the mirror with a small proud smile, still moving in the final frame.",
])
RULE_MAU = ("REFERENCE VIDEO: The attached reference video is only a black-and-white line drawing of a DIFFERENT woman: copy ONLY her movement and timing, never her face, "
 "hair, clothes, the room, the people in the mirror, any text, camera moves, cuts or transition effects.\n")
REF = f"mina-mat-chuan.png;mina-gym-{C}-truoc.png;mina-gym-{C}-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","ep19-khung-d1.png","ep19-d2-dau.png",REF,"",CHAR+SCENE+D1+TAIL],
        [2,"d2","video/d2.mp4","@cuoi:1","",REF,"mau-d2-5.4-15.4-net.mp4",CHAR+SCENE+D2+RULE_MAU+TAIL]]
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for x in rows: w.writerow(x + [""] * (len(cols) - len(x)))
print("ok")
