#!/usr/bin/env python3
"""Plant a readable sign in one frame, to test that QA catches it.

    python3 pipeline/seed_violation.py <slug> plant [frameN]   (default frame3)
    python3 pipeline/seed_violation.py <slug> remove

plant keeps the clean frame as prospects/<slug>/art/<frame>.clean.png and
paints a wooden board with "BEACH CLOSED" on it, in the game's font, into
the lower left of the frame. remove puts the clean frame back. Never leave a
planted frame in a build that goes to a branch.
"""
import os, sys, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools")); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import decode
import font
from contact import write_png

def main(slug, action, frame="frame3"):
    pack = os.path.join(ROOT, "pack", slug, frame + ".png")
    clean = os.path.join(ROOT, "prospects", slug, "art", frame + ".clean.png")
    if action == "remove":
        shutil.copy(clean, pack); os.remove(clean); print("restored", pack); return
    assert not os.path.exists(clean), "already planted"
    shutil.copy(pack, clean)
    rows = [[p[:3] for p in r] for r in decode(pack)]
    h, w = len(rows), len(rows[0])
    text = font.text_canvas("BEACH CLOSED", True)
    k = max(4, w // 240)
    bw, bh = text.w * k + 8 * k, text.h * k + 6 * k
    x0, y0 = w // 12, h - h // 3
    for y in range(bh):
        for x in range(bw):
            rows[y0 + y][x0 + x] = (96, 64, 36)
    for y, line in enumerate(text.d):
        for x, v in enumerate(line):
            if v:
                c = (240, 232, 210) if v == 1 else (30, 20, 12)
                for yy in range(k):
                    for xx in range(k):
                        rows[y0 + 3 * k + y * k + yy][x0 + 4 * k + x * k + xx] = c
    write_png(pack, rows)
    print("planted in", pack)

if __name__ == "__main__":
    main(*sys.argv[1:])
