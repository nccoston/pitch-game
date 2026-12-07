#!/usr/bin/env python3
"""Flat placeholder art for the grey-box build.

    python3 tools/greybox.py

Writes stand-ins for every picture the game needs, in the same places and
shapes the real art will have:

    paintings/wardrobe.png        the room with its three things in it
    paintings/wardrobe_empty.png  the same room with them gone
    paintings/story.png, screening.png, endcard.png, title.png
    paintings/cat_sheet.png       six cats on green: asleep, sitting, four walking
    paintings/icons_sheet.png     three things on green: sketch, photo, wool
    pack/sample/                  character sheet, four frames, eight stills

Each is replaced by real art later, one file at a time; tools/pitch.py does
not know the difference. The words on these pictures are labels for the
grey-box only. The real pictures have no words in them.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gfx import ROOT, Canvas, write_png
import layout as L

P = os.path.join(ROOT, "paintings")
PACK = os.path.join(ROOT, "pack", "sample")

PAL = [(0, 0, 0)] * 64
def col(i, rgb):
    PAL[i] = rgb
    return i
WALL = col(1, (92, 84, 110)); WALL2 = col(2, (70, 64, 88)); FLOOR = col(3, (120, 96, 70))
FLOOR2 = col(4, (100, 80, 58)); BOX = col(5, (150, 140, 150)); INK = col(6, (30, 26, 34))
DOOR = col(7, (120, 70, 50)); PAPER = col(8, (232, 224, 200)); RED = col(9, (190, 50, 50))
CORK = col(10, (160, 120, 80)); TABLE = col(11, (96, 66, 44)); SCREEN = col(12, (214, 214, 206))
DARK = col(13, (40, 38, 52)); GREEN = col(14, (0, 255, 0)); CAT = col(15, (150, 150, 158))
CAT2 = col(16, (100, 100, 110)); WHITE = col(17, (245, 245, 240)); SKIN = col(18, (200, 160, 130))
STEEL = col(19, (110, 120, 130))
GREYS = [col(32 + i, (i * 255 // 15,) * 3) for i in range(16)]

def room(wall=WALL, wall2=WALL2):
    c = Canvas(320, 144, wall)
    c.fill(0, 0, 320, 8, wall2)
    c.fill(0, 104, 320, 40, FLOOR)
    for x in range(0, 320, 32):
        c.vline(x, 104, 40, FLOOR2)
    c.hline(0, 104, 320, INK)
    return c

def thing(c, x, y, w, h, fill, name=None, text=INK):
    c.fill(x, y, w, h, fill)
    c.rect(x, y, w, h, INK)
    if name:
        lines = name.split("\n")
        for i, line in enumerate(lines):
            c.text(x + max(1, (w - c.text_width(line)) // 2), y + max(1, (h - 6 * len(lines)) // 2) + 6 * i, line, text)

def door(c, x, name):
    thing(c, x, 32, 40, 80, DOOR, name, WHITE)
    c.disc(x + 32, 76, 1, PAPER)

def save(name, c, scale=5, folder=P):
    os.makedirs(folder, exist_ok=True)
    write_png(os.path.join(folder, name), c, PAL, scale=scale)

def wardrobe(items):
    c = room()
    thing(c, 48, 32, 32, 80, BOX, None)                # mannequin
    c.text(50, 100, "MANNEQN", INK)
    thing(c, 88, 40, 40, 72, WALL2, "COSTUME\nRACK", WHITE)
    thing(c, 144, 24, 32, 80, STEEL, "MIRROR", WHITE)
    thing(c, 216, 96, 32, 16, TABLE, "BASKET", WHITE)
    door(c, 272, "STORY\nDEPT")
    if items:
        x, y, w, h = L.WARDROBE_ITEMS["sketch"]
        thing(c, x + 1, y + 2, w - 2, h - 4, PAPER, None)
        c.line(x + 5, y + 6, x + 10, y + 16, INK); c.line(x + 10, y + 6, x + 5, y + 16, INK)
        x, y, w, h = L.WARDROBE_ITEMS["photo"]
        thing(c, x + 1, y + 2, w - 3, h - 4, WHITE, None)
        c.disc(x + 7, y + 7, 3, SKIN)
        x, y, w, h = L.WARDROBE_ITEMS["wool"]
        c.disc(x + 8, y + 9, 6, RED)
        c.line(x + 4, y + 7, x + 12, y + 11, INK)
    return c

def story():
    c = room(col(20, (84, 96, 100)), col(21, (62, 72, 78)))
    door(c, 8, "WARD-\nROBE")
    x, y, w, h = L.WALL
    thing(c, x, y, w, h, CORK, None)
    c.text(x + 30, y + 40, "STORYBOARD WALL", INK)
    thing(c, 96, 80, 128, 8, TABLE, None)
    c.fill(104, 88, 6, 24, TABLE); c.fill(210, 88, 6, 24, TABLE)
    c.text(140, 96, "TABLE", INK)
    door(c, 272, "SCREEN\nROOM")
    return c

def screening():
    c = room(col(22, (60, 44, 48)), col(23, (44, 30, 34)))
    door(c, 8, "STORY\nDEPT")
    x, y, w, h = L.SCREEN
    thing(c, x, y, w, h, SCREEN, "SCREEN")
    thing(c, 72, 96, 112, 16, DARK, "SEATS", WHITE)
    thing(c, 232, 56, 40, 32, STEEL, "PROJ-\nECTOR", WHITE)
    c.fill(248, 88, 8, 24, INK)
    return c

def endcard():
    c = Canvas(320, 144, DARK)
    c.rect(8, 8, 304, 128, WALL)
    return c

def title():
    c = Canvas(320, 200, DARK)
    c.text(58, 40, "THREE-ROOM PITCH GAME", PAPER, 2)
    c.text(118, 70, "GREY-BOX BUILD", WALL, 1)
    c.fill(16, 176, 144, 24, DARK)
    return c

def cat_sheet():
    """Six cats in a row on green, drawn large: asleep, sitting, four walking."""
    c = Canvas(840, 256, GREEN)
    def body(x, y, w, h):
        for yy in range(-h, h + 1):
            for xx in range(-w, w + 1):
                if xx * xx * h * h + yy * yy * w * w <= w * w * h * h:
                    c.px(x + xx, y + yy, CAT)
    base = 200
    # asleep: a curled loaf
    body(64, base - 22, 50, 22); c.disc(26, base - 26, 16, CAT2)
    c.line(96, base - 6, 112, base - 2, CAT2)
    # sitting up
    body(192, base - 40, 26, 40); c.disc(192, base - 88, 20, CAT)
    c.fill(176, base - 116, 8, 14, CAT2); c.fill(200, base - 116, 8, 14, CAT2)
    c.fill(212, base - 10, 30, 8, CAT2)
    # walking, four steps
    for i in range(4):
        x = 320 + i * 140
        body(x, base - 46, 44, 18)
        c.disc(x + 48, base - 60, 16, CAT)
        c.fill(x + 40, base - 82, 6, 12, CAT2); c.fill(x + 52, base - 82, 6, 12, CAT2)
        c.fill(x - 52, base - 70, 8, 30, CAT2)
        a = (-10, 0, 10, 0)[i]
        for lx, s in ((-30, 1), (-18, -1), (20, -1), (32, 1)):
            c.fill(x + lx + a * s, base - 30, 8, 30, CAT2)
    return c

def icons_sheet():
    c = Canvas(480, 160, GREEN)
    thing(c, 40, 30, 70, 100, PAPER, None)
    c.line(60, 50, 90, 110, INK); c.line(90, 50, 60, 110, INK)
    thing(c, 190, 35, 90, 90, WHITE, None)
    c.disc(235, 75, 26, SKIN)
    c.disc(390, 80, 46, RED)
    c.line(360, 60, 420, 100, INK); c.line(356, 84, 410, 112, INK)
    return c

def film(n, shade, moving=None):
    """A 16:9 grey picture with a big number in it."""
    c = Canvas(160, 90, GREYS[shade])
    c.fill(0, 62, 160, 28, GREYS[max(0, shade - 3)])
    c.fill(110, 14, 6, 50, GREYS[1]); c.disc(113, 14, 6, GREYS[15])          # the street lamp
    x = 40 if moving is None else 30 + moving * 6
    c.fill(x, 30, 12, 34, GREYS[2]); c.fill(x - 4, 26, 20, 5, GREYS[2])      # the man in the hat
    c.text(8, 8, str(n), GREYS[15], 3)
    return c

def main():
    save("wardrobe.png", wardrobe(True))
    save("wardrobe_empty.png", wardrobe(False))
    save("story.png", story())
    save("screening.png", screening())
    save("endcard.png", endcard())
    save("title.png", title())
    save("cat_sheet.png", cat_sheet(), scale=2)
    save("icons_sheet.png", icons_sheet(), scale=3)
    sheet = Canvas(160, 90, GREYS[11])
    for i, x in enumerate((30, 70, 110)):
        sheet.fill(x, 24, 16, 46, GREYS[3]); sheet.fill(x - 4, 20, 24, 5, GREYS[3]); sheet.disc(x + 8, 16, 6, GREYS[9])
    sheet.text(34, 76, "CHARACTER SHEET", GREYS[1])
    save("sheet.png", sheet, 8, PACK)
    for i in range(4):
        save("frame%d.png" % (i + 1), film(i + 1, (6, 9, 5, 11)[i]), 8, PACK)
    for i in range(L.STILLS):
        save("still%d.png" % (i + 1), film(1, 6, i), 8, PACK)
    print("grey-box art written")

if __name__ == "__main__":
    main()
