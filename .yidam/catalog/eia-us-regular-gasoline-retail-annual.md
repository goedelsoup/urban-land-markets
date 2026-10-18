---
name: eia-us-regular-gasoline-retail-annual
description: EIA, US regular gasoline retail price (all formulations), annual average, dollars per gallon — series EMM_EPMR_PTE_NUS_DPG.
type: dataset
obtained: true
ttl_days: 365
location:
  - kind: url
    value: https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=EMM_EPMR_PTE_NUS_DPG&f=A
    description: the series' annual history page on the US Energy Information Administration's petroleum data site
artifacts:
  - sha256: cd2df42f62e8439f6b5a71d35fdc51a8290440f9e654ef60fb9642c6d8623993
    bytes: 6003
    media_type: text/html
    retrieved: 2026-10-18
    from: 0
---

# EIA US Regular Gasoline Retail Price, Annual

## What it is

US Energy Information Administration, "U.S. Regular All Formulations Retail Gasoline Prices
(Dollars per Gallon)". This is series EMM_EPMR_PTE_NUS_DPG as annual averages, from the EIA
petroleum data site. The weekly retail price survey it is built from is also published weekly and
monthly. Prices are nominal.

## What was read

The annual history page (artifact 0, HTML) as released 14 October 2026. It holds annual values
from 1992 to 2025.

## What it establishes

- The US annual average retail price of regular gasoline, all formulations, was $3.304 per gallon
  in 2024 and $3.097 in 2025. Earlier values: $3.519 in 2023, $3.951 in 2022, $3.008 in 2021 and
  $2.168 in 2020.
- 1990 and 1991 are marked NA; the series starts in 1992 at $1.087.

## What it does not establish

- How the price is surveyed or weighted. The methodology page was not read.
- Regional or metropolitan prices. Those are separate EIA series, not held here.
- Diesel or premium prices.
- Whether the figures include taxes. The page does not say; EIA's retail series are generally
  described as including them, but that was not read here. [inference]

## What else it holds, unread

The page links weekly and monthly views and an XLS download. None was fetched.

## Defects

None known.

## Access constraints

EIA data are public domain as a work of the United States government.

## Currency

Retrieved 2026-10-18; release date 14 October 2026, next release 20 October 2026. Annual values
for past years rarely change; 2026 will be added after the year ends. A TTL of 365 days reflects
that.
