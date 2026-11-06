---
name: census-chars-sold-price-per-square-foot
description: US Census Bureau, Characteristics of New Housing — New Single-Family Houses Sold by Price per Square Foot, with median and average price per square foot of floor area by census region, annual from the Survey of Construction.
type: dataset
obtained: true
ttl_days: 365
location:
  - kind: url
    value: https://www.census.gov/construction/chars/xls/soldpricesqft_cust.xls
    description: the spreadsheet on census.gov's Characteristics of New Housing pages
artifacts:
  - sha256: ce412990845bbb590909c2a43c377efeacdf6fcade0652b7d8dce4e73777dca5
    bytes: 146944
    media_type: application/vnd.ms-excel
    retrieved: 2026-11-06
    from: 0
---

# Census Characteristics of New Housing — Sold Price per Square Foot

## What it is

A spreadsheet from the US Census Bureau's Characteristics of New Housing, drawn from the Survey
of Construction. Seven sheets: new single-family houses sold by price per square foot of floor
area, all, attached and detached, by census region and by sales price class, 2002–2025; and the
median and average price per square foot, all, attached and detached, by census region.

## What was read

Artifact 0 (Excel 97), read by xlrd: the title and notes rows of every sheet, the 2020–2025 rows
of the sheet SoldMedAvgPPSF, and the 2023–2025 rows of the distribution sheets.

## What it establishes

- Every sheet states: "Price per square foot of floor area excludes value of improved lot."
  It is the sale price of the house less its lot, over its floor area.
- Median price per square foot of floor area in new single-family houses sold, 2024: United
  States $155.51, Northeast $211.96, Midwest $154.04, South $146.94, West $210.98. Averages: $168.86,
  $239.41, $164.67, $153.96, $223.89.
- 2025: South median $144.89, average $155.62; United States median $154.79, average $171.95.
- 2023: South median $146.64, average $152.45.
- The South had 413 thousand of 686 thousand new single-family houses sold in 2024.
- The census South region includes Texas; the table gives no state or metro figure. Prices are
  current dollars of the year of sale.
