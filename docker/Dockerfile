# Serves the Ren'Py web export (produced by build_web.ps1) as a static site.
#
# Build context is this ./docker directory. Before building the image, populate
# ./docker/web with the web export (see DOCKER.md / build_web.ps1).
FROM nginx:1.27-alpine

# Safety net: ensure the .wasm MIME type exists (present since nginx 1.21, but
# harmless to guarantee). Without application/wasm the browser refuses to
# stream-compile the module.
RUN grep -q "application/wasm" /etc/nginx/mime.types \
    || (awk '/^}/{print "    application/wasm  wasm;"}1' /etc/nginx/mime.types > /tmp/m \
        && mv /tmp/m /etc/nginx/mime.types)

# Our server config (cross-origin isolation + gzip) replaces the default site.
COPY default.conf /etc/nginx/conf.d/default.conf

# The compiled web build. (A placeholder keeps this COPY valid before the first
# real build; once built, index.html / game.zip / *.wasm / *.js land here.)
COPY web/ /usr/share/nginx/html/

EXPOSE 80
