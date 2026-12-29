"""EP06: cat gan khung GPT (ep06-rong-d*.png) 1,26 lan cho Mina chiem ~52 % khung; ra ep06-khung-d*.png 1080x1920."""
from PIL import Image
from pathlib import Path
A = Path(__file__).resolve().parent.parent / "ep06-he-said/anh"
for i, x, y, w in ((1, 95, 235, 430), (2, 95, 150, 500), (3, 5, 150, 500)):   # tinh tren khung 630x1120; d1 gan hon (lan 2) cho ro mat
    k, r = A / f"ep06-khung-d{i}.png", A / f"ep06-rong-d{i}.png"
    if not r.exists(): k.rename(r)
    im = Image.open(r).convert("RGB"); s = im.width / 630
    im.crop((round(x * s), round(y * s), round((x + w) * s), round((y + w * 16 / 9) * s))).resize((1080, 1920), Image.LANCZOS).save(k)
    print(k.name, im.size)
