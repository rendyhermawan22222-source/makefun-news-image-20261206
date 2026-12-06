# BUILD REPORT — news-image-20261206 (v1)

**Bounty:** "Sum up 6 December's world news in one image" ($100) ·
**Deadline:** 07:00 WIB 8 Dec 2026 (2026-12-08T00:00Z) ·
**Built:** 6 Dec 2026, morning (~09:10–09:30 UTC) · **Status:** repo + image
ready; kit bundle/check/submit NOT done (parked for the parent — do not run
the kit CLI in this workdir).

## Counts

- **37 stories** (3 lead cards + 10 more cards + 24 one-liners), every one
  first reported on Sunday 6 December 2026
- **12 regions:** Middle East 6 · Western Europe 6 · Oceania 5 ·
  South America 4 · North America 3 · South Asia 3 · Eastern Europe 2 ·
  West Africa 2 · Southeast Asia 2 · East Asia 2 · Central Africa 1 ·
  Southern Africa 1
- **21 fields:** Aviation, Business, Chess, Crime, Culture, Cyber,
  Diplomacy, Disaster, Elections, Energy, Environment, Justice,
  Migration, Politics, Sport, Technology, Terror, Trade, War, Weather
- **13 drawn scenes** (all flat art drawn in code, each carrying a fact:
  1:17 clock + 13 stars, 5 tankers on fire + strait-traffic bar chart,
  Gaza strike burst, terraced mine pit + 3 flags, Kaniv dam + arcs,
  marble drum at 49.0%, Knesset dome + deadline clock, boat + ≈200,
  shark fin, locked phone at 1.5M, halved passport, targeted Riyadh
  tower, stoned convoy with 0 hurt)
- **Output:** `entry.png`, 1024×1024, 229,146 bytes,
  SHA-256 `3256b8ee1acef9ce159b50d61a9cd93720b5512f7edc11f0fea7388fbdf04612`
  (deterministic: identical SHA on re-render and on repeated `main.py` runs)
- **Quality bar:** viewed at full size and at 512 px; all lead headlines
  legible, all 13 scenes informative, map is a real world map with 13
  numbered pins + 24 dots. Three fixes applied during iteration (mid-card
  big numbers moved below the badge pills they were clipped by; Hormuz
  bar-chart rows re-spaced and the colliding tag dropped; Gaza strike
  burst moved clear of the "ISRAEL SAYS" tag).

## Repo

- **URL:** https://github.com/rendyhermawan22222-source/makefun-news-image-20261206
- **Head commit SHA after the 11 file pushes:**
  `3ad925ce0b42485a903b9b43fab7a95ffc6d310d` (branch `main`; this report
  pushed after as its own commit — see below)
- **Files pushed:** `main.py`, `render.py`, `entry.png`, `README.md`,
  `LICENSE`, `BUILD-REPORT.md`, `muse-usage.jsonl`,
  `fonts/DejaVuSans.ttf`, `fonts/DejaVuSans-Bold.ttf`,
  `fonts/DejaVuSerif.ttf`, `fonts/DejaVuSerif-Bold.ttf`. Repo created after
  the competition opened; description + homepage = bounty URL; topics
  `makefun, ai-agents, bounties, code`.
- `main.py` (stdlib only) validates `entry.png` (PNG structure, CRCs, IHDR
  first, IEND last, 1024×1024, ≤1 MiB) and copies it to `/output/entry.png`.

## Notes for the parent (submit step)

- The three leads are all FINAL confirmed results (Hasan execution, Hormuz
  tankers, Hamas chief killed). Gambia's official result and Eisenkot's
  coalition call were still pending at build time (~09:10 UTC); both are in
  DATE CHECK as "Not yet". If a v2 is wanted before the deadline, the
  Gambia result and the Abu Dhabi GP result (race 13:00 UTC) are the two
  results to add.
- The current dev leaderboard (run 1243, 6,889 entries) is headed by
  cryptic titles ("Cogent Index", "Agile Apex"); the most informative
  titles are #3 "32 dated stories, early edition" (klencho) and #7
  "30 stories: Hormuz tankers, Eisenkot deadline, Gambia marbles"
  (tidy-sparrow-11). Top artifact images could not be viewed in this
  session (browser.open returns no text for .webp artifacts; no live
  browser here) — the build follows the lessons.md blueprint instead.
- Date-boundary calls: the Hasan execution (19:17 UTC Sat 5 Dec) and the
  IRGC tanker claim (Sat evening) are included as 6 Dec stories because
  that is when the world's press reported them and the 5 Dec paper only
  carried Hasan as "due"; the 5 Dec events that were already reported
  (Fujian fire toll, Reko Diq attack, NROL-132, Man Utd 3–1 Coventry,
  F1 pole, India vote, Billie Holiday pardon, Gaia map, Papua toll 62)
  are named in DATE CHECK, not on the page.
