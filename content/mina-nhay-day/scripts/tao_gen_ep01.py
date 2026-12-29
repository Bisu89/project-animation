# Mina Jump Rope EP01 Court Jump Rope. 1 clip 10 s lien canh: khung GPT + mau net ve (reel 0-10,5 s nen con 10 s, da cat gan).
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep01-court-jump-rope")
P = ("CHARACTER: The adult young East Asian woman from the start frame and reference photos, keep her EXACTLY: her face identical to the close-up face reference photo whenever it is visible "
 "(same eye shape, dark brown almond eyes, natural brows, same nose and lips, slim V-shaped jawline, never rounder, never becoming the woman of the reference video), small stud earrings, light makeup; "
 "long black hair in a high ponytail. Athletic hourglass figure exactly as in the reference photos, proportions never change. ALWAYS wearing, in every single frame: the dusty blue short-sleeve athletic-fit "
 "running T-shirt with a small collar notch; navy split running shorts over fitted inner shorts; thick, matte, fully opaque fabric; white running shoes, short white socks; white wireless "
 "earbuds; a black square sports watch with a white strap on her left wrist.\n"
 "SCENE: Exactly as the start frame: covered outdoor sports court, blue painted floor with coloured lines, arched metal roof, green trees, fence and basketball hoop behind. Nobody else.\n"
 "LIGHT: Soft daylight as in the start frame.\n"
 "CAMERA: One continuous take, phone fixed on a tripod at waist height, same framing as the start frame, her whole body and shoes always in frame. No zoom, no pan, no close-up, no cut.\n"
 "PROP: One thin pale mint jump rope with two mint handles, one handle in each hand the whole time. It is a single continuous rope from handle to handle, constant length and colour; it turns forward "
 "over her head and passes under both shoes on every jump, with natural motion blur. It never splits, duplicates, disappears or passes through her body.\n"
 "SHOTS (follow the attached reference video for timing and exact movement):\n"
 "  1) 0-3 s: already jumping, light quick jumps, tapping one heel out in front and then the other, feet meeting again between taps.\n"
 "  2) 3-5 s: she hops on one foot while the other knee lifts, then changes sides.\n"
 "  3) 5-8 s: her feet cross in front and open again with heel taps, in the same steady rhythm.\n"
 "  4) 8-9 s: she crosses her forearms in front of her for one turn of the rope, then opens them and jumps on.\n"
 "  5) 9-10 s: she steps out of the rope, kicks one straight leg up to hip height in front of her and lifts both handles, smiling at the camera, still moving in the final frame.\n"
 "HEAD AND TURNS: Her head always turns together with her body; she looks ahead to the right as in the reference video and looks at the camera only at the end.\n"
 "PHYSICS: Real-time speed, about two and a half jumps per second, low jumps a few centimetres high, soft landings on the balls of her feet, wrists turning the rope, ponytail bouncing naturally. The "
 "supportive sportswear stays firmly in place; only the T-shirt hem, sleeves and the loose outer layer of the shorts flutter lightly on each jump and settle on the landing, always covering her torso. Shoes never slide. Exactly two arms, two legs, five fingers on each hand.\n"
 "EXPRESSION: Focused, fresh and happy, soft closed-mouth smile, never a wide open laugh.\n"
 "RULES: The attached reference video is only a black-and-white line drawing of a DIFFERENT woman: copy ONLY her movement and timing, never her face, hair, clothes, the place, its camera moves or any text. "
 "She keeps jumping without pausing or waiting.\n"
 "STYLE: Photorealistic real smartphone footage, vertical 9:16, natural colours, slight grain, nothing glossy or CGI.\n"
 "AUDIO: Rope ticking on the floor and light footsteps; no music, no speech.\n"
 "NEGATIVE: no facial drift or identity change, no rounder face, no change of hairstyle or outfit, no body proportion change, no see-through fabric, no second rope, no broken or floating rope, no rope "
 "through the body, no extra limbs or fingers, no foot sliding, no glasses, no other people, no cut, no zoom, no slow motion, no text, no watermark, no logo.")
REF = "mina-mat-chuan.png;mina-running-blue-truoc.png;mina-running-blue-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
row = [1,"d1","video/d1.mp4","ep01-khung-d1.png","",REF,"mau-d1-0-10.5-net.mp4",P,"","","",0,9.1,""]
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols); w.writerow(row)
print("ok gen-video.csv")
