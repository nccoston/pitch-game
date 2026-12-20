# Plan: prospect-to-game pipeline

Written 19 December 2026, from Nick's brief `prospect-game-pipeline-brief.md`.

## 1. What a swap touches today

I read the whole repo. The three rooms, the puzzle, the 89 lines in
`script.txt`, the music and the page are the same in every version. A
prospect's version changes **only the picture being made inside the game**.
That is all in one folder, `pack/<slug>/`:

| Part | Files | What it is |
| --- | --- | --- |
| Words | `manifest.json` | page title and description; a one-line brief of the picture; the 3 lines the assistant says about the character sheet, the frames and the screen; one optional line for the prospect on the end card |
| Character sheet | `sheet.png` | the lead of the picture. Shown on the storyboard wall and as an inventory icon |
| Four frames | `frame1-4.png` | the storyboard, made from the sheet |
| The clip | `clip.mp4` | one shot, made from frame 1 |
| Eight stills | `still1-8.png` | cut from the clip; they loop on the screening-room screen |

`tools/pitch.py` turns the pack into game graphics, `build.sh <slug>` builds
it, `tools/web.sh` makes the browser edition in `web/`.

None of the 66 room lines mentions the detective. They talk about "the new
picture", "a character", "frames", so they work for any genre.

### Three things the brief assumes that the game cannot do yet

1. **The sketch and the photo are the detective.** In the wardrobe the player
   takes a costume sketch and a publicity photo and puts them together into the
   character sheet. Both are painted into `paintings/wardrobe.png`, and their
   inventory icons are in `paintings/icons_sheet.png`. In any other version they
   would show the wrong person. They have to become part of the pack.
2. **There is no voice.** All speech is text. The engine can do real talkie
   voice, the way Day of the Tentacle's CD version did: ScummC has `voice`
   resources and a `%V{name}` code in strings, and ScummVM plays them from a
   `tentacle.sou` file. Nothing in this game uses it yet.
3. **A branch is not a link.** The site is served from `main` only. A
   `pitch-<slug>` branch can be played locally, but `nick-coston.com/pitch/<slug>/`
   exists only after you merge it.

### How long each part takes now

Only one version has been made: the sample, on 16 December. Times are from
`BUILD_LOG.md`, and the credits are what that version cost.

| Part | My time (agent) | Credits | Your time |
| --- | --- | --- | --- |
| The words in the manifest | 10 min | 0 | about 10 min to read and approve |
| The lead (6 photos) and the character sheet (4 takes) | 25 min | 970 | |
| Four frames, 6 takes each | 40 min | 1,560 | |
| The clip: 4 drafts, best finished at 1080p | 45 min, mostly waiting | 12,720 | |
| Eight stills cut from the clip | 2 min | 0 | |
| Build, self-test, click-through | 10 min | 0 | about 5 min to play it |
| Copy to a site branch and push (through GitHub Desktop) | 5 min | 0 | merge, when you want it live |
| **Total** | **about 2 hours** | **about 15,250** | **about 15 to 20 min** |

The rooms, cat, assistant and icons (about 2,850 credits) were one-off costs and
are not repeated.

### Credits will be the constraint

Magnific Plus is 600,302 credits **a year**. 454,435 are left today; the
account has gone down by about 115,000 since 16 December, from all sessions.

At the sample's cost, 10 prospects a week is about 150,000 credits a week, so
the year's credits would last about 3 weeks. The clip is 83% of the cost. The
plan below cuts each version to about **5,500 credits**: 2 clip drafts instead
of 4, the best finished at 1080p, and 4 takes per frame instead of 6. That is
about 55,000 a week, and the balance lasts about 8 weeks at that pace.

Nick, 19 December: once he works at Magnific he will have unlimited
credits. So the trimmed settings are only for runs on his personal Plus
account. The budget lives in `pipeline/budget.json`; on a work account,
set `"mode": "full"` to go back to the sample's settings (4 clip drafts,
6 takes per frame) and lift the per-version ceiling.

ElevenLabs (Creator): 80,500 characters left this month. Voicing the whole
script once is about 3,600 characters; each version adds about 300.

## 2. Scope I'm proposing

**The rooms stay the 1936 studio lot in every version.** The personal part is
the picture the assistant makes: its genre, its lead, its four frames, its
motion, and the lines about it. This matches your rule ("personalize through
theme, genre and craft"), keeps every room's walk areas and click areas
tested, and keeps Gate 2 short.

Per version, the Writer writes about 8 items: the picture brief, the 3 picture
lines, the sketch and photo descriptions, the page description and the
prospect line. The 66 room lines and 23 stock replies are approved already;
they are voiced once and reused. If you want a version that changes a room
line, the Writer can propose at most 3, each marked as a change.

Re-painting the rooms per prospect is possible later. It would add about 1,000
credits and an hour per version, and every room's click areas would need
checking again.

## 3. The agents

One command, `/new-prospect "<name / company / role>" "<2-3 lines>"`, run in
a Claude Code session. The orchestrator is that session. Each role is a
separate subagent started with its own brief from `pipeline/agents/`, and it
gets only the files it needs. State is kept in `prospects/<slug>/state.json`,
so a run picks up where it stopped after each gate.

| Step | Agent | Reads | Writes | Tools |
| --- | --- | --- | --- | --- |
| 1 | Researcher | your two lines | `angle.md`: summary, 2-3 angles, one recommended, and a **do-not-use list** (the company's name, its titles, its people) for QA | web search, public pages only |
| | **Gate 1** | | you pick or edit the angle | |
| 2 | Writer | `angle.md`, the approved `script.txt` for tone, `pipeline/rules.md` | `script.md`: the ~8 items, numbered | none |
| | **Gate 2** | | you answer "all yes" or "no to 3, 5" | |
| 3 | Art director | `script.md`, the sample's settings in `BUILD_LOG.md` | `art/`: lead photo, sheet, sketch, photo, 4 frames, clip, 8 stills; `art/contact.png` | Magnific |
| 4 | Voice | the approved lines | `audio/`: one file per new line | ElevenLabs |
| | **Gate 3** | | one contact sheet: yes, or "redo frame 3" | |
| 5 | Builder | the pack, the voices | `build/` (a copy of the game with this pack), branch `pitch-<slug>` on the site repo | shell, GitHub Desktop |
| 6 | QA | only the rules, the do-not-use list, the art files and the local link | `qa-report.md` | browser, image viewing |
| | **Gate 4** | | you play the local link; on yes, `cover-note.md` is ready | |

QA has not seen the build. It checks:

- every generated image for readable text, by looking at each one;
- every word in the game and the page against the do-not-use list;
- that every line in the build is one you approved;
- that the page is noindex and nothing links to it;
- the self-test, then a full click-through in the browser at normal speed,
  timed (pass: 2:30 to 4:00).

A failure goes back to the agent that made it, at most twice, then to you.
The Researcher never looks into the person beyond their professional work.
Nothing is sent to anyone: `cover-note.md` is for you to send yourself.

The voice: **Mostly**, the voice already in your ElevenLabs account ("warm,
dry, unhurried adult voice"), for the assistant. The cat's "Mrrp?" stays
the sound effect. Your account has no free voice slots (30 of 30), so the
pipeline uses only voices you already have.

## 4. File layout

    pitch-game/
      PLAN.md                 this file
      pipeline/
        rules.md              the hard rules, word for word, for every agent
        agents/               one brief per agent: researcher, writer,
                              art-director, voice, builder, qa
        new_prospect.py       makes the folder and state.json; checks a stage is done
        contact.py            the Gate 3 contact sheet
        cost.py               adds up cost.md from each agent's log
      prospects/<slug>/       as in your brief, plus state.json
                              (art/, audio/ and build/ are not committed:
                              they live in Magnific and on this Mac)
      pack/<slug>/            the pack, written by the Art director

The command lives at `~/.claude/skills/new-prospect/`, so it works from any
session.

## 5. Reuse versus build

| Reuse as it is | Change | Build new |
| --- | --- | --- |
| rooms, puzzle, 89 approved lines, music, page, `build.sh`, `tools/pitch.py`, the self-test, the reel recorder for click-throughs | the sketch and photo move from the paintings into the pack (`pitch.py`, `layout.py`); `web.sh` copies `tentacle.sou`; the page gets a canonical noindex check | voice: each line gets a `voice` resource and `%V{}` code at build time, in the build copy only; the orchestrator, agent briefs, state, contact sheet, cost log, QA |

## 6. Dry run, then the first real prospect

1. **Prospect Zero**, an invented indie studio. No real person or company is
   involved. Fictional research, real art, real voice, real build.
2. During its QA, one frame is given a planted readable sign. QA must catch it.
3. Report: credits, time per stage, and each place it needed you outside the
   four gates.
4. Then the first real prospect, when you name one.

## Done when

- A dry run goes from prospect to local playable link with only the four gates.
- Your time is 15 minutes or less.
- QA catches the planted sign.

## 7. Moving to work accounts

Everything runs on Nick's personal accounts for now. Each piece and what
changes when he moves to Magnific's tools:

| Piece | Tied to today | At work |
| --- | --- | --- |
| The game and pipeline | private repo `nccoston/pitch-game` | push the same repo to a work GitHub (one command) or transfer it |
| Claude Code and `/new-prospect` | personal Claude account; the command is one file, `~/.claude/skills/new-prospect/SKILL.md` | copy that file to the work machine; nothing else is account-bound |
| Art | Magnific personal (Plus), project "No Picture Yet" | connect the work Magnific account; set `pipeline/budget.json` to `"full"`. The fixed art (rooms, cat, assistant, icons) is already in the repo as files, so nothing has to be fetched from the personal account |
| Voice | ElevenLabs personal; the "Mostly" voice exists only there (`pipeline/voices.json`) | either design a new assistant voice on the work account and re-voice the 87 base lines once (about 3,300 characters), or drop ElevenLabs and use Magnific's own text-to-speech, so there is one account fewer. The base lines already voiced stay usable as files |
| Deploy | branch on Nick's site repo, pushed through GitHub Desktop | a folder on Magnific's own web hosting; only the deploy step changes (see the Builder brief) |
| This Mac | ScummC built in `~/scumm/scummc`; the packed browser engine borrowed from `~/scumm/brij/web` | a setup script for a new machine: build ScummC, and keep the packed engine (about 15 MB) in the repo instead of borrowing it from Brij |
| Prospect notes | `prospects/` in the repo | wherever the work's sales records live, if they want them there |

The one thing to settle with Magnific before moving: whether the game engine's
licence (ScummVM is GPL) is fine for their legal team in a sales asset. The
game's own art, words and code are Nick's.
