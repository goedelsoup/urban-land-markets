---
name: census-soc-length-of-time-start-to-completion
description: US Census Bureau and HUD, Survey of Construction — Average Length of Time from Start to Completion of New Privately Owned Residential Buildings, in months, by units in building and purpose of construction, by census region, annual from 1971.
type: dataset
obtained: true
ttl_days: 365
location:
  - kind: url
    value: https://www.census.gov/construction/nrc/xls/avg_starttocomp_cust.xlsx
    description: the spreadsheet on census.gov's New Residential Construction pages
artifacts:
  - sha256: ac2d6c5abad5615aa531cb9f8843c9c8bb9e861094ee11f2c4573de49b01961c
    bytes: 34701
    media_type: application/vnd.openxmlformats-officedocument.spreadsheetml.sheet
    retrieved: 2026-11-10
    from: 0
---

# Census Survey of Construction — Length of Time from Start to Completion

## What it is

A spreadsheet from the US Census Bureau and HUD's Survey of Construction, on the New
Residential Construction pages: the average number of months from the start of construction to
its completion, for new privately owned residential buildings completed in each year. It is
split by units in the building (one unit, two or more, and for two or more by 2–4, 5–9, 10–19
and 20 or more), by purpose of construction for single-family (built for sale, contractor-built,
owner-built), and by census region, annually from 1971 to 2025.

## What was read

Artifact 0, read by openpyxl: the title, column heads and footnotes, and the 2023–2025 rows for
the United States and the South. Earlier years were not read.

## What it establishes

The figures are the survey's own. [verified]

- **2025, United States.** One-unit buildings, all purposes, 7.4 months; built for sale 6.1;
  contractor-built 10.5; owner-built 12.8. Two or more units, 16.5; 2–4 units 12.7; 5–9 units
  19.0; 10–19 units 16.3; 20 or more units 19.1.
- **2025, South.** One-unit buildings 6.6 months, built for sale 5.5; two or more units 14.7;
  20 or more units 18.4.
- **Earlier years.** United States one-unit built for sale, 7.5 months in 2023 and 6.3 in 2024;
  20 or more units, 18.9 and 19.4.
- **Footnotes.** The one-unit total includes houses built for rent. Up to 1998 the
  multi-unit column is buildings of five or more units, not two or more. Cells that read 0
  before 1999 are not available, not zero.

## What it does not establish

- **The whole development period.** The clock starts at the start of construction and stops
  at completion. Time to acquire the site, obtain permission and sell or let the finished units
  is outside it. [verified] So it is a lower bound on the period a developer finances, and the
  NAHB AD&C survey's development-loan term, about two years, is a separate stage before it.
  [inference]
- **A distribution.** It gives means only, with relative standard errors in a footnote row; it
  says nothing of the spread within a structure type. [verified]
- **Any place below a census region.** No state, metro or city figure. [verified]
