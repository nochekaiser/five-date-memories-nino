#!/usr/bin/env python3
"""Generate the dialogue-UI art (rounded translucent panels + coral pill buttons)
to match the 'Five Memories Spent With You' look. Re-run after tweaking colors.

    python tools/gen_ui.py

Writes PNGs into game/gui/ and game/gui/button/. Uses 4x supersampling so the
rounded corners are smooth.
"""
import os
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GUI = os.path.join(ROOT, "game", "gui")
BTN = os.path.join(GUI, "button")
SS = 4  # supersampling factor

# --- palette ---
CREAM_BOX    = (255, 248, 233, 224)   # textbox fill (translucent cream)
CREAM_BOX_BD = (232, 214, 180, 235)   # textbox soft border
CREAM_NAME   = (248, 237, 212, 242)   # name tab fill
CREAM_NAME_BD= (214, 172, 122, 240)   # name tab border
CORAL        = (244, 138, 161, 236)   # button idle
CORAL_HOVER  = (248, 110, 142, 250)   # button hover
CORAL_BD     = (224, 108, 132, 255)   # button border
CHOICE_IDLE  = (255, 248, 233, 214)   # choice button idle (soft cream)
CHOICE_IDLEBD= (232, 178, 132, 220)


def panel(path, w, h, radius, fill, border=None, bw=0, inset=(0, 0, 0, 0)):
    W, H = w * SS, h * SS
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    l, t, r, b = [v * SS for v in inset]
    d.rounded_rectangle(
        [l, t, W - 1 - r, H - 1 - b],
        radius=radius * SS,
        fill=fill,
        outline=border,
        width=bw * SS,
    )
    im = im.resize((w, h), Image.LANCZOS)
    im.save(path)
    print("wrote", os.path.relpath(path, ROOT))


os.makedirs(BTN, exist_ok=True)

# Textbox: full-width translucent cream bar, inset from edges, nearly bottom-flush.
panel(os.path.join(GUI, "textbox.png"), 1920, 278, 30,
      CREAM_BOX, CREAM_BOX_BD, 3, inset=(24, 14, 24, 8))

# Name tab: rounded cream pill (Frame-stretchable middle).
panel(os.path.join(GUI, "namebox.png"), 320, 96, 28,
      CREAM_NAME, CREAM_NAME_BD, 3)

# Quick-menu pills (coral).
panel(os.path.join(BTN, "quick_idle_background.png"), 240, 76, 30,
      CORAL, CORAL_BD, 3)
panel(os.path.join(BTN, "quick_hover_background.png"), 240, 76, 30,
      CORAL_HOVER, CORAL_BD, 3)

# In-game choice buttons (location menu): soft cream idle, coral hover.
panel(os.path.join(BTN, "choice_idle_background.png"), 420, 100, 42,
      CHOICE_IDLE, CHOICE_IDLEBD, 3)
panel(os.path.join(BTN, "choice_hover_background.png"), 420, 100, 42,
      CORAL_HOVER, CORAL_BD, 3)

print("done.")
