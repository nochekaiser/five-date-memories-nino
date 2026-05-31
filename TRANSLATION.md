# Translation status

Target languages: **Japanese, Simplified Chinese (`schinese`), Spanish, Korean.**
Ren'Py's standard `tl/` system is used — untranslated lines safely fall back to
English, so the game always runs.

## What's done

- **Skeletons generated** for all four languages (`game/tl/{japanese,schinese,
  spanish,korean}/`): every one of the **222 dialogue blocks**, the menu, and the
  UI strings are extracted with the correct `translate <lang> <hash>:` structure,
  ready to fill in.
- **Language selector** added to the in-game **Preferences** screen (English ·
  日本語 · 中文 · Español · 한국어), via Ren'Py's `Language()` action.
- **Translated so far (all four langs):** the character names (二乃/ニノ/니노,
  风太郎/風太郎/후타로), the location **choice menu** prompt, and the five choices
  (beach / pool / amusement park / movie theater / shrine festival).

## Dialogue translation progress

- **Japanese:** ✅ **COMPLETE** (opening, all 5 routes, shared kiss scene + ending) — 221 blocks, 100% dialogue localized, lint-verified (301 words).
- **Chinese (Simplified):** ✅ **COMPLETE** (opening, all 5 routes, shared kiss scene + ending) — 221 blocks, 100% dialogue localized, lint-verified (294 words, 6,670 chars).
- **Spanish:** ⏳ IN PROGRESS (opening + beach route start, ~35/221 blocks translated)
- **Korean:** ⏳ menu/names only

## What's remaining

- Full dialogue translation in Simplified Chinese, Spanish, Korean (~217 blocks × 3 languages ≈ 650 lines of translation)
- Stock UI strings in `tl/<lang>/screens.rpy` & `common.rpy` for all four languages (Start, Load, Save, Preferences, Quit, etc.) — **optional but recommended for full localization**

## CJK fonts (Japanese / Chinese / Korean)

The bundled DejaVuSans font has no CJK glyphs, so JP/ZH/KO need their own fonts.
This is already wired up: **Noto Sans JP/SC/KR (SIL OFL)**, subset to the glyphs
the game uses, live in `game/fonts/` as `noto-jp.ttf` / `noto-sc.ttf` /
`noto-kr.ttf`. `game/fonts.rpy` swaps the right one in per active language at
render time. Spanish/English stay on DejaVu.

Regenerate the subsets after changing dialogue/UI text:
`python tools/regen_fonts.py` (needs `pip install fonttools brotli`).

## Plan for the full dialogue

Translating 222 nuanced, in-character lines × 4 languages (~888 lines) is a large
literary localization. Recommended approach:

1. Do it **in stages** — one language fully, or one route at a time across langs.
2. Treat the output as a strong first pass: **AI translations should be reviewed
   by a native speaker**, especially for Nino's tsundere voice, jokes, and
   wordplay (e.g. "blue isn't a flavor", "his name is Uesugi now").

To translate a line, edit its block in `game/tl/<lang>/script.rpy` — replace the
**second** (statement) string, leaving the `#` comment original intact:

```
translate japanese beach_route_7c2d55a2:
    # f "The beach. ..."          <- leave as reference
    f "ここは海。..."              <- put the translation here
```

After edits: `renpy <project> lint` to verify, then launch and switch languages
in Preferences to proof-read.
