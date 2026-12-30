"""Dung EP35 (dua hau nam vong), xuat 48 fps, noi bang xfade.

Theo .claude/skills/muse-video/dung-render.md:
- clip Muse 24 fps; xuat 48 fps de tron hai toc do ma khong giat:
  che_do `tang_toc` = dung 2x, moi khung goc dung DUNG MOT LAN (khong vut khung);
  che_do `cat` = 1x, moi khung goc nhan doi deu (24 -> 48 la boi so nguyen nen khong giat);
  khong dung he so le nao khac;
- noi hai canh cung khung hinh bang hoa 0,25s (`mo`), nhay thoi gian bang hoa 0,5s (`mo_dai`),
  vi Muse khong bao gio dung dung khung cuoi nen cat cung se giat;
- doan hoa lay DUOI DU cua canh truoc nen tong thoi luong = tong cot dung_giay;
- chuan hoa am luong tung canh ve -18 LUFS truoc khi ghep, roi loudnorm toan bai.

Chay: python -X utf8 content/elise-garden/scripts/dung_tap35.py [--csv ghep.csv] [--out final.mp4] [--check]
"""
import argparse
import csv
import json
import subprocess
from pathlib import Path

EP = Path(__file__).resolve().parents[1] / 'ep35-watermelon-hammock'
SRC_FPS = 24
FPS = 48
W, H = 1080, 1920
FONT = 'C\\:/Windows/Fonts/arial.ttf'
FADE = {'': 0.0, 'cat': 0.0, 'mo': 0.25, 'mo_dai': 0.5}


def run(args, **kw):
    r = subprocess.run(args, capture_output=True, text=True, encoding='utf-8', errors='replace', **kw)
    if r.returncode:
        raise SystemExit(' '.join(args[:6]) + '\n' + (r.stderr or '')[-4000:])
    return r


def probe(path):
    info = json.loads(run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json',
                           str(path)]).stdout)
    v = next(s for s in info['streams'] if s['codec_type'] == 'video')
    num, den = map(int, v['r_frame_rate'].split('/'))
    return dict(fps=num / den, duration=float(info['format']['duration']),
                has_audio=any(s['codec_type'] == 'audio' for s in info['streams']))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--csv', default='ghep.csv')
    ap.add_argument('--out', default='final.mp4')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()

    with (EP / a.csv).open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    missing = sorted({r['luu_tai'] for r in rows if not (EP / r['luu_tai']).exists()})
    if missing:
        raise SystemExit('Thieu clip nguon:\n' + '\n'.join(missing))

    segs = []
    for i, row in enumerate(rows):
        src = EP / row['luu_tai']
        info = probe(src)
        if abs(info['fps'] - SRC_FPS) > .01:
            raise SystemExit(f'Clip khong phai 24 fps goc: {src.name} ({info["fps"]:.3f})')
        trans = (row.get('chuyen_canh') or '').strip()
        if trans not in FADE:
            raise SystemExit(f'chuyen_canh la khong hieu: {trans!r} (canh {row["stt"]})')
        if i == len(rows) - 1 and FADE[trans]:
            raise SystemExit('Canh cuoi khong duoc co chuyen_canh')
        mode = (row.get('che_do') or 'cat').strip()
        if mode not in ('cat', 'tang_toc'):
            raise SystemExit(f'che_do la khong hieu: {mode!r} (canh {row["stt"]})')
        speed = 2 if mode == 'tang_toc' else 1
        fade_frames = round(FADE[trans] * FPS)                  # khung XUAT
        frames = round(float(row['dung_giay']) * FPS)           # khung XUAT
        start = round(float(row['cat_tu'] or 0) * SRC_FPS)      # khung NGUON
        src_frames = (frames + fade_frames) * speed // 2        # 48 fps xuat: 1x can 1/2, 2x can 1 khung nguon
        used = frames * speed // 2
        if row.get('cat_den') and abs(start + used - round(float(row['cat_den']) * SRC_FPS)) > 1:
            raise SystemExit(f'cat_tu/cat_den/dung_giay/che_do khong khop o canh {row["stt"]}')
        need = (start + src_frames) / SRC_FPS
        if need > info['duration'] + .03:
            raise SystemExit(f'Khong du doan sach: {src.name} can {need:.2f}s, co {info["duration"]:.2f}s')
        segs.append(dict(shot=int(row['stt']), source=str(src), start_frame=start, frames=frames,
                         speed=speed, src_frames=src_frames, fade_frames=fade_frames, fade=fade_frames / FPS, label=(row.get('chu') or '').strip(),
                         has_audio=info['has_audio'], crop=(row.get('crop') or '').strip()))

    total = sum(s['frames'] for s in segs)
    print(f'{len(segs)} canh, {total / FPS:.3f}s hinh o {FPS} fps, '
          f'{sum(1 for s in segs if s["fade_frames"])} cho hoa')
    if a.check:
        for s in segs:
            print(f"  canh {s['shot']}: {s['frames'] / FPS:.2f}s ({s['speed']}x) + duoi du {s['fade']:.2f}s"
                  f"{'  chu: ' + s['label'] if s['label'] else ''}")
        return

    work = EP / 'video' / '_render33'
    work.mkdir(parents=True, exist_ok=True)
    parts = []
    for i, s in enumerate(segs):
        length_frames = s['frames'] + s['fade_frames']
        length = length_frames / FPS
        vf = f"trim=start_frame={s['start_frame']}:end_frame={s['start_frame'] + s['src_frames']},"
        if s['speed'] == 2:
            vf += 'setpts=N/(48*TB),'            # moi khung goc dung mot lan o 48 fps
        else:
            vf += 'setpts=N/(24*TB),fps=48,'     # 24 -> 48: moi khung nhan doi deu
        if s['crop']:
            vf += 'crop=' + s['crop'] + ','
        vf += (f'scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,'
               f'crop={W}:{H},setsar=1')
        if s['label']:
            # drawtext: ':' tach tham so nen phai escape (giong duong dan font); dau nhay thang doi sang nhay cong.
            text = s['label'].replace('\\', '\\\\').replace(':', '\\:').replace("'", '’')
            vf += (f",drawtext=fontfile='{FONT}':text='{text}':fontcolor=white:fontsize=56:"
                   'box=1:boxcolor=black@0.45:boxborderw=16:x=(w-tw)/2:y=1450:'
                   f"enable='between(t,0.15,{s['frames'] / FPS - .1:.3f})'")
        cmd = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', s['source']]
        if s['has_audio']:
            af = (f"atrim=start={s['start_frame'] / SRC_FPS}:duration={s['src_frames'] / SRC_FPS},"
                  'asetpts=PTS-STARTPTS,' + ('atempo=2,' if s['speed'] == 2 else '') +
                  'loudnorm=I=-18:TP=-2:LRA=7,aresample=48000,apad,'
                  f'atrim=duration={length},afade=t=in:d=0.04,'
                  f'afade=t=out:st={max(0, length - .04):.3f}:d=0.04')
            cmd += ['-map', '0:v:0', '-map', '0:a:0', '-af', af]
        else:
            cmd += ['-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-map', '0:v:0', '-map', '1:a:0']
        part = work / f'{i:02d}.mp4'
        cmd += ['-vf', vf, '-t', f'{length:.6f}', '-r', str(FPS), '-c:v', 'libx264', '-crf', '18',
                '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
                '-ar', '48000', '-ac', '2', str(part)]
        run(cmd)
        parts.append(part)

    # Chuoi xfade/acrossfade: offset tich luy, doan hoa an vao duoi du cua canh truoc.
    vlab, alab = '[0:v]', '[0:a]'
    chain = []
    acc = (segs[0]['frames'] + segs[0]['fade_frames']) / FPS
    for i in range(1, len(segs)):
        fade = segs[i - 1]['fade']
        dur = (segs[i]['frames'] + segs[i]['fade_frames']) / FPS
        vo, ao = f'[v{i}]', f'[a{i}]'
        if fade:
            chain.append(f'{vlab}[{i}:v]xfade=transition=fade:duration={fade:.4f}:'
                         f'offset={acc - fade:.6f}{vo}')
            chain.append(f'{alab}[{i}:a]acrossfade=d={fade:.4f}:c1=tri:c2=tri{ao}')
        else:
            chain.append(f'{vlab}[{i}:v]concat=n=2:v=1:a=0{vo}')
            chain.append(f'{alab}[{i}:a]concat=n=2:v=0:a=1{ao}')
        acc += dur - fade
        vlab, alab = vo, ao

    graph = work / 'filter.txt'
    graph.write_text(';'.join(chain), encoding='utf-8')
    merged = work / 'merged.mp4'
    cmd = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y']
    for p in parts:
        cmd += ['-i', str(p)]
    cmd += ['-/filter_complex', str(graph), '-map', vlab, '-map', alab,
            '-r', str(FPS), '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p',
            '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2',
            '-t', f'{total / FPS:.6f}', str(merged)]
    run(cmd)

    # Loudnorm hai luot cho ca bai.
    analysis = run(['ffmpeg', '-hide_banner', '-i', str(merged), '-vn',
                    '-af', 'loudnorm=I=-16:TP=-2.5:LRA=11:print_format=json', '-f', 'null', '-'])
    m = json.JSONDecoder().raw_decode(analysis.stderr[analysis.stderr.rfind('{'):])[0]
    af = ('loudnorm=I=-16:TP=-2.5:LRA=11:'
          f"measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
          f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    final = EP / 'video' / a.out
    final.parent.mkdir(parents=True, exist_ok=True)
    run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', str(merged),
         '-c:v', 'copy', '-af', af, '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2',
         '-movflags', '+faststart', str(final)])
    final.with_suffix('.timeline.json').write_text(
        json.dumps(dict(fps=FPS, duration=total / FPS, segments=segs), ensure_ascii=False, indent=2),
        encoding='utf-8')
    print(final)


if __name__ == '__main__':
    main()
