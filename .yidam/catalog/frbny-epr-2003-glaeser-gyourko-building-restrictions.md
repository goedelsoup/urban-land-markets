---
name: frbny-epr-2003-glaeser-gyourko-building-restrictions
description: Glaeser and Gyourko, "The Impact of Building Restrictions on Housing Affordability", FRBNY Economic Policy Review 9(2), June 2003 — American house prices against construction costs, and the gap between hedonic and extensive-margin land prices read as an implicit zoning tax.
type: paper
obtained: true
ttl_days: 365
location:
  - kind: url
    value: https://www.newyorkfed.org/research/epr/03v09n2/0306glae.pdf
    description: full text as published by the Federal Reserve Bank of New York, 19 pages
artifacts:
  - sha256: ceca9d74ede4f52f49f8d3f00a3db90cf504036be5b5501eaaac5478d2bcbeb2
    bytes: 185826
    media_type: application/pdf
    retrieved: 2026-10-20
    from: 0
---

# Glaeser and Gyourko, FRBNY Economic Policy Review (June 2003)

## What it is

Edward L. Glaeser and Joseph Gyourko, "The Impact of Building Restrictions on Housing
Affordability", *Economic Policy Review* (Federal Reserve Bank of New York) 9(2), June 2003,
pages 21–39. It acknowledges a discussant, Brendan O'Flaherty, and is not a refereed journal
article. The NBER circulated an earlier version as Working Paper 8835 (2002),
"The Impact of Zoning on Housing Affordability", which was not read here. It is the earliest of
the three Glaeser–Gyourko price-against-cost papers in the corpus; Glaeser, Gyourko and Saks
(2005) and Glaeser and Gyourko (2018) are the others.

## What was read

- **The published article** (location 1), all 19 pages: the text, Tables 1–6, Charts 1–3 as
  extracted text, the appendix, endnotes 1–19 and the references. The PDF hash matches the
  artifact recorded here.

## What it establishes

Everything below is the paper's own report, unless marked otherwise. [verified]

- **Benchmark.** R. S. Means puts the cost of building a one-story economy-quality house at
  about $60 per square foot of living area, and an average-quality one at about $75, without
  land. The median detached owned home in the AHS has 1,704 square feet, so it would cost about
  $102,000 to $127,500 to build, against a 2000 Census median self-reported value of $120,000.
- **Distribution.** The 1989 and 1999 AHS give, for each unit, the ratio of value to
  construction cost. Values are cut 6% for owners' over-reporting and adjusted for
  depreciation (appendix).
  - Nationally, in central cities, 17% of units were valued below 90% of cost in both years,
    and 46% (1989) and 50% (1999) above 140% (Table 1).
  - In the West, 69% and 77% were above 140%; in the Midwest, 14% and 27%.
  - Across about forty central cities, the share above 140% correlates 0.82 between 1989 and
    1999; across thirty-seven suburban areas, 0.70.
  - The authors' reading: most American housing is priced near construction cost, a few
    places mostly in California and New York far above it, and some old cities such as
    Detroit and Philadelphia below it.
- **Framework.** A house with L units of land sells for P(L) = K + T + pL, where K is
  construction cost, p the free-market price of land and T an implicit tax from zoning. A
  within-metro hedonic regression on lot size estimates p, the *intensive* margin.
  (P(L) − K)/L estimates p + T/L, the *extensive* margin. If land is scarce, the two agree;
  if building is restricted, the second exceeds the first.
- **Land prices (Table 4).** For 26 metros in the 1999 AHS, each with at least about 100
  observations:
  - The hedonic price of land is mostly $1–2 per square foot where precisely estimated, about
    $11,000–22,000 for an extra quarter-acre. San Francisco's log-log estimate is $7.84.
  - The price less structure cost, per square foot of lot, is $14.57 in Chicago, $26.12 in San
    Diego, $32.33 in New York and $63.72 in San Francisco. A quarter-acre lot is then worth
    more than $140,000, nearly $285,000, slightly more than $350,000 and just under $700,000.
  - The text says the second is "in many cases" about ten times the first, so only about a
    tenth of land value comes from an intrinsically high land price.
  - Across the 26, one SD more mean house price ($82,239) goes with $13.82 more extensive-margin
    land price and $1.10 more log-log hedonic land price.
- **Density (Table 5).** Across 40 central cities in 1990, the log of land area per household
  is not significantly related to the share of homes above 140% of cost (−0.510, SE 0.451).
  It falls with median house price, with an elasticity of −0.565 (SE 0.225). With January
  temperature instrumenting the expensive share, the coefficient is +1.177 (SE 0.880). So
  warmer, dearer places do not house people more densely, which the scarcity view predicts.
  One SD warmer January (14.7°F) goes with $5.02 more extensive-margin land price and $0.47
  more hedonic price, and only the first is significant.
- **Regulation (Table 6).** The 1989 Wharton Land Use Control Survey gives the time from a
  rezoning application to a permit for a subdivision of under fifty single-family units, in
  five bands from under three months to over two years.
  - One band more goes with 0.150 (SE 0.051) more of the central-city stock priced above 140%
    of cost, and 0.112 (SE 0.044) with 1989 income and 1980s population growth controlled
    (N 40).
  - One band more goes with $6.796 (SE 3.048) more implied zoning tax per square foot of lot,
    T/L = column 3 less column 2 of Table 4 (N 22); logged, 0.50 log points.
  - Endnote 17: adding region dummies removes any significant correlation between the delay
    measure and the share of expensive housing.
- **Conclusion.** Where housing is expensive, the authors put the cause mainly on zoning and
  other building restrictions rather than on the cost of land, and call their evidence
  "suggestive, not definitive". They do not assess zoning's benefits and say these could
  outweigh its costs.

## What it does not establish

- **That regulation causes the gap.** The gap T/L is a residual: whatever separates price from
  structure cost plus marginal land, including any error in the cost or value data. [verified]
  The regulation evidence is cross-sectional correlation with a 1989 survey measure, and the
  paper itself notes that high land values may themselves create regulation. [verified] The
  delay correlation does not survive region dummies (endnote 17). [verified] How much of the
  gap regulation causes is [open].
- **That the hedonic price is the free-market price of land.** Endnote 11 discusses biases in
  both directions and argues that only an order-of-magnitude error could close the gap.
  [verified] That argument is the authors'; no estimate of the bias is given. [inference]
- **A national or a time-series result.** The land-price comparisons are one AHS year (1999),
  26 metros, owner-occupied single-unit homes with self-reported values. [verified]
- **Anything about rental housing or apartments.** Apartments are excluded, beyond one
  New York high-rise cost example. [verified]

## What else it holds, unread

- The trait prices in the hedonic regressions other than lot size, and the underlying
  regressions behind the standardized effects, which endnote 12 says are "available upon
  request".
- The census-based distribution of Glaeser and Gyourko (2001), which the paper says shows more
  cheap housing than the AHS.
- NBER Working Paper 8835 (2002), the earlier version.

## Defects

- **Land share of value.** Section 2 says that for homes priced 40% above economy-quality cost,
  land "is about 40 percent or more of the value", and about 20% against average-quality cost.
  [verified] A price of 1.4 times cost leaves 0.4/1.4 = 29% of value for land; against a cost
  20% higher, 0.167/1.167 = 14%. [verified] The text appears to give the markup as a share of
  cost, not of value. [inference]
- **San Francisco quarter-acre.** The text says homeowners there pay "almost $80,000" for an
  extra quarter-acre. $7.84 × 10,890 square feet is $85,378; $7.84 × 10,000 is $78,400.
  [verified] The figure appears to use 10,000 square feet, not the quarter-acre defined in
  endnote 9. [inference]
- **Column label.** Table 4 labels the R. S. Means-based land cost "(Intensive Margin)". The
  text calls that measure the extensive margin and the hedonic price the intensive one.
  [verified]
- **New York high-rise.** "Nearly $110" per square foot times 1,500 square feet is under
  $165,000; the text gives "about $166,500", which is $111. [verified] The difference is small.
- **Sample counts.** The text says the Wharton survey forces it to "the central cities of
  forty-five metropolitan areas"; Tables 5 and 6 use 40. [verified] The reason is not stated.
- **Philadelphia.** In Table 2 its central-city share below 90% of cost moves from 0.10 in 1989
  to 0.60 in 1999, and above 140% from 0.52 to 0.16. Endnote 7 attributes the 1989 figures to a
  small-sample basement bias. [verified]
- **"Elasticity".** The text calls the Table 5 coefficient on median house price an elasticity,
  but the table labels the variable as the price, not its log. [verified] Which is right is
  not stated.

## Cross-checks made here

- **Arithmetic.** [verified]
  - $75 × 1,704 = $127,800 and $60 × 1,704 = $102,240, as the text gives.
  - Quarter-acre values: Chicago $158,667, San Diego $284,447, New York $352,074, San Francisco
    $693,911, each as the text describes them.
  - $13.82/$1.10 = 12.6.
- **The "ten times" ratio.** Dividing column 3 of Table 4 by column 2 for the 25 metros with a
  positive log-log hedonic price gives a median of 11.3. The ratio is 5 or more in 17 and under
  3 in 4: Baltimore 0.9, Kansas City 1.2, Pittsburgh 1.8 and Houston 2.7. [verified] It is also
  high in cheap metros: Detroit 11, Cleveland 17, St. Louis 25, Minneapolis 25 and Dallas 26.
  [verified] So the ratio alone does not separate expensive from cheap metros; the paper's
  sharper evidence is that the extensive-margin price rises with house price and with
  January warmth far faster than the hedonic one. [inference]
- **Against Glaeser, Gyourko and Saks (2005).** That paper, in the corpus, does the same split
  for 21 metros in the 1998–99 AHS and finds a remainder of zero or under 10% of value in 12.
  [verified] It puts San Francisco's marginal land at about $4.10 per square foot, between this
  paper's linear $0.97 and log-log $7.84. [verified] The 2005 paper is the later and refereed
  version of this exercise, by two of the same authors and with the same data sources, so the
  two are not independent. [inference]
- **Against Glaeser and Gyourko (2018).** That paper assumes land at 20% of a lightly regulated
  house. This paper's own estimate is "probably 20 percent or less". [verified] The 2018
  assumption is therefore the authors' earlier estimate, not an independent one. [inference]

## Access constraints

Free from the Federal Reserve Bank of New York. The construction costs come from R. S. Means
Company's commercial cost books. No replication files were looked for.

## Currency

Published June 2003. The data end with the 1999 AHS and the 1989 Wharton survey; the same
authors' 2018 paper extends the price-against-cost series to 2013. No DOI was found for the
Review version, so Crossref was not consulted for corrections. Retrieved 2026-10-20.
