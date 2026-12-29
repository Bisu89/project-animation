# Mina Affiliate EP05 "Red Varsity" (reel affiliate-goc-05, fb-207). Tap dau ap luat MINA CHAN DAI (series/running.md).
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, "..")
FACE = ("The young East Asian woman, an adult in her mid twenties, has EXACTLY the face of the FIRST reference photo (close-up): same face, slim V-shaped jawline, same dark brown almond eyes, "
        "same natural brows, same soft lips, small stud earrings, light makeup, natural realistic skin with fine pores; long glossy BLACK hair worn loose down her back, softly wavy, parted in the middle. ")
BODY = ("Body shape like the SECOND reference (IGNORE its black dress, use only her figure): curvy hourglass figure, full bust, very small waist, wide rounded hips. "
        "Her legs are noticeably LONG and slender-toned, clearly longer than in the SECOND reference: high waistline, legs from hip to heel a little over half of her total height, long thighs and long lower "
        "legs, a tall model-like proportion of about 172 cm, head small in proportion; natural and realistic, never stretched or distorted. ")
OUT = ("a plain BRIGHT RED short-sleeved baseball shirt worn fully open as a light jacket, loose, hem at the upper thigh, small red buttons, thin black piping, NO letters, NO numbers, NO logo; "
       "under it a BLACK tailored halter playsuit (one-piece shorts outfit) in smooth thick matte fully opaque crepe: closed high halter neckline with no cleavage, fitted waist with a slim self-fabric belt, "
       "covered back, smart tailored shorts with flat hems at the upper thigh and full coverage; nude ankle-strap high heels with a slim platform; a slim brown leather watch on her left wrist. No lace, no sheer fabric. ")
STUDIO = ("Photorealistic vertical 9:16 full-body fashion reference photo, plain light-grey studio backdrop, soft even light, whole body from head to shoes in frame with a little space above and below. "
          "Camera at hip height, straight and level, far enough away that there is no perspective distortion, ")
END = "Elegant, tasteful fashion catalogue look. Hands anatomically correct with five fingers. Real photo, natural colours, nothing glossy or CGI, no text, no logos, no watermark."
m = [[1, "mina-affiliate-ep05-truoc-goc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
      STUDIO + "straight-on FRONT view. " + FACE + BODY + "Outfit: " + OUT + "She stands tall with both legs straight and slightly apart, arms relaxed, soft closed-mouth smile. " + END],
     [2, "mina-affiliate-ep05-sau-goc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png",
      STUDIO + "three-quarter BACK view, head turned so her face is seen in profile. " + FACE + BODY + "Outfit: " + OUT +
      "The red shirt has slipped to her elbows so the covered back of the playsuit is visible. She stands tall with both legs straight. " + END]]
h = [[1, "d1-khung-dau.png", "9:16", "mina-mat-chuan.png;mina-affiliate-ep05-truoc.png;mina-affiliate-ep05-sau.png",
      "Photorealistic vertical 9:16 photo. " + FACE + "Body and outfit EXACTLY as in the SECOND and THIRD reference photos, with the same LONG legs, never shortened, same small waist and wide hips. Outfit: " + OUT +
      "Pose: facing the camera, confident runway stance, both hands on her hips holding the open red shirt back, feet a little apart, eyes looking into the camera, soft closed-mouth smile, "
      "face identical to the FIRST reference, never rounder. "
      "Setting: an elegant open villa veranda in soft bright daylight: a pale yellow stone pillar on the right, a white classical balustrade behind her, lush green trees beyond it softly blurred, "
      "polished terracotta and cream floor tiles. No decorations, nobody else. "
      "Camera: a phone standing still at hip height about EIGHT metres away, straight-on and level, a WIDE shot with a lot of empty space: the woman is SMALL in the frame, her whole figure from the top of "
      "her head to her shoes takes only about 62 percent of the picture height, a large empty area of trees and ceiling above her head (about one quarter of the picture) and open floor below her shoes, "
      "wide free space left and right. Exactly two arms and two legs. Smartphone photo, slight grain. " + END]]
def ghi(p, rows):
    with open(p, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(rows)
ghi(os.path.join(R, "models", "gen-anh-ep05.csv"), m); ghi(os.path.join(R, "ep05-red-varsity", "gen-anh.csv"), h)
