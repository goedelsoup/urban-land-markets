---
name: tad-2025-certified-roll-commercial
description: Tarrant Appraisal District, 2025 certified appraisal roll, commercial property (the _C files) — one record per account with state use code, school district, land, improvement and appraised value and gross building area, and a supplemental file with each account's site class — with the district's record layout.
type: dataset
obtained: true
ttl_days: 365
location:
  - kind: url
    value: https://www.tad.org/content/data-download/PropertyData_C_2025(Certified).ZIP
    description: the 2025 certified commercial roll, pipe-delimited, zipped
  - kind: url
    value: https://www.tad.org/content/data-download/PropertyDataSupplemental_C_2025(Certified).ZIP
    description: the supplemental file, with site class, zipped, UTF-16
  - kind: url
    value: https://www.tad.org/content/forms/PropertyData&PropertyLocationLayouts.pdf
    description: the record layout
artifacts:
  - sha256: 6273d0c1a40db8e8ce10038e0eb424d5950cc75cbb5acdf9ab5901967841a36b
    bytes: 5350763
    media_type: application/zip
    retrieved: 2026-11-11
    from: 0
  - sha256: fcc9dac01efd971a62bf3588a6ecab19ff938f1ec218507bbf82096b139715be
    bytes: 5818172
    media_type: application/zip
    retrieved: 2026-11-11
    from: 1
  - sha256: 95d094c48e2e3bfdccff0cc91bd3ddce47106a090f53867bfbf2980f8bcb9941
    bytes: 918846
    media_type: application/pdf
    retrieved: 2026-11-11
    from: 2
---

# Tarrant Appraisal District 2025 certified roll — commercial

## What it is

The district's export of its 2025 certified roll for commercial accounts: one pipe-delimited
record per account and improvement sequence, with owner, situs, state use code, city and
school codes, land, improvement, total and appraised value, and `Living_Area`, which for
commercial property is "total Gross Building Area" (location 0, 27.8 MB unzipped). A
supplemental file, UTF-16, gives each account's site class, quality, condition, year of
construction and number of stories (1). The record layout is location 2.

## What was read

Every record, by script, for state use codes F1 (commercial real) and BC (multifamily
commercial), joined to the supplemental file's `SiteClassDescr` on account number, and filtered
by `City` = 026 (City of Fort Worth) and, separately, by `School` = 905 (Fort Worth ISD). For
each site class the script sums `Appraised_Value` and `Living_Area` over records with both
positive, and takes the median of each record's ratio. The layout was read for the fields
used.

A second pass, over the BC records in the City of Fort Worth only, sums `Living_Area` and
`Appraised_Value` by site class over every record, with or without an area, and splits the
individually metered class by `Year_Built`; and it counts the records that fill
`Num_Bedrooms`, `Num_Bathrooms` and `Structure_Count`.

## What it establishes

Appraised value per square foot of gross building area, City of Fort Worth taxing unit, 2025
certified roll, computed here: [verified]

| Site class | Code | Records with area | Total ÷ total | Median | Land share |
|---|---|---|---|---|---|
| Office-Low Rise | F1 | 1,044 | $115.88 | $117.43 | 0.27 |
| Office-Mid to High Rise | F1 | 113 | $69.70 | $70.61 | 0.14 |
| Retail, all Retail-* classes | F1 | 2,036 | $117.20 | $126.38 | 0.30 |
| Retail-Neighborhood Shopping Center | F1 | 702 | $143.58 | $134.15 | 0.29 |
| Retail-General/Specialty | F1 | 874 | $140.08 | $131.33 | 0.24 |
| Apartment-Individual Meter | BC | 594 | $144.32 | $137.08 | 0.06 |
| Apartment-High Rise | BC | 25 | $151.64 | $152.59 | 0.10 |
| Apartment-Master Meter | BC | 65 | $93.89 | $92.74 | 0.05 |
| Apartment-Tax Credit | BC | 51 | $64.92 | $60.09 | 0.15 |
| Apartments, all but Exempt | BC | 794 | $135.17 | $125.11 | 0.07 |

Over Fort Worth ISD the same classes give office low rise $113.33, mid to high rise $73.92,
all retail $102.71 and individual-meter apartments $134.73 (median $122.66, 450 records).
[verified] Land share is land value over total value on the same records.

The nine apartment classes, dormitories left out, hold 938 BC records in the city: 888 with a
gross area, summing to 119.8 million square feet, and $16.25 billion of appraised value, of
which the 50 records without an area hold $8.6 million. [verified] So a record with no area is
not a complex with the field left blank, and the area of the city's rolled apartments is close
to complete. [inference] The exempt class is 16.1 million square feet and $2.23 billion of it;
the rest come to $135.19 a square foot. [verified]

Individually metered apartments, City of Fort Worth, by year built: [verified]

| Built | Records | Gross area | Appraised per sq ft |
|---|---|---|---|
| before 1980 | 207 | 9.81M | $103.83 |
| 1980–1999 | 168 | 26.45M | $136.84 |
| 2000–2009 | 41 | 10.60M | $154.70 |
| 2010–2019 | 112 | 17.83M | $171.88 |
| 2020 on | 66 | 16.36M | $143.92 |

`Num_Bedrooms`, `Num_Bathrooms` and `Structure_Count` are empty on every BC record. [verified]
Every BC account in the city is coded BC on the commercial roll; which state use code a
building of five to nine flats carries is not on this roll. [verified]

## What it does not establish

- **The price year.** Tarrant held 2025 *residential* market values at 2024 levels; the mass
  appraisal report's plan says nothing of commercial or multifamily, so these are taken as
  January 1, 2025 appraisals. [inference]
- **Value per dwelling.** No field counts units, so an apartment's value per dwelling needs an
  assumed gross area per unit. [verified]
- **That appraisal is market.** Appraised value is market value less any circuit-breaker
  limitation; for parcels above the 2025 threshold of $5.16 million it is market value. [inference] The Comptroller's
  study puts Fort Worth ISD's multifamily roll at 1.10 times its own estimate and commercial at
  1.06. [verified]

## Defects

- **Records without area.** About one office record in six and one apartment record in
  seventeen has no gross building area and is left out of the ratios. [verified]

## Access constraints

Public data from a Texas appraisal district; owner names are in the file and are not
reproduced here.

## Currency

The 2025 certified roll, retrieved 2026-11-11.
