# Mina Action EP02 "Bag Work" (reel fb-195 -> goc/action-goc-03.mp4, 15,1 s, da bao solo phong be tong, mot canh lien may di chuyen).
# Do giu nguyen tap 1 (chu du an: "do nhu tap 1") -> dung lai models/anh/mina-action-pinkmt-truoc/sau.png, chi gen 2 khung dau.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep02-bag-work")
C = "pinkmt"
OUTFIT = ("a soft pink STRAPLESS bandeau crop top with no straps and no sleeves, bare shoulders and arms, fitted and firmly supportive, ending just below her ribs, "
          "thick matte fully opaque fabric that stays firmly in place and never slips; black Muay Thai shorts with white trim and a white waistband, mid-thigh "
          "length, matte and fully opaque; bare feet, no shoes, no socks, no gloves, no hand wraps, no glasses. ")
BASE = ("Photorealistic vertical 9:16 photo. The woman has EXACTLY the face of the FIRST reference photo (close-up) and the hair, body and outfit of the SECOND and "
        "THIRD reference photos: high black ponytail, curvy hourglass body (large full bust, very small waist, wide hips, strong shapely legs), " + OUTFIT)
GYM = ("Setting: a real Muay Thai gym by day. A large wall mirror on the left, a wall rack of worn red and black boxing gloves and kick pads behind her, grey rubber "
       "mat floor, tall windows with daylight and green trees outside, a black leather heavy bag hanging on a chain. Nobody else in the shot. No brand names, logos, "
       "numbers or readable text anywhere. ")
LOOK = ("Look: real smartphone footage from a phone on a tripod about three metres away at chest height, natural daylight, slight grain, nothing glossy or CGI. "
        "Vertical 9:16. Only one person, no text, no logos, no watermark. Hands anatomically correct with five fingers. Natural skin texture. "
        "The bandeau top stays firmly in place covering her chest and ribs, never slipping.")
FULL = "Her whole body and the whole heavy bag in frame, medium-wide shot, camera at chest height, never low, not close-up. "
REF3 = f"mina-mat-chuan.png;mina-action-{C}-truoc.png;mina-action-{C}-sau.png"
K1 = (BASE + "Pose and angle: mid high round kick. She is side-on to the camera (three-quarter front angle) with her face clearly visible, pivoting on the ball of "
      "her left foot, her right leg swung up and across so her shin strikes the upper third of the hanging black heavy bag at her own shoulder height, her right arm "
      "swung down past her hip and her left hand up guarding her chin, body leaning back a little. The bag bends away from the kick. Focused expression, mouth closed. "
      + FULL + GYM + LOOK)
K2 = (BASE + "Pose and angle: mid side kick. She is side-on to the camera with her face clearly visible, standing on her left leg with the foot turned out, her right "
      "leg extended straight out sideways at hip height, the heel driving into the middle of the hanging black heavy bag, both fists kept up near her face, body "
      "leaning slightly away from the bag. The bag swings away from the kick. Focused expression, mouth closed. " + FULL + GYM + LOOK +
      " The LAST reference photo shows the SAME gym and the SAME camera position: keep the same mirror, glove rack, grey mat floor, windows and the same hanging heavy bag.")
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "ep02-khung-d1.png", "9:16", REF3, K1])
    w.writerow([2, "ep02-khung-d2.png", "9:16", REF3 + ";ep02-khung-d1.png", K2])
print("ok khung ep02")
