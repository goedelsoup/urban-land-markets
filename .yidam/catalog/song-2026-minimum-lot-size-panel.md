---
name: song-2026-minimum-lot-size-panel
description: Song 2026 working paper — a 1916–2025 panel of minimum lot sizes for 76,770 US census tracts, inferred from notches in the lot sizes of 92 million parcels.
type: paper
obtained: true
ttl_days: 365
location:
  - kind: url
    value: https://jaeheesong.com/assets/papers/zoning_data.pdf
    description: author-hosted full text, version of 1 September 2026
artifacts:
  - sha256: 59dc3b0b2c9b7a9f51a8f08343eafebc5abc1acbe22a6d0c677b62e74ba69308
    bytes: 483343
    media_type: application/pdf
    retrieved: 2026-10-20
    from: 0
---

# Song, "Measuring Minimum Lot Size Regulation from the Housing Stock" (working paper, 2026)

## What it is

Jaehee Song, "Measuring Minimum Lot Size Regulation from the Housing Stock", working paper,
version of 1 September 2026 (University of Colorado Boulder). It is not peer-reviewed, has no
DOI and no published version was found. It is the measurement companion to Song's 2025 *Journal
of Urban Economics* article (doi-10-1016-j-jue-2025-103784). The one location is the author's
own copy (artifact 0, 42 pages).

## What was read

All of it: text, Tables 1–4, the figures as far as text extraction carries them, and Appendices
B and C, including the description of the public release. Appendix Tables A1–A6 were skimmed,
not read. The released panel itself was not read: no download link was found on the author's
site on 2026-10-20, and the paper's first footnote says the panel "will be made publicly
available".

## What it establishes

All of the following are the paper's own reports. [verified]

- **Data.** ATTOM tax assessor records for 92.0 million single-family, attached and two-to-four
  unit parcels in 3,108 counties, as of April 2026, with historical assessments kept where lot
  size, year built, use or district name changed. The assessor gives a zoning district name for
  46.4% of single-family parcels; elsewhere the census block group stands in for the district.
- **Authorities.** Each parcel is assigned to the government that zones it under state enabling
  law: 30.5 thousand municipal authorities, with the county as residual authority for 29.8% of
  parcels.
- **Estimators.** A minimum is a notch in the distribution of constructed lot sizes, estimated
  in each district or block group and construction-vintage window with at least 30 parcels.
  Windows are 25 years wide through 1955 and 10 years thereafter, stepped every 5 years from
  1916. Three estimators are used: a structural break in the CDF (from Song 2025), a local
  density jump (after Cui 2024), and a "menu" mixture that allows several minimums on a grid of
  63 conventional values. Tuning parameters are set on a calibration split of the benchmarks.
- **Validation (Table 2).** Against Boston-area MAPC districts built since 1980 (92 with a
  documented minimum), the structural break estimate is within 10% of the statute in 66% and
  its median absolute log error is 0.010. In dated Cook County district-decades (156), 60% are
  within 10%, median error 0.076. The significance cutoff detects 59–61% of districts that have
  a documented minimum.
- **Detection without a statute.** 43% of MAPC districts and 72% of Cook County districts
  documented as having no minimum still clear the significance cutoff, because platting and
  developer conventions also make lot sizes bunch. The author concludes the estimates measure
  lot-size thresholds in the built stock, not proof that an ordinance produced them. Across
  disjoint windows, 38–39% of detected units keep the same estimated value.
- **Levels.** In the 2016–2025 window, the parcel-weighted median tract has an estimated
  minimum of about 7,800 square feet (geometric mean 9,400), and 8.5% of parcels are in tracts
  with a minimum of an acre or more. The tract median is about 10,500 in the Northeast, 10,000
  in the Midwest, 7,800 in the South and 7,000 in the West. Micropolitan and non-metro tracts
  have far larger minimums than metro ones (geometric means 21,800 and 39,100 against 10,000
  square feet).
- **Construction cohorts.** The parcel share in one-acre-plus estimation units rises from 2.3%
  in the 1916–1940 window to a peak of 17.0% in 1991–2000, then falls to 8.5% in 2016–2025. In a
  fixed set of 7,838 tracts with estimates in both 1941–1950 and 2016–2025, the series moves
  closely with the full one. The Northeast rises most.
- **Against the Wharton index (Table 4).** Across CBSAs, the 2016–2025 mean minimum has a
  Spearman correlation of 0.10 with the 2018 survey's density-restriction subindex (382 CBSAs)
  and 0.29 where the survey covers at least five municipalities (104). With the overall 2018
  index it is −0.22 and −0.33. The one-acre share for 2016–2025 is essentially uncorrelated with
  either.
- **Against the use mix.** Within CBSAs, tracts with larger minimums have a lower multifamily
  share (Spearman −0.30 for the mean, −0.34 for the one-acre share) and are no more
  single-family as a share of all parcels.

## What it does not establish

- **When rules were adopted.** The windows are construction cohorts, not adoption dates. Lots
  are often platted decades before they are built on, and ordinances may codify lot sizes
  already common. The author asks that the series be read as lot-size patterns across cohorts.
  [verified]
- **That a detected minimum is a zoning rule.** It may be a platting or developer convention,
  and false detection is likeliest before the 1960s, when more districts had no minimum.
  [verified] So the earliest windows, which bear most on regulation before the 2000s, are the
  least reliable. [inference]
- **Whether metro rankings of regulation held over time.** The paper reports national and
  regional series and a fixed-tract check on the national one-acre share. It gives no
  correlation of metro or tract rankings across windows. [verified] With the panel released,
  that correlation could be computed; it has not been. [inference]
- **Effects on prices or construction.** It is a measurement paper. [verified]
- **That a negative correlation with the Wharton index means looser places have larger
  minimums by design.** The author suggests other supply restrictions may be tighter where
  minimums are smaller. That is a reading, not a test. [verified]

## What else it holds, unread

The released panel (tract and CBSA panels by window, by property class and by estimator, and
state zoning-authority GeoPackages), once posted. Appendix Tables A1–A6. The menu estimator's
detail in Appendix B.

## Defects

- **The menu's best validation rate.** The introduction says the menu contains the statutory
  value within 10% "for up to 92% of MAPC districts", matching Table 2 (0.920). Section 3.2 and
  the conclusion say "up to 94%", which no row of Table 2 shows.
- **The cohort ratio.** The text calls the rise from 2.3% to 8.5% "a factor of 3.6"; on the
  rounded figures it is 3.7. This is within rounding.

## Cross-checks made here

- **Against Gyourko, Hartley and Krimmel (2021).** In their 890 communities answering both
  Wharton surveys, the share with a largest minimum of an acre or more rose from 25% to 35%
  between 2006 and 2018. Here the parcel share of new construction under one-acre-plus
  minimums fell from 17.0% (1991–2000) to 8.5% (2016–2025). [verified] The measures differ:
  theirs counts communities and their largest rule; this one weights by where building
  happened, and a large minimum that stops building drops out of it. [inference] So the two
  can both hold, and the second cannot be read as deregulation. [inference]
- **Against Song (2025, read in its 2021 version).** That paper assumed each district's minimum
  had held since the mid-1900s. Here, fewer than two in five detected units keep the same value
  across disjoint windows. [verified] That assumption is therefore weaker than the 2021 version
  allowed. [inference]

## Access constraints

Author-hosted working paper; no licence is stated. The assessor records are licensed from
ATTOM and are not released. The tract and CBSA panel is promised for public release, without
a date.

## Currency

A working paper, so it may be revised and its figures may change. Retrieved 2026-10-20; the
version read is dated 1 September 2026.
