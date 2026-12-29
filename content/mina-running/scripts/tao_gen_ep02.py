# Mina Running EP02 Lakeside Run. 1 clip lien 10 s quay cham, khung GPT + mau net reel 1,0-11,0 s (khong lap).
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep02-lakeside-run")
P = ("CHARACTER: The woman in the start frame, an adult in her mid twenties. Her face stays identical to the close-up face reference in every frame: slim V-shaped jaw, dark brown almond eyes, natural brows, same nose and lips, "
 "never rounder. Long black hair in a low ponytail under the cap. Same hourglass figure as the reference photos, with very LONG slender legs, long thighs and long calves, leg length exactly as in the start frame from first to last frame.\n"
 "OUTFIT, the same in every frame: white cropped athletic top with a black shoulder panel, thick matte opaque supportive fabric that stays firmly in place; white high-waisted fitted shorts, thick opaque fabric, the hem never "
 "rides up; charcoal grey cap with nothing on it; small earrings; white low ankle socks, white running shoes; black sports watch on her LEFT wrist.\n"
 "SCENE AND LIGHT: exactly the start frame: a paved lakeside park path, strip of green grass, calm green lake, weeping willows softly out of focus, soft daylight. Nobody else, no signs.\n"
 "CAMERA: beautiful slow-motion sports footage, long telephoto lens, one continuous take. The camera glides sideways at exactly her speed, so she stays in the middle of the frame while the grass, lake and willows slide past "
 "behind her to the right. The tree trunk at the right edge slides out of frame in the first second; later one soft blurred trunk passes quickly between her and the camera. The camera comes only slightly closer; her "
 "whole body, from cap to shoes, stays in frame.\n"
 "ACTION, one single unbroken run toward the left of the frame, following the attached reference video for stride, arms and timing:\n"
 "  1) 0-3 s: from the start frame the front foot lands softly and rolls from heel to toe, the back leg folds and swings through into the next long floating stride, seen from her front three-quarter side.\n"
 "  2) 3-7 s: she keeps running in the same easy rhythm, relaxed shoulders, elbows bent, arms swinging loosely opposite to the legs, ponytail lifting and falling with each stride, eyes on the path ahead.\n"
 "  3) 7-10 s: the camera drifts round to her side view; she glances briefly toward the lens with a soft closed-mouth smile, looks ahead again and is still running in the final frame.\n"
 "REFERENCE VIDEO: a black line drawing of a DIFFERENT woman; take only her running movement, rhythm and the camera travel from it. Ignore her face, hair, body shape, leg length, knee socks, the glasses on her cap, strap letters, "
 "shorts and the bench. Do not loop or restart it.\n"
 "MOTION QUALITY: soft, fluid and organic like a real experienced runner filmed at high frame rate: weight sinks gently into each landing knee, then the ankle pushes off; hips and shoulders counter-rotate a little; the head "
 "floats up and down smoothly; loose hands; every stride slightly different. Left and right legs strictly alternate, exactly two legs and two arms, feet grip the ground without sliding.\n"
 "STYLE: photorealistic real camera footage, vertical 9:16, natural colours and skin, slight grain, nothing glossy or CGI. AUDIO: soft footsteps, light breeze, birds; no music, no speech.\n"
 "NEGATIVE: stiff robotic motion, mechanical repeated loop, treadmill look, running on the spot, foot sliding, floating, legs merging or swapping, extra or missing limbs or fingers, short legs, shortened legs, stocky "
 "proportions, body proportion change, identity or face change, rounder face, outfit change, knee socks, sunglasses, cap falling off, shorts riding up, see-through fabric, cut, zoom, close-up, other people, text, logo, watermark.")
REF = "mina-mat-chuan.png;mina-running-white-truoc.png;mina-running-white-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
r = [1,"d1","video/d1.mp4","ep02-khung-d1.png","",REF,"mau-d1-net.mp4",P]
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols); w.writerow(r + [""] * (len(cols) - len(r)))
print("ok", len(P))
