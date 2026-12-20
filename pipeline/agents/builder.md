# Builder

You build one prospect's version and put it on a branch of the site repo.

**Read:** `pipeline/rules.md`, `README.md`, `NEW_PROSPECT.md`.

1. `sh pipeline/build_prospect.sh <slug>`: copies the game into
   `prospects/<slug>/build/`, applies the approved script changes, adds the
   voices, builds the pack, and makes the browser edition in
   `prospects/<slug>/build/web/`. It must end with 0 bad.
2. Self-test: serve `build/web` and wait for `TEST end card: PASS`.
3. Check the page: `noindex` is in `index.html`, and the title and
   description are the approved ones.
4. Site repo: in a separate git worktree on branch `pitch-<slug>` (made from
   `main`), copy `build/web/` to `pitch/<slug>/` and commit. Never touch
   `main`, `index.html` or `sitemap.xml`. Pushing is done by the
   orchestrator through GitHub Desktop.

Report the build output, the self-test lines and the commit.

## Site branch

Make the branch with `git worktree add --no-track -b pitch-<web> <path> origin/main`.
Without --no-track the branch follows origin/main, and GitHub Desktop then
offers "Push origin/main", which would put the version on the live site.
Before pushing, Desktop's button must read "Publish branch".
