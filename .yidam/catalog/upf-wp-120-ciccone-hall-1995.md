---
name: upf-wp-120-ciccone-hall-1995
description: Ciccone and Hall, UPF Economics Working Paper 120 (May 1995) — productivity and the density of economic activity, the revision between NBER w4313 and the 1996 AER article.
type: paper
obtained: true
ttl_days: 365
location:
  - kind: url
    value: https://econ-papers.upf.edu/papers/120.pdf
    description: full text of Universitat Pompeu Fabra Economics Working Paper 120 (May 1995), a scan with no text layer
  - kind: url
    value: https://econ-papers.upf.edu/ca/paper.php?id=120
    description: UPF working-paper landing page, which records the published version
artifacts:
  - sha256: bc10e217779cd5ba5237410fcd1f66d5ce9f5c0acc5a7f60dee8142aa7137866
    bytes: 1572276
    media_type: application/pdf
    retrieved: 2026-10-19
    from: 0
  - sha256: e35abdd5aa7cbbf7b5a7b1e8fe379baac283b42a6d2eeece89509b6d75796a00
    bytes: 2644
    media_type: text/html
    retrieved: 2026-10-19
    from: 1
---

# Ciccone and Hall, UPF Economics Working Paper 120 (1995)

## What it is

Antonio Ciccone and Robert E. Hall, "Productivity and the Density of Economic Activity",
Universitat Pompeu Fabra Economics Working Paper 120, May 1995. It revises their NBER Working
Paper 4313 of April 1993 ([doi-10-3386-w4313](doi-10-3386-w4313.md)). The landing page
(artifact 1) records it as published in *American Economic Review* 86 (1996), pp. 54–70. This
is a working paper, not the AER text.

## What was read

The PDF (artifact 0), 44 pages, a scan with no text layer. It was read through OCR, and the
figures below were then checked against the page images where the OCR was unclear (Table 1's
fifth row; Tables 2 and 3 for New Hampshire and Oklahoma). The last pages are UPF's list of
its working papers and were only skimmed. Also the landing page. Not the AER article.

## What it establishes

- **Headline.** The abstract: "a doubling of employment density in a county increases average
  labor productivity by around 6 percent". The text ties this to the IV estimate θ = 1.06 and
  gives γ as "about 1.04", "a 4 percent increase of total factor productivity" per doubling.
- **Data.** 1988 only, where w4313 pooled 1988 and 1989. Output is Gross State Product less
  proprietors' income, at sellers' prices, with indirect business taxes excluded (BEA Staff
  Paper 42). Agriculture and mining are excluded from output and employment. States where
  mining is over 15% of the output measure are dropped: Alaska, Louisiana, West Virginia and
  Wyoming. The table notes give 46 states and Washington D.C. Education at the county level
  is average years of schooling from the 1990 Census of Population; at the state level it is
  hours-weighted years of schooling from the 1988 CPS.
- **Instruments.** Four, each a historical determinant of agglomeration: a railroad in the
  state in 1860 (Stover 1961), state population in 1850, state population density in 1880,
  and distance from the eastern seaboard. There is no deep-water-port instrument.
- **Table 1 (equation 24, county education).** θ with SE, then η with SE, then R²:
  - nonlinear least squares: 1.052 (.008), .410 (.396), .551;
  - eastern seaboard: 1.055 (.017), .460 (.51), .548;
  - railroad in 1860: 1.061 (.011), .330 (.450), .537;
  - population in 1850: 1.060 (.015), .350 (.510), .539;
  - population density in 1880: 1.051 (.019), .530 (.550), .549;
  - all four: 1.06 (.01), .060 (.82), .536.
- **State-level education (equation 25).** θ = 1.051 and η = .51 (SE .008, .45) by least
  squares; θ = 1.058 and η = .36 (SE .011, .49) by IV. Tables 2 and 3 and Figure 1 are
  evaluated at θ = 1.058. A footnote explains the small standard errors: at θ = 1 the model
  predicts zero slope, so small changes in θ mean large changes in the fitted relation.
- **Table 2.** GSP per worker runs from $44,488 (New Jersey) to $26,196 (South Dakota); the
  top-ten average is $38,782 and the bottom-ten $31,578.
- **Within-state density.** New York County is 22% more productive than New York State. The
  15 least dense counties produce on average less than half the output of a New York City
  worker. New York's average product would fall 19% if its employment were spread uniformly
  over its area, and Massachusetts's 15% at the national density.
- **Robustness (Tables 4–6).** Adding public capital in streets and highways (Holtz-Eakin
  1993): θ = 1.046 (.010) by least squares and 1.056 (.012) by IV, with public capital
  insignificant (.021, SE .015; .017, SE .023). Adding state density: θ = 1.047 (.018) and
  1.084 (.028), with no state effect (.005, SE .015; −.019, SE .023). Adding size:
  θ = 1.035 (.013) and 1.046 (.023), with a size term of 1.029 (.019) and 1.026 (.039); the
  authors read density as mattering more than size.
- **Equilibrium.** As in w4313, argued in words: workers' preferences over places, and land
  prices, sustain the density differences.

## What it does not establish

- **That the AER article carries these figures.** The landing page names the publication; the
  text read here is the May 1995 working paper.
- **That density causes the productivity gap.** Every instrument rests on the assertion that
  nineteenth-century agglomeration now matters only through where workers prefer to live. The
  paper states this and does not test it. Schooling is the only worker-quality control, and
  with all four instruments its coefficient is .06 (SE .82). [inference]
- **The abstract's "more than half of the variance".** No calculation in the text yields it.
  The nearest figures are the R² values of about .54–.55, which include education. [inference]

## What else it holds, unread

The closing pages list UPF Economics Working Papers 1–120; skimmed, not read.

## Defects

- New York County is 22% more productive than New York State here; w4313 said 18%. The
  revision does not explain the change, which follows from the new data and θ. [inference]
- Tables 2 and 3 disagree on two states' productivity: New Hampshire is $33,668 in Table 2 and
  $36,688 in Table 3; Oklahoma is $33,567 and $34,567. Checked on the page images; the scan
  reads as printed.
- Table 1's row label reads "Eastern Seabaord".
- Some OCR digits stay illegible where they were not rechecked by eye: the mining share in the
  excluded states reads "2]" percent.

## Access constraints

PDF and landing page open (checked 2026-10-19). The PDF is an image scan with no text layer.

## Currency

Retrieved 2026-10-19. A working paper superseded by its published version; the AER article is
what would make this entry's role stale.
