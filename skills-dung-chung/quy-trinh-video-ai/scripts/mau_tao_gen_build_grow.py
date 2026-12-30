"""EP35 dua hau nam vong - ban 4 (2026-11-25, chu du an duyet nhip 9 canh, 10 clip Muse).

Lich su: ban 1 chi gen G; ban 2 G sai khung 3:4 -> ep 9:16; ban 3 "tang qua" -> 10 qua (G sua tu ban 6 qua).
Ban 4: them gieo hat, nay mam chi tiet, tia cay (chu du an: nguoi xem thich canh nay mam).

Khung may chung cho chuoi gian (K4, K5, K5b, K6, K8): lay tu G. Moi khung chuoi chi gui kem MOT anh moc khung
(bai hoc EP34: gui them anh khac lam GPT keo lech bo cuc). Chuoi chau giay (K0a -> K0b -> K0c) cung mot khung macro.

Chay: python -X utf8 content/elise-garden/scripts/tao_gen_tap35.py
"""
import csv
from pathlib import Path

EP = Path(__file__).resolve().parents[1] / 'ep35-watermelon-hammock'
A = 'eg35-A-elise-truoc.png'
G = 'eg35-G-thanh-pham.png'
REF_YARD = 'eg35-ref-san-ep34.png'   # thanh pham EP34: san, rao, anh sang, trang phuc Elise

PHOTO = ('Photorealistic gardening photograph, warm soft late afternoon daylight, '
         'natural realistic skin texture with fine pores, no airbrushing. '
         'No text, letters, logo or watermark. ')
YARD = ('Sunny American backyard: beige stone paving, a light natural cedar wood fence across the background, '
        'terracotta pots with herbs, soft greenery. ')
TRELLIS = ('A long raised garden bed made of cedar boards, filled with dark soil, runs along the fence. Over it '
           'stands one sturdy A-frame trellis about 1.8 metres tall and 2.4 metres long, built from light natural '
           'wood posts, each sloping side covered by one flat panel of galvanised square wire mesh. ')
MELONS = ('Watermelon vines with big lobed deeply cut green leaves, curly tendrils and a few small yellow flowers '
          'climb and cover the whole mesh. Exactly ten small round "icebox" watermelons, each about the size of a '
          'basketball, dark green with faint darker stripes, hang at different heights on the trellis. Each '
          'watermelon rests in its own hammock sling made from a strip of soft pastel cotton fabric (pale blue, '
          'cream, sage green, soft pink) whose two ends are tied to the wire mesh, so the fruit sags gently in '
          'the cloth like a baby in a hammock. Each fruit is still attached to its vine by a short curly stem. '
          'No watermelons lying on the ground. ')
CAMERA = ('TALL VERTICAL 9:16 PORTRAIT image (much taller than wide, like a phone screen), medium-wide shot at '
          'chest height, looking at the trellis at a slight angle from its front-left end, so the whole sloping '
          'side with all ten slung melons fills the left two thirds of the frame and there is space on the right '
          'for a standing person; the fence runs across the upper third. ')

FRAMES = [
 # Ban 3 (chu du an "tang qua"): 10 qua, sua tu ban 6 qua da dung khung 9:16. DA CO - khong gen lai.
 (G, '_ban1/eg35-G-6-qua.png;' + A, PHOTO + YARD + TRELLIS + MELONS + CAMERA +
  'Recreate the FIRST reference image exactly: same tall 9:16 framing, same A-frame trellis, raised bed, paving, '
  'fence, sky and light, the same woman in the same pose and outfit with the same face, her hand under the '
  'melon in the pale blue sling. Only change: there are now TEN watermelons in hammock slings instead of six, '
  'spread evenly over the whole mesh from near the top down to just above the soil, in more sling colours '
  '(pale blue, cream, sage green, soft pink, butter yellow, lavender), the trellis visibly heavy and generous. '
  'The vines are a little denser to carry them. Each watermelon still hangs on its own curly stem in its own '
  'sling; no two melons share a sling, none lie on the ground. The SECOND reference is the authoritative facial '
  'identity: clear even skin, no freckles. She stands upright and does not bend over. Modest, wholesome, '
  'family-friendly look.'),
]

TCAM = ('Keep exactly the camera position, distance and framing of the FIRST reference image: the raised bed, '
        'the A-frame trellis and the fence keep exactly the same size and position in the frame. Do not zoom, '
        'step back or change the angle. ')
ELISE_REF2 = ('The SECOND reference is the authoritative identity: youthful adult woman about 25, clear even skin '
              'with no freckles, light brown hair in a low loose bun, small gold stud earrings, white tank top, '
              'light denim dungaree shorts, bare arms, white sneakers, no hat, no gloves. She does not bend over '
              'toward the camera. Only this one woman is in the scene. Modest, wholesome, family-friendly look. ')
BENCH = ('Vertical 9:16 close-up looking down at about 45 degrees onto the top of a weathered light wooden potting '
         'bench in the same sunny backyard, the light cedar fence and soft greenery blurred across the top of the '
         'frame. ')
SEEDS = 'Watermelon seeds: flat, teardrop-shaped, glossy black, about 1 cm long. '
PAPERPOT = ('small round biodegradable brown paper pots, each about 8 cm wide, filled with dark moist seed-starting '
            'mix')
POTCAM = ('Fixed vertical 9:16 macro close-up at soil level: ONE small round brown paper pot fills the lower half '
          'of the frame, its rim and the surface of the dark moist seed-starting mix clearly visible, the edge of '
          'the potting bench and the blurred green garden behind. ')
PCAM = ('Keep exactly the camera position, distance and framing of the FIRST reference image: the paper pot keeps '
        'exactly the same size and position in the frame. Do not zoom or change the angle. ')
HANDS = ("Only the adult woman's bare fingertips and wrists enter the frame, natural skin, no freckles, no gloves, "
         'five fingers on each hand, no face. ')

FRAMES += [
 ('eg35-K8-thanh-qua.png', G, PHOTO + YARD + TRELLIS + TCAM +
  'Recreate the reference image exactly: same trellis, same ten watermelons in the same coloured slings in the '
  'same places, same vines, bed, paving, fence, sky and light. Only change: NO person, no hands; the paving on the '
  'right of the trellis is empty.'),
 ('eg35-K6-dan-day.png', 'eg35-K8-thanh-qua.png;' + A, PHOTO + YARD + TCAM +
  'Recreate the first reference image exactly: same A-frame trellis with the same wire mesh, same raised bed, '
  'paving, fence and light. Earlier stage, about four weeks after planting: young watermelon vines with lobed '
  'leaves and curly tendrils have climbed and cover only the LOWER HALF of the mesh, with several small yellow '
  'flowers; the upper half of the mesh is still bare. Absolutely no watermelons and no fabric slings anywhere. '
  + ELISE_REF2 + 'She stands upright at the right end of the trellis in side profile, one hand holding the tip of a '
  'loose vine and threading it through a square of the mesh at chest height.'),
 ('eg35-K5-trong.png', 'eg35-K8-thanh-qua.png;' + A, PHOTO + YARD + TCAM +
  'Recreate the first reference image exactly: same A-frame trellis with the same wire mesh, same raised bed, '
  'paving, fence and light. Much earlier stage, planting day: the mesh is completely BARE, no vines, no leaves, no '
  'melons, no slings. Along the foot of the trellis the dark soil of the bed is freshly loosened with six small '
  'planting holes in a row. On the paving beside the bed stands a tray of six young watermelon seedlings, each in '
  'its own small round brown paper pot, each seedling with two or three small lobed true leaves, and a galvanised '
  'watering can. ' + ELISE_REF2 + 'She stands upright at the right end of the bed in side profile, holding one '
  'seedling in its paper pot in both hands just above the nearest planting hole.'),
 ('eg35-K5b-tuoi.png', 'eg35-K5-trong.png', PHOTO + YARD + TCAM +
  'Recreate the reference image exactly: same camera, trellis, bare mesh, bed, paving, fence, light, the same '
  'woman in the same outfit. Only change: all six seedlings are now planted in the six holes in a row at the foot '
  'of the trellis, the soil firmed around them, the tray on the paving is empty; she stands in the same place '
  'holding the galvanised watering can with a rose head, a gentle shower of water falling on the base of the '
  'seedlings, the soil darker where it is wet.'),
 ('eg35-K4-dung-gian.png', 'eg35-K5-trong.png;' + A, PHOTO + YARD + TCAM +
  'Recreate the first reference image exactly: same camera, same raised bed with bare loosened soil, paving, '
  'fence and light, the same woman in the same outfit at the right end. Earlier moment: the A-frame of light '
  'wooden posts stands on the bed, but only its far sloping side is covered with wire mesh; the near sloping side '
  'is still open bare wood. No seedlings, no tray, no watering can. ' + ELISE_REF2 +
  'She holds one flat panel of galvanised square wire mesh upright in both hands beside the open side of the '
  'frame, about to lay it on; a bundle of black zip ties sticks out of her dungaree pocket.'),
 ('eg35-K7-vong.png', G, PHOTO +
  'Vertical 9:16 close-up at chest height in front of the same trellis: one small round icebox watermelon about '
  'the size of a grapefruit, dark green with faint darker stripes, hangs on its short curly stem from a vine on '
  'the galvanised square wire mesh, big lobed watermelon leaves and curly tendrils around it. ' + HANDS +
  'Her two hands hold a strip of soft pale blue cotton fabric stretched under the watermelon, about to wrap it '
  'around the fruit; the fabric does not support the fruit yet. A blurred bit of white tank top and denim at the '
  'right edge at most. Warm late afternoon light.'),
 ('eg35-K10-bo-qua.png', G, PHOTO +
  'Vertical 9:16 close-up looking down at about 45 degrees onto a wooden cutting board on a weathered light '
  'wooden potting bench in the same sunny backyard, the trellis with watermelons in coloured slings blurred '
  'behind. One whole small round dark green striped watermelon lies on the board. ' + HANDS +
  'One hand steadies the melon, the other holds a large kitchen knife with its blade resting on the top of the '
  'melon, about to cut straight down through the middle. The melon is still whole.'),
 ('eg35-K0-gieo.png', REF_YARD, PHOTO + BENCH + SEEDS +
  'On the bench: a tray of six ' + PAPERPOT + ', a small white saucer holding a few black watermelon seeds, and a '
  'clear spray bottle of water at the right edge. ' + HANDS + 'Her fingertips are pressing a second black '
  'watermelon seed, pointed end down, into the soil of the first pot, where one seed is already half pressed in; '
  'the other five pots are still empty smooth soil. Only the bench is taken from the reference image, no person '
  'or tower from it.'),
 ('eg35-K0a-chau.png', 'eg35-K0-gieo.png', PHOTO + POTCAM +
  'Same paper pot and bench as in the reference. The surface of the mix is flat, smooth and freshly misted, '
  'slightly glistening; two tiny dimples mark where the seeds were pressed in. Nothing at all shows above the '
  'soil: no shoots, no leaves, no seeds visible. No hands, no tools.'),
 ('eg35-K0b-mam.png', 'eg35-K0a-chau.png', PHOTO + POTCAM + PCAM +
  'Recreate the reference image exactly: same paper pot, same soil, same camera. Only change, about a week '
  'later: two young watermelon seedlings stand up in the pot where the two dimples were, each on a pale green '
  'stem about 4 cm tall with a pair of smooth oval seed leaves spread open, and between the seed leaves of the '
  'bigger one the first tiny lobed true leaf is just appearing. One empty split glossy black seed coat lies on the '
  'soil beside them. Small cracks in the soil around each stem. No hands.'),
 ('eg35-K0c-tia.png', 'eg35-K0b-mam.png', PHOTO + POTCAM + PCAM +
  'Recreate the reference image exactly: same paper pot, same camera. Only change, a week later: both seedlings '
  'are bigger, each with its oval seed leaves and one or two lobed true leaves; the left one is clearly bigger and '
  'stronger, the right one smaller and thinner. ' + HANDS + 'One hand holds a pair of small pointed garden snips '
  'with the open blades set right at the soil line around the stem of the smaller right seedling, not cut yet.'),
]

NEG = ('no facial drift or identity change between frames, no change of hairstyle or outfit, '
       'no body proportion change, no extra or malformed fingers, no extra limbs, no clothing deformation, '
       'no tool changing shape, colour or size, no objects appearing, multiplying or vanishing by '
       'themselves, no second person, no camera movement unless stated, no internal cut, no slow motion, '
       'no text, no watermark, no logo')


def video(character, scene, beats, physics, expression, rules, audio, extra_neg):
    shots = '\n'.join(f'  {i}) {b}' for i, b in enumerate(beats, 1))
    return ('CHARACTER: ' + character +
            '\nSCENE: ' + scene +
            '\nLIGHT: Soft warm late afternoon daylight from the upper left; the light does not change '
            'during the shot.'
            '\nCAMERA: Fixed camera, exactly the framing of the start frame, no zoom, no pan, no tilt. '
            'One continuous shot, no internal cut.'
            '\nSHOTS (in this order, filling the whole clip):\n' + shots +
            '\nPHYSICS: ' + physics +
            '\nEXPRESSION: ' + expression +
            '\nRULES: ' + rules +
            '\nSTYLE: Photorealistic real live-action gardening footage, natural real-time speed, vertical 9:16, '
            'natural colours.'
            '\nAUDIO: ' + audio +
            '\nNEGATIVE: ' + NEG + ', ' + extra_neg +
            '\nDuration: 10 seconds.')


ELISE = ('Same youthful adult woman as the identity reference, about 25, light brown hair in a low loose bun, '
         'natural skin with fine pores and no freckles, small gold stud earrings, white tank top, light denim '
         'dungaree shorts, bare arms, white sneakers, no hat, no gloves. She is the only person in the shot. ')
HANDS_V = ('No face and no body: only her bare fingertips and wrists reach into the frame, natural skin, no '
           'gloves, five fingers on each hand. ')
NOBODY = 'No person, no hands and no human body is visible at any moment. '
DO_RULES = ('The actions follow one another without pause and fill the whole 10 seconds; the last action is '
            'still going on in the final frame. Every object that moves is moved by her own hands. She never '
            'stands idle, waits or sways, and never bends over toward the camera.')
TRELLIS_V = ('One A-frame trellis of light wooden posts covered with galvanised square wire mesh stands on a long '
             'cedar raised bed along the light fence, on beige paving. ')
TEN = ('Exactly ten small round dark green striped watermelons, each resting in its own coloured cotton hammock '
       'sling tied to the mesh, each still on its own curly stem. ')

# (stt, slug, khung_dau, khung_cuoi, prompt)
SHOTS = [
 (1, 'c1-gieo', 'eg35-K0-gieo.png', '', video(
   HANDS_V,
   'Close-up of a weathered wooden potting bench: a tray of six small brown paper pots of dark moist mix, a '
   'saucer of glossy black watermelon seeds and a clear spray bottle, exactly as in the start frame. ' + SEEDS,
   ['her fingertips press the second seed, pointed end down, about 2 cm into the first pot',
    'she pinches the mix over both seeds and smooths the surface flat',
    'she takes two more seeds from the saucer and presses them into the second pot the same way, then covers them',
    'she picks up the spray bottle and is misting both pots with water'],
   'Each seed moves only between her fingertips and stays where she presses it; seeds never multiply on the '
   'saucer or in the pots. Soil moves only where her fingers push it. Nothing sprouts.',
   'No face in the shot.', DO_RULES,
   'Soft crumble of moist soil, fingertips patting earth, the hiss of a spray bottle, quiet garden birds; no '
   'speech, no music.',
   'no sprouts, no seedlings, no red fruit flesh on the seeds, no seeds multiplying'),
  ),
 (2, 'c2-nay-mam', 'eg35-K0a-chau.png', 'eg35-K0b-mam.png', video(
   NOBODY,
   'Macro close-up at soil level of ONE small brown paper pot of dark moist mix, exactly as in the start frame; '
   'two tiny dimples where two watermelon seeds lie buried.',
   ['the soil surface lifts and cracks open at exactly the two dimples',
    'at each crack a pale green stem bent into a hook pushes up out of the soil',
    'the hooks straighten up, each lifting a glossy black seed coat clinging to the tip of the folded seed leaves',
    'the two oval seed leaves of each seedling spread open, one black seed coat slips off and drops onto the '
    'soil, and the first tiny lobed true leaf begins to appear, as in the end frame'],
   'Seedling time-lapse: exactly TWO seedlings come up, only at the two dimples; they only grow taller and open '
   'step by step and are never replaced or doubled. The pot and the camera never move.',
   'No face in the shot.',
   'No person ever enters. The growth is continuous and smooth.',
   'Quiet garden birds and a soft breeze only; no speech, no music.',
   'no hands, no third seedling, no seedlings outside the dimples, no flowers, no fruit, no pot moving'),
  ),
 (3, 'c3-tia', 'eg35-K0c-tia.png', '', video(
   HANDS_V,
   'Macro close-up of the same brown paper pot with two young watermelon seedlings: the left one big and strong, '
   'the right one smaller. Her hand holds small pointed garden snips open at the soil line of the smaller right '
   'seedling, exactly as in the start frame.',
   ['the snips close and cut the stem of the smaller right seedling cleanly at the soil line',
    'her fingertips lift the cut seedling away out of the frame',
    'she gently firms the soil around the remaining strong left seedling with two fingertips',
    'she is smoothing the soil surface around its stem'],
   'Only the smaller right seedling is cut; the strong left seedling stays standing untouched in its place the '
   'whole time and never changes. Soil moves only where her fingers press.',
   'No face in the shot.', DO_RULES,
   'A soft snip of garden scissors, crumble of moist soil, quiet garden birds; no speech, no music.',
   'no pulling roots out, no second cut, no new seedlings appearing, no strong seedling disappearing'),
  ),
 (4, 'c4-dung-gian', 'eg35-K4-dung-gian.png', '', video(
   ELISE,
   'Sunny backyard: an A-frame of light wooden posts stands on a long cedar raised bed of bare loosened soil '
   'along the light fence; its far side is covered with wire mesh, its near side is still open. She holds one flat '
   'panel of galvanised square wire mesh upright beside the open side, exactly as in the start frame.',
   ['she lifts the mesh panel and lays it flat against the open sloping side of the frame',
    'she holds it in place with one hand and loops a black zip tie around the mesh and the top corner post',
    'she pulls the zip tie tight',
    'she is fastening a second zip tie at the bottom corner'],
   'There is exactly one mesh panel in her hands; it keeps its size and shape and stays where she sets it. Zip '
   'ties appear only from her pocket. The wooden frame never moves.',
   'Focused, then a small satisfied smile.', DO_RULES,
   'Metallic rattle of wire mesh, the zip of cable ties, quiet garden birds; no speech, no music.',
   'no second mesh panel, no plants, no seedlings, no melons, no frame changing shape'),
  ),
 (5, 'c5-trong', 'eg35-K5-trong.png', 'eg35-K5b-tuoi.png', video(
   ELISE,
   'Sunny backyard: the A-frame trellis with bare wire mesh stands on the cedar raised bed; six planting holes '
   'in a row at its foot; a tray of six young watermelon seedlings in brown paper pots and a watering can on the '
   'paving. She holds one seedling in its paper pot above the nearest hole, exactly as in the start frame.',
   ['she sets the seedling into the hole pot and all, and firms the soil around the paper pot with her hands',
    'she takes the next seedling from the tray and plants it in the next hole the same way',
    'she picks up the galvanised watering can',
    'she is watering the base of the planted seedlings with a gentle shower, as in the end frame'],
   'Each seedling goes into its own hole only from her hands, pot and all, and stays there; seedlings never '
   'appear in holes by themselves and nothing grows. The trellis mesh stays bare.',
   'Calm and happy.', DO_RULES,
   'Crumble of soil, a soft patter of water from a watering can, quiet garden birds; no speech, no music.',
   'no vines, no melons, no slings, no plants growing, no seedlings appearing by themselves'),
  ),
 (6, 'c6-dan-day', 'eg35-K6-dan-day.png', '', video(
   ELISE,
   'Sunny backyard: young watermelon vines cover the lower half of the A-frame trellis mesh, with small yellow '
   'flowers; the upper half is bare. She stands at the right end of the trellis threading the tip of a loose vine '
   'through a square of the mesh, exactly as in the start frame.',
   ['she threads the vine tip through the mesh square and tucks it behind the wire',
    'she wraps a curly tendril of the same vine around a wire with her fingertips',
    'she lifts a second loose vine from the bed and guides it up onto the mesh',
    'she is tucking that second vine tip through a higher square'],
   'Vines move only where her fingers guide them; leaves and flowers never multiply. No fruit, no slings.',
   'Gentle and focused, small smile.', DO_RULES,
   'Soft rustle of leaves, faint ring of wire, quiet garden birds; no speech, no music.',
   'no watermelons, no fabric slings, no vines growing during the shot'),
  ),
 (7, 'c7-vong', 'eg35-K7-vong.png', '', video(
   HANDS_V,
   'Close-up at chest height in front of the trellis: one grapefruit-sized dark green striped watermelon hangs '
   'on its short curly stem against the wire mesh among lobed leaves; her two hands hold a strip of pale blue '
   'cotton fabric stretched under the fruit, exactly as in the start frame.',
   ['she lifts the fabric up under the watermelon so it cradles the fruit',
    'she ties the left end of the fabric to the wire mesh with a knot',
    'she ties the right end to the mesh the same way',
    'she lets go and the watermelon settles gently into the sling, which sags like a little hammock; her '
    'fingertips are smoothing the cloth'],
   'There is exactly one watermelon and one strip of fabric; the fruit stays attached to its stem and never '
   'changes size. The fabric moves only where her hands move it.',
   'No face in the shot.', DO_RULES,
   'Soft rustle of cotton and leaves, a faint ring of the wire mesh, quiet garden birds; no speech, no music.',
   'no second watermelon, no second sling, no fruit detaching or falling'),
  ),
 (8, 'c8-thanh-qua', 'eg35-K8-thanh-qua.png', '', video(
   NOBODY,
   'Sunny backyard: ' + TRELLIS_V + 'The vines cover the whole mesh. ' + TEN + 'Exactly as in the start frame.',
   ['a light breeze stirs the big lobed leaves',
    'the watermelons sway very gently in their slings',
    'a bee drifts past a yellow flower',
    'sunlight flickers over the striped fruit as the leaves keep moving softly'],
   'Nothing grows, appears or disappears: the ten watermelons, the slings and the vines stay exactly as in the '
   'start frame and only sway.',
   'No face in the shot.', 'No person ever enters. The camera stays fixed.',
   'Soft breeze in the leaves, a faint bee buzz, quiet garden birds; no speech, no music.',
   'no hands, no person, no new watermelons, no fruit falling, no slings changing colour'),
  ),
 (9, 'c9-hai', G, '', video(
   ELISE,
   'Sunny backyard: ' + TRELLIS_V + 'The vines cover the whole mesh. ' + TEN + 'She stands on the right of the '
   'trellis, her near hand under the watermelon in the pale blue sling, garden pruners in her dungaree pocket, '
   'exactly as in the start frame.',
   ['she pats the watermelon in the pale blue sling twice, and it bobs gently in the cloth while it stays '
    'resting in the sling',
    'she takes the pruners from her pocket with one hand while the watermelon is STILL resting in the sling and '
    'still attached to its stem',
    'with the fruit still in the sling, she snips through the short stem above the watermelon; the cut stem '
    'end is clearly separated',
    'only now, after the stem is cut, she lifts the watermelon out of the sling with both hands and holds it '
    'up toward the camera with a proud smile'],
   'ORDER IS STRICT: the watermelon never leaves the sling and is never held in her hands before the stem is '
   'cut. Only that one watermelon is cut and lifted; the other nine stay in their slings. The pale blue sling stays '
   'tied to the mesh, empty, after she lifts the fruit. Nothing appears or multiplies.',
   'Playful, then proud happy smile at the camera.', DO_RULES,
   'Soft pats on a watermelon, a crisp snip of pruners, rustle of leaves, quiet garden birds; no speech, no music.',
   'no third hand, no melon falling, no second melon picked, no slings untying themselves, no lifting the melon '
   'before cutting, no zoom or jump to a closer framing'),
  ),
 (10, 'c10-bo', 'eg35-K10-bo-qua.png', '', video(
   HANDS_V,
   'Close-up of a wooden cutting board on a potting bench in the backyard: one whole small striped watermelon; '
   'one hand steadies it, the other rests a large kitchen knife on top, exactly as in the start frame.',
   ['the knife cuts straight down through the middle of the watermelon',
    'the two halves fall open, revealing bright juicy red flesh with black seeds and a thin white rind',
    'a little juice runs onto the board',
    'her fingertips lift one half slightly to show the red flesh to the camera'],
   'Exactly one watermelon becomes exactly two halves; the flesh is red with black seeds, the rind dark green.',
   'No face in the shot.', DO_RULES,
   'A crisp crunch of a knife through watermelon rind, a juicy split, quiet garden birds; no speech, no music.',
   'no second watermelon, no yellow flesh, no extra knife'),
  ),
]

VIDEO_FIELDS = ['stt', 'doan', 'luu_tai', 'khung_dau', 'khung_cuoi', 'anh_tham_chieu', 'prompt',
                'am_thanh', 'dung_giay', 'che_do', 'cat_tu', 'cat_den', 'chuyen_canh', 'chu']
# Ban cat 1 (2026-11-25, sau khi xem tay 10 clip). (clip, cat_tu, cat_den, che_do, chu, chuyen_canh -> canh ke).
# c1 hat chua lap kin -> tua 2x; c3 sau 2,8s tay nho goc; c4, c9 nhay khung o ~2s; c8 tu 6s qua rot khoi vong.
EDIT = [
 (9, 0.0, 1.9, 'cat', 'Yes, they need hammocks.', 'mo'),
 (1, 0.0, 8.0, 'tang_toc', 'Day 1: 2 seeds per pot', 'mo_dai'),
 (2, 1.0, 4.5, 'cat', 'Day 4: cracking through', 'mo'),
 (2, 4.5, 8.0, 'cat', 'Day 7: seed leaves', 'mo_dai'),
 # (3, 0.0, 2.8, 'cat', 'Keep the strongest one', 'mo_dai'),  # chu du an 2026-11-25: bo canh tia cay
 (4, 2.0, 9.0, 'tang_toc', 'Meanwhile: the trellis', 'mo_dai'),
 (5, 1.0, 9.0, 'tang_toc', '3 weeks later: planted, pot and all', 'mo_dai'),
 (6, 1.0, 4.5, 'cat', '4 weeks later: climbing', 'mo'),
 (7, 2.5, 7.5, 'cat', "Why? So the vine won't snap.", 'mo_dai'),
 (8, 0.5, 4.0, 'cat', '2 months later', 'mo'),
 (9, 4.0, 9.0, 'cat', '', 'mo'),
 (10, 0.5, 6.0, 'cat', '', ''),
]
FACE = ('c4-dung-gian', 'c5-trong', 'c6-dan-day', 'c9-hai')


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
                 anh_tham_chieu=A if slug in FACE else '', prompt=pr, am_thanh='Theo muc AUDIO trong prompt',
                 dung_giay=10, che_do='cat', cat_tu=0, cat_den='', chuyen_canh='', chu='')
            for n, slug, d, c, pr in SHOTS]
    write_csv('gen-video.csv', VIDEO_FIELDS, vids)
    edit, total = [], 0.0
    for shot, (src, t0, t1, mode, label, trans) in enumerate(EDIT, 1):
        row = vids[src - 1].copy()
        out = (t1 - t0) / (2 if mode == 'tang_toc' else 1)
        row.update(stt=shot, cat_tu=t0, cat_den=t1, dung_giay=round(out, 3), che_do=mode, chuyen_canh=trans, chu=label)
        edit.append(row)
        total += out
    if not (EP / 'ghep.csv').exists():
        write_csv('ghep.csv', VIDEO_FIELDS, edit)
    print(f'{len(rows)} image prompts; {len(vids)} clips; first edit {total:g}s')


if __name__ == '__main__':
    main()
