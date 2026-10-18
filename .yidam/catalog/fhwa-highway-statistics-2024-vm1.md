---
name: fhwa-highway-statistics-2024-vm1
description: FHWA Highway Statistics 2024, Table VM-1 — annual vehicle distance traveled, fuel consumed and fuel economy by vehicle type, United States.
type: dataset
obtained: true
ttl_days: 365
location:
  - kind: url
    value: https://www.fhwa.dot.gov/policyinformation/statistics/2024/pdf/vm1.pdf
    description: Table VM-1 of Highway Statistics 2024, Federal Highway Administration, as PDF
artifacts:
  - sha256: 421293e87467942cc362f05cc7be2b7769daa1ac21b4897241813a17df49d1f6
    bytes: 94399
    media_type: application/pdf
    retrieved: 2026-10-18
    from: 0
---

# FHWA Highway Statistics 2024, Table VM-1

## What it is

Federal Highway Administration, *Highway Statistics 2024*, Table VM-1, "Annual Vehicle Distance
Traveled in Miles and Related Data — 2024, by Highway Category and Vehicle Type". It was updated
February 2026 and gives 2024 and 2023 rows for the United States. The table is a modelled
national estimate: per its note 1, FHWA combines State HPMS travel data, fuel consumption (MF-21),
registrations (MV-1), R. L. Polk vehicle data and "a host of modeling techniques". It is not a
direct count.

## What was read

The whole table (artifact 0, one-page PDF) and its five notes.

## What it establishes

- Average miles traveled per gallon of fuel consumed by all light-duty vehicles (passenger
  cars, light trucks, vans and SUVs of any wheelbase) was 23.4 in 2024 and 22.6 in 2023.
- By wheelbase, the same measure for 2024 was 25.6 for short wheelbase (121 inches or less) and
  18.5 for long wheelbase. For all motor vehicles it was 19.2.
- All light-duty vehicles in 2024 travelled 2,924,107 million vehicle-miles and consumed
  124,798,269 thousand gallons of fuel. There were 271,085,742 registered vehicles, averaging
  10,787 miles each.
- 2,068,886 million of those vehicle-miles were urban and 855,221 million rural.
- Person-miles use occupancy estimated from the 2022 National Household Travel Survey (note 4).

## What it does not establish

- The fuel the gallons are of. The table counts gallons of fuel consumed and does not split
  gasoline from diesel. Electric vehicle-miles, if counted in travel, consume no gallons here.
- Fuel economy on commuting trips, or in urban driving separately. Fuel economy is given
  per vehicle type only, not per highway category.
- Fuel economy for any State or metropolitan area.

## What else it holds, unread

Other Highway Statistics tables (VM-2, MF-21, MV-1 and the rest) were not fetched.

## Defects

None known. Note 5 says the VMT figures rest on the latest HPMS data and may not match earlier
published results, so the 2023 row may differ from the 2023 edition's own figures.

## Access constraints

A work of the United States government, not subject to copyright in the United States.

## Currency

Retrieved 2026-10-18. The table is revised as later HPMS data arrive, and Highway Statistics 2025
will add a year. A TTL of 365 days reflects that.
