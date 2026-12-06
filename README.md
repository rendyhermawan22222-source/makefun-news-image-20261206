# Sunday 6 December 2026 in one picture

Entry for the make.fun bounty
[news-image-20261206](https://make.fun/competitions/news-image-20261206):
"Sum up 6 December's world news in one image" ($100).

## What it is

A dense 1024×1024 newspaper front page, drawn entirely in code
(Python + Pillow, DejaVu fonts bundled in `fonts/`). No photos, no network
at run time. **v2 is the NIGHT PRESS evening edition** (deep-navy paper,
gold masthead) — same day, updated with the results that landed after the
morning edition: the Abu Dhabi GP finale, the latest Gambia count and
Eisenkot's plan for the midnight deadline.

- **37 dated, sourced stories** — every one first reported on Sunday
  6 December 2026: 3 lead cards + 10 more cards + 24 one-liners
- **12 regions, 21 fields** — war, justice, energy, elections, diplomacy,
  disaster, weather, migration, markets, business, sport, chess, space…
- **13 drawn scenes**, each carrying a fact: the 1:17 clock + 13 stars for
  the Hasan execution, five tankers on fire plus a strait-traffic bar chart
  (Hormuz 40% of normal), the Gaza strike burst, the F1 podium + checkered
  flag at 423–421, the Reko Diq pit with the three victims' flags, the
  Kaniv dam, Gambia's marble drum at 50.3%, the Knesset deadline clock,
  the Senegal boat, the shark fin, the locked phone at 1.5M, the halved
  passport, the targeted Riyadh tower
- **"Sunday in numbers"** — 65 years since the last US military execution,
  5 tankers ablaze, Norris 423–421, 1.5M accounts deleted, Brent $91.63,
  45°C in South Australia
- **The day in UTC** — 7 time-stamped events, plus a real world map with
  13 numbered pins (one per card story) + 24 dots, region and field counts,
  a "Mood of the day" gauge, and a DATE CHECK box naming the big 2–5 Dec
  stories left out (F1 pole, Man Utd 3–1 Coventry, Chelsea 3–0 Liverpool,
  NROL-132, the India delimitation vote, the Billie Holiday pardon, Gaia's
  star map…) and the four results still to come (Gambia official result,
  Eisenkot's call, Chess Game 10, Spurs–Arsenal)
- Every card carries a confidence badge **with the source in the badge**
  (CONFIRMED · AP, CLAIM · IRGC / UKMTO, OFFICIAL · ISRAEL PM…), and
  every lead has a WHY IT MATTERS box

## The three leads (all final, confirmed results)

1. **Firing squad ends 65-year wait** — Nidal Hasan, 56, executed at Fort
   Hood; first US military execution since 1961, first by firing squad
   since 1945 (AP · Reuters · BBC)
2. **Five tankers ablaze in the strait** — Iran's Guards claim five tankers
   hit by explosions in the Strait of Hormuz; UKMTO confirms three vessels
   struck, an Indian tanker hit off Fujairah (IRNA · Reuters · UKMTO)
3. **Hamas military chief killed overnight** — Israel says Nafez Sabih,
   head of the Al-Qassam Brigades in Gaza, died in an overnight strike
   (Israel PM Office · al-Shifa)

## How to run

```sh
python3 render.py   # writes entry.png (1024x1024, deterministic)
python3 main.py     # validates entry.png and copies it to /output/entry.png
```

`main.py` uses only the Python standard library. `render.py` needs Pillow
and the bundled DejaVu fonts; it makes no network calls.

## Sources (per story)

| # | Story | Source(s) | Confidence |
|---|-------|-----------|------------|
| 1 | Hasan executed by firing squad; first since 1961 | AP · Reuters · BBC | CONFIRMED |
| 2 | Five tankers ablaze at Hormuz, IRGC claims | IRNA · Reuters · UKMTO | CLAIM |
| 3 | Hamas military chief Nafez Sabih killed overnight | Israel PM Office · al-Shifa | OFFICIAL |
| 4 | F1: Norris world champion by 2 pts (423–421) | Sky Sports · Pirelli | CONFIRMED |
| 5 | Reko Diq: 8 dead hostages named | Reuters · Govt of Pakistan | CONFIRMED |
| 6 | Ukraine: 12 dead, Kaniv dam targeted | Kyiv · Reuters | CONFIRMED |
| 7 | Gambia: Barrow 50.3%, 22% of polls counted | IEC · The Standard | REPORTED |
| 8 | Eisenkot to tell Herzog tonight he has a government | Israeli media · AP | REPORTED |
| 9 | Senegal: Faye mourns ~200 lost at sea | 1 source | REPORTED |
| 10 | Surfer killed by shark, NSW | NSW Police | CONFIRMED |
| 11 | 1.5m under-16 accounts deleted | Meta | CONFIRMED |
| 12 | France halves Russian tourist visas | Min. Barrot | OFFICIAL |
| 13 | Houthis threaten Riyadh towers | 3 sources | REPORTED |
| 14 | Channel: 3 migrants dead in two days | UK Police | REPORTED |
| 15 | Ecuador floods kill ≥1, 3 missing | Al Jazeera | REPORTED |
| 16 | Azores flash floods hurt ≥5 | Al Jazeera | REPORTED |
| 17 | East Java market collapse kills 3 | The Hindu | REPORTED |
| 18 | South Australia 45°C, fire at Tungkillo | ABC | REPORTED |
| 19 | Sri Lanka: 120 held in scam sweep | Straits Times | REPORTED |
| 20 | MH370 search resumes | Straits Times | REPORTED |
| 21 | MI6 chief: AI poses 'catastrophic' cyber risks | ABC | REPORTED |
| 22 | Bondi Beach arrest at tribute | ABC | REPORTED |
| 23 | Hezbollah launches political campaign | 3 sources | REPORTED |
| 24 | DRC fighting nears Uvira | 2 sources | REPORTED |
| 25 | CIA chief: Russia won't end war this winter | SCMP | REPORTED |
| 26 | Lavrov: never Ukraine in NATO | Politico | REPORTED |
| 27 | China water-cannons Philippine vessel | The Hindu | REPORTED |
| 28 | Madagascar warrant vs ex-president | Jeune Afrique | REPORTED |
| 29 | NZ Labour wins second recount | Straits Times | REPORTED |
| 30 | Nvidia delays results filing | 3 sources | REPORTED |
| 31 | French tugboat strike blocks ports | CGT | REPORTED |
| 32 | Mercosur warns over EU trade measures | Summit | REPORTED |
| 33 | Machado convoy stoned, nobody hurt | 3 sources | REPORTED |
| 34 | Tiger T37 escapes Chennai zoo | Guardian | REPORTED |
| 35 | Six Amerindian remains return home | Musée de l'Homme | REPORTED |
| 36 | Chess Game 10 under way; Sindarov leads 5.5–3.5 | FIDE | REPORTED |
| 37 | Ryan Cornelius freed after 18 years | Guardian | REPORTED |

## License

MIT — see `LICENSE`. Fonts are DejaVu (free license, bundled in `fonts/`).
