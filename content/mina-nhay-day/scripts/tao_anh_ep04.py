# Mina Jump Rope EP04 Night Gym Flow (reel fb-179 -> goc/nhay-day-goc-04.mp4, lay doan 14,3-24,3 s). Do: croptop kem dai tay co thuyen co day quang co + legging cobalt. Day hong dam.
import csv, os, shutil
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models"); E = os.path.join(D, "..", "ep04-night-gym-flow")
FACE = ("The East Asian woman, an adult in her mid twenties, has EXACTLY the face of the FIRST reference photo (close-up): same slim V-shaped jawline, defined cheekbones, dark brown almond eyes, "
        "natural brows, same soft lips, small stud earrings, natural realistic skin with fine pores, light makeup; long glossy black hair in a high ponytail. ")
BODY = ("Her figure matches the SECOND reference (IGNORE its black dress): athletic, healthy hourglass figure with a defined waist and strong toned legs, natural proportions, about 166 cm. ")
OUTFIT = ("a cream-white long-sleeved fitted cropped training top with a wide boat neckline sitting just off the shoulders, held securely by a slim hot-pink halter strap around the neck, hem just above the "
          "waist; high-waisted full-length cobalt blue sports leggings, smooth matte opaque compression fabric with a wide flat waistband; white crew socks pulled up over the legging hems, chunky white training "
          "shoes; a white sports watch on her LEFT wrist. No glasses, no hat, no logos, no print. ")
STUDIO = ("Photorealistic vertical 9:16 full-body character reference photo, plain light-grey studio backdrop, soft even light, whole body from head to shoes in frame. Camera at chest height, ")
END = "Sporty, fresh, energetic fitness-catalogue look. Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
REF = ["mina-nhay-day-cobalt-kem-truoc.png", "mina-nhay-day-cobalt-kem-sau.png"]
rows = [[1, REF[0], "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png", STUDIO + "straight-on FRONT view. " + FACE + BODY + "Outfit: " + OUTFIT +
         "She stands tall and relaxed, holding a folded hot-pink jump rope in one hand, soft closed-mouth smile. " + END],
        [2, REF[1], "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png", STUDIO + "three-quarter BACK view, her face in profile. " + FACE + BODY + "Outfit: " + OUTFIT +
         "She stands upright, holding a folded hot-pink jump rope in one hand. " + END]]
def write(p, rs):
    with open(p, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(rs)
write(os.path.join(M, "gen-anh-ep04.csv"), rows)
for r in REF:
    p = os.path.join(M, "anh", r)
    if os.path.exists(p): shutil.copy(p, os.path.join(E, "anh"))
K1 = ("Photorealistic vertical 9:16 video frame. The woman has EXACTLY the face of the FIRST reference photo (close-up) and the hair (high black ponytail), figure and outfit of the SECOND and THIRD "
      "reference photos: " + OUTFIT + "Use the FOURTH reference (a line drawing of a different woman) ONLY for pose, framing and setting layout, not for face, body, clothes or any text. "
      "Pose: jumping rope, body in a three-quarter front view turned slightly to the left of the frame, both feet close together just above the floor, knees softly bent, elbows close to her sides, one rope "
      "handle in each hand at waist height, the hot-pink rope forming one single clean continuous arc from handle to handle above her head. She stands in the centre of the frame. Her whole body from head to "
      "shoes is in frame, about 66 percent of the frame height, with clear space above the whole rope arc and a strip of floor below her shoes. Her face is clearly visible in a three-quarter view, chin level, "
      "eyes open, soft closed-mouth smile. Camera: fixed phone on a tripod at her waist height, level. "
      "Setting: a large modern gym at night with a dark ceiling, long rows of slim warm-white linear lights running into the distance, weight benches and racks softly out of focus behind her, dark rubber floor "
      "with a faint reflection. She is evenly and brightly lit from the front so her face, outfit and the pink rope stand out clearly from the dark background. No other people, signs or readable text. "
      "Look: real smartphone footage, slight grain, nothing glossy or CGI. Exactly two arms and two legs, hands with five fingers. No text, no logos, no watermark.")
write(os.path.join(E, "gen-anh.csv"), [[1, "ep04-khung-d1.png", "9:16", ";".join(["mina-mat-chuan.png"] + REF + ["the-mau-d1.png"]), K1]])
print("ok")
