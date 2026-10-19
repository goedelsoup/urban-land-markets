---
name: doi-10-1016-j-regsciurbeco-2008-12-002
description: Melo, Graham and Noland 2009, RSUE — a meta-analysis of 729 estimates of urban agglomeration elasticities from 34 studies, held from the authors' accepted manuscript.
type: paper
obtained: true
ttl_days: 365
location:
  - kind: identifier
    value: doi:10.1016/j.regsciurbeco.2008.12.002
    description: the identifier this entry was added by
  - kind: url
    value: https://spiral.imperial.ac.uk/bitstreams/2373717d-3585-4207-92dc-748edb3b05b9/download
    description: the authors' accepted manuscript in Imperial College London's Spiral repository (record 10044/1/14133), with Elsevier's author-version notice
artifacts:
  - sha256: 9c88710677b7f6903741893bf73f00cd6afec27662fcf0e33bc76adf68ace303
    bytes: 12924
    media_type: application/json
    retrieved: 2026-10-19
    from: 0
  - sha256: 7d8cfa623ab20dc913e59b6285c62aa06cca813247e6fb0d019edd10fa30361c
    bytes: 322142
    media_type: application/pdf
    retrieved: 2026-10-19
    from: 1
---

# doi:10.1016/j.regsciurbeco.2008.12.002

## What it is

Patricia C. Melo, Daniel J. Graham and Robert B. Noland, "A meta-analysis of estimates of urban
agglomeration economies", *Regional Science and Urban Economics* 39(3), 332–342, May 2009.
Peer-reviewed article. Held as the authors' accepted manuscript (artifact 1), deposited in
Imperial College London's Spiral repository with Elsevier's notice that it is the author's version
of a work accepted for publication. The published typeset version was not read.

## What was read

All 38 pages of the accepted manuscript (artifact 1), from its text layer: text, Tables 1–5 and
Appendix A. Figures 1–3 are scatter plots whose points the text layer does not carry. Crossref's
record (artifact 0) for authors, issue and pages.

## What it establishes

Per the accepted manuscript:
- **Sample.** 729 elasticities of productivity or wages with respect to urban size, density or
  market potential, from 34 studies whose data run from 1965 to 2002, collected to October 2008.
  Only unit-free elasticities are kept; urbanization, not localization, is the effect pooled.
- **Spread.** The 729 estimates run from −0.800 to 0.658: mean 0.058, median 0.041, standard
  deviation 0.115, 5th and 95th percentiles −0.090 and 0.292, interquartile range 0.068.
  Averaged by study, from −0.088 to 0.194, mean 0.043, median 0.037 (Table 2).
- **By country.** US: 184 estimates, mean 0.036, median 0.036. France 54, mean 0.039. Italy 43,
  mean 0.041. Japan 115, mean 0.048. UK/GB 254, mean 0.102, median 0.083; 230 of those come from
  six studies by Graham, one of the meta-analysis's authors (Table 1). By sector: services 134, mean 0.148; manufacturing 427, mean 0.040; whole
  economy 168, mean 0.031. By measure: density 158, mean 0.030; total size 292, mean 0.032; market
  potential or distance bands 279, mean 0.101 (Table 2).
- **Ciccone and Hall (1996).** Table 1 lists the AER article as 8 estimates, 1988 data only,
  cross-section, non-agricultural economy, mean 0.053, range 0.035 to 0.084.
- **Meta-regressions** (Table 4; OLS and study random effects, standard errors adjusted for
  within-study dependence; a Breusch–Pagan test does not reject pooled OLS). Against an
  elasticity the models predict at about 0.06:
  - controlling for workers' human capital lowers the estimate by 0.051 to 0.064, significant
    in every full-sample column;
  - service industries are 0.074 to 0.083 higher than the whole economy; manufacturing is not
    different;
  - including a localization measure lowers it by about 0.016 to 0.027; panel data by about
    0.026 to 0.033; area fixed effects by about 0.010 to 0.018;
  - instrumenting for reverse causality changes it by 0.000 to 0.005 in the full sample, which
    the authors read as endogeneity of agglomeration not being a major concern;
  - density and market-potential measures do not differ significantly from total size once the
    other controls are in;
  - against the US, France is 0.10 to 0.11 higher and Sweden 0.12 to 0.13 lower; China and Japan
    lower, Italy higher, at weaker significance.
- **Publication bias** (Table 5). On 187 preferred estimates from 27 studies, absolute elasticity
  rises with its standard error (slope 0.218, SE 0.093). The positive and negative slopes, 0.592
  and −0.351, are not symmetric (test 8.25), which the authors read as a bias towards larger
  positive estimates. A Card–Krueger test on 20 studies gives 0.25, rejecting 1.
- **Conclusion.** Estimates from one country, sector or design need not transfer to another.

## What it does not establish

- A single agglomeration elasticity. The mean of 729 estimates weights studies by how many
  estimates each reports; one study (Graham 2007b) supplies 108, about 15%.
- A causal estimate. It pools what studies report; its finding that IV makes no difference is
  about the IV estimates in this sample, whose instruments are mostly lagged population.
- Anything about land rents or prices. Every elasticity is of productivity or wages.
- Estimates published after October 2008.

## What else it holds, unread

The published typeset version, which may differ from the accepted manuscript.

## Defects

In the accepted manuscript:
- The text says models (1), (3), (5) and (7) use country dummies and (2), (4), (6) and (8)
  continent groupings. Table 4 puts the country dummies in columns (1), (2), (5) and (6) and the
  continent dummies in (3), (4), (7) and (8), with each pair OLS then random effects.
- The text says micro-level data has no noticeable effect; Table 4 column 3 gives 0.0342, marked
  significant at 10%.
- Table 1 prints Sveikauskas (1975)'s range as "[0.012;0124]".
- The PDF's title metadata reads "Modelling Heterogeneity Across Elasticities of Urban
  Agglomeration", not the article's title.

For the article, Crossref's record carries no `update-to`. Retraction Watch not checked.

## Access constraints

The published article at Elsevier is paywalled; Unpaywall and OpenAlex report it closed and list
no repository copy. The accepted manuscript is openly available from the authors' institutional
repository.

## Currency

Retrieved 2026-10-19. Reading the published version supersedes the figures above; a later
meta-analysis with more recent estimates makes this entry partial, and none was looked for.
