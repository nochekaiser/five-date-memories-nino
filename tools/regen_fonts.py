# -*- coding: utf-8 -*-
# Regenerate the subset CJK fonts in game/fonts from Noto Sans CJK.
#
# Downloads Noto Sans JP/SC/KR (SIL OFL) and subsets each to only the glyphs
# this game's text uses, writing game/fonts/noto-{jp,sc,kr}.ttf. Re-run this if
# you change the dialogue/UI text so new glyphs get included.
#
#   pip install fonttools brotli
#   python tools/regen_fonts.py
import glob, os, string, tempfile, urllib.request
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.subset import Subsetter, Options

PROJ  = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.path.join(PROJ, "game", "fonts")
BASE  = "https://github.com/google/fonts/raw/main/ofl"
SRC = {
    "japanese": (f"{BASE}/notosansjp/NotoSansJP%5Bwght%5D.ttf", "noto-jp.ttf"),
    "schinese": (f"{BASE}/notosanssc/NotoSansSC%5Bwght%5D.ttf", "noto-sc.ttf"),
    "korean":   (f"{BASE}/notosanskr/NotoSansKR%5Bwght%5D.ttf", "noto-kr.ttf"),
}

# Union of every character in the game's .rpy text + safe extras.
union = set()
for fn in glob.glob(os.path.join(PROJ, "game", "**", "*.rpy"), recursive=True):
    with open(fn, encoding="utf-8") as f:
        union.update(f.read())
union.update(string.printable)
union.update("—…‘’“”、。「」『』（）()！？：；・〜～ー°　")
union = {c for c in union if ord(c) >= 0x20 and c != "﻿"}
text = "".join(sorted(union))
print("union chars:", len(union))

def lang_chars(lang):
    s = set()
    for fn in glob.glob(os.path.join(PROJ, "game", "tl", lang, "*.rpy")):
        with open(fn, encoding="utf-8") as f:
            for line in f:
                t = line.strip()
                if t.startswith("#") or t.startswith("old "):
                    continue
                s.update(t)
    return {c for c in s if ord(c) > 0x2E00 and c != "﻿"}

with tempfile.TemporaryDirectory() as tmp:
    for lang, (url, out) in SRC.items():
        vf = os.path.join(tmp, out)
        urllib.request.urlretrieve(url, vf)
        font = TTFont(vf)
        if "fvar" in font:
            instantiateVariableFont(font, {"wght": 400}, inplace=True)
        opts = Options(); opts.name_IDs = ['*']; opts.layout_features = ['*']; opts.glyph_names = False
        ss = Subsetter(options=opts); ss.populate(text=text); ss.subset(font)
        outpath = os.path.join(FONTS, out)
        font.save(outpath)
        cmap = font.getBestCmap()
        missing = [c for c in lang_chars(lang) if ord(c) not in cmap]
        kb = round(os.path.getsize(outpath) / 1024, 1)
        status = "OK" if not missing else "MISSING " + "".join(missing).encode("ascii", "backslashreplace").decode()
        print(f"{out}: {kb} KB | {lang} {status}")
print("done -> game/fonts/noto-*.ttf")
