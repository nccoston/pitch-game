#!/usr/bin/env python3
"""Convert the music and room sound in audio/ into the VOC files SCUMM v6 plays.

    python3 tools/audio.py

The same steps as Brij's tools/audio.py: each source is decoded with macOS
`afconvert`, cut to the part the game uses, given short fades so a loop has no
click at the seam, normalised, scaled by its mix level, dithered down to
8-bit unsigned mono at 22 kHz and written as a one-block Creative Voice file
in sounds/. The Makefile then turns each VOC into a SCUMM sound resource.

door.voc, pickup.voc and click.voc came from Brij and are left as they are.
The takes these were picked from are in audio/takes/ (see BUILD_LOG.md).
"""
import os, sys, struct, array, random, subprocess, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "audio")
OUT = os.path.join(ROOT, "sounds")
RATE = 22050

# name: (mix level, start s, end s or None, fade in ms, fade out ms, trim silence)
MIX = {
    # music
    "lot_night":  (0.55, 0.45, 73.6, 40, 400, False),   # wardrobe and story department, loops
    "film_score": (0.75, 5.0, None, 300, 200, False),   # the show, plays once
    "end_theme":  (0.70, 0.0, 29.0, 20, 300, False),    # the end card, loops
    # looping room sound
    "rain":       (0.30, 0.0, None, 15, 15, False),
    "projector":  (0.40, 0.0, None, 15, 15, False),
    # effects
    "cat":        (0.80, 0.0, None, 0, 30, True),
}

def decode(path):
    """Return mono 16-bit samples at RATE as an array('h')."""
    fd, tmp = tempfile.mkstemp(suffix=".wav")
    os.close(fd)
    subprocess.run(["afconvert", "-f", "WAVE", "-d", "LEI16@%d" % RATE, "-c", "1", path, tmp],
                   check=True, capture_output=True)
    d = open(tmp, "rb").read()
    os.unlink(tmp)
    pos = 12
    while pos < len(d):
        tag, size = d[pos:pos + 4], struct.unpack("<I", d[pos + 4:pos + 8])[0]
        if tag == b"data":
            a = array.array("h")
            a.frombytes(d[pos + 8:pos + 8 + (size & ~1)])
            if sys.byteorder == "big":
                a.byteswap()
            return a
        pos += 8 + size + (size & 1)
    raise SystemExit("no data chunk in " + path)

def trim(a, threshold=400):
    start, end = 0, len(a)
    while start < end and abs(a[start]) < threshold:
        start += 1
    while end > start and abs(a[end - 1]) < threshold:
        end -= 1
    return a[max(0, start - 100):min(len(a), end + 600)]

def fades(a, fin_ms, fout_ms):
    n = len(a)
    fi, fo = int(RATE * fin_ms / 1000), int(RATE * fout_ms / 1000)
    for i in range(min(fi, n)):
        a[i] = a[i] * i // fi
    for i in range(min(fo, n)):
        a[n - 1 - i] = a[n - 1 - i] * i // fo
    return a

def to_u8(a, level):
    peak = max(1, max(abs(min(a)), max(a)))
    k = level * 127.0 / peak
    rnd = random.Random(1936)
    out = bytearray(len(a))
    for i, s in enumerate(a):
        v = int(round(s * k + rnd.random() - rnd.random())) + 128      # triangular dither
        out[i] = 0 if v < 0 else 255 if v > 255 else v
    return bytes(out)

def write_voc(path, pcm):
    assert len(pcm) + 2 < 1 << 24, "sound too long for one VOC block"
    hdr = b"Creative Voice File\x1a" + struct.pack("<HHH", 26, 0x010A, 0x1129)
    size = len(pcm) + 2
    block = bytes([1, size & 255, (size >> 8) & 255, (size >> 16) & 255,
                   256 - 1000000 // RATE, 0])
    with open(path, "wb") as f:
        f.write(hdr + block + pcm + b"\0")

def main():
    os.makedirs(OUT, exist_ok=True)
    for name, (level, start, end, fin, fout, do_trim) in MIX.items():
        a = decode(os.path.join(SRC, name + ".mp3"))
        a = a[int(RATE * start):int(RATE * end) if end else len(a)]
        if do_trim:
            a = trim(a)
        a = fades(a, fin, fout)
        write_voc(os.path.join(OUT, name + ".voc"), to_u8(a, level))
        print("%-12s %6.1fs" % (name, len(a) / RATE))

if __name__ == "__main__":
    main()
