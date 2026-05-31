# Serves the Ren'Py web build as static files with the COOP/COEP headers
# that SharedArrayBuffer (and therefore Ren'Py-web) requires.
#
# Build context is this deploy/ folder. Before building, copy your built web
# export into deploy/web/ so it contains index.html, game.zip, *.wasm, *.js:
#
#   (from the launcher's web build output, e.g.
#    "5 Dates with Nino Nakano-dists/DatewithNinoNakano-1.0-web/")
#   copy its CONTENTS into deploy/web/

FROM nginx:1.27-alpine

# Replace the default site with ours (adds COOP/COEP + SPA-ish fallthrough).
RUN rm /etc/nginx/conf.d/default.conf
COPY nginx.conf /etc/nginx/conf.d/app.conf

# The game itself.
COPY web/ /usr/share/nginx/html/

EXPOSE 80
