---
name: texas-comptroller-2025-pvs-fort-worth-isd
description: Texas Comptroller of Public Accounts, 2025 School District Property Value Study (final) for Fort Worth ISD (220-905) — local roll value against the Comptroller's market estimate by property category, with the stratified ratio detail — and the 2025 appraisal district ratio study for Tarrant County.
type: dataset
obtained: true
ttl_days: 365
location:
  - kind: url
    value: https://comptroller.texas.gov/auto-data/PT2/PVS/2025F/2202209051D.php
    description: the ISD summary worksheet, by property category
  - kind: url
    value: https://comptroller.texas.gov/auto-data/PT2/PVS/2025F/2202209051G.php
    description: the stratified ratio detail
  - kind: url
    value: https://comptroller.texas.gov/auto-data/PT2/ratio-study/2025/2200000001A.php
    description: the 2025 appraisal district ratio study, Tarrant (220)
artifacts:
  - sha256: 4b57acca37acbd2e2d46eaba50312b259dd141a907e9a361df4384eddee1a89e
    bytes: 94064
    media_type: text/html
    retrieved: 2026-11-11
    from: 0
  - sha256: 11a6a6f339271fb7ce930f720b80ab83c333a506473674528642e63e5b3bb003
    bytes: 86092
    media_type: text/html
    retrieved: 2026-11-11
    from: 1
  - sha256: d42819deb12761dd15af9028adae2dcfa7c27ef2db4351468ecd76cdc928d78b
    bytes: 79460
    media_type: text/html
    retrieved: 2026-11-11
    from: 2
---

# Texas Comptroller 2025 Property Value Study — Fort Worth ISD

## What it is

The Texas Comptroller's Property Tax Assistance Division estimates each school district's
taxable value independently of the appraisal district, by category, from samples of sales and
appraisals. It sets the roll value against its own estimate as a weighted mean ratio. Held
here: Fort Worth ISD's 2025 final summary worksheet (location 0) and stratified ratio detail
(1), and the 2025 appraisal district ratio study for Tarrant County (2), last updated
25 August 2026.

## What was read

The Fort Worth ISD (all splits) summary, the category B detail, and the Tarrant ratio study's
summary rows.

## What it establishes

- **Fort Worth ISD 2025, local roll value against the Comptroller's estimate:** [verified]

  | Category | Local tax roll value | Weighted mean ratio | PTAD value estimate |
  |---|---|---|---|
  | A single-family | 39,052,729,846 | 0.8957 | 43,600,234,282 |
  | B multifamily | 9,052,557,523 | 1.1019 | 8,215,407,499 |
  | F1 commercial real | 14,774,790,450 | 1.0592 | 13,949,009,111 |

- **Multifamily by stratum.** 5,288 parcels in five value strata. The 2,841 below $268,200
  are not sampled and taken at a ratio of 1. The stratum ratios are 0.8786 for $268,201 to
  $11 million, then 1.1903, 1.2574 and 1.1678 for the three strata above $11 million, which
  hold 215 parcels and $6.5 billion of the $9.0 billion. [verified]
- **Tarrant's ratio study:** single-family median level 0.97 on 9,603 ratios; multifamily
  1.08 on 300, COD 13.87; commercial real 1.01 on 683, COD 12.46. [verified]

## What it does not establish

- **Which is nearer the market.** The ratio sets two estimates against each other: the
  district's appraisal and the Comptroller's. A ratio above one says the roll is above the
  state's estimate, not above any observed price. [inference]
- **Value per dwelling or per square foot.** The study counts parcels, not units or floor.
  [verified]

## Access constraints

Texas state government publication, public.

## Currency

The 2025 study, final; ratio study updated 2026-08-25; retrieved 2026-11-11.
