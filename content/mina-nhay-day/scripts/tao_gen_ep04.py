# Mina Jump Rope EP04 Night Gym Flow. CHI 1 clip Muse 10 s (reel 14,3-24,3 s toc do goc, net ve tach nen bang net_tach_nen.py). Dung ~14-15 s bang noi lap.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep04-night-gym-flow")
P = ("CHARACTER: The woman in the start frame, an adult in her mid twenties. Whenever her face is visible it is identical to the close-up face reference: slim V-shaped jaw, defined cheekbones, dark brown almond "
 "eyes, same nose and lips; never rounder, never younger. High black ponytail, tied until the end. Same natural athletic figure as the reference photos.\n"
 "OUTFIT, the same in every frame: cream long-sleeved fitted cropped top with a wide boat neckline and a slim hot-pink halter strap, it stays exactly in place; high-waisted full-length cobalt blue leggings, thick matte opaque "
 "fabric; white crew socks, chunky white shoes, white sports watch on her left wrist.\n"
 "SCENE AND LIGHT: exactly the start frame: dark modern gym at night, rows of warm linear ceiling lights, benches and racks behind, dark rubber floor, bright even light on her. Nobody else.\n"
 "CAMERA: locked tripod, one continuous take, the framing of the start frame never changes. Whole body, shoes and rope always in frame.\n"
 "ROPE: one hot-pink rope with two pink handles, one handle firmly in EACH hand from the first to the last frame. A single continuous line of constant length with natural motion blur. On every jump it passes over her "
 "head and under both shoes; on a side swing both hands come together and the closed loop sweeps past one side of her body, never through it.\n"
 "ACTION: follow the attached reference video exactly for steps, arms and timing. In order, without any pause:\n"
 "  1) 0-3 s: she lands softly from the start frame, then light quick jumps, tapping one heel forward, then the other.\n"
 "  2) 3-5 s: jumps with a small knee lift, changing legs.\n"
 "  3) 5-7.5 s: light jumps again, feet stepping slightly apart and together.\n"
 "  4) 7.5-8.5 s: one side swing of the rope to the left of the frame, then the rope opens over her head again.\n"
 "  5) 8.5-10 s: jumps with a higher knee lift, one leg, then the other.\n"
 "She stays turned three-quarters to the left of the frame the whole time and never spins or turns her back. Head level, eyes open, looking ahead, relaxed closed-mouth smile.\n"
 "PHYSICS: real-time speed, low jumps only a few centimetres high, soft landings on the balls of her feet, wrists turning the rope, ponytail swinging, no foot sliding.\n"
 "REFERENCE VIDEO: a white outline of a DIFFERENT woman on black, grey patches are the rope; take only movement and timing from it, never her face, hair, clothes, place or the broken look of the rope.\n"
 "STYLE: photorealistic smartphone footage, vertical 9:16, natural colours, slight grain. AUDIO: rope ticks and light footsteps; no music, no speech.\n"
 "NEGATIVE: identity or face change, outfit change, second rope, broken or floating rope, rope end without a hand, rope through the body, extra or missing arms, legs or fingers, cut, zoom, camera move, slow motion, "
 "other people, glasses, text, logo, watermark.")
REF = "mina-mat-chuan.png;mina-nhay-day-cobalt-kem-truoc.png;mina-nhay-day-cobalt-kem-sau.png"
CUT = (0, 7.33)
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
row = [1,"d1","video/d1.mp4","ep04-khung-d1.png","",REF,"mau-d1-14.3-24.3-net.mp4",P,"","","",*CUT,""]
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols); w.writerow(row)
print("ok", len(P))
