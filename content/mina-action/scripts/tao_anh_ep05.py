# Mina Action EP05 "Wait for the Last Kick" (reel fb-224 -> goc/action-goc-06.mp4, 11,5 s): pho ky thuat da, phong toi, may thap.
# Do: croptop ong DEN khong day + quan LUA DEN mong, ONG SUONG RONG gau ho, KHONG bo co chan, vai duc (chu du an doi 2026-12-29), chan tran. 3 khung dau.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, "..", "models"); E = os.path.join(D, "..", "ep05-last-kick")
C = "blacksilk"
OUTFIT = ("a plain BLACK STRAPLESS bandeau crop top with no straps and no sleeves, bare shoulders and arms, straight neckline well above any cleavage, fitted and firmly supportive "
          "like a sports bandeau, ending just below her ribs, thick matte fully opaque fabric that stays firmly in place; long loose wide-leg trousers of THIN LIGHTWEIGHT "
          "BLACK SILK, high soft waistband, no pockets, full length, very WIDE STRAIGHT PALAZZO LEGS that hang loose and flare open from hip to hem, OPEN wide hems like a long skirt falling over the tops of her feet, absolutely NO cuffs, NO elastic, NO gathering at the ankles, not harem or balloon trousers, fine fluid drape with a gentle satin sheen, light enough to ripple and float with "
          "every kick, yet lined and fully opaque (no skin, legs or underwear showing through), no logo; bare feet, no gloves, no hand wraps, no belt, no glasses. ")
def ghi(p, rows):
    with open(p, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(rows)
DO = ("Photorealistic vertical 9:16 full-body character reference photo on a clean plain light-grey studio backdrop, soft even light. Recreate the SECOND reference photo exactly: same "
      "adult woman, same face as the FIRST reference (close-up), same hair, body, pose and camera; change ONLY her clothes. New outfit: " + OUTFIT +
      "Athletic, tasteful, fully clothed. Whole body from head to bare feet in frame. Real photo, no text, no logos, no watermark.")
ghi(os.path.join(M, "gen-anh-blacksilk.csv"), [[i, f"mina-action-{C}-{g}.png", "9:16", f"mina-mat-chuan.png;mina-action-whitemt-{g}.png", DO] for i, g in ((1, "truoc"), (2, "sau"))])
BASE = ("Photorealistic vertical 9:16 photo. The adult woman has EXACTLY the face of the FIRST reference photo (close-up) and the hair, body and outfit of the SECOND and THIRD "
        "reference photos: high black ponytail, curvy hourglass body, " + OUTFIT)
HALL = ("Setting: a dark moody martial-arts training hall at night: black ceiling with thin beams, three big round softly glowing white disc lamps hanging at different heights, plain dark "
        "grey walls with a warm strip of light along the lower wall, dark blue mat floor, one tall free-standing black punching bag on a round base at the right side of the frame. "
        "Nobody else. No brand names, logos, numbers, posters or readable text on anything. ")
LOOK = ("Camera: a phone standing low near the mat about four metres away, tilted up only slightly, so she looks tall and powerful; whole body including feet and raised foot in frame with "
        "space above, her face clearly visible and evenly lit. Look: real cinematic smartphone footage, soft key light on her face and body, deep dark background, slight grain, nothing "
        "glossy or CGI. Only one person, no text, no watermark. Exactly two arms and two legs, hands with five fingers. Natural skin texture. ")
SAME = "The LAST reference photo shows the SAME hall and camera: keep the same disc lamps, walls, blue mat and the same single black free-standing bag on the right. "
R = f"mina-mat-chuan.png;mina-action-{C}-truoc.png;mina-action-{C}-sau.png"
K = ["Pose: she stands in the left-centre of the frame, body side-on, her head turned to the camera, balanced on her left leg; her right leg is raised sideways in a slow controlled side "
     "kick at waist height, knee straight, foot pointed toward the right; arms relaxed in a loose guard; calm, cool, confident look. ",
     "Pose: she stands in the left-centre of the frame one kick-length from the black bag, body turned three-quarters toward it; left leg supporting, right leg extended high in a clean side "
     "kick, the foot just touching the upper part of the bag at her own head height, torso leaning back, fists in guard; her face turned to the camera, focused. ",
     "Pose: she stands in the centre of the frame in a loose sideways fighting stance, knees bent and loaded, weight low, arms wound back to one side, just about to launch into a jumping "
     "spinning kick; ponytail swinging; intense focused look toward the camera. "]
# Khung goc (dang + phong) gen lan 1 voi quan tui hop (cargo) -> lua nau = ep05-nau-d*.png -> lua den bo co chan = ep05-bo-d*.png -> ong suong; chi thay quan.
SUA = ("Edit the LAST reference photo: keep exactly the same woman, face, hair, pose, black top, hall, lamps, bag, camera and framing; change ONLY her trousers. New outfit: " + OUTFIT +
       "The silk hangs and folds naturally for this pose, the fabric of the raised or moving leg falling in soft light folds. The trousers in the last photo have cuffed ankles: remove the cuffs completely and make both legs wide, straight and open at the hem; on a raised leg the wide open hem hangs down loosely from the lower shin like flowing fabric, bare ankle and foot visible. A soft cool rim light and gentle satin highlights along the folds keep them clearly separated from the dark background. Her face stays exactly the face of the FIRST reference photo. "
       "Photorealistic vertical 9:16 photo, tasteful, fully clothed, no text, no logos, no watermark.")
ghi(os.path.join(E, "gen-anh.csv"), [[i, f"ep05-khung-d{i}.png", "9:16", R + f";ep05-bo-d{i}.png", SUA] for i in (1, 2, 3)])
print("ok")
