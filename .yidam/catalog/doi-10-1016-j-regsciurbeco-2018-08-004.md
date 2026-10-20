---
name: doi-10-1016-j-regsciurbeco-2018-08-004
description: Twinam 2018, Regional Science and Urban Economics — Seattle's 1923 zoning, its variances and its 1957 revision against parcel land use in 1920, 1952 and 2015, separating the rule's own persistence from its early effect on land use.
type: paper
obtained: true
ttl_days: 365
location:
  - kind: identifier
    value: doi:10.1016/j.regsciurbeco.2018.08.004
    description: the identifier this entry was added by
  - kind: url
    value: https://tatetwinam.github.io/papers/Twinam_Seattle_zoning.pdf
    description: the published article as posted on the author's website
artifacts:
  - sha256: ba618363c2e162d51f0528db2401e2f45435dedcb60a713516f08f32b2f677c0
    bytes: 8243
    media_type: application/json
    retrieved: 2026-10-20
    from: 0
  - sha256: 92e401f1dbb39df1400a0a9d4cc13890806575754fd73e73b7e8ed082aa2de24
    bytes: 3259684
    media_type: application/pdf
    retrieved: 2026-10-20
    from: 1
---

# Twinam, "The long-run impact of zoning: Institutional hysteresis and durable capital in Seattle, 1920–2015" (2018)

## What it is

Tate Twinam, "The long-run impact of zoning: Institutional hysteresis and durable capital in
Seattle, 1920–2015", *Regional Science and Urban Economics* 73 (2018), 155–169. Peer-reviewed.
Read from the published version as posted on the author's website (location 1).

## What was read

All of it: text, Tables 1–14, the appendix on identifying assumptions and footnotes. The
figures are maps and a causal diagram, which were not read beyond their captions.

## What it establishes

All of the following are the paper's own reports. [verified]

- **Data.** Seattle City Planning Commission land-use surveys for 1920 and 1952, digitized at
  the parcel level, and King County parcel use for 2015. The 1923 use-zoning map, a 1953 survey
  of variances granted since 1923, and the 1957 comprehensive rezoning. Controls are 1920
  enumeration-district and 1950 tract demographics, streetcar lines (1915 and 1941), rail and
  highway distances, distances to the CBD, coast and Seattle Center, and the Denny regrades.
- **Samples.** Thirteen central neighbourhoods. The "comprehensive" sample is all 882 parcels
  in part of Lower Queen Anne; the "land use change" sample is 2,270 parcels that changed use
  between 1920 and 1952 in a wider area. No parcel in either got single-family or heavy
  industrial zoning; the comparison is multifamily against business, commercial and
  manufacturing zoning.
- **Method.** Linear probability models with standard errors clustered by block, read causally
  under stated no-confounding assumptions, and sheaf coefficients to compare blocks of
  covariates. Conditioning on 1952 land use and 1950 demographics is used to separate zoning's
  effect through early land-use change from the persistence of the rule itself.
- **Early effects.** Conditional on 1920 traits, business, commercial or manufacturing zoning
  raises the probability that a vacant parcel converts to business, commercial or industrial
  use by 46–71 points, relative to residential conversion (Table 8).
- **Compliance.** 3.4% of parcels were zoned to prohibit their existing use, and 11.6% of those
  had a variance by 1953. Of the 901 parcels vacant in 1920, 9.8% were developed against the
  ordinance by 1952, and a quarter of those received a variance. Of 153 parcels in conflict in
  1953, 38.6% were rezoned to match in 1957. Overall 7.7% of parcels had a variance by 1953, and
  most variances loosened zoning: 11.2% were downzonings.
- **The rule persisted.** Conditional on 1952 land use, 1950 demographics and the 1941 streetcar
  network, 1923 manufacturing zoning raises the probability of 1957 manufacturing zoning by 46
  points (2,270 parcels) to 62 points (882). Business or commercial zoning in 1923 raises the
  chance of business or commercial zoning in 1957 by up to 31 points. In sheaf terms, 1923
  zoning weighs about twice as much as 1952 land use, while geography and transport weigh more
  than either (Table 12).
- **Long run.** 1923 zoning predicts 2015 commercial, mixed and industrial use (Table 13).
  Conditioning on the 1950s variables shrinks the zoning sheaf coefficient little in the
  comprehensive sample and by 22–61% in the change sample, but the effect stays significant in
  most specifications (Table 14). The author reads the remainder as legal hysteresis.

## What it does not establish

- **Prices or construction quantities.** None are measured. [verified]
- **Causal effects free of selection.** Every estimate conditions on observables; there is no
  border or other quasi-experimental design. [verified] The author tests one implication, that
  1920 traits should not predict outcomes given 1950s controls, and 1920 demographics fail it,
  which he attributes to different census variables. [verified]
- **Anything about single-family zoning.** None was assigned in the sample. [verified]
- **That the rule's persistence is the residual after conditioning.** The split assumes no
  unmeasured short-run mediator, such as durable buildings or tenants, carried 1923 zoning
  into 2015 other than those controlled. [inference]
- **Beyond central Seattle**, or for metro rankings of regulation. [inference]

## What else it holds, unread

Figures 1–5 and A1, which are maps and diagrams. The author posts 1923 use, area and height
zoning shapefiles for Seattle on his data page; they were not downloaded.

## Defects

- **Variance rates.** Footnote 14 gives variances by 1953 of 15.9% (comprehensive sample) and
  6.2% (change sample); Table 1 gives 0.166 and 0.065.

## Cross-checks made here

- **Text against tables.** The 31- and 62-point persistence figures match Table 12 (0.313,
  0.618). The 19-point mixed-use effect matches Table 14 (0.191). The sheaf shrinkages of 22%,
  29–43% and 61% match Tables 13–14 (0.116 to 0.091; 0.089 to 0.063 and 0.122 to 0.070; 0.077
  to 0.030). "Roughly twice as important" spans 1.8 to 2.7 times across Table 12's four models.
  [verified]
- **Counts.** The text's 1,224 single-family parcels equal 394 + 1,007 − 177 from Tables 4 and
  5, where 177 is the comprehensive sample's single-family parcels that changed use and so
  appear in both samples. The same reckoning gives 899 vacant parcels against the text's 901.
  [verified]
- **Against Shertzer, Twinam and Walsh (2018).** In Chicago the 1923 map predicts the 2012 map,
  and land use moved towards the map. Here the same holds in a second city, with the added
  finding that the map's persistence was not just a record of the land use it produced.
  [verified] Both rest on observed controls. [inference]

## Access constraints

Elsevier, all rights reserved; the article is paywalled at the publisher. The author's posted
copy is the published version. The historical land-use and variance data are digitized from
Seattle Municipal Archives maps and are not released, except the zoning shapefiles.

## Currency

Published in 2018 and the version read is final. Retrieved 2026-10-20.
