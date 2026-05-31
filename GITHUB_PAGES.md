# Hosting the web build on GitHub Pages

Good news: **this build works on GitHub Pages with no workaround.**

## Why (the SharedArrayBuffer question)

Ren'Py web builds *can* require cross-origin isolation (the COOP/COEP headers,
which static hosts like Pages can't set) — but only when compiled with threads
(SharedArrayBuffer). This project's export was checked and contains **zero
SharedArrayBuffer / threading usage**, i.e. it's single-threaded. So it runs on
a plain static host with no isolation, no headers, and no service-worker shim.

> If you ever rebuild with a threaded Ren'Py that needs SharedArrayBuffer, the
> page will black-screen on Pages. The fix is the `coi-serviceworker` shim
> (kept at `tools/coi-serviceworker.js`): run
> `tools\prepare_pages.ps1 -Isolate`, which injects it. Not needed today.

## What's already staged

`docs/` holds the publish-ready site (the web export minus debug symbols, plus
an empty `.nojekyll`). To regenerate it after a future rebuild:

```powershell
powershell -ExecutionPolicy Bypass -File tools\prepare_pages.ps1
```

## Publish — Option A: `/docs` folder (simplest)

1. Commit and push `docs/`.
2. Repo **Settings → Pages → Source: Deploy from a branch**, branch `main`,
   folder `/docs`. Save.
3. Open `https://<user>.github.io/<repo>/`.

## Publish — Option B: GitHub Actions

`.github/workflows/pages.yml` deploys the committed `docker/web/` on every push
that touches it.

1. Commit `docker/web/`.
2. Repo **Settings → Pages → Source: GitHub Actions**.
3. Push to `main` (or run the workflow manually).

## Size & performance (this build)

- **~198 MB total**, but loading is progressive: the browser pulls
  `game.zip` + `renpy.wasm` + `renpy.data` (~84 MB) up front, then streams
  backgrounds / CGs / music from `game/` per scene.
- **Largest single file is `game.zip` at ~49 MB** — well under GitHub's 100 MB
  per-file hard limit. The repo (~200 MB) is under the ~1 GB guidance.
- Pages has a soft ~100 GB/month bandwidth limit — fine for a hobby VN.
- To shrink: re-compress the background PNGs (they're ~2–3 MB each) and/or
  lower audio bitrate before building.

## Caveats

- **Fonts/licensing:** the CJK fonts are **Noto Sans CJK (SIL OFL)** — freely
  redistributable, so a public repo is fine. The license ships at
  `game/fonts/OFL.txt`.
- **Project subpath:** the game lives at `/<repo>/`; Ren'Py uses relative URLs,
  so this works as-is. Use a `<user>.github.io` repo or a custom domain for the
  root.
- **HTTPS** is automatic on Pages.

## When to prefer Docker + Caddy instead

If you later need threads (isolation headers), expect heavy traffic, or want a
custom domain with full control, use the `DOCKER.md` deployment (real headers,
no per-file size limit).
