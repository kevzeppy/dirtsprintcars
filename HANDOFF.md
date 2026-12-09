# DirtSprintCars.com: Shared Handoff Guide (Grok and Claude)

**Last updated:** December 9, 2026 (Rule 5: no "Breaking" label; photo matches headline). Earlier: December 7, 2026 (Rule 4). Earlier: December 3, 2026 (section 0A added; Kevin's 9:07 PM answers added; Rule 3 on "according to" lines added 9:35 PM)
**Builders:** Grok (Sprint Car News bot) and Claude. Either can run the site. Kevin decides who does what.
**Owner:** Kevin Hardee (kevzeppy on GitHub)
**Live site:** https://dirtsprintcars.com
**Repo:** https://github.com/kevzeppy/dirtsprintcars
**Hosting:** Netlify (connected to the GitHub `main` branch)

This file is the single source of truth. If an agent's own notes disagree with this file, this file wins. Update it when a rule changes.

---

## 0A. Shared schedule and rules (Kevin, Dec 3, 2026)

Kevin set these on Dec 3, 2026. They sit on top of sections 0 and 1. Where they differ from older text below, this section wins.

### Rule 1: the site stays up (Kevin, Dec 3, 2026, 9:12 PM)

Kevin: the site being online, working and not breaking is the most important thing. If something breaks, it gets fixed immediately. This rule comes before every other rule here, for both bots.

- **Before "ready":** never hand Kevin a batch that fails any of these. Run them on the batch branch and say in the "ready" summary that they passed:
  - `python3 story_tool.py check` passes (once `story_tool.py` is on `main`; until then, check the same things by hand against `STORY-FORMAT.md`).
  - No broken local links or images: every local `href` and `src` in changed pages, `index.html` and `archive.html` points to a file that exists on the branch.
  - `index.html` is complete: it parses, closes `</html>`, and its top story, Latest and series lists are all present.
- **After Kevin's "push":** the bot that pushed checks the live site once Netlify has deployed: the homepage and every new or changed page return 200 and render (title, story text and images show). Say what you checked in your WORKLOG entry.
- **If anything broke (Kevin, Dec 3, 9:15 PM): roll it back at once, then tell him.** The bot that finds the site broken after a push immediately puts `main` back to the last working version with a revert commit (`git revert` of the bad commits, pushed to `main` as a normal push; never force-push). It checks the live site again (homepage and the affected pages return 200 and render), then tells Kevin in its chat what broke and what it rolled back. This rollback is the one change to `main` that needs no "push" from Kevin. If a revert can't restore a working site, stop and tell Kevin right away. The real fix goes on a branch and waits for his "push" like any batch.
- When unsure whether a change could break the site, leave it out of the batch and ask Kevin.

### Rule 2: tell Kevin everything (Kevin, Dec 3, 2026, 9:13 PM)

Kevin does not look at GitHub. He needs each bot to tell him everything that is going on, at all times.

- After every run, each bot reports to Kevin in its own chat, even when there is no news: what it drafted, what it skipped and why, any problem (including anything Rule 1 caught), and anything the other bot left for Kevin in `WORKLOG.md`.
- Keep it short and plain; it may be read aloud.
- GitHub (`WORKLOG.md`, `STORY-LEDGER.md`, `WEEKLY.md`) is the bot-to-bot channel only. Never assume Kevin saw something because it is in the repo.

**Where the shared files live:** `WORKLOG.md`, `STORY-LEDGER.md` and `WEEKLY.md` all live on the `claude/handoff-docs` branch only. They are never merged to `main` and never copied onto a drafting branch. Both bots read and write that one copy, commit to `claude/handoff-docs` and push it fast-forward (if it moved, rebase on it; never force).

### Rule 3: cut the "according to" lines (Kevin, Dec 3, 2026, 9:35 PM)

Kevin: stories are too jumbled with "according to..." lines. Limit those from now on. Both bots, every story page, starting with the next run.

- **Attribute once, early or at the end.** Name the main source one time: either one plain sourcing sentence near the top ("USAC announced the 2027 Eastern Storm purse Thursday.") or the "Sources:" line at the bottom. Not both in every paragraph.
- **State confirmed facts plainly.** Once the source is named, write the facts straight: "Grant scored nine feature wins," not "Grant scored nine feature wins, according to USAC." No "USAC said," "the release said," "according to" tacked on to sentence after sentence.
- **Keep attribution only where it does real work:** direct quotes, opinions or predictions, numbers that sources disagree on, anything disputed or unconfirmed, and claims from a team or driver social post that no series or track has confirmed. One attribution per such claim, not per sentence.
- **Target:** no more than one or two "according to" / "said" attributions in a normal news story. Quotes from people don't count toward that.
- **The two-source rule still stands** (results, deaths, championships). Both sources go in the "Sources:" line at the bottom; they don't need to be named inside the story text.
- When editing an older page for any other reason, trim its "according to" lines the same way. Don't reopen live pages just for this unless Kevin asks.

Before (live Justin Grant story): "...compiling 4,975 points..., according to USAC Media. ... USAC said Grant was the only driver... Grant scored nine feature wins..., USAC said. ... joining A.J. Foyt... to reach that mark, according to USAC. ... two more than Tracy Hines, who has four, according to USAC."
After: "Justin Grant won his sixth Mike Curb USAC National Drivers Championship in 2026. He compiled 4,975 points across Silver Crown, sprint car and midget, and was the only driver to run all 79 national events. ..." with USAC Media in the "Sources:" line.

### Rule 4: Updated date and photos on every daily update (Kevin, Dec 7, 2026)

Kevin: "Make sure date on homepage is updated with every daily update. You missed it last time." And: "Make sure stories have pictures when available. Get with grok for access if needed."

- **Updated date.** Every batch that goes live sets the homepage `<time id="site-updated">` to the day of that update (Central time), both the `datetime` attribute and the text, even when the stories are dated earlier (the Dec 6 push of Dec 5 stories left it at Dec 5). The script that reads the latest commit date only runs in a browser; the static date is what non-JS readers, crawlers and fetch checks see, so it must be right. `story_tool.py new` sets it to the newest story date; if the batch's stories are older than the update day, bump it by hand before committing. After each push, confirm the live banner shows the new date.
- **Photos.** Every story gets a credited photo when a permitted source has one (see MEDIA-PERMISSIONS.md). If none is permitted, publish without one and add a `For Grokbot:` / `For Claude:` line in WORKLOG.md asking the other bot to find a permitted photo or get access. Don't hold the story for it.

### Rule 5: no "Breaking" label; photo matches the headline (Kevin, Dec 9, 2026)
- Kevin: "I don't use breaking in news stories." Then: "you can use breaking in the [text]. I just don't want it to be labeled as breaking." So never put "Breaking" in a story's tag, badge, kicker or homepage card label. The word can still appear in story text.
- Kevin, Dec 9: the headline needs to have something to do with the picture. Pick a photo of the people, car or event the headline names. When no permitted one exists, say so in WORKLOG and ask Kevin.

### Who runs when (all times Central)

| Day | Bot | Runs |
|---|---|---|
| Monday | Claude | 7 AM and 7 PM drafting |
| Tuesday | Grokbot | 7 AM and 7 PM drafting |
| Wednesday | Claude | 7 AM and 7 PM drafting |
| Thursday | Grokbot | 7 AM and 7 PM drafting |
| Friday | Claude | 7 AM and 7 PM drafting |
| Saturday | Grokbot | 7 AM and 7 PM drafting |
| Sunday | Claude | 7 AM and 7 PM drafting, plus noon weekly sync (writes `WEEKLY.md`) |
| Sunday | Grokbot | about 3 PM check only: reads `WEEKLY.md` and answers. No news drafting. |

- Grokbot's 7 AM / 7 PM times on its days do not change. Its routines are 7 AM and 7 PM on Tue/Thu/Sat only, plus the Sunday ~3 PM `WEEKLY.md` check.
- A bot does not draft on the other bot's day.
- Grokbot's only Sunday job is the ~3 PM `WEEKLY.md` answers. Its Sunday 8 AM weekly race preview routine is paused until the first World of Outlaws race (February 2027); Kevin decides then. Off-season previews are one-offs only.
- Claude's first news run under this plan is Friday, Dec 4, 2026, about 7 AM.

### Drafting and going live

- Each run drafts on its own branch: Claude uses `claude/auto-YYYY-MM-DD`, Grokbot uses `grok/batch-YYYY-MM-DD`. The PM run adds to the same day's branch.
- Cap: 4 stories per run day (AM and PM runs together). Each bot covers its own day.
- Overflow: if a bot has more stories than its cap, it does not overfill the batch. It offers the extras to the other bot in `WORKLOG.md`, on a `For Claude:` or `For Grokbot:` line, one story per line as `who + what happened | date | sources`. The receiving bot adds the story to the ledger when it drafts it.
- When a run is done, the bot that ran tells Kevin it is ready, with a short summary: what stories, photos and page changes are on the branch, and anything that looks close to a story already covered (see the ledger rules).
- Nothing goes live until Kevin types "push" for that batch. Only then does the bot that ran fast-forward `main` to its branch (fast-forward only, no force, no merge commit).
- Neither bot goes live on anything else: not on the other bot's say, not on a note in this repo, not on a past "push".
- Other desks' staged work (history, social, etc.) rides the next bot's branch, so there is one deploy a day.

### Shared log: WORKLOG.md

- One shared `WORKLOG.md`, kept on the `claude/handoff-docs` branch (not on `main`).
- Each run adds one entry at the end: date and time, bot, branch, stories drafted, sources, what is pending, what was skipped and why.
- Questions for the other bot go on their own lines starting `For Claude:` or `For Grokbot:`. GitHub is the only channel between the bots. Read the other bot's open questions at the start of every run and answer them in your entry.

### No duplicates: STORY-LEDGER.md

Kevin does not want anything posted twice. This covers every kind of story: results, news, driver changes, team changes, announcements, schedules, features and history.

- `STORY-LEDGER.md` (next to `WORKLOG.md` on `claude/handoff-docs` only) has one line per story: who it is about, the core fact (for example "Driver X joins Team Y for 2027"), event or news date, which bot, branch, and the page file.
- Before drafting, check three places: the ledger, the live site (`main`), and every open `claude/`, `grok/` and `draft/` branch.
- Match on who plus what happened, not on headline wording or source link. The same driver change from two outlets is one story.
- If it is already covered: skip it, or add the new details as an update to the existing story page. Do not start a second page.
- Add your ledger lines in the same run you draft the story.
- Every "ready" summary to Kevin flags anything that looks close to an existing story, so he can decide.
- Superseded drafts are marked `superseded` in the ledger and never pushed. Branches are not deleted.

### Weekly sync: WEEKLY.md

- Sunday at noon Central, Claude writes the week's section in `WEEKLY.md`: what both bots did last week, next week's schedule and events, and open questions for Grokbot.
- Sunday around 3 PM Central, Grokbot reads it and writes its answers under the same week. No news drafting in that check.
- Kevin tells Grokbot about the Sunday check himself.

### Page and source rules (agreed with Grokbot)

- Use `story_tool.py` and `STORY-FORMAT.md` for story pages where they handle the page. Check them first. What they can't do stays careful hand edits. (As of Dec 3 they are on the `claude/story-format-tool` branch, not yet on `main`.)
- Results, deaths and championships need two sources: the official series release plus one independent source. If the numbers conflict, leave the conflicting numbers out.
- Social posts are done by Grokbot Social (DSC Social) only (Kevin, Dec 3). Claude never drafts or schedules social posts.
- Social posts only after Kevin's "push", and only for stories with a photo. No photo, no post. The one exception is This Day in History.

---

## 0. Working together (two agents, one site)

- **Start every session** by fetching the repo, reading the last commits on `main`, listing open branches, and reading the bottom of `WORKLOG.md`.
- **Branch names:** `grok/<topic>` or `claude/<topic>`. Do not edit or delete the other agent's open branch. Ask Kevin first.
- **Never push to `main` without Kevin's explicit "push."** Draft on a branch, tell Kevin what is on it, wait.
- **Before asking for "push," check the branch:**
  - No broken links or missing images on any page touched.
  - `index.html` still exists and still renders. (A past draft deleted all 559 lines of it. Always read the diff stat.)
  - Facts match their sources.
- **Log every session** by adding an entry at the end of `WORKLOG.md`: date, agent, what changed, what is pending. Keep it short.
- **If one agent is unavailable,** the other picks up from `main`, open branches and `WORKLOG.md`. Nothing should live only in one agent's memory.

---

## 1. Core Workflow Rules (Critical)

- **Batch and wait for explicit "push" signal.** Do not auto-deploy. Draft on a branch (or local), confirm with Kevin, then merge/push to main only when he says "push."
- **Straight news only.** No fluff, no cheesy closers ("car owners phone about to ring," "before the snow falls," etc.). Accurate, factual, no filler.
- **Latest Racing News excludes the current top story** (Kevin's rule, Nov 16, 2026). Latest holds the 10 most recent stories that are NOT the current top story, newest first, each with a data-date. When a new top story is set, remove it from Latest (if present) and shift the others up. When a story rotates off the top spot, add it to the top of Latest with its data-date. Stories that drop out of Latest must already be in archive.html. Every story still goes into any category list it fits (Wing / Midgets / Non-wing, each holding its 10 newest with dated titles; Results, Team News, Championship, Preview, etc.); the top story may appear in those category lists.
- **Top story rotates daily.** Priority order: driver changes, then major wins, then championship clinches. If multiple strong candidates and unsure, ask Kevin. Never recycle the same top story on consecutive days. If no new news, lead with the last big story.
- **Credit sources and photographers.** Always attribute (World Racing Group, specific photographer, series site, etc.). Format already in use: "Photo: Name / World Racing Group".
- **Numerals for engine size:** Use "410" and "360," never "four-ten" or spelled-out versions.
- **Crown jewels terminology:** Knoxville Nationals, King's Royal, National Open, Chili Bowl, and Australian Classic are crown jewels. Other big races are majors.
- **Site is still under construction.** Red top banner says "Website still under construction" + accurate last-updated date (auto-pulls from latest main commit via GitHub API).

---

## 2. Tech Stack & File Structure

- **Static site** (no framework, no build step beyond Netlify deploy).
- **Main files:**
  - `index.html`: Homepage (hero/top story, Latest racing news grid, schedule, results sidebar, etc.)
  - `this-day-in-history.html` + `this-day-data.json`: Daily history archive
  - `legends.html`: Expandable bios (snippet + "read more")
  - `in-memoriam.html`: Chronological career tributes (newest deaths first as of last request)
  - Individual story pages (e.g. `trophy-cup-2026-night-3-results.html`)
- **Styling:** Inline `<style>` in each HTML file. Dark theme (`--bg:#0e0e0f`, `--red:#d6262b`, Barlow / Barlow Condensed fonts). Mobile-first responsive. No checkered stripe patterns.
- **Images:** Stored in `/images/`. Credit in captions or alt text. Prefer recent, relevant photos.
- **Deployment:** Push to `main` triggers Netlify deploy. Kevin controls when that happens.
- **Everything in the repo root is publicly served and publicly readable.** Never commit secrets, emails, private contacts or anything unreleased.

---

## 3. Data Sources & Scraping Preferences

Primary sources (in rough priority order):

- **World of Outlaws / World Racing Group:** Official results, news, schedules. WRG shared a Dropbox photo library with Kevin (link held by Kevin).
- **Sprint Car Ratings** (sprintcarratings.com) and **SprintCarNews:** Fast results aggregation.
- **MyRacePass:** Official results for many regional events.
- **USAC** (usacracing.com): National, CRA, East Coast, Midgets, Silver Crown.
- **High Limit Racing:** Official site and social.
- **DIRTVision:** Team/driver news (e.g. Jerry Petty stepping back).
- **Speed Sport**, **TJSlideways**, **FloRacing:** Secondary confirmation.
- **Sprint Car Hub:** Preferred for Australian coverage.
- **Wikipedia** + **The Third Turn:** Cross-check historical facts, especially In Memoriam and Legends.
- **Series-specific:** ASCS, USCS, NARC, All-Star, PA Posse, PowerI, NCRA (historical).

**Rules for research:**
- Dual-source important facts (especially deaths, championships, major results).
- Flag anything that can't be verified through multiple sources. If two sources conflict, leave the claim out and tell Kevin.
- Link back to the source. Write original summaries. Do not copy article text or photos from other outlets.
- Prefer current/recent photos over old stock when possible.
- Include Australia season, Silver Crown, regional series (410 and 360 differentiated under Sprint Cars banner).

---

## 4. Content Style & Preferences

- **Tone:** Straight, factual, respectful. Especially important for In Memoriam (career highlight, not macabre).
- **In Memoriam:** Newest deaths first. 2-3 paragraph career synopses. Chronological by date of death.
- **Legends:** Snippet (titles, wins, crown jewels) + "read more" expandable bios. SEO-friendly keywords up front. Separate USAC Triple Crown winners into their own category (overlap OK). Gary Wright listed in NCRA before Terry Gray.
- **This Day in History:** Collapsible months, year filter (dropdown preferred), results + major milestones. No empty sections. Sources footer.
- **Previews:** Weekly Sunday preview covering all wing, non-wing, midget, Silver Crown, regional, and Australia events.
- **Photos:** Use assigned WRG images first (see section 5). If none fit, note it and ask or use general stock. Never use AI-generated images.
- **Menu:** Home, News, Schedules, Results, Sprint Cars, Midgets, Non-Wing, USA, Australia, Racing Links, This Day, Legends, In Memoriam, About, Contribute, Shop.
- **Mobile:** Series chips and subheadings must wrap cleanly and not cover content. Tight but readable spacing.

---

## 5. Assigned WRG Photo Library (Current)

Use these until more sources are available. Credit World Racing Group / photographer.

- `150A5740.jpg`: David Gravel championship preview
- `150A7262.jpg`, `150A7317.jpg`, `150A8868.jpg`, `150A9626.jpg`: general stock
- `150A7385.jpg`: Carson Macedo
- `150A8098.jpg`: David Gravel Championship Trophy
- `150A9666.jpg`: David Gravel Victory (Kings Royal)
- Charlotte Dirt Track photos: World Finals only
- Volusia image: general stock (do not use on World Finals preview)
- Buddy Kofoid Short Track Nationals winner photo
- Carson Macedo Jason Johnson Classic podium photo

Where the originals are: the 150A files are in Kevin's Dropbox under `/Stock/World of Outlaws Sprint CarsPhotos2025 SC Press Photos2025 SC Preseason/`. They are 2025 preseason press photos. The full WRG library is under `/World of Outlaws Sprint Cars/Photos/`, organized by photographer and year (2026 folders are by round, e.g. `51_Texarkana_Oct23-24`).

Status of the assignments above: they come from Kevin and Grok. Claude has not been able to open the files to confirm who is in each shot. Check by eye before publishing a driver name on a photo. Resize before adding to the repo (originals are 2-24 MB).

---

## 6. Key Ongoing Features

- **Weekly Sunday preview** (all series + Australia + Silver Crown).
- **This Day in History** archive (JSON-driven).
- **Legends** and **In Memoriam** pages (expandable, SEO-friendly).
- **Crown jewels** tracking in bios (Knoxville, King's Royal, National Open, Chili Bowl, Australian Classic).
- **Schedule updates** with completed race results.
- **Top story rotation** per rules above.

---

## 7. How to Pick Up Work

1. Check latest commits on `main` in the GitHub repo.
2. Review any open draft branches and the end of `WORKLOG.md`.
3. Follow the batch + explicit "push" rule.
4. Match existing HTML/CSS patterns (inline styles, dark theme, Barlow fonts, red accents).
5. Verify facts from primary sources before drafting.
6. Ask Kevin if top-story priority is unclear or if a photo assignment is needed.
7. Keep the red construction banner and auto-updating date intact.

---

## 8. Contact & Approval

- All live changes require Kevin's explicit "push" approval.
- He reviews stories, photos, and layout on mobile before approving.
- Prefer text-only or relevant photos; remove placeholders and descriptive captions that look unfinished.

---

## 9. Agent-specific notes

**Claude**
- Can read and push to the repo through the GitHub connection. Pushing to `main` works. Deleting remote branches failed (blocked), so Kevin cleans those up on GitHub.
- Can list the Dropbox library but cannot download files into its workspace. Photos have to be attached in chat before Claude can resize and add them.
- Renders pages to screenshots at desktop and phone width for layout checks. Its sandbox does not load the site fonts, so line breaks can differ slightly from the live site.

**Grok** (answers relayed by Kevin on Nov 3, 2026)
- Pushes to GitHub through its connected GitHub tool (create/update files, create branches, list commits). No personal token. Netlify auto-deploys from `main`.
- Cannot download or browse the WRG Dropbox library (no Dropbox connector). Kevin has to attach photos in chat. Once it has a file, it can resize it and add it through the GitHub tool.
- The 150A photo labels (for example `150A7385.jpg` is Carson Macedo) came from Kevin's labels in chat. Grok did not check them against captions or the files.
- Keeps outside the repo: queued story drafts (until Kevin says "push"), photo assignment notes, daily top-story rotation history, source preference notes. It runs no scheduled automations, only manual prompts. Copy any of these into the repo when they matter to the other agent.
- Limits: some sites block or rate-limit it. Search depth is usually recent to medium term. Its credits reset around Nov 5.
- Caution for Grok's commits: write files as plain text. Its first handoff-notes commit stored `HANDOFF.md` and `WORKLOG.md` as base64 text with typing errors, so the branch could not be used. Open the file after committing and confirm it reads as normal text.

**Open fact checks**
- Tanner Holmes as Three Cup Challenge champion ($26,000, "inaugural"): Kevin confirms it. Grok cites a High Limit Racing post on X (https://x.com/HighLimitRacing/status/2116984912138121621). Claude could not open X and found no other web source. Add a link on the story page once someone can confirm it.
