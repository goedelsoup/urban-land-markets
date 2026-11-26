---
name: census-acs-2025-1yr-units-in-structure
description: US Census Bureau, American Community Survey 2025 1-year estimates, table-based summary file — B25024 units in structure for all housing units and B25032 tenure by units in structure for occupied ones, every published geography, with the table shells that label their columns.
type: dataset
obtained: false
ttl_days: 365
location:
  - kind: url
    value: https://www2.census.gov/programs-surveys/acs/summary_file/2025/table-based-SF/data/1YRData/acsdt1y2025-b25024.dat
    description: B25024, units in structure (housing units), pipe-delimited, one row per geography
  - kind: url
    value: https://www2.census.gov/programs-surveys/acs/summary_file/2025/table-based-SF/data/1YRData/acsdt1y2025-b25032.dat
    description: B25032, tenure by units in structure (occupied housing units), pipe-delimited, one row per geography
  - kind: url
    value: https://www2.census.gov/programs-surveys/acs/summary_file/2025/table-based-SF/documentation/ACS20251YR_Table_Shells.txt
    description: the table shells, giving each column code's label and universe
artifacts:
  - sha256: 37dc3d81e06d9e01137f310456b33785991900e0b5e2f16ad10f6e187845f989
    bytes: 974574
    retrieved: 2026-11-26
    from: 0
  - sha256: 555911ba395d8490cdeb67e681b674b66134a5718043d60bd9948a467b2d01f3
    bytes: 1478837
    retrieved: 2026-11-26
    from: 1
  - sha256: ff33ade0dad19e66d86027604bcef5f41bbfe1a77ac494735a9f36d693491799
    bytes: 7242343
    media_type: text/plain
    retrieved: 2026-11-26
    from: 2
---

# ACS 2025 1-year — Units in Structure

## What it is

The survey's count of housing units by the number of units in their building. Fetched for the
number of flats in Fort Worth's apartment buildings, to divide the appraisal roll's floor area by.
