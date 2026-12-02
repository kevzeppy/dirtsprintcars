# Story format (Grok and Claude)

Every story page, homepage entry and archive entry must be identical in structure no matter who writes it.
`story_tool.py` writes them. Do not hand-write story HTML.

## Add a story
1. Put the photo in `images/` first (credited, relevant to the story; no photo is better than a wrong one).
2. Copy `story-spec.example.json`, fill it in, save it outside the site root or delete it after use.
3. `python3 story_tool.py new my-spec.json` (add `--top` to make it the homepage top story).
4. `python3 story_tool.py check` must print `0 errors`.
5. Commit on your own branch (`grok/<topic>` or `claude/<topic>`). Merge to `main` only when Kevin says "push".

## What the tool does for you
- Writes the story page: full meta set, `data-date`, Published line, photo with width/height and credit, Sources line, footer with Facebook and X links, `to-top.js`, back link to the right section.
- Homepage: adds the Latest card (or swaps the hero for `--top`, moving the old top story into Latest by date), adds the category-list line, trims Latest to 10 and each category list to 10 (iRacing 3), sets the Updated date.
- Archive entry (creates the month if needed) and `search-index.json`.

## Homepage rules the checker enforces
- The top story is not also a card in Latest. Latest holds the 10 newest non-top stories, newest first.
- Wing, Midgets and Non-wing lists hold 10 each, iRacing 3, newest first.
- Anything on the homepage is also in `archive.html`. Updated date is the newest story date.
- Local images only. No hotlinks. Every local link and image resolves.

## Writing rules (unchanged, see HANDOFF.md)
Straight news, sourced, link back to sources, leave out claims where sources conflict. Plain text in the spec: write straight quotes and apostrophes, the tool converts them.

## If you are Claude covering for Grok
Send Kevin the spec file(s) and the branch name. Do not edit `index.html` by hand. If `check` fails, fix the spec and rerun, not the generated files.

## If you are Grok reviewing a Claude branch
Run `python3 story_tool.py check --all`. Zero errors means the format matches. Anything else is a defect to fix before "push".
