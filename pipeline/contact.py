#!/usr/bin/env python3
"""Gate 3: one picture with everything made for a version.

    python3 pipeline/contact.py <slug>

Row 1: the lead photo, the character sheet, the sketch and photo props.
Row 2: the four frames. Row 3: the eight stills from the clip, in order.
Writes prospects/<slug>/art/contact.png. Pure Python (sips decodes).
"""
import os, sys, zlib, struct
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from art import decode, resample

W, GAP, BG = 1920, 16, (24, 24, 24)

def fit(path, w, h):
    """Whole picture scaled to fit w x h, centred on the background."""
    rows = [[p[:3] for p in r] for r in decode(path)]
    ih, iw = len(rows), len(rows[0])
    k = min(w / iw, h / ih)
    nw, nh = max(1, int(iw * k)), max(1, int(ih * k))
    small = resample(rows, nw, nh)
    out = [[BG] * w for _ in range(h)]
    x0, y0 = (w - nw) // 2, (h - nh) // 2
    for y in range(nh):
        out[y0 + y][x0:x0 + nw] = small[y]
    return out

def row(paths, h):
    n = len(paths)
    cw = (W - GAP * (n + 1)) // n
    cells = [fit(p, cw, h) if p and os.path.isfile(p) else [[BG] * cw for _ in range(h)] for p in paths]
    out = []
    for y in range(h):
        line = [BG] * GAP
        for c in cells:
            line += c[y] + [BG] * GAP
        out.append(line + [BG] * (W - len(line)))
    return out

def write_png(path, rows):
    h, w = len(rows), len(rows[0])
    raw = b"".join(b"\0" + bytes(v for p in r for v in p) for r in rows)
    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    open(path, "wb").write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
                          + chunk(b"IDAT", zlib.compress(raw, 6)) + chunk(b"IEND", b""))

def main(slug):
    pack = os.path.join(ROOT, "pack", slug)
    art = os.path.join(ROOT, "prospects", slug, "art")
    gap = [[BG] * W for _ in range(GAP)]
    rows = gap + row([os.path.join(art, "lead.png"), os.path.join(pack, "sheet.png"),
                      os.path.join(pack, "props.png")], 360)
    rows += gap + row([os.path.join(pack, "frame%d.png" % i) for i in (1, 2, 3, 4)], 260)
    rows += gap + row([os.path.join(pack, "still%d.png" % i) for i in range(1, 9)], 120) + gap
    out = os.path.join(art, "contact.png")
    write_png(out, rows)
    print(out)

if __name__ == "__main__":
    main(sys.argv[1])
