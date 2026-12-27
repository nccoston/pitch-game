#!/usr/bin/env python3
"""Build every graphic for the pitch game from the paintings and a content pack.

    python3 tools/pitch.py [pack]         pack is a folder name under pack/ (default: sample)

It is the pitch game's version of the `main` at the bottom of tools/art.py, and
uses that file's own steps for everything: decoding, cropping, the 320x144
resample, the median-cut palette, the dithering, sprite slicing, icons.

Fixed in every version (paintings/):
    wardrobe.png, wardrobe_empty.png, story.png, screening.png, endcard.png
    cat_sheet.png, icons_sheet.png, assistant_sheet.png, assistant_act.png
Swapped for each prospect (pack/<name>/, see NEW_PROSPECT.md):
    manifest.json, sheet.png, frame1-4.png, still1-8.png, and props.png
    (this version's costume sketch and publicity photo; without it the
    sample's, painted into wardrobe.png, are used)

Palette contract, as in Brij: 0 black; 1-15 interface; 16-127 the room;
128-159 inventory icons; 160-191 the room's local character (the cat, in the
story department); 224-255 the assistant. Where the film is shown, some room
slots are set aside for it (see tools/layout.py).
"""
import os, sys, json, math, struct
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import art
from art import (decode, center_crop, resample, median_cut, dither, nearest, find_figures,
                 shrink, quantise_frames, write_costume_frames, ICON_W, ICON_H, paste_actor)
from gfx import (ROOT, G, Canvas, base_palette, write_bmp8, write_bmp1, write_png, write_boxes,
                 draw_verb_panel, icon_cell, ROOM_FIRST, ROOM_LAST, ICON_BASE, NPC_BASE, EGO_BASE)
import font as pixfont
import layout as L

P = os.path.join(ROOT, "paintings")
ROOM_W, ROOM_H = 320, 144
ROOM_N = ROOM_LAST - ROOM_FIRST + 1

_cache = {}
def picture(path, w, h):
    """A picture cropped to w:h from its middle and reduced to w x h. Rows of (r, g, b)."""
    key = (path, w, h)
    if key not in _cache:
        if path not in _cache:
            _cache[path] = decode(path)
        _cache[key] = resample(center_crop(_cache[path], w, h), w, h)
    return _cache[key]

def pixels(rows, box=None):
    if box:
        x, y, w, h = box
        return [p for r in rows[y:y + h] for p in r[x:x + w]]
    return [p for r in rows for p in r]

def to_slots(rows, pal, slots):
    """Dither a picture into a palette and return a canvas of palette slots."""
    idx = dither(rows, pal)
    cv = Canvas(len(rows[0]), len(rows), 0)
    for y, line in enumerate(idx):
        for x, v in enumerate(line):
            cv.d[y][x] = slots[v]
    return cv

def bmp_palette(path):
    d = open(path, "rb").read()
    off = struct.unpack("<I", d[10:14])[0]
    return [tuple(d[54 + 4 * i:54 + 4 * i + 3][::-1]) for i in range((off - 54) // 4)]

def room_colour(pal, rgb, n=ROOM_N):
    return ROOM_FIRST + nearest(pal[ROOM_FIRST:ROOM_FIRST + n], rgb, {})

def text_lines(text, width):
    """Wrap text to a pixel width in the game's speech font."""
    def w(t):
        return pixfont.text_canvas(t, True).w
    out, cur = [], ""
    for word in text.split():
        t = (cur + " " + word).strip()
        if cur and w(t) > width:
            out.append(cur); cur = word
        else:
            cur = t
    if cur:
        out.append(cur)
    return out

def write_text(cv, y, text, fg, edge):
    """One centred line of the game's outlined font."""
    c = pixfont.text_canvas(text, True)
    x0 = (cv.w - c.w) // 2
    for yy, row in enumerate(c.d):
        for xx, v in enumerate(row):
            if v:
                cv.px(x0 + xx, y + yy, fg if v == 1 else edge)

# --------------------------------------------------------------------------
def tilted(rows, mask, box, degrees, squash=1.0):
    """One figure off a sheet, turned nose-down by `degrees` and squashed a
    little: the poses for the cat's jump, which the sheet doesn't have."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    a = math.radians(degrees); ca, sa = math.cos(a), math.sin(a)
    n = int(math.hypot(w, h)) + 4
    out = [[(0, 255, 0)] * n for _ in range(n)]
    m = [[0] * n for _ in range(n)]
    for y in range(n):
        for x in range(n):
            u, v = x - n / 2, y - n / 2
            sx = int(x0 + w / 2 + u * ca + v * sa)
            sy = int(y0 + h / 2 + (-u * sa + v * ca) / squash)
            if x0 <= sx < x1 and y0 <= sy < y1 and mask[sy][sx]:
                out[y][x] = rows[sy][sx]; m[y][x] = 1
    ys = [y for y in range(n) if any(m[y])]
    xs = [x for x in range(n) if any(m[y][x] for y in ys)]
    return out, m, (xs[0], ys[0], xs[-1] + 1, ys[-1] + 1)

# The cat's jump off the table: which walking picture, turned how far, how flat.
CAT_JUMP = {"crouch": (3, 8, 0.84), "spring": (2, -14, 1.0), "drop": (0, 30, 1.0), "land": (3, 16, 0.88)}

def build_cat():
    rows = decode(os.path.join(P, "cat_sheet.png"))
    grid, mask = find_figures(rows)
    assert [len(r) for r in grid] == [6], "cat sheet: expected one row of 6, got %s" % [len(r) for r in grid]
    sleep, sit = grid[0][0], grid[0][1]
    scale = L.CAT_SIT_HEIGHT / (sit[3] - sit[1])
    frames = {"sleep": shrink(rows, mask, sleep, scale, L.CAT_W, L.CAT_H, anchor="centre"),
              "sit": shrink(rows, mask, sit, scale, L.CAT_W, L.CAT_H, anchor="centre")}
    for i in range(4):
        frames["walk_%02d" % i] = shrink(rows, mask, grid[0][2 + i], scale, L.CAT_W, L.CAT_H, anchor="centre")
    pal, canvases = quantise_frames(frames)
    # The jump borrows the colours the other pictures settled on.
    for name, (i, degrees, squash) in CAT_JUMP.items():
        r, m, box = tilted(rows, mask, grid[0][2 + i], degrees, squash)
        px = shrink(r, m, box, scale, L.CAT_W, L.CAT_H, anchor="centre")
        cv = Canvas(L.CAT_W, L.CAT_H, 0)
        for y, line in enumerate(px):
            for x, p in enumerate(line):
                if p:
                    cv.d[y][x] = 1 + nearest(pal, p, {})
        canvases[name] = cv
    return write_costume_frames("cat", pal, canvases), canvases

ASSISTANT_HEIGHT = 68              # pixels, standing: a grown-up, a little taller than Brij

def build_assistant():
    """The junior assistant: a sheet of 4 rows of 6 (walking east, south and
    north; then standing and talking each way, and reaching) and a row of six
    things done with the hands (reach, reach up, crouch, reach from behind,
    read, startled)."""
    rows = decode(os.path.join(P, "assistant_sheet.png"))
    grid, mask = find_figures(rows)
    assert [len(r) for r in grid] == [6, 6, 6, 6], "assistant sheet: expected 4 rows of 6, got %s" % [len(r) for r in grid]
    front = grid[3][2]
    scale = ASSISTANT_HEIGHT / (front[3] - front[1])
    def get(r, c):
        return shrink(rows, mask, grid[r][c], scale, art.SPRITE_W, art.SPRITE_H)
    frames = {}
    for c in range(6):
        frames["walk_E_%02d" % c] = get(0, c)
        frames["walk_S_%02d" % c] = get(1, c)
        frames["walk_N_%02d" % c] = get(2, c)
    frames["stand_E"] = get(3, 0)
    frames["stand_S"] = get(3, 2)
    frames["stand_N"] = get(3, 4)
    frames["talk_E_00"] = art.graft_head(frames["stand_E"], get(3, 1))
    frames["talk_S_00"] = art.graft_head(frames["stand_S"], get(3, 3))
    art.ACTS["assistant"] = [("act", "assistant_act.png", 0, ASSISTANT_HEIGHT)]
    frames.update(art.act_frames("assistant"))
    pal, canvases = quantise_frames(frames)
    return write_costume_frames("assistant", pal, canvases), canvases

# Where this version's sketch and photo go in the wardrobe, when the pack has
# them: centre (x, y) and height in room pixels, matching the sample's painting.
PROP_AT = {"sketch": (67, 65, 24), "photo": (178, 59, 14)}

def pack_props(pack):
    """pack/<name>/props.png: the costume sketch and the publicity photo, left
    to right, on pure green (like paintings/icons_sheet.png). None if absent."""
    path = os.path.join(pack, "props.png")
    if not os.path.isfile(path):
        return None
    rows = decode(path)
    grid, mask = find_figures(rows)
    assert [len(r) for r in grid] == [2], "props.png: expected one row of 2 (sketch, photo), got %s" % [len(r) for r in grid]
    return rows, mask, grid[0]

def wardrobe_with_props(pack):
    """The wardrobe painted with this version's sketch and photo: the bare
    room, the sample's wool, and the two props made small and set in place."""
    full = [list(r) for r in picture(os.path.join(P, "wardrobe_empty.png"), ROOM_W, ROOM_H)]
    sample = picture(os.path.join(P, "wardrobe.png"), ROOM_W, ROOM_H)
    x, y, w, h = L.WARDROBE_ITEMS["wool"]
    for yy in range(y, y + h):
        full[yy][x:x + w] = sample[yy][x:x + w]
    rows, mask, boxes = pack_props(pack)
    for name, box in zip(("sketch", "photo"), boxes):
        cx, cy, ht = PROP_AT[name]
        bw, bh = box[2] - box[0], box[3] - box[1]
        scale = ht / bh
        cw, ch = max(1, int(bw * scale + 0.5)), ht
        f = shrink(rows, mask, box, scale, cw, ch, anchor="centre")
        for yy in range(ch):
            for xx in range(cw):
                if f[yy][xx] is not None:
                    full[cy - ch // 2 + yy][cx - cw // 2 + xx] = f[yy][xx]
    return full

def build_icons(pack):
    frames = {}
    rows = decode(os.path.join(P, "icons_sheet.png"))
    grid, mask = find_figures(rows)
    assert [len(r) for r in grid] == [3], "icons sheet: expected one row of 3, got %s" % [len(r) for r in grid]
    sources = [(rows, mask, name, box) for name, box in zip(("sketch", "photo", "wool"), grid[0])]
    props = pack_props(pack)
    if props:
        # this version's own sketch and photo, in place of the sample's
        prow, pmask, pboxes = props
        sources = [(prow, pmask, "sketch", pboxes[0]), (prow, pmask, "photo", pboxes[1]), sources[2]]
    for srows, smask, name, box in sources:
        bw, bh = box[2] - box[0], box[3] - box[1]
        scale = min((ICON_W - 6) / bw, (ICON_H - 5) / bh)
        f = shrink(srows, smask, box, scale, ICON_W, ICON_H, anchor="centre")
        pad = (ICON_H - int(bh * scale)) // 2
        frames[name] = f[pad:] + [[None] * ICON_W for _ in range(pad)]
    # The character sheet and the frames are this version's own pictures, made small.
    def small(path, w, h, at):
        f = [[None] * ICON_W for _ in range(ICON_H)]
        pic = picture(path, w, h)
        for y in range(h):
            for x in range(w):
                f[at[1] + y][at[0] + x] = pic[y][x]
        return f
    frames["sheet"] = small(os.path.join(pack, "sheet.png"), 32, 18, (4, 3))
    f = small(os.path.join(pack, "frame2.png"), 28, 16, (9, 2))
    top = picture(os.path.join(pack, "frame1.png"), 28, 16)
    for y in range(16):
        for x in range(28):
            f[6 + y][3 + x] = top[y][x]
    frames["frames"] = f
    return quantise_frames(frames, 31)

def boxes_and_mask(name):
    write_bmp1(os.path.join(G, "rooms", name + "_mask1.bmp"), Canvas(ROOM_W, ROOM_H, 0))
    write_boxes(os.path.join(G, "rooms", name + ".box"), L.BOXES[name], ())

def preview(name, cv, pal, panel, ego):
    full = Canvas(ROOM_W, 200, 0)
    full.blit(cv, 0, 0)
    full.blit(panel, 0, 144)
    if name in L.STAND:
        paste_actor(full, ego, EGO_BASE, L.STAND[name][0], L.STAND[name][1])
    write_png(os.path.join(ROOT, "preview_%s.png" % name), full, pal, scale=3)

def room_picture(rows, fixed, n, extra=()):
    """A room picture in n colours of its own. Returns canvas, palette, the n colours."""
    roompal = median_cut(pixels(rows) + list(extra), n)
    pal = list(fixed)
    for i, c in enumerate(roompal):
        pal[ROOM_FIRST + i] = c
    return to_slots(rows, roompal, list(range(ROOM_FIRST, ROOM_FIRST + n))), pal, roompal

def film_palette(paths, w, h, n):
    px = []
    for p in paths:
        px += pixels(picture(p, w, h))
    pal = median_cut(px, n)
    return pal + [pal[-1]] * (n - len(pal))

# --------------------------------------------------------------------------
def build_wardrobe(fixed, pack):
    """The room is the painting; each thing that can be taken is an object cut
    from it, and under the object the room shows the painting with the things
    gone (wardrobe_empty.png). So only those three rectangles ever change."""
    full = wardrobe_with_props(pack) if pack_props(pack) else picture(os.path.join(P, "wardrobe.png"), ROOM_W, ROOM_H)
    bare = picture(os.path.join(P, "wardrobe_empty.png"), ROOM_W, ROOM_H)
    extra = []
    for box in L.WARDROBE_ITEMS.values():
        extra += pixels(bare, box)
    cv, pal, roompal = room_picture(full, fixed, ROOM_N, extra)
    slots = list(range(ROOM_FIRST, ROOM_FIRST + ROOM_N))
    bare_cv = to_slots(bare, roompal, slots)
    out = os.path.join(G, "wardrobe")
    os.makedirs(out, exist_ok=True)
    for name, (x, y, w, h) in L.WARDROBE_ITEMS.items():
        obj = Canvas(w, h, 0)
        for yy in range(h):
            for xx in range(w):
                obj.d[yy][xx] = cv.d[y + yy][x + xx]
                cv.d[y + yy][x + xx] = bare_cv.d[y + yy][x + xx]
        write_bmp8(os.path.join(out, name + ".bmp"), obj, pal)
    write_bmp8(os.path.join(G, "rooms", "wardrobe.bmp"), cv, pal)
    # (the preview shows the things in place)
    shown = Canvas(ROOM_W, ROOM_H, 0)
    shown.blit(to_slots(full, roompal, slots), 0, 0)
    return shown, pal

def build_story(fixed, pack, cat_pal):
    n = ROOM_N - L.STORY_FILM
    rows = picture(os.path.join(P, "story.png"), ROOM_W, ROOM_H)
    cv, pal, roompal = room_picture(rows, fixed, n)
    for i in range(1, 32):
        pal[NPC_BASE + i] = cat_pal[i]
    frames = [os.path.join(pack, "frame%d.png" % i) for i in (1, 2, 3, 4)]
    slots = list(range(ROOM_FIRST + n, ROOM_LAST + 1))
    fpal = film_palette(frames, L.CLOSE_W, L.CLOSE_H, L.STORY_FILM)
    for s, c in zip(slots, fpal):
        pal[s] = c
    paper = room_colour(pal, (226, 218, 196), n)
    edge = room_colour(pal, (40, 32, 28), n)
    # the four empty panels are drawn here, not painted, so they are always
    # exactly where the frames will go
    for x, y, w, h in L.PANELS:
        cv.fill(x, y, w, h, paper)
        cv.rect(x - 1, y - 1, w + 2, h + 2, edge)
    write_bmp8(os.path.join(G, "rooms", "story.bmp"), cv, pal)
    out = os.path.join(G, "story")
    os.makedirs(out, exist_ok=True)
    # the wall with its panels filled in
    wx, wy, ww, wh = L.WALL
    wall = Canvas(ww, wh, 0)
    for f, (x, y, w, h) in zip(frames, L.PANELS):
        wall.blit(to_slots(picture(f, w, h), fpal, slots), x - wx, y - wy)
    write_bmp8(os.path.join(out, "panels.bmp"), wall, pal)
    # reveal one: the four frames over the whole picture
    back = room_colour(pal, (30, 24, 22), n)
    close = Canvas(ROOM_W, ROOM_H, back)
    for f, (x, y) in zip(frames, L.CLOSE_AT):
        close.fill(x - 2, y - 1, L.CLOSE_W + 4, L.CLOSE_H + 2, paper)
        close.blit(to_slots(picture(f, L.CLOSE_W, L.CLOSE_H), fpal, slots), x, y)
    write_bmp8(os.path.join(out, "closeup.bmp"), close, pal)
    write_png(os.path.join(ROOT, "preview_reveal1.png"), close, pal, scale=3)
    return cv, pal

def build_screening(fixed, pack):
    n = ROOM_N - L.SCREEN_FILM
    rows = picture(os.path.join(P, "screening.png"), ROOM_W, ROOM_H)
    cv, pal, roompal = room_picture(rows, fixed, n)
    stills = [os.path.join(pack, "still%d.png" % (i + 1)) for i in range(L.STILLS)]
    slots = list(range(ROOM_FIRST + n, ROOM_LAST + 1)) + list(range(NPC_BASE, NPC_BASE + 32))
    fpal = film_palette(stills, L.BIG[2], L.BIG[3], len(slots))
    for s, c in zip(slots, fpal):
        pal[s] = c
    write_bmp8(os.path.join(G, "rooms", "screening.bmp"), cv, pal)
    out = os.path.join(G, "screening")
    os.makedirs(out, exist_ok=True)
    black = slots[nearest(fpal, (0, 0, 0), {})]
    sx, sy, sw, sh = L.SCREEN
    bx, by, bw, bh = L.BIG
    for i, f in enumerate(stills):
        write_bmp8(os.path.join(out, "screen%d.bmp" % (i + 1)), to_slots(picture(f, sw, sh), fpal, slots), pal)
        big = Canvas(ROOM_W, ROOM_H, black)
        big.blit(to_slots(picture(f, bw, bh), fpal, slots), bx, by)
        write_bmp8(os.path.join(out, "big%d.bmp" % (i + 1)), big, pal)
        if i == 0:
            write_png(os.path.join(ROOT, "preview_reveal2.png"), big, pal, scale=3)
    return cv, pal

def build_endcard(fixed, manifest):
    """The end card: a plain backdrop, and the words from the manifest in the
    game's own font. Nothing readable is ever in a generated picture."""
    rows = picture(os.path.join(P, "endcard.png"), ROOM_W, ROOM_H)
    cv, pal, roompal = room_picture(rows, fixed, ROOM_N - 2)
    fg, edge = ROOM_LAST - 1, ROOM_LAST
    pal[fg], pal[edge] = (250, 240, 215), (24, 18, 16)
    blocks = [text_lines(t, 288) for t in manifest["end_card"] if t]
    if manifest.get("prospect_line"):
        blocks.append(text_lines(manifest["prospect_line"], 288))
    blocks.append([manifest["signature"]])
    height = sum(len(b) * 11 for b in blocks) + 8 * (len(blocks) - 1)
    y = max(4, (ROOM_H - height) // 2)
    for b in blocks:
        for line in b:
            write_text(cv, y, line, fg, edge)
            y += 11
        y += 8
    write_bmp8(os.path.join(G, "rooms", "endcard.bmp"), cv, pal)
    return cv, pal

def main():
    name = sys.argv[1] if len(sys.argv) > 1 else "sample"
    pack = os.path.join(ROOT, "pack", name)
    manifest = json.load(open(os.path.join(pack, "manifest.json")))
    for sub in ("rooms", "verbs", "inventory"):
        os.makedirs(os.path.join(G, sub), exist_ok=True)

    fixed = base_palette()
    ego_pal, ego_frames = build_assistant()
    for i in range(1, 32):
        fixed[EGO_BASE + i] = ego_pal[i]
    icon_pal, icons = build_icons(pack)
    for i, c in enumerate(icon_pal):
        fixed[ICON_BASE + 1 + i] = c
    cat_pal, cat = build_cat()

    panel = draw_verb_panel()
    write_bmp8(os.path.join(G, "verbs", "panel.bmp"), panel, fixed)
    for iname, cv in icons.items():
        out = icon_cell()
        for y in range(ICON_H):
            for x in range(ICON_W):
                if cv.d[y][x]:
                    out.d[y][x] = ICON_BASE + cv.d[y][x]
        write_bmp8(os.path.join(G, "inventory", iname + ".bmp"), out, fixed)
    write_bmp8(os.path.join(G, "inventory", "nothing.bmp"), icon_cell(), fixed)

    ego = ego_frames["stand_S"]

    for rname, built in (("wardrobe", build_wardrobe(fixed, pack)),
                         ("story", build_story(fixed, pack, cat_pal)),
                         ("screening", build_screening(fixed, pack)),
                         ("endcard", build_endcard(fixed, manifest))):
        cv, pal = built
        if rname in L.BOXES:
            boxes_and_mask(rname)
        preview(rname, cv, pal, panel, ego)

    # the page's poster and icon come from here (tools/web.sh)
    t = decode(os.path.join(P, "title.png"))
    rows = resample(center_crop(t, 320, 200), 320, 200)
    tpal = median_cut(pixels(rows), 200)
    write_bmp8(os.path.join(G, "rooms", "title.bmp"), to_slots(rows, tpal, list(range(len(tpal)))), tpal + [(0, 0, 0)] * (256 - len(tpal)))

    # the words that belong to this version, for the scripts
    def q(s):
        # (a line still marked [PLACEHOLDER] in the manifest is shown without the mark)
        s = s.replace("[PLACEHOLDER]", "").strip()
        return '"' + s.replace('\\', '').replace('"', "'") + '"'
    with open(os.path.join(ROOT, "pack.sch"), "w") as f:
        f.write("/* Written by tools/pitch.py from pack/%s/manifest.json. Do not edit. */\n" % name)
        for key in ("look_sheet", "look_frames", "look_screen"):
            f.write("#define PACK_%s %s\n" % (key.upper(), q(manifest["lines"][key])))
    print("pitch art built from pack/%s" % name)

if __name__ == "__main__":
    main()
