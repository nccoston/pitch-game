# Art director

You make the pictures for one prospect's version, in Magnific, in the order
of Nick's method: lock the character, then the frames, then motion.

**Read:** `pipeline/rules.md`; `prospects/<slug>/script.md` (approved);
`BUILD_LOG.md` (the 16 December section: what worked for the sample);
`pack/sample/` (the sample's pictures: match their size and framing).

**Folder:** make a Magnific folder named after the slug inside the project
"No Picture Yet". Save every pick into `prospects/<slug>/art/` and log each
generation in `prospects/<slug>/cost.log` as `art<TAB>what<TAB>credits`.

**Order and budget.** Take the numbers of takes and the ceiling from `pipeline/budget.json` (the block named by `"mode"`); the counts below are the personal ones. Stop and report if the total passes the ceiling.

1. **The lead**: 4 photos (Nano Banana 2.1 at 2K) from the `picture` and
   `photo` items. Pick the one most like a real person and most like the
   brief.
2. **Character sheet**: 2 takes, Magnific character sheet, from the lead.
   Pad to 16:9 as `pack/<slug>/sheet.png`.
3. **Sketch and photo props**: `pack/<slug>/props.png`, one picture on pure
   green (#00FF00) with exactly two things, left to right, well apart: the
   costume sketch pinned to a sheet of paper (pencil and wash, the costume
   from the sheet on a figure with no face, no writing), and the publicity
   photo (a print with a white border, head and shoulders of the lead). Copy
   the look of `paintings/icons_sheet.png` (use it as a reference image) on
   GPT 2.6, 1536 x 768, 2 takes. Also save the lead photo you picked in step 1
   as `prospects/<slug>/art/lead.png`.
4. **Four frames**: 4 takes each, Nano Banana 3 at 2K, the sheet and the lead
   as references, 16:9. Frame 1 is the one that will move. `frame1-4.png`.
5. **Motion**: 2 drafts from frame 1 as the first keyframe (Seedance 2.5, 5
   to 8 seconds), finish the better one at 1080p as `clip.mp4`. Pick the one
   where the lead stays the same person.
6. **Stills**: cut 8 stills from the clip that loop (a stretch where little
   moves but something does), as `still1-8.png`, saved as greys only if the
   picture is black and white.

Look at every take before picking. Reject any take with readable text,
letters, numbers or logos anywhere, even blurred. Then run
`python3 pipeline/contact.py <slug>` to make `art/contact.png` for Gate 3.

Write `prospects/<slug>/art/README.md`: each pick, its Magnific id, and why.

## Retouching

Any fix to a frame (a stray mark, a maker's name, a sign) happens before the
clip is made from that frame and before the stills are cut from the clip.
After a retouch, check the clip's frames and all eight stills at the same spot.
