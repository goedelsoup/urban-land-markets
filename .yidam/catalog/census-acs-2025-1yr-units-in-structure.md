---
name: census-acs-2025-1yr-units-in-structure
description: US Census Bureau, American Community Survey 2025 1-year estimates, table-based summary file — B25024 units in structure for all housing units and B25032 tenure by units in structure for occupied ones, every published geography, with the table shells that label their columns.
type: dataset
obtained: true
ttl_days: 365
location:
  - kind: url
    value: https://www2.census.gov/programs-surveys/acs/summary_file/2025/table-based-SF/data/1YRData/acsdt1y2025-b25024.dat
    description: B25024, units in structure (housing units), pipe-delimited, one row per geography
  - kind: url
    value: https://www2.census.gov/programs-surveys/acs/summary_file/2025/table-based-SF/data/1YRData/acsdt1y2025-b25032.dat
    description: B25032, tenure by units in structure (occupied housing units), pipe-delimited, one row per geography
  - kind: url
    value: https://www2.census.gov/programs-surveys/acs/summary_file/2025/table-based-SF/documentation/ACS20251YR_Table_Shells.txt
    description: the table shells, giving each column code's label and universe
artifacts:
  - sha256: 37dc3d81e06d9e01137f310456b33785991900e0b5e2f16ad10f6e187845f989
    bytes: 974574
    retrieved: 2026-11-26
    from: 0
  - sha256: 555911ba395d8490cdeb67e681b674b66134a5718043d60bd9948a467b2d01f3
    bytes: 1478837
    retrieved: 2026-11-26
    from: 1
  - sha256: ff33ade0dad19e66d86027604bcef5f41bbfe1a77ac494735a9f36d693491799
    bytes: 7242343
    media_type: text/plain
    retrieved: 2026-11-26
    from: 2
---

# ACS 2025 1-year — Units in Structure

## What it is

Two tables from the American Community Survey's 2025 1-year table-based summary file, with the
shells. B25024 counts all housing units, occupied and vacant, by the number of units in their
structure: one detached or attached, 2, 3 or 4, 5 to 9, 10 to 19, 20 to 49, 50 or more, mobile
home, and boat, RV or van. B25032 counts occupied units by the same classes for owners and for
renters. Each row is one geography, estimates followed by their margins of error at 90%.
[verified]

## What was read

The row for the City of Fort Worth (place 4827000) in each table, labelled by the shells'
B25024 and B25032 lines (artifact 2, held already for the rent tables). [verified]

## What it establishes

For the City of Fort Worth, 2025: [verified]

| Units in structure | All housing units (B25024) | Owner-occupied | Renter-occupied |
|---|---|---|---|
| All | 402,216 ± 7,493 | 201,349 | 161,940 |
| 5 to 9 | 20,965 ± 3,334 | 360 | 15,310 |
| 10 to 19 | 22,018 ± 3,102 | 265 | 16,130 |
| 20 to 49 | 21,548 ± 3,631 | 413 | 16,755 |
| 50 or more | 38,832 ± 4,509 | 760 | 32,619 |
| 5 or more | 103,363 | 1,798 | 80,814 |

So 20,751 of the 103,363 units in buildings of five or more were vacant when surveyed, one in
five. [verified] The owner-occupied counts in these classes carry margins as large as
themselves. [verified]

## What it does not establish

- **Tarrant's part of the city.** The place is the whole City of Fort Worth, which extends into
  Denton, Parker, Johnson and Wise counties; the appraisal district rolls only Tarrant's part.
  [verified] How many of these units lie outside Tarrant is [open].
- **Complexes.** A structure is one building, so a garden complex of twelve-unit buildings is
  counted under 10 to 19, not as one property. [verified]
- **Why vacant.** B25024 does not say whether a vacant unit is for rent, newly finished or held
  off the market. [verified]
