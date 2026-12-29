# Gen lại ảnh vòng 1 đầy hơn (chủ dự án 2026-12-23 "vòng 1 chưa oki"): ảnh mẫu chính diện EP02/EP03 + khung đầu EP02/EP03.
# Ảnh dáng: mina-dang-v1-ref.png (= Tai Chi v5b-truoc, chủ dự án từng duyệt "wow").
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models")
BUST = ("Her bust is VERY large, full, heavy and round, clearly the most striking part of her silhouette, exactly as full as in the SECOND reference photo, with visible deep cleavage "
        "(tasteful, fully covered), above a very tiny cinched waist and very wide rounded hips: a dramatic, glamorous hourglass. ")
r = list(csv.reader(open(os.path.join(D, "..", "ep02-satin-mountain", "gen-anh.csv"), encoding="utf-8-sig")))
r3 = list(csv.reader(open(os.path.join(D, "..", "ep03-office-chic", "gen-anh.csv"), encoding="utf-8-sig")))
exec(open(os.path.join(D, "tao_anh_ep02.py"), encoding="utf-8").read().split("m = [[")[0])  # FACE, BODY, OUT, TAIL, HEAD của EP02
F2, B2, O2 = FACE, BODY, OUT
O2 = O2.replace("a soft draped cowl neckline, bias-cut so it skims her full bust", "a low draped cowl neckline that dips between her very full breasts, bias-cut so it clings tightly to her bust")
front2 = (HEAD + "straight-on FRONT view. " + F2 + B2.replace("Body EXACTLY like the woman in the SECOND reference photo (same proportions; ignore her clothes and cap)", "Body EXACTLY like the woman in the SECOND reference photo (same proportions; ignore her clothes and hair)")
          + BUST + O2 + "She stands in a confident S-curve, hips cocked, holding a pastel-pink insulated tumbler in her right hand, the left hand lightly on her hip, seductive confident half-smile, direct gaze. " + TAIL)
s3 = open(os.path.join(D, "tao_anh_ep03.py"), encoding="utf-8").read()
exec(s3.split("m = [[")[0])
front3 = (HEAD + "straight-on FRONT view. " + FACE + BODY.replace("(same proportions; ignore her clothes and cap)", "(same proportions; ignore her clothes and hair)") + BUST + OUT
          + "She stands with hips cocked to one side in a confident S-curve, one hand on her hip, the other gesturing open at waist height as if presenting, chin slightly down, a seductive confident half-smile and direct gaze into the camera. " + TAIL)
with open(os.path.join(M, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "mina-style-ep02-truoc-v3.png", "9:16", "mina-mat-ref.png;mina-dang-v1-ref.png", front2])
    w.writerow([2, "mina-style-ep03-truoc-v3.png", "9:16", "mina-mat-ref.png;mina-dang-v1-ref.png", front3])
k2 = r[2][4].replace("the satin dress clinging to her full bust", "the satin dress clinging to her very large, full, round bust, clearly visible in side profile,").replace(
     "in three-quarter view, her body turned away to her left", "in a three-quarter side view, her body turned to her left so her full bust shows in profile")
k2 = k2.replace("long cream-champagne satin slip maxi dress with tiny pale floral print and thin spaghetti straps", "long cream-champagne satin slip maxi dress with tiny pale floral print, thin spaghetti straps and a low draped cowl neckline")
k3 = r3[2][4] if len(r3) > 2 else r3[1][4]
k3 = k3.replace("framing her full bust and tiny waist", "framing her very large, full, round bust and tiny waist, her full bust clearly visible in profile").replace(
     "her body turned to her right with hips cocked", "her body turned in a three-quarter side view to her right so her full bust shows in profile, hips cocked")
with open(os.path.join(D, "..", "ep02-satin-mountain", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerows(r[:3]); w.writerow([3, "d1-khung-dau-v3.png", "9:16", "mina-style-ep02-truoc-v3.png;mina-style-ep02-sau.png;the-mau-d1-v2.png;mina-mat-ep02.png", k2])
with open(os.path.join(D, "..", "ep03-office-chic", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerows(r3); w.writerow([len(r3), "d1-khung-dau-v3.png", "9:16", "mina-style-ep03-truoc-v3.png;mina-style-ep03-sau.png;the-mau-d1.png", k3])
