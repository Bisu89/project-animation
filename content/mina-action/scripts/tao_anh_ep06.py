# Mina Action EP06 "He said girls can't kick" (reel fb-174 -> goc/action-goc-07.mp4, 13,8 s): taekwondo da lien hoan vao hinh nom.
# Do: y EP05 (croptop ong den + quan lua den ong suong rong gau ho). Phong sang, KHONG guong (Muse de lam ra nguoi thu hai). 3 khung.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep06-he-said"); C = "blacksilk"
OUTFIT = ("a plain BLACK STRAPLESS bandeau crop top with no straps and no sleeves, fitted and firmly supportive, ending just below her ribs, thick matte opaque fabric that stays firmly in "
          "place; long BLACK SILK trousers with very wide straight open palazzo legs, high soft waistband, open hems over the tops of her feet, NO cuffs, thin, light and flowing with a soft "
          "satin sheen but fully opaque, always two separate legs; bare feet, no gloves, no belt, no glasses. ")
BASE = ("Photorealistic vertical 9:16 photo. The adult woman has EXACTLY the face of the FIRST reference photo (close-up) and the hair, body and outfit of the SECOND and THIRD "
        "reference photos: high black ponytail, curvy hourglass body, " + OUTFIT)
DOJO = ("Setting: a bright clean taekwondo training hall: plain teal-blue walls, white ceiling with bright lights, interlocking foam mat floor in sky blue with a wide pink border along the back, "
        "a low wooden bench at the back. No mirrors, no flags, no posters, no trophies, nobody else, no text, numbers or logos anywhere. ")
NOM = ("PROP at the right side of the frame: ONE free-standing training dummy: a plain matte GREY RUBBER male torso with a smooth egg-shaped head that has NO face (no eyes, no nose, no mouth, no "
       "hair), no arms, no legs, no clothes, mounted on a black post above a big round black water-filled base. Obviously a rubber gym object, its head at her own head height. ")
LOOK = ("Camera: a phone on a tripod about four metres away at hip height, looking straight ahead; her whole body from head to feet, the raised foot, and the whole dummy down to its base are in "
        "frame with space around; her face clearly visible. Look: real smartphone footage, bright even light, slight grain, nothing glossy or CGI. Only one person, no text, no watermark. "
        "Exactly two arms and two legs, hands with five fingers. Natural skin texture. ")
SAME = "Keep her size in the frame and the empty space around her as in the last photo. The LAST reference photo shows the SAME hall, camera and dummy: keep the same walls, mats, bench and the same single faceless grey rubber dummy on the right. "
R = f"mina-mat-chuan.png;mina-action-{C}-truoc.png;mina-action-{C}-sau.png"
K = ["Pose: she stands in the left-centre of the frame one kick-length from the dummy in a light sideways taekwondo stance, front knee lifted to waist height, about to kick, fists up in a loose "
     "guard; her head turned to the camera with one eyebrow slightly raised, cocky playful half-smile. ",
     "Pose: she stands in the left-centre of the frame, balanced on her left leg, right leg extended in a fast roundhouse kick, the top of her foot landing on the side of the dummy's chest, silk "
     "trouser leg flaring open and hanging down from her shin; the dummy tilts slightly away; fists in guard, face three-quarters to the camera, focused and lively. ",
     "Pose: she stands in the left-centre of the frame in a low loaded fighting stance facing the dummy, knees bent, weight on the back leg, both fists up, ponytail swinging, the dummy upright and "
     "untouched one kick-length away; her eyes locked on the dummy's head, face three-quarters to the camera, determined with a hint of a smile. "]
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    # d1 lan 1 (ep06-goc-d1.png) khung chat -> gui lai lam anh cuoi, lui may
    LUI = ("Recreate the LAST reference photo exactly (same woman, face, expression, pose, outfit, hall and dummy) but with the camera moved BACK: she is smaller, about 62 percent of the frame "
           "height, with clear empty space above her head, below her feet and at both sides; the whole dummy and its base fully inside the frame. ")
    w.writerow([1, "ep06-khung-d1.png", "9:16", R + ";ep06-goc-d1.png", LUI + BASE + K[0] + DOJO + NOM + LOOK])
    w.writerows([[i + 1, f"ep06-khung-d{i+1}.png", "9:16", R + ("" if i == 0 else ";ep06-khung-d1.png"), BASE + k + ("" if i == 0 else SAME) + DOJO + NOM + LOOK] for i, k in enumerate(K) if i])
print("ok")
