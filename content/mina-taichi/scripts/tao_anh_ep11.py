# EP11 (reel fb-143 -> goc/taichi-goc-11.mp4, 13,2 s, thái cực nhanh ban đêm, đồ lanh xanh): ảnh mẫu đồ v10 (kiểu đồ reel, xanh nhạt hơn)
# + khung đầu d1 ở sân trúc đêm đèn lồng. Dáng lấy EP06 (v7) làm chuẩn — chủ dự án 2026-12-28.
import csv, os, shutil
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models"); E = os.path.join(D, "..", "ep11-lantern-bamboo")
FACE = ("The young East Asian woman has EXACTLY the face of the FIRST reference photo (close-up): same face, slim V-shaped jawline, same dark brown almond eyes, "
        "same natural brows, same soft lips, small stud earrings, natural realistic skin with fine pores, light makeup; long straight glossy black hair "
        "in a high ponytail with a grey scrunchie. ")
BODY = ("Body exactly like the SECOND reference (IGNORE its cream outfit and its face, use only her figure): curvy hourglass figure, a large, full, rounded, prominent bust, "
        "very small waist, very wide rounded hips, full round lifted glutes, shapely legs, about 166 cm. ")
OUT = ("Outfit: a very pale, soft powder-blue (light pastel sky blue, lighter than chambray) tai chi set in soft, thick, fully opaque washed linen (not see-through, matte): "
       "a long relaxed shirt-jacket with a soft turned-down shirt collar and a button front, long loose sleeves, tailored smoothly over her full bust so its shape shows clearly, "
       "pulled in tight at her tiny waist by two long thin fabric ties of the same linen whose ends hang down to the knees, the hem falling over her hips; "
       "very wide, long, high-waisted palazzo trousers of the same pale blue linen, smoothly fitted over her rounded hips and glutes, then falling in wide floaty legs "
       "to the ankles that swirl with every move; white soft cloth kung fu shoes. ")
STUDIO = ("Photorealistic vertical 9:16 full-body character reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head "
          "to shoes in frame with a little space above and below. Camera at waist height, ")
END = "Elegant, figure-flattering, tasteful, fully clothed. Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
with open(os.path.join(M, "gen-anh-ep11.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "mina-taichi-mau-v10-truoc.png", "9:16", "mina-mat-chuan.png;mina-taichi-mau-v7-truoc.png",
                STUDIO + "straight-on FRONT view. " + FACE + BODY + OUT + "She stands in a soft S-curve facing the camera, weight on one leg, hands relaxed, a soft closed-mouth half smile. " + END])
    w.writerow([2, "mina-taichi-mau-v10.png", "9:16", "mina-mat-chuan.png;mina-taichi-mau-v7.png",
                STUDIO + "three-quarter BACK view: she stands turned mostly away from the camera and looks back over her shoulder toward the camera. " + FACE + BODY + OUT + "Gentle closed-mouth smile over the shoulder. " + END])
a = ("Photorealistic vertical 9:16 photo, real live-action look. Fixed camera at waist height about 3 m away, straight-on, her whole body from head to shoes in frame, "
     "she fills about 70% of the frame height, centred. " + FACE.replace("has EXACTLY the face of the FIRST reference photo (close-up)", "has EXACTLY the face of the FIRST reference photo (close-up) and the body and outfit of the SECOND and THIRD reference photos")
     + "Curvy hourglass figure, large full rounded bust, tiny waist, very wide hips. " + OUT +
     "Use the FOURTH reference ONLY for the pose, not for the face, body, clothes, place, light or any text: a deep low side lunge, one leg bent deeply and the other leg "
     "stretched out long to the side exactly as in the fourth reference, both arms raised and opened wide at shoulder height with soft hands, body turned three-quarter, face toward the camera, calm focused face. "
     "Setting: at night in a quiet traditional Chinese courtyard paved with smooth dark grey stone, tall dense green bamboo groves on both sides and behind, "
     "rows of glowing round red paper lanterns hanging from a dark wooden pavilion eave behind her, warm lantern light mixed with soft cool moonlight, "
     "a soft front fill light so her face and outfit are clearly lit and the pale blue reads clearly. Only one person. Fully clothed, tasteful. Real photo, no text, no logos.")
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "d1-khung-dau.png", "9:16", "mina-mat-chuan.png;mina-taichi-mau-v10-truoc.png;mina-taichi-mau-v10.png;the-mau-0s.png", a])
print("ok")
