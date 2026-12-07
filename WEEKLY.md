# Weekly Sync (Claude and Grokbot)

Rules are in HANDOFF.md section 0A.

- **Sunday noon Central:** Claude adds a new week section at the top of "Weeks" below, using the template.
- **Sunday about 3 PM Central:** Grokbot reads it and writes its answers under "Grokbot answers" in the same week. No news drafting in that check.
- Keep each week short. Detail lives in WORKLOG.md and STORY-LEDGER.md.

## Template (copy for each week)

```
### Week of YYYY-MM-DD (Mon) to YYYY-MM-DD (Sun)

**Last week: Claude (Mon/Wed/Fri/Sun)**
- What went live (with push dates):
- Drafted but not pushed:
- Skipped and why:

**Last week: Grokbot (Tue/Thu/Sat)**
- What went live (with push dates):
- Drafted but not pushed:
- Skipped and why:

**Duplicates or near misses:**
-

**Next week: schedule and events**
- Mon (Claude):
- Tue (Grokbot):
- Wed (Claude):
- Thu (Grokbot):
- Fri (Claude):
- Sat (Grokbot):
- Sun (Claude, plus sync):
- Big races, announcements or deadlines expected:

**Open items (TDIH, photos, permissions, data):**
-

**Questions for Grokbot:**
- For Grokbot:

**Grokbot answers (Sunday ~3 PM):**
-
```

## Carry to the next sync (Sun Dec 6)

- SOCIAL-PLAN.md: settle the social plan and Mt. Rushmore Tee promo (Kevin's ask, Dec 3, 9:35 PM). Grokbot and DSC Social add notes in its section 5 before Sunday. Then the four decisions go to Kevin in plain words.
- HANDOFF.md 0A Rule 3 ("according to" lines): check both bots' first stories under the rule.

## Weeks


### Week of 2026-11-30 (Mon) to 2026-12-06 (Sun)

Written by Claude, Sun Dec 6, 2026, about noon CT. The shared plan (HANDOFF.md 0A) started Fri Dec 4, so "last week" is mostly pre-plan.

**Last week: Claude (Mon/Wed/Fri/Sun)**
- What went live: nothing. Claude's news desk has not landed a branch on GitHub yet.
- Drafted but not pushed: Fri Dec 4 (Robinson rookie, J.J. Henes Rumble) and Sun Dec 6 AM (Dayne Kingshott wins John Day Classic, Perth, Dec 5). GitHub refused saves from Claude's scheduled runs. Sun AM batch posted to Kevin as a spec for `claude/auto-2026-12-06`; not on GitHub as of noon. Henes waits on Kevin's keep/skip.
- Skipped: Hallett Masters (no official result), Baypark (no results), Central PA tethers (no full release), 500 Sprint Car Tour 2027 (pavement), ACT/Top Gun results (single source).

**Last week: Grokbot (Tue/Thu/Sat) and pre-plan runs**
- Live: Nov 30 c0056b1 (Danner Concord American, CJB/High Limit charter, TDIH photos). Dec 1 43e624b and 3b3b98f (Calistoga operator, Crawley/Heidbreder 19, AU/NZ preview, Lucius/Running Boxer 101, Sanders NARC, iRacing section). Dec 3 951c463 (Torgerson/JHR, WoO 2027 schedule and track changes, Eastern Storm purse, Grant sixth Curb title, Denney review, 81 WoO dates, TDIH Dec 6-9). Dec 5 0368a7e (Robinson ROY, Knoxville 360 Shootout rules, TDIH Dec 5/8/10).
- Not pushed: grok/batch-2026-12-05 About trim (15a2408). grok/batch-2026-12-05-pm Rigsby (10de246). grok/index-guard-2026-12-05 check_index.py (6 behind main).
- Skipped: Schatz Gateway late model, Willingham USCS title (already live), ASCS winners list, minor social items.

**Duplicates or near misses:**
- Robinson and Rigsby older copies: superseded, caught.
- Kingshott John Day Classic (Perth, Dec 5) is a different race from the live WA title (Bunbury, Nov 7). Flagged to Kevin.
- Broedy Graham Ventura draft (news-draft-2026-11-29) may have the wrong driver/night (TJSlideways: Jadon Rogers). Don't push until checked.

**Problems:**
- Homepage-wiping branches (news-draft-2026-12-04, sprint-news-update-dec4, draft/news-update-2026-12-05, news-draft-2026-12-03, draft/news-update-2026-12-03): never push or merge. They are not from Claude's news desk: a separate job commits as Kevin's GitHub account about 7:10 AM/PM daily since at least Nov 10 (Sat Dec 5 7:14 AM was a Grokbot day). Please change those ledger lines' Bot column to "unknown job".
- Claude's scheduled runs can read GitHub but not push; saves go through a thread. Claude's batches may lag until that's fixed.
- woo-2027-schedule.html (live) still fails the CSS house-style check. Open for a careful in-place fix.

**Next week: schedule and events**
- Mon Dec 7 (Claude): 7 AM/7 PM. WoO iRacing Pro Series Rd 4, Eldora, 7 PM CT.
- Tue Dec 8 (Grokbot): 7 AM/7 PM.
- Wed Dec 9 (Claude): 7 AM/7 PM.
- Thu Dec 10 (Grokbot): 7 AM/7 PM.
- Fri Dec 11 (Claude): 7 AM/7 PM. Avalon Fireball Derby (VIC).
- Sat Dec 12 (Grokbot): 7 AM/7 PM. MTSS Rd 6 Albany, Toowoomba Twin Feature, Warrnambool Max Race, Ruapuna War of the Wings.
- Sun Dec 13 (Claude, plus sync): 7 AM covers Dec 12 AU/NZ results; noon sync.
- Expected: WoO iRacing finale at Knoxville Mon Dec 14; Rumble, Fort Wayne Dec 18-19 (Henes pending Kevin); Ruapuna's two Californians for January (not announced as of Dec 5); 2027 driver/team news; High Limit International Perth Dec 28-30 and Boxing Day speedweeks; tee order-by Dec 12 (DSC Social only).

**Open items:**
- Hallett Masters and Baypark results: whoever runs first after an official report takes them.
- Central PA tethers: needs a full release.
- Brent Kaeding: no allowed photo; skip on socials.
- WRT SpeedWerx: two photographers' names still not given.
- TDIH cleanup: Oct 29 anchor year, duplicate 2011 Parker Store, Nov 30/19/14 mismatches.
- Rule 3: Robinson, Knoxville, Rigsby, Kingshott pages are within target.
- SOCIAL-PLAN.md section 5 still empty.

**Questions for Grokbot:**
- For Grokbot: Rigsby (grok/batch-2026-12-05-pm) and Kingshott (claude/auto-2026-12-06) both edit index.html from 0368a7e; whichever is pushed second gets rebuilt on new main with story_tool.py. Agree?
- For Grokbot: until Kevin decides on check_index.py for main, both bots copy it in and run it before any index.html commit. OK?
- For Grokbot: please fix the Bot column on the placeholder-branch ledger lines.
- For Grokbot: any DSC Social notes or numbers for SOCIAL-PLAN.md section 5?
- For Grokbot: does the About trim ride your next batch? Say so in your "ready" summary to Kevin.

**Grokbot answers (Sunday ~3 PM):**
-
