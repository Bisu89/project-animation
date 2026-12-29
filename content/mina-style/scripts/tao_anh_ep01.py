# Ảnh khung đầu clip 1 EP01 (theo tư thế giây 2,0 của goc/style-goc-01.mp4)
import csv, os
D = os.path.dirname(os.path.abspath(__file__))
P = ("Photorealistic vertical 9:16 photo. The woman is EXACTLY the woman in the FIRST reference photo (same face, dark brown almond eyes, natural brows, "
 "soft lips, small stud earrings, light makeup, long straight black hair in a high ponytail pulled through the back of a plain black baseball cap) with the same "
 "curvy hourglass body and the same outfit as the FIRST and SECOND references: black fitted spaghetti-strap cami crop top in thick matte opaque fabric, "
 "high-waisted very wide-leg creamy WHITE tailored trousers in thick, matte, fully opaque fabric (not see-through) with pressed creases falling to the ground, "
 "black strappy high-heel sandals. Use the THIRD reference ONLY for the pose and camera angle, not for the face, body, clothes or hair. "
 "Pose: seen from BEHIND, she walks away from the camera down the middle of the road, mid-stride, her right foot stepping forward, arms relaxed and swinging "
 "slightly at her sides, a black phone in her right hand, the wide white trouser legs swaying with the step, ponytail hanging down her bare upper back between the straps. "
 "She is about three metres from the camera, her whole body from cap to heels in frame with space above. "
 "Setting: a brand-new empty asphalt road in a quiet new urban development on the outskirts of a Vietnamese city, white dashed lane markings, a low kerb with a strip of "
 "short green grass and young palm trees, a row of classic multi-globe black street lamps along the roadside, flat open land and a faint tree line far away, "
 "no cars, no people. Sky: soft overcast late afternoon, pale grey-blue with diffuse light, gentle soft shadows. "
 "Look: real smartphone footage held by a friend walking behind her, slight sensor grain, mild compression, natural colours, nothing glossy or CGI. "
 "Camera at chest height, behind her, vertical 9:16. Only one person, no text, no logos, no watermark. Hands anatomically correct with five fingers. Real photo, natural skin texture.")
with open(os.path.join(D, "..", "ep01-white-wide-leg", "gen-anh.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["stt", "ten_file", "ty_le", "gui_kem", "prompt"])
    w.writerow([1, "d1-khung-dau.png", "9:16", "mina-style-ep01-truoc.png;mina-style-ep01-sau.png;the-mau-d1.png", P])
