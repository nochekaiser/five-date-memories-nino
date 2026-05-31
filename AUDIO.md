# Audio Prompt List

Generation prompts for every music, ambience, and sound-effect cue the game
uses, tuned to the scenes in `game/script.rpy`. Style anchor for all music:
**Japanese slice-of-life romantic-comedy anime OST — warm, melodic, acoustic +
light orchestral pop, instrumental (no vocals), seamless loop.**

## Technical specs
- **Format:** `.mp3`, `.ogg`, `.opus`, or `.wav` — the loader (`audio.rpy`) is
  extension-agnostic and auto-detects whichever you provide. Just match the
  base filenames below (e.g. drop `bgm_beach.mp3` into `game/audio/bgm/`). MP3
  is fine; `.ogg` is slightly smaller and loops gaplessly if you convert later.
- **BGM:** loopable, ~60–120 s, seamless (no fade gap). No vocals.
- **Ambience:** loopable room tone, no melody/music.
- **SFX:** short one-shots unless noted "loopable".
- **Folders / channels:**
  - `game/audio/bgm/`  → `music` channel (looping)
  - `game/audio/amb/`  → `ambient`/`audio` channel (looping, layered under BGM)
  - `game/audio/sfx/`  → `sound` channel (one-shots)

---

## BGM — 10 tracks → `game/audio/bgm/`

| File | Used in |
|------|---------|
| `bgm_main_menu.ogg` | Title / main menu |
| `bgm_morning_rush.ogg` | Opening — Futaro oversleeps & panics |
| `bgm_beach.ogg` | Beach route (daytime) |
| `bgm_pool.ogg` | Pool route |
| `bgm_park.ogg` | Amusement park route |
| `bgm_cinema.ogg` | Movie route |
| `bgm_festival.ogg` | Shrine festival route |
| `bgm_romance.ogg` | Tender beats (sunset / lazy river / Ferris top / slope) |
| `bgm_confession.ogg` | The kiss scene (emotional swell) |
| `bgm_ending.ogg` | After the kiss / end credits |

**Prompts**

- **bgm_main_menu** — Gentle, warm romantic-comedy anime title theme. Solo piano lead over soft string pad, light glockenspiel, subtle fingerpicked acoustic guitar. Nostalgic, hopeful, a touch bittersweet. ~80 BPM, C major. Instrumental, no vocals, seamless ~90 s loop.
- **bgm_morning_rush** — Frantic, playful comedy cue. Quick pizzicato strings, staccato clarinet/flute, light marimba, brushed drums, a ticking-clock urgency. Bouncy and anxious but funny. ~142 BPM. Instrumental, seamless ~60 s loop.
- **bgm_beach** — Bright, breezy summer beach theme. Ukulele, acoustic guitar, light hand percussion, airy whistled-style flute melody, shimmering bells. Carefree, sunny. ~112 BPM, major key. Instrumental, no vocals, seamless loop.
- **bgm_pool** — Upbeat, splashy fun theme. Bouncy marimba, electric piano/clavinet, claps, playful synth plucks, light funky bass. Energetic and cute. ~118 BPM. Instrumental, seamless loop.
- **bgm_park** — Whimsical amusement-park theme with a music-box/carousel feel. Glockenspiel and celesta melody, waltzing strings, a touch of accordion, twinkly bells. Joyful and wondrous. ~120 BPM (lilting 3/4 welcome). Instrumental, seamless loop.
- **bgm_cinema** — Cozy, intimate indoor theme. Soft Rhodes electric piano, muted jazzy guitar, brushed snare, warm upright bass, gentle vibraphone. Relaxed, quietly romantic, low-key. ~92 BPM. Instrumental, seamless loop.
- **bgm_festival** — Japanese summer *matsuri* theme. Shamisen and koto, taiko drums, shinobue bamboo flute, suzu bells. Festive and lively yet warm; pentatonic flavor blended with light pop. ~108 BPM. Instrumental, seamless loop.
- **bgm_romance** — Tender romantic theme for a quiet emotional moment. Expressive solo piano over lush warm strings, soft sustained pads, delicate harp. Heartfelt, gentle, slightly wistful. ~72 BPM, D major. Instrumental, no vocals, seamless loop.
- **bgm_confession** — Emotional climax love theme. Opens with intimate solo piano, builds to a full warm string section with soft cymbal swells and one soaring violin/cello melody, then resolves softly. Romantic, cathartic, sincere. ~70 BPM. Instrumental, no vocals, ~75 s with a gentle resolved ending (does not need to loop perfectly).
- **bgm_ending** — Warm, contented end-credits theme. Acoustic guitar fingerpicking, piano, gentle strings, glockenspiel, light shaker. Sweet afterglow with a hopeful lift. ~88 BPM. Instrumental, no vocals, seamless loop.

---

## Ambience — 6 loops → `game/audio/amb/`

Layered quietly *under* the BGM for presence. Loopable, no music.

- **amb_room_morning** — Quiet bedroom morning room tone: faint birdsong outside, distant muffled city traffic, a soft clock tick. Calm and sparse. Seamless loop.
- **amb_beach** — Seaside ambience: gentle rolling waves on sand, occasional distant seagulls, soft sea breeze. Relaxed. Seamless loop.
- **amb_pool** — Indoor pool ambience: water laps and splashes, faint echoey reverberant chatter, a distant lifeguard whistle. Seamless loop.
- **amb_park** — Amusement-park ambience: cheerful distant crowd murmur, faint carousel/PA music, occasional far-off coaster rattle and delighted screams. Seamless loop.
- **amb_cinema** — Quiet theater ambience before/after a film: very soft low HVAC hum, faint muffled audience shuffling, distant indistinct movie audio. Seamless loop.
- **amb_festival** — Festival-night ambience: lively crowd chatter, distant taiko and flute, stall sizzling, an occasional bell. Warm and bustling. Seamless loop.

---

## SFX — one-shots → `game/audio/sfx/`

### Interface
- **sfx_ui_select** — Short, soft UI confirm: a warm rounded "pop"/tap with a tiny bell sparkle. Cute, clean. ~0.2 s.
- **sfx_ui_hover** — Very subtle UI hover blip, soft and short. ~0.1 s.
- **sfx_ui_back** — Soft back/cancel tap, slightly lower pitch than confirm. ~0.2 s.
- **sfx_ui_menu** — Light menu-open whoosh with a soft chime. ~0.4 s.

### Story beats
- **sfx_alarm_clock** — Cheap digital alarm-clock beeping, urgent, repeating beeps. ~1.5 s.
- **sfx_phone_buzz** — Smartphone vibrating on a hard wooden desk, rattling. ~1 s.
- **sfx_phone_notify** — Cute short message-notification pop/chime. ~0.4 s.
- **sfx_footsteps_run** — Quick frantic running footsteps on pavement, several steps. ~2 s.
- **sfx_door** — Sliding genkan / front door opening quickly. ~0.6 s.
- **sfx_wave_splash** — A single larger ocean wave rushing in and washing over feet on sand. ~1.5 s.
- **sfx_water_splash** — Playful splash of a hand flicking pool water. ~0.6 s.
- **sfx_crowd_cheer** — Short burst of a delighted amusement-park crowd cheering/laughing. ~1.5 s.
- **sfx_coaster_whoosh** — Roller-coaster car whooshing past fast with joyful screams. ~1.5 s.
- **sfx_ferris_stop** — Mechanical Ferris-wheel hum slowing to a gentle stop with a soft clank. ~1.5 s.
- **sfx_film_reel** — Soft film projector reel clicking and whirring, subtle. ~1 s, loopable.
- **sfx_taiko** — Single deep taiko drum hit with resonant decay. ~1 s.
- **sfx_firework_launch** — Firework launching whistle, ascending. ~1 s.
- **sfx_firework_burst** — Firework exploding burst with crackle, echoing over open air. ~2 s.
- **sfx_festival_bell** — Single bright Japanese suzu / wind-bell chime. ~1 s.
- **sfx_goldfish** — Light water swish of a paper scoop dipping into a goldfish tank. ~0.6 s. *(optional)*

### Romance
- **sfx_heartbeat** — Two slow, soft, close heartbeats (thump-thump), intimate. ~1.5 s, loopable.
- **sfx_kiss** — Very soft, brief, tasteful kiss sound. Subtle. ~0.4 s.

### Transitions
- **sfx_transition** — Gentle scene-change whoosh with a soft shimmer. ~0.7 s.

---

## Suggested cue map (for wiring later)

| Moment | Music | Ambience | SFX |
|--------|-------|----------|-----|
| Main menu | bgm_main_menu | — | ui select/hover |
| Opening room | bgm_morning_rush | amb_room_morning | alarm, phone_buzz, phone_notify, footsteps, door |
| Location menu | (hold/soft) | — | ui select |
| Beach (day) | bgm_beach | amb_beach | wave_splash |
| Beach (sunset) | bgm_romance | amb_beach | — |
| Pool | bgm_pool | amb_pool | water_splash |
| Pool (lazy river) | bgm_romance | amb_pool | — |
| Park | bgm_park | amb_park | crowd_cheer, coaster_whoosh |
| Ferris top | bgm_romance | amb_park | ferris_stop |
| Cinema lobby/dark | bgm_cinema | amb_cinema | film_reel |
| Festival | bgm_festival | amb_festival | taiko, festival_bell, goldfish |
| Festival slope | bgm_romance | amb_festival | firework_launch, firework_burst |
| Kiss scene | bgm_confession | — | heartbeat, kiss |
| Ending / return | bgm_ending | — | — |
