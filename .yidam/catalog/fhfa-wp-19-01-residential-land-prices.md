---
name: fhfa-wp-19-01-residential-land-prices
description: Morris A. Davis, William D. Larson, Stephen D. Oliner and Jessica Shui, "The Price of Residential Land for Counties, ZIP Codes, and Census Tracts in the United States", FHFA Working Paper 19-01 (revised October 2020), with FHFA's land price data release of June 2024 — land's share of single-family property value by county, metro and year.
type: paper
obtained: true
ttl_days: 365
location:
  - kind: url
    value: https://www.fhfa.gov/document/wp1901.pdf
    description: the working paper, as posted by the Federal Housing Finance Agency
  - kind: url
    value: https://www.fhfa.gov/document/land-prices_2024_20_june.xlsx
    description: FHFA's land price and land share data release, June 2024
artifacts:
  - sha256: e3ec08dda6dd1822a30e7c254d5a7be7ab15777f38acb937257465e23079cd70
    bytes: 2543712
    media_type: application/pdf
    retrieved: 2026-11-11
    from: 0
  - sha256: 3db67f331d609117ef52adab6068f18eb1184f821ed750af2517d03f047b618b
    bytes: 17160123
    media_type: application/vnd.openxmlformats-officedocument.spreadsheetml.sheet
    retrieved: 2026-11-11
    from: 1
---

# FHFA WP 19-01 — the price of residential land

## What it is

Morris A. Davis, William D. Larson, Stephen D. Oliner and Jessica Shui, "The Price of
Residential Land for Counties, ZIP Codes, and Census Tracts in the United States", FHFA Staff
Working Paper 19-01, January 2019, revised October 2020 (artifact 0). FHFA working papers are
the authors' own, not the agency's position. Artifact 1 is FHFA's data release, version 4.0 of
June 2024. It has a balanced panel for 2012–2022 and pooled cross-sections at tract, ZIP,
county, CBSA, state and national level, for all single-family parcels.

## What was read

From the paper: the abstract, the data and method section, the land-share results for the
nation (p. 25) and Table 1. From the data: the Readme tab, and the county, CBSA and national
rows for Tarrant County, Dallas County, Dallas–Fort Worth–Arlington and the United States, both
panel and cross-section, read with openpyxl.

## What it establishes

- **Method.** Land value is "the appraised value of the house less an estimate of depreciated
  replacement cost of the housing structure", from about 21.4 million cost-approach appraisals
  submitted to Fannie Mae and Freddie Mac in 2012–2019. Only homes of effective age 15 years or
  less are used, because an option model shows value is close to land plus structure cost for
  about the first 20 years. [verified] The data release interpolates those estimates to all
  single-family parcels in CoreLogic's assessor file. [verified]
- **What a land share is.** "The land share is calculated as the aggregate 'as-is' land value
  divided by the aggregate 'as-is' property value for the geography" (Readme). [verified]
- **The nation.** The paper estimates the aggregate share at 38.2% in 2012 and 40.9% in 2019.
  Across 2,378 counties pooled, the median share is 18.2%, the 25th–75th percentiles
  14.1–24.6% and the 90th 33.6% (Table 1). [verified]
- **Tarrant County (FIPS 48439).** The share is 0.196 in the pooled cross-section; in the panel
  it is 0.223 in 2012, 0.208 in 2015, 0.225 in 2019 and 0.251 in 2022. The 2022 as-is property
  value is $380,900 and the land $391,100 an acre. The average lot is 10,870 ft² and the house
  2,070 ft² of interior floor. [verified]
- **Dallas County and the metro.** Dallas County is 0.336 pooled and 0.409 in 2022. Dallas–Fort
  Worth–Arlington (CBSA 19100) is 0.246 pooled, 0.275 in 2012 and 0.314 in 2022. The nation
  is 0.356 pooled, and 0.370 in 2012 and 0.399 in 2022 in the panel. [verified]

## What it does not establish

- **Multifamily or commercial land.** Every figure is for single-family parcels. [verified]
- **Old houses.** The estimates come from houses of effective age 15 years or less, interpolated
  to the whole stock. Where a house is near teardown, the paper's own model says land plus
  replacement cost overstates its value. [inference]
- **A seller's premium.** A land share splits value in current use; it says nothing of the
  price a landowner asks to sell. [inference]

## Defects

- **Nation, 2012.** The paper's text gives 38.2% and the June 2024 release's panel 0.370. The
  release is a later vintage, and the two need not agree. [inference]

## Currency

The paper was revised in October 2020; the data release is version 4.0, June 2024, through
2022. Retrieved 2026-11-11.
