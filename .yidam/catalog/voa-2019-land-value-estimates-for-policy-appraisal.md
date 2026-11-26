---
name: voa-2019-land-value-estimates-for-policy-appraisal
description: Ministry of Housing, Communities and Local Government and the Valuation Office Agency, Land value estimates for policy appraisal 2019 — typical residential and industrial land values per hectare by local authority in England, agricultural by Local Enterprise Partnership, and office land values by town, at April 2019, with the guidelines for their use.
type: dataset
obtained: true
ttl_days: 365
location:
  - kind: url
    value: https://assets.publishing.service.gov.uk/media/5f770df5d3bf7f7c30a588c6/VOA_land_values_2019.xlsx
    description: the workbook on gov.uk
  - kind: url
    value: https://www.gov.uk/government/publications/land-value-estimates-for-policy-appraisal-2019/land-value-estimates-for-policy-appraisal-2019-guidelines-for-use
    description: the guidelines for use, with the VOA's note on method, as an HTML page on gov.uk
artifacts:
  - sha256: aeef9cb7a935e3fb8a8f1891001f4eb97608363919cfe4d9cff80e1f23a1a1ab
    bytes: 61890
    media_type: application/vnd.openxmlformats-officedocument.spreadsheetml.sheet
    retrieved: 2026-11-10
    from: 0
  - sha256: cc3067bd7881428056682220841a269d8d10da52f8242bb5d65ae0836ea3d987
    bytes: 80605
    media_type: text/html
    retrieved: 2026-11-10
    from: 1
---

# VOA Land Value Estimates for Policy Appraisal, 2019

## What it is

A workbook of typical land values for England at April 2019, prepared by the Valuation Office
Agency for MHCLG for use in policy appraisal under the Treasury's Green Book, with a page of
guidelines and the VOA's note on method. Five sheets: residential and industrial land per
hectare for each local authority, agricultural land per hectare for each Local Enterprise
Partnership, and office land per hectare and per square metre for edge-of-centre and
out-of-town sites by town.

## What was read

Artifact 0, the workbook, read by openpyxl: every sheet's headings and notes, and every value
row, summarized below. Artifact 1, the guidelines page, whole.

## What it establishes

The method and values are the VOA's own. [verified]

- **Residential values are residuals, on a hypothetical scheme.** "The valuations have been
  undertaken using a truncated residual valuation model", deducting build cost, developer
  profit, marketing, fees and finance from the scheme's sale value. The scheme is 100% private
  housing with no affordable housing, CIL excluded, full planning consent assumed, no grants. The
  site is 1 hectare with a net developable area of 80% outside London, "35, two storey, 2/3/4 bed
  dwellings with a total floor area of 3,150 square metres". Where the model gives no positive
  value, a floor value of £370,000 per hectare outside London is used.
- **They are not market prices.** "These values are not indicative of the market value of land,
  for example they exclude any developer contributions which would be required in order to
  develop a residential site. Therefore we would expect the market price to be substantially
  lower than the values in the spreadsheet."
- **Industrial land** is valued for "a typical urban, brownfield location", with use "restricted
  to industrial/warehouse and full planning consent is in place". **Agricultural land** is one
  value per LEP, and "Figures exclude and uplift from 'pony paddock' market or hope value".
- **Offices** are hypothetical sites: out of town, 1 hectare, 3 storeys, 10,187 m² net; edge of
  the CBD, 0.12 hectares, 4 storeys, 4,106 m² net. Values are per hectare and per square metre
  of gross internal area.
- **The values,** in pounds per hectare, summarized from the workbook here:

  | Use | Areas | Lower quartile | Median | Upper quartile | Range |
  |---|---|---|---|---|---|
  | Residential, outside London | 293 authorities | 1,172,500 | 2,130,000 | 3,767,500 | 370,000–9,280,000 |
  | Residential, London | 33 boroughs | 12,587,500 | 21,310,000 | 39,787,500 | 7,610,000–161,475,000 |
  | Industrial, outside London | 293 authorities | 425,000 | 600,000 | 1,075,000 | 135,000–2,700,000 |
  | Industrial, London | 33 boroughs | 4,250,000 | 4,500,000 | 6,000,000 | 4,000,000–6,000,000 |
  | Agricultural | 38 LEPs | 21,562.5 | 23,000 | 25,000 | 16,000–26,000 |

  The quartiles are the catalog's arithmetic on the workbook's rows (Python's
  `statistics.quantiles`), not figures the VOA reports. [verified]

## What it does not establish

- **A site's existing-use value.** The publication never calls any of its values an existing-use
  value. [verified] Industrial and agricultural values price land in a use it already has, so
  they serve as typical benchmarks for a brownfield and a greenfield site in its current use.
  The residential values are residuals for a new use, the other side of the same comparison.
  [inference] The guidance says a known value for a specific site should be used over these.
  [verified]
- **A landowner's premium.** Nothing here prices what an owner requires above current-use value
  to sell. [verified] The gap from industrial to residential land, a median of £600,000 against
  £2,130,000 outside London, bounds the uplift from permission for housing, not the premium.
  [inference]
- **Market prices.** Residential values are hypothetical and, by the VOA's own expectation,
  above market. [verified]
- **Floor value of commercial space.** Office values are site values, per hectare or per square
  metre of floor built on the site, not prices of finished floor. [verified]
- **Any place outside England, or any date but April 2019.** [verified]
