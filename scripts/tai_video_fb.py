"""Tải video/reel Facebook (và mọi trang yt-dlp hỗ trợ) hàng loạt.

Cách dùng:
  python scripts/tai_video_fb.py links.txt                # mỗi dòng 1 link
  python scripts/tai_video_fb.py URL1 URL2 ...
  python scripts/tai_video_fb.py links.txt -o content/video-mau/fb
  python scripts/tai_video_fb.py links.txt --cdp 9342     # đi mạng qua Chrome cổng khác (mặc định 9340)

- CHỈ TẢI LINK MỚI: số đã tải xong ghi vào _so-da-tai.txt, nên video bạn đã xóa sẽ KHÔNG bị tải lại;
  link từng lỗi (trong _loi.txt) cũng bỏ qua, muốn thử lại thì thêm --thu-lai.
- Tên file: NN_<id>.mp4. Dòng 'NN url' giữ số NN; dòng chỉ có url được đánh số tiếp
  (sau số lớn nhất trong thư mục và DA-DUNG.md) và ghi số vào lại file link.
"""
import argparse
import re
import sys
from pathlib import Path

import yt_dlp


def so_lon_nhat(out):
    """Số NN lớn nhất đã dùng: file NN_<id>.mp4 + sổ đã tải + DA-DUNG.md (reel đã chuyển vào series).
    Tính cả số của video đã xóa, để link mới không trùng số cũ."""
    so = [int(m.group(1)) for f in out.glob("*.mp4") if (m := re.match(r"(\d+)_", f.name))]
    so += list(doc_so_xong(out)) + so_da_dung(out)
    return max(so, default=0)


SO_XONG = "_so-da-tai.txt"


def doc_so_xong(out):
    """Sổ các số NN đã tải xong ít nhất một lần. Nhờ nó, video bạn xóa đi sẽ KHÔNG bị tải lại."""
    f = out / SO_XONG
    if not f.is_file():  # lần đầu: ghi nhận những gì đang có + reel đã chuyển vào series
        cu = sorted({int(m.group(1)) for x in out.glob("*.mp4") if (m := re.match(r"(\d+)_", x.name))}
                    | set(so_da_dung(out)))
        f.write_text("".join(f"{n}\n" for n in cu), encoding="utf-8")
        return set(cu)
    return {int(x) for x in f.read_text(encoding="utf-8").split() if x.isdigit()}


def doc_loi(out):
    f = out / "_loi.txt"
    return set(f.read_text(encoding="utf-8").split()) if f.is_file() else set()


def ghi_so_xong(out, i, url):
    with (out / SO_XONG).open("a", encoding="utf-8") as f:
        f.write(f"{i} {url}\n")


def so_da_dung(out):
    dd = out / "DA-DUNG.md"
    if not dd.is_file():
        return []
    return [int(x) for x in re.findall(r"^\|\s*(\d+)\s*\|", dd.read_text(encoding="utf-8"), re.M)]


def doc_links(nguon, out):
    """Trả [(số, url)]. Dòng file dạng 'NN url' giữ số NN; dòng chỉ có url được đánh số tiếp và ghi lại vào file."""
    links = []
    tiep = so_lon_nhat(out)
    for s in nguon:
        p = Path(s)
        if not p.is_file():
            tiep += 1
            links.append((tiep, s))
            continue
        dong, doi = [], False
        for l in p.read_text(encoding="utf-8").splitlines():
            m = re.match(r"\s*(\d+)\s+(https?://\S+)", l) or re.match(r"\s*()(https?://\S+)", l)
            if m:
                n = int(m.group(1)) if m.group(1) else None
                if n is None:
                    tiep = max(tiep, max((x for x, _ in links), default=0)) + 1
                    n, l, doi = tiep, f"{tiep} {m.group(2)}", True
                links.append((n, m.group(2)))
            dong.append(l)
        if doi:
            p.write_text("\n".join(dong) + "\n", encoding="utf-8")
    # bỏ trùng url, giữ thứ tự
    seen, kq = set(), []
    for n, u in links:
        if u not in seen:
            seen.add(u)
            kq.append((n, u))
    return kq


def html_tab_an(url, cho=4.0):
    """Mở url trong tab ẩn của Chrome (CDP), trả (url cuối, outerHTML), rồi đóng tab."""
    import time
    import yt_ngach
    net = yt_ngach.NET
    if not hasattr(net, "cdp"):
        net.cdp = net.br.new_browser_cdp_session()
        net.cdp.on("Target.receivedMessageFromTarget", net._on_msg)
        net.mid, net.replies = 0, {}
    tid = net.cdp.send("Target.createTarget", {"url": url, "hidden": True})["targetId"]
    try:
        sid = net.cdp.send("Target.attachToTarget", {"targetId": tid, "flatten": False})["sessionId"]
        ev = lambda js: net._send(sid, "Runtime.evaluate", {"expression": js, "returnByValue": True})["result"].get("value")
        for _ in range(300):
            if ev("document.readyState") == "complete" and "facebook.com" in (ev("location.href") or ""):
                break
            time.sleep(0.1)
        time.sleep(cho)
        return ev("location.href"), ev("document.documentElement.outerHTML")
    finally:
        net.cdp.send("Target.closeTarget", {"targetId": tid})


def tai_qua_trang(url, out, i):
    """Dự phòng khi yt-dlp không đọc được: tự tìm link mp4 trong trang reel rồi tải qua Chrome."""
    import json
    import yt_ngach
    for cho in (4, 15):  # trang đôi khi nạp video chậm: lần 2 chờ lâu hơn
        final, html = html_tab_an(url, cho)
        if re.search(r'"(browser_native_[hs]d_url|playable_url[a-z_]*|[hs]d_src)":"', html or ""):
            break
    m =re.search(r"/(?:reel|videos?)/(\d+)", final) or re.search(r'"video_id":"(\d+)"', html)
    vid = m.group(1) if m else re.sub(r"\W", "", url)[-12:]
    cu = list(out.glob(f"*_{vid}.mp4"))
    if cu:
        return vid, cu[0]
    link = None
    for key in ("browser_native_hd_url", "playable_url_quality_hd", "hd_src",
                "browser_native_sd_url", "playable_url", "sd_src"):
        for s in re.findall(rf'"{key}":"((?:[^"\\]|\\.)+)"', html):
            # trang có thể chứa nhiều video (gợi ý); ưu tiên link nằm gần id của reel này
            link = json.loads(f'"{s}"')
            if vid in html[max(0, html.find(s) - 20000):html.find(s) + 20000]:
                break
        if link:
            break
    if not link:
        dbg = out / f"_debug_{vid}.html"
        dbg.write_text(html or "", encoding="utf-8")
        raise RuntimeError(f"không thấy link mp4 trong trang (đã lưu {dbg.name}); trang cuối: {final}")
    for lan in range(3):  # "Failed to fetch" thường chỉ là mạng chập chờn
        try:
            st, _, _, data = yt_ngach.NET.fetch(link)
            break
        except RuntimeError:
            if lan == 2:
                raise
    if st >= 400 or len(data) < 10000:
        raise RuntimeError(f"tải mp4 lỗi HTTP {st}")
    f = out / f"{i:02d}_{vid}.mp4"
    f.write_bytes(data)
    return vid, f


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="Tải video Facebook hàng loạt bằng yt-dlp")
    ap.add_argument("nguon", nargs="+", help="file .txt chứa link hoặc các URL")
    ap.add_argument("-o", "--out", default="content/video-mau/fb", help="thư mục lưu")
    ap.add_argument("--cookies", help="file cookies.txt (Netscape) nếu cần đăng nhập")
    ap.add_argument("--cookies-from-browser", help="vd: chrome, edge, firefox")
    ap.add_argument("--thu-lai", action="store_true", dest="thu_lai",
                    help="thử lại cả những link đang nằm trong _loi.txt (mặc định chỉ tải link mới)")
    ap.add_argument("--cdp", type=int, default=9340,
                    help="đi mạng qua Chrome đang mở ở cổng này bằng tab ẩn (máy này không ra FB trực tiếp); 0 = mạng thường")
    args = ap.parse_args()

    if args.cdp:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import yt_ngach
        yt_ngach.bat_cdp(args.cdp)

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    links = doc_links(args.nguon, out)
    print(f"{len(links)} link (số {links[0][0]}–{links[-1][0]}) -> {out.resolve()}" if links else "không có link")

    opts = {
        "format": "bv*+ba/b",
        "merge_output_format": "mp4",
        "download_archive": str(out / "_da-tai.txt"),
        "retries": 5,
        "fragment_retries": 5,
        "quiet": True,
        "no_warnings": True,
        "noprogress": True,
    }
    if args.cookies:
        opts["cookiefile"] = args.cookies
    if args.cookies_from_browser:
        opts["cookiesfrombrowser"] = (args.cookies_from_browser,)

    so_xong = doc_so_xong(out)
    bo_qua = set() if args.thu_lai else doc_loi(out)  # mặc định: chỉ tải link MỚI
    loi, thanh_cong = [], set()
    for i, url in links:
        if i in so_xong or list(out.glob(f"{i:02d}_*.mp4")):  # đã tải lần trước (kể cả khi file đã bị xóa)
            continue
        if url in bo_qua:  # link đã thử và lỗi; chạy lại bằng --thu-lai
            continue
        o =dict(opts, outtmpl=str(out / f"{i:02d}_%(id)s.%(ext)s"))
        try:
            with yt_dlp.YoutubeDL(o) as ydl:
                info = ydl.extract_info(url, download=True)
            ten = (info.get("title") or "")[:60].replace("\n", " ")
            ghi_so_xong(out, i, url)
            thanh_cong.add(url)
            print(f"[{i:02d}/{len(links)}] OK  {info.get('id')}  {ten}")
        except Exception as e:
            msg = str(e).splitlines()[0][:150]
            if args.cdp:
                try:
                    vid, f = tai_qua_trang(url, out, i)
                    ghi_so_xong(out, i, url)
                    thanh_cong.add(url)
                    print(f"[{i:02d}/{len(links)}] OK  {vid}  (tự đọc trang) {f.name}")
                    continue
                except Exception as e2:
                    msg += f"\n        dự phòng: {str(e2)[:200]}"
            print(f"[{i:02d}/{len(links)}] LOI {url}\n        {msg}")
            loi.append(url)

    # _loi.txt gộp cả lỗi cũ (trừ link vừa tải được), để lần sau tự bỏ qua
    f_loi = out / "_loi.txt"
    cu = [u for u in doc_loi(out) if u not in thanh_cong]
    tat = list(dict.fromkeys(loi + sorted(cu)))
    if tat:
        f_loi.write_text("\n".join(tat) + "\n", encoding="utf-8")
        print(f"\nlượt này: {len(loi)} link lỗi. {f_loi.name} có {len(tat)} link lỗi (chạy lại: --thu-lai)")
    else:
        f_loi.unlink(missing_ok=True)
        print("\nXong, tải đủ hết.")


if __name__ == "__main__":
    sys.exit(main())
