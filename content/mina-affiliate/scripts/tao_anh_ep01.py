# Mina Affiliate EP01 — ảnh mẫu đồ (váy maxi satin trắng ngà CÚP NGỰC, lưng trần, BỎ cape lụa của reel) + khung đầu d1.
# Reel goc/affiliate-goc-01.mp4 22,66 s, một cảnh liền, đường nhựa đời thường nắng chiều.
# Chủ dự án 2026-12-28: "vòng 1 và vòng 3 phải đủ wow" → dùng câu BUST ĐẦY ĐỦ của SKILL.md, KHÔNG dùng luật "tự nhiên" của Style.
import csv, os
D = os.path.dirname(os.path.abspath(__file__))

FACE = ("The young East Asian woman is EXACTLY the woman in the FIRST reference photo (close-up): same face, same dark brown almond eyes, "
        "same natural brows, same soft lips, slim V-shaped jawline, natural realistic skin with fine pores, light makeup with soft red lips; "
        "glossy BLACK hair pulled back into a smooth low chignon bun at the nape, centre parting, no loose strands; small stud earrings; "
        "NO hat, NO glasses, NO sunglasses, NO necklace, NO scarf. ")
BODY = ("Body EXACTLY like the woman in the SECOND reference photo (same proportions; IGNORE the dress of the SECOND reference): curvy hourglass figure, "
        "about 166 cm. Her bust is VERY large, full, heavy and round, clearly the most striking part of her silhouette, noticeably FULLER, rounder and heavier than in the SECOND reference photo (follow the SECOND reference for her waist, hips and legs only, NOT for her bust size), "
        "noticeably larger than average, the satin bodice visibly stretched and moulded tight over its round shape with a deep soft shadow of cleavage at the straight neckline "
        "(tasteful, fully covered), above a very tiny cinched waist; her hips are very wide and her glutes are very full, high, round and lifted, a dramatic, glamorous, seductive hourglass S-curve "
        "that the fitted satin dress hugs closely. Shapely toned legs, soft feminine shoulders and arms. ")
OUT = ("Outfit, copy exactly: a floor-length IVORY / warm off-white SATIN column gown, STRAPLESS with a straight neckline cut straight across the top of her bust "
       "(shoulders, collarbones and arms completely BARE), fitted like a second skin over her bust, tiny waist and wide hips, then falling straight to the floor with a soft flare at the hem; "
       "the back is cut low and open, bare down to the waist. Heavy, thick, matte, fully opaque satin with a soft sheen, never see-through, fully lined. "
       "ABSOLUTELY NO cape, NO shawl, NO capelet, NO silk panel or scarf over her shoulders or neck, NO sleeves, NO straps of any kind. "
       "Nude pointed-toe stiletto heels. Nothing in her hands, NO bag. Glamorous, seductive, tasteful, fully clothed, no cleavage spillage. ")
TAIL = "Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
HEAD = ("Photorealistic vertical 9:16 full-body fashion reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head to feet in frame "
        "with a little space above and below. Camera at eye level, ")

m = [[1, "mina-affiliate-ep01-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
      HEAD + "straight-on FRONT view. " + FACE + BODY + OUT
      + "She stands in a relaxed S-curve, hips tilted, one knee forward, one hand resting lightly on her hip, a soft closed-mouth smile. " + TAIL],
     [2, "mina-affiliate-ep01-sau.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png",
      HEAD + "three-quarter BACK view: she stands turned mostly away from the camera, her head turned to the side so her face in profile shows. " + FACE + BODY + OUT
      + "The low open back of the gown and her bare back are visible, the satin skirt falls over her very full round hips to the floor. Relaxed stance. " + TAIL]]

with open(os.path.join(D, "..", "models", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(m)

K = ("Photorealistic vertical 9:16 photo. Her face is EXACTLY the face in the FIRST reference photo (close-up); her body and outfit EXACTLY as in the SECOND and THIRD reference photos: "
     "black hair in a smooth low chignon bun, the same dramatic hourglass body with a very large full round bust, tiny waist and very wide hips, "
     "the same strapless ivory satin column gown with completely bare shoulders and a low open back, nude pointed stiletto heels. "
     "ABSOLUTELY NO cape, NO shawl, NO capelet, NO silk panel or scarf over her shoulders or neck, NO sleeves, NO straps, NO hat, NO glasses, NO bag. "
     "Use the FOURTH reference ONLY for the pose, place and camera angle, not for the face, body, hair or clothes, and ignore any text in it. "
     "Pose: she is walking straight toward the camera down the middle of the road, mid-stride, one leg forward with the satin skirt swinging around it, "
     "arms relaxed at her sides, chin level, eyes OPEN looking into the camera, a gentle soft closed-mouth smile, face identical to the FIRST reference, never rounder. "
     "Camera held at her eye level about SIX metres in front of her (NOT a low angle, NOT looking up), framing her whole body from the top of her head to her heels "
     "with road visible above and below her; her face is small but clearly visible and sharp. "
     "Setting: a wide everyday Vietnamese city road in late afternoon, dark grey asphalt with faded white dashed lane markings, a row of parked cars along the right edge, "
     "a few scooters far away in the background, low pastel houses and a wall with a gate on the far side of the road, a few dry leaves on the asphalt. No other people near her. "
     "Light: warm low late-afternoon sun from the side, long soft shadow on the asphalt, golden natural tone. "
     "Look: real smartphone footage, slight sensor grain, natural colours, nothing glossy or CGI. Vertical 9:16. Only one person, no text, no logos, no watermark. "
     "Hands anatomically correct with five fingers. Real photo, natural skin texture.")

with open(os.path.join(D, "..", "ep01-ivory-satin", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "d1-khung-dau.png", "9:16", "mina-mat-chuan.png;mina-affiliate-ep01-truoc.png;mina-affiliate-ep01-sau.png;the-mau-d1.png", K])
print("da ghi models/gen-anh.csv va ep01-ivory-satin/gen-anh.csv")
