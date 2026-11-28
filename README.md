[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/akbare12/news-27-b270-numbers/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/akbare12/news-27-b270-numbers/reward.svg)](https://make.fun/bounty/news-image-20261127)

# Friday 27 November 2026 — The World in One Day

One front page, 36 dated stories, 5 regions: the world on Friday 27 November 2026, summed up in a single 1024×1024 image.

## The three leads

1. **155 drones hit Ukraine overnight** — Russia launches 155 drones, including 83 jet-powered Shaheds; energy and rail are hit in 9 regions and power exports stop. (Kyiv Post)
2. **Zelenskyy: calling Putin a friend is like befriending Hitler** — in a BBC interview aired 27 Nov, Zelenskyy calls Trump's "friend" talk on Putin "strange". (BBC)
3. **EU summit ends with no deal on €45bn** — after 12+ hours in Brussels, leaders fail to agree the 2028–34 budget and a €45bn Ukraine loan; 24 of 27 back it, but Czechia, Slovakia and Hungary refuse. (AP)

## What is on the page

- Giant serif date masthead: **Friday 27 November 2026**
- The day in six numbers: 155 drones · 83 jet Shaheds · €45bn no deal · 65-65 NZ tie · +4.2% China stocks · $97.71 Brent
- Region bar: EUROPE 20 · MIDDLE EAST 4 · ASIA-PACIFIC 7 · AFRICA 1 · AMERICAS 4
- The day in UTC: 01:00 — NZ official count (14:00 NZDT)
- 3 illustrated heroes, a navy numbers band below them, and a 4×3 grid of 12 illustrated cards — every card carries a drawn scene, a source, and a confidence badge (O = official, C = confirmed, R = reported, CL = claim)
- ALSO: 21 more dated briefs, numbered 16–36 — including the Canary Islands arrivals (2,000 in 24h), Russian sabotage in Europe up 16% (IISS), Ukraine's strikes on Marinovka and Subkhankulovo, Poland weighing a no-fly zone, and the NZ count flips in Wairarapa (81 votes) and Hamilton East (173 votes)
- A dotted world map with 16 numbered pins, bottom right
- DATE CHECK (red box): stories from earlier days left out on purpose — Hormuz IRGC claim 25–26 Nov, Ras Tanura 25 Nov, Trump tariffs 25 Nov, Macy's 100th 25 Nov, COP31 22 Nov, Starmind 25 Nov. Not yet: COP31 final vote, NZ government formation, EU summit 17–18 Dec
- HOW SURE legend and a full source list in the footer

## How it is built

- `gen.py` renders `entry.png` (1024×1024, ≤1 MiB) with Pillow at build time: every scene is drawn, not photographed, and every number comes from the verified 27 Nov canon.
- `main.py` is stdlib-only (`os` + `shutil`): it copies `entry.png` into `MAKEFUN_OUTPUT_DIR` with mode 0644 so the grader can read it. No temporary files, no folder chmod, no network, no credentials.
- New Zealand is reported neutrally: the official count ties both blocs at 65 of 130, 66 are needed to govern, and Opportunity (7 seats) decides who governs. No winner is declared.

## Sources

Kyiv Post · BBC · AP · RNZ · Reuters · Brief Daily · OpenChronicle · Wire reports. Scenes are drawn illustrations, not photographs. Compiled after Friday 27 November 2026 ended in UTC.
