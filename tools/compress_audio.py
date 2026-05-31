#!/usr/bin/env python3
"""Shrink audio: trim long music to a short SEAMLESS loop + re-encode to .ogg.

The generated tracks are ~3 min, which is why they're big. A looping VN BGM only
needs ~60-75 s. This trims each music/ambience track to a loop length and uses an
ffmpeg crossfade (acrossfade) so the end blends into the start — no click at the
loop point — then encodes to Vorbis. SFX are short, so they're just re-encoded
(mono, lower bitrate).

Reads originals from audio_src/<folder>/ (kept OUTSIDE game/ so the big MP3s are
never packaged into a build); any new .mp3 dropped into the live game/audio/
folder is moved there first. Writes the small .ogg into the live folder — which
audio.rpy already prefers. Re-runnable: tweak the constants and run again.

    python tools/compress_audio.py
"""
import os
import shutil
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIO = os.path.join(ROOT, "game", "audio")
BIN = r"E:\ffmpeg-6.0-essentials_build\ffmpeg-6.0-essentials_build\bin"
FFMPEG = shutil.which("ffmpeg") or os.path.join(BIN, "ffmpeg.exe")
FFPROBE = shutil.which("ffprobe") or os.path.join(BIN, "ffprobe.exe")

CF = 4.0  # crossfade seconds at the loop seam
# (folder, loop length secs or None=keep full, vorbis q, mono?)
PLAN = [("bgm", 75.0, 3, False), ("amb", 60.0, 3, False), ("sfx", None, 2, True)]


def duration(path):
    r = subprocess.run([FFPROBE, "-v", "error", "-show_entries", "format=duration",
                        "-of", "default=noprint_wrappers=1:nokey=1", path],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 0.0


total_before = total_after = 0

for folder, loop, q, mono in PLAN:
    d = os.path.join(AUDIO, folder)
    if not os.path.isdir(d):
        continue
    backup = os.path.join(ROOT, "audio_src", folder)   # OUTSIDE game/ (not built)
    os.makedirs(backup, exist_ok=True)

    # Move any freshly-added .mp3 from the live folder into the backup.
    for name in os.listdir(d):
        if name.lower().endswith(".mp3"):
            shutil.move(os.path.join(d, name), os.path.join(backup, name))

    for name in sorted(os.listdir(backup)):
        if not name.lower().endswith(".mp3"):
            continue
        src = os.path.join(backup, name)
        out = os.path.join(d, name[:-4] + ".ogg")
        cmd = [FFMPEG, "-y", "-i", src]

        seg = (loop + CF) if loop else None
        if seg and duration(src) >= seg + 0.5:
            # head=[0,loop], tail=[loop,loop+CF]; crossfade tail back over head's
            # end -> output length == loop, with a seamless wrap.
            fc = (
                "[0:a]atrim=0:%g,asetpts=N/SR/TB[s];"
                "[s]asplit[a][b];"
                "[a]atrim=0:%g,asetpts=N/SR/TB[head];"
                "[b]atrim=%g:%g,asetpts=N/SR/TB[tail];"
                "[head][tail]acrossfade=d=%g:c1=tri:c2=tri[out]"
                % (seg, loop, loop, seg, CF)
            )
            cmd += ["-filter_complex", fc, "-map", "[out]"]
        cmd += ["-c:a", "libvorbis", "-q:a", str(q)]
        if mono:
            cmd += ["-ac", "1"]
        cmd += [out]

        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode != 0:
            print("FAILED:", name, (r.stderr.strip().splitlines() or [""])[-1])
            continue
        b, a = os.path.getsize(src), os.path.getsize(out)
        total_before += b
        total_after += a
        print("%-26s %6.2f MB -> %5.2f MB" % (name, b / 1048576, a / 1048576))

if total_before:
    print("-" * 50)
    print("TOTAL  %6.2f MB -> %5.2f MB  (%.0f%% smaller)"
          % (total_before / 1048576, total_after / 1048576,
             100 * (1 - total_after / total_before)))
else:
    print("No .mp3 files found under game/audio/.")
