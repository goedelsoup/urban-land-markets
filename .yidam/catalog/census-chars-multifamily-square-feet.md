---
name: census-chars-multifamily-square-feet
description: US Census Bureau, Characteristics of New Housing — Multifamily Units Completed by Square Feet per Unit, with the number of units by size class and the median and average square feet of floor area per unit, all, built for rent and built for sale, by census region, annual from the Survey of Construction.
type: dataset
obtained: true
ttl_days: 365
location:
  - kind: url
    value: https://www.census.gov/construction/chars/xls/mfu_squarefeet_cust.xls
    description: the spreadsheet on census.gov's Characteristics of New Housing pages
artifacts:
  - sha256: 403be17c65f6b55767b145aa10025312cb6dab636d5911a0b759e927889e1d17
    bytes: 104448
    media_type: application/vnd.ms-excel
    retrieved: 2026-11-26
    from: 0
---

# Census Characteristics of New Housing — Multifamily Square Feet

## What it is

A spreadsheet from the US Census Bureau's Characteristics of New Housing, drawn from the Survey
of Construction. Four sheets: the number of multifamily units completed by square feet per unit,
all, built for rent and built for sale, by census region, 1999–2025; and the median and average
square feet of floor area per unit, by the same splits.

## What was read

Artifact 0 (Excel 97), read whole by xlrd: every row of the four sheets, with their notes. The
2015–2025 rows of MFUMedAvgSqft are what is used.

## What it establishes

- **The measure is gross.** The average "was calculated using total square feet of all floors
  based on exterior dimensions divided by the number of housing units in the building."
  [verified] That is a building's gross area per unit, common space and walls included, the
  concept Tarrant's `Living_Area` is for commercial property. Units in size classes are placed
  by their building's average. [verified]
- **South, built for rent, average square feet:** 1,139 in 2019, 1,154 in 2020, 1,106 in 2021,
  1,084 in 2022, 1,095 in 2023, 1,085 in 2024 and 1,096 in 2025. Medians run 1,043–1,119 over
  the same years: 1,050 in 2024, 1,065 in 2025. [verified]
- **South, built for rent, average, every year 1999–2025:** between 1,054 (1999) and 1,181
  (2011). [verified]
- **United States, built for rent, average:** 1,027 in 2024 and 1,044 in 2025; medians 1,001
  and 1,000. Built for sale averages 1,344 and 1,383. [verified]
- **South, all units, average:** 1,103 in 2024 and 1,117 in 2025. [verified]
- The relative standard error of the United States all-units average is 3%. [verified]

## What it does not establish

- **The stock.** Only units completed in the year are counted, so older and smaller flats are
  not in it. [verified]
- **Texas, or any metro.** The census South region includes Texas; no state or metro figure is
  given. [verified]
- **Net, rentable area.** A flat's own floor is less than its share of the building, by the
  corridors, stairs, walls and amenity space; the spreadsheet gives no ratio. [verified]
