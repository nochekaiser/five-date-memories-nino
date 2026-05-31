# CJK font support ############################################################
#
# The bundled DejaVuSans font has NO Japanese / Chinese / Korean glyphs, so that
# text renders as empty boxes ("tofu"). English and Spanish are fine on DejaVu.
#
# Rather than one pan-CJK font, we map EACH CJK language to its own font,
# because the same Han character has different preferred glyph shapes in
# Japanese vs Chinese, and Korean needs hangul a Chinese/Japanese font lacks:
#
#   japanese           -> fonts/noto-jp.ttf  (Noto Sans JP)
#   chinese / schinese -> fonts/noto-sc.ttf  (Noto Sans SC)
#   korean             -> fonts/noto-kr.ttf  (Noto Sans KR)
#
# These are Noto Sans CJK (SIL Open Font License — see fonts/OFL.txt), so they
# are freely redistributable. Each is subset to only the glyphs this game's text
# uses (~0.5 MB instead of ~10 MB). They cover Latin too, so romaji like
# "Fuu-kun" renders fine. English/Spanish keep using DejaVu. After changing
# dialogue/UI text, regenerate with:  python tools/regen_fonts.py
#
# The replacement is language-aware and evaluated at render time, so switching
# languages in Preferences re-fonts everything live.

init python:

    # Active-language -> font file. Only languages whose font file is loadable
    # are kept, so a missing file silently falls back to DejaVu (no crash).
    _CJK_FONTS = {}
    for _lang, _path in (
        ("japanese", "fonts/noto-jp.ttf"),
        ("chinese",  "fonts/noto-sc.ttf"),
        ("schinese", "fonts/noto-sc.ttf"),
        ("korean",   "fonts/noto-kr.ttf"),
    ):
        # A "N@" TTC-index prefix (if ever used) isn't part of the loadable path.
        _check = _path.split("@", 1)[1] if "@" in _path else _path
        if renpy.loadable(_check):
            _CJK_FONTS[_lang] = _path

    # A mapping object that Ren'Py consults (via `in` then `[]`) every time it
    # loads a font for layout. It swaps DejaVuSans for the current language's
    # CJK font, preserving the requested bold/italic flags.
    class _CJKFontMap(object):

        def _target(self):
            return _CJK_FONTS.get(_preferences.language)

        def __contains__(self, key):
            font = key[0]
            return font == "DejaVuSans.ttf" and self._target() is not None

        def __getitem__(self, key):
            font, bold, italic = key
            return (self._target(), bold, italic)

        def get(self, key, default=None):
            if key in self:
                return self[key]
            return default

    if _CJK_FONTS:
        config.font_replacement_map = _CJKFontMap()

    # Native-script names for the language picker. Each CJK name is wrapped in a
    # {font=...} tag so it renders in its own font regardless of the currently
    # active language (the replacement map only kicks in once a CJK language is
    # selected). Falls back to plain text if a font file is missing.
    def _lang_label(text, fontfile):
        check = fontfile.split("@", 1)[1] if "@" in fontfile else fontfile
        if renpy.loadable(check):
            return "{font=" + fontfile + "}" + text + "{/font}"
        return text

    LANG_NAME = {
        None:        "English",
        "japanese":  _lang_label("日本語", "fonts/noto-jp.ttf"),
        "schinese":  _lang_label("中文",   "fonts/noto-sc.ttf"),
        "spanish":   "Español",
        "korean":    _lang_label("한국어", "fonts/noto-kr.ttf"),
    }

    # A mixed-script header for the picker, each word in its matching font.
    LANG_PROMPT = (
        _lang_label("言語", "fonts/noto-jp.ttf") + "  /  "
        + _lang_label("语言", "fonts/noto-sc.ttf") + "  /  "
        + _lang_label("언어", "fonts/noto-kr.ttf") + "  /  Language  /  Idioma"
    )
