# EP09 (reel fb-101 -> goc/taichi-goc-09.mp4, 37,2 s, Trần thức nhanh, đồ đen): ảnh mẫu đồ v8 đen + khung đầu d1 ở cổng thành sa mạc.
# Mặt/dáng theo bộ chung content/mina-chung (mina-mat-chuan + mina-dang-chuan-*). Mina KHÔNG cơ bắp.
import csv, os, shutil
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models"); E = os.path.join(D, "..", "ep09-desert-gate")
FACE = ("The young East Asian woman has EXACTLY the face of the FIRST reference photo (close-up): same face, slim V-shaped jawline, same dark brown almond eyes, "
        "same natural brows, same soft lips, small stud earrings, natural realistic skin with fine pores, light makeup; long straight glossy black hair "
        "in a high ponytail with a grey scrunchie. ")
BODY = ("Body exactly like the SECOND reference (IGNORE its black dress, use only her figure): curvy hourglass figure, a very large, full, round bust, very small waist, "
        "very wide rounded hips, full round lifted glutes, shapely legs, about 166 cm. Soft feminine arms and shoulders with smooth skin, lightly toned, "
        "NOT muscular, no visible muscle definition. ")
OUT = ("Outfit: a matte black tai chi set in thick, soft, fully opaque fabric (not see-through, not shiny): a long-sleeved top with a small mandarin collar and black knotted "
       "frog buttons, tailored closely and smoothly over her very large full bust so its shape shows clearly and nipped in tight at her tiny waist, hem ending just over her hips, "
       "sleeves loose and flowing at the wrists; black high-waisted wide-leg flowing trousers, smoothly fitted over her rounded hips and glutes, then very wide and floaty, "
       "falling to the ankles; black soft cloth kung fu shoes. ")
STUDIO = ("Photorealistic vertical 9:16 full-body character reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head "
          "to shoes in frame with a little space above and below. Camera at waist height, ")
END = "Elegant, figure-flattering, tasteful, fully clothed. Hands anatomically correct with five fingers. Real photo, no text, no logos, no watermark."
with open(os.path.join(M, "gen-anh-ep09.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "mina-taichi-mau-v8-truoc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
                STUDIO + "straight-on FRONT view. " + FACE + BODY + OUT + "She stands in a soft S-curve facing the camera, weight on one leg, hands relaxed, a soft closed-mouth half smile. " + END])
    w.writerow([2, "mina-taichi-mau-v8.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-sau.png",
                STUDIO + "three-quarter BACK view: she stands turned mostly away from the camera and looks back over her shoulder toward the camera. " + FACE + BODY + OUT + "Gentle closed-mouth smile over the shoulder. " + END])
a = ("Photorealistic vertical 9:16 photo, real live-action look. Fixed camera at chest height about 3 m away, straight-on, her whole body from head to shoes in frame, "
     "she fills about 70% of the frame height, centred. " + FACE.replace("has EXACTLY the face of the FIRST reference photo (close-up)", "has EXACTLY the face of the FIRST reference photo (close-up) and the body and outfit of the SECOND and THIRD reference photos")
     + "Curvy hourglass figure, very large full round bust, tiny waist, very wide hips, soft feminine NOT muscular arms. " + OUT +
     "Use the FOURTH reference ONLY for the pose, not for the face, body, clothes, place, light or any text: standing upright and relaxed facing the camera, feet about shoulder-width apart, "
     "arms hanging loosely at her sides, calm focused face with a faint closed-mouth smile. "
     "Setting: a wide flat sandy-stone square in front of a huge ancient Chinese city gate of weathered ochre rammed earth and stone with a dark arched gateway and a tiered tower with "
     "curved grey-tiled roofs, golden desert sand dunes stretching away on both sides under a clear pale sky, warm low late-afternoon sunlight from the side with long soft shadows, "
     "a soft front fill light so her face is clearly lit. Only one person. Fully clothed, tasteful. Real photo, no text, no logos.")
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "d1-khung-dau.png", "9:16", "mina-mat-chuan.png;mina-taichi-mau-v8-truoc.png;mina-taichi-mau-v8.png;the-mau-0s.png", a])
print("ok")
