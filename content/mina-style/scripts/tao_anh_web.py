# Album ảnh cho web The Mina World (theminaworld.com) từ Mina Style EP01–06 — mỗi tập 10 ảnh, cùng bộ đồ + cùng bối cảnh của tập,
# như một buổi chụp thật của bạn cầm điện thoại. Chủ dự án 2026-12-25: "prompt cho ảnh tự nhiên, tránh nhìn AI quá".
#
#   python -X utf8 scripts/tao_anh_web.py            -> ghi anh-web/ep0N-*/gen-anh.csv + chép ảnh tham chiếu vào anh-web/ep0N-*/anh/
#   python <muse-auto>/gpt_anh.py --csv anh-web/ep01-white-wide-leg/gen-anh.csv [--only 1 2]
#
# Tham chiếu mỗi ảnh: mina-mat-chuan.png (mặt, LUÔN đứng đầu) ; ảnh mẫu đồ trước ; ảnh mẫu đồ sau.
# Khác prompt video: web theo Product Bible §03/§06 (không gợi dục, khung kín đáo) → không dùng câu BUST; dáng lấy từ ảnh mẫu.
import csv, os, shutil

D = os.path.dirname(os.path.abspath(__file__))
STYLE = os.path.join(D, "..")
OUT_ROOT = os.path.join(STYLE, "anh-web")
MAT = os.path.join(STYLE, "..", "mina-chung", "anh", "mina-mat-chuan.png")
MAU = os.path.join(STYLE, "models", "anh")

FACE = ("The young East Asian woman is EXACTLY the woman in the FIRST reference photo (the close-up): same face, same dark brown almond eyes, "
        "same natural brows, same nose, same soft lips, slim V-shaped jawline (never rounder), small stud earrings unless stated otherwise. ")
BODY = ("Her body and outfit are exactly as in the SECOND and THIRD reference photos (same curvy hourglass figure and proportions, same clothes, "
        "same colours and fabrics); use those two photos ONLY for body, clothes and accessories, never copy their grey studio backdrop, "
        "their stiff catalogue pose or their smooth retouched look. ")

# Chống "nhìn AI": ảnh như bạn bè chụp bằng điện thoại, không chỉnh, có khuyết điểm nhỏ của ảnh thật.
NATURAL = ("LOOK: an unedited candid photo a friend took on an iPhone during a real afternoon out, not a professional shoot and not an ad. "
           "Natural available light only, true-to-life colours that are slightly muted, a touch of sensor noise in the shadows, "
           "phone-camera depth of field (the background is only mildly soft, no creamy studio bokeh), framing a little imperfect "
           "(she is not perfectly centred, horizon may tilt slightly). "
           "Real skin with visible pores, tiny natural blemishes and faint texture under the eyes, a few loose flyaway hairs, "
           "natural creases and wrinkles in the fabric where the body bends, slightly scuffed real-world surfaces. "
           "She is caught mid-moment, relaxed and unposed, with a natural, soft closed-mouth or gentle smile, never a big open laugh. ")
NEG = ("AVOID: beauty filter, airbrushed or plastic skin, glowing skin, HDR, oversaturated colours, cinematic teal-orange grading, "
       "perfect symmetry, a fashion-catalogue pose, a CGI or 3D-render look, extra people, text, logos, brand names, watermark. "
       "Hands anatomically correct with five fingers. Tasteful, fully clothed, thick opaque fabrics, no close-ups of body parts. "
       "Only one person in the photo.")
RATIO = "4:5"  # lưới album trên web là 4:5; trình xem hiện ảnh nguyên khung


EPISODES = [
    {
        "ep": "ep01-white-wide-leg", "mau": ("mina-style-ep01-truoc.png", "mina-style-ep01-sau.png"),
        "album": "Quần ống rộng trắng — buổi chiều ở khu đô thị mới", "category": "street-fashion",
        "look": ("Hair: long straight black hair in a high ponytail pulled through the back of a plain black baseball cap. "
                 "Outfit: black fitted spaghetti-strap cami crop top, high-waisted very wide-leg cream-white tailored trousers with pressed creases, "
                 "black strappy heeled sandals, a black phone. "),
        "setting": ("Setting: a brand-new, almost empty road in a quiet new urban development on the edge of a Vietnamese city: fresh asphalt with white "
                    "dashed lines, low kerbs, strips of short grass, young palm trees, classic black multi-globe street lamps, flat open land and a faint "
                    "tree line far away. Soft overcast late afternoon, pale grey-blue sky, gentle shadows. "),
        "shots": [
            "She walks towards the camera down the middle of the road, mid-stride, the wide trouser legs swinging, looking slightly off to the side. Full body, camera at eye level about 3 m away.",
            "She stops by a street lamp, one hand resting on the black lamp post, the other in her trouser pocket, glancing at the camera. Head to knees.",
            "Seen three-quarters from behind as she walks away, turning her head back over her shoulder with a small smile so her face shows in profile. Full body.",
            "She sits on the low kerb, knees together, elbows on her knees, scrolling her phone and smiling at the screen. Camera crouched at her eye level, head to feet.",
            "She adjusts the brim of her cap with one hand while looking down the road, wind moving her ponytail. Waist up, slightly from the side.",
            "She crosses the white dashed line, caught mid-step looking down at her sandals, as if checking her step. Full body, taken a little from the side.",
            "She leans her back against a young palm tree trunk, arms loosely crossed, looking past the camera, relaxed. Head to mid-thigh.",
            "She holds her phone up to take a photo of the row of street lamps, seen from the side, unaware of the camera. Head to knees.",
            "A slightly blurred candid frame: she laughs softly with her mouth closed while fixing her ponytail, mid-motion, slight motion blur on her hand. Waist up.",
            "Wide shot from about 8 m: she is small in the frame, walking along the empty road between the lamps, the open sky above. Full body, lots of environment.",
        ],
    },
    {
        "ep": "ep02-satin-mountain", "mau": ("mina-style-ep02-truoc.png", "mina-style-ep02-sau.png"),
        "album": "Váy satin hoa nhí — con đường quê dưới chân núi", "category": "travel-diary",
        "look": ("Hair: long black hair worn down, loose, falling past her shoulder blades in soft natural waves, no cap, no glasses. "
                 "Outfit: long cream-champagne satin slip maxi dress with a tiny pale floral print, thin spaghetti straps, soft cowl neckline, "
                 "flat beige sandals; she carries a pastel-pink insulated tumbler. "),
        "setting": ("Setting: a quiet narrow country road in southern Vietnam below a green mountain: worn asphalt with faded yellow centre dashes, "
                    "tall dry golden grass and green shrubs on both sides, a wooden utility pole with sagging wires, a few banana plants. "
                    "Warm late-afternoon sun from the side, a little haze on the mountain. "),
        "shots": [
            "She walks along the edge of the road towards the camera, tumbler in one hand, the satin hem moving with her step, looking at the mountain. Full body.",
            "She stands in the tall golden grass at the roadside, the grass up to her knees, turning her face towards the low sun, eyes half closed. Head to knees.",
            "Seen from behind and a little to the side, she walks away down the road, turning her head back with a gentle smile. Full body.",
            "She sips from the pink tumbler through the straw, looking sideways at something off camera. Waist up.",
            "She tucks her hair behind one ear as a breeze lifts the other side, standing by the wooden utility pole. Head to mid-thigh.",
            "She sits sideways on a low concrete roadside marker, the dress gathered neatly around her legs, tumbler on her knee, smiling softly at the camera. Full body.",
            "She picks a stem of wild grass and looks at it closely, head tilted, unposed. Waist up, slightly from the side.",
            "Wide shot from about 10 m: she stands small in the middle of the empty road with the mountain filling the background. Full body.",
            "Backlit by the low sun, flyaway hairs glowing, she looks down and smiles, mild lens flare from the phone camera. Head to waist.",
            "She walks out of frame, caught a little off-centre, one foot lifted, slightly soft focus as if the phone shot quickly. Full body.",
        ],
    },
    {
        "ep": "ep03-office-chic", "mau": ("mina-style-ep03-truoc.png", "mina-style-ep03-sau.png"),
        "album": "Blazer nâu ô liu — một ngày đi làm thanh lịch", "category": "street-fashion",
        "look": ("Hair: long straight black hair in a sleek high ponytail tied with a black hair tie, no cap, no glasses, light polished makeup. "
                 "Outfit: cropped tailored olive-brown blazer with notch lapels, sleeves pushed to just below the elbows, worn open; underneath a fitted "
                 "khaki-taupe knit midi pencil dress with a wide square neckline (fully covering), nude pointed-toe pumps. "),
        "setting": ("Setting: the bright, modern lobby and entrance of a new apartment sales gallery in a Vietnamese city: pale grey marble floor with soft "
                    "reflections, a ceiling of warm wooden slats with recessed spotlights, tall glass doors, a few potted plants, a reception desk without people. "
                    "Mixed light: daylight through the glass doors and warm spotlights. "),
        "shots": [
            "She walks across the marble lobby towards the camera, a slim folder under one arm, mid-stride, looking ahead. Full body.",
            "She stands by the tall glass doors, one hand on the metal handle, about to push it open, glancing back at the camera. Head to knees.",
            "She leans one hip lightly against the reception desk, reading something on her phone, a pen in her other hand. Head to mid-thigh.",
            "She pushes her blazer sleeve up a little higher while talking to someone off camera, natural half smile. Waist up.",
            "Seen three-quarters from behind as she walks towards the doors, ponytail swinging, face turned to the side in profile. Full body.",
            "She sits on a low lobby bench, legs crossed at the ankle, folder on her lap, looking out of the window. Full body, camera at her eye level.",
            "Outside the entrance on the pavement, she checks the time on her phone, a slightly busy street softly visible behind her (no readable signs). Head to knees.",
            "She holds a takeaway paper coffee cup with no logo in both hands, standing by a potted plant, smiling softly at the camera. Waist up.",
            "Her reflection is visible in the glass door as she adjusts the blazer lapel, the photo taken a little from the side. Head to waist.",
            "Wide shot of the lobby from a corner: she is walking through the light from the doors, small in the frame. Full body.",
        ],
    },
    {
        "ep": "ep04-blue-balcony", "mau": ("mina-style-ep04-truoc.png", "mina-style-ep04-sau.png"),
        "album": "Áo len xanh baby — ban công gió biển", "category": "weekend-lifestyle",
        "look": ("Hair: long glossy black hair worn down in big soft loose waves past her chest; pearl drop earrings; black rectangular sunglasses with "
                 "thick frames (worn on her face, pushed up on her head, or held in her hand as each shot says). "
                 "Outfit: fitted baby-blue long-sleeve knit top with a subtle tone-on-tone texture, round neckline, tucked into a high-waisted "
                 "silvery-white satin midi skirt, white strappy heels. "),
        "setting": ("Setting: an upper-floor balcony of a seaside resort town in southern Vietnam: a black iron railing with rounded arches at waist height, "
                    "a tiled floor, a small round café table with two chairs, below and behind a sandy plaza, palm trees and a strip of blue sea. "
                    "Bright midday sun with a sea breeze. "),
        "shots": [
            "She leans her forearms on the iron railing looking out at the sea, sunglasses on, the breeze blowing her hair to one side. Head to mid-thigh, from a little to the side.",
            "She turns from the railing towards the camera, sunglasses pushed up on her head, a soft smile. Head to knees.",
            "She sits at the small café table, one hand around a glass of iced coffee, sunglasses on the table, looking out at the view. Waist up.",
            "She holds the sunglasses in one hand and shades her eyes with the other against the sun, squinting slightly. Waist up.",
            "Seen three-quarters from behind at the railing, the satin skirt catching the light, her face turned in profile towards the sea. Full body.",
            "She walks along the balcony past the table, mid-stride, the skirt moving in the wind, sunglasses on. Full body.",
            "She tucks wind-blown hair behind her ear with a small laugh (mouth closed), sunglasses pushed up on her head. Head to waist.",
            "A slightly high angle from inside the doorway: she stands at the railing with the plaza and palms below, small in the frame. Full body.",
            "She sits sideways on the balcony chair, legs crossed, scrolling her phone, sunglasses on, unaware of the camera. Full body.",
            "She smooths the front of the satin skirt while looking down, mid-motion, slight motion blur on her hand. Head to knees.",
        ],
    },
    {
        "ep": "ep05-lotus-satin", "mau": ("mina-style-ep05-truoc.png", "mina-style-ep05-sau.png"),
        "album": "Váy satin vàng bơ — buổi sáng ở đầm sen", "category": "travel-diary",
        "look": ("Hair: glossy BLACK hair in a sleek chin-length bob with soft volume, tucked behind one ear (IGNORE the long hair in the SECOND and THIRD "
                 "references, the hair must be a chin-length bob). A thin gold chain necklace and a thin gold bangle. NO glasses, NO sunglasses. "
                 "Outfit: butter-yellow silk-satin slip dress with thin spaghetti straps and a soft draped V neckline that stays fully covering, "
                 "falling to mid-calf, nude flat sandals. "),
        "setting": ("Setting: a lotus pond in the Vietnamese countryside: a narrow red-earth path along the pond, a dense field of big round green lotus leaves, "
                    "a few pink lotus flowers, a tall leafy green tree, low bushes in the distance, clear pale-blue sky. Warm early-morning sun from the side. "),
        "shots": [
            "She walks along the red-earth path beside the lotus leaves, looking down at the pond, mid-stride. Full body.",
            "She stands among the lotus leaves at the edge of the path, face turned up towards the morning sun, eyes nearly closed. Head to mid-thigh.",
            "She bends slightly to touch a big lotus leaf with her fingertips, looking at the water drops on it. Head to knees, from the side.",
            "She holds a single pink lotus flower near her chest with both hands, looking at the camera with a gentle smile. Waist up.",
            "Seen three-quarters from behind, standing on the path, her face in profile looking out over the pond. Full body.",
            "She tucks her bob behind her ear, glancing sideways, the gold bangle catching the light. Head to waist.",
            "She sits on a low wooden stool at the edge of the pond, the dress falling around her legs, looking out over the leaves. Full body, camera at her eye level.",
            "Wide shot from about 10 m: she is small in the frame, the lotus field and the big tree around her. Full body.",
            "Backlit by the low sun, soft glow around her hair, she looks down and smiles to herself. Head to waist.",
            "She walks away down the path, half turning back with a small smile, slightly off-centre in the frame. Full body.",
        ],
    },
    {
        "ep": "ep06-lakeside-cream", "mau": ("mina-style-ep06-truoc.png", "mina-style-ep06-sau.png"),
        "album": "Váy len gân kem — hồ thông Đà Lạt", "category": "travel-diary",
        "look": ("Hair: long glossy BLACK hair worn down in big soft loose waves past her chest; light makeup with red lips; a thin gold chain necklace with a "
                 "small pendant and a thin gold bangle; black cat-eye sunglasses (worn, pushed up on her head, or held, as each shot says). "
                 "Outfit: cream-white ribbed-knit bodycon dress with thin spaghetti straps and a modest scoop neckline, hem just above the knee, "
                 "with fitted cream safety shorts (mid-thigh length, same colour as the dress) worn underneath, so when she sits or crouches "
                 "only the cream shorts show under the hem, never underwear or bare upper thigh; "
                 "tan suede ankle boots; a chunky cream knit cardigan carried over her forearm or worn over her shoulders, as each shot says. "),
        "setting": ("Setting: the shore of a still mountain lake in Da Lat, Vietnam: deep-blue water with mirror-like reflections, a far shore of tall dark-green "
                    "pine trees, a grassy bank with a few pine needles and small stones, cool clear air, clear sky. Soft afternoon sun. "),
        "shots": [
            "She walks along the grassy lake bank towards the camera, cardigan over her forearm, sunglasses on, the pines behind her. Full body.",
            "She stands at the water's edge looking across the lake, sunglasses pushed up on her head, the cardigan over her arm. Head to knees, three-quarter view.",
            "She pulls the chunky cardigan on over her shoulders against the cool breeze, mid-motion, smiling softly. Waist up.",
            "She sits on a large flat rock by the water, the cardigan around her shoulders, knees together, looking at the camera. Full body, camera at her eye level.",
            "Seen three-quarters from behind at the shore, her face in profile looking over the lake. Full body.",
            "She holds the cat-eye sunglasses by one arm near her lips, thinking, looking off to the side. Head to waist.",
            "She crouches to pick up a pine cone from the grass, looking at it, unaware of the camera. Full body, from the side.",
            "Wide shot from about 10 m: she stands small on the bank with the lake and the pine forest filling the frame. Full body.",
            "She fixes her hair in the breeze, sunglasses on, a little laugh with her mouth closed, slight motion blur. Head to waist.",
            "She walks away along the shore, cardigan over her shoulders, turning her head back with a small smile. Full body.",
        ],
    },
]


# Gen lại 1 lần (chủ dự án 2026-12-25 "gen lại đủ ảnh") các ảnh sát ranh giới Bible §03: lấy khe ngực/hông làm tâm khung.
# Cùng tên file, bản cũ chép sang ep0N-*/cu/. Chạy: python -X utf8 scripts/tao_anh_web.py lai  -> ghi thêm gen-anh-lai.csv
MODEST = ("MODEST FRAMING for a family-friendly website: the photo is centred on her face and the whole outfit, never on her chest or hips; "
          "the neckline drapes high so only her collarbones show, no cleavage; the camera is never placed behind her hips. ")
REDO = {
    "ep02-satin-mountain": {
        2: "She stands in the tall golden grass at the roadside, turned three-quarters to the camera, face towards the low sun, eyes half closed. Head to knees, about 3 m away.",
        4: "She walks slowly along the road sipping from the pink tumbler through the straw, looking sideways. Head to knees, about 3 m away.",
        7: "She stands side-on to the camera holding a stem of wild grass up near her face, looking at it. Head to knees, profile view.",
        9: "Backlit by the low sun, she stands on the road looking down with a smile, flyaway hairs glowing. Full body, about 4 m away.",
    },
    "ep03-office-chic": {
        2: "She stands by the tall glass doors, one hand on the metal handle, turned three-quarters TOWARDS the camera, looking at it with a small smile. Head to knees.",
        5: "She walks across the lobby seen from the side in profile, ponytail swinging, mid-stride. Full body, about 4 m away.",
    },
    "ep04-blue-balcony": {
        5: "She stands at the railing side-on to the camera, her face in profile towards the sea, sunglasses on. Full body, about 3 m away.",
    },
    "ep05-lotus-satin": {
        2: "She stands on the path among the lotus leaves, turned three-quarters, face up to the morning sun, eyes nearly closed. Head to knees, about 3 m away.",
        3: "She crouches on the path beside the pond, knees together, touching a lotus leaf, seen from the side. Full body.",
        4: "She holds a single pink lotus flower up near her cheek, smiling at the camera. Head to knees, about 3 m away.",
        5: "She walks along the path seen from the side in profile, looking out over the pond. Full body.",
        6: "She tucks her bob behind her ear, glancing sideways, standing three-quarters to the camera. Head to knees.",
        9: "Backlit by the low sun, she stands on the path looking down with a smile. Full body, about 4 m away.",
        10: "She walks along the path and half-turns so her face and front are in three-quarter view, a small smile. Full body.",
    },
    "ep06-lakeside-cream": {
        3: "She pulls the chunky cardigan on over her shoulders, mid-motion, the cardigan covering her upper body. Head to knees, about 3 m away.",
        5: "She stands at the shore side-on in profile, the cardigan worn over her shoulders, looking across the lake. Full body.",
        6: "She holds the cat-eye sunglasses by one arm near her chin, thinking, the cardigan worn over her shoulders. Head to knees.",
        9: "She fixes her hair in the breeze, sunglasses on, the cardigan over her shoulders. Head to knees, about 3 m away.",
        10: "She walks along the shore, cardigan over her shoulders, half-turning to the camera in a three-quarter front view with a small smile. Full body.",
    },
}


def build_prompt(e, desc, modest=False):
    return ("Photorealistic vertical 4:5 photo of a real moment. " + FACE + BODY + e["look"] + e["setting"]
            + "SHOT: " + desc + " Camera held by hand at about her eye level (never a low angle looking up at her). "
            + (MODEST if modest else "") + NATURAL + NEG)


def main_lai():
    for e in EPISODES:
        redo = REDO.get(e["ep"])
        if not redo:
            continue
        folder = os.path.join(OUT_ROOT, e["ep"])
        os.makedirs(os.path.join(folder, "cu"), exist_ok=True)
        refs = ";".join(["mina-mat-chuan.png", *e["mau"]])
        rows = []
        for n, desc in redo.items():
            name = f"{e['ep'][:4]}-{n:02d}.png"
            old = os.path.join(folder, "anh", name)
            backup = os.path.join(folder, "cu", name.replace(".png", "-v1.png"))
            if os.path.exists(old) and not os.path.exists(backup):
                shutil.copy2(old, backup)
            rows.append([n, name, RATIO, refs, build_prompt(e, desc, modest=True)])
        with open(os.path.join(folder, "gen-anh-lai.csv"), "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
            w.writerows(rows)
        print(f"{e['ep']}: gen lại {len(rows)} ảnh")


def main():
    for e in EPISODES:
        folder = os.path.join(OUT_ROOT, e["ep"])
        anh = os.path.join(folder, "anh")
        os.makedirs(anh, exist_ok=True)
        shutil.copy2(MAT, os.path.join(anh, "mina-mat-chuan.png"))
        for m in e["mau"]:
            shutil.copy2(os.path.join(MAU, m), os.path.join(anh, m))
        refs = ";".join(["mina-mat-chuan.png", *e["mau"]])
        rows = []
        for i, desc in enumerate(e["shots"], 1):
            prompt = ("Photorealistic vertical 4:5 photo of a real moment. " + FACE + BODY + e["look"] + e["setting"]
                      + "SHOT: " + desc + " Camera held by hand at about her eye level (never a low angle looking up at her). "
                      + NATURAL + NEG)
            rows.append([i, f"{e['ep'][:4]}-{i:02d}.png", RATIO, refs, prompt])
        with open(os.path.join(folder, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
            w.writerows(rows)
        print(f"{e['ep']}: {len(rows)} ảnh · album \"{e['album']}\" ({e['category']})")


if __name__ == "__main__":
    import sys
    main_lai() if sys.argv[1:] == ["lai"] else main()
