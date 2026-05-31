# Audio cue system #############################################################
#
# Named cues + safe play helpers. Every helper checks renpy.loadable() first, so
# a missing file is simply SILENT — the game never crashes on absent audio.
# Drop the .ogg files into game/audio/{bgm,amb,sfx}/ (see AUDIO.md) and the cues
# light up automatically. Call from script with: $ play_bgm("beach"), etc.

init python:

    # A dedicated looping channel for ambience, layered under the music channel.
    renpy.music.register_channel("amb", mixer="music", loop=True, tight=True)

    # Paths are stored WITHOUT extension; _audio_path() finds whichever audio
    # file actually exists (.mp3, .ogg, .opus, .wav). So MP3 files work as-is,
    # and converting to .ogg later also "just works" with no code changes.
    AUDIO_EXTS = (".ogg", ".mp3", ".opus", ".wav")

    AUDIO_BGM = {
        "main_menu":    "audio/bgm/bgm_main_menu",
        "morning_rush": "audio/bgm/bgm_morning_rush",
        "beach":        "audio/bgm/bgm_beach",
        "pool":         "audio/bgm/bgm_pool",
        "park":         "audio/bgm/bgm_park",
        "cinema":       "audio/bgm/bgm_cinema",
        "festival":     "audio/bgm/bgm_festival",
        "romance":      "audio/bgm/bgm_romance",
        "confession":   "audio/bgm/bgm_confession",
        "ending":       "audio/bgm/bgm_ending",
    }

    AUDIO_AMB = {
        "room_morning": "audio/amb/amb_room_morning",
        "beach":        "audio/amb/amb_beach",
        "pool":         "audio/amb/amb_pool",
        "park":         "audio/amb/amb_park",
        "cinema":       "audio/amb/amb_cinema",
        "festival":     "audio/amb/amb_festival",
    }

    AUDIO_SFX = {
        "ui_select":      "audio/sfx/sfx_ui_select",
        "ui_hover":       "audio/sfx/sfx_ui_hover",
        "ui_back":        "audio/sfx/sfx_ui_back",
        "ui_menu":        "audio/sfx/sfx_ui_menu",
        "alarm_clock":    "audio/sfx/sfx_alarm_clock",
        "phone_buzz":     "audio/sfx/sfx_phone_buzz",
        "phone_notify":   "audio/sfx/sfx_phone_notify",
        "footsteps_run":  "audio/sfx/sfx_footsteps_run",
        "door":           "audio/sfx/sfx_door",
        "wave_splash":    "audio/sfx/sfx_wave_splash",
        "water_splash":   "audio/sfx/sfx_water_splash",
        "crowd_cheer":    "audio/sfx/sfx_crowd_cheer",
        "coaster_whoosh": "audio/sfx/sfx_coaster_whoosh",
        "ferris_stop":    "audio/sfx/sfx_ferris_stop",
        "film_reel":      "audio/sfx/sfx_film_reel",
        "taiko":          "audio/sfx/sfx_taiko",
        "firework_launch":"audio/sfx/sfx_firework_launch",
        "firework_burst": "audio/sfx/sfx_firework_burst",
        "festival_bell":  "audio/sfx/sfx_festival_bell",
        "goldfish":       "audio/sfx/sfx_goldfish",
        "heartbeat":      "audio/sfx/sfx_heartbeat",
        "kiss":           "audio/sfx/sfx_kiss",
        "transition":     "audio/sfx/sfx_transition",
    }

    def _find(base):
        # Return the first existing file for this base path, trying each ext.
        if base:
            for ext in AUDIO_EXTS:
                if renpy.loadable(base + ext):
                    return base + ext
        return None

    def _audio_path(table, name):
        return _find(table.get(name))

    def play_bgm(name, fade=1.0):
        """Crossfade the music channel to the named BGM (no-op if missing)."""
        path = _audio_path(AUDIO_BGM, name)
        if path:
            renpy.music.play(path, channel="music", fadein=fade, fadeout=fade,
                             loop=True, if_changed=True)

    def stop_bgm(fade=1.0):
        renpy.music.stop(channel="music", fadeout=fade)

    def play_amb(name, fade=1.0):
        """Crossfade the ambient channel; stops it if the file is missing."""
        path = _audio_path(AUDIO_AMB, name)
        if path:
            renpy.music.play(path, channel="amb", fadein=fade, fadeout=fade,
                             loop=True, if_changed=True)
        else:
            renpy.music.stop(channel="amb", fadeout=fade)

    def stop_amb(fade=1.0):
        renpy.music.stop(channel="amb", fadeout=fade)

    def sfx(name, channel="sound"):
        """Fire a one-shot sound effect (no-op if missing)."""
        path = _audio_path(AUDIO_SFX, name)
        if path:
            renpy.sound.play(path, channel=channel)

    # Main-menu music: only set it if the file exists, so a missing track can't
    # error on the title screen.
    _mm = _find(AUDIO_BGM["main_menu"])
    if _mm:
        config.main_menu_music = _mm

    # UI button click/hover sounds, applied to the base button style (inherited
    # by choice/quick/navigation buttons). Gated on the files existing.
    _hover = _find(AUDIO_SFX["ui_hover"])
    if _hover:
        style.button.hover_sound = _hover
    _select = _find(AUDIO_SFX["ui_select"])
    if _select:
        style.button.activate_sound = _select
