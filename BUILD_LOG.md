# Build log

## 2026-12-06: checks and grey-box

**Time:** about 45 minutes.

**Magnific credits spent:** 0. Balance at the start: 772.

| Stage | Credits | Retakes |
| --- | --- | --- |
| Checks | 0 | none |
| Grey-box | 0 | none |

**What was built**

- A new project from Brij's engine: its input, sentence, inventory and verb
  scripts unchanged, its art steps reused through `tools/pitch.py`.
- Three rooms with flat stand-in art and the whole puzzle chain; the end card;
  a hint after twenty seconds without progress; an autoplay self-test.
- The content pack folder and manifest, with stand-in pictures.
- `script.txt`, with every new line marked `[PLACEHOLDER]`.

**What was checked**

- ScummC built on Linux with the colour-cycle patch rebuilds Brij byte for
  byte, and `tools/art.py` reproduces every committed Brij graphic.
- Autoplay (`-b 1001`) runs from the first room to `TEST end card: PASS`.
- A click-only run in headless Chromium, at normal speed, with no verbs used:
  1 minute 55 seconds from the first click to the end card.
- Not yet checked: Safari, and Chrome with a person at the mouse.

**Problems met and what was done**

- ScummVM would not open the first build ("idx < _size"). Brij pins two rooms
  to numbers 13 and 26; this game has eight rooms, and a pin past the last
  room makes a file ScummVM cannot read. The pins are gone, with a note in
  `common.sch` saying when they would be needed again.
- A pocket that had been emptied was drawn as a dark square. Empty pockets now
  show the empty cell's own picture.
