# Mina Action EP03 Bottle Kick - hai (reel goc/action-goc-04.mp4 = fb-198). 1 clip 10 s lien canh; chieu lai cu va phong to lam luc dung.
# Mau net: reel 2,0-8,3 + 10,6-13,6 (bo doan replay zoom 8,4-10,5). Cu da o ~4,8 s.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep03-bottle-kick")
C = "pinkmt"
P = """CHARACTER: The young East Asian woman from the start frame and reference photos: same face as the close-up face reference photo (slim V-shaped jawline, dark brown almond eyes, natural brows, soft lips, small stud earrings, light makeup), never becoming the woman of the reference video; black hair in a high ponytail. Curvy hourglass figure: large full bust, very small waist, wide hips, strong shapely legs. A soft pink strapless bandeau crop top, thick matte opaque fabric that stays firmly in place; black Muay Thai shorts with white trim; bare feet, bare hands, no gloves.
SCENE: Exactly the start frame: a rustic back garden with huge banana leaves, a rusty pipe trellis, tall grass, dirt and grass ground. Nobody else.
LIGHT: Natural daylight as in the start frame; it does not change.
CAMERA: Phone on a tripod, fixed for the whole clip, one continuous take, no cut, no zoom, no pan.
PROP: One heavy tall wooden cabinet standing on the ground, with exactly THREE clear plastic bottles full of water stacked in a tower on top. Everything is solid: her leg never passes through the cabinet. Until the kick the cabinet and bottles stand perfectly still.
STORY: A comedy fail. She looks like a deadly serious fighter about to kick the bottle tower, but she kicks too low and smashes her shin into the hard wooden edge of the cabinet instead.
SHOTS (one continuous take; follow the attached reference video for timing and movement):
  1) 0-4 s: starting as in the start frame, balanced on one leg with her knee up, she aims at the bottles, pumping the raised knee and foot in small slow chambering moves, fists adjusting, extremely serious and cocky, staring at the camera.
  2) 4-5 s: she swings her arms back to wind up and whips a fast, full-power kick at the tower, but it is too low: her shin SLAMS into the top side edge of the wooden cabinet with a hard thud and stops there. She never touches the bottles.
  3) 5-6 s: the impact knocks the heavy cabinet over, away from her toward the left and out of frame; the three bottles topple, tumble separately through the air and drop on the grass, and stay lying there. In the same instant her cocky face breaks into shock and pain, eyes squeezed shut, mouth open in a yelp, ponytail whipping.
  4) 6-7 s: she doubles over and grabs her hurt shin with both hands, face scrunched up in comic agony toward the camera.
  5) 7-10 s: holding the hurt shin with both hands, knee bent up, she hops on the other foot, head thrown back, half crying half laughing at herself, then hops around turning away from the camera, still hopping in the final frame.
PHYSICS: Real-time speed, sharp fast kick, believable weight and momentum; loose, spontaneous, natural body movement like a real home video, never stiff or posed; exactly two arms and two legs, five fingers on each hand; bottles fall with gravity and never multiply, vanish or jump back up; no blood, no visible injury.
EXPRESSION: Very expressive, natural and funny: dead-serious confidence first, then sudden genuine pain, then embarrassed laughing through it. Never a frozen or mannequin face.
RULES: The attached reference video is only a black-and-white line drawing of a DIFFERENT woman: copy ONLY her movement, timing and comic acting, never her face, clothes, gloves or any text.
STYLE: Photorealistic candid smartphone footage, vertical 9:16, natural colours, slight grain, nothing glossy or CGI.
AUDIO: Garden ambience, birds, a loud hollow wooden thud on impact, plastic bottles clattering, her sharp yelp and pained laughing; no music, no words.
NEGATIVE: no identity change, no change of outfit or hairstyle, no top slipping, no see-through fabric, no extra limbs, no malformed hands, no leg passing through wood, no extra bottles, no successful kick, no second person, no camera movement, no cut, no slow motion, no text, no logo, no watermark."""
REF = f"mina-mat-chuan.png;mina-action-{C}-truoc.png;mina-action-{C}-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
row = [1,"d1","video/d1.mp4","ep03-khung-d1.png","",REF,"mau-d1-net.mp4",P]
with open(os.path.join(E, "gen-video.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols); w.writerow(row + [""] * (len(cols) - len(row)))
print("ok")
