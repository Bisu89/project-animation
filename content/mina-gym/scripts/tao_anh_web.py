# Album ảnh cho web The Mina World từ Mina Gym EP01–06 — mỗi tập 10 ảnh, cùng bộ đồ + cùng bối cảnh của tập, như bạn tập chụp
# bằng điện thoại giữa buổi tập. Chủ dự án 2026-12-25: "render cả các ảnh gym" (sau album Style, cùng cách làm).
#
#   python -X utf8 scripts/tao_anh_web.py   -> anh-web/ep0N-*/gen-anh.csv + ảnh tham chiếu trong anh-web/ep0N-*/anh/
#   python <muse-auto>/gpt_anh.py --csv anh-web/ep01-home-glute/gen-anh.csv
#
# Web theo Product Bible §03/§06 (không gợi dục): đồ tập dễ chạm ranh giới hơn Style, nên MỌI ảnh dùng khung kín đáo, chỉ chọn
# động tác "lành" (tạ tay, đẩy vai, chèo nhìn nghiêng, giãn cơ đứng, nghỉ), KHÔNG squat/đẩy hông/gập hông quay lưng, không máy dạng chân,
# không chụp từ sau lưng.
import csv, os, shutil

D = os.path.dirname(os.path.abspath(__file__))
GYM = os.path.join(D, "..")
OUT_ROOT = os.path.join(GYM, "anh-web")
MAT = os.path.join(GYM, "..", "mina-chung", "anh", "mina-mat-chuan.png")
MAU = os.path.join(GYM, "models", "anh")

FACE = ("The young East Asian woman is EXACTLY the woman in the FIRST reference photo (the close-up): same face, same dark brown almond eyes, "
        "same natural brows, same nose, same soft lips, slim V-shaped jawline (never rounder), small stud earrings, light makeup. ")
BODY = ("Her body and outfit are exactly as in the SECOND and THIRD reference photos (same curvy hourglass figure and proportions, same clothes, "
        "same colours and fabrics); use those two photos ONLY for body, clothes and accessories, never copy their grey studio backdrop, "
        "their stiff catalogue pose or their smooth retouched look. All fabrics thick, matte and fully opaque, not see-through, not shiny. ")
MODEST = ("MODEST FRAMING for a family-friendly fitness website: the photo is centred on her face, her activity and the whole outfit, never on "
          "her chest, hips or glutes; no cleavage; the camera is never behind her and never low looking up; no squats, hip thrusts, "
          "bent-over poses facing away, or spread-leg poses. ")
NATURAL = ("LOOK: an unedited candid photo a gym friend took on an iPhone mid-session, not a professional shoot and not an ad. "
           "Real, slightly uneven gym or room lighting, true-to-life slightly muted colours, a touch of sensor noise, phone-camera depth of "
           "field, framing a little imperfect. Real skin with pores and a light natural sheen of sweat on her forehead, a few loose flyaway "
           "hairs, natural creases in the fabric, scuffed real equipment and floors, everyday clutter (a water bottle, a towel, a phone). "
           "She is caught mid-moment, relaxed and focused or softly smiling with her mouth closed, never a big open laugh. ")
NEG = ("AVOID: beauty filter, airbrushed or plastic skin, glowing skin, HDR, oversaturated colours, perfect symmetry, a fitness-ad pose, "
       "a CGI or 3D-render look, extra people, text, logos, gym names, brand names, watermark. Equipment solid and single: dumbbells, "
       "plates and bars never bend, merge, duplicate or pass through her body. Hands anatomically correct with five fingers. "
       "Only one person in the photo.")
RATIO = "4:5"
HAIR = "Hair: long straight black hair in a high ponytail with a grey scrunchie. "

EPISODES = [
    {
        "ep": "ep01-home-glute", "mau": ("mina-gym-mau-truoc.png", "mina-gym-mau-sau.png"),
        "album": "Buổi tập sáng ở nhà — set trắng", "category": "morning-workout",
        "look": HAIR + ("Outfit: a matching WHITE workout set: fitted long-sleeve crop top and high-waisted white biker shorts, white ankle socks, "
                        "white high-top canvas sneakers. "),
        "setting": ("Setting: an ordinary Vietnamese apartment living room in the morning (not a luxury flat, no skyline): beige walls with a light "
                    "switch and a socket, a slightly off-centre framed print, an old fabric sofa with a folded blanket, a laundry basket in the corner, "
                    "a lightly scratched wooden floor, a dark-green yoga mat, a moss-green fabric pouf, a looped pink resistance band. "
                    "Uneven morning light from one window. "),
        "shots": [
            "She stands on the mat holding the pink resistance band stretched between her hands at chest height, arms forward, looking at the camera. Head to knees, from the front.",
            "She sits on the sofa arm tying the lace of her white sneaker, looking down. Full body, from the front-side.",
            "She stands doing a standing side stretch, one arm reaching over her head, eyes closed. Full body, from the front.",
            "She drinks from a clear water bottle, the other hand on her waist, standing by the window. Head to knees.",
            "She steps forward into a shallow front lunge on the mat, hands on her hips, facing the camera, focused. Full body, from the front.",
            "She sits cross-legged on the mat checking a workout video on her phone, smiling softly. Full body, camera at her eye level.",
            "She wipes her forehead with a small towel, standing by the sofa, catching her breath. Head to knees.",
            "She sits on the green pouf, elbows on her knees, resting and looking out of the window, side view. Full body.",
            "She rolls up the yoga mat on the floor, kneeling upright, smiling at the camera. Full body, from the front.",
            "Wide shot of the living room from the doorway: she stands on the mat stretching her arms up, small in the frame. Full body.",
        ],
    },
    {
        "ep": "ep02-back-day", "mau": ("mina-gym-bra-truoc.png", "mina-gym-bra-sau.png"),
        "album": "Ngày tập lưng — phòng gym vách kính", "category": "gym-life",
        "look": HAIR + ("Outfit: a loose oversized BLACK cotton T-shirt worn over a white sports bra (the T-shirt ALWAYS on and covering her upper body), "
                        "very wide-leg light pink trousers with small black polka dots, white sneakers. "),
        "setting": ("Setting: a real modern commercial gym on a sunny afternoon: a floor-to-ceiling glass wall with trees outside, a row of rowing "
                    "machines and cable stations, black rubber floor, a dumbbell rack, ordinary ceiling lights. No gym name or logos. "),
        "shots": [
            "She sits on a rowing machine seen from the side, mid-pull, back straight, elbows back, looking ahead. Full body, side view.",
            "She stands at a cable station pulling a rope handle towards her face, seen from the front-side, focused. Head to knees.",
            "She sits at a lat pulldown machine, seen from the front, pulling the bar down to her upper chest. Full body.",
            "She drinks from a big shaker bottle by the glass wall, sunlight on her face. Head to knees.",
            "She sits on a bench resting, a towel over her shoulders, scrolling her phone, smiling. Full body, from the front.",
            "She picks a pair of dumbbells from the rack, looking at the weights, seen from the side. Head to knees.",
            "She does a one-arm dumbbell row with one knee on a flat bench, seen from the SIDE, back flat, looking down. Full body.",
            "She stands by the glass wall stretching her arms overhead, facing the camera, eyes half closed. Head to knees.",
            "She laughs softly with her mouth closed while fixing her ponytail, mid-motion. Waist up, the T-shirt covering her.",
            "Wide shot across the gym floor: she walks between the machines with a water bottle, small in the frame. Full body.",
        ],
    },
    {
        "ep": "ep03-smith-squat", "mau": ("mina-gym-maroon-truoc.png", "mina-gym-maroon-sau.png"),
        "album": "Buổi tối ở phòng gym lớn — set đỏ mận", "category": "gym-life",
        "look": HAIR + ("Outfit: a one-piece DEEP MAROON long-sleeve workout romper ending as snug shorts at the upper thigh, white crew socks to "
                        "mid-calf, white sneakers. "),
        "setting": ("Setting: a big busy real commercial gym in the evening (but no other people in frame): black Smith machines with yellow safety "
                    "stops, dark rubber floor with red rubber strips, rows of fluorescent ceiling lights, a mirror wall, dumbbell racks. No logos. "),
        "shots": [
            "She stands in front of the Smith machine loading a plate onto the bar, seen from the side, focused. Full body.",
            "She does standing dumbbell bicep curls facing the camera, elbows tucked, concentrating. Head to knees.",
            "She does a seated dumbbell shoulder press on an upright bench, facing the camera. Full body.",
            "She leans on the Smith machine frame resting, drinking water, looking at the camera with a small smile. Head to knees.",
            "She stands at the mirror wall fixing her ponytail, seen from the front-side. Waist up.",
            "She sits on a flat bench writing in a small notebook, a towel beside her. Full body, from the front.",
            "She walks across the gym floor carrying two dumbbells at her sides, looking ahead. Full body, from the front.",
            "She does a side plank on a mat, seen from the front so her face shows, steady and focused. Full body.",
            "She wipes her face with a towel after a set, standing by the rack. Head to knees.",
            "Wide shot down the row of Smith machines under the fluorescent lights: she stands at the end, small in the frame. Full body.",
        ],
    },
    {
        "ep": "ep04-hip-abduction", "mau": ("mina-gym-green-truoc.png", "mina-gym-green-sau.png"),
        "album": "Gym buổi sáng nắng — áo kem, legging xanh rêu", "category": "gym-life",
        "look": HAIR + ("Outfit: a fitted CREAM long-sleeve top in thick ribbed fabric and high-waisted DARK FOREST-GREEN full-length leggings, "
                        "white sneakers. "),
        "setting": ("Setting: a bright real gym on a sunny morning: big glass doors looking out at a car park, white-framed machines with black pads, "
                    "a rubber floor, a few plants, morning sun making long patches of light. No logos. "),
        "shots": [
            "She walks in through the glass doors with a gym bag on her shoulder, smiling softly. Full body, from the front.",
            "She does a seated cable row seen from the side, back straight, pulling the handle to her waist. Full body, side view.",
            "She stands doing an overhead triceps stretch, one elbow bent behind her head, facing the camera. Head to knees.",
            "She sits on a machine seat between sets, drinking from a water bottle, sunlight on her face. Full body.",
            "She does a standing dumbbell lateral raise facing the camera, arms out to shoulder height. Head to knees.",
            "She checks her phone timer, standing in a patch of morning sun. Waist up.",
            "She does a chest press on a machine, seen from the front-side, focused. Full body.",
            "She stretches her quad standing on one leg, holding a machine frame for balance, facing the camera. Full body.",
            "She smiles at the camera while tightening her scrunchie. Waist up.",
            "Wide shot from the doorway: she stands among the white machines in the morning light, small in the frame. Full body.",
        ],
    },
    {
        "ep": "ep05-legs-no-machine", "mau": ("mina-gym-black-truoc.png", "mina-gym-black-sau.png"),
        "album": "Studio cửa kính — set đen, tạ tay", "category": "gym-life",
        "look": HAIR + ("Outfit: a BLACK cropped long-sleeve zip-up workout jacket zipped up to the collarbone and high-waisted BLACK biker shorts, "
                        "black sneakers. "),
        "setting": ("Setting: a real boutique fitness studio by day: a huge black-framed window looking out at red-brick apartment buildings, a "
                    "pink-violet tint on part of the glass, a light wooden floor, black hex dumbbells, a blue fabric mini loop band. No logos. "),
        "shots": [
            "She holds a black hex dumbbell at her chest with both hands, standing tall by the window, looking at the camera. Head to knees.",
            "She does dumbbell hammer curls facing the camera, focused. Head to knees.",
            "She steps sideways with the blue mini band around her legs above the knees, facing the camera, small steps. Full body, from the front.",
            "She sits on the wooden floor by the window, knees bent, drinking water, looking outside. Full body, side view.",
            "She does a standing dumbbell overhead press facing the camera. Full body.",
            "She zips her jacket up to the collar, glancing at the camera. Waist up.",
            "She does a forward lunge holding dumbbells at her sides, seen from the SIDE, torso upright. Full body.",
            "She stands at the window in the pink-violet light, stretching her arms across her chest, eyes closed. Head to knees.",
            "She puts the dumbbells back on the rack, smiling to herself. Head to knees, from the front-side.",
            "Wide shot of the studio: she stands by the big window with the brick buildings outside, small in the frame. Full body.",
        ],
    },
    {
        "ep": "ep06-mobility-barbell", "mau": ("mina-gym-blue-truoc.png", "mina-gym-blue-sau.png"),
        "album": "Gym nhà kho — đồ nỉ xanh xám", "category": "gym-life",
        "look": ("Hair: long black hair in a loose messy bun with a black claw clip. Outfit: a cosy fleece set: a cropped long-sleeve crewneck "
                 "sweatshirt in pale dusty blue with a faded white abstract print, high-waisted light heather-grey wide-leg sweatpants, white ankle "
                 "socks, white low-top sneakers. "),
        "setting": ("Setting: a converted warehouse gym with a high ceiling, exposed beams and hanging industrial lights, a big blue-and-pink "
                    "abstract mural on one wall (no letters), black rubber mats, a barbell with two plates, a squat rack, a few kettlebells. No logos. "),
        "shots": [
            "She stands holding an empty barbell across her front shoulders (front rack), facing the camera, calm. Full body, from the front.",
            "She sits on a plyo box drinking from a water bottle, the mural behind her. Full body.",
            "She holds a kettlebell by the handle at her chest, standing, smiling softly at the camera. Head to knees.",
            "She stretches her arms up overhead holding a broomstick-style PVC pipe, facing the camera. Full body.",
            "She adjusts her claw clip, standing by the squat rack. Waist up.",
            "She sits on the mat in a seated forward stretch reaching towards her toes, seen from the side, face visible. Full body.",
            "She walks across the mats carrying a weight plate in both hands at her waist, looking ahead. Full body, from the front.",
            "She leans against the squat rack scrolling her phone between sets. Head to knees.",
            "She does a standing hip-flexor stretch with hands on her hips, facing the camera, upright. Full body.",
            "Wide shot of the warehouse gym: she stands in front of the big mural, small in the frame under the high ceiling. Full body.",
        ],
    },
]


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
                      + "SHOT: " + desc + " Camera held by hand at about her eye level. " + MODEST + NATURAL + NEG)
            rows.append([i, f"gym{e['ep'][2:4]}-{i:02d}.png", RATIO, refs, prompt])
        with open(os.path.join(folder, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
            w.writerows(rows)
        print(f"{e['ep']}: {len(rows)} ảnh · album \"{e['album']}\" ({e['category']})")


if __name__ == "__main__":
    main()
