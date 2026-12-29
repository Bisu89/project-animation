"""Đổi prompt Muse của các clip CHƯA gen sang cấu trúc mục (theo .claude/skills/marek-training/prompt-chuan.md, 2026-11-10).

  python muse_prompt.py            # đổi mọi clip chưa có file trong media/muse/
  python muse_prompt.py --dry      # chỉ in thử 1 prompt

Cấu trúc: CHARACTER / SCENE / LIGHT / CAMERA / SHOTS (theo giây) / EXPRESSION / STYLE / AUDIO / NEGATIVE.
Prompt cũ giữ ở trường `promptOld`. Clip đã có file thì không đụng (để còn đối chiếu bản đã gen).
Sau khi chạy: garden_ep.py validate/views/csv --wave N, rồi muse_csv.py --wave N.
"""
import argparse, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "episodes", "EP01", "shots.json")
MUSE = os.path.join(ROOT, "episodes", "EP01", "media", "muse")

CHAR = ("Elise, the same adult woman as the reference image and the start frame — about 25, light brown hair in a neat low bun with a few loose "
        "face-framing strands, small gold hoop earrings, a fine gold pendant necklace; camouflage short bib overalls (green-olive, dark-brown and "
        "muted-tan woodland pattern, two shoulder straps with small metal buckles) over a fitted vivid orange sleeveless V-neck tank top, bare "
        "arms, short white ankle socks and white low-top sneakers{g}. Natural realistic skin with fine pores, no freckles. Only this one woman is "
        "ever in the scene.")
CHAR_HANDS = ("Only Elise's hands and bare forearms are in the shot, exactly as in the start frame{g}. Natural skin, no freckles, no sleeves. "
              "Her body and face stay out of frame.")
SCENE = ("Exactly the place shown in the start frame{end}: a fictional American suburban backyard — light-grey lap-sided single-storey house with "
         "a wooden deck, weathered cedar privacy fence, grey garden shed, mowed lawn and a bare-soil vegetable area with cedar raised beds. Keep "
         "every object, its size, colour and position exactly as in the start frame.")
# sân ngày 1 trước khi dọn: không được nhắc luống gỗ / cỏ đã cắt (Muse sẽ vẽ thêm)
SCENE_WILD = ("Exactly the place shown in the start frame{end}: a fictional American suburban backyard before any work — light-grey "
              "lap-sided single-storey house with a wooden deck, weathered cedar privacy fence, grey garden shed, and an overgrown yard of "
              "knee-high grass, weeds and blackberry canes; no raised beds, no dug soil. Keep every object, its size, colour and position "
              "exactly as in the start frame.")
SCENE_KITCHEN = ("Exactly the place shown in the start frame{end}: the small cosy kitchen of the same grey house — white farmhouse sink "
                 "under a white small-paned window looking out on the backyard with two cedar raised beds, butcher-block counters, cream "
                 "cabinets, open wooden shelves with glass jars, a gas range with a black cast-iron pot, a scrubbed wooden table. Keep every "
                 "object, its size, colour and position exactly as in the start frame.")
APRON = " Over the outfit she wears a plain beige cotton bib apron tied at the waist, the whole shot."
WILD_WORDS = ("overgrown", "knee-high", "long grass", "blackberry", "long dry grass")
CAMERA = ("Fixed camera, exactly the framing of the start frame, no zoom, no pan, no tilt. One continuous shot, no internal cut, no change of "
          "camera angle.")
STYLE = "Photorealistic real live-action footage, natural real-time speed, horizontal 16:9, cinematic cozy documentary look, natural colours."
AUDIO = "Natural ambient sound only: the real sound of the action, soft garden birds and light wind; no music, no speech, no narration."
NEG = ("no facial drift or identity change between frames, no change of hairstyle or outfit, no sleeves or jacket appearing, no gloves appearing "
       "or disappearing, no extra or malformed fingers, no extra limbs, no tool changing shape, colour or size, no objects appearing, multiplying "
       "or vanishing by themselves, no soil, seeds, grass or plants growing or moving by themselves, no raised bed changing size or shape, no "
       "second person, no camera movement, no internal cut, no slow motion, no text, no letters on labels or packets, no watermark, no logo")

TAIL_RE = re.compile(r"\s+The (yard|garden|plank|board|house)[^.]*?stay exactly the same;.*$", re.S)
NOPERSON = "No person in the shot at any time: an empty, still backyard."


def action_of(prompt):
    p = prompt
    for key in ("no other person appears. ", "Only her hands and forearms are in the shot. ", "No person ever appears. "):
        if key in p:
            p = p.split(key, 1)[1]
            break
    else:
        return None
    m = TAIL_RE.search(p)
    return p[:m.start()].strip() if m else None


def light_of(shot, start_file):
    for k in shot.get("promptImage") or []:
        if k["file"] == start_file:
            m = re.search(r"Light: [^.]*\.", k["prompt"])
            if m:
                return m.group(0)[7:].strip()
    for k in shot.get("promptImage") or []:
        m = re.search(r"Light: [^.]*\.", k["prompt"])
        if m:
            return m.group(0)[7:].strip()
    return "soft natural daylight matching the start frame, no change of light during the shot."


def gloves(prompt, start_prompt=""):
    txt = prompt + " " + start_prompt
    if "bare hands" in prompt or "Her bare" in start_prompt or "bare right hand" in start_prompt or "bare fingertips" in start_prompt or "her bare hands" in start_prompt:
        return ", bare hands (no gloves)"
    if "leather gardening gloves" in txt or "gloved hand" in start_prompt.lower() or "Gloved hands" in start_prompt:
        return ", tan brown leather gardening gloves on both hands for the whole shot"
    return ""


def start_prompt_of(shot, start_file):
    imgs = [k for k in (shot.get("promptImage") or []) if "-P-" not in k["file"]]
    for k in imgs:
        if k["file"] == start_file:
            first = imgs[0]["prompt"] if imgs else ""
            return k["prompt"] if ("bare" in k["prompt"] or "glove" in k["prompt"].lower()) else k["prompt"] + " " + first
    return ""


def build(shot, c):
    old = c.get("promptOld") or c["prompt"]
    act = action_of(old)
    if not act:
        return None
    if "No person ever appears" in old:
        hands = None
    else:
        hands = "Only her hands and bare forearms" in old or "Only her hands and forearms are in the shot" in old
    g = gloves(old, start_prompt_of(shot, c["start"]))
    e = c["editSeconds"]
    end = c.get("end")
    shot_txt = " ".join((x.get("promptOld") or x.get("prompt", "")) for x in shot.get("promptVideo") or []) + " " + start_prompt_of(shot, c["start"])
    wild = any(w in shot_txt for w in WILD_WORDS)
    kitchen = shot.get("cameraId") == "KITCHEN"
    if hands is None:
        tail = f"  {e:g}-10.0s: the scene stays calm; only mist, grass, leaves and small birds move; nobody enters the frame."
    else:
        tail = (f"  {e:g}-10.0s: she continues the same action calmly and naturally" + (", ending exactly like the end frame" if end else "")
                + "; nothing new appears, no new task starts.")
    lines = [
        "CHARACTER: " + NOPERSON if hands is None else "CHARACTER: " + (CHAR_HANDS if hands else CHAR).format(g=("; " + g[2:]) if (hands and g) else g)
        + (APRON if kitchen and hands is False else ""),
        "SCENE: " + (SCENE_KITCHEN if kitchen else SCENE_WILD if wild else SCENE).format(end=" and end frame" if end else ""),
        "LIGHT: " + light_of(shot, c["start"]) + " The light does not change during the shot.",
        "CAMERA: " + CAMERA,
        "SHOTS:",
        f"  0.0-{e:g}s: {act}",
        tail,
    ]
    if hands is False:
        lines.append("EXPRESSION: calm, focused, a small natural smile now and then; her face stays the same in every frame.")
    rules = ("RULES: Nobody ever enters the frame: no person, no hands, no animals except small birds. Nothing is moved, placed or added."
             if hands is None else
             "RULES: Every object that moves is carried or placed by her own hands, one at a time. She never stands idle or sways.")
    neg = NEG + (", no person, figure or silhouette appearing at any moment" if hands is None else "")
    neg += ", no raised beds, no wooden frames, no dug soil appearing" if wild else ""
    lines += [rules, "STYLE: " + STYLE, "AUDIO: " + AUDIO, "NEGATIVE: " + neg + ".", "Duration: 10 seconds."]
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    d = json.load(open(P, encoding="utf-8"))
    done = set(os.listdir(MUSE)) if os.path.isdir(MUSE) else set()
    changed, failed = 0, []
    for s in d["shots"]:
        for c in s.get("promptVideo") or []:
            if c["outputFile"] in done or c.get("reuseFile"):
                continue
            new = build(s, c)
            if not new:
                failed.append(c["clipId"])
                continue
            if a.dry:
                print(c["clipId"]); print(new); return
            c.setdefault("promptOld", c["prompt"])
            c["prompt"] = new
            c["promptFormat"] = "sections-2026-11-10"
            changed += 1
    if not a.dry:
        json.dump(d, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("đổi", changed, "clip; không tách được:", failed)


if __name__ == "__main__":
    main()
