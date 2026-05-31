#!/usr/bin/env python3
"""Local web server for a Ren'Py web build.

Serves static files with the COOP/COEP headers that Ren'Py's web export needs
(it relies on SharedArrayBuffer). Opening index.html via file:// will NOT work,
and a plain `python -m http.server` will fail to load the game because it omits
these headers.

Usage:
    python serve_web.py [directory] [port]

Defaults: directory = current folder, port = 8000

Point [directory] at the built web folder, e.g.:
    python serve_web.py "E:\\visual novel\\5 Dates with Nino Nakano-dists\\DatewithNinoNakano-1.0-web" 8000

Then open http://localhost:8000  (Ctrl+C to stop).
Other devices on your LAN can reach it at http://<this-pc-ip>:8000
"""
import sys
from functools import partial
from http.server import HTTPServer, SimpleHTTPRequestHandler


class Handler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cross-Origin-Opener-Policy", "same-origin")
        self.send_header("Cross-Origin-Embedder-Policy", "require-corp")
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


directory = sys.argv[1] if len(sys.argv) > 1 else "."
port = int(sys.argv[2]) if len(sys.argv) > 2 else 8000
handler = partial(Handler, directory=directory)
print("Serving %s at http://localhost:%d  (Ctrl+C to stop)" % (directory, port))
HTTPServer(("0.0.0.0", port), handler).serve_forever()
