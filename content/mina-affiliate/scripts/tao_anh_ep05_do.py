# EP05 lam lai do (chu du an: "v1 phang ly, do khong on"): 2 kieu A/B mat truoc de chon.
import csv, os, re
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, "..")
src = open(os.path.join(D, "tao_anh_ep05.py"), encoding="utf-8").read()
ns = {"__file__": os.path.join(D, "tao_anh_ep05.py")}
exec(src[:src.index("m = [[1")], ns)
FACE, STUDIO, END = ns["FACE"], ns["STUDIO"], ns["END"]
BODY = ("Body like the SECOND reference (IGNORE its black dress, use only her figure): a dramatic curvy hourglass figure. Her bust is large, full and round, clearly fuller than in the SECOND reference and "
        "clearly shaped by the outfit, never flattened; a very small cinched waist; very wide rounded hips. Her legs are noticeably LONG and slender-toned: high waistline, legs from hip to heel a little over "
        "half of her total height, long thighs and long lower legs, a tall model-like proportion of about 172 cm, head small in proportion; natural and realistic, never stretched. ")
RED = ("a loose oversized glossy BRIGHT RED satin baseball shirt with short sleeves, worn fully open and slipping slightly off one shoulder like a light jacket, thin black piping, no letters, no numbers, no logo; ")
SHOE = "nude strappy platform high heels. No watch, no belt. "
A = ("under it a glamorous fitted BLACK party romper: black floral lace laid over a thick fully opaque black lining so no skin shows through, soft halter V-neckline of modest depth, shaped seamed cups, "
     "body-hugging waist, short fitted shorts with full coverage and a scalloped edge; ")
B = ("under it a glamorous fitted BLACK satin party romper: sweetheart neckline with wide halter straps, structured shaped cups, corset-style vertical seams that carve the waist, short fitted shorts "
     "with full coverage, thick fully opaque satin with a soft sheen; ")
P = "She stands tall, weight on one leg, one hand on her hip holding the shirt open, both legs long and fully visible, confident soft closed-mouth smile. "
rows = [[i, f"mina-affiliate-ep05{k}-truoc-goc.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
         STUDIO + "straight-on FRONT view. " + FACE + BODY + "Outfit: " + RED + o + SHOE + P + END] for i, (k, o) in enumerate((("a", A), ("b", B)), 1)]
with open(os.path.join(R, "models", "gen-anh-ep05-do.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(rows)
