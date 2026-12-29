# EP05 kieu A (chu du an chon): anh mat sau + khung dau. Cau dang/do lay tu tao_anh_ep05_do.py.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, "..")
src = open(os.path.join(D, "tao_anh_ep05_do.py"), encoding="utf-8").read()
ns = {"__file__": os.path.join(D, "tao_anh_ep05_do.py")}; exec(src[:src.index("P = ")], ns)
FACE, STUDIO, END, OUT = ns["FACE"], ns["STUDIO"], ns["END"], ns["RED"] + ns["A"] + ns["SHOE"]
SAME = ("Body, proportions and outfit EXACTLY as in the SECOND reference photo: same full round bust shaped by the seamed cups, same very small waist, same wide hips, same LONG legs, never shortened, never slimmer. ")
back = (STUDIO + "three-quarter BACK view, her head turned so her face is seen in profile. " + FACE + SAME + "Outfit: " + OUT +
        "The red shirt has slipped down to her elbows, showing the back of the romper: thin halter straps tied at the nape, the black lined lace covers her back from the shoulder blades down, "
        "shorts with full coverage and a scalloped edge. She stands tall with both legs straight. " + END)
frame = ("Photorealistic vertical 9:16 photo. " + FACE + SAME + "The THIRD reference shows the back of the same outfit. Outfit: " + OUT +
         "Pose: facing the camera, confident runway stance, both hands on her hips holding the open red shirt back, feet a little apart, eyes looking into the camera, soft closed-mouth smile, "
         "face identical to the FIRST reference, never rounder. "
         "Setting: EXACTLY the veranda of the FOURTH reference photo (use it ONLY for the place, light and camera distance, ignore its outfit and body): pale yellow stone pillar on the right, white balustrade, "
         "green trees softly blurred, terracotta floor tiles, soft bright daylight. Nobody else. "
         "Camera: standing still at hip height, straight-on and level, wide shot: her whole figure takes about 65 percent of the picture height, trees and ceiling above her head, open floor below her shoes, "
         "free space left and right. Exactly two arms and two legs. Smartphone photo, slight grain. " + END)
def ghi(p, r):
    with open(p, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerow(r)
ghi(os.path.join(R, "models", "gen-anh-ep05a.csv"), [1, "mina-affiliate-ep05a-sau.png", "9:16", "mina-mat-chuan.png;mina-affiliate-ep05a-truoc.png", back])
ghi(os.path.join(R, "ep05-red-varsity", "gen-anh.csv"), [1, "d1-khung-a.png", "9:16", "mina-mat-chuan.png;mina-affiliate-ep05a-truoc.png;mina-affiliate-ep05a-sau.png;d1-khung-goc.png", frame])
