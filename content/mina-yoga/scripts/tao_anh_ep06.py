# EP06 Up Dog <-> Down Dog (reel fb-71 -> goc/yoga-goc-06.mp4, 14,7 s, 1 canh lien, hien nha nhiet doi).
# Do A = ao ba lo dang dai mau nga (kin bung: bai hoc EP04) + short cap cao ke caro xam + tat chong truot den.
# Anh goc theo bo chuan chung (skill mina §2): mina-mat-chuan.png dung dau; mina-dang-chuan-truoc/sau.png (mac vay den -> IGNORE the dress).
# Ghi models/gen-anh.csv (anh mau do) va ep06-up-down-dog/gen-anh.csv (khung dau d1).
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models"); E = os.path.join(D, "..", "ep06-up-down-dog")
os.makedirs(os.path.join(E, "anh"), exist_ok=True)

HAIR = "long straight black hair in a sleek low ponytail"
FACE = ("The young East Asian woman is EXACTLY the woman in the FIRST reference photo: same face, same dark brown almond eyes, same natural brows, "
        "same soft lips, slim V-shaped jawline, small stud earrings, natural realistic skin with fine pores, light makeup; " + HAIR + ". ")
BODY = ("Body exactly like the SECOND reference: curvy hourglass figure, large full rounded bust, very small toned waist, very wide rounded hips, "
        "full round lifted glutes, shapely toned legs, about 166 cm; soft feminine toned arms and shoulders, smooth skin, NOT muscular, no visible muscle definition. "
        "Her bust is VERY large, full and round, exactly as full as in the SECOND reference photo, with tasteful covered cleavage, above a very tiny waist; "
        "her hips are very wide and her glutes very full, high and round, a dramatic, glamorous hourglass S-curve that the fitted outfit hugs closely. "
        "IGNORE the black dress of the SECOND reference, use it only for her body. ")
DO = ("Outfit: a fitted soft IVORY ribbed sleeveless long-line tank top with a modest scoop neck and wide straps, giving full secure coverage of her full bust, "
      "long enough to fully cover her stomach and reach the waistband of her shorts (NO bare midriff); high-waisted fitted soft GREY-AND-WHITE GINGHAM-check shorts ending at upper thigh, "
      "hugging her hips and glutes; black ankle grip socks. Thick, soft, matte, fully opaque fabric (not see-through, not shiny). ")
STUDIO = ("Photorealistic vertical 9:16 full-body character reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head "
          "to her socks in frame with a little space above and below. Camera at waist height, ")
NOJ = "No watch, no bracelet, no rings, no jewellery except the small stud earrings. "
END = NOJ + "Sporty, glamorous, seductive yet tasteful, fully clothed. Hands and feet anatomically correct. Real photo, no text, no logos, no watermark."
with open(os.path.join(M, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "mina-yoga-gingham-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
                STUDIO + "straight-on FRONT view. " + FACE + BODY + DO + "She stands in a confident S-curve facing the camera, hips cocked, one hand lightly on her hip, confident alluring half-smile. " + END])
    w.writerow([2, "mina-yoga-gingham-sau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png",
                STUDIO + "three-quarter BACK view: she stands turned mostly away from the camera and looks back over her shoulder toward the camera. "
                + FACE + BODY + DO + "Confident S-curve stance, hips cocked, alluring half-smile over the shoulder. " + END])

ROOM = ("Setting: a real bright open-air tropical veranda yoga room: long flowing sheer white curtains at the left, behind her a low smooth white wall and above it big banana "
        "trees and lush green tropical plants under a soft cloudy blue sky, warm glossy wooden floorboards reflecting the daylight; she is on a pale pink yoga mat. "
        "Soft bright natural overcast daylight. No brand names or logos, no text, nobody else. ")
K1 = ("Photorealistic vertical 9:16 photo. The woman is EXACTLY the woman in the FIRST, SECOND and THIRD reference photos: same face (FIRST reference), " + HAIR + ", "
      "same dramatic hourglass body and the same outfit as the SECOND and THIRD reference photos: " + DO.replace("Outfit: ", "") +
      "Use the FOURTH reference ONLY for the body pose, her position in the frame and the camera angle, not for the face, body, clothes, room or any text. "
      "Pose seen from her SIDE: the start of a yoga COBRA: she lies on her front on the mat, legs long and together behind her, tops of her feet on the mat, "
      "palms flat beside her chest, elbows bent and hugging her sides, and she is just lifting her head and chest off the mat, looking forward with her face clearly visible, "
      "calm closed-mouth expression. Torso smooth, stomach covered by the tank top. Soft feminine toned arms, NOT muscular. A wholesome fitness photo. " + ROOM +
      "Camera: a phone standing on the floor about 3 metres away at knee height, level, fixed, seeing her from the side. Composition: her whole body from head to socks in frame, "
      "her head at the LEFT side of the frame (about 12% from the left edge), her feet near the right edge, her body lying across the frame at about 68% of the frame height, "
      "with clear space above her for her hips to rise high into downward dog; the curtains, wall, trees and sky fill the upper part. "
      "Look: real smartphone footage in soft daylight, slight sensor grain, nothing glossy or CGI. "
      + NOJ + "Only one person, exactly two arms and two legs, no text, no logos, no watermark. Hands and feet anatomically correct. Real photo, natural skin texture.")
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "ep06-khung-d1.png", "9:16", "mina-mat-chuan.png;mina-yoga-gingham-truoc.png;mina-yoga-gingham-sau.png;the-mau-0s.png", K1])
print("ok")
