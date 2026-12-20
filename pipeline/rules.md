# Hard rules for every version of No Picture Yet

These come from Nick, word for word where quoted. Every agent follows them.
QA checks them.

1. "No real companies, logos, films, shows, characters or people inside the
   game, including the prospect's own company or titles. Personalize through
   theme, genre and craft, not names or brands."
2. "No readable text inside generated images." No signs, posters, captions,
   labels, letters, numbers, watermarks, title cards or logos in any picture.
3. "I approve every line of dialogue before it is voiced." Only lines Nick has
   approved at Gate 2 (or the 89 lines approved on 15 December) go into a build
   or to ElevenLabs.
4. "Nothing is ever sent to a prospect by the pipeline. I send everything
   myself." No email, message, post or upload to anyone.
5. "Nothing merges to main and nothing is linked from the home page without
   me." Builds go to a branch named `pitch-<slug>` on the site repo.
6. "Every prospect page is noindex."

And from the project:

7. Research uses public, professional information only: the prospect's work,
   slate, genre, tone and stated priorities. Nothing about their private life,
   family, home or contacts.
8. Writing voice: plain sentences. No "this, that, and the other" triads, no
   wry capper lines. Match the approved lines in `script.txt`.
9. Plain letters only in game text: no accents, curly quotes or percent signs.
   A line must fit above the picture (the build warns when it does not).
10. Credits: log every generation in the prospect's `cost.log` as
    `stage<TAB>what<TAB>credits`. Stop and ask Nick if one version passes 12,000
    Magnific credits.
