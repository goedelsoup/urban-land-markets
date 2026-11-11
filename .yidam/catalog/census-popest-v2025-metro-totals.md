---
name: census-popest-v2025-metro-totals
description: US Census Bureau, Population Estimates Vintage 2025 — resident population and the components of change (births, deaths, international and domestic migration) for metropolitan and micropolitan statistical areas, July 1, 2020 to July 1, 2025, with the release of March 26, 2026.
type: dataset
obtained: false
ttl_days: 365
location:
  - kind: url
    value: https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/metro/totals/cbsa-est2025-alldata.csv
    description: the all-data file for CBSAs, Vintage 2025
  - kind: url
    value: https://www.census.gov/newsroom/press-releases/2026/2025-popest-metro-micro-counties.html
    description: the press release of March 26, 2026, with its ranked tables
artifacts:
  - sha256: bf6fad83753456413d047d1acebeb434bd067eba9d6d0be62b3f737ad1301852
    bytes: 827252
    media_type: text/csv
    retrieved: 2026-11-11
    from: 0
  - sha256: 6cdd663a0350e7e7102c20ae36638cdf277fc1dd32ff9648c444413204eaf0f1
    bytes: 414349
    media_type: text/html
    retrieved: 2026-11-11
    from: 1
---

# Census Population Estimates, Vintage 2025 — metro and micro areas

## What it is

The Census Bureau's annual estimates of metro population and its components. Fetched for how
many people Dallas–Fort Worth adds a year, and from where.
