import os
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for folder in ("nino", "futaro"):
    d = os.path.join(ROOT, "game", "images", folder)
    for name in sorted(os.listdir(d)):
        if not name.lower().endswith(".png"):
            continue
        im = Image.open(os.path.join(d, name)).convert("RGBA")
        a = im.getchannel("A")
        lo, hi = a.getextrema()
        corners = [im.getpixel(c)[3] for c in
                   [(0, 0), (im.width - 1, 0), (0, im.height - 1), (im.width - 1, im.height - 1)]]
        print(f"{folder}/{name:24s} size={im.size} alpha_min={lo} alpha_max={hi} corners={corners}")
