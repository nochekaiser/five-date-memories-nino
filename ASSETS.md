# Image Asset List

Every image the game expects, matching the declarations in `game/script.rpy`.
**55 images total** so far (plus 3 optional UI replacements). All paths are under
`game/images/`.

Sprites are **flat (one full image per outfit + expression)** — the natural fit
for booru/SDXL generation. The game runs with placeholders; each file
auto-activates the moment it is dropped into the correct path. Liveliness comes
from ATL motion (breathing idle, slide-in entrances, hop/shake/flustered/lean-in
reactions) applied to whole sprites — no per-pixel blink/lip-flap in flat mode.

> **SDXL Danbooru prompts:** each section has a `csv` block of `file,danbooru_tags`.
> Tags are real Danbooru tags with underscores replaced by spaces. Add your own
> quality/style tags (e.g. `masterpiece, best quality, anime screencap`) and
> negatives in your SDXL UI. `large breasts` reflects the source character
> design — drop it if unwanted. For sprites, generate with a **consistent
> character design, framing, and scale** so she/he doesn't shift between
> expressions; cut out the background to transparency afterward.

---

## Backgrounds — 13 files → `game/images/`

1920×1080, no characters baked in.

| File | Scene |
|------|-------|
| `bg_futaro_room_morning.png` | Futaro's cramped bedroom, sun through curtains, clock ~10:42 |
| `bg_beach_day.png` | Seaside boardwalk, late morning, bright |
| `bg_beach_sunset.png` | Same beach, orange/pink sunset over water |
| `bg_beach_umbrella.png` | Their spot on the sand under a borrowed parasol |
| `bg_pool_day.png` | Indoor aquatic center, midday, busy |
| `bg_pool_lazyriver.png` | Lazy river, quieter |
| `bg_park_gates_day.png` | Amusement park entrance gates, midday |
| `bg_park_midway.png` | Park midway at dusk — food stalls, game booths, string lights |
| `bg_ferriswheel_evening.png` | View from a Ferris-wheel car at the top, city lights, dusk |
| `bg_cinema_lobby.png` | Theater lobby/concessions, afternoon |
| `bg_cinema_dark.png` | Inside the auditorium, dark, faint screen glow |
| `bg_shrine_festival.png` | Lantern-lit shrine stalls, evening, warm |
| `bg_festival_slope_night.png` | Quiet hillside behind shrine, fireworks in night sky |

```csv
file,danbooru_tags
bg_futaro_room_morning.png,"no humans, scenery, indoors, bedroom, bed, window, curtains, sunlight, morning, alarm clock"
bg_beach_day.png,"no humans, scenery, beach, ocean, sand, sky, blue sky, cloud, day, summer, horizon, outdoors"
bg_beach_sunset.png,"no humans, scenery, beach, ocean, sunset, cloud, horizon, evening, outdoors"
bg_beach_umbrella.png,"no humans, scenery, beach, beach umbrella, sand, ocean, towel, day, summer, outdoors"
bg_pool_day.png,"no humans, scenery, pool, poolside, water, indoors, day"
bg_pool_lazyriver.png,"no humans, scenery, pool, water, indoors"
bg_park_gates_day.png,"no humans, scenery, amusement park, gate, outdoors, sky, blue sky, day"
bg_park_midway.png,"no humans, scenery, amusement park, food stall, stall, lantern, string lights, evening, outdoors"
bg_ferriswheel_evening.png,"no humans, scenery, ferris wheel, amusement park, cityscape, city lights, sky, evening, from above"
bg_cinema_lobby.png,"no humans, scenery, indoors, counter"
bg_cinema_dark.png,"no humans, scenery, indoors, dark, chair"
bg_shrine_festival.png,"no humans, scenery, festival, shrine, paper lantern, lantern, night, stairs, outdoors"
bg_festival_slope_night.png,"no humans, scenery, fireworks, night, night sky, tree, outdoors"
```

---

## Nino sprites — 20 files → `game/images/nino/`

Full-body, transparent background, consistent pose/scale across all 15.
`<outfit>_<expression>.png`.

| Outfit | Expressions |
|--------|-------------|
| sundress (sun hat + sundress over swimsuit) | smug, annoyed, grin, soft, blush, laugh |
| swim (swimsuit) | grin, laugh, blush, soft, smug |
| casual (cute date outfit) | smug, grin, blush, soft, laugh |
| yukata (deep-blue butterfly yukata) | smug, blush, soft, grin |

```csv
file,danbooru_tags
sundress_smug.png,"1girl, solo, nakano nino, go-toubun no hanayome, pink hair, long hair, blunt bangs, butterfly hair ornament, hair ribbon, blue eyes, large breasts, sundress, white dress, sun hat, swimsuit, frills, smug, smirk, closed mouth, full body, standing, looking at viewer, transparent background"
sundress_annoyed.png,"1girl, solo, nakano nino, go-toubun no hanayome, pink hair, long hair, blunt bangs, butterfly hair ornament, hair ribbon, blue eyes, large breasts, sundress, white dress, sun hat, swimsuit, frills, pout, frown, full body, standing, looking at viewer, transparent background"
sundress_grin.png,"1girl, solo, nakano nino, go-toubun no hanayome, pink hair, long hair, blunt bangs, butterfly hair ornament, hair ribbon, blue eyes, large breasts, sundress, white dress, sun hat, swimsuit, frills, grin, smile, open mouth, full body, standing, looking at viewer, transparent background"
sundress_soft.png,"1girl, solo, nakano nino, go-toubun no hanayome, pink hair, long hair, blunt bangs, butterfly hair ornament, hair ribbon, blue eyes, large breasts, sundress, white dress, sun hat, swimsuit, frills, smile, blush, half-closed eyes, closed mouth, full body, standing, looking at viewer, transparent background"
sundress_blush.png,"1girl, solo, nakano nino, go-toubun no hanayome, pink hair, long hair, blunt bangs, butterfly hair ornament, hair ribbon, blue eyes, large breasts, sundress, white dress, sun hat, swimsuit, frills, blush, embarrassed, parted lips, full body, standing, looking at viewer, transparent background"
sundress_laugh.png,"1girl, solo, nakano nino, go-toubun no hanayome, pink hair, long hair, blunt bangs, butterfly hair ornament, hair ribbon, blue eyes, large breasts, sundress, white dress, sun hat, swimsuit, frills, laughing, ^_^, closed eyes, open mouth, happy, full body, standing, looking at viewer, transparent background"
swim_grin.png,"1girl, solo, nakano nino, go-toubun no hanayome, pink hair, long hair, blunt bangs, butterfly hair ornament, blue eyes, large breasts, bikini, swimsuit, navel, grin, smile, open mouth, full body, standing, looking at viewer, transparent background"
swim_laugh.png,"1girl, solo, nakano nino, go-toubun no hanayome, pink hair, long hair, blunt bangs, butterfly hair ornament, blue eyes, large breasts, bikini, swimsuit, navel, laughing, ^_^, closed eyes, open mouth, happy, full body, standing, looking at viewer, transparent background"
swim_blush.png,"1girl, solo, nakano nino, go-toubun no hanayome, pink hair, long hair, blunt bangs, butterfly hair ornament, blue eyes, large breasts, bikini, swimsuit, navel, blush, embarrassed, parted lips, full body, standing, looking at viewer, transparent background"
swim_soft.png,"1girl, solo, nakano nino, go-toubun no hanayome, pink hair, long hair, blunt bangs, butterfly hair ornament, blue eyes, large breasts, bikini, swimsuit, navel, smile, blush, half-closed eyes, closed mouth, full body, standing, looking at viewer, transparent background"
swim_smug.png,"1girl, solo, nakano nino, go-toubun no hanayome, pink hair, long hair, blunt bangs, butterfly hair ornament, blue eyes, large breasts, bikini, swimsuit, navel, smug, smirk, closed mouth, hand on hip, full body, standing, looking at viewer, transparent background"
casual_smug.png,"1girl, solo, nakano nino, go-toubun no hanayome, pink hair, long hair, blunt bangs, butterfly hair ornament, hair ribbon, blue eyes, large breasts, casual, blouse, skirt, cardigan, long sleeves, smug, smirk, closed mouth, full body, standing, looking at viewer, transparent background"
casual_grin.png,"1girl, solo, nakano nino, go-toubun no hanayome, pink hair, long hair, blunt bangs, butterfly hair ornament, hair ribbon, blue eyes, large breasts, casual, blouse, skirt, cardigan, long sleeves, grin, smile, open mouth, full body, standing, looking at viewer, transparent background"
casual_blush.png,"1girl, solo, nakano nino, go-toubun no hanayome, pink hair, long hair, blunt bangs, butterfly hair ornament, hair ribbon, blue eyes, large breasts, casual, blouse, skirt, cardigan, long sleeves, blush, embarrassed, parted lips, full body, standing, looking at viewer, transparent background"
casual_soft.png,"1girl, solo, nakano nino, go-toubun no hanayome, pink hair, long hair, blunt bangs, butterfly hair ornament, hair ribbon, blue eyes, large breasts, casual, blouse, skirt, cardigan, long sleeves, smile, blush, half-closed eyes, closed mouth, full body, standing, looking at viewer, transparent background"
casual_laugh.png,"1girl, solo, nakano nino, go-toubun no hanayome, pink hair, long hair, blunt bangs, butterfly hair ornament, hair ribbon, blue eyes, large breasts, casual, blouse, skirt, cardigan, long sleeves, laughing, ^_^, closed eyes, open mouth, happy, full body, standing, looking at viewer, transparent background"
yukata_smug.png,"1girl, solo, nakano nino, go-toubun no hanayome, pink hair, long hair, blunt bangs, butterfly hair ornament, blue eyes, large breasts, yukata, japanese clothes, floral print, obi, wide sleeves, smug, smirk, closed mouth, full body, standing, looking at viewer, transparent background"
yukata_blush.png,"1girl, solo, nakano nino, go-toubun no hanayome, pink hair, long hair, blunt bangs, butterfly hair ornament, blue eyes, large breasts, yukata, japanese clothes, floral print, obi, wide sleeves, blush, embarrassed, parted lips, full body, standing, looking at viewer, transparent background"
yukata_soft.png,"1girl, solo, nakano nino, go-toubun no hanayome, pink hair, long hair, blunt bangs, butterfly hair ornament, blue eyes, large breasts, yukata, japanese clothes, floral print, obi, wide sleeves, smile, blush, half-closed eyes, closed mouth, full body, standing, looking at viewer, transparent background"
yukata_grin.png,"1girl, solo, nakano nino, go-toubun no hanayome, pink hair, long hair, blunt bangs, butterfly hair ornament, blue eyes, large breasts, yukata, japanese clothes, floral print, obi, wide sleeves, grin, smile, open mouth, full body, standing, looking at viewer, transparent background"
```

---

## Futaro sprites — 7 files → `game/images/futaro/`

Full-body, transparent background, consistent pose/scale. `<outfit>_<expression>.png`.

| Outfit | Expressions |
|--------|-------------|
| morning (rumpled shirt + bedhead, opening only) | neutral, surprised |
| casual (everyday clothes) | neutral, soft, surprised |
| swim (swim trunks) | neutral, soft |

```csv
file,danbooru_tags
morning_neutral.png,"1boy, solo, uesugi fuutarou, go-toubun no hanayome, black hair, bowl cut, short hair, blue eyes, shirt, t-shirt, messy hair, expressionless, serious, closed mouth, full body, standing, looking at viewer, transparent background"
morning_surprised.png,"1boy, solo, uesugi fuutarou, go-toubun no hanayome, black hair, bowl cut, short hair, blue eyes, shirt, t-shirt, messy hair, surprised, open mouth, full body, standing, looking at viewer, transparent background"
casual_neutral.png,"1boy, solo, uesugi fuutarou, go-toubun no hanayome, black hair, bowl cut, short hair, blue eyes, shirt, jacket, pants, casual, expressionless, serious, closed mouth, full body, standing, looking at viewer, transparent background"
casual_soft.png,"1boy, solo, uesugi fuutarou, go-toubun no hanayome, black hair, bowl cut, short hair, blue eyes, shirt, jacket, pants, casual, smile, closed mouth, full body, standing, looking at viewer, transparent background"
casual_surprised.png,"1boy, solo, uesugi fuutarou, go-toubun no hanayome, black hair, bowl cut, short hair, blue eyes, shirt, jacket, pants, casual, surprised, open mouth, full body, standing, looking at viewer, transparent background"
swim_neutral.png,"1boy, solo, uesugi fuutarou, go-toubun no hanayome, black hair, bowl cut, short hair, blue eyes, swim trunks, male swimwear, topless male, bare pectorals, expressionless, serious, closed mouth, full body, standing, looking at viewer, transparent background"
swim_soft.png,"1boy, solo, uesugi fuutarou, go-toubun no hanayome, black hair, bowl cut, short hair, blue eyes, swim trunks, male swimwear, topless male, bare pectorals, smile, closed mouth, full body, standing, looking at viewer, transparent background"
```

---

## Kiss CGs — 5 files → `game/images/`

1920×1080 full illustrations, both characters in frame; one per route.

**The moment to depict (the beat right before / into the kiss):**
Nino has leaned in close, flushed but defiant — that fearless, headlong spark in
her eyes, masking her nerves with one last teasing jab while holding Futaro's
gaze. Futaro is his usual deadpan, but caught off guard, leaning toward her. It's
intimate and quiet: faces near, the route's setting glowing behind them, the rest
of the world blurred out. She's just said *"I'm only doing this because you
actually showed up — so pay attention,"* and then *closes the last of the
distance.* Mood: tender, a little funny, sincere — her bravado cracking into
real affection. Suggested framing: **upper body** (head-to-waist) so the kiss
reads clearly while the setting stays recognizable. Use `kiss, closed eyes` for
the actual kiss, or `imminent kiss` to capture this breath-before instant.

| File | Setting |
|------|---------|
| `cg_kiss_beach.png` | Beach at sunset — orange/pink sky, sea behind them |
| `cg_kiss_pool.png` | Lazy river, drifting close on the water |
| `cg_kiss_park.png` | Ferris-wheel car at the top, city lights below |
| `cg_kiss_movie.png` | Empty dark theater, faint screen glow |
| `cg_kiss_festival.png` | Quiet slope above the festival, fireworks overhead |

These fire exactly on the kiss line, so they use `kiss` (actual lip contact)
with `closed eyes`. Note: booru models render `kiss` inconsistently (faces can
distort) — if a generation comes out messy, swap `kiss, closed eyes` for
`imminent kiss` (the about-to-kiss pose) as a cleaner fallback.

```csv
file,danbooru_tags
cg_kiss_beach.png,"1boy, 1girl, nakano nino, uesugi fuutarou, go-toubun no hanayome, couple, hetero, kiss, closed eyes, blush, pink hair, black hair, beach, ocean, sunset, outdoors"
cg_kiss_pool.png,"1boy, 1girl, nakano nino, uesugi fuutarou, go-toubun no hanayome, couple, hetero, kiss, closed eyes, blush, pink hair, black hair, pool, water, indoors"
cg_kiss_park.png,"1boy, 1girl, nakano nino, uesugi fuutarou, go-toubun no hanayome, couple, hetero, kiss, closed eyes, blush, pink hair, black hair, ferris wheel, amusement park, cityscape, night"
cg_kiss_movie.png,"1boy, 1girl, nakano nino, uesugi fuutarou, go-toubun no hanayome, couple, hetero, kiss, closed eyes, blush, pink hair, black hair, indoors, dark"
cg_kiss_festival.png,"1boy, 1girl, nakano nino, uesugi fuutarou, go-toubun no hanayome, couple, hetero, kiss, closed eyes, blush, pink hair, black hair, yukata, festival, fireworks, night"
```

---

## Story CGs (mid-route) — `game/images/`

Shown during a route (not the kiss). 1920×1080, **upper body / cowboy framing**.
These grow as routes are expanded.

| File | Moment |
|------|--------|
| `cg_beach_arrival.png` | Nino on the boardwalk in sundress + sun hat, posing, caught mid-"well?" |
| `cg_beach_water.png` | Nino & Futaro splashing in the surf, both laughing |
| `cg_pool_race.png` | The two racing/splashing down a pool lane, Nino ahead |
| `cg_pool_float.png` | Drifting close together on a float in the lazy river, quiet |
| `cg_park_haunted.png` | Dark haunted house — Nino clinging to Futaro's arm, flustered |
| `cg_park_ferris.png` | In the Ferris-wheel car at the top, Nino's head on his shoulder, city lights |
| `cg_movie_lobby.png` | Nino juggling a giant popcorn + customized tea at concessions |
| `cg_movie_share.png` | Dark theater, hands meeting in the popcorn, screen glow on faces |
| `cg_festival_yukata.png` | Nino in her butterfly yukata under the lanterns, mid-turn |
| `cg_festival_goldfish.png` | Both crouched at the goldfish-scooping stall, competitive |

```csv
file,danbooru_tags
cg_beach_arrival.png,"1girl, solo, nakano nino, go-toubun no hanayome, pink hair, long hair, blunt bangs, butterfly hair ornament, blue eyes, large breasts, sundress, white dress, sun hat, swimsuit, hand on hip, blush, looking at viewer, beach, ocean, sky, summer, outdoors, cowboy shot"
cg_beach_water.png,"1boy, 1girl, nakano nino, uesugi fuutarou, go-toubun no hanayome, pink hair, black hair, blue eyes, bikini, swimsuit, swim trunks, splashing, water, wet, playing in water, laughing, smile, open mouth, beach, ocean, day, summer, outdoors"
cg_pool_race.png,"1boy, 1girl, nakano nino, uesugi fuutarou, go-toubun no hanayome, pink hair, black hair, bikini, swimsuit, swim trunks, swimming, pool, water, splashing, wet, smile, indoors, competition"
cg_pool_float.png,"1boy, 1girl, nakano nino, uesugi fuutarou, go-toubun no hanayome, pink hair, black hair, blue eyes, bikini, swimsuit, swim trunks, pool, water, innertube, looking at another, blush, close, indoors"
cg_park_haunted.png,"1boy, 1girl, nakano nino, uesugi fuutarou, go-toubun no hanayome, pink hair, black hair, casual, holding arm, clinging, scared, blush, dark, indoors, dramatic shadow"
cg_park_ferris.png,"1boy, 1girl, nakano nino, uesugi fuutarou, go-toubun no hanayome, pink hair, black hair, casual, ferris wheel, sitting, head on another's shoulder, night, cityscape, city lights, window, from side"
cg_movie_lobby.png,"1girl, solo, nakano nino, go-toubun no hanayome, pink hair, long hair, blunt bangs, butterfly hair ornament, blue eyes, casual, popcorn, holding, cup, indoors, smile, looking at viewer"
cg_movie_share.png,"1boy, 1girl, nakano nino, uesugi fuutarou, go-toubun no hanayome, pink hair, black hair, casual, popcorn, sitting, dark, indoors, glowing, close, looking at another"
cg_festival_yukata.png,"1girl, solo, nakano nino, go-toubun no hanayome, pink hair, long hair, blunt bangs, butterfly hair ornament, blue eyes, large breasts, yukata, japanese clothes, floral print, obi, festival, night, paper lantern, lantern, looking at viewer, smile, outdoors, cowboy shot"
cg_festival_goldfish.png,"1boy, 1girl, nakano nino, uesugi fuutarou, go-toubun no hanayome, pink hair, black hair, yukata, japanese clothes, festival, goldfish scooping, goldfish, water, squatting, night, paper lantern, outdoors"
```

---

## Optional — UI art → `game/gui/` (stock placeholders already exist)

| File | Use |
|------|-----|
| `main_menu.png` | Title-screen key visual of Futaro + Nino |
| `game_menu.png` | Pause/menu background |
| `window_icon.png` | App / taskbar icon |

```csv
file,danbooru_tags
main_menu.png,"1boy, 1girl, nakano nino, uesugi fuutarou, go-toubun no hanayome, couple, looking at viewer, pink hair, black hair, blue eyes, smile"
game_menu.png,"no humans, scenery, simple background"
window_icon.png,"1girl, solo, nakano nino, go-toubun no hanayome, pink hair, butterfly hair ornament, blue eyes, portrait, looking at viewer"
```

---

## Directory tree to create

```
game/images/
├── bg_*.png            (13 backgrounds)
├── cg_kiss_*.png       (5 kiss CGs)
├── cg_*.png            (10 story CGs)
├── nino/               (20 sprites: <outfit>_<expression>.png)
└── futaro/             (7 sprites: <outfit>_<expression>.png)
```

The title-screen menu animation reuses the four `nino/<outfit>_soft.png` sprites,
so those exist already in the list above.

---

## Sprite resolution & pose

**Resolution / canvas — auto-fit, so size is flexible**
- The `sprite()` helper in `script.rpy` wraps every sprite in `fit "contain"`
  with `xysize (860, 1000)`, so a source PNG of **any resolution** is scaled
  (aspect preserved) to a consistent on-screen height and bottom-anchored.
  **You do not need to resize** — drop in whatever your generator outputs.
- Recommended generation: SDXL portrait bucket **832×1216** (or 896×1152),
  hires/upscale ~1.5–2× for detail, cut background to transparency. Done.
- What matters is **orientation and framing**, not pixel count: keep it
  **portrait**, the figure **full-body, horizontally centered, feet at the
  bottom of the canvas**, facing forward/slightly inward, with a little
  transparent margin around the edges.
- If you want a taller/shorter on-screen size, change `SPRITE_BOX` in
  `script.rpy` (currently `(860, 1000)` — width cap, height) in one place.
- CGs are different: full **1920×1080** landscape (these use `img()`, not fit).

**Pose consistency**
- **Within one outfit:** keep the **same body/pose** and change only the face
  across its expression variants (lock the seed or inpaint the face). Otherwise
  the character visibly jumps when the expression swaps mid-scene.
- **Across outfits:** a different pose is fine (different scenes), but keep the
  **same scale, framing, and foot/eye height** so left/right staging stays stable.

**Blinking** — not used in flat mode. To add it, generate an eyes-closed variant
per pose (e.g. `sundress_soft_blink.png`) and a small ATL tweak can flash to it;
ask and it can be re-wired. Otherwise the breathing/reaction motion already keeps
sprites alive.

## Character reference

See `lore/nino-nakano.md` and `lore/futaro-uesugi.md` for canonical appearance,
color, and styling details (e.g. Nino's salmon-pink hair and twin butterfly
ribbons; Futaro's black bowl cut and serious expression).
