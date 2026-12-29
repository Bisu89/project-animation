# Mina Affiliate EP04 — váy đen xếp tầng, nhảy vui tại chỗ (reel affiliate-goc-04, 15,1 s một cảnh liền).
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, "..")
FACE = ("The young East Asian adult woman is EXACTLY the woman in the FIRST reference photo (close-up): same face, dark brown almond eyes, natural brows, soft lips, "
        "slim V-shaped jawline, small stud earrings, light makeup, natural realistic skin with fine pores. Glossy BLACK hair in a loose high bun with soft face-framing strands "
        "and a black organza bow at the back of the bun; a fine silver necklace. ")
BODY = ("Body EXACTLY like the woman in the SECOND reference photo (same proportions; IGNORE the dress of the SECOND reference): curvy hourglass figure, "
        "about 166 cm. Her bust is VERY large, full, heavy and round, clearly the most striking part of her silhouette, noticeably FULLER, rounder and heavier "
        "than in the SECOND reference photo (follow the SECOND reference for her waist, hips and legs only, NOT for her bust size), above a very tiny cinched waist; "
        "her hips are very wide and her glutes are very full, high, round and lifted, a dramatic, glamorous, seductive hourglass S-curve. "
        "Shapely toned legs, soft feminine shoulders and arms. ")
OUT = ("Outfit: a BLACK party mini dress: closely fitted opaque bodice that follows her full bust and tiny waist with subtle tiny sparkles, a modest V-neck filled in with an opaque black panel, long softly puffed chiffon sleeves "
       "with ruffled cuffs, a ruched waist with three black fabric roses and hanging ribbon tails on her left hip, and a full skirt of THREE ruffled tiers to mid-thigh over opaque "
       "black under-shorts. Bodice and skirt thick, lined and fully opaque. Black ankle-strap heels. ")
TAIL = "Hands anatomically correct with five fingers. Real photo, natural colours, nothing glossy or CGI, no text, no logos, no watermark."
HEAD = "Photorealistic vertical 9:16 full-body fashion reference photo, plain light-grey studio backdrop, soft even light, camera at eye level, whole body in frame, "
m = [[1, "mina-affiliate-ep04-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
      HEAD + "straight-on FRONT view. " + FACE + BODY + "IGNORE the dress of the SECOND reference. " + OUT + "Relaxed stance, soft closed-mouth smile. " + TAIL],
     [2, "mina-affiliate-ep04-sau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png",
      HEAD + "three-quarter BACK view, head turned so her face is seen in profile. " + FACE + BODY + "IGNORE the dress of the SECOND reference. " + OUT + "Relaxed stance. " + TAIL]]
h = [[1, "d1-khung-dau.png", "9:16", "mina-mat-chuan.png;mina-affiliate-ep04-truoc.png;mina-affiliate-ep04-sau.png",
      "Photorealistic vertical 9:16 photo. " + FACE + "Body and outfit EXACTLY as in the SECOND and THIRD reference photos, with the same very full bust, very tiny waist and very wide round hips, never slimmer. " + OUT +
      "The dress is copied from the SECOND reference: smooth plain bodice, same neckline, no lace, no mesh. Pose: facing the camera, weight on one leg, one hand swinging out low beside "
      "her skirt, the other arm relaxed, eyes open looking into the camera, soft closed-mouth smile, face identical to the FIRST reference, never rounder. "
      "Setting: a bright apartment entrance: plain cream wall, a pale oak door with a simple black handle on the left, light wooden floor, warm soft ceiling light; nothing else. "
      "Camera: a phone standing still at chest height about three and a half metres away, straight-on. She stands EXACTLY IN THE CENTRE of the frame and is framed "
      "a little wide: framed from mid-calf up, her head about one fifth of the way down from the top, her shoulders only about one third of the frame width, so there is equal wide empty "
      "wall on her left and right, enough for both arms stretched out sideways. Only one person. Smartphone photo, slight grain. " + TAIL]]
def ghi(p, rows):
    with open(p, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(rows)
ghi(os.path.join(R, "models", "gen-anh-ep04.csv"), m); ghi(os.path.join(R, "ep04-black-ruffle", "gen-anh.csv"), h)
