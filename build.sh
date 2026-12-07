#!/bin/sh
# Art, game and browser edition in one go:   sh build.sh [pack]
# Set SCUMMC (the ScummC source folder), BIN (its built tools) and ENGINE (a
# packed ScummVM, see tools/web.sh) if they are not where the Makefile expects.
set -e
cd "$(dirname "$0")"
PACK=${1:-sample}
[ "$(uname)" = "Darwin" ] || PATH="$PWD/tools/linux:$PATH"
python3 tools/pitch.py "$PACK"
rm -f *.roobj
make ${SCUMMC:+SCUMMC=$SCUMMC} ${BIN:+BIN=$BIN} tentacle
sh tools/web.sh "$PACK"
