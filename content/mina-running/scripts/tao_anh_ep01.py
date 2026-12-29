# Mina Running EP01 "Night Track Run" (reel fb-126 -> goc/running-goc-01.mp4, 14,8 s, selfie cam tay lien canh).
# 2 mau ao de chu du an chon: blue (nhu reel), mint. Khung d1 gen voi MAU; doi mau -> sua MAU, xoa khung, chay lai.
import csv, os, shutil
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models"); E = os.path.join(D, "..", "ep01-night-track")
MAU = "blue"
COL = {"blue": "soft dusty blue", "mint": "pale mint green"}
FACE = ("The young East Asian woman, an adult in her mid twenties, has EXACTLY the face of the FIRST reference photo (close-up): same face, slim V-shaped jawline, same dark brown almond eyes, "
        "same natural brows, same soft lips, small stud earrings, natural realistic skin with fine pores, light makeup; long glossy black hair in a high ponytail, "
        "a few soft face-framing strands. ")
BODY = ("Body exactly like the SECOND reference (IGNORE its black dress, use only her figure): curvy hourglass figure, large full rounded bust, very small waist, "
        "very wide rounded hips, full round lifted glutes, strong shapely toned legs, about 166 cm. ")
def outfit(c):
    return (f"a {COL[c]} short-sleeve fitted running T-shirt with a round neckline and one tiny notch at the collar, no cleavage, hugging her chest and waist and "
            "covering her whole midriff, thick matte fully opaque fabric (not see-through, not shiny); navy blue high-waisted running shorts with a loose split outer layer "
            "over fitted inner shorts, matte and opaque; white running shoes with short white socks; small white wireless earbuds in her ears; a black square sports watch "
            "with a white strap on her LEFT wrist. No glasses, no hat, no logos, no print. ")
STUDIO = ("Photorealistic vertical 9:16 full-body character reference photo, plain light-grey studio backdrop, soft even light, whole body from head to shoes in frame. Camera at waist height, ")
END = "Athletic, figure-flattering, tasteful, fully clothed. Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
F, S = "mina-mat-chuan.png;mina-dang-chuan-truoc.png", "mina-mat-chuan.png;mina-dang-chuan-sau.png"
def front(c): return STUDIO + "straight-on FRONT view. " + FACE + BODY + "Outfit: " + outfit(c) + "She stands relaxed, one hand on her hip, weight on one leg, soft closed-mouth smile. " + END
def back(c): return STUDIO + "three-quarter BACK view, she looks back over her shoulder at the camera, her visible ear shows a white wireless earbud with a short white stem clearly sitting in it. " + FACE + BODY + "Outfit: " + outfit(c) + "Gentle closed-mouth smile. " + END
rows = [[1, "mina-running-blue-truoc.png", "9:16", F, front("blue")], [2, "mina-running-blue-sau.png", "9:16", S, back("blue")],
        [3, "mina-running-mint-truoc.png", "9:16", F, front("mint")]]
def write(p, rs):
    with open(p, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(rs)
write(os.path.join(M, "gen-anh.csv"), rows)
for s in ("truoc", "sau"):
    p = os.path.join(M, "anh", f"mina-running-{MAU}-{s}.png")
    if os.path.exists(p): shutil.copy(p, os.path.join(E, "anh"))
K1 = ("Photorealistic vertical 9:16 selfie-video frame. The woman has EXACTLY the face of the FIRST reference photo (close-up) and the hair, body and outfit of the SECOND and THIRD "
      "reference photos: high black ponytail, curvy hourglass body, " + outfit(MAU) +
      "Use the FOURTH reference (a line drawing of a different woman) ONLY for pose and framing, not for face, body, clothes or other people. "
      "Pose: she is running toward the camera on an athletics track while filming herself: her RIGHT arm reaches out to the lower left edge of the frame holding the camera, "
      "so the phone itself is NOT visible; her left arm swings bent at her side; one knee drives forward in mid-stride, ponytail swinging. Seen from her head to her thighs, "
      "arm's-length wide-angle lens at her eye level, her face sharp, undistorted and fully visible, eyes open, looking into the lens, soft closed-mouth smile. "
      "Setting: an outdoor athletics stadium at night, brick-red running track with white lane lines receding behind her, bright green infield, tall floodlights glowing against a black sky, "
      "dim empty stands, two tiny blurred runners very far behind. No numbers, signs or readable text. "
      "Look: real smartphone footage, floodlight on her skin, slight grain, slightly tilted horizon, nothing glossy or CGI. Exactly two arms, hands with five fingers. No text, no logos, no watermark.")
write(os.path.join(E, "gen-anh.csv"), [[1, "ep01-khung-d1.png", "9:16", f"mina-mat-chuan.png;mina-running-{MAU}-truoc.png;mina-running-{MAU}-sau.png;running-the-d1.png", K1]])
print("ok")
