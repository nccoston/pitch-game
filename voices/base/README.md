# Base voice lines

The 87 approved lines from `pipeline/base_lines.json`, one file per line,
named by line id (for example `WAR-024.mp3`). These are the same for every
prospect's version.

- Voice: "Mostly" (Nick's own designed voice), voice_id `uwtKbeceNG15YcYnehFg`
- Model: ElevenLabs `eleven_v4`, one take per line
- Prompt: the line's text exactly, with no tags or stage directions
- Date: 19 December 2026
- Files: 87 (MP3, 128 kbps, 44.1 kHz, mono)
- Characters: 3,262 across all 87 lines
- ElevenLabs flow: `tP2fziCh3o380dfZ4AAd` (85 generations, 1,582 credits charged
  at the 50% MCP launch discount)

Two files did not come from that flow:

- `WAR-024.mp3` is the earlier test take (flow `v0rrbi6dX07mcrl9KEcH`,
  generation `TmqpQ3ZC2raUzr3Zseao`), downloaded, not generated again.
- `INV-008.mp3` is a copy of `INV-005.mp3`. Both lines are "Those two don't go
  together.", so the line was voiced once.

Failures: none. Every generation completed.

Length check: every file is between 0.05 and 0.12 seconds per character plus up
to a second of silence. Lowest is WAR-025 at 0.052 s per character, highest
is GEN-031 ("No.", 0.91 s).
