# Hosting the web build with Docker

The Ren'Py web export is just static files, but it **requires two HTTP headers**
(`Cross-Origin-Opener-Policy: same-origin` + `Cross-Origin-Embedder-Policy:
require-corp`) because it uses `SharedArrayBuffer`. It also needs a **secure
context**: `http://localhost` is fine, but anything public must be **HTTPS**.
The setups here handle both.

## 0. Build the web export first

In the Ren'Py Launcher: select the project → **Build Distributions** → tick
**Web** → build (accept the one-time "web platform support" download). Then copy
the **contents** of the output folder (it has `index.html`, `game.zip`,
`*.wasm`, `*.js`) into `deploy/web/`:

```
deploy/web/index.html
deploy/web/game.zip
deploy/web/*.wasm
...
```

(`deploy/web/` is just a drop folder you repopulate from the latest build — its
contents aren't source and can be deleted/regenerated anytime.)

## 1. Local & LAN (plain HTTP)

```bash
cd deploy
docker compose up -d --build
```
Open <http://localhost:8000>. Other devices on your network: `http://<pc-ip>:8000`
(run `ipconfig` for the IPv4; allow the port through Windows Firewall).
Plain HTTP is OK here because `localhost` is a secure context and LAN testing
is forgiving — but real public access needs one of the options below.

## 2. Public — Cloudflare Tunnel (recommended for home hosting)

No router/port-forwarding, no exposed home IP, free HTTPS. Keep the container
from step 1 running, then:

**Quick throwaway URL (great for sharing a demo):**
```bash
# install cloudflared, then:
cloudflared tunnel --url http://localhost:8000
```
It prints a random `https://<something>.trycloudflare.com` URL that proxies to
your container, TLS included.

**Stable URL on your own domain (named tunnel):** create a tunnel in the
Cloudflare Zero Trust dashboard, map a hostname (e.g. `vn.yourdomain.com`) to
`http://localhost:8000`, and run `cloudflared` with the tunnel token (or add it
as a second service in compose). Cloudflare terminates HTTPS and forwards the
COOP/COEP headers from nginx unchanged. (If the page misbehaves, disable
Cloudflare "Rocket Loader"/auto-minify for that hostname.)

## 3. Public — VPS + your domain (automatic HTTPS via Caddy)

On a cloud server (DigitalOcean, Hetzner, Fly.io, etc.) with ports 80/443 open
and a domain whose DNS points at the server:

```bash
# edit Caddyfile -> your real domain, put the build in ./web
docker compose -f docker-compose.caddy.yml up -d
```
Caddy auto-obtains a Let's Encrypt cert and serves the game at
`https://your-domain` with the required headers. This replaces the nginx
container (Caddy does both static serving and TLS).

## 4. Public — self-hosted with port forwarding (advanced)

Forward router ports 443→your machine, use a dynamic-DNS hostname, and run the
Caddy compose (step 3) with that hostname in the Caddyfile. Exposes your home IP
and needs the firewall/router configured; Cloudflare Tunnel (step 2) avoids all
of that.

---

### Which should I pick?

| Goal | Use |
|------|-----|
| Test on my PC | Step 1 (localhost) |
| Let a friend play right now | Step 2 quick tunnel |
| Permanent site, hosting at home | Step 2 named tunnel |
| Permanent site, own a domain + server | Step 3 (Caddy/VPS) |

### Recap of why HTTPS is mandatory in public
`SharedArrayBuffer` is only exposed when the page is *cross-origin isolated*,
which requires the COOP/COEP headers **and** a secure context. `localhost` is
treated as secure; a bare public IP/`http://` is not. No HTTPS → black screen.
