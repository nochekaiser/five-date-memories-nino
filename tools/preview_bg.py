import os
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
files = [
    "game/images/nino/sundress_soft.png",
    "game/images/nino/casual_soft.png",
    "game/images/nino/swim_grin.png",
    "game/images/nino/yukata_soft.png",
]
# Dark teal background makes any leftover white halo obvious.
tiles = []
for f in files:
    im = Image.open(os.path.join(ROOT, f)).convert("RGBA")
    bg = Image.new("RGBA", im.size, (10, 40, 60, 255))
    bg.alpha_composite(im)
    tiles.append(bg)

w = sum(t.width for t in tiles)
h = max(t.height for t in tiles)
strip = Image.new("RGBA", (w, h), (10, 40, 60, 255))
x = 0
for t in tiles:
    strip.alpha_composite(t, (x, 0))
    x += t.width
strip = strip.resize((w // 3, h // 3), Image.LANCZOS)
out = os.path.join(ROOT, "tools", "_preview.png")
strip.convert("RGB").save(out)
print(out)
