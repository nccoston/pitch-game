#!/bin/sh
# Build one prospect's version in its own copy of the game.
#   sh pipeline/build_prospect.sh <slug>
# Copies the game into prospects/<slug>/build/src, adds the voices (the
# approved base lines in voices/base and this version's three in
# prospects/<slug>/audio), builds the pack, and makes the browser edition in
# prospects/<slug>/build/web. The repo itself is not changed.
set -e
cd "$(dirname "$0")/.."
SLUG=$1
[ -n "$SLUG" ] && [ -f "pack/$SLUG/manifest.json" ] || { echo "usage: sh pipeline/build_prospect.sh <slug> (pack/<slug>/manifest.json must exist)"; exit 1; }
REPO=$PWD
OUT=$REPO/prospects/$SLUG/build
SRC=$OUT/src
rm -rf "$SRC" "$OUT/web"
mkdir -p "$SRC"
rsync -a --exclude web --exclude .git --exclude prospects --exclude audio/takes --exclude 'preview_*.png' ./ "$SRC/"
cd "$SRC"
# approved room-line changes for this version, if any (WAS/NOW list)
[ -f "$REPO/prospects/$SLUG/room_lines.txt" ] && python3 tools/script.py apply "$REPO/prospects/$SLUG/room_lines.txt"
# voices: mp3 -> 8-bit 22 kHz VOC
mkdir -p voices
python3 -I - "$SRC" "$REPO/voices/base" "$REPO/prospects/$SLUG/audio" <<'PY'
import os, sys, glob
src, base, own = sys.argv[1:4]
sys.path.insert(0, os.path.join(src, "tools"))
import audio
n = 0
for folder in (base, own):
    for mp3 in sorted(glob.glob(os.path.join(folder, "*.mp3"))):
        name = os.path.splitext(os.path.basename(mp3))[0]
        a = audio.trim(audio.decode(mp3), 300)
        a = audio.fades(a, 10, 60)
        audio.write_voc(os.path.join(src, "voices", name + ".voc"), audio.to_u8(a, 0.95))
        n += 1
print("voices converted: %d" % n)
PY
python3 tools/pitch.py "$SLUG"
python3 "$REPO/pipeline/voice_build.py" "$SRC"
rm -f *.roobj
make tentacle
ENGINE=${ENGINE:-$HOME/scumm/brij/web} sh tools/web.sh "$SLUG"
mv web "$OUT/web"
# the public folder name: state.json's "web" (random), else the slug
WEBNAME=$(python3 -c "import json,sys; print(json.load(open(sys.argv[1])).get('web') or sys.argv[2])" "$REPO/prospects/$SLUG/state.json" "$SLUG" 2>/dev/null || echo "$SLUG")
mkdir -p "$REPO/prospects/_serve/pitch"
ln -sfn "$OUT/web" "$REPO/prospects/_serve/pitch/$WEBNAME"
grep -q 'name="robots" content="noindex' "$OUT/web/index.html" && echo "noindex: yes" || { echo "noindex: MISSING"; exit 1; }
echo "built: $OUT/web  (local: http://localhost:8780/pitch/$WEBNAME/)"
