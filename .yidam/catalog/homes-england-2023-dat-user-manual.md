---
name: homes-england-2023-dat-user-manual
description: Homes England, Development Appraisal Tool — User Manual, version 4.1, January 2023; the manual for the agency's monthly cash-flow residual appraisal spreadsheet.
type: guidance
obtained: true
ttl_days: 365
location:
  - kind: url
    value: https://assets.publishing.service.gov.uk/media/646b8a11a726f60013cebbcc/Development_Appraisal_Tool_User_Manual__version_4.1.pdf
    description: the PDF on GOV.UK's asset store
artifacts:
  - sha256: 5cd6a8d90c0e64b243fd80490ca57f13d3e9f24c1427d421507f90b15073d013
    bytes: 787410
    media_type: application/pdf
    retrieved: 2026-11-05
    from: 0
    readings:
      - sha256: e1880ab2b12da99b7e4f3ff6f3d50bd5fbd726078f31c4ceca519750deb73bc0
        media_type: text/plain
        by: pdf-extract 0.12.1
---

# Homes England Development Appraisal Tool — User Manual v4.1

## What it is

Homes England, *Development Appraisal Tool — User Manual*, version 4.1, January 2023 (artifact
0, 29 pages, marked OFFICIAL). It is the manual for the agency's spreadsheet residual
appraisal (DAT), formerly the Homes and Communities Agency's. Local authorities, developers
and the agency use the tool to assess the viability of housing and mixed schemes in England.
It describes how the tool computes, not what values to enter.

## What was read

From the text layer, sections 2–5: purposes and principles, how the model works, the inputs
(site, phasing, costs, fees, finance, return) and the outputs. Section 6 on scenarios and
sensitivity and the version log were skimmed. The figures are screenshots, which the text layer
does not carry.

## What it establishes

- **Two modes.** In "deficit/surplus" mode, land value and developer profit are inputs and the
  surplus is the output. In residual land value mode, land value is the output that makes the
  surplus zero (section 2.1–2.2).
- **A monthly cash flow.** "The development appraisal tool operates on a monthly cash-flow
  basis" over at most 240 months. The appraisal date is "day 0", and each entered date falls
  in a month counted from it (sections 3.1, 4.2 and 4.4).
- **When flows fall.** "All costs and revenues cash profiles are 'flat lined'" between their
  entered start and end dates, so they are spread evenly by month. Several phases with
  different sales rates may be used to approximate a sales curve (sections 4.3–4.4). Building
  fees "will be phased 50% at construction start, 50% spread across build" (section 4.9). By
  default the land payment is "fully paid at the date of valuation", and it may instead be a
  schedule of up to 12 stage payments (section 4.2). By default the developer's return is
  realized "at the end of a scheme"; for long phased schemes it may be spread (section 4.14).
- **How finance compounds.** The interest rate "is applied to the net cumulative negative cash
  balance on the scheme as a whole each month". A credit rate applies to positive balances and
  is "generally the same as the debit interest charge" (section 4.12). The surplus at
  completion "is then discounted back to the scheme start date ... using the interest rate", as
  "industry norm" (section 5). Where costs and values are current, it cites RICS for "a net of
  inflation finance rate", "much lower than a bank rate" (section 4.12).
- **Fees.** Architect, quantity surveyor, project management and building control fees are
  entered "as a percentage of building costs", not applied to external works (section 4.9). No
  default is given.
- **Inflation.** Schemes of five years or less are typically valued at current costs and prices
  (section 4.3).

## What it does not establish

- Any value for the interest rate, fees, build period or developer return. The manual says
  these "will vary over time and according to the organization".
- Whether the monthly rate is the annual rate divided by twelve or its compounded equivalent.
  The manual does not say.
- Practice outside the tool, or outside England.

## What else it holds, unread

Section 6 on scenarios and sensitivity, read only in passing. The spreadsheet itself, whose cell
notes the manual says hold "precise definitions", was not fetched.

## Defects

Typographical only ("bee be", "isthen", "mixc hange").

## Access constraints

Published on GOV.UK by Homes England. Crown copyright, presumed under the Open Government
Licence; no licence is stated in the manual.

## Currency

Retrieved 2026-11-05. Version 4.1, January 2023.
