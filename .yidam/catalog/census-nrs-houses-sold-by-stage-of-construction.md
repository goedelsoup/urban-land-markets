---
name: census-nrs-houses-sold-by-stage-of-construction
description: US Census Bureau and HUD, New Residential Sales — New Privately Owned Single-Family Houses Sold and For Sale by Stage of Construction, with the median number of months for sale since completion, United States, annual.
type: dataset
obtained: true
ttl_days: 365
location:
  - kind: url
    value: https://www.census.gov/construction/nrs/xls/stage_cust.xlsx
    description: the spreadsheet on census.gov's New Residential Sales pages
artifacts:
  - sha256: 9dfdbdf460a66740d3bfe3effa7b0c2ec8301639b7cd0dd60764ee5f378ac097
    bytes: 123134
    media_type: application/vnd.openxmlformats-officedocument.spreadsheetml.sheet
    retrieved: 2026-11-11
    from: 0
---

# Census New Residential Sales — Houses Sold and For Sale by Stage of Construction

## What it is

A spreadsheet from the US Census Bureau and HUD's New Residential Sales survey: new privately
owned single-family houses sold in each year, and for sale at its end, by stage of construction
(not started, under construction, completed), in thousands, with the median number of months a
completed house has been for sale. United States only. The definitions it relies on are on the
Survey of Construction's definitions page, held as artifact 1 of
[census-nrc-length-of-time-authorization-to-start](census-nrc-length-of-time-authorization-to-start.md).

## What was read

Artifact 0, read by openpyxl: the title and column heads, the 2025 row of houses sold and for
sale, and the median months for sale for 2021–2025.

## What it establishes

- **Sold, 2025.** 678 thousand houses: 67 thousand not started, 215 thousand under
  construction and 396 thousand completed. [verified] So about 58% were sold after completion,
  32% while being built and 10% before ground was broken. [inference]
- **For sale at the end of 2025.** 475 thousand: 98 thousand not started, 244 thousand under
  construction, 134 thousand completed. [verified]
- **Median months for sale.** 2.8 in 2025; 2.6 in 2024, 2.5 in 2023, 1.9 in 2022 and 3.2 in
  2021. [verified]
- **What the median is.** By the definitions page it is "the median number of months from the
  month of completion to the current month", and "Houses sold prior to completion are excluded".
  A house "is considered sold when either a sales contract has been signed or a deposit
  accepted". [verified] So the median is the age of the completed stock still unsold, not the
  time to sale of the houses that sold. [inference]

## What it does not establish

- **A time from completion to sale for houses sold.** Read as an age of unsold stock, the
  median is likely longer than the typical completed house's wait to sale, since slow sellers
  stay in the count. [inference]
- **Closing.** A sale is counted at contract or deposit, not at settlement, so the time to
  receive the price is longer by the time to close, which nothing here measures. [verified]
- **Apartments, or any place below the nation.** Single-family houses only, national only.
  [verified]
