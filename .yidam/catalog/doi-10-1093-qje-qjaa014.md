---
name: doi-10-1093-qje-qjaa014
description: Heblich, Redding and Sturm 2020, Quarterly Journal of Economics — what steam railways did to where Londoners lived and worked, to commuting into the City and to the value of land and buildings across Greater London from 1801 to 1921, read through a quantitative urban model, and held through the authors' September 2018 CEP discussion paper in LSE Research Online.
type: paper
obtained: true
ttl_days: 365
location:
  - kind: identifier
    value: doi:10.1093/qje/qjaa014
    description: the identifier this entry was added by
  - kind: url
    value: https://researchonline.lse.ac.uk/id/eprint/91695/1/Heblich_The-making-of-the-modern-metropolis_Author.pdf
    description: the authors' CEP Discussion Paper 1573 (September 2018), from LSE Research Online
  - kind: url
    value: https://www.princeton.edu/~reddings/pubpapers/MMM-QJE-2020.pdf
    description: the published article, as downloaded from the journal and posted on Redding's website
artifacts:
  - sha256: 3655219185a3f63a5d63f18b3d45c7c97224294c825260e64780a38e298b40c0
    bytes: 26362
    media_type: application/json
    retrieved: 2026-10-20
    from: 0
  - sha256: f0ec7232f2952ebb493a893a4b22352df539fa3f32b83b73de1bc746d8e3ca64
    bytes: 2518626
    media_type: application/pdf
    retrieved: 2026-10-20
    from: 1
  - sha256: d542d37d16a126e7773c75d9be2e398c1117dac12243ac56c00696cb06754f24
    bytes: 1744111
    media_type: application/pdf
    retrieved: 2026-11-11
    from: 2
---

# Heblich, Redding and Sturm, Quarterly Journal of Economics 135 (2020)

## What it is

Stephan Heblich, Stephen J. Redding and Daniel M. Sturm, "The making of the modern metropolis:
evidence from London", Quarterly Journal of Economics 135(4): 2059–2133, 2020, a peer-reviewed
article. It is held through an earlier version: the authors' CEP Discussion Paper 1573 in LSE
Research Online (location 1), dated September 2018, 54 pages. The paper builds a parish and
borough dataset for Greater London from 1801 to 1921. It asks what steam railways, the first
fast commuting technology, did to where people lived and worked. It answers first with an event
study of parish population and then with a class of quantitative urban models estimated from
the 1921 census matrix of commuting between boroughs.

## What was read

- **The discussion paper** (location 1), all of it: the text, the footnotes, the references
  and Tables 1–3. Read as extracted text; Figures 1–14 (maps and time series) were read only
  through their captions and the text that describes them.
- **The published abstract**, from the Crossref record.
- **The published article** (location 2, artifact d542d37d), as extracted text. Read for the
  structural estimates in Sections V–VI: the gravity table, the Fréchet calibration, the
  specification of the agglomeration forces and their 2SLS estimates, and the counterfactual
  losses. The event study and the backcasting were not re-read against it.
- **Not read:** the web appendix, which holds
  the isomorphisms, the proofs, the data construction (Section G), the floor-space calibration
  (G.9), the construction costs (G.10) and the closed-city results (E.3).

## What it establishes

Everything below is the discussion paper's own report. [verified]

- **The data.** Population by parish from every census 1801–1921, on 283 constant parishes in
  Greater London for 1801–1901 and on 1921 boroughs for the model. The 1921 census is the first
  to report the full matrix of commuting between boroughs; 96% of those working in Greater
  London lived there. Property value is the rateable value, the annual rent a tenant might
  reasonably pay for land and buildings net of repairs and insurance. It covers almost all
  property, but not roads, railways, Crown property or places of worship. Schedule A income-tax
  values are used where available. Local-authority and Poor Law rates and income-tax property
  values fill the gaps, scaled by their ratio to the London County Council's Schedule A series.
  Values exist for ten years from 1815 to 1921 and are interpolated to census decades.
- **The City of London.** Its night population was about 130,000 until 1851 and fell about 90%
  to 13,709 by 1921, while Greater London grew from 2.69 to 7.39 million. The City's day
  population, from its own day censuses, rose over the same years. Its share of Greater London's
  rateable value fell from about 14% to 9% in the early 19th century, rose to 11% after 1851 and
  then fell again.
- **The event study (Table 1).** Log parish population on parish and year effects and railway
  treatment by decades since a parish's first station, overground or underground, 1801–1901,
  3,113 parish-years, standard errors clustered on borough:
  - Without parish trends, the treatment effect rises from 0.625 log points after 10 years to
    2.722 after 60 or more.
  - With parish trends, from 0.114 (SE 0.041) to 1.326 (SE 0.290).
  - The six pre-station coefficients with trends are −0.048 to −0.109, none significant.
  - In the City of London the effect is reversed: with trends, β + γ is 0.164 − 0.287 = −0.123
    after 10 years and 0.632 − 1.459 = −0.827 after 30. The City's pre-station terms are not
    significant either.
- **Parish by parish (Figure 8).** Each parish's change in relative population growth, from
  the 30 years before its first station to the 30 after, averages −0.56 log points within 5km of
  the Guildhall and +0.19 beyond. The difference is significant.
- **Commuting gravity (Table 2).** On 3,023 positive 1921 flows between different boroughs,
  log commuting probability falls with log least-cost travel time with elasticity −3.016 by OLS
  (R² 0.834) and −3.352 (SE 0.048) by 2SLS. Travel time is built from speeds of 21 mph by
  overground rail, 15 by underground, 6 by omnibus or tram and 3 on foot. It is instrumented by
  log straight-line distance (first-stage F 9,738). Adding the squared instrument, zone-pair
  fixed effects and distance-quintile fixed effects gives −3.352, −3.449 and −3.502, and the
  Hansen test does not reject (p 0.59, 0.78, 0.21). With the Fréchet shape ε = 3 taken from
  Bryan and Morten and from Galle, Yi and Rodríguez-Clare, the elasticity of commuting cost to
  travel time is φ = 1.12.
- **Backcasting.** Conditioning on observed population and rateable values, the model class
  recovers unobserved workplace employment back to 1831. It does not need productivity,
  amenities, floor-space supply or agglomeration. Two checks are against data not used in
  estimation:
  - It predicts a City day population of about 136,000 in 1831, against a night population of
    about 128,000, and the later rise in day population. It slightly under-predicts in the late
    19th century.
  - It reproduces the shift in Henry Poole's Westminster tailors from living mostly within 5km
    (hired 1857–1877) to commutes of up to 20km (hired 1893–1914).
  The City's net import of workers is about 8,000 in 1831 against more than 370,000 in 1921.
- **Counterfactuals (Section 7, Table 3, Figures 13–14).** Removing the whole railway network
  from 1921, open city, canonical urban model, 1 − α = 0.3 and β = 0.6:
  - Inelastic floor space, no agglomeration: population of Greater London falls 30% to 5.15
    million and rateable value 22%, £14.2 million a year in 1921 prices. Net commuting into the
    City falls to about 58,000.
  - With a floor-space supply elasticity of 2.86, calibrated in the unread Section G.9: 3.10
    million and 23,000.
  - Adding production and residential externalities ψ = η = 0.05, chosen to match Rosenthal and
    Strange (2004), not estimated: 2.04 million and 12,000.
  - Removing only the underground: population −8%, rateable value −6%, City net commuting just
    under 300,000.
  - Expected utility in a closed city falls about 18% without railways and 5% without the
    underground (Section E.3, unread).
  - The lost rateable value capitalized at 3% is 7.17 to 23.50 times the network's construction
    cost of £66.0 million, and at 5% 4.30 to 14.10 times.
- **The authors' conclusions.** Steam railways allowed the first large-scale separation of
  workplace and residence, and a class of quantitative urban models explains it. Gravity alone
  is a reasonable guide to the effect of new transport. Elastic floor space and agglomeration
  amplify the effect, and the railway can explain much of Greater London's growth.

## What it does not establish

- **The 2018 numbers as the published ones.** The published article revises the structural
  half. [verified]
  - Gravity is a power of travel time, with elasticity about −4.90 by OLS and −5.20 by 2SLS,
    against −3.0 and −3.35 above.
  - The Fréchet shape is no longer borrowed: ε = 5.25 is calibrated by fitting the model's
    workplace employment to the City of London's day censuses of 1866, 1881, 1891 and 1911.
  - Agglomeration is estimated, not chosen. Productivity and amenity are each "a constant
    elasticity function of a borough's own … employment density", "because of the relatively
    large area of the boroughs in our data, and the typical high rates of spatial decay of
    agglomeration economies". The 2SLS estimates are 0.086 in production and 0.172 in
    residence, against 0.148 and 0.248 by OLS. The authors set 0.086 beside the 3%–8% of the
    literature and 0.172 beside Ahlfeldt et al.'s 0.155.
  - Removing the railway network with both forces at their estimates lowers Greater London's
    population by 51.5% and the value of land and buildings by 53.3%. This version's abstract
    said "20 percent or more", from the 30% and 22% above.
  So the counterfactual and gravity figures above are the 2018 version's, superseded where the
  two differ. Whether the event study changed is not checked here. [verified]
- **That railways caused the population changes.** Railways were privately built where
  shareholders expected returns. [verified] The parish trends and the flat pre-station terms
  rule out a trend that was already there. They do not rule out a change timed with the
  station, such as a company building ahead of growth it foresaw. [inference]
- **Land prices.** Rateable value is the annual rent of land and buildings together, and its
  quantity of floor space changes with building. [verified] No result separates land from
  structure, and the 1815–1921 series is interpolated between assessment years and spliced
  from four kinds of valuation by a single County-of-London ratio. [verified] It proxies land
  value at best. [inference]
- **The counterfactuals as observations.** They hold productivity, amenities, the bus and tram
  network and the reservation utility fixed. The 2.86 and 0.05 are calibrated or chosen.
  [verified] They are the paper's model, not measured effects. [inference]
- **The Fréchet shape.** ε = 3 is borrowed from studies of Indonesia and of trade, not
  estimated here. [verified] Only the product εφ = 3.35 is fitted. [verified]
- **Stations as such.** The model abstracts from stations: borough travel times use the whole
  network as if every grid point on a line could board it. [verified] So it says nothing about
  the walk to a station that Gibbons and Machin price. [inference]

## What else it holds, unread

- The web appendix: the isomorphisms (Section D), proofs (Sections B, C, E), the closed city
  (E.3), Figures F.1–F.2, and Section G's data notes, including G.9 on the floor-space
  elasticity and G.10 on construction costs.
- Figures 1–14 as images.
- The published article's event study, backcasting and robustness sections, read only for the
  structural estimates; and its online appendix (Unpaywall lists one at LSE Research Online,
  eprint 104061).

## Defects

- **Table 1's column numbers.** The table prints columns (1), (2), (4), (5), (6), (7); the text
  describes them as (1)–(6). The text's column (3), the pre-trend check, is the table's (4),
  and so on. [verified]
- **Table 2, columns 2 and 3.** Both print −3.352 (0.048), although column 3 adds the squared
  instrument and its first stage differs. An identical coefficient and standard error to three
  places is possible but unexplained. [inference]
- **Two notes repeat a label.** The notes to Figures 13 and 14 and Table 3 describe the elastic,
  no-agglomeration case under the label "Inelastic No Agglomeration" a second time. [verified]
- **"Up to the log approximation."** The text gives Table 1's effects as 60–270% and 11–133%;
  those are 100 × log points. As percentages they are 87–1,421% and 12–277%. [verified]

## Cross-checks made here

- **Capitalized values.** £14,215,049 / 0.03 = £473.8 million and / 0.05 = £284.3 million, as
  Table 3 prints. £473.8m / £66.0m = 7.17. The construction costs sum to £9.96m + £22.90m +
  £33.19m = £66.05m. [verified]
- **Underground share.** The underground's rateable-value loss is 3.77 / 14.22 = 0.265 of the
  whole network's. 0.265 × 22% = 5.8%, the 6% of the text. [verified]
- **Population.** 5.15 / 7.39 = 0.697, a fall of 30%. [verified]
- **φ.** 3.352 / 3 = 1.117. [verified]
- **City population.** 13,709 against about 128,000–130,000 is a fall of 89–90%. [verified]
- **Against Ahlfeldt, Redding, Sturm and Wolf (2015), in the corpus.** Same authors and the same
  Fréchet commuting choice. There commuting cost is exponential in minutes (ν = 0.0987 per minute)
  and spillovers are estimated across blocks. Here it is a power of a speed-weighted travel time
  and spillovers stay within a borough. So the two commuting parameters do not compare
  directly, and this is held as a separate model. [inference]
- **Against Gibbons and Machin (2005), in the corpus.** Both are London rail. They price a new
  station within 2km over two years, at 2.1% per kilometre; this paper measures what a
  network did to population over decades. [verified] The two are consistent but answer
  different questions: access by the walk, against access by the network. [inference]

## Access constraints

The LSE copy may be downloaded for private study or research. It may not be distributed
further or used commercially. The CEP discussion paper reserves all rights. The published
article is under Oxford University Press's licence; the copy read is the one Redding posts. The census and rating sources are
historical public records; the Henry Poole ledgers were shared privately.

## Currency

The discussion paper is dated September 2018 and the article published in 2020. The data run
1801–1921. Crossref records 225 citing works and no correction, erratum or retraction (no
update-to). The discussion paper was retrieved 2026-10-20 and the published article 2026-11-11.
