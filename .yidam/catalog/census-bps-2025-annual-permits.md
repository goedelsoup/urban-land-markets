---
name: census-bps-2025-annual-permits
description: US Census Bureau, Building Permits Survey, annual files for 2024 and 2025 — new privately owned housing units authorized and their permit valuation, by structure size, for places in the South region (Fort Worth city among them), for core-based statistical areas (Dallas–Fort Worth–Arlington among them) and for states and the nation.
type: dataset
obtained: true
ttl_days: 365
location:
  - kind: url
    value: https://www2.census.gov/econ/bps/Place/South%20Region/so2025a.txt
    description: places in the South region, 2025 annual, values in dollars
  - kind: url
    value: https://www2.census.gov/econ/bps/Place/South%20Region/so2024a.txt
    description: places in the South region, 2024 annual, values in dollars
  - kind: url
    value: https://www2.census.gov/econ/bps/CBSA%20(beginning%20Jan%202024)/cbsa2025a.txt
    description: core-based statistical areas, 2025 annual, values in thousands of dollars
  - kind: url
    value: https://www2.census.gov/econ/bps/CBSA%20(beginning%20Jan%202024)/cbsa2024a.txt
    description: core-based statistical areas, 2024 annual, values in thousands of dollars
  - kind: url
    value: https://www2.census.gov/econ/bps/State/st2025a.txt
    description: states and the United States, 2025 annual, values in thousands of dollars
  - kind: url
    value: https://www2.census.gov/econ/bps/State/st2024a.txt
    description: states and the United States, 2024 annual, values in thousands of dollars
  - kind: url
    value: https://www2.census.gov/econ/bps/Documentation/cbsaasc.pdf
    description: the record layout of the CBSA ASCII files
artifacts:
  - sha256: 6987bd46cbd0a984b2237f03b1afca554262c1159ea4fccbfdb3d9938fab2ab6
    bytes: 692949
    media_type: text/plain
    retrieved: 2026-11-11
    from: 0
  - sha256: 8eee1221765d3ff8b3830514eee7a7c3eefc3cbdc2425fb3ce2ededbd6c79465
    bytes: 689490
    media_type: text/plain
    retrieved: 2026-11-11
    from: 1
  - sha256: 11545b0971bd7d7e4e4724bf6df1fdcaee41b44fc5eb8739b86fbe080bfdcd5e
    bytes: 106379
    media_type: text/plain
    retrieved: 2026-11-11
    from: 2
  - sha256: 869975722087a727672622cb06a6921de6bad64c51c449daba1e52189c1e9d21
    bytes: 105219
    media_type: text/plain
    retrieved: 2026-11-11
    from: 3
  - sha256: eab29258ada8389b9f469c566eb6eb074cf128aa94c471e89f818a20a4d83afb
    bytes: 10744
    media_type: text/plain
    retrieved: 2026-11-11
    from: 4
  - sha256: 8dd34fb3bc362a0d6c1e6832161432dd833aff9be49ebebc128335635c59e7d0
    bytes: 10681
    media_type: text/plain
    retrieved: 2026-11-11
    from: 5
  - sha256: 0095454c09a57ee36fca58cda8031a12b6d3d5ad1369df27e1fb5163b61663c7
    bytes: 105575
    media_type: application/pdf
    retrieved: 2026-11-11
    from: 6
---

# Census Building Permits Survey — 2024 and 2025 annual files

## What it is

The US Census Bureau's Building Permits Survey counts the new privately owned housing units
that permit-issuing places authorize each year. For each place it gives buildings, units and
permit valuation by structure size: one unit, two, three or four, and five or more. The annual
files sum the year's monthly reports, with imputation for places that did not report every
month, and repeat the groups as reported only. Held here are the files for places in the South
region (locations 0–1), for core-based statistical areas (2–3), and for states and the nation
(4–5), each for 2024 and 2025, with the CBSA files' record layout (6).

## What was read

- The rows for Fort Worth city (place 27000, CBSA 19100) in the place files, for
  Dallas–Fort Worth–Arlington (CBSA 19100) in the CBSA files, and for the United States in the
  state files, for both years. The rest of the rows were not read.
- The CBSA layout, item 6: "Buildings, Units and Valuation Permit Data (valuation is shown in
  thousands of dollars)". [verified]

## What it establishes

Units and valuation, as the files print them, with valuation per unit computed here: [verified]

| | Units, 1-unit | Valuation per unit | Units, 5+ | Valuation per unit |
|---|---|---|---|---|
| Fort Worth city 2025 | 5,887 | $294,051 | 3,348 | $166,349 |
| Fort Worth city 2024 | 6,257 | $260,230 | 5,877 | $143,109 |
| Dallas–Fort Worth 2025 | 39,790 | $299,471 | 24,607 | $167,734 |
| Dallas–Fort Worth 2024 | 46,440 | $305,660 | 23,150 | $135,919 |
| United States 2025 | 911,903 | $320,814 | 463,972 | $166,325 |
| United States 2024 | 981,911 | $309,716 | 441,621 | $161,470 |

Over the two years together, Fort Worth's valuation is $276,625 per single-family unit and
$151,543 per unit in buildings of five or more; the nation's is $315,060 and $163,958. So
Fort Worth's ratio to the nation is 0.88 for single-family and 0.92 for five-plus. [verified]

## What it does not establish

- **A construction cost in the pro forma's sense.** Permit valuation is what the applicant
  declares to the issuing office, typically the cost of construction for permit fees. The
  survey's own documentation for the place files was not read, and how far declared valuation
  falls short of what a building costs is [open]. It excludes the land. [inference]
- **Floor area.** No file gives floor area, so there is no cost per square foot here. [verified]
- **That the units in a year are like each other.** The 5+ valuation per unit moves from
  $143,109 to $166,349 in a year in Fort Worth, which is mix as much as cost. [inference]

## What else it holds, unread

Every other place, CBSA and state, the 2-unit and 3–4-unit groups, and the reported-only
columns.

## Defects

- **The place files' unit of valuation.** The CBSA and state files are in thousands of
  dollars, as the layout says. The place files' values only make sense in dollars: Fort
  Worth's 1,731,078,080 for 5,887 units would otherwise be $294 million a house. The place
  layout was not fetched to confirm it. [inference]

## Cross-checks made here

- 11,915,970 × 1000 / 39,790 = $299,471, and Fort Worth's $294,051 sits beside it, as a city
  within its metro should. [verified]
- (1,731,078,080 + 1,628,259,864) / (5,887 + 6,257) = $276,625. [verified]

## Access constraints

US government work, public domain.

## Currency

Annual files for 2024 and 2025, retrieved 2026-11-11.
