# A new version for a new prospect

**Draft.** The steps below are how the build works today. The Magnific steps
and the time each one takes are filled in once the sample's art has been made
and a second version has been built and timed.

The rooms, the puzzle, the verbs and the page stay the same. What changes is
the picture being made inside the game. All of it lives in one folder.

## What is in a pack

    pack/<slug>/
        manifest.json     the words that belong to this version
        sheet.png         the character sheet: the lead of the picture
        frame1.png ... frame4.png     four storyboard frames, 16:9
        still1.png ... still8.png     eight stills from the clip, 16:9, in order
        clip.mp4          the clip itself, shown on the page under the game

## Steps

1. Copy `pack/sample` to `pack/<slug>`. The slug is the last part of the
   page's address: `nick-coston.com/pitch/<slug>/`.
2. Make the art, in this order, so that each step settles one thing:
   the character sheet; then the four frames, each made from the character
   sheet so the lead holds across them; then one short clip from one of the
   frames; then eight stills taken from the clip.
3. Edit `manifest.json`: `slug`, `page_title`, `page_description`, the three
   `lines` (what the assistant says about the character sheet, the frames and
   the moving picture) and `prospect_line` (one sentence for this prospect, on
   the end card).
4. Build: `sh build.sh <slug>`.
5. Check: `python3 -m http.server 8765 --directory web`, open
   `http://localhost:8765/#-b 1001 -d 0 --talkspeed=255` and wait for
   `TEST end card: PASS` in the browser console. Then play it once by hand.
6. Copy `web/` into the site repo as `pitch/<slug>/`, on a branch.

## Rules that do not bend

- The version is about the prospect's world (the kind of picture they make,
  the deadlines they face). It is never made from their property: no real
  companies, logos, films, shows, characters or people.
- No readable text inside any generated image.
