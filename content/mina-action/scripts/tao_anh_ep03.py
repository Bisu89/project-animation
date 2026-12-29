# Mina Action EP03 "Bottle Kick" (reel fb-198 -> goc/action-goc-04.mp4, 13,7 s): hai huoc: ngam da thap 3 chai nuoc tren tu go cao, da trung canh tu -> dau chan, nhay lo co.
# Do giu nguyen EP01/EP02 (croptop ong hong + short Muay Thai den). 1 khung dau.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep03-bottle-kick")
C = "pinkmt"
OUTFIT = ("a soft pink STRAPLESS bandeau crop top with no straps and no sleeves, bare shoulders and arms, fitted and firmly supportive, ending just below her ribs, "
          "thick matte fully opaque fabric that stays firmly in place and never slips; black Muay Thai shorts with white trim and a white waistband, mid-thigh "
          "length, matte and fully opaque; bare feet, no shoes, no socks, no gloves, no hand wraps, no glasses. ")
BASE = ("Photorealistic vertical 9:16 photo. The woman has EXACTLY the face of the FIRST reference photo (close-up) and the hair, body and outfit of the SECOND and "
        "THIRD reference photos: high black ponytail, curvy hourglass body (large full bust, very small waist, wide hips, strong shapely legs), " + OUTFIT)
YARD = ("Setting: a rustic countryside back garden by day: huge green banana leaves filling the background, a rusty pipe trellis and wire fence, tall grass, patchy dirt and "
        "grass ground, bright sky between the leaves. Nobody else. No brand names, labels, logos or readable text anywhere. ")
PROPS = ("PROPS (very important): in the left foreground stands ONE old TALL WOODEN CABINET, a solid box as high as the middle of her thigh, brown wood sides, worn chipped "
         "top. On its top, close to the edge nearest her, exactly THREE clear plastic water bottles full of water, without labels, are STACKED vertically one on top "
         "of another into one straight tower; the top of the tower is slightly higher than her head. ")
LOOK = ("Look: real smartphone footage from a fixed phone about three metres away at chest height, bright natural daylight, slight grain, nothing glossy or CGI. "
        "Vertical 9:16. Only one person, no text, no logos, no watermark. Two arms, two legs, hands with five fingers. Natural skin texture. ")
REF4 = f"mina-mat-chuan.png;mina-action-{C}-truoc.png;mina-action-{C}-sau.png;the-mau-d1.png"
K1 = (BASE + "Use the FOURTH reference ONLY for the pose, the wooden cabinet, the stacked bottle tower, the garden and the camera angle, NOT for the face, hair, clothes, "
      "gloves or any text. Pose: she stands just behind and to the right of the cabinet, facing the camera, balanced on one leg, the other knee lifted to waist height "
      "with the shin hanging outward to the right, loading a kick aimed at the bottle tower; bare fists up in a Muay Thai guard, an over-serious, super confident "
      "expression, eyes at the camera, face clearly visible and NOT covered by the bottles. " + PROPS +
      "Frame slightly wider than the fourth reference: her whole body down to the standing foot and the whole cabinet down to the ground are visible. " + YARD + LOOK)
with open(os.path.join(E, "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "ep03-khung-d1.png", "9:16", REF4, K1])
print("ok")
