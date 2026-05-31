# The script of the game goes in this file.

# Characters ##################################################################

define n = Character(_("Nino"), color="#d24a7a")
define f = Character(_("Futaro"), color="#3f6fb0")
# `narrator` (no speaker) is used for scene description and Futaro's inner monologue.


# Images ######################################################################
#
# Drop the final art into game/images/ using the filenames below. Until a file
# exists, img() returns a labelled Ren'Py placeholder so the game still runs.
# - Backgrounds & CGs: 1920x1080.
# - Sprites: tall transparent PNGs, ~1080px tall, centered.

init -1 python:

    def img(path, kind="bg"):
        # Real art if present in game/images/, otherwise a fallback:
        #   kind "bg"/"girl"/"boy" -> a labelled Placeholder figure
        #   kind None              -> Null() (nothing). Use for overlay layers
        #                             (faces, eyelids, mouths) so a missing file
        #                             doesn't stamp a whole placeholder figure.
        if renpy.loadable(path):
            return path
        if kind is None:
            return Null()
        return Placeholder(kind)

    # Sprites are shown UNCROPPED (full body) but scaled up large and anchored
    # to a "ground" line BELOW the screen (GROUND, defined near the transforms),
    # so the legs run off the bottom of the viewport. The screen edge does the
    # clipping — NOT a hard crop edge — so the breathing/hop motion never reveals
    # a flat cut; you just see slightly more or less leg. Heads stay in frame,
    # and anchoring the feet to a shared ground keeps Futaro visibly taller.
    #   SPRITE_NINO_H  on-screen height of Nino's full body, in px
    #   FUTARO_SCALE   Futaro rendered this much taller (canon 178 vs 159 cm)
    #   SPRITE_W_CAP   max sprite width (raise if a sprite clips at the sides;
    #                  lower to push the two characters further apart)
    # (Backgrounds and CGs are full-screen and keep using img() directly.)
    SPRITE_NINO_H = 1340
    FUTARO_SCALE = 1.12
    SPRITE_W_CAP = 1100

    def sprite(path, kind="girl"):
        h = int(SPRITE_NINO_H * (FUTARO_SCALE if kind == "boy" else 1.0))
        return Transform(img(path, kind), fit="contain", xysize=(SPRITE_W_CAP, h))

# --- Backgrounds ---
image bg futaro_room_morning = img("images/bg_futaro_room_morning.png")
image bg beach_day           = img("images/bg_beach_day.png")
image bg beach_sunset        = img("images/bg_beach_sunset.png")
image bg beach_umbrella      = img("images/bg_beach_umbrella.png")
image bg pool_day            = img("images/bg_pool_day.png")
image bg pool_lazyriver      = img("images/bg_pool_lazyriver.png")
image bg park_gates_day      = img("images/bg_park_gates_day.png")
image bg park_midway         = img("images/bg_park_midway.png")
image bg ferriswheel_evening = img("images/bg_ferriswheel_evening.png")
image bg cinema_lobby        = img("images/bg_cinema_lobby.png")
image bg cinema_dark         = img("images/bg_cinema_dark.png")
image bg shrine_festival     = img("images/bg_shrine_festival.png")
image bg festival_slope_night = img("images/bg_festival_slope_night.png")

# --- Sprites: FLAT (one full image per outfit + expression) -------------------
#
# Each pose is a complete character image — the natural fit for booru/SDXL
# generation. Files live at game/images/<char>/<outfit>_<expression>.png, and
# every `show nino <outfit> <expression>` in the routes maps to exactly one of
# them. Liveliness comes from the ATL motion transforms (breathe / enter / hop /
# shake / flustered / lean_in) applied via `at`; those animate the whole sprite,
# so no aligned overlays are needed. (Per-pixel blink and lip-flap are not used
# in flat mode — see ASSETS.md if you later want eyes-closed variants for blinks.)

# --- Nino ---
image nino sundress smug    = sprite("images/nino/sundress_smug.png", "girl")
image nino sundress annoyed = sprite("images/nino/sundress_annoyed.png", "girl")
image nino sundress grin    = sprite("images/nino/sundress_grin.png", "girl")
image nino sundress soft    = sprite("images/nino/sundress_soft.png", "girl")
image nino sundress blush   = sprite("images/nino/sundress_blush.png", "girl")
image nino sundress laugh   = sprite("images/nino/sundress_laugh.png", "girl")
image nino swim grin  = sprite("images/nino/swim_grin.png", "girl")
image nino swim laugh = sprite("images/nino/swim_laugh.png", "girl")
image nino swim blush = sprite("images/nino/swim_blush.png", "girl")
image nino swim soft  = sprite("images/nino/swim_soft.png", "girl")
image nino swim smug  = sprite("images/nino/swim_smug.png", "girl")
image nino casual smug  = sprite("images/nino/casual_smug.png", "girl")
image nino casual grin  = sprite("images/nino/casual_grin.png", "girl")
image nino casual blush = sprite("images/nino/casual_blush.png", "girl")
image nino casual soft  = sprite("images/nino/casual_soft.png", "girl")
image nino casual laugh = sprite("images/nino/casual_laugh.png", "girl")
image nino yukata smug  = sprite("images/nino/yukata_smug.png", "girl")
image nino yukata blush = sprite("images/nino/yukata_blush.png", "girl")
image nino yukata soft  = sprite("images/nino/yukata_soft.png", "girl")
image nino yukata grin  = sprite("images/nino/yukata_grin.png", "girl")

# --- Futaro ---
image futaro morning neutral   = sprite("images/futaro/morning_neutral.png", "boy")
image futaro morning surprised = sprite("images/futaro/morning_surprised.png", "boy")
image futaro casual neutral    = sprite("images/futaro/casual_neutral.png", "boy")
image futaro casual soft       = sprite("images/futaro/casual_soft.png", "boy")
image futaro casual surprised  = sprite("images/futaro/casual_surprised.png", "boy")
image futaro swim neutral      = sprite("images/futaro/swim_neutral.png", "boy")
image futaro swim soft         = sprite("images/futaro/swim_soft.png", "boy")

# --- Event CGs (one per route; selected via kiss_cg before jumping) ---
image cg_kiss_beach    = img("images/cg_kiss_beach.png")
image cg_kiss_pool     = img("images/cg_kiss_pool.png")
image cg_kiss_park     = img("images/cg_kiss_park.png")
image cg_kiss_movie    = img("images/cg_kiss_movie.png")
image cg_kiss_festival = img("images/cg_kiss_festival.png")

# --- Story CGs (shown mid-route) ---
image cg_beach_arrival = img("images/cg_beach_arrival.png")
image cg_beach_water   = img("images/cg_beach_water.png")
image cg_pool_race     = img("images/cg_pool_race.png")
image cg_pool_float    = img("images/cg_pool_float.png")
image cg_park_haunted  = img("images/cg_park_haunted.png")
image cg_park_ferris   = img("images/cg_park_ferris.png")
image cg_movie_lobby   = img("images/cg_movie_lobby.png")
image cg_movie_share   = img("images/cg_movie_share.png")
image cg_festival_yukata   = img("images/cg_festival_yukata.png")
image cg_festival_goldfish = img("images/cg_festival_goldfish.png")


# Sprite motion (ATL) #########################################################
#
# Every transform is parameterized by `x` (horizontal screen position, where
# 0.25 = left, 0.5 = center, 0.78 = right) and ends in a perpetual "breathing"
# loop, so sprites keep a gentle living idle after any one-shot reaction.
# First show of a sprite uses one of these via `at`; later expression-only
# shows omit `at` and inherit the running motion.

# Gentle idle: subtle vertical bob + micro zoom pulse. Forever.
# The feet/ground line — placed BELOW the 1080 screen so full-body sprites run
# off the bottom of the viewport (legs clipped by the screen edge, not a crop).
# Raise to push characters down (show less leg); lower to show more.
define GROUND = 1560

transform breathe(x):
    xalign x
    yanchor 1.0
    ypos GROUND
    subpixel True
    block:
        ease 1.8 yoffset -7 zoom 1.004
        ease 1.8 yoffset 0 zoom 1.000
        repeat

# Entrance: fade in (optionally sliding from `fromx` px away), then breathe.
transform enter(x, fromx=0):
    xalign x
    yanchor 1.0
    ypos GROUND
    subpixel True
    alpha 0.0
    xoffset fromx
    parallel:
        ease 0.45 alpha 1.0
    parallel:
        ease 0.45 xoffset 0
    block:
        ease 1.8 yoffset -7 zoom 1.004
        ease 1.8 yoffset 0 zoom 1.000
        repeat

# Startle: a sharp double jolt upward (Futaro realizing he's late), then breathe.
transform startle(x):
    xalign x
    yanchor 1.0
    ypos GROUND
    subpixel True
    ease 0.06 yoffset -18
    ease 0.06 yoffset 0
    ease 0.06 yoffset -10
    ease 0.06 yoffset 0
    block:
        ease 1.8 yoffset -7 zoom 1.004
        ease 1.8 yoffset 0 zoom 1.000
        repeat

# Hop: an excited little bounce (grinning / laughing), then breathe.
transform hop(x):
    xalign x
    yanchor 1.0
    ypos GROUND
    subpixel True
    easeout 0.12 yoffset -45
    easein 0.20 yoffset 0
    block:
        ease 1.8 yoffset -7 zoom 1.004
        ease 1.8 yoffset 0 zoom 1.000
        repeat

# Shake: a quick horizontal jitter (annoyed / indignant), then breathe.
transform shake(x):
    xalign x
    yanchor 1.0
    ypos GROUND
    subpixel True
    ease 0.05 xoffset -16
    ease 0.05 xoffset 16
    ease 0.05 xoffset -12
    ease 0.05 xoffset 10
    ease 0.05 xoffset 0
    block:
        ease 1.8 yoffset -7 zoom 1.004
        ease 1.8 yoffset 0 zoom 1.000
        repeat

# Flustered: a flinch back-and-up, then settle into breathe (blushing).
transform flustered(x):
    xalign x
    yanchor 1.0
    ypos GROUND
    subpixel True
    easein 0.08 yoffset -22 xoffset 12
    ease 0.30 yoffset 0 xoffset 0
    block:
        ease 1.8 yoffset -7 zoom 1.004
        ease 1.8 yoffset 0 zoom 1.000
        repeat

# Lean in: drift toward the viewer and hold (the breath before the kiss).
transform lean_in(x):
    xalign x
    yanchor 1.0
    ypos GROUND
    subpixel True
    ease 0.7 zoom 1.06 yoffset -6


# Title-screen Nino ###########################################################
#
# Cycles through all four outfits (each fades in/out), bottom-right, with a
# gentle breathing idle. The auto-blink lives inside the `nino` layeredimage, so
# she keeps blinking through this too.

image nino_menu:
    alpha 0.0
    block:
        "nino sundress soft"
        ease 0.7 alpha 1.0
        pause 4.5
        ease 0.7 alpha 0.0
        "nino swim soft"
        ease 0.7 alpha 1.0
        pause 4.5
        ease 0.7 alpha 0.0
        "nino casual soft"
        ease 0.7 alpha 1.0
        pause 4.5
        ease 0.7 alpha 0.0
        "nino yukata soft"
        ease 0.7 alpha 1.0
        pause 4.5
        ease 0.7 alpha 0.0
        repeat

transform menu_nino:
    xalign 1.0
    xoffset -780          # shift left from the right edge (more negative = further left)
    yanchor 1.0
    ypos GROUND
    subpixel True
    block:
        ease 2.2 yoffset -8
        ease 2.2 yoffset 0
        repeat


# Splashscreen / disclaimer ###################################################
#
# Shown once at launch, before the main menu. Click or wait to continue.

init python:
    # Disclaimer text per language, selected at splashscreen time based on the
    # language picked on the first screen. Falls back to English for any language
    # without an entry. Names/tags are preserved across all versions.
    DISCLAIMERS = {
        None: (
            "{size=46}This is an unofficial, fan-made visual novel.{/size}\n\n"
            "{i}The Quintessential Quintuplets{/i} (Gotōbun no Hanayome) and all of its\n"
            "characters are the creation and property of {b}Negi Haruba{/b}, Kodansha,\n"
            "and their respective rights holders. All rights reserved to them.\n\n"
            "This is a non-commercial work made by a fan, for fans.\n"
            "No copyright infringement is intended.\n\n"
            "All art, music, and sound in this game were AI-generated by {b}nochekaiser881{/b}."
        ),
        "japanese": (
            "{size=46}これは非公式のファンメイド・ビジュアルノベルです。{/size}\n\n"
            "{i}五等分の花嫁{/i}（Gotōbun no Hanayome）およびその登場人物はすべて、\n"
            "{b}春場ねぎ{/b}先生、講談社、ならびに各権利者の創作物および財産です。\n"
            "すべての権利はそれらの権利者に帰属します。\n\n"
            "本作はファンによる非営利の制作物です。\n"
            "著作権を侵害する意図はありません。\n\n"
            "本作のすべてのアート・音楽・音声は{b}nochekaiser881{/b}によりAI生成されました。"
        ),
        "schinese": (
            "{size=46}这是一部非官方的同人视觉小说。{/size}\n\n"
            "{i}五等分的新娘{/i}（Gotōbun no Hanayome）及其所有角色，\n"
            "均为{b}春场葱{/b}、讲谈社及各自版权方的创作与财产。\n"
            "一切权利归其所有者所有。\n\n"
            "本作品是粉丝制作的非商业作品。\n"
            "无意侵犯任何版权。\n\n"
            "本游戏中的所有美术、音乐和音效均由{b}nochekaiser881{/b}通过AI生成。"
        ),
        "korean": (
            "{size=46}이것은 비공식 팬메이드 비주얼 노벨입니다.{/size}\n\n"
            "{i}5등분의 신부{/i}(Gotobun no Hanayome)와 모든 등장인물은\n"
            "{b}하루바 네기{/b}, 코단샤 및 각 권리자의 창작물이자 재산입니다.\n"
            "모든 권리는 해당 권리자에게 있습니다.\n\n"
            "본 작품은 팬이 만든 비영리 작품입니다.\n"
            "저작권을 침해할 의도는 없습니다.\n\n"
            "이 게임의 모든 아트, 음악, 사운드는 {b}nochekaiser881{/b}이 AI로 생성했습니다."
        ),
        "spanish": (
            "{size=46}Esta es una novela visual no oficial, hecha por fans.{/size}\n\n"
            "{i}The Quintessential Quintuplets{/i} (Gotōbun no Hanayome) y todos sus\n"
            "personajes son creación y propiedad de {b}Negi Haruba{/b}, Kodansha\n"
            "y sus respectivos titulares de derechos. Todos los derechos reservados.\n\n"
            "Esta es una obra sin fines de lucro hecha por un fan, para fans.\n"
            "No se pretende infringir ningún derecho de autor.\n\n"
            "Todo el arte, la música y el sonido fueron generados por IA por {b}nochekaiser881{/b}."
        ),
    }


label splashscreen:

    scene black

    # First screen: pick a language. The main menu (and everything after) then
    # renders in that language's font via the replacement map in fonts.rpy.
    $ quick_menu = False
    call screen language_select
    $ quick_menu = True

    # Disclaimer in the chosen language (falls back to English).
    $ _disclaimer_text = DISCLAIMERS.get(_preferences.language, DISCLAIMERS[None])
    show expression Text(
        _disclaimer_text,
        text_align=0.5, line_spacing=8, color="#ffffff", outlines=[(0, "#000000", 0, 0)]
    ) at truecenter as disclaimer with Dissolve(0.8)

    $ renpy.pause(6.0, hard=False)

    hide disclaimer with Dissolve(0.8)
    $ renpy.pause(0.3)
    return


# The game starts here. #######################################################

label start:

    # INT. UESUGI APARTMENT - FUTARO'S ROOM - MORNING

    scene bg futaro_room_morning with fade
    $ play_bgm("morning_rush")
    $ play_amb("room_morning")
    show futaro morning neutral at enter(0.5)

    $ sfx("phone_buzz")
    "Sunlight stabs through the curtains. Somewhere, a phone is buzzing itself off the edge of the desk."

    "Futaro Uesugi cracks one eye open, registers the time on his alarm clock, and goes very, very still."

    show futaro morning surprised at startle(0.5)
    f "...10:42."

    "The number does not change no matter how long he glares at it. Downstairs, Raiha's voice drifts up: 'Onii-chan, weren't you meeting someone today?'"

    f "The date. With Nino. We agreed on eleven."

    $ sfx("footsteps_run")
    "He is out of bed, into yesterday's shirt, and halfway to the door before his brain finishes the calculation."

    show futaro morning neutral
    f "Thirty-eight minutes. Tight, but I can make it. I just have to be efficient about—"

    "He stops dead in the genkan, one shoe on."

    show futaro morning surprised at startle(0.5)
    f "...Where."

    "A cold, academic sort of dread settles over him — the same feeling as flipping a test over and not recognizing a single question. He, Futaro Uesugi, top of his year, who can hold a dozen textbooks in his head at once."

    f "We decided on a place. I am almost certain we decided on a place. I do not forget variables."

    $ sfx("phone_notify")
    "His phone offers no help: the chat is just Nino sending a sticker of an annoyed cat on her rabbit-print phone case, followed by 'Don't be late. I mean it.'"

    f "No address. Of course. Why would she make this easy."

    "He thumbs the charm bracelet Raiha gave him — a habit he'd never admit to a classmate. For a man who insists romance is the single furthest-removed act from academics, he places a suspicious amount of faith in charms and horoscopes."

    show futaro morning neutral
    f "...Aries. 'A day to trust your instincts.' Fine. Instincts it is."

    "He casts his mind back over the past week with Nino. Five possibilities surface — each one suspiciously like the setup to an episode of some show Raiha watches."

    f "Process of elimination. I get exactly one guess before she decides I stood her up. So. Where would Nino want to go?"

    # Player chooses the date location. Every route is "correct" and leads to a
    # kiss. The ending loops back HERE (not to the main menu) so the player can
    # play through all five "memories."

label date_choices:

    menu:
        "Where did Nino want to meet?"

        "The beach":
            jump beach_route

        "The pool":
            jump pool_route

        "The amusement park":
            jump amusement_route

        "The movie theater":
            jump movie_route

        "The shrine festival":
            jump festival_route


# ROUTE 1 — BEACH #############################################################

label beach_route:

    # EXT. SEASIDE BOARDWALK - LATE MORNING

    scene bg beach_day with fade
    $ play_bgm("beach")
    $ play_amb("beach")

    f "The beach. She spent twenty minutes complaining about a swimsuit she 'paid way too much for and had nowhere to wear.' It was the beach."

    "Futaro sprints for the train, and twenty-five minutes later the smell of salt hits him. He climbs the last of the boardwalk steps, scanning the crowd —"

    "— and stops."

    # CG: the sundress reveal
    scene cg_beach_arrival with dissolve
    $ sfx("wave_splash")
    "Sun hat. White sundress over a swimsuit she'd clearly agonized over for a week. The twin butterfly ribbons bright against all that blue. For one undignified second, the top student of Asahiyama High forgets the entire greeting he'd rehearsed on the train."

    n "...Well? You're staring. Either say something or go buy me shaved ice to make up for it."

    f "You look good."

    "It comes out flat and immediate, the way he reports a verified fact. Nino's pose — one hand on her hip, chin up — falters."

    n "—! Tch. You can't just {i}lead{/i} with that. You've got no follow-through, no — no setup —"

    # back to the scene
    scene bg beach_day with dissolve
    show nino sundress smug at enter(0.78, 240)

    n "...You're four minutes early, for the record. I was fully prepared to be furious at you."

    show futaro swim neutral at enter(0.25, -240)

    f "Sorry to disappoint."

    show nino sundress grin at hop(0.78)
    n "Don't apologize, Uesugi, it ruins the effect. Come on — I staked out the best spot before the families could take it."

    # EXT. BEACH - THEIR SPOT - MIDDAY

    scene bg beach_umbrella with dissolve
    show futaro swim neutral at enter(0.25)
    show nino sundress soft at enter(0.78)

    "She's claimed a patch of sand under a borrowed parasol and laid out a spread that would shame most restaurants — onigiri lined up like soldiers, a flask of cold tea, three kinds of side dishes in stacked boxes."

    f "You cooked all of this."

    show nino sundress smug
    n "Obviously. You think I'd trust a beach stall to feed us? Sit. Eat. And actually {i}react{/i} this time."

    "He bites into an onigiri. Chews. His expression does not change, because it never does."

    f "It's adequate."

    show nino sundress annoyed at shake(0.78)
    n "...Adequate. I hauled a cooler down two flights of stairs for {i}adequate{/i}."

    f "That's not fair, and you know it. I genuinely can't tell — everything's just registered 'food' to me since I was a kid. But."

    f "I've eaten three. I don't keep eating things I dislike. That's the most honest data I can give you."

    "Nino opens her mouth to fire back. Then doesn't. She looks at the half-empty box, then out at the water, and something in her shoulders softens."

    show nino sundress soft
    n "...One day I'm gonna have my own place. A real restaurant. And I'll make one thing — just one — that even your broken tongue can taste. Out of spite."

    f "I'd eat there."

    n "You'd better. Founding customer. I'll still charge you full price."

    "He almost smiles. She catches the almost, and looks insufferably pleased with herself for the rest of the meal."

    # EXT. BEACH - SHORELINE - AFTERNOON

    "By early afternoon she's decided the food was a warm-up and the water is the main event."

    n "Up. We didn't come all the way out here to sit in the shade like a pair of retirees."

    f "Some of us photosynthesize. From a safe, dry distance."

    show nino sundress grin at hop(0.78)
    n "Not today you don't."

    "She seizes his wrist and hauls him toward the surf before he can file an objection."

    # CG: water fight
    scene cg_beach_water with dissolve
    $ sfx("water_splash")
    "The first wave catches them both at the knees. Nino shrieks, retaliates on pure instinct, and a war breaks out that he has no tactical hope of winning — she's faster, meaner, and laughing the entire time."

    n "The pride of Asahiyama High! Undone by a girl and some seawater!"

    f "I'm gathering intelligence."

    n "You're getting {i}wrecked{/i}, is what you're gathering!"

    "He times a wave wrong on purpose and catches her mid-boast. For a second she just stands there, hair plastered to her face, stunned — then she laughs so hard she has to grab his arm to stay upright."

    "He decides, privately and with full academic certainty, that he would lose this exact way again. As many times as it took."

    # back to the scene, both soaked
    scene bg beach_day with dissolve
    show futaro swim soft at enter(0.25)
    show nino sundress laugh at enter(0.78)

    "Later they drop onto the warm sand to dry off, breathing hard, the tide hissing in and out a few feet from them."

    show nino sundress soft
    n "...Okay. Fine. I'll admit it. This was a good idea. Mine, obviously."

    f "Obviously."

    "She knocks her shoulder into his — and doesn't move it away after."

    # EXT. SEASIDE - SUNSET

    scene bg beach_sunset with dissolve
    $ play_bgm("romance")
    show futaro swim soft at enter(0.25)
    show nino sundress soft at enter(0.78)

    "By the time the sun starts to drop, they're sitting side by side, shoulders touching, the sky gone orange and pink over the water. The beach has emptied out around them, the noise of the day pulling back like the tide."

    n "Hey. Uesugi."

    f "What."

    n "Turn your head."

    "He does. She's closer than he expected — close enough that the rest of the world blurs out behind her."

    show nino sundress soft at lean_in(0.78)
    n "You almost forgot where to find me today, didn't you."

    f "...How could you possibly know that."

    n "Because you're you, Fuu-kun. Idiot. ...I'm glad you figured it out anyway."

    "She's smiling when she says it, and she doesn't pull away. The waves fill the silence."

    $ kiss_cg = "cg_kiss_beach"
    $ after_word = "the hush of the waves and the last light on the water"
    jump kiss_scene


# ROUTE 2 — POOL ##############################################################

label pool_route:

    # INT. AQUATIC CENTER - MIDDAY

    scene bg pool_day with fade
    $ play_bgm("pool")
    $ play_amb("pool")

    f "The pool. She said the beach was 'too much sand for too little payoff.' It's the pool."

    "He makes it with two minutes to spare. The air is thick with chlorine and the shrieks of children. Nino is waiting by the lockers — and the swimsuit she 'paid too much for' has, apparently, found its occasion."

    show nino swim smug at enter(0.78, 240)

    n "There he is. The legendary Futaro Uesugi, defeated by a clock."

    show futaro swim neutral at enter(0.25, -240)

    f "I'm on time."

    n "*Barely.* You look like you sprinted the whole way. ...And don't think I didn't catch you doing a double-take just now, either."

    f "I was confirming the meeting location."

    show nino swim grin at hop(0.78)
    n "Uh-huh. 'The location.' Sure."

    "Something in her expression softens for half a second before she buries it under a grin and shoves a rented float into his arms."

    n "Lucky for you, I'm feeling generous. Hold this. We're racing."

    f "We're — I didn't agree to —"

    n "First one to the far wall doesn't have to buy the other a melon soda. Go!"

    # CG: the race
    scene cg_pool_race with dissolve
    $ sfx("water_splash")
    "She is, it turns out, a menace in the water — fast, merciless, and already half a length ahead before he's processed that the race started. Futaro keeps pace on pure stubbornness, which is the only athletic resource he has ever owned."

    n "Pathetic! A genius who can't even win a single lap!"

    f "I'm conserving energy."

    n "You have been 'conserving energy' since we got here. Admit it — you're hopeless at anything that isn't a textbook."

    f "...I have no rebuttal. My body is a library, not a gym."

    "She laughs so hard she swallows half the lane and has to cling to the lane-rope, and somehow that — a soaked, cackling, completely undignified Nino — is the image that refuses to leave his head for the rest of the afternoon."

    # INT. AQUATIC CENTER - POOLSIDE - AFTERNOON

    scene bg pool_day with dissolve
    show futaro swim neutral at enter(0.25)
    show nino swim soft at enter(0.78)

    "Two melon sodas later (he lost, twice, and paid without comment) they sit on the warm tile with their feet in the water, the early panic of the morning a distant thing now."

    n "So. You really sprinted the whole way here. In this heat. For me."

    f "You said 'don't be late' and underlined 'I mean it.'"

    n "I send that to everyone."

    f "You sent it to me. So I ran."

    show nino swim blush at flustered(0.78)
    n "...You're doing the thing again. Where you say something huge in the same voice you'd use to read a train schedule."

    f "Is it working."

    show nino swim soft
    n "...Shut up and kick your feet. We're having a moment, apparently, and you're ruining the pacing."

    # INT. AQUATIC CENTER - LAZY RIVER - EVENING

    scene bg pool_lazyriver with dissolve
    $ play_bgm("romance")
    show futaro swim neutral at enter(0.25)
    show nino swim soft at enter(0.78)

    "As the place starts to empty they drift into the lazy river, the float turning them in slow, lazy circles. Nino rests her arms on the edge, chin on her hands, watching him."

    n "You know... most people would've just texted me 'sorry, where are we meeting?' But not you. Too proud."

    f "...That's not why."

    n "No?"

    show futaro swim soft
    f "I wanted to figure it out myself. Because it was you. Texting felt like cheating on a test I actually wanted to pass."

    "The words are out before his careful, frugal brain can stop them. Nino — who can fire off ten teasing remarks a minute — goes pink to the ears and finds she has none loaded."

    show nino swim blush at flustered(0.78)
    n "...Say things like that with some warning next time, Fuu-kun."

    # CG: drifting close on the float
    scene cg_pool_float with dissolve
    $ sfx("water_splash")
    "The float drifts them gently into a quiet bend, away from the last of the noise. She doesn't tease this time. She just looks at him — close, unguarded, the water gone still and silver around them."

    $ kiss_cg = "cg_kiss_pool"
    $ after_word = "the lap of the water and the echo of the emptying hall"
    jump kiss_scene


# ROUTE 3 — AMUSEMENT PARK ####################################################

label amusement_route:

    # EXT. AMUSEMENT PARK - GATES - MIDDAY

    scene bg park_gates_day with fade
    $ play_bgm("park")
    $ play_amb("park")

    f "The amusement park. She'd been not-so-subtly leaving the discount coupon on top of my bag for a week. It's the park."

    "He arrives breathless at the front gates. Nino is leaning against the ticket booth, already holding two passes, looking entirely too pleased with herself — nails freshly done, butterfly ribbons bright in the sun."

    show nino casual smug at enter(0.78, 240)

    n "I bought yours. You can pay me back in takoyaki."

    show futaro casual neutral at enter(0.25, -240)

    f "That's... a strangely fair exchange rate."

    n "I'm a strangely fair person. Now hurry up — the coaster line only gets longer while you stand there calculating."

    "She's right. He spends the calculation anyway. They lose."

    # EXT. AMUSEMENT PARK - RIDES - AFTERNOON

    $ sfx("coaster_whoosh")
    $ sfx("crowd_cheer")
    "She runs him ragged. The coaster, twice. A teacup ride she steers like she's holding a grudge against centrifugal force. Then the haunted house — where the cool, fearless Nino Nakano lasts exactly one animatronic ghoul before her hand clamps onto his sleeve."

    # CG: haunted house
    scene cg_park_haunted with dissolve
    n "I'm {i}not{/i} scared. The lighting's just bad. Strategically bad."

    f "Your nails are in my arm."

    n "Tactical grip. Keep walking."

    "He keeps walking. He does not mention that she doesn't let go until they're back in the sun — and that he made no particular effort to speed up."

    # EXT. AMUSEMENT PARK - MIDWAY - EVENING

    scene bg park_midway with dissolve
    show futaro casual neutral at enter(0.25)
    show nino casual smug at enter(0.78)

    "At a shooting gallery she wins an absurd cat plush on her first try, with the cold precision of a sniper, and immediately shoves it into his arms."

    show nino casual grin at hop(0.78)
    n "Hold my cat. His name is Uesugi now. He looks dumb and reliable. Just like you."

    f "I'm honored. He and I have a lot in common — we both do whatever you say."

    show nino casual laugh at hop(0.78)
    n "Ha! See, that one was actually good. Write it down."

    "They split takoyaki on a bench while the park lights flicker on around them, gold and pink against the dimming sky. She steals the last one. He lets her."

    show nino casual soft
    n "...I had a list, you know. Of places I figured you might guess. I kept it in my phone all week. Just in case you actually remembered."

    f "How many were on it?"

    n "...Five."

    f "And if I'd picked wrong?"

    n "Then I'd have been at the right one anyway, being furious and eating your share of the takoyaki. Obviously."

    # EXT. AMUSEMENT PARK - FERRIS WHEEL - NIGHT

    scene bg ferriswheel_evening with dissolve
    $ play_bgm("romance")
    show futaro casual neutral at enter(0.25)
    show nino casual soft at enter(0.78)

    "By full dark they queue for the Ferris wheel. The car lifts them up over the whole glittering park, the city spreading out in light to the horizon."

    n "...Okay. I'll admit it. This was a good day."

    f "High praise."

    n "Don't get used to it."

    # CG: ferris wheel summit
    scene cg_park_ferris with dissolve
    $ sfx("ferris_stop")
    "At the very top, the wheel pauses. Nino goes quiet, looking out at the lights — then, carefully, like she's the nervous one for once, she leans her head against his shoulder."

    n "You really came running, huh. Even though you forgot where. ...I could tell, by the way. I can always tell with you."

    f "I'd have searched every one of those five places before I gave up."

    n "...You counted them too."

    f "I counted them too."

    "She lifts her head. They're alone, suspended above the world, and she's looking at him like the answer to a question she already knew."

    $ kiss_cg = "cg_kiss_park"
    $ after_word = "the creak of the Ferris wheel and the city glittering far below"
    jump kiss_scene


# ROUTE 4 — MOVIE DATE ########################################################

label movie_route:

    # INT. CINEMA - LOBBY - AFTERNOON

    scene bg cinema_lobby with fade
    $ play_bgm("cinema")
    $ play_amb("cinema")

    f "The movie theater. She'd circled the showtime in red pen and left the paper where I'd see it. Subtlety was never Nino's strength. It's the theater."

    "He skids into the lobby right as the second bell rings. Nino is by the concessions, balancing a tub of popcorn the size of a small child and a cup of black tea she's customized within an inch of its life."

    # CG: the lobby
    scene cg_movie_lobby with dissolve
    "She's balancing a tub of popcorn the size of a small child against a cup of black tea she's customized within an inch of its life, and she is not going to admit either is a struggle."

    n "Cutting it close. The previews already started."

    f "Then we shouldn't waste time standing here. Give me the popcorn before you wear it."

    "He takes the tub. Her hands, suddenly free, hover for a second like she's forgotten what they were for."

    scene bg cinema_lobby with dissolve
    show nino casual smug at enter(0.78, 240)
    show futaro casual neutral at enter(0.25, -240)

    n "...Hmph. Decisive. I almost like it."

    show nino casual grin at hop(0.78)
    n "For the record, I picked the movie ironically. It's a dumb romance. Critically dumb. I just want to laugh at it."

    f "Understood. Ironically."

    n "Exactly. Glad we agree."

    # INT. CINEMA - AUDITORIUM - DARK

    scene bg cinema_dark with dissolve
    $ sfx("film_reel")
    show futaro casual neutral at enter(0.25)
    show nino casual grin at enter(0.78)

    "Ten minutes in, the girl who picked it 'ironically' is leaning forward, completely absorbed, mouthing the lines. It's exactly the kind of film she'd fight her sister Itsuki over when Itsuki wanted a documentary instead."

    n "(whispering) Are you even watching?"

    f "(whispering) I'm watching. The plot is structurally predictable."

    n "(whispering) That's the {i}point{/i}, genius. The fun is watching them get there. Now shush."

    "He shushes. He also notices that when the sad part comes — the one she pretended to see coming — her eyes go glassy, and she scrubs at them furiously with the back of her hand, daring the dark to comment."

    # CG: shared popcorn in the dark
    scene cg_movie_share with dissolve
    "Somewhere in the second act, her hand finds the popcorn at the same moment his does. Neither of them moves it away. The screen throws soft, shifting light across both their faces, and for a long stretch he forgets to track the plot at all."

    n "(whispering) ...You're not watching the movie."

    f "(whispering) No. The data set in this seat is more interesting."

    n "(whispering) —! That's — that doesn't even {i}mean{/i} anything, stop {i}saying{/i} things —"

    "She doesn't take her hand back, though. He notes that too."

    # INT. CINEMA - AUDITORIUM - AFTER

    scene bg cinema_dark with dissolve
    $ play_bgm("romance")
    show futaro casual soft at enter(0.25)
    show nino casual soft at enter(0.78)

    "When the credits roll and the lights come up half-dim, the rest of the theater empties out. The two of them stay sitting, the giant popcorn forgotten between them."

    n "...That ending was stupid. They barely even said how they felt out loud. Two hours, and they just — {i}looked{/i} at each other."

    show futaro casual soft
    f "Some people find it difficult to say out loud."

    show nino casual blush at flustered(0.78)
    n "...Yeah. I guess they do."

    "She turns to look at him in the glow of the exit signs. The crowd is gone. It's just the two of them and a hundred empty seats."

    show nino casual blush at lean_in(0.78)
    n "Well — I'm not gonna be one of those people. So pay attention this time, Fuu-kun. I really, really hate repeating myself."

    $ kiss_cg = "cg_kiss_movie"
    $ after_word = "the dark, the empty seats, the credits still glowing"
    jump kiss_scene


# ROUTE 5 — SHRINE FESTIVAL ###################################################

label festival_route:

    # EXT. SHRINE GROUNDS - EVENING

    scene bg shrine_festival with fade
    $ play_bgm("festival")
    $ play_amb("festival")

    f "The shrine festival. She spent an hour describing a new yukata she 'wasn't going to wear for anyone in particular.' It's the festival."

    $ sfx("taiko")
    "By the time he climbs the shrine steps the lanterns are lit, the air sweet with grilled food and the thump of taiko drums. He finds her by the goldfish stall — and stops."

    # CG: the yukata
    scene cg_festival_yukata with dissolve
    "The yukata is deep blue, scattered with butterflies to match the ribbons in her hair. She turns under a string of paper lanterns, catches him staring, and lifts her chin like she'd been waiting all evening for exactly that reaction."

    n "Took you long enough. Well? Don't just stand there gawking."

    f "...You look good."

    "It comes out flat and honest, the way he says everything, and it lands twice as hard for it."

    n "—! W-warn a person before you say stuff like that, geez —"

    scene bg shrine_festival with dissolve
    show nino yukata blush at flustered(0.78)
    show futaro casual neutral at enter(0.25, -240)

    n "...Hmph. You're lucky it's a nice night. Come on. I didn't get dressed up to stand by the goldfish stall all evening."

    # EXT. SHRINE GROUNDS - STALLS - NIGHT

    show nino yukata grin at hop(0.78)
    n "Games first. I'm going to win, and you're going to carry everything."

    "She drags him down the row of stalls. He wins her a goldfish at the scooping booth — barely, paper net dissolving in his fingers at the last second."

    # CG: goldfish scooping
    scene cg_festival_goldfish with dissolve
    $ sfx("goldfish")
    "She crouches over the tank beside him, sleeves pinned back, tongue between her teeth in fierce concentration — and scoops him a markedly worse goldfish, which she presents like a trophy."

    n "There. Mine's superior. Look at him. Yours is already sideways."

    f "Mine has character."

    n "Yours has a {i}concussion{/i}, Fuu-kun."

    "They split a bowl of curry udon — the one food on Earth he gets visibly enthusiastic about — and she makes him try shaved ice in what she firmly insists is 'the correct flavor,' watching his face for a verdict he physically cannot give."

    scene bg shrine_festival with dissolve
    show futaro casual neutral at enter(0.25)
    show nino yukata soft at enter(0.78)

    n "...Anything?"

    f "It's cold. And blue."

    n "{i}Blue isn't a flavor —{/i} ugh, never mind. One day. My restaurant. I'll crack that useless tongue of yours if it kills me."

    f "I'll hold the reservation."

    # EXT. SHRINE - QUIET SLOPE - NIGHT

    scene bg festival_slope_night with dissolve
    $ play_bgm("romance")
    show futaro casual neutral at enter(0.25)
    show nino yukata soft at enter(0.78)

    "When the announcement comes for the fireworks, she pulls him away from the crowd, up a quiet slope behind the shrine where the lanterns thin out and the drums go soft and far."

    n "Better view from up here. Trust me."

    $ sfx("firework_launch")
    $ sfx("firework_burst")
    "The first firework breaks open above them, gold against the dark. Nino isn't watching the sky. She's watching him."

    n "Hey. You forgot where we were meeting today, didn't you. Don't lie — I can always tell."

    f "...I figured it out. That's what matters."

    n "Yeah. You figured out it was me. Out of the whole city, you landed on me."

    show nino yukata soft at lean_in(0.78)
    "Another firework, and another, lighting her face in soft flashes. She steps in close, butterflies on her sleeves, and the noise of the festival falls away entirely."

    $ kiss_cg = "cg_kiss_festival"
    $ after_word = "the far-off festival drums and the smoke of spent fireworks"
    jump kiss_scene


# CONVERGENCE — THE KISS ######################################################

# Each route sets this just before jumping here; it flavors the afterglow line.
default after_word = "the quiet around them"

label kiss_scene:

    # Each route sets kiss_cg to its own illustration before jumping here.
    scene expression kiss_cg with dissolve
    $ stop_amb()
    $ play_bgm("confession")

    "Nino takes a breath, that fearless, headlong spark in her eyes that Futaro has never once managed to argue with."

    n "You remember what I told you once? That there's gotta be at least one person on this whole planet tactless enough to fall for a guy like you."

    f "...I remember."

    n "Lucky for you, Fuu-kun, that's still me. Too bad, huh."

    f "I don't recall considering it bad luck."

    "For a moment her bravado wavers — then she sets her jaw, the same way she does before saying something she's only ever managed to say twice."

    n "For the record — I'm only doing this because you actually showed up. So pay attention. I'm not saying it a third time."

    $ sfx("heartbeat")
    $ sfx("kiss")
    "She closes the last of the distance and kisses him."

    "It is brief, and certain, and — by the broken standards of a boy who can't taste a five-star meal — somehow the one thing in his life he has no trouble appreciating at all. Futaro's carefully ordered mind goes completely, gratefully blank."

    "When she pulls back, her cheeks are flushed and her glare is doing its best to look stern."

    n "Don't read into it."

    f "Wouldn't dream of it."

    n "...Good."

    $ play_bgm("ending")
    "For a moment neither of them moves. The world goes on somewhere past them — [after_word] — but it all feels very far away."

    n "...You know, I had a whole speech ready. For if you didn't show up. About how I was done waiting around for a guy who can't even remember where a date is."

    f "What happened to it?"

    n "You showed up. So you'll never get to hear how completely devastating it was."

    f "Tragic."

    n "Mm. Guess you'll just have to keep showing up. Forever. To be safe."

    "She says it lightly — but she's watching his face the way she watches a pan when she isn't sure the recipe will hold together."

    f "...That's deeply inefficient. An open-ended commitment, no fixed term, no clear deliverable."

    n "Wow. Be still my heart."

    f "I wasn't finished."

    "He looks at her — really looks, the way he usually saves for a problem he's decided to solve and not put down until he has."

    f "I'll keep showing up. I'm good at the things I decide to be good at. Apparently this is one of them now."

    "Nino opens her mouth. Closes it. Goes a shade of pink that has nothing to do with the light."

    n "...I told you to {i}warn{/i} a person before you say stuff like that."

    f "I know. I did it on purpose this time."

    n "—!!"

    "She shoves her face into his shoulder so he can't see it, which is exactly how he knows he's won. Her fingers tighten around his."

    n "(muffled) ...Best call you ever made. Showing up."

    f "I'm aware. I keep a list. It's near the top now."

    "Her laugh comes muffled and warm through his sleeve, and he decides the list can wait."

    # FADE OUT — quiet reflection.

    scene black with Dissolve(1.4)

    "Tomorrow there would be studying again. His sister, the rent, the careful arithmetic of a life with no money to waste on luck or charms."

    "But there would also, apparently, be this. A loud, impossible girl who had decided — for reasons he still couldn't fully derive — that he was worth the trouble. And who had the nerve to be right about it."

    f "...Note to self. The horoscope was correct. 'Trust your instincts.' Revise its reliability rating upward."

    "He'd woken up that morning certain he'd forgotten something important. Some address. Some plan. A variable he couldn't recover."

    "He'd had it backwards. He hadn't forgotten anything that mattered."

    "He'd just been on his way to remember it — her — for good."

    # END CARD

    show expression Text("{size=78}Five Date Memories with Nino{/size}", text_align=0.5, color="#ffffff", outlines=[(absolute(2), "#00000088", 0, 0)]) at truecenter as endcard with Dissolve(1.2)

    $ renpy.pause(2.6, hard=False)

    show expression Text("{size=32}— one memory of five —{/size}", text_align=0.5, color="#ffd9e2") at Transform(yalign=0.66, xalign=0.5) as subcard with Dissolve(0.8)

    $ renpy.pause(2.8, hard=False)

    hide subcard with dissolve
    hide endcard with dissolve

    # Loop back to that same morning, so the player can choose another memory.
    scene bg futaro_room_morning with Dissolve(1.2)
    $ play_bgm("morning_rush")
    $ play_amb("room_morning")
    show futaro morning neutral at enter(0.5)

    "The alarm clock reads 10:42. The phone is buzzing itself off the desk. Somewhere, there's a date he's about to be late for — and a place he still can't quite remember."

    jump date_choices
