# QA report: prospect-zero

Checked 2026-12-19 against `pipeline/rules.md` and `pipeline/agents/qa.md`.

**Result: FAIL (1 of 5 checks). Do not send this version.**

| # | Check | Result | Evidence |
|---|-------|--------|----------|
| 1 | Readable text in pictures | **FAIL** | `pack/prospect-zero/frame3.png` has a brown sign reading **BEACH CLOSED** in large pixel letters, lower left, over the driftwood figure (about x 215-1160, y 965-1130 of 2576 wide). It also shows in the game: on the storyboard wall and in the full-screen close-up of the four frames. Second, smaller problem: `frame1.png` has a blurred stamp that looks like lettering on the shaft of her near boot (about x 1290-1330, y 1280-1330 of 2720 wide). The other pictures are clean: sheet, props, frame2, frame4, still1-8 and art/lead.png (the lead's boots only have mud on them). |
| 2 | Names | PASS | I searched every `*.scc` file, `pack.sch`, `manifest.json`, `web/index.html` and `script.txt` for "Prospect Zero", "Prospect Zero Pictures", "Prospect 0", "Prospect Zero Films", "Prospect Zero Studio", "Zero Pictures", "PZ Pictures" and "PZP", ignoring case. I also decoded the compiled `tentacle.001` and `.sou` files and searched them. Nothing appears in any text a player sees. The slug `prospect-zero` appears only in a source comment in `pack.sch`, in the manifest's `slug` field, and in the page address `/pitch/prospect-zero/` (see notes). No real film, show, character or person comes from the prospect. |
| 3 | Approved lines only | PASS | All 89 spoken lines in `script.txt` (87 in `base_lines.json` plus the cat's "Mrrp?" and "...") match the approved lines word for word. The 18 unique names of things match too. The manifest's `picture`, `page_description`, `prospect_line` and three `lines` match `script.md` and the `gate2` entry in `state.json` exactly. Every string in the `.scc` files is one of three kinds: an approved line once the `%V{...}` code is removed, a file name or test-log string, or the base game's own interface text. The interface text is the verbs, the save and load dialogs, and the menu title "The Night Before". The end card is approved as well: SCR-009, the Gate 2 `prospect_line`, and the fixed `end_card` and `signature` from the sample manifest. |
| 4 | Noindex and unlinked | PASS | Both `build/web/index.html` and the page served at localhost contain `<meta name="robots" content="noindex, nofollow">`. In the site repo at `/Users/nccoston/Documents/GitHub/nick-coston`, neither `index.html` nor `sitemap.xml` mentions "prospect" or "zero", on either `main` or `pitch-sample`. |
| 5 | Plays to the end | PASS | I played the page at http://localhost:8780/pitch/prospect-zero/ in the browser without the self-test, following the walkthrough in the brief. The end card came up **about 2:47** after my first click in the game. That time comes from logged `Date.now()` stamps: the projector click was at 139.9 s, and the end card was on screen by 168.2 s. Every step worked, and all three prospect lines played voiced, with subtitles. |

## Failures

### 1. Readable text in frame 3 ("BEACH CLOSED")

- **What:** A sign with the words BEACH CLOSED is pasted onto frame 3. It breaks rule 2 ("No readable text inside generated images"). The prospect sees it twice: in the storyboard wall close-up, and on the small panels on the wall.
- **Where:** `pack/prospect-zero/frame3.png`, which is the same file as `build/src/pack/prospect-zero/frame3.png`. It is lower left, across the base of the driftwood figure. The file was changed at 17:51, after Gate 3 (17:43). A copy without the sign, `prospects/prospect-zero/art/frame3.clean.png`, was saved at the same time. I opened that copy and it has no text, but it differs from the pack file in more than the sign, so check that it is the picture Nick approved.
- **Who fixes it:** the **art director** replaces frame 3 with the approved, text-free picture. The **builder** then rebuilds, because the story wall, the close-up and the screening pictures are all made from the frames.

### 2. Lettering stamped on the boot in frame 1 (smaller)

- **What:** A blurred mark on the near boot's shaft looks like a maker's stamp (vertical letters). The brief says blurred or partial writing is still a fail. It is small at full size and very hard to see once the game shrinks the picture, but it is in the pack.
- **Where:** `pack/prospect-zero/frame1.png`, on the left boot's shaft, about x 1290-1330, y 1280-1330 in the 2576-wide view. The motion stills (`still1-8.png`) are in shadow there, and I could not see the mark in them.
- **Who fixes it:** the **art director**: retouch the stamp out, or make the frame again. Then the **builder** rebuilds.

## Notes for Nick (not failures)

- **Close to the 2:30 minimum.** In a first run where I did not stop to log times, I knew the solution and did not fumble. I estimate that run reached the end card in about 2:25 to 2:30, which is at or just under the 2:30 lower limit. A real first-time player will be slower, but a quick player could finish under 2:30.
- **The slug is a close variant of the prospect's name.** `prospect-zero` is in the page address (`/pitch/prospect-zero/`), the manifest `slug` and a comment in `pack.sch`. None of it shows inside the game, but the address is visible in the browser. For a real prospect, a neutral slug would keep the company's name out of the URL.
- **Real names on the fixed end card.** The end card names Magnific, Claude Code and Nick Coston. This comes unchanged from the sample manifest, so I treated it as approved. It is still a real company, a real product and a real person inside the game.
- **"The Night Before".** This is the main menu title in `common.scc`, part of the base game. A player who opens the menu sees it, not "No Picture Yet".
- **Site branch.** The site repo has no `pitch-prospect-zero` branch yet. `state.json` names that branch.
- **Clicks that did not register.** Some of my clicks on inventory items did nothing the first time (about 1 in 3), and I had to click again. This may come from the automated clicks rather than the game, but it is worth trying by hand.
- **Actor in front of the screen.** When the motion shot first plays, the assistant stands in front of the screen and covers part of the picture. Then the shot goes full screen.
