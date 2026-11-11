---
name: census-c30-construction-spending-methodology
description: US Census Bureau, Construction Spending (Value of Construction Put in Place) — Methodology, including its fixed monthly progress patterns for private new single-family houses by month of start.
type: document
obtained: true
ttl_days: 365
location:
  - kind: url
    value: https://www.census.gov/construction/c30/pdf/methodology.pdf
    description: the methodology document, as published by the Census Bureau
artifacts:
  - sha256: fd14e516ad9aa96e2f122fbd5bf8bdc4dbe0cf396d574ea1bd7a47c453869c82
    bytes: 469341
    media_type: application/pdf
    retrieved: 2026-11-11
    from: 0
---

# Census Construction Spending — Methodology

## What it is

The Census Bureau's account of how it estimates the monthly value of construction put in place
(the C30 series): its target population, sampling frames, survey forms and estimation. It is
the agency's own methodology document, not a research paper. Fetched for the monthly progress
patterns it applies to new single-family houses, an observed spread of a house's cost over the
months after it starts.

## What was read

All of artifact 0: the survey design, sampling and maintenance sections, the federal sampling
table, the progress-pattern table and the response-rate analysis.

## What it establishes

- **How single-family spending is estimated.** "The estimated cost of all single units started
  is then distributed into monthly value put in place by applying fixed patterns of monthly
  construction progress." [verified]
- **The patterns.** A table of the percent of the value of houses started in each calendar
  month that is put in place in each of the twelve months from the start, where "Month of start
  is first month of activity". For a January start the shares are 15.8, 21.7, 21.0, 16.3,
  10.6, 6.1, 3.5, 2.0, 1.2, 0.8, 0.6 and 0.4%. For June to August starts the second month
  rises to 23.8%, and for autumn and winter starts the third and fourth months fall. [verified]
- **What the patterns imply.** Each column sums to 100. For a January start 37.5% is spent by
  the end of month two, 74.8% by month four and 91.5% by month six. At mid-month timing, the
  mean outlay falls about 2.8–3.0 months after the start. An even spread over the 7.4-month
  mean construction time would put it at 3.7 months. Spending peaks in month two and falls
  every month after. [inference]
- **Multifamily and nonresidential projects** are sampled and asked every month for the value
  put in place, until completion. No fixed pattern is applied or published for them. [verified]

## What it does not establish

- **One house's cost profile.** The pattern spreads a cohort of starts, slow houses with fast,
  so its long tail is partly houses finishing late, not late spending on a typical house.
  [inference]
- **When the patterns were measured, or from what.** The document states that they are fixed.
  It does not say when they were estimated or from which sample. [verified]
- **A profile for apartment buildings or commercial floor.** Those come from monthly reports,
  which the document does not tabulate. [verified]
- **Land, fees or finance.** The patterns cover the value of construction put in place.
  [inference]

## Currency

The document is undated. Retrieved 2026-11-11.
