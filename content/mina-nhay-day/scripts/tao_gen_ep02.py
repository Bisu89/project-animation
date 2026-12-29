# Mina Jump Rope EP02 Coral Court. CHI 1 clip Muse 10 s (reel 0-10,6 s nen con 10 s, da lam mo mat nguoi mau).
# Len ~15 s khi dung: phat 0 -> ~6 s roi quay lai cho tu the trung (~1 s) va phat toi het.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep02-coral-court")
P = ("CHARACTER: The woman in the start frame, an adult in her mid twenties. Whenever her face is visible it is identical to the close-up face reference: slim V-shaped jaw, defined cheekbones, dark brown almond "
 "eyes, same nose and lips; never rounder, never younger. High black ponytail, tied until the end. Same natural athletic figure as the reference photos.\n"
 "OUTFIT, the same in every frame: coral-orange sleeveless cropped sports top with firm shoulder straps, black high-waisted training shorts, both supportive, matte and opaque, nothing shifts or rides up; "
 "white shoes with coral-red soles, short white socks, white earbuds, white sports watch on her left wrist.\n"
 "SCENE AND LIGHT: exactly the start frame: covered sports court, blue floor, dark-green metal roof, concrete steps, trees, warm late-afternoon backlight. Nobody else.\n"
 "CAMERA: locked tripod at chest height, one continuous take, the framing of the start frame never changes. Whole body and shoes always in frame, empty space on the right.\n"
 "ROPE: one thin pale mint rope with two mint handles, one handle firmly in EACH hand from the first to the last frame. A single continuous line of constant length that passes over her head and under both shoes "
 "on every jump, with natural motion blur.\n"
 "ACTION: follow the attached reference video exactly for steps, arms and timing. In order, without any pause:\n"
 "  1) 0-3 s: light quick jumps, tapping one heel forward, then the other.\n"
 "  2) 3-5 s: hopping on one foot with the other knee lifted, changing sides.\n"
 "  3) 5-8 s: feet crossing in front and opening again, same steady rhythm.\n"
 "  4) 8-9 s: forearms cross in front for one turn of the rope, then open.\n"
 "  5) 9-10 s: one straight leg kicks up to hip height toward the empty space on the right while BOTH hands, still holding their handles, rise and swing the rope in one curve. Her leg, shoe and both hands stay in frame.\n"
 "Head level, looking ahead to the right, soft closed-mouth smile; she looks at the camera only during the kick.\n"
 "PHYSICS: real-time speed, about two and a half low jumps per second, soft landings on the balls of her feet, wrists turning the rope, ponytail swinging, no foot sliding.\n"
 "REFERENCE VIDEO: a black-and-white line drawing of a DIFFERENT woman; take only movement and timing from it, never her face, hair, clothes, place or camera angle.\n"
 "STYLE: photorealistic smartphone footage, vertical 9:16, natural colours, slight grain. AUDIO: rope ticks and light footsteps; no music, no speech.\n"
 "NEGATIVE: identity or face change, outfit change, second rope, broken or floating rope, rope end without a hand, rope through the body, extra or missing arms, legs or fingers, cut, zoom, camera move, slow motion, "
 "other people, glasses, text, logo, watermark.")
REF = "mina-mat-chuan.png;mina-nhay-day-coral-truoc.png;mina-nhay-day-coral-sau.png"
CUT = (0, 9.75)
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
row = [1,"d1","video/d1.mp4","ep02-khung-d1.png","",REF,"mau-d1-0-10.6-net.mp4",P,"","","",*CUT,""]
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols); w.writerow(row)
print("ok", len(P))
