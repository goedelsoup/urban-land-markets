---
name: nahb-adc-financing-survey-2026q2
description: National Association of Home Builders, Survey on Acquisition, Development & Construction Financing, Second Quarter 2026, August 2026 — builders' and developers' reports of the term, loan-to-value, contract rate, points and effective rate of a typical AD&C loan, with history tables.
type: document
obtained: true
ttl_days: 90
location:
  - kind: url
    value: https://www.nahb.org/-/media/NAHB/news-and-economics/docs/housing-economics/adc-survey/adc-survey-report.pdf
    description: NAHB's address for the latest quarter's report; the quarter it serves changes, so the artifact's retrieval date says which one was read
artifacts:
  - sha256: eba50aa0ece75046f64d2bdd734324529fda079233c69efdedadb7865a1ff88c
    bytes: 1479843
    media_type: application/pdf
    retrieved: 2026-11-10
    from: 0
    readings:
      - sha256: d1ed39696970cf6739d9bd8e445dcc5ea5b8dfab9151faddb37511ce4236fd75
        media_type: text/plain
        by: pdf-extract 0.12.1
---

# NAHB Survey on AD&C Financing — Second Quarter 2026

## What it is

The National Association of Home Builders' quarterly Survey on Acquisition, Development &
Construction Financing, for the second quarter of 2026, published August 2026 and based on 100
responses from builders and developers. For a typical loan of each of four kinds (land
acquisition, land development, speculative single-family construction, pre-sold single-family
construction) it reports the term, loan-to-value and loan-to-cost ratios, contract rate, initial
points and an effective rate, with seven quarters of history. It also reports the availability
of credit, as a net easing index, against the Federal Reserve's survey of lenders.

## What was read

Reading 0 of artifact 0, the extracted text: the executive summary (pages 1–2), the
footnote defining the effective rate (Exhibit 9), and the history table of the typical loan,
Q4 2024 to Q2 2026. The availability, source-of-credit and respondent-profile exhibits were
not read.

## What it establishes

The figures are the survey's own, for the second quarter of 2026, with the first quarter in
brackets. [verified]

| Typical loan | Term, months | LTV % | Contract rate % | Points % | Effective rate % |
|---|---|---|---|---|---|
| Land acquisition | 17.87 | 72.12 | 7.77 (7.42) | 1.05 (0.50) | 10.43 (9.36) |
| Land development | 23.71 | 65.97 | 8.09 (7.27) | 1.05 (0.50) | 12.59 (10.15) |
| Speculative single-family construction | 16.53 | 69.15 | 7.28 (7.31) | 0.85 (0.62) | 11.82 (11.22) |
| Pre-sold single-family construction | 15.57 | 75.62 | 7.01 (7.19) | 0.71 (0.55) | 11.67 (11.68) |

- **The effective rate is a constructed IRR.** "The effective interest rate is calculated as
  the internal rate of return to the lender under the assumed monthly schedule of loan draws
  and payments. Acquisition loans assume all of the loan is drawn in the first month and paid
  off in 12th month. Development loans assume the loan is drawn in equal increments from month
  1 though month 12 and paid off in month 13. Construction loans assume 12 percent of the loan
  is drawn in the first month, and the balance drawn in equal increments from month 2 through
  month 7. The loan is paid off in month 8 (for pre-sold construction) or 9 (for speculative
  construction)."
- **Credit was tightening.** The net easing index read −12.0, the eighteenth consecutive
  quarter of net tightening reported by builders; the Federal Reserve's lenders' index read
  +3.7.
- On all four kinds of loan the effective rate was over 0.6 percentage points above its level
  at the end of 2025.

## What it does not establish

- **The cost of all the capital in a scheme.** These are debt rates on the share a lender
  advances, 66–76% of value. The equity behind the rest, and the return it requires, are not
  surveyed. [verified] A blended finance rate on the whole cost would sit above the debt rate
  if equity costs more, and by how much is not held here. [inference]
- **When building costs fall.** The draw schedules are NAHB's assumptions for computing the
  effective rate, not observed draws. [verified] They are a front-loaded profile for
  construction loans, 12% in month one and the rest over six months, but they are not evidence
  that real projects draw that way. [inference]
- **A rate that annualizes like a contract rate.** The effective rate folds the points into a
  loan repaid within 8–13 months under the assumed schedule. On a real loan of the reported
  term, 16–24 months, the points would weigh less. [inference]
- **Representativeness.** 100 responses from builders and developers, whom the summary calls
  "NAHB builders and developers". The loan terms are national; region appears only in the
  respondents' profile (Exhibit 33), not against the rates. [verified] How the respondents were
  drawn is not stated in what was read. [open]
