# The three-room pitch game

A three-minute point-and-click game that plays in the browser, built on the
engine, verbs and tools of [Brij and the Long Wave](https://nick-coston.com/brij/)
(real SCUMM v6, compiled with ScummC, played in ScummVM).

The game is a method as a lock-and-key puzzle: characters, then frames, then
motion. You cannot get frames without a character, and you cannot get motion
without frames.

| Room | Step | What the player does | What they get |
| --- | --- | --- | --- |
| 1. Wardrobe department | Characters | Combines a costume sketch with a publicity photo | The character sheet |
| 2. Story department | Frames | Moves the cat with the wool, uses the character sheet on the storyboard wall | Four panels fill in (reveal one), then the frames |
| 3. Screening room | Motion | Uses the frames on the projector | The picture moves (reveal two), then the end card |

**State of this build: finished sample, art made in Magnific (16 December 2026).**
The rooms, the assistant, the cat, the icons, the end card and the sample pack
(character sheet, four frames, eight stills, clip) are all generated art; how
each was made is in `BUILD_LOG.md`. The script is approved as written. Do not
run `make greybox` now: it writes flat stand-ins over the paintings.

## Layout

- `*.scc`, `*.sch`       game scripts (ScummC). `common.scc`, `verbs.scc` are Brij's, with the story taken out
- `wardrobe.scc`, `story.scc`, `screening.scc`  the three rooms
- `inventory.scc`        the five things the assistant can carry
- `script.txt`           every line of dialogue in one file (`tools/script.py`), placeholders marked
- `paintings/`           source art that is the same in every version: rooms, cat sheet, icon sheet
- `pack/<name>/`         the content pack: what changes for each prospect (see `NEW_PROSPECT.md`)
- `tools/pitch.py`       paintings and a pack to engine-ready graphics; uses the steps in Brij's `tools/art.py`
- `tools/layout.py`      every rectangle the art tool and the room scripts share
- `tools/greybox.py`     writes the flat stand-in art (only for starting a game from scratch)
- `tools/web.sh`         packs the browser edition into `web/`
- `tools/linux/`         stand-ins for two macOS commands, for building on Linux
- `build.sh`             art, game and browser edition in one go

## Building

Needs a built ScummC with `tools/scummc-cycle-ids.patch` applied, as Brij does,
and a packed copy of the browser engine (the `web/` folder of the Brij repo).

    sh build.sh              # the sample
    sh build.sh <pack>       # another version

On a Mac set up for Brij, the Makefile's defaults already point at ScummC, and
`tools/web.sh` looks for the engine in `../brij/web`. Otherwise set `SCUMMC`,
`BIN` and `ENGINE`.

To try it: `python3 -m http.server 8765 --directory web`, then open
`http://localhost:8765`.

## Testing

Add `#-b 1001 -d 0 --talkspeed=255` to the address and the game plays itself
from the first room to the end card, printing `TEST` lines in the browser
console. The last one is `TEST end card: PASS`. Other starting points:
`-b 1` the wardrobe without the opening lines, `-b 2` the story department
with the character sheet in hand, `-b 3` the screening room with the frames,
`-b 4` the end card.

## How to play

Click a thing to take it. Click something you are carrying, then click where
to use it. The nine verbs work as well. If nothing moves on for about twenty
seconds, the assistant says what to try next.

## Rules for every version

- No real companies, logos, films, shows, characters or people.
- No readable text inside generated images. The storyboard panels, the screen
  and the end card are filled in by the tools; the words on the end card are
  drawn in the game's own font.

## Licensing

ScummVM is free software under the GNU GPL (version 3 or later); the browser
edition uses an unmodified ScummVM v2026.3.0. The interface scripts
(`common.scc`, `verbs.scc`) are adapted from ScummC's OpenQuest example
(GPL-2.0, Alban Bedel and Gerrit Karius), so the scripts are GPL-2.0.
