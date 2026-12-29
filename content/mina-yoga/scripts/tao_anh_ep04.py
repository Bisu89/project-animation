# EP04 Forearm Stand Split (reel fb-07 -> goc/yoga-goc-04.mp4, 14,6 s, chong cang tay -> mo chan xoac tren dau). Do A = bra ong kem + biker den (dung lai EP02, models/anh/mina-yoga-cream-*).
# Chi gen khung dau d1 (ep04-forearm-split/gen-anh.csv). Mat mau mina-mat-ep04.png = ban sao mina-mat-ep02 (cung bo do, cung toc bui cao).
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep04-forearm-split")
os.makedirs(os.path.join(E, "anh"), exist_ok=True)

DO = ("NOT the bandeau top of the reference photos: for this pose she wears a skin-tight soft warm CREAM ribbed sleeveless TANK TOP with a modest scoop neck, "
      "fully covering her full bust and her whole stomach, TUCKED INTO high-waisted BLACK biker shorts ending mid-thigh, hugging her hips and glutes, "
      "so NO bare skin shows between the top and the shorts; the skin-tight top stays tucked and smooth even upside down, it never falls or rides up; "
      "thick, soft, matte, fully opaque fabric (not see-through, not shiny). Barefoot. ")
ROOM = ("Setting: a real bright apartment living room: behind her a tall white-framed glass balcony door and big windows with blue sky and green trees outside, "
        "a trailing ivy plant hanging beside the door, a black ladder bookshelf with books and small plants on the left, a low white cabinet; "
        "a soft pink yoga mat on light oak wooden floorboards, warm afternoon sunlight streaming in at a slant and casting long bright window-shaped patches and shadows across the mat. "
        "Plain clear window glass, no stained glass, no pictures, no pets, no brand names or logos, nobody else. ")
K1 = ("Photorealistic vertical 9:16 photo. The woman is EXACTLY the woman in the FIRST, SECOND and THIRD reference photos: same face (FIRST reference), black hair in a neat high bun, "
      "same dramatic hourglass body: very large full round bust with tasteful covered cleavage, a slim toned waist, very wide hips and very full round lifted glutes; upside down her torso is one straight, long, smooth line from her shoulders to her hips like an athletic gymnast: core engaged, stomach flat and firm (hollow body), the front of her body a straight even line with no belly bulge. "
      "her outfit: " + DO +
      "Use the FOURTH reference ONLY for the body pose, her position in the frame and the camera angle, not for the face, body, clothes, room or any text. "
      "Pose: an advanced yoga FOREARM STAND (pincha mayurasana) seen from her SIDE at a three-quarter angle exactly like the FOURTH reference (NOT from the front): her chest faces the left of the frame and her back the right, so her legs can split forward and back across the frame; both forearms flat and parallel on the mat shoulder-width apart, palms flat, "
      "fingers spread, elbows under her shoulders; her body is fully upside down and perfectly straight and vertical, legs together and straight, pointing up to the ceiling, toes pointed; "
      "her head is lifted slightly off the mat between her forearms, her face turned toward the camera, calm focused closed-mouth smile. Strong, balanced and steady. A wholesome fitness photo. " + ROOM +
      "Camera: a phone standing on the floor about 3 metres away at knee height, level, fixed. Composition: her whole body in frame, her pointed toes at about 22% of the frame height, "
      "her forearms on the mat at about 78%, slightly right of centre, with clear space on the LEFT and RIGHT of her legs for opening the legs into a split; the windows fill the upper part. "
      "Look: real smartphone footage, warm natural sunlight, slight sensor grain, nothing glossy or CGI. "
      "Only one person, exactly two arms and two legs, no text, no logos, no watermark. Hands and feet anatomically correct. Real photo, natural skin texture.")
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "ep04-khung-d1.png", "9:16", "mina-mat-ep04.png;mina-yoga-cream-truoc.png;mina-yoga-cream-sau.png;the-mau-0s.png", K1])
print("ok")
