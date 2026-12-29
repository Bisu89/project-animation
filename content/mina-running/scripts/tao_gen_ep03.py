# Mina Running EP03 Run Like You Fly. d1: khung GPT + mau net sai buoc (cham 2,6x), d2: @cuoi:1 + mau net nhay chan sao/nang cao dui (luot 1 khong mau: Muse chi chay, bo qua dong tac).
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep03-run-like-you-fly")
CHAR = ("CHARACTER: The woman in the start frame, an adult in her mid twenties. Her face stays identical to the close-up face reference in every frame: slim V-shaped jaw, dark brown almond eyes, natural brows, same nose and "
 "lips, never rounder. Long black hair in a low ponytail under the cap. Same hourglass figure as in the start frame, with very LONG slender legs, leg length exactly as in the start frame and never shorter.\n"
 "OUTFIT, the same in every frame: white fitted top with three-quarter sleeves, thick opaque fabric; blush-pink high-waisted biker shorts with two full leg sleeves whose hems stay HALFWAY between hip and knee on both legs, "
 "also when a knee is lifted, never riding up, thick matte opaque fabric; blush-pink cap; low white socks, pink running shoes; black sports watch on her LEFT wrist.\n"
 "SCENE AND LIGHT: exactly the start frame: a wide smooth riverside path at golden sunset, low dark metal railing, shimmering river, hazy tree line, warm rim light, her face softly lit. Nobody else, no signs.\n")
CAM = ("CAMERA: long telephoto lens, one continuous take, gliding sideways to the left at exactly her speed and constant distance, so she stays in the middle of the frame, whole body from cap to shoes always visible, "
 "while the railing, river and trees slide past behind her to the right.\n")
END = ("MOTION QUALITY: soft, fluid and organic like a real experienced runner: weight sinks gently into each landing knee, then the ankle pushes off; hips and shoulders counter-rotate a little; loose hands; ponytail follows "
 "every stride; every step slightly different and always carrying her FORWARD along the path. Left and right legs strictly alternate, exactly two legs and two arms, each arm swings with the opposite leg, feet grip the ground.\n"
 "EXPRESSION: calm, focused, eyes on the path ahead, soft closed-mouth smile.\n"
 "STYLE: photorealistic real camera footage, vertical 9:16, natural colours and skin, slight grain, nothing glossy or CGI. AUDIO: soft footsteps, light breeze; no music, no speech.\n"
 "NEGATIVE: stiff robotic motion, mechanical repeated loop, treadmill look, moving on the spot, foot sliding, hovering in the air, legs merging or swapping, extra or missing limbs or fingers, short legs, stocky proportions, "
 "body proportion change, identity or face change, rounder face, outfit change, shorts riding up, shorts getting shorter, see-through fabric, cap falling off, cut, zoom, close-up, other people, text, logo, watermark.")
P1 = (CHAR + CAM + "ACTION, moving to the left of the frame, without any pause:\n"
 "  1) 0-4 s, graceful slow motion: from the highest point of the leap in the start frame she comes down, the front foot lands softly, the knee gives, and she pushes straight off into the next long flying bound with the "
 "OTHER leg in front, then one more; arms sweep wide, both feet leave the ground in each bound. Follow the attached reference video for these bounds.\n"
 "  2) 4-6 s: the last landing flows into running, the strides become shorter and quicker, still smooth slow motion.\n"
 "  3) 6-10 s: she runs fast and light with an upright chest, elbows bent, ponytail streaming, still running in the final frame.\n"
 "REFERENCE VIDEO: a rough black line drawing of a DIFFERENT woman doing the bounds of step 1; take only leg and arm movement and rhythm from it. Ignore her face, hair, body, clothes, shorts, background lines and small size. Do "
 "not loop it; when it ends, continue with steps 2 and 3.\n" + END)
P2 = (CHAR + CAM + "ACTION, one unbroken performance moving to the left of the frame. The movements are CLEARLY different from normal running, with the front thigh lifted up to horizontal every time:\n"
 "  1) 0-0.5 s: from the start frame the rising knee goes straight on up to hip height.\n"
 "  2) 0.5-4 s: BIG SKIPS, step-hop, step-hop: standing tall on one straight leg she hops on that same foot while the other thigh is lifted to horizontal with the lower leg hanging down and toes pulled up, the opposite fist "
 "comes up to her chin; the lifted foot comes down, she steps and hops on it, and the other knee goes up. Four clear skips, left, right, left, right, each hop floating softly and carrying her forward.\n"
 "  3) 4-7 s: HIGH KNEES: torso upright, short quick steps on the balls of her feet, each knee driven up to hip height in front of her, bent arms pumping, still advancing along the path.\n"
 "  4) 7-10 s: she opens up into a fast free run with long strides, still running in the final frame.\n"
 "REFERENCE VIDEO: a white outline of a DIFFERENT woman on black, first skipping (steps 1-2), then doing high knees (step 3). Copy her leg lift, hop, arm action and rhythm. She does them on the spot, but the woman in this clip "
 "always travels forward and the background keeps sliding past. Ignore the outline's face, hair, body, clothes, stray lines and the black background. Do not loop it.\n" + END)
REF = "mina-mat-chuan.png;ep03-khung-d1.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","ep03-khung-d1.png","","mina-mat-chuan.png","mau-d1-net.mp4",P1,"","","","","7.9"], [2,"d2","video/d2.mp4","@cuoi:1","",REF,"mau-d2-net.mp4",P2]]
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols); [w.writerow(x + [""] * (len(cols) - len(x))) for x in rows]
print("ok", len(P1), len(P2))
