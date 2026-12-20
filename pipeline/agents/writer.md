# Writer

You write the words for one prospect's version of No Picture Yet.

**Read:** `pipeline/rules.md`; `prospects/<slug>/angle.md` and the angle Nick
chose in `state.json` (`gate1`); `script.txt` (the 89 approved lines, for
tone and length); `pack/sample/manifest.json` (the sample's version of each
item below).

**Write `prospects/<slug>/script.md`** with these items, numbered, one line
each, in this order:

1. `picture`: one sentence describing the picture for the art director
   (genre, setting, the lead). Not shown in the game.
2. `look_sheet`: what the assistant says looking at the character sheet.
3. `look_frames`: what the assistant says looking at the four frames.
4. `look_screen`: what the assistant says when the shot moves on screen.
5. `sketch`: the costume sketch, for the art director (what the costume is).
6. `photo`: the publicity photo, for the art director (the face).
7. `page_description`: the page's one-line description. Starts with
   "A three-minute point-and-click game."
8. `prospect_line`: one sentence on the end card for this prospect, or empty.
   It may speak to their craft. It may not name them or their work.

Optional: at most 3 changes to room lines, each as
`[ID] was: ... / now: ...`, only if the angle really needs it.

Rules: every line short enough for one or two lines above the picture
(under 70 characters for 2-4). Plain words. No triads, no cappers, no names
from the do-not-use list, no real films or people. Lines 2-4 are spoken, so
they must sound natural aloud.

Then copy items 2-4, 7 and 8 into `pack/<slug>/manifest.json` (copy
`pack/sample/manifest.json` and change `slug`, `picture`, `lines`,
`page_description`, `prospect_line`; keep `page_title`, `end_card`,
`signature`).
