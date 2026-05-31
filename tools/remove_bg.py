#!/usr/bin/env python3
"""Batch-remove sprite backgrounds -> transparent PNGs.

VN sprites need an alpha (transparent) background; a white/solid background shows
as a box over the scene. This uses rembg's anime-tuned `isnet-anime` model, which
cuts out the character by subject detection — so it WON'T erase white clothing
(Nino's sundress / sun hat) the way a naive white color-key would.

Setup (one time):
    python -m pip install rembg onnxruntime pillow
(First run downloads the isnet-anime model, ~170 MB, to your user cache.)

Run:
    python tools/remove_bg.py
    python tools/remove_bg.py nino          # only one folder
    python tools/remove_bg.py nino futaro   # explicit list

Safe & idempotent: the untouched original of each file is copied to
game/images/<char>/_raw/ on first run, and every run re-processes FROM that raw
copy — so you can re-run after tweaking, and nothing is lost. Only the sprite
folders are processed; backgrounds and CGs (which keep their background) are not.
"""
import os
import sys
import shutil

from PIL import Image, ImageDraw, ImageChops
from rembg import remove, new_session

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMAGES = os.path.join(ROOT, "game", "images")

# Anime-optimized segmentation model.
SESSION = new_session("isnet-anime")

# Edge cleanup uses rembg's alpha matting (not a rim color-key), so it refines
# only the thin uncertain band at the very edge — removing the white hair halo
# WITHOUT biting into solid interior fills like Nino's white sundress/cardigan.
# Tuning (all 0-255):
#   FG_THRESHOLD  LOWER  -> more pixels locked as "definitely character", which
#                          protects bright interior areas (skin highlights,
#                          white clothing). Lower this if interior gets eaten.
#   BG_THRESHOLD  lower  -> more pixels locked as "definitely background".
#   ERODE_SIZE    smaller-> narrower refinement band (raise if halo remains).
FG_THRESHOLD = 200
BG_THRESHOLD = 10
ERODE_SIZE = 10


def fill_holes(alpha):
    # Make opaque any transparent region fully ENCLOSED by the character — e.g.
    # white skin highlights or clothing spots that matting punched through.
    # Background that's truly outside the character connects to the image
    # border, so we flood from the border and treat everything it can't reach
    # as an interior hole to fill.
    w, h = alpha.size
    bg = alpha.point(lambda v: 255 if v <= 128 else 0)   # candidate background
    padded = Image.new("L", (w + 2, h + 2), 255)
    padded.paste(bg, (1, 1))
    ImageDraw.floodfill(padded, (0, 0), 128)             # exterior bg -> 128
    exterior = padded.crop((1, 1, w + 1, h + 1))
    holes = exterior.point(lambda v: 255 if v == 255 else 0)  # enclosed bg
    return ImageChops.lighter(alpha, holes)              # holes -> opaque


def process_dir(folder):
    d = os.path.join(IMAGES, folder)
    if not os.path.isdir(d):
        print("skip (no folder):", folder)
        return
    raw = os.path.join(d, "_raw")
    os.makedirs(raw, exist_ok=True)

    for name in sorted(os.listdir(d)):
        if not name.lower().endswith(".png"):
            continue
        src = os.path.join(d, name)
        if os.path.isdir(src):
            continue

        backup = os.path.join(raw, name)
        if not os.path.exists(backup):
            shutil.copy2(src, backup)  # preserve the original once

        try:
            with Image.open(backup) as im:
                orig = im.convert("RGBA")          # original RGB (true colors)
            cutout = remove(
                orig,
                session=SESSION,
                alpha_matting=True,
                alpha_matting_foreground_threshold=FG_THRESHOLD,
                alpha_matting_background_threshold=BG_THRESHOLD,
                alpha_matting_erode_size=ERODE_SIZE,
            )
            alpha = fill_holes(cutout.getchannel("A"))
            # Rebuild from the ORIGINAL pixels + cleaned alpha, so filled holes
            # show the real skin/clothing color (never black or a matte tint).
            final = orig.copy()
            final.putalpha(alpha)
            # Temp file + atomic replace — a failure can never leave the sprite
            # missing or half-written.
            tmp = src + ".tmp.png"
            final.save(tmp)
            os.replace(tmp, src)
            print("transparent:", os.path.relpath(src, ROOT))
        except Exception as e:
            print("FAILED  :", os.path.relpath(src, ROOT), "->", repr(e))


if __name__ == "__main__":
    folders = sys.argv[1:] if len(sys.argv) > 1 else ["nino", "futaro"]
    for f in folders:
        process_dir(f)
    print("done.")
