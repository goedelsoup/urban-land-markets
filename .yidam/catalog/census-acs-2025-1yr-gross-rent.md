---
name: census-acs-2025-1yr-gross-rent
description: US Census Bureau, American Community Survey 2025 1-year estimates, table-based summary file — B25064 median gross rent, B25031 median gross rent by bedrooms and B25058 median contract rent, for renter-occupied housing units paying cash rent, every published geography, with the table shells that label their columns.
type: dataset
obtained: true
ttl_days: 365
location:
  - kind: url
    value: https://www2.census.gov/programs-surveys/acs/summary_file/2025/table-based-SF/data/1YRData/acsdt1y2025-b25064.dat
    description: B25064, median gross rent (dollars), pipe-delimited, one row per geography
  - kind: url
    value: https://www2.census.gov/programs-surveys/acs/summary_file/2025/table-based-SF/data/1YRData/acsdt1y2025-b25031.dat
    description: B25031, median gross rent by bedrooms (dollars), pipe-delimited, one row per geography
  - kind: url
    value: https://www2.census.gov/programs-surveys/acs/summary_file/2025/table-based-SF/data/1YRData/acsdt1y2025-b25058.dat
    description: B25058, median contract rent (dollars), pipe-delimited, one row per geography
  - kind: url
    value: https://www2.census.gov/programs-surveys/acs/summary_file/2025/table-based-SF/documentation/ACS20251YR_Table_Shells.txt
    description: the table shells, giving each column code's label and universe
artifacts:
  - sha256: 64d6cb88fb9760c558f4255e27e722cf2fccd3b901a062a7155849f460627886
    bytes: 200519
    retrieved: 2026-11-10
    from: 0
  - sha256: e579ecb4daa71b58d0949485a8866ef55e599eda0cf01246d581efd12a761a0f
    bytes: 725809
    retrieved: 2026-11-10
    from: 1
  - sha256: 097fe6b10e6b0e750b229eaa1fcde6385299ee8708eb0b01ee92f0744b02171e
    bytes: 198682
    retrieved: 2026-11-10
    from: 2
  - sha256: ff33ade0dad19e66d86027604bcef5f41bbfe1a77ac494735a9f36d693491799
    bytes: 7242343
    media_type: text/plain
    retrieved: 2026-11-10
    from: 3
---

# ACS 2025 1-Year — Median Gross and Contract Rent

## What it is

Three detailed tables from the US Census Bureau's American Community Survey 2025 1-year
estimates, in the table-based summary file: B25064, median gross rent; B25031, median gross
rent by number of bedrooms; and B25058, median contract rent. Each is a pipe-delimited file with
one row per published geography, an estimate and a 90% margin of error per column. The table
shells label the columns. The universe of all three is "Renter-occupied housing units paying
cash rent". [verified] Gross rent is, by the ACS's subject definitions, contract rent plus
the utilities and fuels the renter pays; those definitions were not read here. [inference]

## What was read

Artifacts 0–2, the three tables, for four rows: the United States (0100000US), Tarrant County
(0500000US48439), Fort Worth city (1600000US4827000) and the Dallas–Fort Worth–Arlington
metropolitan statistical area (310M700US19100). Artifact 3, the shells, for the column labels
and universe of B25031 and B25064, and the label of B25058. No other row was read.

## What it establishes

The figures are the survey's own, in dollars a month, estimate with its 90% margin of error.
[verified]

| Geography | Median gross rent | Median contract rent |
|---|---|---|
| Fort Worth city | 1,726 ± 39 | 1,541 ± 47 |
| Tarrant County | 1,728 ± 29 | 1,515 ± 37 |
| Dallas–Fort Worth–Arlington MSA | 1,744 ± 14 | 1,555 ± 17 |
| United States | 1,557 ± 4 | 1,371 ± 4 |

Median gross rent by bedrooms, B25031:

| Geography | None | 1 | 2 | 3 | 4 | 5 or more |
|---|---|---|---|---|---|---|
| Fort Worth city | 1,315 ± 195 | 1,399 ± 53 | 1,733 ± 58 | 2,135 ± 83 | 2,614 ± 119 | 2,923 ± 588 |
| Tarrant County | 1,339 ± 95 | 1,450 ± 39 | 1,737 ± 35 | 2,178 ± 48 | 2,623 ± 89 | 3,103 ± 1,046 |
| DFW MSA | 1,487 ± 47 | 1,490 ± 19 | 1,794 ± 21 | 2,195 ± 32 | 2,599 ± 74 | 3,435 ± 719 |
| United States | 1,365 ± 11 | 1,362 ± 6 | 1,563 ± 5 | 1,760 ± 7 | 2,153 ± 18 | 2,267 ± 54 |

Fort Worth's gross rent exceeds its contract rent by $185 a month, the utilities its renters
pay. [inference]

## What it does not establish

- **A rent for new or market-rate apartments.** The universe is every renter-occupied unit
  paying cash rent, houses and apartments, new and old, at the rent being paid, not the rent
  being asked. [verified] Sitting tenants' rents lag asking rents, so these medians can sit
  above or below what a flat would let for today. [inference]
- **A rent by structure type.** None of the three tables splits by units in the structure, so
  a flat is not separated from a house. [verified] The bedroom split is the nearest proxy, and a
  one- or two-bedroom unit is more often in an apartment building. [inference]
- **Net operating income.** A rent paid is not what an owner keeps after vacancy, operating
  costs and taxes. Nothing here measures those. [verified]
- **A rent per floor area.** The ACS does not record floor area. [verified]
