# Mina Action EP04 "Kick Harder in 3 Moves" (reel fb-199 -> goc/action-goc-05.mp4, 19,9 s): hook da bao + 3 bai bo tro.
# Do: croptop ong TRANG khong day (chu du an 2026-12-29) + short Muay Thai den. Chay: python tao_anh_ep04.py  -> 2 CSV (mau do, khung dau).
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models"); E = os.path.join(D, "..", "ep04-harder-kicks")
C = "whitemt"
OUTFIT = ("a plain WHITE STRAPLESS bandeau crop top with no straps and no sleeves, bare shoulders and arms, straight neckline well above any cleavage, fitted and firmly "
          "supportive like a sports bandeau, ending just below her ribs, thick matte double-layer fully OPAQUE white fabric (never see-through, never wet or shiny) that "
          "stays firmly in place; plain black Muay Thai shorts with white trim and a white waistband, mid-thigh length, matte and fully opaque, no lettering; bare feet, "
          "no socks, no ankle supports, no gloves, no hand wraps, no glasses. ")
def ghi(p, rows):
    with open(p, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(rows)
DO = ("Photorealistic vertical 9:16 full-body character reference photo on a clean plain light-grey studio backdrop, soft even light. Recreate the SECOND reference photo exactly: "
      "same adult woman, same face as the FIRST reference (close-up), same hair, body, pose and camera; change ONLY the colour of her pink top to plain white. Outfit: " + OUTFIT +
      "Athletic, tasteful, fully clothed. Whole body from head to bare feet in frame. Real photo, no text, no logos, no watermark.")
ghi(os.path.join(M, "gen-anh-whitemt.csv"), [[i, f"mina-action-{C}-{g}.png", "9:16", f"mina-mat-chuan.png;mina-action-pinkmt-{g}.png", DO] for i, g in ((1, "truoc"), (2, "sau"))])
BASE = ("Photorealistic vertical 9:16 photo. The adult woman has EXACTLY the face of the FIRST reference photo (close-up) and the hair, body and outfit of the SECOND and THIRD "
        "reference photos: high black ponytail, curvy hourglass body (large full bust, very small waist, wide hips, strong shapely legs), " + OUTFIT)
GYM = ("Setting: a moody modern MMA gym in the evening: plain warm-grey concrete walls, a black padded rail with black chain-link cage fence along the back wall, plain black padded "
       "corner posts, black ceiling with one round white ceiling lamp, smooth pale blue mat floor, one long slate-blue leather heavy bag hanging on a chain at the right side of the "
       "frame. Nobody else. No brand names, logos, numbers or readable text on anything. ")
LOOK = ("Whole body from head to feet in frame with free space around her, medium-wide shot, face clearly visible. Look: real smartphone footage from a fixed phone on a low tripod about "
        "three metres away at hip height, looking straight ahead (never from below), warm indoor light, slight grain, nothing glossy or CGI. Only one person, no text, no watermark. "
        "Exactly two arms and two legs, hands with five fingers. Natural skin texture. ")
SAME = "The LAST reference photo shows the SAME gym and camera: keep the same walls, fence, lamp, blue mat and the same single blue heavy bag on the right. "
R = f"mina-mat-chuan.png;mina-action-{C}-truoc.png;mina-action-{C}-sau.png"
K = [
 "Pose: the peak of a powerful roundhouse kick on the heavy bag. She stands on her left leg at the left-centre of the frame, side-on, body leaning back; her right leg is almost straight, "
 "raised to chest height, the shin and foot landing on the bag, which dents and swings slightly. Left fist guards her chin, right arm swings back. Her face is turned three-quarters to the "
 "camera, fierce and focused with natural effort, ponytail flying. ",
 "Pose: a very wide stance facing the camera in the centre of the frame, feet far apart flat on the mat, knees softly bent, just about to sink into a deep side squat; bare fists up in front "
 "of her chin, a lively confident look with a hint of a smile. ",
 "Pose: a Muay Thai fighting stance in the centre of the frame, body turned three-quarters to the left, knees softly bent, feet one step apart, bare fists up guarding her chin, about to step "
 "back into a lunge; eyes focused, natural determined look. ",
 "Pose: balancing on her left leg in the centre of the frame, body turned three-quarters toward the heavy bag on the right, right knee lifted to waist height with the shin hanging down "
 "relaxed, bare fists up guarding her chin; the bag is one kick-length away from her, not touching; steady, intense natural look. "]
ghi(os.path.join(E, "gen-anh.csv"), [[i + 1, f"ep04-khung-d{i+1}.png", "9:16", R + ("" if i == 0 else ";ep04-khung-d1.png"), BASE + k + ("" if i == 0 else SAME) + GYM + LOOK] for i, k in enumerate(K)])
print("ok")
