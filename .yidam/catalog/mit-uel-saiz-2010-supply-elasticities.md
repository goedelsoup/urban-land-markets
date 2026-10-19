---
name: mit-uel-saiz-2010-supply-elasticities
description: MIT Urban Economics Lab — Saiz (2010) housing supply elasticities by US metropolitan area, as a Stata file.
type: dataset
obtained: true
ttl_days: 365
location:
  - kind: url
    value: https://urbaneconomics.mit.edu/research/data
    description: the MIT Urban Economics Lab data page that lists the file under "Housing supply elasticities" and cites Saiz (2010)
  - kind: url
    value: https://drive.google.com/uc?id=1RnTT3f6w2LHjH7iPKnXqlTTkeHeMQ8ea&export=download
    description: the Stata file the lab page links to, hosted on Google Drive
artifacts:
  - sha256: 8fd7d97dcaa5cc6907c2d726d6f454441bfaac46e4017ff6b51b84ee20b58919
    bytes: 136752
    media_type: text/html
    retrieved: 2026-10-19
    from: 0
  - sha256: 8699efc85e76322494b804d9695727c0f6bd916a6a80ef2341e537c9a8520807
    bytes: 32800
    media_type: application/octet-stream
    retrieved: 2026-10-19
    from: 1
---

# MIT Urban Economics Lab — Saiz (2010) Housing Supply Elasticities

## What it is

A Stata file (format 113, 32,800 bytes) of housing supply elasticities for US metropolitan
areas. It is published by the MIT Urban Economics Lab, Albert Saiz's research group, on its data
page under the heading "Housing supply elasticities", with the citation Saiz (2010), *Quarterly
Journal of Economics* 125(3), 1253–1296 (doi:10.1162/qjec.2010.125.3.1253, catalogued
separately). The page links the file from Google Drive. Artifact 0 is the data page; artifact 1
is the file.

## What was read

The data page's entry for the file, and every row and variable label of the file: 269
observations and 11 variables, with no missing values. The paper itself was not read. Nothing
here says how the elasticities were estimated, beyond the variable labels.

## What it establishes

- One row per 1999-definition MSA, PMSA or NECMA, 269 in all, each with its code, its name, its
  2000 Census population and the variable labelled "Housing Supply Elasticity". Each row also
  carries the area-average Wharton Residential Land Use Regulation Index (WRLURI). Within a 50 km
  radius it gives the share of land with slope under 15%, the share not in oceans, the shares of
  open water and of woody and emergent wetland, and the share unavailable for development.
- Across all 269 areas the elasticity runs from 0.595 (Miami, PMSA) to 12.148 (Pine Bluff, AR),
  with a median of 2.259.
- The 95 areas with 2000 population over 500,000 run from 0.595 (Miami) to 5.453 (Wichita),
  with a median of 1.645; 20 of the 95 are below 1. The lowest after Miami are Los
  Angeles–Long Beach 0.627, Fort Lauderdale 0.654, San Francisco 0.662, San Diego 0.673 and
  Oakland 0.704. Boston (NECMA) is 0.858, Seattle 0.882, New York (PMSA) 0.759 and Chicago 0.811.
  Houston is 2.302, Dallas 2.175 and Atlanta 2.554.

## What it does not establish

- How the elasticities were estimated, over what years, or with what standard errors. The file
  carries point values only.
- Whether these are the elasticities the published article reports, or which sample its
  headline figures use. The file's 269 areas include many under 500,000.
- Any elasticity after 2000. The areas and populations are 1999–2000 definitions.

## What else it holds, unread

Nothing in the file went unread. The data page lists other datasets from the lab, which were not
fetched.

## Defects

- The file carries no data label, no notes and no units for the land-share variables.
  FLAT_SHARE_50_15 and S_LAND_50 appear to be percentages (they reach 100), and unaval and the lu
  variables appear to be fractions (they stay below 1). That reading is from the values, not
  from a stated unit. [inference]
- It is hosted on Google Drive, behind a link the lab page gives. The link may change without
  the page saying so.

## Access constraints

Published openly by the author's lab, with a citation to the article and no licence or terms
stated. This entry reports summary values and a few named areas. It does not reproduce the
table.

## Currency

Retrieved 2026-10-19. The file is a fixed companion to a 2010 article and is not expected to
change; a broken Drive link would make this entry stale.
