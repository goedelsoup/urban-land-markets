---
name: census-nrc-length-of-time-authorization-to-start
description: US Census Bureau and HUD, Survey of Construction — Average Length of Time from Authorization to Start of New Privately Owned Residential Buildings, in months, by units in building and purpose of construction, by census region, annual.
type: dataset
obtained: true
ttl_days: 365
location:
  - kind: url
    value: https://www.census.gov/construction/nrc/xls/avg_authtostart_cust.xlsx
    description: the spreadsheet on census.gov's New Residential Construction pages
  - kind: url
    value: https://www.census.gov/construction/soc/definitions.html
    description: the Survey of Construction's definitions page, for what authorization and a start are
artifacts:
  - sha256: 30001410dc14ac720c9fa3bc133503b2f976d734806c372a4599a1bbf891f7c0
    bytes: 31900
    media_type: application/vnd.openxmlformats-officedocument.spreadsheetml.sheet
    retrieved: 2026-11-11
    from: 0
  - sha256: 436e8896fc87591d11cfb8d211bfa37a9fb4acec78a12e757b6a6e52072b8b36
    bytes: 100874
    media_type: text/html
    retrieved: 2026-11-11
    from: 1
---

# Census Survey of Construction — Length of Time from Authorization to Start

## What it is

A spreadsheet from the US Census Bureau and HUD's Survey of Construction, on the New
Residential Construction pages: the average number of months from authorization to the start of
construction, for new privately owned residential buildings started in each year. Like the
start-to-completion table, it is split by units in the building (one unit, two or more, and for
two or more by 2–4, 5–9, 10–19 and 20 or more), by purpose of construction for single-family
(built for sale, contractor-built, owner-built), and by census region. Artifact 1 is the
survey's definitions page.

## What was read

Artifact 0, read by openpyxl: the title, column heads and footnotes, and the 2025 rows for the
United States and the South, with the United States' relative standard errors. Artifact 1, as
HTML: the definitions of authorization, start, completion, a house sold and months for sale.

## What it establishes

- **The clock.** Authorization is "The act of a local jurisdiction approving construction
  projects by issuing building or zoning permits." A start "of construction occurs when
  excavation begins for the footings or foundation of a building" (artifact 1). [verified] So
  the table times the gap between a permit and breaking ground. [verified]
- **2025, United States.** One-unit buildings, 1.4 months; built for sale 1.4, contractor-built
  1.4, owner-built 1.7. Two or more units, 2.4; 2–4 units 2.2; 5–9 units 2.5; 10–19 units 2.2;
  20 or more units 2.6. The relative standard errors are 8, 10, 7, 13, 12, 25, 12, 14 and 8
  percent in that order. [verified]
- **2025, South.** One-unit buildings 1.5 months; two or more units 2.8; 20 or more units 3.4.
  [verified]
- **Footnote.** The one-unit total "Includes units built for rent". [verified]

## What it does not establish

- **The time to obtain permission.** The clock starts once a permit is issued. The time to
  assemble a site, win zoning or planning consent and obtain the permit itself is before it,
  and nothing here measures it. [verified] Where a scheme needs a rezoning or a discretionary
  consent, that stage is likely to be much longer than the one measured here. [inference]
- **A distribution, or a place below the census region.** Means only, by region. [verified]
- **Buildings never started.** A permit that lapses unbuilt does not enter a mean of months to
  start. [inference]
