---
name: bls-ces-dfw-total-nonfarm
description: US Bureau of Labor Statistics, Current Employment Statistics (State and Metro Area) — total nonfarm employment in thousands for the Dallas–Fort Worth–Arlington MSA, monthly, not seasonally adjusted (SMU48191000000000001) and seasonally adjusted (SMS48191000000000001), from the public data API.
type: dataset
obtained: false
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

The monthly payroll count of jobs located in the metro. Fetched for how many workers a year the
wider economy adds to Dallas–Fort Worth.
