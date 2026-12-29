"""Dựng EP01 bằng ffmpeg ở 24 fps gốc của Muse (không đổi khung -> không giật).

  python render_ffmpeg.py --from SQ02 --to SQ07 --out ../episodes/EP01/video/ep01-ban-xem-sq02-sq07.mp4

Đọc timeline do build_timeline.py sinh (long-form/dung/src/timeline.ts) + clip gốc trong media/muse/.
- Hình: mỗi clip cắt đúng [in, in+slot(+đuôi hòa)] (tpad giữ khung cuối nếu lỡ vượt cuối file -> không kẹt xfade), scale 1920x1080, nối bằng xfade (hòa) hoặc cắt (xfade 1 khung).
- Đổi ngày ('den'): mờ từ đen 0,5 s.
- Tiếng: tiếng gốc từng clip, mờ 0,08 s ở mép; hạ tự động (sidechain) khi có lời dẫn; chuẩn hóa -16 LUFS.
- Chữ: Day N, nhãn AI.
Dựng từng SQ rồi nối (-c copy), nên không tốn RAM.
"""
import argparse, json, os, re, subprocess, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.abspath(os.path.join(ROOT, "..", "..", ".."))
EP = os.environ.get("EG_EP", "EP01")             # EG_EP=EP02 python render_ffmpeg.py ...
MUSE = os.path.join(ROOT, "episodes", EP, "media", "muse")
TL = os.path.join(ROOT, "dung", "src", "timeline.ts" if EP == "EP01" else f"timeline_{EP.lower()}.ts")
VO_DIR = os.path.join(ROOT, "dung", "public")
FPS_TL, FPS = 30, 24
FADE_S = {"mo": 0.25, "mo_dai": 1.0}
FONT = "C\\:/Windows/Fonts/georgia.ttf"

t = open(TL, encoding="utf-8").read()
grab = lambda n: json.loads(re.search(n + r" = (\[.*?\]) as const", t, re.S).group(1))
CLIPS, VO, SEQS, OVL = grab("CLIPS"), grab("VO"), grab("SEQS"), grab("OVERLAYS")
dec = json.load(open(os.path.join(ROOT, "episodes", EP, "media", "edit_decisions.json"), encoding="utf-8"))["clips"]


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        raise SystemExit(r.stderr[-3000:])


def esc(s):
    return s.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’").replace(",", "\\,")


def render_seq(seq, out):
    a, b = seq["from"], seq["from"] + seq["dur"]
    cl = [c for c in CLIPS if a <= c["from"] < b]
    cl.sort(key=lambda c: c["from"])
    S = lambda f: f / FPS_TL
    seq_len = S(seq["dur"])
    inputs, vf, af, extra = [], [], [], []
    # overlap each clip needs into the next one
    for i, c in enumerate(cl):
        nxt = cl[i + 1] if i + 1 < len(cl) else None
        d = 1 / FPS
        if nxt and nxt["trans"] in FADE_S and nxt["fadeType"] == "cross":
            d = FADE_S[nxt["trans"]]
        c["_ov"] = d if nxt else 0
        src = os.path.join(MUSE, dec[c["id"]].get("file") or c["id"] + ".mp4")  # "file": dùng lại clip khác
        tin = dec[c["id"]]["in"]
        length = S(c["dur"]) + c["_ov"]
        inputs += ["-ss", f"{tin:.3f}", "-t", f"{length + 0.1:.3f}", "-i", src]
        # "audioFrom": bỏ tiếng gốc (vd Muse tự lồng giọng Việt), lấy tiếng nền từ clip sạch khác
        ain = f"{i}:a"
        af_src = dec[c["id"]].get("audioFrom")
        if af_src:
            ain = f"{len(cl) + len(extra) // 6}:a"
            extra += ["-ss", f"{dec[c['id']].get('audioIn', 0):.3f}", "-t", f"{length + 0.1:.3f}", "-i", os.path.join(MUSE, af_src)]
        v = (f"[{i}:v]fps={FPS},scale=1920:1080:flags=lanczos,setsar=1,format=yuv420p,tpad=stop_mode=clone:stop_duration=2,trim=duration={length:.4f},setpts=PTS-STARTPTS")
        if c["trans"] == "den" or (i == 0 and c["fadeType"] == "black"):
            v += ",fade=t=in:st=0:d=0.5"
        vf.append(v + f"[v{i}]")
        st = S(c["from"] - a)
        af.append(f"[{ain}]aresample=48000,atrim=duration={length:.4f},asetpts=PTS-STARTPTS,afade=t=in:d=0.08,"
                  f"afade=t=out:st={max(length - 0.08, 0):.3f}:d=0.08,adelay={int(st * 1000)}|{int(st * 1000)}[a{i}]")
    inputs += extra
    # xfade chain
    cur, off = "v0", 0.0
    for i in range(1, len(cl)):
        off += S(cl[i - 1]["dur"])
        d = cl[i - 1]["_ov"]
        typ = "fade"
        vf.append(f"[{cur}][v{i}]xfade=transition={typ}:duration={d:.4f}:offset={off:.4f}[x{i}]")
        cur = f"x{i}"
    # overlays
    draw = []
    for o in OVL:
        if o["from"] + o["dur"] <= a or o["from"] >= b:
            continue
        s0, s1 = S(max(o["from"], a) - a), S(min(o["from"] + o["dur"], b) - a)
        small = "small" in o["pos"]
        size = 26 if small else (84 if "title" in o["pos"] else 44)
        x, y = ("(w-text_w)/2", "(h-text_h)/2") if "title" in o["pos"] else ("80", "60") if o["pos"].startswith("top-left") else (("70", "h-80") if o["pos"].startswith("bottom-left") else ("(w-text_w)/2", "h-90"))
        alpha = f"if(lt(t,{s0}+0.35),(t-{s0})/0.35,if(gt(t,{s1}-0.35),({s1}-t)/0.35,1))"
        draw.append(f"drawtext=fontfile='{FONT}':text='{esc(o['text'])}':fontsize={size}:fontcolor=white:alpha='{alpha}':"
                    f"shadowcolor=black@0.6:shadowx=2:shadowy=2:x={x}:y={y}:enable='between(t,{s0},{s1})'")
    if seq is SEQS_RANGE[0]:
        draw.append(f"drawtext=fontfile='{FONT}':text='AI-generated visualization':fontsize=26:fontcolor=white:alpha='if(lt(t,3.6),1,(4-t)/0.4)':"
                    f"shadowcolor=black@0.6:shadowx=2:shadowy=2:x=70:y=h-80:enable='between(t,0,4)'")
    vf.append(f"[{cur}]" + (",".join(draw) if draw else "null") + f",trim=duration={seq_len:.4f}[vout]")
    # audio: clips bus + VO with sidechain ducking
    n = len(cl)
    vo = [v for v in VO if a <= v["from"] < b]
    af.append("".join(f"[a{i}]" for i in range(n)) + f"amix=inputs={n}:normalize=0:dropout_transition=0,atrim=duration={seq_len:.4f},"
              # tiếng nền Muse rất nhỏ (trung bình -33..-43 dB) nhưng có đỉnh to: nén đỉnh rồi bù +15 dB, chặn trần -6 dB
              f"acompressor=threshold=0.02:ratio=6:attack=5:release=250:makeup=6,alimiter=limit=0.5:level=disabled[bus]")
    if vo:
        for j, v in enumerate(vo):
            k = n + len(extra) // 6 + j
            inputs += ["-i", os.path.join(VO_DIR, v["src"].replace("/", os.sep))]
            st = int(S(v["from"] - a) * 1000)
            af.append(f"[{k}:a]aresample=48000,pan=stereo|c0=c0|c1=c0,volume=1.6,adelay={st}|{st}[vo{j}]")
        af.append("".join(f"[vo{j}]" for j in range(len(vo))) + f"amix=inputs={len(vo)}:normalize=0,apad,atrim=duration={seq_len:.4f},asplit=2[vox][voc]")
        af.append("[bus][voc]sidechaincompress=threshold=0.02:ratio=8:attack=40:release=500[duck]")
        af.append("[duck][vox]amix=inputs=2:normalize=0,apad,atrim=duration=" + f"{seq_len:.4f}[aout]")
    else:
        af.append(f"[bus]apad,atrim=duration={seq_len:.4f}[aout]")
    graph = ";".join(vf + af)
    gfile = out + ".filter.txt"
    open(gfile, "w", encoding="utf-8").write(graph)
    run(["ffmpeg", "-v", "error", "-y", *inputs, "-/filter_complex", gfile, "-map", "[vout]", "-map", "[aout]",
         "-r", str(FPS), "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "192k", "-ar", "48000", out])
    os.remove(gfile)


ap = argparse.ArgumentParser()
ap.add_argument("--from", dest="a", default="SQ02")
ap.add_argument("--to", dest="b", default="SQ07")
ap.add_argument("--out", required=True)
args = ap.parse_args()
ids = [s["id"] for s in SEQS]
SEQS_RANGE = SEQS[ids.index(args.a): ids.index(args.b) + 1]
tmp = tempfile.mkdtemp(prefix="eg-render-")
parts = []
for s in SEQS_RANGE:
    p = os.path.join(tmp, s["id"] + ".mp4")
    print("dựng", s["id"], flush=True)
    render_seq(s, p)
    parts.append(p)
lst = os.path.join(tmp, "list.txt")
open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
joined = os.path.join(tmp, "joined.mp4")
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", joined])
run(["ffmpeg", "-v", "error", "-y", "-i", joined, "-c:v", "copy", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k",
     "-ar", "48000", os.path.abspath(args.out)])
for p in parts + [lst, joined]:
    os.remove(p)
os.rmdir(tmp)
print("xong", args.out)
