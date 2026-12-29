# Mina Jump Rope EP01 (reel fb-171 -> goc/nhay-day-goc-01.mp4, 10,5 s lien canh). Do + anh mau = Running EP01 (ao dusty blue, short navy).
import csv, os, shutil
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models"); E = os.path.join(D, "..", "ep01-court-jump-rope")
def outfit():
    return ("a soft dusty blue short-sleeve running T-shirt, athletic fit, round neckline with one tiny notch at the collar, its hem over the waistband, thick matte fully opaque fabric; navy blue "
            "high-waisted running shorts with a loose split outer layer over fitted inner shorts, matte and opaque; white running shoes with short white socks; white wireless earbuds; a black square "
            "sports watch with a white strap on her LEFT wrist. No glasses, no hat, no logos, no print. ")
def write(p, rs):
    with open(p, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(rs)
REF = [f"mina-running-blue-{x}.png" for x in ("truoc", "sau")]
for f in REF:
    shutil.copy(os.path.join(D, "..", "..", "mina-running", "models", "anh", f), os.path.join(E, "anh"))
K1 = ("Photorealistic vertical 9:16 video frame. The woman has EXACTLY the face of the FIRST reference photo (close-up) and the hair (high black ponytail), figure and outfit of the SECOND and THIRD reference photos: "
      + outfit() + "Use the FOURTH reference (a line drawing of a different woman) ONLY for pose and setting layout, not for face, body, clothes or any text. "
      "The T-shirt hem and sleeves lift and ripple slightly with the jump, still covering her torso. Pose: jumping rope, body turned slightly to the right of the frame, feet together just touching the floor, knees softly bent, elbows close to her sides, one rope handle in each hand, "
      "the thin pale mint rope forming one single clean continuous arc from handle to handle above her head. Her whole body from head to shoes is in frame, filling about 80 percent of the frame height (clearly closer than the FOURTH reference), with just enough "
      "space above her head for the rope and a strip of floor below her shoes. Her face is clearly visible in a three-quarter view, soft closed-mouth smile. "
      "Camera: fixed phone on a tripod at her waist height, about two and a half metres away, level, no upward tilt. "
      "Setting: an outdoor covered sports court in the daytime: worn blue painted court floor with white, red and yellow lines, a high arched corrugated-metal roof on steel trusses, "
      "green trees and a low wall with a wire fence behind, a basketball hoop in the background. No people, signs or readable text. "
      "Look: real smartphone footage, soft daylight from the open side, slight grain, nothing glossy or CGI. Exactly two arms and two legs, hands with five fingers. No text, no logos, no watermark.")
write(os.path.join(E, "gen-anh.csv"), [[1, "ep01-khung-d1.png", "9:16", f"mina-mat-chuan.png;{REF[0]};{REF[1]};the-mau-d1.png", K1]])
print("ok")
