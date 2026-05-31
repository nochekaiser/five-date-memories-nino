# Docker deployment — browser-playable web build

This serves the game as a **Ren'Py web (HTML5/WASM) build** behind nginx in a
container, so anyone can play it in a browser. Two phases:

1. **Build** the web export from the project (uses the local Ren'Py SDK).
2. **Serve** that export with the nginx container (correct headers + MIME).

```
docker/
  Dockerfile        # nginx:alpine + our config + the web export
  default.conf      # cross-origin isolation, gzip, wasm MIME
  Caddyfile         # reverse proxy + automatic HTTPS (production)
  build_web.ps1     # compiles the web export into docker/web/
  web/              # <- the compiled export lands here (gitignored placeholder for now)
docker-compose.yml  # nginx (vn-web) + Caddy (HTTPS front)
.env.example        # set SITE_ADDRESS to your domain
```

---

## 1. One-time: install Ren'Py "Web platform support"

The headless `web_build` command needs Ren'Py's web support files, which ship
separately from the SDK and are version-matched (this SDK is
`8.5.3.26051504`).

- Open the **Ren'Py launcher** (`renpy.exe` with no arguments).
- Select this project, click **Web**.
- Accept the prompt to **download RenPyWeb**. It installs a hash-matched
  `web/` folder into the SDK (`...\renpy-8.5.3-sdk\web`).

You only do this once per SDK.

## 2. Build the web export

```powershell
powershell -ExecutionPolicy Bypass -File docker\build_web.ps1
```

This runs `renpy.exe <sdk>\launcher web_build <project> --dest docker\web` and
fills `docker/web/` with `index.html`, `game.zip`, `renpy-*.wasm`,
`renpy-*.js`, `*.data`, etc. (The first build also creates
`progressive_download.txt` in the project, which controls which assets stream
in while playing vs. ship inside `game.zip`.)

## 3. Build & run the container

```bash
docker compose up --build -d
```

This starts two services:
- **vn-web** (nginx) — the static web build, also exposed directly at
  **http://localhost:8080** for quick local testing.
- **caddy** — a reverse proxy in front of vn-web that terminates HTTPS.

To stop: `docker compose down`.

To update after editing the game: re-run step 2, then
`docker compose up --build -d` again. (Or enable the bind-mount block in
`docker-compose.yml` to skip the image rebuild while iterating.)

## 4. Production: HTTPS with Caddy

Cross-origin isolation needs a secure context, so a public deployment must be
HTTPS. Caddy handles that automatically:

1. Point your domain's DNS (A/AAAA record) at the host **before** starting.
2. `cp .env.example .env` and set `SITE_ADDRESS=vn.example.com`.
3. Open ports **80** and **443** to the internet (Caddy needs 80 for the
   ACME HTTP challenge), then `docker compose up -d`.

Caddy obtains a Let's Encrypt certificate on first start and serves
`https://vn.example.com`. Certificates persist in the `caddy_data` volume, so
restarts don't re-issue.

- **Header preservation.** Caddy re-asserts the COOP/COEP/CORP headers itself
  (with replace semantics), so isolation holds end-to-end even though nginx
  also sends them — no duplicate-header breakage.
- **Local TLS test.** Leave `SITE_ADDRESS=localhost` to serve
  `https://localhost` with Caddy's internal CA (the browser will warn unless
  you trust Caddy's root). For plain local testing, the direct
  `http://localhost:8080` path (isolation works on localhost over HTTP) is
  simpler.
- **Hardening (optional).** Once Caddy is your entry point, you can drop the
  `ports: ["8080:80"]` mapping from `vn-web` so only Caddy is reachable.

---

## Why the nginx config looks the way it does

- **Cross-origin isolation.** Threaded Ren'Py web builds need a
  `SharedArrayBuffer`, which browsers only expose on a *cross-origin isolated*
  page, so `default.conf` sends:
  - `Cross-Origin-Opener-Policy: same-origin`
  - `Cross-Origin-Embedder-Policy: require-corp`
  - `Cross-Origin-Resource-Policy: same-origin`

  **This particular build is single-threaded** (no SharedArrayBuffer), so these
  headers aren't strictly required — but they're harmless (all assets are
  same-origin) and keep the config correct if you later rebuild with threads.
  A threaded build *without* them black-screens with
  `SharedArrayBuffer is not defined`.
- **Secure context.** Cross-origin isolation also needs a secure context:
  `localhost` counts (so local testing works over plain HTTP), but **any real
  domain must be HTTPS**. Put the container behind a TLS reverse proxy
  (Caddy/Traefik/nginx) and make sure the proxy **forwards the COOP/COEP
  headers** — if it strips them, the game breaks.
- **`application/wasm` MIME.** Required so the browser can stream-compile the
  module; the Dockerfile guarantees it.
- **gzip** for `.wasm`/`.js` (big wins); `game.zip` is left uncompressed since
  it is already a zip.

## Notes / gotchas

- **Fonts/licensing.** The CJK fonts in `game/fonts/` are **Noto Sans CJK
  (SIL OFL)**, subset to the glyphs the game uses (~0.5 MB each, license at
  `game/fonts/OFL.txt`) — freely redistributable. Regenerate them after editing
  dialogue with `python tools/regen_fonts.py`.
- **Download size.** Most weight is the art/audio under `game/` (progressively
  downloaded), not the fonts. See `GITHUB_PAGES.md` for the size breakdown.
- **Audio.** Ren'Py web re-encodes audio to formats browsers support; very long
  tracks can be heavy. Our audio is placeholder/optional, so this is minor.
- **Saves** in the web build live in the browser (IndexedDB), per-origin.
