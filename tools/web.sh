#!/bin/sh
# Pack the browser edition into web/: ScummVM compiled to WebAssembly, the game
# data, and the start page. Run it after `make tentacle`:
#
#     sh tools/web.sh [pack]          pack is a folder under pack/ (default: sample)
#
# This is Brij and the Long Wave's tools/web.sh. The one difference is where
# the compiled engine comes from: a folder that already holds a packed copy
# (ENGINE, by default the web/ folder of the Brij repo next to this one), so
# ScummVM does not have to be compiled again. It is the same unmodified
# ScummVM v2026.3.0 build either way.
#
# On Linux, put tools/linux first on PATH for a stand-in for macOS `sips`.
set -e

ROOT=$(cd "$(dirname "$0")/.." && pwd)
PACK=${1:-sample}
ENGINE=${ENGINE:-$ROOT/../brij/web}
WEB=$ROOT/web
TAG=${SCUMMVM_TAG:-v2026.3.0}

[ -f "$ENGINE/scummvm.wasm" ] || { echo "No packed ScummVM in $ENGINE (set ENGINE=/path/to/brij/web)"; exit 1; }
[ -f "$ROOT/tentacle.001" ] || { echo "Build the game first: make tentacle"; exit 1; }
[ -f "$ROOT/pack/$PACK/manifest.json" ] || { echo "No pack/$PACK/manifest.json"; exit 1; }
# Nothing is packed if the build has something in it that stops ScummVM dead.
python3 "$ROOT/tools/checkbuild.py" "$ROOT/tentacle.001"

rm -rf "$WEB"
mkdir -p "$WEB/data/games/pitch" "$WEB/doc"

# The engine, its interface themes, and its licence.
cp "$ENGINE/scummvm.js" "$ENGINE/scummvm.wasm" "$WEB/"
for f in encoding.dat helpdialog.zip shaders.dat residualvm.zip scummclassic.zip scummmodern.zip scummremastered.zip; do
    cp "$ENGINE/data/$f" "$WEB/data/"
done
cp "$ENGINE/doc/COPYING" "$ENGINE/doc/COPYRIGHT" "$ENGINE/doc/AUTHORS" "$WEB/doc/" 2>/dev/null || true

# The game.
cp "$ROOT/tentacle.000" "$ROOT/tentacle.001" "$WEB/data/games/pitch/"
# The voices, if this version has any (prospect builds; see pipeline/).
if [ -f "$ROOT/tentacle.sou" ]; then cp "$ROOT/tentacle.sou" "$WEB/data/games/pitch/"; fi

# ScummVM's settings for a first-time visitor.
cat > "$WEB/scummvm.ini" <<'INI'
[scummvm]
aspect_ratio=true
filtering=false
fullscreen=false
confirm_exit=false
gui_browser_show_hidden=false
music_volume=192
sfx_volume=192
speech_volume=192

[pitch]
description=__PAGE_TITLE__
gameid=tentacle
engineid=scumm
path=/data/games/pitch
talkspeed=170
subtitles=true
INI

# Our page: poster, icon, the clip if this version has one, and index.html
# with the file sizes and this version's title filled in. ScummVM reads
# folders over HTTP through index.json listings, written here too.
sips -s format png -c 120 320 --cropOffset 0 0 "$ROOT/graphics/rooms/title.bmp" --out "$WEB/title.png" >/dev/null
sips -s format png -c 144 144 --cropOffset 0 88 "$ROOT/graphics/rooms/title.bmp" --out "$WEB/icon.png" >/dev/null
sips -s format ico -z 32 32 "$WEB/icon.png" --out "$WEB/favicon.ico" >/dev/null
python3 - "$ROOT" "$PACK" "$TAG" <<'PY'
import json, os, shutil, sys
root, pack, tag = sys.argv[1:4]
web = os.path.join(root, "web")
m = json.load(open(os.path.join(root, "pack", pack, "manifest.json")))

def listing(folder):
    out = {}
    for name in sorted(os.listdir(folder)):
        path = os.path.join(folder, name)
        if name == "index.json":
            continue
        if os.path.isdir(path):
            out[name] = {}
            listing(path)
        else:
            out[name] = os.path.getsize(path)
    json.dump(out, open(os.path.join(folder, "index.json"), "w"))
listing(os.path.join(web, "data"))

clip = os.path.join(root, "pack", pack, m.get("clip") or "")
# The page plays the clip for reveal two (web-src/film.js). A version without
# one falls back to the stills. The file keeps the maker's content credentials.
if os.path.isfile(clip):
    shutil.copy(clip, os.path.join(web, "clip.mp4"))

big = '[{url:"scummvm.wasm",size:%d},{url:"data/games/pitch/tentacle.001",size:%d}]' % (
    os.path.getsize(os.path.join(web, "scummvm.wasm")),
    os.path.getsize(os.path.join(web, "data/games/pitch/tentacle.001")))
esc = lambda s: s.replace("[PLACEHOLDER]", "").strip().replace("&", "&amp;").replace("<", "&lt;").replace('"', "&quot;")
shutil.copy(os.path.join(root, "web-src", "film.js"), web)
page = open(os.path.join(root, "web-src", "index.html")).read()
page = (page.replace("__BIG_FILES__", big).replace("__SCUMMVM_TAG__", tag)
            .replace("__PAGE_TITLE__", esc(m["page_title"]))
            .replace("__PAGE_DESCRIPTION__", esc(m["page_description"])))
open(os.path.join(web, "index.html"), "w").write(page)
# the browser tab shows ScummVM's name for the game while it runs
ini = os.path.join(web, "scummvm.ini")
text = open(ini).read().replace("__PAGE_TITLE__", m["page_title"].replace("[PLACEHOLDER]", "").strip())
open(ini, "w").write(text)
PY

du -sh "$WEB" | sed 's/^/packed: /'
