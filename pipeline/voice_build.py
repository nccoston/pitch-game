#!/usr/bin/env python3
"""Give every voiced line its voice, in a build copy of the game only.

    python3 pipeline/voice_build.py <build dir>

For each spoken line in script.txt order whose voice exists as
<build>/voices/<ID>.voc, the line's string becomes "%V{v_ID}text" and the
room that holds it declares `voice v_ID = { "voices/<ID>.voc" };`. The three
lines from the pack (pack.sch) get voices/look_sheet.voc etc. the same way.
ScummC writes all voices into tentacle.sou; ScummVM plays each as the line
is shown, the way the CD talkies did. Never run this on the repo itself.
"""
import os, re, sys

B = os.path.abspath(sys.argv[1])
assert "/prospects/" in B or "scratchpad" in B, "voice_build.py only runs on a build copy"
sys.path.insert(0, os.path.join(B, "tools"))
import script

HEADER = re.compile(r"^room (\w+) \{\s*$", re.M)

DECL = re.compile(r"\s*(\w+\s*=.*|//.*|)$")

def body_start(src, header_end):
    """Offset where a room's body starts: after its picture settings
    (image = ..., zplane = ..., boxd = ..., trans = ...), where resource
    declarations such as voices are allowed."""
    pos = header_end
    while True:
        nl = src.find("\n", pos + 1)
        line = src[pos + 1:nl]
        if not DECL.match(line):
            return pos
        pos = nl

def room_at(src, pos):
    last = None
    for m in HEADER.finditer(src):
        if m.start() < pos:
            last = m
    return last

def main():
    decls = {}          # file -> {header end offset: [declarations]}
    texts = {}
    for fname, _, _ in script.FILES:
        texts[fname] = open(os.path.join(B, fname)).read()
    cursor = {f: 0 for f in texts}
    done = 0
    for it in script.collect():
        if it["speaker"] in ("THING", "CAT", "NARRATOR"):
            continue
        voc = os.path.join(B, "voices", it["id"] + ".voc")
        if not os.path.isfile(voc):
            continue
        f, src = it["file"], texts[it["file"]]
        lit = '"' + it["text"] + '"'
        pos = src.find(lit, cursor[f])
        assert pos >= 0, "%s: line not found after offset %d: %s" % (it["id"], cursor[f], it["text"])
        sym = "v_" + it["id"].replace("-", "_")
        src = src[:pos] + '"%V{' + sym + '}' + src[pos + 1:]
        cursor[f] = pos + len(lit) + len(sym) + 4
        texts[f] = src
        decls.setdefault(f, []).append((pos, sym, "voices/%s.voc" % it["id"]))
        done += 1
    # the pack's three lines
    pack = open(os.path.join(B, "pack.sch")).read()
    for key in ("look_sheet", "look_frames", "look_screen"):
        if not os.path.isfile(os.path.join(B, "voices", key + ".voc")):
            continue
        macro = "PACK_" + key.upper()
        pack = re.sub(r'(#define %s ")' % macro, r'\1%%V{v_%s}' % key, pack)
        for f, src in texts.items():
            for m in re.finditer(r"\b%s\b" % macro, src):
                decls.setdefault(f, []).append((m.start(), "v_" + key, "voices/%s.voc" % key))
        done += 1
    open(os.path.join(B, "pack.sch"), "w").write(pack)
    # declarations go right after the header of the room that uses them
    for f, items in decls.items():
        src = texts[f]
        by_room = {}
        for pos, sym, path in items:
            m = room_at(src, pos)
            by_room.setdefault(body_start(src, m.end()), set()).add((sym, path))
        for end in sorted(by_room, reverse=True):
            block = "".join('\n    voice %s = { "%s" };' % d for d in sorted(by_room[end]))
            src = src[:end] + block + src[end:]
        open(os.path.join(B, f), "w").write(src)
    print("voiced lines: %d" % done)

if __name__ == "__main__":
    main()
