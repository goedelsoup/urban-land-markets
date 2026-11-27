---
name: census-bps-methodology
description: US Census Bureau, Building Permits Survey — Methodology and Definitions pages, including how permit valuation is collected and imputed, and the Bureau's statement of how far that valuation is known to track the cost of construction.
type: document
obtained: true
ttl_days: 365
location:
  - kind: url
    value: https://www.census.gov/construction/bps/methodology.html
    description: the survey's methodology page, as published by the Census Bureau
  - kind: url
    value: https://www.census.gov/construction/bps/definitions.html
    description: the survey's definitions page, as published by the Census Bureau
artifacts:
  - sha256: 3a607d6ffce3db5532373634cade4e0a2547dc130f769355aef3162d3859b1a5
    bytes: 151113
    media_type: text/html
    retrieved: 2026-11-27
    from: 0
  - sha256: 179a5b093e40f12cb31e08c4467fbcf9e69bbd1a8e985ae5d049cd6a6f2462c9
    bytes: 68011
    media_type: text/html
    retrieved: 2026-11-27
    from: 1
---

# Census Building Permits Survey — Methodology and Definitions

## What it is

The Census Bureau's account of how the Building Permits Survey collects, imputes and publishes
the units authorized and the valuation declared on residential building permits. It is the
agency's own documentation, not a research paper. Fetched for what the Bureau says about permit
valuation against the true cost of construction.

## What was read

Artifact 0, the methodology page: its sections on the survey's design, nonresponse adjustment
and imputation, and the limits of the statistics. Artifact 1, the definitions page, for the
entry on valuation.

## What it establishes

- **What valuation is.** "The valuation is the estimated value of the residential structure as
  shown on the building permit." [verified] It is the structure's value as declared, so the
  land is not in it. [inference]
- **How a missing valuation is filled.** Offices that report units but no valuation have it
  imputed "based on the average cost per unit for the same type of structure and Census Region",
  and monthly place estimates multiply units by the most recent year's average valuation per
  unit of that structure type. [verified]
- **How far valuation tracks cost is not known.** Among the factors the Bureau lists as
  influencing the statistics: "Detailed evidence is lacking as to how closely the valuation
  recorded for building permit purposes approximates the dollar amount of construction work
  involved." [verified] And, elsewhere on the same page: "Because of the nature of the
  building permit application process, valuations may frequently differ from the true cost of
  construction." [verified] The agency that publishes the figure does not measure its gap to
  cost, and gives no direction or size for it. [verified]

## What it does not establish

Any measured ratio of permit valuation to construction cost, for a house or for an apartment
building, nationally or in Fort Worth. [open]
