# Mina Jump Rope EP02 Coral Court (reel fb-212 -> goc/nhay-day-goc-02.mp4, 10,6 s lien canh). Do nhu reel: croptop the thao khong tay cam san ho + short den.
import csv, os, shutil
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models"); E = os.path.join(D, "..", "ep02-coral-court")
FACE = ("The East Asian woman, an adult in her mid twenties, has EXACTLY the face of the FIRST reference photo (close-up): same slim V-shaped jawline, defined cheekbones, dark brown almond eyes, "
        "natural brows, same soft lips, small stud earrings, natural realistic skin with fine pores, light makeup; long glossy black hair in a high ponytail. ")
BODY = ("Her figure matches the SECOND reference (IGNORE its black dress): athletic, healthy hourglass figure with a defined waist and strong toned legs, natural proportions, about 166 cm. ")
OUTFIT = ("a bright coral-orange sleeveless cropped sports top with a modest scoop neckline and firm medium-width shoulder straps, supportive full-coverage athletic cut ending below the ribs; black "
          "high-waisted fitted training shorts to the upper thigh; all fabric thick, matte, fully opaque sportswear; white training shoes with coral-red soles, short white socks; white wireless earbuds; "
          "a white sports watch on her LEFT wrist. No glasses, no hat, no logos, no print. ")
STUDIO = ("Photorealistic vertical 9:16 full-body character reference photo, plain light-grey studio backdrop, soft even light, whole body from head to shoes in frame. Camera at chest height, ")
END = "Sporty, fresh, energetic fitness-catalogue look. Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
REF = ["mina-nhay-day-coral-truoc.png", "mina-nhay-day-coral-sau.png"]
rows = [[1, REF[0], "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png", STUDIO + "straight-on FRONT view. " + FACE + BODY + "Outfit: " + OUTFIT +
         "She stands tall and relaxed, holding a folded pale mint jump rope in one hand, soft closed-mouth smile. " + END],
        [2, REF[1], "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png", STUDIO + "three-quarter BACK view, her face in profile. " + FACE + BODY + "Outfit: " + OUTFIT +
         "She stands upright, holding a folded pale mint jump rope in one hand. " + END]]
def write(p, rs):
    with open(p, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(rs)
write(os.path.join(M, "gen-anh-ep02.csv"), rows)
for r in REF:
    p = os.path.join(M, "anh", r)
    if os.path.exists(p): shutil.copy(p, os.path.join(E, "anh"))
K1 = ("Photorealistic vertical 9:16 video frame. The woman has EXACTLY the face of the FIRST reference photo (close-up) and the hair (high black ponytail), figure and outfit of the SECOND and THIRD "
      "reference photos: " + OUTFIT + "Use the FOURTH reference (a line drawing of a different woman) ONLY for pose and setting layout, not for face, body, clothes or any text. "
      "Pose: jumping rope, body turned slightly to the right of the frame, feet together just touching the floor, knees softly bent, elbows close to her sides, one rope handle in each hand, the thin pale "
      "mint rope forming one single clean continuous arc from handle to handle above her head. She stands in the LEFT-centre of the frame, with free space on the right side. Her whole body from head to "
      "shoes is in frame, about 65 percent of the frame height, space above her head for the rope and a strip of floor below her shoes. Her face is clearly visible in a three-quarter view, chin level, "
      "soft closed-mouth smile. Camera: fixed phone on a tripod at her chest height, level, no upward tilt. "
      "Setting: a covered community sports court in the late afternoon: smooth blue painted floor with soft reflections, high dark-green corrugated-metal roof on steel trusses with two small floodlights, "
      "low concrete steps along the side, a black wire fence, green trees and warm golden sunlight behind. No people, signs, scoreboards, banners or readable text. "
      "Look: real smartphone footage, warm backlight, slight grain, nothing glossy or CGI. Exactly two arms and two legs, hands with five fingers. No text, no logos, no watermark.")
write(os.path.join(E, "gen-anh.csv"), [[1, "ep02-khung-d1.png", "9:16", ";".join(["mina-mat-chuan.png"] + REF + ["the-mau-d1.png"]), K1]])
print("ok")
