---
name: bls-ces-dfw-total-nonfarm
description: US Bureau of Labor Statistics, Current Employment Statistics (State and Metro Area) — total nonfarm employment in thousands for the Dallas–Fort Worth–Arlington MSA, monthly, not seasonally adjusted (SMU48191000000000001) and seasonally adjusted (SMS48191000000000001), from the public data API.
type: dataset
obtained: true
ttl_days: 90
location:
  - kind: url
    value: https://api.bls.gov/publicAPI/v1/timeseries/data/SMU48191000000000001
    description: the not-seasonally-adjusted series, from the BLS public API v1, latest three years
  - kind: url
    value: https://api.bls.gov/publicAPI/v1/timeseries/data/SMS48191000000000001
    description: the seasonally adjusted series, from the BLS public API v1, latest three years
artifacts:
  - sha256: 2d4b799d3e10267adcce30825d90ea338ef294cfb25fd1bc14789e71d60d7442
    bytes: 3225
    media_type: application/json
    retrieved: 2026-11-11
    from: 0
  - sha256: 4b007ca3ed3b6bef9f61534e07bd423c8410de5e3d547cb8231d0dd71e89b564
    bytes: 3051
    media_type: application/json
    retrieved: 2026-11-11
    from: 1
---

# BLS Current Employment Statistics — Dallas–Fort Worth total nonfarm

## What it is

The Bureau of Labor Statistics' monthly payroll count of nonfarm jobs located in the Dallas–
Fort Worth–Arlington MSA, in thousands, from the State and Metro Area Current Employment
Statistics. Location 0 is not seasonally adjusted (SMU48191000000000001) and location 1
seasonally adjusted (SMS48191000000000001), each from the public API v1, which returned
January 2024 to September 2026. Fetched for how many workers a year the wider economy
adds to Dallas–Fort Worth.

## What was read

Both JSON artifacts, every value returned: January 2024 to September 2026 for each series,
with BLS's own annual averages (period M13) for 2024 and 2025 in the unadjusted series.

## What it establishes

- **Annual averages, not seasonally adjusted.** 4,262.5 thousand in 2024 and 4,309.4 in 2025,
  a gain of 46.9 thousand (1.10%). [verified]
- **September to September, seasonally adjusted.** 4,276.5 thousand in 2024, 4,318.6 in 2025
  (+42.1, 0.98%) and 4,354.8 in September 2026 (+36.2, 0.84%), the last preliminary.
  [verified] Unadjusted, September 2025 to September 2026 is 4,308.2 to 4,352.1, +1.02%.
  [verified]
- **So** the metro's payroll jobs grow about 1% a year, and slower in the latest year.
  [inference]

## What it does not establish

- **Workers or residents.** CES counts jobs on establishment payrolls, so one person with two
  jobs counts twice. [verified] Workers who are not on a payroll are left out. [inference]
- **Years before 2024.** The API returned none, so no longer run is held. [verified]
- **Final figures.** Each March's benchmark revises the prior year, and the latest month is
  preliminary. [verified]

## Access constraints

US government work, in the public domain. The v1 API needs no key but limits daily requests.

## Currency

Monthly. The latest value is September 2026, preliminary. The ttl is 90 days so that the
benchmark revision is picked up. Retrieved 2026-11-11.
