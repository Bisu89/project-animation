"""yt_ngach.py - tìm ngách + video đột phá + thumbnail mẫu từ YouTube (không cần API key, dùng yt-dlp).

Lệnh:
  python scripts/yt_ngach.py tim "ukraine russia war" "geopolitics news" [--dai] [--min-view 10000] [--max-tuoi 90]
      Tìm video mới đăng theo từ khóa -> gom theo kênh -> chấm kênh (tuổi kênh, lượt xem TB, view/sub).
  python scripts/yt_ngach.py kenh https://www.youtube.com/@GeoZone [url2 ...] [--n 60] [--nguong 3]
      Lấy N video MỚI NHẤT của kênh -> tìm video đột phá (view >= nguong x trung vị kênh)
      -> tải thumbnail đột phá + ghép contact sheet + đếm từ đặc trưng trong tiêu đề đột phá.

Mạng: mặc định đi qua Chrome profile-3 (cổng 9336) bằng tab ẨN - không bật cửa sổ/tab nào, không đụng tab Muse.
Chrome đó phải đang mở. --cdp 9337 để dùng profile-4, --cdp 0 để dùng mạng thường.

Kết quả ở output/yt-ngach/<ten>/ : bao-cao.md, *.csv, thumbs/, sheet.jpg
Bước chọn tiêu đề/thumbnail mới: đưa bao-cao.md cho Claude/GPT phân tích điểm chung rồi lọc tiêu đề.
"""
import argparse, base64, csv, datetime as dt, io, json, re, statistics, sys, time, urllib.request
from collections import Counter
from pathlib import Path

import yt_dlp

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "output" / "yt-ngach"
STOP = set("""a an the of to in on for and or is are was be with at by from as it its this that his her their
you your we our i my me how why what when who vs vs. just now after before over into out up off new
là và của có cho với một những các được không này đã sẽ thì mà như khi đến từ trong về ra đi""".split())


class BrowserNet:
    """Cho mọi request của yt-dlp đi qua một tab nền của Chrome đang mở (CDP), không động vào tab khác."""

    def __init__(self, port):
        from playwright.sync_api import sync_playwright
        self.pw = sync_playwright().start()
        self.br = self.pw.chromium.connect_over_cdp(f"http://127.0.0.1:{port}")
        self.ctx = self.br.contexts[0]
        self.pages = {}

    # Tab ẩn (hidden target): không có tab/cửa sổ nào hiện lên. Nói chuyện qua Target.sendMessageToTarget.
    def _send(self, sid, method, params, timeout=60):
        self.mid += 1
        mid = self.mid
        self.cdp.send("Target.sendMessageToTarget",
                      {"sessionId": sid, "message": json.dumps({"id": mid, "method": method, "params": params})})
        t0 = time.time()
        while mid not in self.replies:
            if time.time() - t0 > timeout:
                raise TimeoutError(method)
            self.br.contexts[0].pages[0].wait_for_timeout(20) if self.br.contexts[0].pages else time.sleep(0.02)
        r = self.replies.pop(mid)
        if "error" in r:
            raise RuntimeError(r["error"])
        return r["result"]

    def _on_msg(self, ev):
        m = json.loads(ev["message"])
        if "id" in m:
            self.replies[m["id"]] = m

    def _tab(self, origin):
        if origin in self.pages:
            return self.pages[origin]
        if not hasattr(self, "cdp"):
            self.cdp = self.br.new_browser_cdp_session()
            self.cdp.on("Target.receivedMessageFromTarget", self._on_msg)
            self.mid, self.replies = 0, {}
        tid = self.cdp.send("Target.createTarget", {"url": origin + "/robots.txt", "hidden": True})["targetId"]
        sid = self.cdp.send("Target.attachToTarget", {"targetId": tid, "flatten": False})["sessionId"]
        for _ in range(300):
            st = self._send(sid, "Runtime.evaluate", {"expression": "location.origin + '|' + document.readyState",
                                                      "returnByValue": True})["result"].get("value", "")
            if st == origin + "|complete":
                break
            time.sleep(0.1)
        self.pages[origin] = (tid, sid)
        return self.pages[origin]

    def fetch(self, url, method="GET", headers=None, body=None):
        origin = re.match(r"https?://[^/]+", url).group(0)
        tid, sid = self._tab(origin)
        js = """async ({url, method, headers, body}) => {
            const opt = {method, headers, credentials: 'include'};
            if (body !== null) opt.body = Uint8Array.from(atob(body), c => c.charCodeAt(0));
            const r = await fetch(url, opt);
            const b = new Uint8Array(await r.arrayBuffer());
            let s = ''; for (let i = 0; i < b.length; i += 32768) s += String.fromCharCode(...b.subarray(i, i + 32768));
            return {status: r.status, url: r.url, headers: [...r.headers], b64: btoa(s)};
        }"""
        arg = json.dumps({"url": url, "method": method, "headers": headers or {},
                          "body": base64.b64encode(body).decode() if body else None})
        res = self._send(sid, "Runtime.evaluate", {"expression": f"({js})({arg})", "awaitPromise": True,
                                                   "returnByValue": True})
        if "exceptionDetails" in res:
            raise RuntimeError(res["exceptionDetails"].get("exception", {}).get("description", "fetch lỗi"))
        r = res["result"]["value"]
        return r["status"], r["url"], dict(r["headers"]), base64.b64decode(r["b64"])

    def close(self):
        for tid, _ in self.pages.values():
            try:
                self.cdp.send("Target.closeTarget", {"targetId": tid})
            except Exception:
                pass
        self.pw.stop()


NET = None
SKIP_HDR = {"user-agent", "cookie", "accept-encoding", "connection", "host", "origin", "referer", "content-length"}


def bat_cdp(port):
    """Vá yt-dlp để mọi request đi qua trình duyệt."""
    global NET
    from yt_dlp.networking.common import Request, Response
    from yt_dlp.networking.exceptions import HTTPError
    NET = BrowserNet(port)

    def urlopen(self, req):
        if isinstance(req, str):
            req = Request(req)
        hdr = {k: v for k, v in req.headers.items() if k.lower() not in SKIP_HDR}
        st, url, h, data = NET.fetch(req.url, req.method, hdr, req.data)
        resp = Response(io.BytesIO(data), url, h, status=st)
        if st >= 400:
            raise HTTPError(resp)
        return resp

    yt_dlp.YoutubeDL.urlopen = urlopen


def ydl(extra=None):
    o = {"quiet": True, "no_warnings": True, "extract_flat": "in_playlist", "ignoreerrors": True}
    o.update(extra or {})
    return yt_dlp.YoutubeDL(o)


def slug(s):
    return re.sub(r"[^\w-]+", "-", s.lower()).strip("-")[:50] or "x"


def fmt(n):
    if n is None:
        return "?"
    for d, u in ((1e9, "B"), (1e6, "M"), (1e3, "K")):
        if n >= d:
            return f"{n/d:.1f}{u}"
    return str(int(n))


def channel_url(u, tab="videos"):
    u = u.rstrip("/")
    if u.startswith("@"):
        u = "https://www.youtube.com/" + u
    if not re.search(r"/(videos|shorts|streams)$", u):
        u += "/" + tab
    return u


def lay_kenh(url, n, tab="videos"):
    """Trả (info kênh, list video mới nhất trước)."""
    with ydl({"playlistend": n}) as y:
        i = y.extract_info(channel_url(url, tab), download=False) or {}
    vids = [e for e in (i.get("entries") or []) if e and e.get("id")]
    return i, vids


def get_html(url):
    if NET:
        st, _, _, data = NET.fetch(url)
        return data.decode("utf-8", "ignore") if st == 200 else ""
    with urllib.request.urlopen(url, timeout=20) as r:
        return r.read().decode("utf-8", "ignore")


def ngay_dang(video_id):
    """Ngày đăng video, đọc thẳng từ HTML trang xem (không qua player -> không dính kiểm tra bot)."""
    h = get_html(f"https://www.youtube.com/watch?v={video_id}")
    m = re.search(r'"(?:uploadDate|publishDate)":"(\d{4}-\d{2}-\d{2})', h) or \
        re.search(r'itemprop="(?:uploadDate|datePublished)" content="(\d{4}-\d{2}-\d{2})', h)
    return dt.date.fromisoformat(m.group(1)) if m else None


def ngay_lap_kenh(cid):
    """Ngày lập kênh từ trang About ("Joined Mar 5, 2025")."""
    h = get_html(f"https://www.youtube.com/channel/{cid}/about")
    m = re.search(r'"joinedDateText":\{"content":"[^"\d]*([A-Z][a-z]{2} \d{1,2}, \d{4})"', h) or \
        re.search(r'"joinedDateText":\{"runs":\[\{"text":"[^"]*"\},\{"text":"([A-Z][a-z]{2} \d{1,2}, \d{4})"', h)
    if not m:
        return None
    try:
        return dt.datetime.strptime(m.group(1), "%b %d, %Y").date()
    except ValueError:
        return None


def tu_khoa(titles_hot, titles_all, top=15):
    def words(t):
        return [w for w in re.findall(r"[\w']+", t.lower()) if w not in STOP and len(w) > 2 and not w.isdigit()]
    hot = Counter(w for t in titles_hot for w in set(words(t)))
    base = Counter(w for t in titles_all for w in set(words(t)))
    nh, na = max(len(titles_hot), 1), max(len(titles_all), 1)
    rows = []
    for w, c in hot.items():
        if c < 2 and nh > 2:
            continue
        rate_hot, rate_all = c / nh, base[w] / na
        rows.append((w, c, rate_hot / max(rate_all, 1e-9)))
    rows.sort(key=lambda r: (-r[2], -r[1]))
    return rows[:top]


def thumb(video_id, dest):
    for q in ("maxresdefault", "hqdefault"):
        url = f"https://i.ytimg.com/vi/{video_id}/{q}.jpg"
        try:
            if NET:
                st, _, _, data = NET.fetch(url)
                if st != 200:
                    continue
            else:
                with urllib.request.urlopen(url, timeout=20) as r:
                    data = r.read()
            dest.write_bytes(data)
            return True
        except Exception:
            continue
    return False


def contact_sheet(paths, dest, cols=3):
    try:
        from PIL import Image
    except ImportError:
        return False
    ims = [Image.open(p).convert("RGB").resize((480, 270)) for p in paths]
    if not ims:
        return False
    rows = (len(ims) + cols - 1) // cols
    sheet = Image.new("RGB", (480 * cols, 270 * rows), "black")
    for k, im in enumerate(ims):
        sheet.paste(im, ((k % cols) * 480, (k // cols) * 270))
    sheet.save(dest, quality=88)
    return True


# ---------------------------------------------------------------- kenh
def cmd_kenh(a):
    for url in a.urls:
        info, vids = lay_kenh(url, a.n, "shorts" if a.short else "videos")
        if not vids:
            print("Không lấy được video:", url)
            continue
        name = info.get("channel") or info.get("title") or url
        views = [v.get("view_count") or 0 for v in vids]
        med = statistics.median(views) or 1
        for v in vids:
            v["x"] = (v.get("view_count") or 0) / med
        hot = [v for v in vids if v["x"] >= a.nguong]
        if len(hot) < 3:  # luôn có ít nhất 3 video để so
            hot = sorted(vids, key=lambda v: -v["x"])[:3]
        hot_ids = {v["id"] for v in hot}

        d = OUT / slug(name)
        (d / "thumbs").mkdir(parents=True, exist_ok=True)
        with open(d / "videos.csv", "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow(["thu_tu_moi_nhat", "tieu_de", "luot_xem", "x_trung_vi", "phut", "dot_pha", "url"])
            for k, v in enumerate(vids, 1):
                w.writerow([k, v.get("title"), v.get("view_count"), f"{v['x']:.1f}",
                            round((v.get("duration") or 0) / 60, 1), "X" if v["id"] in hot_ids else "",
                            f"https://youtu.be/{v['id']}"])
        tp = []
        for k, v in enumerate(hot, 1):
            p = d / "thumbs" / f"{k:02d}-{v['id']}.jpg"
            if thumb(v["id"], p):
                tp.append(p)
        has_sheet = contact_sheet(tp, d / "sheet.jpg")
        kw = tu_khoa([v.get("title") or "" for v in hot], [v.get("title") or "" for v in vids])

        L = [f"# {name}", "",
             f"- Nguồn: {channel_url(url, 'shorts' if a.short else 'videos')}",
             f"- Người đăng ký: {fmt(info.get('channel_follower_count'))}",
             f"- Xét {len(vids)} video mới nhất · trung vị {fmt(med)} lượt xem · ngưỡng đột phá {a.nguong}x",
             "", "## Video đột phá (theo thứ tự mới nhất)", "",
             "| # | Tiêu đề | Lượt xem | x trung vị | Phút |", "|---|---|---|---|---|"]
        for v in sorted(hot, key=lambda v: vids.index(v)):
            L.append(f"| {vids.index(v)+1} | [{v.get('title')}](https://youtu.be/{v['id']}) | {fmt(v.get('view_count'))} "
                     f"| {v['x']:.1f} | {round((v.get('duration') or 0)/60,1)} |")
        L += ["", "## Từ xuất hiện nhiều ở video đột phá hơn mức thường", "",
              "| Từ | Số video đột phá | Gấp mức thường |", "|---|---|---|"]
        L += [f"| {w} | {c} | {r:.1f}x |" for w, c, r in kw]
        L += ["", "## Thumbnail đột phá", "", "sheet.jpg" if has_sheet else "(xem thư mục thumbs/)", "",
              "## Việc tiếp theo",
              "1. Tìm điểm chung của các tiêu đề đột phá (chủ đề, tên riêng, cảm xúc, thứ KHÔNG có).",
              "2. Viết/cho AI viết 10+ tiêu đề, loại dần cái nào không khớp đủ các điểm chung.",
              "3. Thumbnail: lấy thumb đột phá gần chủ đề nhất làm mẫu phong cách, đổi màu băng chữ, chữ, bố cục."]
        (d / "bao-cao.md").write_text("\n".join(L), encoding="utf-8")
        print(f"{name}: {len(hot)} video đột phá / {len(vids)} -> {d / 'bao-cao.md'}")


# ---------------------------------------------------------------- tim
def cmd_tim(a):
    found = {}
    from urllib.parse import quote_plus
    with ydl({"playlistend": a.n}) as y:
        for q in a.tu_khoa:
            # dài: sp=CAI%3D = mới nhất. short: EgQIBBgB = tháng này + dưới 4 phút, xếp theo liên quan
            sp = "EgQIBBgB" if a.short else "CAI%253D"
            r = y.extract_info(f"https://www.youtube.com/results?search_query={quote_plus(q)}&sp={sp}",
                               download=False) or {}
            for e in r.get("entries") or []:
                if not e or not e.get("channel_id"):
                    continue
                dur = e.get("duration") or 0
                if a.dai and dur < 8 * 60:
                    continue
                if a.short and not ("/shorts/" in (e.get("url") or "") or 0 < dur <= 180):
                    continue
                if (e.get("view_count") or 0) < a.min_view:
                    continue
                c = found.setdefault(e["channel_id"], {"ten": e.get("channel"), "hits": [], "q": set()})
                c["hits"].append(e)
                c["q"].add(q)
    print(f"{len(found)} kênh qua lọc ban đầu, đang chấm từng kênh...")

    rows = []
    for cid, c in found.items():
        info, vids = lay_kenh(f"https://www.youtube.com/channel/{cid}", 200, "shorts" if a.short else "videos")
        if not vids:
            continue
        oldest = ngay_lap_kenh(cid) or (ngay_dang(vids[-1]["id"]) if len(vids) < 200 else None)
        tuoi = (dt.date.today() - oldest).days if oldest else None
        if a.max_tuoi and (tuoi is None or tuoi > a.max_tuoi):
            continue
        recent = vids[:30]
        vv = [v.get("view_count") or 0 for v in recent]
        subs = info.get("channel_follower_count")
        tong = sum(v.get("view_count") or 0 for v in vids)
        rows.append({
            "kenh": c["ten"], "url": f"https://www.youtube.com/channel/{cid}",
            "sub": subs, "so_video": len(vids), "tuoi_ngay": tuoi, "tong_view": tong,
            "view_ngay": int(tong / max(tuoi, 1)) if tuoi else None,
            "tb_view_30": int(statistics.mean(vv)) if vv else 0,
            "trung_vi_30": int(statistics.median(vv)) if vv else 0,
            "view_tren_sub": round((statistics.median(vv) / subs), 2) if vv and subs else None,
            "video_mau": c["hits"][0].get("title"), "tu_khoa": ", ".join(sorted(c["q"])),
        })
        print(f"  {c['ten']}: {fmt(subs)} sub, {tuoi if tuoi is not None else '>200 video'} ngày")
    # kênh mới + view cao so với sub lên đầu
    rows.sort(key=lambda r: -(r["view_ngay"] or 0))

    d = OUT / ("tim-" + slug(a.tu_khoa[0]) + ("-short" if a.short else ""))
    d.mkdir(parents=True, exist_ok=True)
    if rows:
        with open(d / "kenh.csv", "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
    L = [f"# Tìm ngách: {', '.join(a.tu_khoa)}", "",
         f"Lọc: video ≥ {fmt(a.min_view)} lượt xem" + (", dài ≥ 8 phút" if a.dai else "") + (", SHORTS" if a.short else "")
         + (f", kênh ≤ {a.max_tuoi} ngày tuổi" if a.max_tuoi else ""), "",
         "Xếp theo lượt xem/ngày từ lúc lập kênh. Shorts: YPP cần 10M view Shorts / 90 ngày ≈ 111K view/ngày.", "",
         "| Kênh | Sub | Tuổi (ngày) | Số video | Tổng view | View/ngày | Trung vị 30 video | View/sub | Video bắt gặp |",
         "|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        L.append(f"| [{r['kenh']}]({r['url']}) | {fmt(r['sub'])} | {r['tuoi_ngay'] if r['tuoi_ngay'] is not None else '?'} "
                 f"| {r['so_video']} | {fmt(r['tong_view'])} | {fmt(r['view_ngay'])} | {fmt(r['trung_vi_30'])} | {r['view_tren_sub'] or '?'} | {r['video_mau']} |")
    L += ["", "Không lộ mặt: tool không tự kiểm, mở kênh xem nhanh.",
          "Bước sau: `python scripts/yt_ngach.py kenh <url kênh>` cho 2-3 kênh đứng đầu."]
    (d / "bao-cao.md").write_text("\n".join(L), encoding="utf-8")
    print(f"{len(rows)} kênh -> {d / 'bao-cao.md'}")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--cdp", type=int, default=9336,
                   help="đi mạng qua Chrome Muse đang mở ở cổng này bằng tab ẩn (mặc định 9336 = profile-3; 0 = mạng thường)")
    s = p.add_subparsers(dest="cmd", required=True)
    t = s.add_parser("tim", help="tìm kênh/ngách theo từ khóa")
    t.add_argument("tu_khoa", nargs="+")
    t.add_argument("--n", type=int, default=50, help="số kết quả tìm mỗi từ khóa")
    t.add_argument("--dai", action="store_true", help="chỉ video dài >= 8 phút")
    t.add_argument("--short", action="store_true", help="chỉ Shorts, chấm kênh theo tab Shorts")
    t.add_argument("--min-view", type=int, default=10000)
    t.add_argument("--max-tuoi", type=int, default=90, help="tuổi kênh tối đa (ngày), 0 = bỏ lọc")
    t.set_defaults(f=cmd_tim)
    k = s.add_parser("kenh", help="video đột phá của kênh đối thủ")
    k.add_argument("urls", nargs="+")
    k.add_argument("--n", type=int, default=60, help="số video mới nhất để xét")
    k.add_argument("--nguong", type=float, default=3.0, help="đột phá = view >= nguong x trung vị")
    k.add_argument("--short", action="store_true", help="xét tab Shorts thay vì Videos")
    k.set_defaults(f=cmd_kenh)
    a = p.parse_args()
    if a.cdp:
        bat_cdp(a.cdp)
    try:
        a.f(a)
    finally:
        if NET:
            NET.close()


if __name__ == "__main__":
    main()
