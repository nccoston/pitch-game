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

## 2026-12-16: finishing the sample (art)

Work order: `No Picture Yet finish brief.md` from Nick. Ceiling for this
brief: 100,000 credits. Balance before the first generation: 599,172
(Magnific Plus).

### Audit, before any generation

- Git log since 6 December: `82d09d8` (grey-box) and `8b6fdf6` (script
  approved, title set). No art has been made for this game.
- Magnific library: nothing for this game. The approved Brij art gives the
  settings to start from: rooms on Seedream 5.5 at 1600 x 720 with Brij's
  "1992 VGA adventure background" wording; sprite sheets on GPT 2.6 on pure
  green, with an earlier sheet as the reference.
- `script.txt`: no `[PLACEHOLDER]` left. No broken lines found.
- Walking or first-person: not decided anywhere in the repo. Asked Nick on
  16 December. The game as built and tested has a walking assistant, so the
  rooms are painted with open floor in the lower third, which suits both.
- Audio: the three sound effects in `sounds/` are Brij's own (click, door,
  pickup). The repo has no plan for new audio, so none is made here.

### Every graphic that is still stand-in art

| Asset | File | Made with | Takes | Estimate |
| --- | --- | --- | --- | --- |
| The lead (the detective), one photo | (reference only) | Nano Banana 2.1, 2K | 6 | 390 |
| Character sheet | `pack/sample/sheet.png` | Magnific character sheet | 2 | 290 |
| Four storyboard frames | `pack/sample/frame1-4.png` | Nano Banana 3, 2K, sheet as reference | 6 each | 1,560 |
| The clip | `pack/sample/clip.mp4` | Seedance 2.5 from frame as first keyframe: 4 drafts, best one finished at 1080p | 4 | about 8,000 |
| Eight stills | `pack/sample/still1-8.png` | cut from the clip | - | 0 |
| Wardrobe, with and without its three things | `paintings/wardrobe.png`, `wardrobe_empty.png` | Seedream 5.5, 1600 x 720 | 6 | 300 |
| Story department | `paintings/story.png` | Seedream 5.5 | 6 | 200 |
| Screening room | `paintings/screening.png` | Seedream 5.5 | 6 | 200 |
| End card backdrop | `paintings/endcard.png` | Seedream 5.5 | 6 | 150 |
| Title picture (page poster and icon) | `paintings/title.png` | Seedream 5.5, 1600 x 1000 | 6 | 200 |
| The studio cat, six poses | `paintings/cat_sheet.png` | GPT 2.6 on green | 4 | 320 |
| Three inventory icons | `paintings/icons_sheet.png` | GPT 2.6 on green | 4 | 320 |
| The assistant (today Brij's sprite) | new sheets, new costume | GPT 2.6 on green | 4 per sheet | 1,400 |
| Retakes | | | | 3,000 |
| **Total** | | | | **about 16,500** |

Prices are from `simulate_cost` on 16 December: Nano Banana 2.1 and 3 at 2K
65 an image; Seedream 5.5 at 1600 x 720 25 an image; GPT 2.6 sheet 135 at
1536 x 2048; character sheet 145; Seedance 2.5, 5 seconds from a first frame,
1,000 as a draft and 3,950 at 1080p.

### What was made (16 December)

All of it is in the Magnific project "No Picture Yet". Every take was looked
at before one was picked; none had to be thrown away for the lead's face, hat
or coat drifting from the sheet.

| Stage | What was made | Picked | Credits |
| --- | --- | --- | --- |
| The lead | 6 flash photos, Nano Banana 2.1 | the third: same hat band, belted coat, scar by the eyebrow in all six | 390 |
| Character sheet | 4 sheets (1 turnaround, 3 front/back/face) | a front/back/face sheet; padded to 16:9 for the pack | 580 |
| Frame 1, under the lamp | 6 takes, Nano Banana 3, sheet and photo as reference | the fourth | 390 |
| Frame 2, close-up | 6 takes | the third | 390 |
| Frame 3, the woman in the doorway | 6 takes | the third | 390 |
| Frame 4, walking away | 6 takes, with frame 1 as an extra reference | the fourth | 390 |
| The clip | 4 drafts on Seedance 2.5, 8 seconds, from frame 1 as the first keyframe; the best finished at 1080p | the first draft: he looks up, turns up his collar and walks off, and stays the same man throughout | 12,720 |
| Eight stills | cut from the 1080p clip, 0.30 to 1.35 seconds, 0.15 apart (the rain falling while he stands still), so they loop | | 0 |
| Wardrobe | 8 rooms, Seedream 5.5 (4 free, 4 from a layout sketch), then 6 edits of the pick adding the sketch, photo and wool | free take 2 as `wardrobe_empty.png`, edit 6 as `wardrobe.png` | 450 |
| Story department | 8 rooms | layout take 1: empty cork board exactly where the panels go | 240 |
| Screening room | 8 rooms | layout take 1 | 240 |
| Title | 4 pictures, 1600 x 1000 | take 2 | 100 |
| End card | 4 curtains | take 3 | 100 |
| The cat | 4 sheets, GPT 2.6 | take 4 (the only one on solid green) | 320 |
| Three icons | 4 sheets, GPT 2.6, the lead's photo as reference | take 4 | 320 |
| The assistant | 4 walking sheets and 4 sheets of six poses, GPT 2.6 | take 1 and take 2 | 1,080 |
| **Total** | | | **18,100** |

Balance after: 580,157. The account went down by 19,015 over the same time;
the other 915 is not from anything listed here.

Retakes: none were needed beyond the takes listed. Frame 4 was made after
frame 3 was picked, as planned.

The first brief said not to use Seedance because one clip cost 840 when the
balance was 772. This brief asks for the best video model at 1080p, so the
clip is Seedance 2.5.

### Changes to the game for the art

- The click areas, walk-to points and walk boxes follow the paintings
  (`tools/layout.py`, `wardrobe.scc`, `story.scc`, `screening.scc`). The
  screening room's floor now stops short of the projector.
- The assistant has their own costume (`costumes/assistant.scost`, built by
  `build_assistant` in `tools/pitch.py` from `paintings/assistant_sheet.png`
  and `assistant_act.png`). Brij's costume and pictures are gone from this
  repo. Pushing and pulling use the reaching picture.
- The film pictures in the pack are saved as pure greys.
- ScummVM's name for the game is now the page title, so the browser tab reads
  "No Picture Yet" while it runs (it read "Pitch game").

### Checks

- `sh build.sh sample`: builds, 0 bad.
- Self-test (`#-b 1001 -d 0 --talkspeed=255`): `TEST end card: PASS`.
- Click-only run in the browser pane at normal speed, every line left to play
  out: 3 min 20 s from "Click to load the game" to the end card. That includes
  the page loading and one click the game missed while the first lines
  played, and the pauses between clicks were longer than a player's. The
  grey-box ran 1 min 55 s.
- Not checked: Safari, and a person at the mouse.

## 2026-12-16: sound

Nick asked for sound after playing. Made in Magnific (ElevenLabs music and
sound-effect models), in the "No Picture Yet" project. Converted the way Brij
does it: `python3 tools/audio.py` writes 8-bit 22 kHz VOC files to `sounds/`.

| Sound | Where it plays | Takes | Picked | Credits |
| --- | --- | --- | --- | --- |
| `lot_night` | wardrobe, story department, screening room until the show; loops | 2 x 75 s | the one with a melody that keeps moving (the other repeats one 4-second bar) | 3,000 |
| `film_score` | from "Lights down" to the end card, once | 2 x 40 s | the one that builds slowly to a swell; the first 5 seconds of near-silence are cut | 1,600 |
| `end_theme` | the end card; loops | 2 x 30 s | the steadier one | 1,200 |
| `rain` | wardrobe and story department; loops | 2 x 20 s | the fuller one, mixed low | 200 |
| `projector` | during the show; loops | 2 x 15 s | the steadier one | 150 |
| `cat` | the cat's "Mrrp?" | 3 x 2 s | the shortest single chirp | 30 |
| **Total** | | | | **6,180** |

Picked by measuring each take's loudness every half second, not by ear:
Nick's ear-check is still to come. Every take is kept in `audio/takes/`.
The door, pickup and click sounds are still Brij's.

Checked: the self-test passes, and ScummVM's sound log shows each sound
starting where it should (night tune and rain in the wardrobe, the cat in the
story department, rain looping, projector and score at the show, end theme on
the end card). The browser pane gives a background tab no audio output, so the
levels were not measured in the game itself.

Balance after: 569,417. The account went down by 6,660 over the same time; the
other 480 is not from anything listed here.

## 2026-12-26: the cat gets down properly

The cat left the table backwards: it walked straight from the table to the
floor, which the engine counts as walking south, and only a west-facing
costume is mirrored. It now walks to the end of the table, jumps, lands and
leaves. The four jump poses are made by `tools/pitch.py` from the cat sheet's
own walking pictures. Magnific credits: 0.

The live site's copy was updated by swapping only the cat's script and costume
into the built game, so its voices and pictures are byte for byte the approved
ones. Self-play reaches `TEST end card: PASS`.

## 2026-12-26: the film comes out of the screen

Nick's idea, after Last Action Hero. When the projector runs, the clip itself
swells out of the little screen in the game's own big pixels, sharpens as it
grows, burns out white and lands full size over the whole window
(`web-src/film.js`). The game says "FILM start" and "FILM end"; the page plays
`pack/<name>/clip.mp4` and presses Escape for the game when it is over, because
the game's clock runs at a different speed on every machine. With no clip, or
with motion turned off, the scene still works. Magnific credits: 0.

nick-coston.com goes back to the sample (the noir detective, no voices). It
had been showing the prospect-zero test version by mistake.

## 2026-12-26: the real film, plainly

Nick didn't like the film bursting out of the little screen, so the light
effects are gone. The pixel ending plays as it did before; then the window
fades to black and the clip plays full size, and the game's last lines follow.
