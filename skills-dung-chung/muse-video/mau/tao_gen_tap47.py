"""EP47: kiwano (dua sung chau Phi) tren gian tre chu A. Sinh gen-anh.csv, gen-video.csv, ghep.csv.

Chu du an duyet 2026-12-07: tieu de A, hook H1 (ven la lo qua), giu canh 11 bo qua, trang phuc yem short CAM +
ao co tim trang. Anh thanh pham G/G0/G1/G2 gen truoc (tao_anh_tap47_thanh_pham.py).

Luat (dong-garden.md + bai hoc EP46):
- khung rong CO Elise thi gen san Elise trong anh khung dau (identity = anh G);
- dem dung 2 chau / 2 cay o moi canh; gian la MOT khoi da buoc san, chi quay cang luoi;
- doan lon dan khong nguoi cung goc may G0, hoa cham 1 s; qua 2 trang thai mau ro (xanh / cam);
- bo qua: khong bat Muse tach qua; 11a dao vao, 11b tu anh G2 (da mo) tay nang nua qua.

Chay: python -X utf8 content/elise-garden/scripts/tao_gen_tap47.py
     cd "muse-auto" && python gpt_anh.py --csv "<repo>/content/elise-garden/ep47-kiwano/gen-anh.csv"
     cd "muse-auto" && python muse_auto.py run --csv "<...>/gen-video.csv" --only N
"""
import csv
from pathlib import Path

EP = Path(__file__).resolve().parents[1] / 'ep47-kiwano'
G = 'eg47-G-thanh-pham.png'           # nhan dang Elise (trang phuc tap nay) + vuon
G0 = 'eg47-G0-gian-day.png'

# ---------------------------------------------------------------- anh khung (GPT)
PHOTO = ('Photorealistic gardening photograph, warm golden late afternoon sunlight, natural realistic skin '
         'texture with fine pores, no freckles, no airbrushing. No text, letters, logo or watermark. ')
V916 = 'TALL VERTICAL 9:16 PORTRAIT image (much taller than wide, like a phone screen). '
LOCK = ('Recreate the reference image exactly: same gravel garden, same flower beds, same wooden fence and '
        'trees, same golden backlight, same camera position, distance, height and three-quarter angle, and the '
        'bamboo A-frame trellis in exactly the same place and at exactly the same size in the frame. ')
FRAME = ('The trellis is ONE A-frame of natural bamboo poles about 2 m tall, two sloping sides joined by one '
         'ridge pole, a few cross-bars, joints lashed with brown jute twine, a jute string net on each side. ')
TWO = ('There are exactly TWO kiwano plants, one at the foot of each side of the A-frame, each growing from '
       'ONE stem at soil level. ')
ELISE = ('The woman of the reference image: about 25, clear even skin with no freckles, light brown hair in a '
         'low loose bun, small gold stud earrings, fitted white V-neck short-sleeve T-shirt with a modest '
         'neckline, solid ORANGE cotton dungaree SHORTS with bib and straps, bare legs, white sneakers with '
         'white socks, no hat, no gloves. She is fully in the frame, seen from the side, and does not bend over '
         'towards the camera. Modest, wholesome, family-friendly look. ')
NO_P = 'NO person, no hands, no tools and no shadow of a person anywhere in the frame. '
HANDS_IMG = ('Only the hands and forearms are visible: the slender, smooth hands of a young woman with lightly '
             'tanned skin and short clean natural nails, five fingers each, no gloves, no ring, no body and no '
             'face. ')
MACRO = ('Photorealistic macro gardening photograph, warm soft late afternoon light, sharp focus, shallow depth '
         'of field, no text, letters, logo or watermark. TALL VERTICAL 9:16 PORTRAIT image. ')
BENCH = ('on a weathered wooden potting bench in a sunny garden, gravel and flowers blurred behind. ')

FRAMES = [
 # --- hook
 ('eg47-H1-ven-la.png', 'eg47-G1-la-che.png', PHOTO + V916 +
  'Recreate the reference image exactly: same close view of the kiwano trellis, same leaves, same bamboo pole '
  'and jute lashing, same fruits, same camera position and framing, same light. Only change: one woman\'s hand '
  'comes in from the right and has pushed the large front leaf aside, so the THREE or FOUR ripe orange spiky '
  'kiwano fruits behind it are now fully revealed, hanging on their stems. ' + HANDS_IMG),
 # --- chuoi lui nguoc tu G0 (khong nguoi, khoa goc may)
 ('eg47-K8-9-tuan.png', G0, PHOTO + V916 + LOCK + FRAME + TWO + NO_P +
  'Only change: the season is earlier. The vines cover the whole trellis with lush green leaves and many small '
  'yellow flowers, and the fruits are all UNRIPE: oval, spiky, GREEN with pale mottling - there is NOT a single '
  'orange fruit anywhere. No wicker basket on the gravel.'),
 ('eg47-K7-5-tuan.png', 'eg47-K8-9-tuan.png', PHOTO + V916 + LOCK + FRAME + TWO + NO_P +
  'Only change: the plants are much younger. The two vines have climbed only about HALFWAY up the jute nets, '
  'green leaves and curling tendrils on the lower half, a few small yellow flowers, NO fruit at all. The upper '
  'half of the trellis is bare bamboo and net. Dark soil and mulch at the foot.'),
 ('eg47-K6b-trong.png', f'eg47-K7-5-tuan.png;{G}', PHOTO + V916 + LOCK + FRAME + ELISE +
  'Recreate the FIRST reference image exactly. Only change: the plants are only just planted: the whole '
  'trellis is bare bamboo and jute net, and at the foot of each side there is ONE small kiwano seedling (about '
  '10 cm, a few round leaves) in freshly dug dark soil. The woman from the SECOND reference image stands beside '
  'the left side of the trellis, side on to the camera, watering the foot of the seedlings with a green metal '
  'watering can, a gentle stream of water falling onto the soil.'),
 ('eg47-K6a-cam-cay.png', f'eg47-K6b-trong.png;{G}', PHOTO + V916 + LOCK + FRAME + ELISE +
  'Recreate the FIRST reference image exactly, the same woman in the same clothes. Only change: nothing is '
  'planted yet: the soil at the foot of the trellis is bare and dark, with ONE small planting hole at the foot '
  'of each side. She kneels at the foot of the left side, side on to the camera, holding ONE small kiwano '
  'seedling in a small brown pot in her hands; ONE more seedling in an identical pot stands on the soil at the '
  'foot of the right side. The green watering can stands on the gravel.'),
 ('eg47-K5b-luoi.png', f'eg47-K6a-cam-cay.png;{G}', PHOTO + V916 + LOCK + ELISE +
  'Recreate the FIRST reference image exactly: the same bamboo A-frame in the same place. Only change: there '
  'are no seedlings and no holes, and the jute net covers ONLY the near side of the A-frame; the far side is '
  'still bare bamboo. The woman stands at the near side, side on to the camera, tying the bottom corner of the '
  'jute net to the lowest bamboo cross-bar with her hands. A roll of jute net lies on the gravel.'),
 ('eg47-K5a-gian-tran.png', f'eg47-K5b-luoi.png;{G}', PHOTO + V916 + LOCK + ELISE +
  'Recreate the FIRST reference image exactly, the same woman, same bamboo A-frame, same place. Only change: '
  'there is NO net on either side yet - the A-frame is bare bamboo poles and lashed joints. The woman stands at '
  'the near side holding a folded jute string net in both hands, lifting its top edge up towards the ridge '
  'pole, about to drape it over the near side.'),
 # --- gieo hat, nay mam (can)
 ('eg47-K2a-thach.png', '', MACRO + BENCH +
  'Two hands hold a small fine-mesh kitchen sieve over a glass bowl of clear water. In the sieve: a scoop of '
  'bright translucent green kiwano jelly full of pale flat seeds, scooped from ONE kiwano cut in half that lies '
  'on the bench beside the bowl, its orange spiky rind and green inside visible. ' + HANDS_IMG),
 ('eg47-K2b-hat-sach.png', 'eg47-K2a-thach.png', MACRO + BENCH +
  'Recreate the reference image exactly: same bench, same glass bowl, same halved kiwano, same camera position '
  'and framing, same light. Only change: the sieve is gone; on a folded white paper towel on the bench lie '
  'about TWELVE clean, pale cream, flat oval seeds with no jelly left on them, spread apart in a loose single '
  'layer. One hand spreads the last seeds apart with a fingertip. ' + HANDS_IMG),
 ('eg47-K3a-chau.png', 'eg47-K2b-hat-sach.png', MACRO + BENCH +
  'Same bench and light as the reference image. On the bench stand exactly TWO small round brown peat pots '
  'filled with dark moist seed compost, its surface flat. One hand holds ONE pale cream flat kiwano seed '
  'between thumb and finger just above the left pot; the paper towel with a few more seeds lies behind. A small '
  'white spray mister stands beside the pots. ' + HANDS_IMG),
 ('eg47-K3b-phun.png', 'eg47-K3a-chau.png', MACRO + BENCH +
  'Recreate the reference image exactly: same bench, same TWO peat pots, same camera position and framing, '
  'same light. Only change: both seeds are sown and covered, the compost surface flat and dark, and one hand '
  'holds the small white spray mister above the pots, a fine mist of water drifting down onto the soil. '
  + HANDS_IMG),
 ('eg47-K4b-mam.png', 'eg47-K3b-phun.png', MACRO + NO_P +
  'Close-up macro, fixed camera, of ONE small round brown peat pot from the reference image on the wooden '
  'bench, filling the lower middle of the frame: a single kiwano seedling has just come up through the dark '
  'compost: a short pale-green stem holding TWO smooth oval green seed leaves, with the empty pale cream seed '
  'coat still clinging to one leaf tip, a little crack of lifted soil around the stem. Soft warm light, blurred '
  'garden behind.'),
 ('eg47-K4a-dat.png', 'eg47-K4b-mam.png', MACRO + NO_P +
  'Recreate the reference image exactly: same single peat pot, same camera position, distance and framing, same '
  'light. Only change: nothing has come up yet: the dark compost surface is flat and moist, with one small '
  'shallow dent in the middle where the seed was sown.'),
 # --- thu hoach + bo qua
 ('eg47-K10-hai.png', G, PHOTO + V916 + ELISE +
  'Recreate the reference image exactly: same garden, same fruit-laden kiwano trellis, same basket, same camera '
  'position and framing, same light, the same woman in the same clothes. Only change: she kneels a little '
  'closer and holds ONE ripe orange kiwano resting in her open left palm while her right hand holds small red '
  'pruning snips against its short stem, about to cut it. The basket on the gravel holds only a few fruits.'),
 ('eg47-K11a-dao.png', 'eg47-G2-bo-doi.png', PHOTO + V916 +
  'Recreate the reference image exactly: same rustic wooden board on the gravel, same blurred trellis, same '
  'camera position and framing, same light. Only change: there is no cut fruit: ONE whole ripe orange spiky '
  'kiwano lies on its side in the middle of the board, and a woman\'s hand holds the kitchen knife with its '
  'blade resting along the top of the fruit, the other hand steadying the fruit with fingertips. ' + HANDS_IMG),
]

# ---------------------------------------------------------------- prompt video (Muse)
CHAR = ('CHARACTER: One adult woman only: about 25, clear even skin with fine pores and no freckles, light '
        'brown hair in a low loose bun, small gold stud earrings, fitted white V-neck short-sleeve T-shirt, '
        'solid ORANGE dungaree shorts with bib and straps, bare legs, white sneakers with white socks, no hat, '
        'no gloves. Her face, hair, body proportions and clothes stay exactly the same for the whole clip. She '
        'stays upright or side on, she never bends over towards the camera.\n')
HANDS = ('CHARACTER: Only one woman\'s two hands and bare forearms are ever visible, normal adult hands with '
         'five fingers each, no gloves, no ring; no body, no shoulder and no face ever appear.\n')
NOPERSON = 'CHARACTER: No person, no hands and no human body is visible at any moment.\n'
SCENE = ('SCENE: A sunny garden exactly as in the start frame: a grey gravel path, flower beds, a weathered '
         'wooden fence and leafy trees behind, warm golden late afternoon light. ')
SCENE_T = SCENE + ('ONE A-frame trellis of bamboo poles lashed with jute stands over the bed; it never changes '
                   'size, shape or position and there is no second trellis. ')
SCENE_B = ('SCENE: A weathered wooden potting bench in a sunny garden exactly as in the start frame, gravel and '
           'flowers blurred behind. ')
LIGHT = ('LIGHT: Warm golden late afternoon light; the light does not change during the shot.\n'
         'CAMERA: Fixed camera, exactly the framing of the start frame, no zoom, no pan, no tilt. One continuous '
         'shot, no internal cut.\n')
RULES = ('RULES: The actions follow one another without pause and fill the whole 10 seconds; the last action '
         'is still going on in the final frame. Every object that moves is moved by her own hands. She never '
         'stands idle, waits, sways or looks at the camera. Nothing else enters the frame.\n')
RULES_NP = ('RULES: Nothing enters the frame. No hands, no tools, no person and no shadow of a person. The '
            'number of plants, flowers and fruit never changes and nothing is picked.\n')
STYLE = ('STYLE: Photorealistic real live-action gardening footage, natural real-time speed, vertical 9:16, '
         'natural colours.\n')
NEG = ('NEGATIVE: no extra person, no second trellis, no morphing or changing hands, no extra fingers, no tool '
       'changing shape or colour, no objects appearing or multiplying on their own, no text or watermark, no '
       'camera movement, no zoom, no slow motion, no time lapse, no music, no speech. ')
GROW = ('The plants keep exactly their size and shape: they do not grow during the clip, no new leaf, flower or '
        'fruit appears, no fruit changes colour, and every fruit keeps its spikes and its place. There are '
        'exactly TWO plants. The trellis and the net stay exactly where they are.')
AMB = 'A light breeze in leaves, distant birds in a quiet garden. No music, no voice.'


def video(head, scene, scene_extra, shots, physics, expression, audio, neg_extra):
    s = ''.join(f'  {i}) {t}\n' for i, t in enumerate(shots, 1))
    return (head + scene + scene_extra + '\n' + LIGHT +
            'SHOTS (in this order, filling the whole clip):\n' + s +
            'PHYSICS: ' + physics + '\n' +
            'EXPRESSION: ' + expression + '\n' +
            (RULES_NP if head is NOPERSON else RULES) + STYLE +
            'AUDIO: ' + audio + '\n' + NEG + neg_extra + '\nDuration: 10 seconds.')


def still(stt, slug, start, desc, sway, neg):
    return (stt, slug, start, '', video(
        NOPERSON, SCENE_T, desc,
        [sway, 'A light breeze moves through the garden and the leaves of the trees behind stir.',
         'The breeze eases and everything settles.'],
        GROW, 'No person in the shot.', AMB, neg))


SHOTS = [
 (1, 'c1-hook', 'eg47-G1-la-che.png', 'eg47-H1-ven-la.png', video(
   HANDS, SCENE_T,
   'Close-up exactly as in the start frame: large green kiwano leaves in front, three or four ripe orange spiky '
   'fruits hanging half hidden behind them, a bamboo pole with jute lashing at one side.',
   ['One hand comes in slowly from the right and takes hold of the edge of the large front leaf.',
    'The hand pushes the leaf aside, revealing the ripe orange spiky fruits hanging behind it.',
    'The hand holds the leaf back while the revealed fruits sway very gently on their stems, as in the end '
    'frame.'],
   'The camera does not move at all. The fruits keep exactly their number, shape, spikes and orange colour; none '
   'falls, splits or multiplies, and nothing is picked. Only the leaf the hand pushes moves. The hand stays '
   'whole and normal with five fingers.',
   'Only the hand is visible.',
   'Leaves rustling as a hand pushes them aside, a light breeze, birds. No music, no voice.',
   'no picking, no fruit falling, no green fruit, no face, no camera pull-back.')),

 (2, 'c2-rua-hat', 'eg47-K2a-thach.png', 'eg47-K2b-hat-sach.png', video(
   HANDS, SCENE_B,
   'Close-up: a fine-mesh sieve with green kiwano jelly and pale seeds is held over a glass bowl of water; one '
   'halved kiwano lies on the bench and a folded white paper towel lies beside the bowl.',
   ['The hands dip the sieve into the bowl of water and swirl it.',
    'The fingers rub the jelly against the mesh so it washes away, leaving clean pale seeds in the sieve.',
    'The hands tip the clean seeds out of the sieve onto the paper towel.',
    'One fingertip spreads the seeds apart on the paper towel, as in the end frame.'],
   'The camera does not move at all. The jelly only washes away where the fingers rub it; seeds never multiply '
   'or change shape. The halved kiwano on the bench never moves. ORDER IS STRICT: dip, rub clean, tip out, '
   'spread.',
   'Only the hands are visible.',
   'Water swirling in a glass bowl, fingers rubbing a mesh sieve, birds. No music, no voice.',
   'no face, no body, no extra kiwano, no knife, no camera movement.')),

 (3, 'c3-gieo', 'eg47-K3a-chau.png', 'eg47-K3b-phun.png', video(
   HANDS, SCENE_B,
   'Close-up: exactly TWO small round brown peat pots of flat moist compost stand on the bench; one hand holds '
   'ONE pale kiwano seed above the left pot; a small white spray mister stands beside the pots.',
   ['The fingertip pushes the seed into the middle of the left pot about 1 cm deep and covers it.',
    'The hand takes one more seed from the paper towel and pushes it into the right pot the same way, covering '
    'it.',
    'The hand picks up the small white spray mister and mists both pots, as in the end frame.'],
   'There are exactly TWO pots, never more, and they never move. Each pot gets exactly ONE seed. The mister '
   'keeps its shape. ORDER IS STRICT: sow left, sow right, mist.',
   'Only the hands are visible.',
   'A fingertip pressing soft compost, a spray mister hissing, birds. No music, no voice.',
   'no third pot, no seedling, no face, no body, no camera movement.')),

 (4, 'c4-nay-mam', 'eg47-K4a-dat.png', 'eg47-K4b-mam.png', video(
   NOPERSON, SCENE_B,
   'Macro close-up of ONE small peat pot of flat moist compost with a small dent in the middle.',
   ['The compost in the middle of the pot cracks and lifts slightly.',
    'A pale-green looped stem pushes up through the crack.',
    'The stem straightens and two smooth oval seed leaves unfold, the empty pale seed coat still clinging to one '
    'leaf tip, as in the end frame.'],
   'The camera does not move at all. Exactly ONE seedling comes up, in the middle of the pot; no second '
   'seedling, no weeds. The pot never moves.',
   'No person in the shot.',
   'Very quiet garden ambience, soft birds. No music, no voice.',
   'no hand, no person, no second seedling, no flowers, no camera movement.')),

 (5, 'c5-cang-luoi', 'eg47-K5a-gian-tran.png', 'eg47-K5b-luoi.png', video(
   CHAR, SCENE_T,
   'The bamboo A-frame stands bare over the bed, no net yet. She stands at the near side holding a folded jute '
   'string net.',
   ['She lifts the top edge of the jute net and hooks it over the ridge pole of the A-frame.',
    'She lets the net unfold down the near side of the A-frame.',
    'She pulls the net taut and ties its bottom corner to the lowest bamboo cross-bar, as in the end frame.'],
   'There is exactly ONE A-frame and it never moves, bends or changes shape; it is never lifted or rebuilt. The '
   'net only covers the near side because she drapes it there. ORDER IS STRICT: hook over the ridge, unfold, '
   'tie the corner.',
   'Focused and practical.',
   'A jute net rustling against bamboo, twine being tied, birds. No music, no voice.',
   'no second A-frame, no extra poles appearing, no plants yet, no camera movement.')),

 (6, 'c6-trong', 'eg47-K6a-cam-cay.png', 'eg47-K6b-trong.png', video(
   CHAR, SCENE_T,
   'She kneels at the foot of the left side of the A-frame holding ONE small kiwano seedling in a pot; ONE more '
   'potted seedling stands at the foot of the right side; a green watering can stands on the gravel.',
   ['She tips the seedling out of its pot and sets it into the planting hole at the foot of the left side, '
    'firming the soil around it.',
    'She plants the second seedling at the foot of the right side the same way.',
    'She stands, lifts the watering can and waters the foot of both seedlings, as in the end frame.'],
   'There are exactly TWO seedlings, one at the foot of each side, and they keep their small size. The A-frame '
   'and the net never move. Water lands only on the soil. ORDER IS STRICT: plant left, plant right, water.',
   'Careful, a small satisfied look at the end.',
   'Soil being firmed by hand, water falling on soil, birds. No music, no voice.',
   'no third seedling, no plants growing, no flowers, no fruit, no camera movement.')),

 still(7, 'c7-5-tuan', 'eg47-K7-5-tuan.png',
   'Five weeks after planting, exactly as in the start frame: two kiwano vines have climbed halfway up the '
   'nets, a few small yellow flowers, no fruit.',
   'The vine leaves and the small yellow flowers tremble slightly in the breeze.',
   'no hand, no person, no plant growing, no fruit, no camera movement.'),
 still(8, 'c8-9-tuan', 'eg47-K8-9-tuan.png',
   'Nine weeks after planting, exactly as in the start frame: the vines cover the trellis, with many GREEN '
   'unripe spiky fruits and small yellow flowers. No orange fruit exists in this shot.',
   'The leaves sway gently and the green spiky fruits nod on their stems.',
   'no hand, no person, no plant growing, no fruit ripening, no orange fruit, no camera movement.'),
 still(9, 'c9-4-thang', G0,
   'About four months after planting, exactly as in the start frame: the vines are hung with ripe deep-orange '
   'spiky fruits, a wicker basket of the same fruits on the gravel.',
   'The leaves sway gently and the orange spiky fruits swing very slightly on their stems.',
   'no hand, no person, no fruit falling, no green fruit, no camera movement.'),

 (10, 'c10-hai', 'eg47-K10-hai.png', '', video(
   CHAR, SCENE_T,
   'She kneels beside the fruit-laden trellis holding ONE ripe orange kiwano in her open left palm, red pruning '
   'snips against its short stem; a wicker basket with a few fruits stands on the gravel.',
   ['She snips the short stem with the pruning snips.',
    'She lowers the fruit in her palm and lays it gently in the wicker basket.',
    'She sets the snips down on the gravel and smiles at the basket.'],
   'Only the one fruit she snips leaves the vine; all other fruits stay exactly where they are. The fruits keep '
   'their orange colour and spikes and never multiply. The basket keeps exactly its shape and position. ORDER '
   'IS STRICT: snip, lay in the basket, set the snips down.',
   'Warm and pleased, a real smile, never looking into the camera.',
   'A small stem snipped, a fruit settling in a wicker basket, leaves rustling, birds. No music, no voice.',
   'no knife, no second person, no fruit falling, no green fruit, no camera movement.')),

 (11, 'c11a-dao', 'eg47-K11a-dao.png', '', video(
   HANDS, SCENE,
   'Close-up: ONE whole ripe orange spiky kiwano lies on a rustic wooden board on the gravel; one hand holds a '
   'kitchen knife with its blade resting along the top of the fruit, the other hand steadies the fruit.',
   ['The hand presses the knife blade down slowly into the top of the fruit, lengthwise.',
    'The blade sinks deeper, a little green juice appearing along the cut.'],
   'The camera does not move at all. There is exactly ONE fruit; it does not split, open, multiply or change '
   'shape during the clip - the blade only sinks into it. The hands stay whole with five fingers each.',
   'Only the hands are visible.',
   'A knife pressing through a firm rind, a soft wet sound, birds. No music, no voice.',
   'no second fruit, no fruit opening, no face, no body, no camera movement.')),

 (12, 'c11b-mo', 'eg47-G2-bo-doi.png', '', video(
   HANDS, SCENE,
   'Close-up exactly as in the start frame: on a rustic wooden board lie one whole orange kiwano and one kiwano '
   'cut in half, its bright emerald-green jelly and pale seeds glistening; a knife lies beside them.',
   ['One hand comes in and picks up the cut half by its spiky rind.',
    'The hand tilts the half slowly towards the light so the green jelly glistens.',
    'The hand holds it there, the jelly catching the golden light.'],
   'The camera does not move at all. The half keeps exactly its shape, jelly and seeds; nothing drips away, '
   'splits or multiplies. The whole fruit and the knife stay on the board.',
   'Only the hand is visible.',
   'A soft wet sound of jelly, birds. No music, no voice.',
   'no spoon, no eating, no face, no body, no camera movement.')),
]

VIDEO_FIELDS = ['stt', 'doan', 'luu_tai', 'khung_dau', 'khung_cuoi', 'anh_tham_chieu', 'prompt',
                'am_thanh', 'dung_giay', 'che_do', 'cat_tu', 'cat_den', 'chuyen_canh', 'chu']
# Ban cat tam tinh (sua sau khi xem clip). Canh 2x chua nguon gap doi do dai hoa; mo_cham 1x chua 1,0 s.
EDIT = [
 # Ban cat 1 (sau khi xem clip 2026-12-07). Canh 2x chua nguon gap doi do dai hoa; mo_cham 1x chua 1,0 s.
 (1, 0.3, 5.3, 'cat', 'This fruit looks fake. I grew it.', 'mo_dai'),
 (2, 0.3, 4.3, 'cat', 'Seeds from one store-bought kiwano', 'mo_dai'),   # rua trong nuoc
 (2, 7.0, 9.4, 'cat', 'Rinse off the jelly, dry the seeds', 'mo_dai'),   # bo 4,5-7 s: do ca thach ra khan
 (3, 0.3, 8.8, 'tang_toc', '1 cm deep, keep them warm', 'mo_dai'),
 (4, 2.0, 7.0, 'cat', '10 days later: sprouted', 'mo_dai'),
 (5, 0.3, 9.0, 'tang_toc', 'One bamboo A-frame + jute net', 'mo_dai'),
 (6, 0.3, 9.0, 'tang_toc', 'One plant on each side', 'mo_dai'),
 (7, 0.3, 4.6, 'cat', '5 weeks: first flowers', 'mo_cham'),              # tu 5 s cay co lai
 (8, 0.3, 4.6, 'cat', '9 weeks: spiky green fruit', 'mo_cham'),
 (9, 0.3, 5.0, 'cat', '4 months: they turn orange', 'mo_dai'),           # tu 5,5 s qua bien mat
 (10, 0.3, 7.0, 'cat', 'Pick when deep orange', 'mo_dai'),
 (11, 0.3, 4.5, 'cat', '', 'mo_dai'),                                    # dao vao, chua tach
 (12, 4.5, 9.8, 'cat', 'Tastes like cucumber and lime', ''),         # tu 4 s qua nguyen bien mat -> lay doan sau
]
FACE = ('c5-cang-luoi', 'c6-trong', 'c10-hai')


def write_csv(name, fields, rows):
    with (EP / name).open('w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


def main():
    rows = [dict(stt=i, ten_file=n, ty_le='9:16', gui_kem=refs, prompt=p)
            for i, (n, refs, p) in enumerate(FRAMES, 1)]
    write_csv('gen-anh.csv', ['stt', 'ten_file', 'ty_le', 'gui_kem', 'prompt'], rows)
    vids = [dict(stt=n, doan=slug, luu_tai=f'video/{slug}.mp4', khung_dau=d, khung_cuoi=c,
                 anh_tham_chieu=G if slug in FACE else '', prompt=pr,
                 am_thanh='Theo muc AUDIO trong prompt',
                 dung_giay=10, che_do='cat', cat_tu=0, cat_den='', chuyen_canh='', chu='')
            for n, slug, d, c, pr in SHOTS]
    if not (EP / 'gen-video.csv').exists():
        write_csv('gen-video.csv', VIDEO_FIELDS, vids)
    edit, total = [], 0.0
    by_stt = {r['stt']: r for r in vids}
    for shot, item in enumerate(EDIT, 1):
        src, t0, t1, mode, label, trans = item
        row = by_stt[src].copy()
        giay = (t1 - t0) / (2 if mode == 'tang_toc' else 1)
        row.update(stt=shot, cat_tu=t0, cat_den=t1, dung_giay=round(giay, 3), che_do=mode,
                   chuyen_canh=trans, chu=label)
        edit.append(row)
        total += giay
    if not (EP / 'ghep.csv').exists():
        write_csv('ghep.csv', VIDEO_FIELDS, edit)
    print(f'{len(rows)} image prompts; {len(vids)} clips; first edit {total:g}s')


if __name__ == '__main__':
    main()
