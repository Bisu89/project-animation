"""Tạo gen-anh.csv và gen-video.csv cho tập 17: bình xanh ngọc từ chai nhựa, 3 đai sóng vàng, hoa rum.

Chuẩn mới từ tập này (chủ dự án, 2026-11-18): ÍT clip (7), mỗi clip Muse được giao một CHUỖI động tác lấp đủ 10 s,
giữ 6-7 s ở tốc độ thật (che_do=cat, 24 fps, không tăng tốc), bỏ đoạn lỗi khi dựng, mọi chỗ nối có chuyen_canh.
Xưởng chép ep16 cb-ref-xuong.png, Elise chép ep16 cb-A-elise-truoc.png. Chạy: python -X utf8 tao_gen_tap17.py
"""
import csv
import os

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ep17-green-bottle-vase")
A = "gb-A-elise-truoc.png"
G = "gb-G-thanh-pham.png"
XUONG = "gb-ref-xuong.png"

# ---------- sản phẩm ----------
VASE = ("a vase made from the bottom part of a 2-litre plastic bottle, about 22 cm tall: the original five-petal bottle "
        "foot at the bottom; a translucent glossy emerald-green body that looks like glass, gently bulging in four soft "
        "horizontal sections; a flat-cut top with a thick, smooth, rounded rim; three raised wavy gold bands running all "
        "the way round the body in the grooves between the sections, each one a soft wave line with a slightly raised "
        "ridge, shiny metallic gold")
SHAPE = ("The vase has exactly the shape, proportions, size, emerald colour and gold wave bands of the vase in the "
         "finished-product reference. ")

G_PROMPT = ("Photorealistic vertical 9:16 product photo, no person. Recreate the product, flowers and setting of the "
            "reference image exactly, same framing, but without any app buttons or overlays: " + VASE + ". Inside, clear "
            "water and six white calla lilies with yellow spadix on long green stems, with three or four long slender "
            "green leaves. The vase stands on a cream travertine stone surface against a plain warm beige wall, warm "
            "late-afternoon sunlight from the right casting soft leaf shadows on the wall, a soft green glow of light "
            "through the vase on the stone beside its foot. Real photo, no text, no logos.")

# ---------- khối ảnh khung ----------
TALL = ("The clear bottle bottom part is tall: exactly the height, width and shape of the vase in the finished-product "
        "reference (about three quarters of the whole bottle, with the five-petal foot and four soft bulging sections), "
        "only still clear colourless plastic with no gold bands. ")
WIDE = ("Photorealistic vertical 9:16 photo, real home DIY tutorial look. Medium-wide shot, fixed camera straight-on at "
        "chest height, exactly the same bright workshop as the workshop reference: white wall, pale wood wall shelves "
        "with glass jars and jars of paint brushes, trailing pothos plants, a window at the left, a light wood workbench "
        "in front. ")
SAME = "Exactly the same workshop, workbench, camera framing and light as the previous reference scene. "
CAM = ("Keep exactly the camera position, distance and framing of the SECOND reference: the bottle and the woman have "
       "exactly the same size and position in the frame. ")
WOMAN = ("The same young woman from the first reference (light brown hair in a neat bun, small gold earrings, natural "
         "realistic skin texture with fine pores, no freckles, light-wash denim short overalls over a white tank top, "
         "bare forearms, no sleeves, modest, wholesome family-friendly look) stands upright behind the workbench, face "
         "visible, she does not bend over, ")
GLOVES = "wearing black nitrile gloves, "
NOGLOVES = "bare hands, no gloves, "
END = " Only this one woman is in the scene. Real photo, no text, no logos."
END_NP = " Real photo, no text, no logos."
CLOSE = ("Photorealistic vertical 9:16 photo. Close-up, fixed camera at vase height, on the same light wood workbench, "
         "workshop background softly blurred; only the vase and the woman's hands, no face. ")
STONE = ("Photorealistic vertical 9:16 photo. Exactly the same cream travertine surface, plain warm beige wall, warm "
         "late-afternoon sunlight with soft leaf shadows as the finished-product reference; the camera is a little "
         "further back than that reference so the vase stands in the lower middle and the woman is seen from the waist "
         "up behind the stone counter. ")

ANH = [
    (1, G, "gb-ref-san-pham.png", G_PROMPT),
    # Clip 2: cắt chai
    (2, "gb-B-cat.png", f"{A}; {XUONG}; {G}",
     WIDE + "In the middle of the workbench stands one empty clear 2-litre plastic bottle with no label, clean, with a "
     "thin black marker line drawn all the way round it just below the shoulder, about three quarters up the bottle; "
     "the bottle has the same width as the vase in the finished-product reference. A pair of scissors and a small "
     "wastebasket on the bench. " + WOMAN + NOGLOVES + "holding the bottle steady with her left hand and pushing the tip "
     "of a yellow utility knife into the marker line at the front." + END),
    (3, "gb-B2-cat-xong.png", f"{A}; gb-B-cat.png; {G}",
     SAME + CAM + "Now the bottle is cut in two along the marker line: the clear bottom part stands on the bench with a "
     "freshly cut flat top edge. " + TALL + "The cut-off top part is short (only the shoulder, neck and cap). " + WOMAN + NOGLOVES + "is lowering the cut-off top part (with neck and cap) into the "
     "wastebasket with her right hand, scissors lying on the bench." + END),
    # Clip 3: đổ sơn xanh
    (4, "gb-C-son.png", f"{A}; gb-B2-cat-xong.png; {G}",
     SAME + CAM + "Later: the top part, knife and scissors are gone. The clear bottle bottom now has a thick, smooth, "
     "rounded rim. " + TALL + "Beside it a paper cup half full of glossy emerald-green glass paint and an empty glass jar. " + WOMAN
     + GLOVES + "holding the clear bottle bottom tilted in her left hand and pouring the green paint into it from the cup; "
     "only a small pool of green lies in the bottom, the walls are still clear." + END),
    (5, "gb-C2-son-xong.png", f"{A}; gb-C-son.png; {G}",
     SAME + CAM + "Exactly the same bottle bottom as the second reference. " + TALL.replace("only still clear colourless plastic with no gold bands", "no gold bands yet") + "The inside is now coated green on the lower two "
     "thirds and up one side, a few clear streaks still left near the rim; " + WOMAN + GLOVES + "holding it tilted over "
     "the glass jar, slowly turning it so the green paint runs round the clear streaks, a thin drip of paint falling into "
     "the jar; the paper cup is empty." + END),
    # Clip 4: cận đi keo
    (6, "gb-D-keo.png", f"gb-C2-son-xong.png; {G}",
     CLOSE + SHAPE + "The vase stands on the bench, fully emerald green: the top two wave bands are already finished in "
     "shiny raised gold; the third wave line near the bottom is only a thin pencil line on the green. Her bare right hand "
     "holds a hot-glue gun with its nozzle touching the left end of the pencil line, a short shiny bead of clear glue "
     "just started; her bare left fingertips steady the vase rim." + END_NP),
    (7, "gb-D2-keo-xong.png", f"gb-D-keo.png; {G}",
     "Exactly the same close-up framing, light and vase as the first reference. Now a raised bead of clear glue follows "
     "the third wave line from the left edge to just past the right side of the vase front; the glue gun nozzle is at the "
     "right end of the bead, still moving. The two gold bands above never change." + END_NP),
    # Clip 5: cận quét vàng
    (8, "gb-E-vang.png", f"gb-D2-keo-xong.png; {G}",
     "Exactly the same close-up framing, light and vase as the first reference, the glue bead now dry. Her hand in a "
     "black nitrile glove holds a small flat brush loaded with shiny metallic gold paint, touching the left end of the "
     "glue bead; only the first finger-width of the bead is gold; a small open jar of gold leaf paint stands at the right "
     "of the vase. The two gold bands above never change." + END_NP),
    (9, "gb-E2-vang-xong.png", f"gb-E-vang.png; {G}",
     "Exactly the same close-up framing, light and vase as the first reference. Now the third wave band is shiny metallic "
     "gold along the whole front of the vase, matching the two bands above exactly; the gloved hand is drawing the brush "
     "off its right end." + END_NP),
    # Clip 6: cắm hoa trên travertine
    (10, "gb-F-cam-hoa.png", f"{A}; {G}",
     STONE + SHAPE + "The vase holds clear water and one white calla lily with a long green stem. " + WOMAN.replace(
         "stands upright behind the workbench", "stands upright behind the stone counter") + NOGLOVES + "smiling, holding "
     "a loose bunch of five more white calla lilies and some long slender leaves in her left hand, her right hand "
     "lowering one lily stem into the vase." + END),
    (11, "gb-F2-hoa-xong.png", f"{A}; gb-F-cam-hoa.png; {G}",
     "Exactly the same stone counter, wall, light, vase and camera framing as the second reference. Now all six white "
     "calla lilies and the long leaves stand in the vase exactly like in the finished-product reference; " + WOMAN.replace(
         "stands upright behind the workbench", "stands upright behind the stone counter") + NOGLOVES + "her fingertips "
     "turning the tallest lily slightly outward, her hands empty otherwise." + END),
    # Clip 3b (gen lại 2026-11-18): bản rộng bị Muse mọc lại cổ chai -> quay cận, miệng rộng luôn trong khung
    (12, "gb-C3-can-son.png", f"gb-C-son.png; {G}",
     "Photorealistic vertical 9:16 photo. Close-up, fixed camera at bench height, on the same light wood workbench, workshop "
     "background softly blurred; only the bottle and the woman's hands in black nitrile gloves, no face. " + TALL +
     "It is a cut bottle bottom with NO neck, NO shoulder and NO cap: its top is a wide open round mouth with a thick "
     "rounded rim. Both gloved hands hold it tilted about 30 degrees toward the camera so the wide open mouth and the "
     "inside are clearly visible; a pool of glossy emerald-green glass paint lies in the bottom and has just started "
     "sliding up one side; the rest of the walls are still clear colourless plastic." + END_NP),
    (13, "gb-C4-can-son-xong.png", f"gb-C3-can-son.png; {G}",
     "Exactly the same close-up framing, light, gloved hands and cut bottle bottom as the first reference (wide open mouth "
     "with thick rounded rim, no neck). Now the inside is coated glossy emerald green almost everywhere, only two thin "
     "clear streaks left just below the rim; the hands are still turning it, a thin film of green paint sliding round "
     "the inside wall." + END_NP),
    # Clip 3c (chủ dự án 2026-11-18): đổ resin xanh vào khuôn chai, ống lõi cố định ở giữa
    (14, "gb-R-resin.png", f"gb-B2-cat-xong.png; {G}",
     "Photorealistic vertical 9:16 photo. Close-up, fixed camera at bench height, slightly above so the open top is "
     "visible, on the same light wood workbench, workshop background softly blurred; no face, only the woman's hands in "
     "black nitrile gloves. " + TALL + "It stands upright on the bench; its top is a flat cut open mouth, no neck, no cap. "
     "Exactly in its centre stands a narrower plastic tube about 6 cm wide wrapped in shiny clear packing tape, its top "
     "sticking out above the mouth, held centred by two strips of tape stretched across the mouth in a cross. The "
     "tube's bottom stops a few centimetres above the bottle foot. A thin layer of translucent glossy emerald-green "
     "liquid resin has just filled the five-petal foot. One gloved hand pours a thin glossy stream of emerald-green "
     "resin from a clear plastic measuring cup into the gap between the tube and the bottle wall; the other gloved hand "
     "steadies the bottle. Everything above the resin is still clear colourless plastic." + END_NP),
    (15, "gb-R2-resin-day.png", f"gb-R-resin.png; {G}",
     "Exactly the same close-up framing, light, bench, bottle, centre tube, tape cross and gloved hands as the first "
     "reference. Now the translucent glossy emerald-green resin fills the gap between the tube and the bottle wall up "
     "to about one centimetre below the mouth, so the whole bottle glows emerald green like glass; the thin green "
     "stream from the almost empty measuring cup is still pouring at the top of the gap." + END_NP),
]

# ---------- khối prompt video (chia mục, chuẩn muse-video §2) ----------
CHAR = ("CHARACTER: young woman, light brown hair in a neat bun, small gold earrings, natural realistic skin texture "
        "with fine pores, no freckles, light-wash denim short overalls over a white tank top, bare forearms, no sleeves. "
        "She stays the same person, same hair and same outfit for the whole clip.")
CAMERA = ("CAMERA: Fixed camera, exactly the framing of the start frame, no zoom, no pan, no tilt. One continuous shot, "
          "no internal cut.")
LIGHT_W = "LIGHT: Bright soft daylight from the workshop window at the left; the light does not change during the shot."
LIGHT_S = ("LIGHT: Warm late-afternoon sunlight from the right with soft leaf shadows on the wall; the light does not "
           "change during the shot.")
RULES = ("RULES: The actions follow one another without pause and fill the whole 10 seconds; the last action is still "
         "going on in the final frame. Every object that moves is moved by her own hands. She never stands idle, waits or "
         "sways.")
STYLE = "STYLE: Photorealistic real live-action footage, natural real-time speed, vertical 9:16, natural colours."
NEG = ("NEGATIVE: no facial drift or identity change between frames, no change of hairstyle or outfit, no body proportion "
       "change, no extra or malformed fingers, no extra limbs, no clothing deformation, no tool changing shape, colour or "
       "size, no objects appearing, multiplying or vanishing by themselves, no second person, no camera movement unless "
       "stated, no internal cut, no slow motion, no text, no watermark, no logo")
NEG_NP = ("NEGATIVE: no person, hands, figure or silhouette appearing, no objects appearing, multiplying or vanishing, no "
          "flowers or leaves moving by themselves beyond a faint stir, no internal cut, no text, no watermark, no logo")
DUR = "Duration: 10 seconds."


def p(*parts):
    return "\n".join(parts)


VID = [
    (1, "Mở đầu - thành phẩm", G, "", p(
        "SCENE: Exactly the start frame: " + VASE + ", six white calla lilies in clear water, cream travertine, beige "
        "wall. No person; nobody ever enters the frame.",
        LIGHT_S.replace("the light does not change", "only the leaf shadows on the wall drift very slightly; otherwise "
                        "the light does not change"),
        "CAMERA: Very slow push-in toward the vase, about 5 percent over the whole clip, no pan, no cut.",
        "SHOTS: 0-10s: the leaf shadows sway softly on the wall, sunlight glints along the gold bands, the green glow on "
        "the stone shimmers.",
        "STYLE: Photorealistic real product footage, vertical 9:16, natural colours.",
        "AUDIO: soft acoustic guitar starts, no speech.", NEG_NP, DUR),
     "Nhạc acoustic nhẹ bắt đầu.", 2, "cat", "", "", ""),
    (2, "Cắt chai", "gb-B-cat.png", "gb-B2-cat-xong.png", p(
        CHAR,
        "SCENE: Bright workshop as in the start frame; one clear 2-litre plastic bottle with no label and a black marker "
        "line round it on the light wood workbench, scissors and a small wastebasket beside it.",
        LIGHT_W, CAMERA,
        "SHOTS (in this order, filling the whole clip):",
        "  1) she pushes the utility knife into the marker line and makes a short slit, then puts the knife down;",
        "  2) she slides one scissor blade into the slit and cuts along the marker line, turning the bottle with her "
        "left hand, all the way round;",
        "  3) she lifts the cut-off top part away and holds the clear bottom part up for a second to show the clean cut;",
        "  4) she drops the top part into the wastebasket, as in the end frame.",
        "EXPRESSION: focused, small satisfied smile when the bottle comes apart.",
        RULES, STYLE,
        "AUDIO: knife scraping plastic, crisp scissor snips on thin plastic, light plastic crackle, soft acoustic guitar.",
        NEG + ", the bottle stays clear and colourless, no paint, no label appearing", DUR),
     "Nhạc acoustic nhẹ, tiếng kéo cắt nhựa.", 6, "cat", "", "", "mo_dai"),
    (3, "Đổ resin vào khuôn (cận)", "gb-R-resin.png", "gb-R2-resin-day.png", p(
        "SCENE: Close-up at bench height, workshop softly blurred behind. Only her hands in black nitrile gloves, no face. "
        "A tall cut plastic bottle bottom (five-petal foot, four soft bulging sections, flat cut open mouth, no neck) "
        "stands upright on the light wood bench; a narrower tape-wrapped plastic tube stands fixed in its centre, held by "
        "a cross of tape over the mouth. Translucent emerald-green liquid resin fills the foot.",
        LIGHT_W, CAMERA,
        "SHOTS (in this order, filling the whole clip):",
        "  1) she pours a thin glossy stream of emerald-green resin from the measuring cup into the gap beside the tube;",
        "  2) she moves the stream slowly round the gap while the green level rises steadily up the bottle, section by "
        "section, the clear plastic above turning emerald as the resin climbs;",
        "  3) the level reaches just below the mouth while the last thin stream still pours, as in the end frame.",
        "PHYSICS: the resin is a translucent liquid that only rises from the bottom up, level and smooth; the part above "
        "the level stays clear. The bottle, the centre tube and the tape cross NEVER move, change shape or size; the "
        "bottle never grows a neck or cap. Resin never spills over the outside.",
        RULES.replace("She never stands idle, waits or sways.", "The pouring never stops."),
        STYLE.replace("vertical 9:16,", "vertical 9:16 close-up,"),
        "AUDIO: soft glossy pouring trickle, soft acoustic guitar.",
        NEG.replace("no second person", "no face, no second person") + ", no gloves appearing or disappearing, the "
        "bottle never turns green all at once, no bottle neck or cap appearing", DUR),
     "Nhạc acoustic nhẹ, tiếng resin chảy.", 6.5, "cat", "", "", "mo_dai"),
    (4, "Cận đi keo sóng", "gb-D-keo.png", "gb-D2-keo-xong.png", p(
        "SCENE: Close-up of the emerald vase on the light wood workbench, workshop softly blurred behind: " + VASE.replace(
            "three raised wavy gold bands", "two raised wavy gold bands") + ", and a thin pencil wave line near the "
        "bottom. Only her bare hands are in the frame, no face.",
        LIGHT_W, CAMERA,
        "SHOTS (in this order, filling the whole clip):",
        "  1) the glue gun nozzle travels slowly along the pencil wave line from the left, laying a shiny bead of clear "
        "glue that rises and dips with the wave;",
        "  2) her left fingertips steady the rim while the bead keeps going across the front of the vase;",
        "  3) the nozzle is still moving along the line at the right end, as in the end frame.",
        "PHYSICS: glue appears only directly under the moving nozzle; the two gold bands above never change; the vase "
        "never moves, rotates or changes shape.",
        RULES.replace("She never stands idle, waits or sways.", "The hands never stop."),
        STYLE.replace("vertical 9:16,", "vertical 9:16 close-up,"),
        "AUDIO: soft click and hiss of the glue gun, soft acoustic guitar.",
        NEG.replace("no second person", "no face, no second hand or person") + ", no gold appearing on the new glue",
        DUR),
     "Nhạc acoustic nhẹ, tiếng súng keo.", 6, "cat", "", "", "mo_dai"),
    (5, "Cận quét vàng", "gb-E-vang.png", "gb-E2-vang-xong.png", p(
        "SCENE: Exactly the close-up of the start frame: the emerald vase with two gold wave bands and a dry clear glue "
        "ridge along the third wave line, a small jar of gold leaf paint at the right. Only her hand in a black nitrile "
        "glove is in the frame, no face.",
        LIGHT_W, CAMERA,
        "SHOTS (in this order, filling the whole clip):",
        "  1) the small flat brush paints along the glue ridge from the left, the ridge turning shiny metallic gold "
        "behind the brush;",
        "  2) she dips the brush in the gold jar once and goes on along the wave;",
        "  3) the brush is finishing the right end of the band, as in the end frame.",
        "PHYSICS: gold appears only where the brush touches the ridge; the two gold bands above never change; the vase "
        "never moves or changes shape.",
        RULES.replace("She never stands idle, waits or sways.", "The hand never stops."),
        STYLE.replace("vertical 9:16,", "vertical 9:16 close-up,"),
        "AUDIO: soft brush strokes, tiny clink of the brush on the jar, soft acoustic guitar.",
        NEG.replace("no second person", "no face, no second hand or person") + ", no gloves appearing or disappearing",
        DUR),
     "Nhạc acoustic nhẹ, tiếng cọ.", 6, "cat", "", "", "mo"),
    (6, "Cắm hoa rum", "gb-F-cam-hoa.png", "gb-F2-hoa-xong.png", p(
        CHAR,
        "SCENE: Cream travertine counter and plain warm beige wall as in the start frame; " + VASE + " with clear water "
        "and one white calla lily; she holds a loose bunch of five more lilies and long leaves.",
        LIGHT_S, CAMERA,
        "SHOTS (in this order, filling the whole clip):",
        "  1) she sets a second and a third lily into the vase, one at a time, each at a slightly different height;",
        "  2) she adds the fourth, fifth and sixth lily, one at a time;",
        "  3) she tucks the long leaves in between the stems;",
        "  4) her fingertips turn the tallest lily slightly outward, as in the end frame.",
        "PHYSICS: each lily appears in the vase only where her hand puts it, the bunch in her hand gets smaller by one "
        "each time; there are never more than six lilies; the vase never moves or changes shape or colour.",
        "EXPRESSION: soft, happy smile.",
        RULES, STYLE,
        "AUDIO: soft rustle of stems and leaves, gentle splash of water, soft acoustic guitar.",
        NEG + ", no flowers multiplying", DUR),
     "Nhạc acoustic nhẹ, tiếng lá sột soạt.", 7, "cat", "", "", "mo_dai"),
    (7, "Quay vòng thành phẩm", G, "", p(
        "SCENE: Exactly the start frame: " + VASE + ", six white calla lilies in clear water, cream travertine, beige "
        "wall. No person; nobody ever enters the frame.",
        LIGHT_S,
        "CAMERA: One smooth, slow cinematic orbit around the vase at the same height, moving about 60 degrees to the "
        "right over the whole clip, keeping the vase centred and in sharp focus. No cut.",
        "SHOTS: 0-10s: the orbit runs at an even speed the whole clip; sunlight glints along the gold bands; the green "
        "glow on the stone moves with the light.",
        "STYLE: Photorealistic real product footage, vertical 9:16, natural colours.",
        "AUDIO: soft acoustic guitar ending, no speech.",
        NEG_NP + ", the vase, gold bands and lilies never change", DUR),
     "Nhạc acoustic nhẹ kết.", 6, "cat", "", "", "mo_dai"),
]
KHONG_THAM_CHIEU = {1, 3, 4, 5, 7}
LUU = {3: "clip3c"}  # clip3 rộng hỏng, clip3b lăn sơn (bỏ, chủ dự án chọn đổ resin)


def main():
    with open(os.path.join(D, "gen-anh.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
        w.writeheader()
        for s, t, g, pr in ANH:
            w.writerow({"stt": s, "ten_file": t, "ty_le": "9:16", "gui_kem": g, "prompt": pr})
    cols = ["stt", "doan", "luu_tai", "khung_dau", "khung_cuoi", "anh_tham_chieu", "prompt", "am_thanh", "dung_giay",
            "che_do", "cat_tu", "cat_den", "chuyen_canh"]
    with open(os.path.join(D, "gen-video.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for s, doan, a, b, pr, am, dg, cd, tu, den, cc in VID:
            w.writerow({"stt": s, "doan": f"Clip {s} - {doan}", "luu_tai": "video\\" + LUU.get(s, f"clip{s}") + ".mp4", "khung_dau": a,
                        "khung_cuoi": b, "anh_tham_chieu": "" if s in KHONG_THAM_CHIEU else A, "prompt": pr,
                        "am_thanh": am, "dung_giay": dg, "che_do": cd, "cat_tu": tu, "cat_den": den,
                        "chuyen_canh": cc})
    print(f"{len(ANH)} images, {len(VID)} clips")


if __name__ == "__main__":
    main()
