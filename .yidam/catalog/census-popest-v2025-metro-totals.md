---
name: census-popest-v2025-metro-totals
description: US Census Bureau, Population Estimates Vintage 2025 — resident population and the components of change (births, deaths, international and domestic migration) for metropolitan and micropolitan statistical areas, July 1, 2020 to July 1, 2025, with the release of March 26, 2026.
type: dataset
obtained: true
ttl_days: 365
location:
  - kind: url
    value: https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/metro/totals/cbsa-est2025-alldata.csv
    description: the all-data file for CBSAs, Vintage 2025
  - kind: url
    value: https://www.census.gov/newsroom/press-releases/2026/2025-popest-metro-micro-counties.html
    description: the press release of March 26, 2026, with its ranked tables
artifacts:
  - sha256: bf6fad83753456413d047d1acebeb434bd067eba9d6d0be62b3f737ad1301852
    bytes: 827252
    media_type: text/csv
    retrieved: 2026-11-11
    from: 0
  - sha256: 6cdd663a0350e7e7102c20ae36638cdf277fc1dd32ff9648c444413204eaf0f1
    bytes: 414349
    media_type: text/html
    retrieved: 2026-11-11
    from: 1
---

# Census Population Estimates, Vintage 2025 — metro and micro areas

## What it is

The Census Bureau's Vintage 2025 estimates of resident population for metropolitan and
micropolitan statistical areas, from April 1, 2020 to July 1, 2025. Each year's change is
split into births, deaths, and international and domestic migration. Location 0 is the CBSA
all-data file; location 1 is the release of March 26, 2026, with its ranked tables. Fetched
for how many people Dallas–Fort Worth adds a year, and from where.

## What was read

- Artifact 0, the CSV: the row for CBSA 19100, Dallas–Fort Worth–Arlington, TX, for the
  population, total-change, natural-change and migration columns for 2021–2025.
- Artifact 1, the release: its headline text and Table 10's row for Dallas–Fort Worth.
- Not read: the county rows, the other metros, and the methodology statement.

## What it establishes

- **Population.** 7,638,294 at the 2020 base, 8,353,600 on July 1, 2024 and 8,477,157 on July
  1, 2025, a gain of 123,557, or 1.48%. Table 10 of the release prints the same four numbers.
  [verified]
- **Components, for each year ending July 1.** [verified]

  | Year | Total change | Natural change | International migration | Domestic migration | Net migration |
  |---|---|---|---|---|---|
  | 2022 | 194,808 | 42,936 | 59,648 | 90,066 | 149,714 |
  | 2023 | 191,488 | 50,747 | 83,062 | 56,525 | 139,587 |
  | 2024 | 189,460 | 50,489 | 116,018 | 22,482 | 138,500 |
  | 2025 | 123,557 | 50,819 | 55,444 | 18,197 | 73,641 |

- **The rates.** These are growth of 2.50%, 2.40%, 2.32% and 1.48%. [verified] So the 2025
  slowdown is almost all migration. Natural increase held at about 51,000. [inference]

## What it does not establish

- **Workers.** Residents of all ages are counted, not workers or jobs. [verified]
- **Final figures.** Each vintage revises the earlier years, and the 2030 census will
  re-base them. [inference]
- **Why migration fell.** The file gives the components, not their causes. [verified]

## Access constraints

US government work, in the public domain.

## Currency

Vintage 2025, released March 26, 2026. Vintage 2026 is due in spring 2027. Retrieved
2026-11-11.
