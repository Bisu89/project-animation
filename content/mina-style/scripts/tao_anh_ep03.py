# EP03: ảnh mẫu đồ (blazer lửng nâu ô liu + váy bút chì kaki) + khung đầu d1. Body như EP01. Nhạc lấy của tập cũ (reel có lời nói).
import csv, os
D = os.path.dirname(os.path.abspath(__file__))
FACE = ("The young East Asian woman is EXACTLY the woman in the FIRST reference photo: same face, same dark brown almond eyes, same natural brows, same soft lips, "
        "small stud earrings, natural realistic skin with fine pores, light polished makeup; long straight black hair in a sleek high ponytail tied with a black hair tie, no cap. ")
BODY = ("Body EXACTLY like the woman in the SECOND reference photo (same proportions; ignore her clothes and cap): curvy hourglass figure, large full rounded bust, very small waist, "
        "very wide rounded hips, full round lifted glutes, long shapely legs, about 166 cm. ")
OUT = ("Outfit (sexy office-chic look): a cropped tailored blazer in olive-brown, notch lapels, slightly puffed shoulders, sleeves pushed to just below the elbows, sharply cinched at "
       "her tiny waist and worn open so it frames her figure; under it a body-hugging khaki-taupe stretch-knit midi pencil dress with a low wide square neckline showing her collarbones and the top of her "
       "full cleavage (tasteful, fully covered), clinging tightly to her large full bust, very tiny waist and wide rounded hips like a second skin, reaching mid-calf, "
       "with a small back slit; thick, matte, fully opaque fabrics; nude pointed-toe pumps. Elegant, professional, figure-flattering, tasteful, fully clothed. ")
TAIL = "Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
HEAD = ("Photorealistic vertical 9:16 full-body fashion reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head to feet in frame "
        "with a little space above and below. Camera at waist height, ")
m = [[1, "mina-style-ep03-truoc-v2.png", "9:16", "mina-mat-ref.png;mina-style-ep01-truoc.png",
      HEAD + "straight-on FRONT view. " + FACE + BODY + OUT + "She stands upright facing the camera, weight on one leg, hips cocked to one side in a confident S-curve, one hand on her hip, the other gesturing open at waist height as if presenting, chin slightly down, a seductive confident half-smile and direct gaze into the camera. " + TAIL],
     [2, "mina-style-ep03-sau.png", "9:16", "mina-mat-ref.png;mina-style-ep01-sau.png",
      HEAD + "three-quarter BACK view: she stands turned mostly away from the camera and looks back over her shoulder toward the camera. " + FACE + BODY + OUT
      + "Her sleek high ponytail hangs down her back. Confident smile over the shoulder. " + TAIL]]
with open(os.path.join(D, "..", "models", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(m[:1])
K = ("Photorealistic vertical 9:16 photo. The woman is EXACTLY the woman in the FIRST and SECOND reference photos: same face, same curvy hourglass body, sleek high black ponytail, "
 "the same cinched cropped olive-brown blazer worn open over the body-hugging low square-neck khaki-taupe midi pencil dress (thick, fully opaque fabrics), nude pumps. "
 "Use the THIRD reference ONLY for the pose and camera angle, not for the face, body, hair, clothes or the exact room. "
 "Pose: she stands in a confident three-quarter view, her body turned to her right with hips cocked and one knee slightly bent in an S-curve that shows her hourglass silhouette, the blazer open framing her full bust and tiny waist, "
 "looking back over her left shoulder straight into the camera with a seductive, confident half-smile, one hand lightly on her hip, about to turn and greet the viewer. "
 "Camera at chest height, about two metres away, her body from head to mid-calf in frame. "
 "Setting: the bright, modern, empty lobby of a new apartment sales gallery: glossy pale grey marble floor, a ceiling of warm wooden slats with recessed spotlights, tall glass doors and "
 "glass walls with dark frames behind her, a large backlit wall map of a city district on the right side, part of a glass-cased architectural scale model of white high-rise towers far behind. "
 "Light: bright even daylight from the glass walls plus warm ceiling spots. Look: real smartphone footage, slight sensor grain, natural colours, nothing glossy or CGI. "
 "Vertical 9:16. Only one person, no text, no logos, no watermark. Hands anatomically correct with five fingers. Real photo, natural skin texture.")
with open(os.path.join(D, "..", "ep03-office-chic", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "d1-khung-dau-v2.png", "9:16", "mina-style-ep03-truoc-v2.png;mina-style-ep03-sau.png;the-mau-d1.png", K])
