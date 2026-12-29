# Mina Mix EP01 — áo khoác đen kiểu quân phục, 1 hook + 4 look. Ảnh mẫu áo = nguồn duy nhất cho mọi khung.
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, "..")
FACE = ("The young East Asian adult woman is EXACTLY the woman in the FIRST reference photo (close-up): same face, dark brown almond eyes, natural brows, soft lips, "
        "slim V-shaped jawline, small stud earrings, light makeup, natural realistic skin with fine pores. ")
BODY = ("Body proportions like the woman in the SECOND reference: hourglass figure, full bust, small waist, wide hips, shapely legs, about 166 cm. ")
JACKET = ("a CROPPED BLACK MILITARY-STYLE JACKET: thick matte black wool, short stand collar, buttoned shoulder tabs, long sleeves, two straight vertical rows of "
          "FIVE round antique GOLD buttons each, hem ending exactly at the waist. ")
TAIL = "Hands anatomically correct with five fingers. Real photo, natural colours, nothing glossy or CGI, no text, no logos, no brand names, no watermark."
ROOM = ("Setting: a small bright bedroom corner: plain warm-white plaster wall, light oak wooden floor, one slim black clothes rail with a few neutral garments at the far left edge, "
        "nothing else. Soft even daylight from the front. Camera: a phone on a tripod at her chest height about three metres away, straight-on, her WHOLE BODY from head to shoes "
        "in frame, centred, clear space above her head and on both sides. Vertical 9:16 smartphone photo, slight grain. Only one person. ")
m = [[1, "mina-mix-ep01-ao.png", "9:16", "mina-mat-chuan.png;mina-dang-chuan-truoc.png",
      "Photorealistic vertical 9:16 full-body fashion reference photo, plain light-grey studio backdrop, soft even light, camera at eye level, straight-on FRONT view, whole body in frame. "
      + FACE + "Glossy BLACK hair in a low loose bun with two soft face-framing strands, no hat, no glasses. " + BODY + "IGNORE the dress of the SECOND reference. "
      "Outfit: " + JACKET + "Worn open over a plain white square-neck ribbed top tucked into high-waisted white wide-leg trousers with a slim black belt, black pointed heels. "
      "Thick opaque fabrics. One hand on her hip, soft closed-mouth smile; both rows of buttons clearly visible. " + TAIL]]
h = [[1, "khung-hook.png", "9:16", "mina-mat-chuan.png;mina-mix-ep01-ao.png",
      "Photorealistic vertical 9:16 photo. " + FACE + BODY + "She wears the SAME jacket as in the SECOND reference photo, copied exactly: " + JACKET +
      "Use the SECOND reference only for the jacket and body, NOT for the hair, top, trousers, shoes or background. "
      "The jacket is worn OPEN over loose plain BABY-PINK cotton pyjamas: a button-up short-sleeved pyjama top and matching loose knee-length shorts with thin white piping, no print. "
      "Fluffy plain cream house slippers. BLACK hair pinned up messily with ONE big pink velcro roller above her forehead, thin round clear glasses. "
      "Pose: standing with feet together, shoulders slightly raised in a funny puzzled shrug, both palms turned up at waist height, eyes open looking into the camera, "
      "a small cute closed-mouth pout, face identical to the FIRST reference, never rounder. " + ROOM + TAIL]]
def ghi(p, rows):
    with open(p, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"]); w.writerows(rows)
ghi(os.path.join(R, "models", "gen-anh-ep01.csv"), m); ghi(os.path.join(R, "ep01-military-jacket", "gen-anh.csv"), h)
