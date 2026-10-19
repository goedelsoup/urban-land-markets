---
name: doi-10-1016-j-regsciurbeco-2016-09-004
description: Ding, Hwang and Divringi 2016, RSUE — gentrification and residential mobility in Philadelphia, from credit-panel data 2002–2014.
type: paper
obtained: true
ttl_days: 365
location:
  - kind: identifier
    value: doi:10.1016/j.regsciurbeco.2016.09.004
    description: the identifier this entry was added by
  - kind: url
    value: https://www.philadelphiafed.org/-/media/frbp/assets/working-papers/2015/wp15-36r.pdf
    description: Federal Reserve Bank of Philadelphia working paper 15-36R (revised September 2016), full text
  - kind: url
    value: https://pmc.ncbi.nlm.nih.gov/articles/PMC5450830/
    description: NIH author manuscript of the journal article (PMC5450830), accepted and unedited, full text with tables
artifacts:
  - sha256: ccbf3779bffdf04b101e6cccf6b9b95b4f6f69de4b2f4b3a7bffd5a920eaca81
    bytes: 12954
    media_type: application/json
    retrieved: 2026-10-18
    from: 0
  - sha256: e0660f32664f2c17c01200fbeee226420314b2235dd3817a5af7c79db4add667
    bytes: 695004
    media_type: application/pdf
    retrieved: 2026-10-18
    from: 1
  - sha256: 0456640e41af477018732a38e8505a5229b21404efbee5d73a27d37b8e16da06
    bytes: 21312
    media_type: text/html
    retrieved: 2026-10-19
    from: 2
  - sha256: 3fd8dd71ce1549712d493ac91bbabdfa3aa2e1f4db2fd381264b55220078f1ca
    bytes: 273970
    media_type: text/html
    retrieved: 2026-10-19
    from: 2
---

# doi:10.1016/j.regsciurbeco.2016.09.004

## What it is

Lei Ding, Jackelyn Hwang and Eileen Divringi, "Gentrification and residential mobility in
Philadelphia", *Regional Science and Urban Economics* 61, 38–51, November 2016. A
peer-reviewed article. Location 1 is the Federal Reserve Bank of Philadelphia Working Paper
15-36/R, revised September 2016. Location 2 is the NIH author manuscript of the article
(PMC5450830): the accepted, unedited manuscript, which PMC marks as "Published in final
edited form as" the RSUE article.

## What was read

- The Crossref record (artifact 0). It carries no abstract.
- The working paper (artifact 1): the abstract, introduction, data and definition sections,
  and the residential-mobility results with Table 4.
- The author manuscript (artifact 3), in full: text, Tables 1–7 and the notes. Every figure
  given to three decimals in it was compared with the working paper's.
- Artifact 2 is not the article. It is a reCAPTCHA challenge page PMC served on the first
  fetch; the second fetch returned the manuscript.
- Not the publisher's typeset version.

## What it establishes

Per the author manuscript, which agrees with the working paper throughout:
- **Data.** FRBNY Consumer Credit Panel/Equifax records for adult Philadelphia residents,
  June 2002 to June 2014, followed quarterly.
- **Sample of tracts.** 56 of 184 tracts that were gentrifiable in 2000 are classed as
  gentrifying over 2000–2013.
- **Design.** Linear probability models with pooled years 2003–2004 and 2006–2014. Controls
  include risk score, age, household size, mortgage status, delinquency, distance to City
  Hall and universities, year dummies, and neighbourhood indicators. Table 4 has 209,989
  observations for the move regressions and 20,120 for destination among movers.
- **Overall.** Residents of gentrifying tracts are slightly more likely to move (0.004,
  significant at 0.05). Movers as a whole are no more likely to move to a lower-income tract
  (−0.002, insignificant).
- **Exit.** Low-score residents (score below 580 or no score) in gentrifying tracts are
  0.7 percentage points *less* likely to move than similar residents in non-gentrifying
  tracts (−0.007, significant at 0.01). The same holds for low-score residents without
  mortgages.
- **Destination.** Low-score movers from gentrifying tracts are 2.4 percentage points more
  likely to move to a lower-income tract (0.024, significant at 0.05). That is about 14.4%
  above the 16.7% base rate among movers from non-gentrifying tracts.
- **Who moves more.** Residents without mortgages, whom the authors take to be more
  advantaged renters, move 0.7 points more often in gentrifying tracts.
- **By intensity (Table 5, residents without mortgages).** Low-score residents are no more
  likely to move out under weak, moderate or intense gentrification. Under "continued
  gentrification" (tracts already gentrifying before 2000) they move 0.8 points more,
  significant only at 0.1. When they move, the excess chance of a downward move rises from
  2.9 points (moderate) to 4.4 (intense) and 4.8 (continued); it is insignificant under weak
  gentrification. Higher-score residents without mortgages move 4.5 points more under intense
  gentrification and about 2.9 points more under continued gentrification.
- **By period (Table 6).** Low-score residents without mortgages are about 1.6 points less
  likely to move in 2003–2007, and the gap is near zero in 2008–2010 and 2011–2014. Their
  excess chance of a downward move is significant only in 2011–2014.
- **Robustness (Table 7).** Restricting the comparison to non-gentrifying tracts within 0.5
  miles of a gentrifying one gives −0.9 points for exit and 3.1 for a downward move.
  Restricting to people with at least two credit accounts, whose addresses update more
  reliably, keeps the signs but shrinks both; the downward-move result loses significance.
  Dropping those aged 24 and under changes little.

## What it does not establish

- Causation. The gentrifying and non-gentrifying tracts are compared with controls; there
  is no exogenous variation. The authors say so.
- Tenure. It is inferred from mortgage status, and households are not observed directly.
  Race and ethnicity are not in the data.
- Moves within a tract, which the data cannot see.
- Anything outside Philadelphia. The authors point to its high vacancy and its property-tax
  assessment practice as features that may slow displacement there.
- Whether the typeset article differs from the accepted manuscript. Not checked.

## What else it holds, unread

The working paper's appendix. Results the authors mention but do not show: long-term
residents from 2006 on, and alternative gentrification measures.

## Defects

- In the manuscript's Table 6, the first row's three downward-move cells are garbled in PMC's
  rendering ("200.00074 2- 00.10026 * 200.01140"). The working paper gives 0.004, −0.026* and
  0.010.
- Artifact 2 is a challenge page, not the source (see What was read).
- Crossref's record carries no `update-to`. Retraction Watch was not checked.

## Access constraints

Crossref lists the Elsevier TDM licence; the journal copy is paywalled. The working paper is
freely available from the Philadelphia Fed. The PMC manuscript is open but PMC may serve a
reCAPTCHA page to automated clients (2026-10-19).

## Currency

Retrieved 2026-10-18 and 2026-10-19. Crossref counts 295 citing works.
