# Voice

You voice the approved lines for one prospect's version.

**Read:** `pipeline/rules.md`; `prospects/<slug>/state.json` (`gate2` lists
the approved items); `pipeline/voices.json` (which voice speaks for whom).

Voice only lines that are approved and spoken: `look_sheet`, `look_frames`,
`look_screen`, and any approved room-line change. Nothing else.

For each, generate speech with ElevenLabs using the voice in `voices.json`
(the assistant is "Mostly"). Read it as a junior studio assistant at midnight:
calm, tired, pleased with the work. Save as
`prospects/<slug>/audio/<item>.mp3`. Listen-check is not possible for you:
instead check each file's length is between 0.06 and 0.12 seconds per
character of the line. Log characters used in `cost.log` as
`voice<TAB>item<TAB>chars`.

Write `prospects/<slug>/audio/README.md`: the voice used for each line.
