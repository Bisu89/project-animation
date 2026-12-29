# Mina Affiliate EP05 Red Varsity. d1 khung GPT + mau net 0-6 | d2 @cuoi:1 + mau net 6-11,6.
import csv, os, json
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(D, "..", "ep05-red-varsity")
HEAD = ("CHARACTER: The young East Asian adult woman from the start frame and reference photos, clearly the same person: her features resemble the close-up face reference photo whenever her face is visible "
 "(dark brown almond eyes, similar nose and lips; never becoming the woman of the reference video), light makeup, soft red lips, small stud earrings, long loose glossy "
 "BLACK hair. The same curvy hourglass figure as in the reference photos: full round bust, very small waist, wide hips; long, slender-toned legs, high waistline, leg length exactly as in the start frame and never shorter.\n"
 "OUTFIT: a black party romper in floral lace over a thick fully opaque black lining, thin halter straps tied at the nape, short shorts with scalloped edge, full coverage. The romper stays fixed and unchanged "
 "in every frame. Over it a loose glossy bright red satin baseball shirt with short sleeves and thin black piping, plain, no letters, worn as a light jacket. Nude strappy platform heels.\n"
 "SCENE: Exactly as the start frame: open veranda, pale yellow pillar on the right, white balustrade, green trees, terracotta tiles. No decorations, nobody else.\nLIGHT: Soft bright daylight, unchanged.\n"
 "CAMERA: The camera stands COMPLETELY STILL on a tripod at hip height; her whole body from head to shoes stays inside the frame the whole time. No zoom, no pan, no cuts, one continuous take.\n")
S1 = ("SHOTS (a confident fashion runway walk; follow the attached reference video for timing and movement):\n"
 "  1) From hands on hips she drops her arms and immediately walks toward the camera with long elegant runway steps; she really travels through the frame and becomes BIGGER as she comes closer, "
 "the open red shirt swinging behind her.\n"
 "  2) Still walking, she takes the front edges of the shirt and sweeps it open wide like a cape, the satin flying out on both sides.\n"
 "  3) The shirt slides from her shoulders and rests in the crook of her elbows like a shawl while she takes the last two steps.\n"
 "  4) She stops with feet apart in a strong runway stance, chin up, eyes on the camera, the satin still swinging in the final frame.\n")
S2 = ("SHOTS (continue the same fashion show without a pause; follow the attached reference video for timing and movement):\n"
 "  1) She shifts her weight, then turns smoothly on her feet through one full circle, once only, slipping the red shirt off her arms into one hand as she turns; her long hair and the satin sweep out around her.\n"
 "  2) She comes out of the turn facing the camera, legs crossing in one elegant step, and swings the red shirt in one wide arc at her side.\n"
 "  3) She throws the shirt lightly over one shoulder, holding it by the collar with that hand, the other hand on her hip.\n"
 "  4) She finishes with a confident look into the camera and a natural warm smile, hair settling, still breathing and moving slightly in the final frame.\n")
TAIL = ("PHYSICS: Real-time natural speed, clear weight shifts, heels land clearly on the tiles, feet never slide, she really covers ground when walking; arms loose, opposite arm and leg. The satin is one single shirt, "
 "it flows with weight, never splits, never changes size, never passes through her body. Exactly two arms and two legs, five fingers on each hand, hands stay sharp.\n"
 "HEAD AND TURNS: Her head always turns together with her body.\n"
 "EXPRESSION: Confident and elegant like a fashion model, alive and relaxed: she blinks naturally, her gaze shifts, her lips and cheeks move with a natural changing smile; never a frozen mask-like face.\n"
 "RULES: The attached reference video is only a black-and-white line drawing of a DIFFERENT woman in another place: copy ONLY her movement and timing, never her face, hair, clothes, body, framing or background. "
 "Each action happens once and is never repeated.\n"
 "STYLE: Real camera footage of a tasteful fashion try-on, slight grain, natural colours, nothing glossy or CGI.\nAUDIO: Quiet outdoor ambience, heel steps, no music, no voice.\n"
 "NEGATIVE: no text, no logos, no camera movement, no zoom, no close-up, no cuts, no second person, no walking on the spot, no drifting backwards, no repeated moves, no change into another person, no stiff frozen face, no body change, "
 "no short legs, no shortened legs, no stocky proportions, no change of the romper, no see-through fabric, no second shirt, no extra or missing fingers, no stiff arms, no line-drawing look.\n")
REF = "mina-mat-chuan.png;mina-affiliate-ep05a-truoc.png;mina-affiliate-ep05a-sau.png"
cols = ["stt","doan","luu_tai","khung_dau","khung_cuoi","anh_tham_chieu","video_mau","prompt","am_thanh","dung_giay","che_do","cat_tu","cat_den","chuyen_canh"]
rows = [[1,"d1","video/d1.mp4","d1-khung-dau.png","",REF,"mau-d1-tho.mp4",HEAD+S1+TAIL],[2,"d2","video/d2.mp4","@cuoi:1","",REF,"mau-d2-tho.mp4",HEAD+S2+TAIL]]
with open(os.path.join(E,"gen-video.csv"),"w",newline="",encoding="utf-8-sig") as f:
    w=csv.writer(f); w.writerow(cols); [w.writerow(x+[""]*(len(cols)-len(x))) for x in rows]
p=os.path.join(E,"muse-chat.json")
if not os.path.exists(p):
    j=json.load(open(os.path.join(D,"..","muse","muse-chat.json"),encoding="utf-8")); j["url_cu"]=j["url"]; j["url"]=""
    json.dump(j,open(p,"w",encoding="utf-8"),ensure_ascii=False,indent=2)
print([len(r[7]) for r in rows])
