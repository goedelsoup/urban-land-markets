---
name: ecta-10876-data-and-programs
description: Ahlfeldt, Redding, Sturm and Wolf 2015, Econometrica 83(6) — the replication package "10876_Data_and_Programs", the MATLAB and Stata code and the data, including Berlin's block-to-block travel-time matrices, behind the paper's estimates and counterfactuals.
type: dataset
obtained: true
ttl_days: 365
location:
  - kind: url
    value: https://www.econometricsociety.org/publications/econometrica/2015/11/01/economics-density-evidence-berlin-wall/supp/10876_Data_and_Programs.zip
    description: the replication package on the Econometric Society's supplemental-material page, 3.8 GB, stored uncompressed
artifacts:
  - sha256: a14a4be33c3139790b7b5978a7615a743d9dcf0e1ebc3017ff404b08e208108d
    bytes: 3796789374
    media_type: application/octet-stream
    retrieved: 2026-11-11
    from: 0
---

# Ahlfeldt, Redding, Sturm and Wolf 2015 — replication data and programs

## What it is

The replication package for Ahlfeldt, Redding, Sturm and Wolf, "The Economics of Density:
Evidence from the Berlin Wall", Econometrica 83(6), 2015, posted as supplemental material by
the Econometric Society. It holds the MATLAB and Stata code and the data behind the paper's
tables, among them Berlin's block-to-block travel-time matrices for 1936, 1986 and 2006. It was
fetched to see whether a block's own density enters the spillover sums, in estimation and in
the counterfactuals, and what travel time a block has to itself.

## What was read

- The Readme's map from tables to directories: Table 5 to `section7/optimis`, Table 7 to
  `section7/counterfactual`.
- In `FinalBerlin/matlab/section7/`: `optimis/cprod.m`, `optimis/cres.m`,
  `counterfactual/cprod.m`, `counterfactual/cres.m`, `counterfactual/smodendog.m`,
  `counterfactual/cftualendog1.m` and `prepdata.m`. Also the `cprod.m` copies in
  `techappendix/sectionA3` and `sectionA5`.
- Two data files, `ttfinal_2006_ren.csv` (12,309 × 12,309) and `ttpublic_1936_div.csv`
  (10,782 × 10,782), read whole for the diagonal, with the first (identifier) column dropped
  as `prepdata.m` drops it.
- Not read: the Stata code, the other data, and the rest of the MATLAB.

## What it establishes

- **Estimation leaves the own block out.** `optimis/cprod.m` lines 31–33 compute
  `dd=exp(-delta.*distvar(Iwpl,Iwpl)); dd(logical(eye(size(dd))))=0; EUps=dd*(EHMT./EKM);`.
  `optimis/cres.m` lines 37–38 do the same for residences with `rr` and ρ. The technical
  appendix copies zero the diagonal too. [verified] This is the supplement's S.4.1 exclusion,
  in code. [inference]
- **The counterfactuals keep it.** `counterfactual/cprod.m` lines 21–22 compute the same `dd`
  and `EUps` with no zeroing, and `counterfactual/cres.m` likewise. `smodendog.m` line 68
  (`dd_ij=exp(-delta.*distvar(Ito,Ito))`) and line 71 (`cc_ij=exp(-rho.*distvar(Ifrom,Ifrom))`)
  zero nothing either. `cftualendog1.m` line 61 calls `smodendog`. [verified]
- **A block's time to itself is never zero.** Computed here from the files, which the paper
  does not report:
  - In the 2006 matrix the diagonal runs from 0.373 to 9.593 minutes, with a median of 0.9165
    and a mean of 1.021, and no zeros. [verified]
  - The median of each row's smallest off-diagonal entry is 2.417 minutes. [verified]
  - In the 1936 public-transport matrix the diagonal has a median of 0.650 and a mean of 0.753.
    [verified]
- **The weight that gives.** At the pooled δ = 0.3617 and ρ = 0.7595 per minute, e^(−0.3617 ×
  0.9165) ≈ 0.72 and e^(−0.7595 × 0.9165) ≈ 0.50. So a median block's own density weighs about
  0.72 in the counterfactual production sum and 0.50 in the residence sum, against 0 in
  estimation. [inference]

## What it does not establish

- **Why the two differ.** The code carries no comment on it, and neither the paper nor the
  supplement discusses it. [verified] Whether it is a choice or an oversight is [open].
- **How much the counterfactuals move with it.** Nothing here was rerun with the diagonal
  zeroed. [verified]
- **How the diagonal was built.** Supplement S.6.3 describes the travel-time construction
  between block centroids and says nothing of a block's time to itself. [verified] A positive
  diagonal is plausibly the access time from a block's edge to its own centroid, but that is a
  guess. [inference]

## Access constraints

Freely downloadable from the Econometric Society's supplemental-material page, with no
sign-in. It is 3.8 GB, stored uncompressed. Terms of reuse are those of the Society's
replication policy.

## Currency

Posted with the November 2015 issue. Retrieved 2026-11-11.
