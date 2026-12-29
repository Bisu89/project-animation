# EP01 Side Plank Tree (reel fb-60 -> goc/yoga-goc-01.mp4): anh mau do 2 mau (A trang, B xanh sage) + khung dau d1 cho moi mau.
# Ghi models/gen-anh.csv (anh mau do) va ep01-side-plank-tree/gen-anh.csv (khung d1).
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models"); E = os.path.join(D, "..", "ep01-side-plank-tree")

FACE = ("The young East Asian woman is EXACTLY the woman in the FIRST reference photo: same face, same dark brown almond eyes, same natural brows, "
        "same soft lips, small stud earrings, natural realistic skin with fine pores, light makeup; long straight black hair twisted up into a neat "
        "high bun, a few loose strands around her face. ")
BODY = ("Body exactly like the SECOND reference: curvy hourglass figure, large full rounded bust, very small toned waist, very wide rounded hips, "
        "full round lifted glutes, strong shapely toned legs, about 166 cm. "
        "Her bust is VERY large, full, heavy and round, clearly the most striking part of her silhouette, exactly as full as in the SECOND reference photo, "
        "with visible deep cleavage (tasteful, fully covered), above a very tiny cinched waist; her hips are very wide and her glutes are very full, high, round "
        "and lifted, a dramatic, glamorous, seductive hourglass S-curve that the fitted set hugs closely. ")
# v2 (chu du an 2026-12-24): chon sage, body boc lua hon (vong 1 + vong 3 an tuong), dang ref = mina-dang-v1-ref (Mina Style)
V = "-v2"
DO = {
}
DO_WHITE = {
 "white": ("Outfit: a matching seamless yoga set in thick, soft, matte, fully opaque brushed fabric (not see-through, not shiny), clean off-white: "
           "a supportive sports bra top with a modest scoop neckline and wide straps giving full coverage, and high-waisted full-length leggings "
           "with a wide waistband sitting just under the navel, a narrow strip of toned midriff showing. Barefoot. "),
}
DO = {
 "sage": ("Outfit: a matching seamless yoga set in thick, soft, matte, fully opaque brushed fabric (not see-through, not shiny), soft muted sage green: "
          "a supportive sports bra top with a modest scoop neckline and wide straps giving full coverage, and high-waisted full-length leggings "
          "with a wide waistband sitting just under the navel, a narrow strip of toned midriff showing. Barefoot. "),
}
STUDIO = ("Photorealistic vertical 9:16 full-body character reference photo, clean plain light-grey studio backdrop, soft even studio light, whole body from head "
          "to bare feet in frame with a little space above and below. Camera at waist height, ")
END = "Sporty, glamorous, seductive yet tasteful, fully clothed. Hands and feet anatomically correct with five fingers and five toes. Real photo, no text, no logos, no watermark."
rows = []
for k, (mau, do) in enumerate(DO.items()):
    rows.append([2*k+1, f"mina-yoga-{mau}-truoc{V}.png", "9:16", "mina-mat-ref.png;mina-dang-v1-ref.png",
                 STUDIO + "straight-on FRONT view. " + FACE + BODY + do + "She stands in a confident S-curve facing the camera, hips cocked, one hand lightly on her hip, confident alluring half-smile. " + END])
    rows.append([2*k+2, f"mina-yoga-{mau}-sau{V}.png", "9:16", "mina-mat-ref.png;mina-dang-v1-ref.png",
                 STUDIO + "three-quarter BACK view: she stands turned mostly away from the camera and looks back over her shoulder toward the camera. "
                 + FACE + BODY + do + "Confident S-curve stance, hips cocked, alluring half-smile over the shoulder. " + END])
with open(os.path.join(M, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(rows)

ROOM = ("Setting: a real small yoga room in an ordinary apartment: light honey-coloured wooden floorboards with small scuffs, a plain warm-beige painted wall "
        "behind her with a light switch and a power socket, a tall window on the left with a sheer white curtain letting in soft daylight, "
        "a big potted monstera in the far left corner, a low wooden shelf on the right with two rolled towels, a yoga block and a small candle, "
        "one small framed botanical print hanging slightly off-centre high on the wall. The upper part of the wall is mostly plain and calm. "
        "A bright mustard-yellow yoga mat lies horizontally across the floor, running almost the full width of the frame. No brand names or logos, nobody else. ")
def khung(mau):
    return ("Photorealistic vertical 9:16 photo. The woman is EXACTLY the woman in the FIRST and SECOND reference photos: same face, black hair in a neat high bun, "
            "same dramatic hourglass body: very large full round bust with tasteful covered cleavage, very tiny waist, very wide hips and very full round lifted glutes, clearly visible in her side-lying silhouette; the same outfit: " + DO[mau].replace("Outfit: ", "") +
            "Use the THIRD reference ONLY for the body pose, her position on the mat and the camera angle, not for the face, body, clothes, room or any text. "
            "Pose: she lies on her side along the yellow mat, body parallel to the camera and facing it, head on the RIGHT side of the frame and bare feet on the LEFT; "
            "her lower elbow rests on the mat with that hand cupping the side of her head, her upper hand resting lightly on her upper hip, "
            "both legs straight and stacked, feet together; her face turned toward the camera, clearly seen, soft closed-mouth smile. " + ROOM +
            "Camera: a phone standing on the floor about 3 metres away at mat height, straight-on side view, wide framing. Composition: she and the mat sit in the "
            "LOWER-MIDDLE band of the frame (her body between about 45% and 72% of the frame height), the plain wall fills the upper 40% of the frame, "
            "a strip of wooden floor below the mat. Her whole body, both feet and the whole mat in frame. "
            "Look: real smartphone footage, soft natural window light with slightly uneven indoor light, slight sensor grain, imperfect framing, nothing glossy or CGI. "
            "Only one person, no text, no logos, no watermark. Hands and feet anatomically correct with five fingers and five toes. Real photo, natural skin texture.")
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    for k, mau in enumerate(DO):
        w.writerow([k+1, f"ep01-khung-d1-{mau}{V}.png", "9:16", f"mina-yoga-{mau}-truoc{V}.png;mina-yoga-{mau}-sau{V}.png;the-mau-0s.png", khung(mau)])
print("ok")
