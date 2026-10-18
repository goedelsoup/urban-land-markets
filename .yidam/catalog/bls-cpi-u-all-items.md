---
name: bls-cpi-u-all-items
description: BLS Consumer Price Index, All Items flat file — CPI-U and related series, monthly and annual averages, 1913 on.
type: dataset
obtained: true
ttl_days: 365
location:
  - kind: url
    value: https://download.bls.gov/pub/time.series/cu/cu.data.1.AllItems
    description: BLS LABSTAT flat file for the All Items CPI series
artifacts:
  - sha256: f3c22c8592d9134fa5ab305fa2df6e37dfd2388f10168985fdbc84082deb4ff0
    bytes: 2690809
    media_type: text/plain
    retrieved: 2026-10-18
    from: 0
---

# BLS CPI, All Items (cu.data.1.AllItems)

## What it is

The US Bureau of Labor Statistics' LABSTAT flat file for the All Items consumer price index
series: national, regional and metropolitan-area series, CPI-U, CPI-W and seasonally adjusted
variants. It is a tab-separated file with five columns (series_id, year, period, value,
footnote_codes), served with CRLF line endings. It is a public statistical series, revised at
each release.

## What was read

The whole file was parsed by `price-deflator` (crate test `the_whole_file_parses`), which
reads series CUUR0000SA0 — CPI-U, all items, U.S. city average, not seasonally adjusted — and
its annual averages (period `M13`). Other series were inspected only for their id layout and
periods: monthly area series carry `M01`–`M13`, some carry half-year periods `S01`–`S03`.

## What it establishes

- Annual average CPI-U for 1913 to 2025 without a gap: 9.9 in 1913, 255.657 in 2019, 321.943
  in 2025, on a 1982–84 = 100 base.
- A San Francisco–Oakland–Hayward series, CUURS49BSA0, with annual averages from 1915 on
  (295.004 in 2019).
- October 2025 is published as a dash with footnote `X` across the series checked: no index was
  published for that month.

## What it does not establish

- The base period of area series. The file does not state it, and the crate assumes none.
- Whether the 2025 annual average was computed from eleven months. The file gives the average
  and does not say how it was formed.
- Anything about house prices or rents specifically. This is the all-items index; restating a
  price with it measures purchasing power, not housing cost.

## What else it holds, unread

CPI-W and seasonally adjusted series, regional series, and the monthly values. The series
definitions are in the companion file `cu.series`, which has not been fetched.

## Defects

None known. BLS revises seasonally adjusted series; the not-seasonally-adjusted CPI-U is not
revised after publication.

## Access constraints

US government work, public domain. BLS refuses requests that carry no contact in the
User-Agent; `YIDAM_CONTACT` supplies one.

## Currency

Retrieved 2026-10-18 and released monthly, so a TTL of 365 days is generous for recent years
and harmless for old ones. Re-fetch before rebasing to a price-year after 2025.
