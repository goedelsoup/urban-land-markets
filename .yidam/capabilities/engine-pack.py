"""engine-pack: the corpus's models, parameters and effects, as city-engine reads them.

Writes $YIDAM_OUT/.yidam/computed/engine-pack.json against city-engine's
schema/engine-pack.schema.json (pack_format 1), and
$YIDAM_OUT/.yidam/computed/engine-pack-omissions.yml naming every parameter node and model left
out, with the reason. Standard library only; deterministic for a given input tree.

Two parts, held to one rule:
- Models and parameter sets are generated from the `parameter` class: every parameter node at
  `verified` or `inference` whose unit and distribution the schema can carry, grouped by the
  model it is a parameter-of and by its `parameter_set`. The generated half follows
  traffic-design's engine-pack.
- Effects, values and costs are curated below. The corpus states each direction as prose in a finding or a
  pathway node, so each entry quotes the text it rests on. No scenario or fixture is curated:
  no exported model has an observed target the engine's scenarios can express. The corpus holds no source terms, so the pack has none.
Every source the pack records, generated or curated, is checked as city-engine's check-spans
checks it: the span appears verbatim in the node file, a text carrying the tier's tag lies
within 600 bytes of it, and no span carries [open]. A curated entry that fails stops the run; a
generated parameter that fails is omitted and listed.

The method is in .yidam/decisions/engine-pack.yml.
"""

import json
import os
import re

CORPUS = ".yidam/corpus/"
REACH = 600  # city-engine crates/pack/src/spans.rs TIER_SPAN_REACH, bytes

# Corpus unit → schema unit. A unit that is the schema's own maps to itself, and the spellings
# below map to the schema's spelling of the same unit (city-engine 097b804). Only the `unit`
# field changes; nothing is converted and the cited span stays the node's text. Any other unit,
# including one that merely contains a listed word, is omitted with the unit as the reason; a
# "percent of" maps to % only where it is listed below. The list is city-engine bcdfe582's.
SCHEMA_UNITS = ["1", "m", "s", "m/s", "km/h", "m/s^2", "1/m^2", "1/(m*s)", "1/s", "veh", "persons",
                "%", "ft", "mi", "d", "yr", "degC", "ug/m^3", "dB", "dB/degC", "g/(veh*km)",
                "min/week", "1/in", "1/ft", "1/yr", "K", "persons/veh", "ln", "index", "count",
                "thousands", "ln/index", "1/(1000 ft^2 GFA)", "1/(1000 ft^2 GLA)", "1/dwelling",
                "ft^2", "acre", "min", "h/d", "1/min", "1/(min/mi)", "1/(veh/worker)",
                "1/(employees/mi^2)", "1/(cents/1000 dollars)", "1/(km/h)", "1/(1000 USD1990)", "1/m",
                "veh/h", "1/(h*km)", "1/(km*yr)", "m^2/s^2", "deg", "mo", "%/yr"]
SPELLINGS = {
    "dimensionless": "1", "percent": "%", "mile": "mi", "days": "d", "years": "yr", "°C": "degC",
    "µg/m3": "ug/m^3", "µg/m³": "ug/m^3", "dB/°C": "dB/degC", "g km-1 vehicle-1": "g/(veh*km)",
    "minutes/week": "min/week",
    # A rate per minute, as travel-demand's pack spells it; "of travel time" names which minute,
    # the time that τ measures in the quantitative city, and changes nothing about the unit.
    "per minute": "1/min", "per minute of travel time": "1/min",
    # A percent of one of the pro forma's own terms. The base is the formulation's, which the
    # pack exports beside it, and the schema's % carries a percent as stated.
    "percent of gross development value": "%", "percent of construction cost": "%",
    "percent of existing-use value": "%",
    # bcdfe582: a loan's rate in the schema's own words, and calendar months, which average a
    # Julian month, so neither converts anything.
    "percent a year": "%/yr", "months": "mo",
}
# The note a prescribed band carries. The schema has no kind for a band guidance sets, and its
# observed-range is the one that gives bounds and is never sampled as if uniform.
STATED_RANGE_NOTE = ("A band guidance prescribes for appraisals, not a range observed; bounds only, "
                     "with no central value and nothing saying values inside it are equally likely.")
UNITS = dict({u: u for u in SCHEMA_UNITS}, **SPELLINGS)

# model.ont.yml model_family → the levels the model serves (the schema's fidelity values).
FIDELITY = {
    "equilibrium-analytical": ["macro"],
    "spatial-equilibrium": ["macro"],
    "hedonic-regression": ["macro"],
    "land-use-transport-simulation": ["meso"],
    "discrete-choice": ["micro"],
    "pro-forma": ["micro"],
    "agent-based": ["micro"],
}

# ── curated ───────────────────────────────────────────────────────────────────

BLACK = "finding/black-1999-school-boundary-premium.yml"
ASQUITH = "finding/asquith-mast-reed-2023-new-buildings-nearby-rents.yml"
WITHDRAWAL = "supply-response/rental-withdrawal.yml"
REGULATION = "policy-instrument/land-use-regulation.yml"
NEW_CONSTRUCTION = "supply-response/new-construction.yml"
SALE_PRICE = "market-measure/house-sale-price.yml"
RENT = "market-measure/residential-rent.yml"


def src(node, span, tier_span=None, note=None):
    s = {"node": node, "span": span}
    if tier_span is not None:
        s["tier_span"] = tier_span
    if note is not None:
        s["note"] = note
    return s


# A magnitude is given where the node states an observed size in a unit the schema has. The
# schema's `%` carries a percent as stated, so no size is restated as a proportion. The others are
# left out, with the reason, in MAGNITUDE_OMITTED.
EFFECTS = [
    {"id": "school-quality-raises-sale-price", "cause": "market-driver/school-quality.yml",
     "mechanism": "market-response/capitalization.yml", "measure": SALE_PRICE,
     "sign": "increase", "tier": "verified",
     "source": src(BLACK, "deviation) higher school test score raises house prices by 2.1%, against 4.5% from a",
                   "cross-district hedonic regression on the same sales. [verified]",
                   "Suburban Boston, single-family sales 1993–1995 within .15 mile of attendance-zone "
                   "boundaries; the working-paper figure.")},
    {"id": "rent-control-withdrawal-raises-rent", "cause": "policy-instrument/san-francisco-rent-control.yml",
     "mechanism": WITHDRAWAL, "measure": RENT,
     "sign": "increase", "tier": "inference",
     "source": src(WITHDRAWAL, "The lost rental supply is claimed to raise market",
                   "rents for tenants who are not covered. [inference]",
                   "Market rents for tenants rent control does not cover. The size the node gives, 5.1% "
                   "city-wide for San Francisco, is a model result, not an observed one.")},
    {"id": "regulation-raises-sale-price", "cause": REGULATION,
     "mechanism": NEW_CONSTRUCTION, "measure": SALE_PRICE,
     "sign": "increase", "tier": "inference",
     "source": src(REGULATION, "On the market side, such rules restrict how much supply responds to a price rise, so more of a",
                   "rise in demand shows up as price and less as new housing. [inference]",
                   "Under a rise in demand: the rules damp the supply response, so more of the rise is price.")},
    {"id": "new-building-lowers-nearby-rent", "cause": NEW_CONSTRUCTION,
     "mechanism": NEW_CONSTRUCTION, "measure": RENT,
     "sign": "decrease", "tier": "verified",
     "source": src(ASQUITH, "published abstract puts the fall in nearby rents at about 6%. The working-paper version",
                   "by 3.4 points, about 15%. [verified]",
                   "Within 250 m of large market-rate buildings in low-income tracts of 11 US central cities, "
                   "against listings 250–600 m away or near buildings completed later. Cause and mechanism are the same node because the corpus "
                   "holds the building and the pathway together."),
     "magnitude": {"value": -6, "unit": "%", "relative": True,
                   "basis": "Rents of listings within 250 m of the new building, against listings 250–600 m "
                            "away or near later-built sites; about 6%, per the published abstract."}},
]

MAGNITUDE_OMITTED = {
    "school-quality-raises-sale-price": "2.1% per standard deviation of test score is the working "
        "paper's text; its abstract and the published abstract say 2.5%, and which the published "
        "tables carry is [open]",
    "rent-control-withdrawal-raises-rent": "the 5.1% city-wide rise is a model result, not an "
        "observed one",
    "regulation-raises-sale-price": "the node states no size",
}

SCENARIOS = []
FIXTURES = []

# Values and costs, curated per .yidam/decisions/dwelling-value-export.yml. A value is a stock: what
# a dwelling or a square foot of floor would fetch. A cost is what building it takes. NAHB's
# construction cost goes out as a cost and never as a value; its own sample's sale price, lot included,
# goes out as a value beside it, and each scope says what a line may be set over. Each line carries its node's own
# figure in the unit the source counts it in. No value line is a ratio of value to cost; NAHB's 1.34
# goes out as the pro forma's value_over_cost parameter, from its own node, by the record's
# 2026-11-10 amendment. Every scope is the node's own statement of what the figure is.
TAD = "finding/tad-2025-fort-worth-single-family-value.yml"
CENSUS = "finding/census-chars-2024-new-house-price-per-floor-area.yml"
NAHB = "finding/nahb-2024-construction-cost-and-price-breakdown.yml"
MATTHEWS = "finding/matthews-2026q1-dfw-apartment-price-and-cap-rate.yml"
ASSESSED = "market-measure/assessed-property-value.yml"
TAD_PLACE = "City of Fort Worth (TAD jurisdiction code 026), Tarrant County, Texas"
TAD_YEAR = ("On Tarrant's 2025 certified roll, which held residential market values at their 2024 "
            "level except for new construction and improvements, so its prices are of 2024.")
PARCEL = "An average over single-family residential parcels, each taken as one dwelling."
COMMERCIAL = "market-measure/commercial-floor-value.yml"
TADC = "finding/tad-2025-fort-worth-commercial-floor-value.yml"
TADA = "finding/tad-2025-fort-worth-apartment-floor-value.yml"
PARTNERS = "finding/partners-2026q1-dfw-office-retail-sale-price.yml"
BPS = "finding/census-bps-2025-fort-worth-permit-valuation.yml"
FLAT = "finding/tad-acs-2025-fort-worth-apartment-value-per-flat.yml"
ROLL_2025 = ("Appraisals as of January 1, 2025, on Tarrant's 2025 certified roll; the freeze at 2024 levels "
             "covered residential market values only.")
TADC_SCOPE = src(TADC, "from every F1 record of the roll with both a gross area and an appraised value, joined to the",
                 "district's site class; it is not a number the district publishes. [verified]",
                 "Appraised value, as the roll carries it, over gross building area, totalled within the site class. "
                 "Land and building together. Not a sale price: the metro's trades average about three times it, "
                 "so do not set it beside the Partners lines as if one measure.")
PARTNERS_SCOPE = src(PARTNERS, "They are the metro's, not Fort Worth's,",
                     "and an average of what traded, not of the stock. [inference]",
                     "An average over the trailing year's trades, metro-wide, with no stated weighting or floor basis. "
                     "Not the stock's value and not Fort Worth's roll.")

VALUES = [
    {"node": TAD, "label": "Fort Worth single-family average market value, 2025 roll",
     "measure": ASSESSED, "value": 305370, "unit": "USD2024/dwelling", "year_note": TAD_YEAR,
     "tier": "verified",
     "source": src(TAD, "single-family residential parcels had an average market value of $305,370 and",
                   "an average net taxable value, for the city, of $233,538. [verified]", PARCEL),
     "scope": src(TAD, "USD per single-family residential parcel, average market value, City of Fort Worth "
                       "taxing unit, 2025 certified roll",
                  "2024 levels for 2025. Net taxable is after the exemptions of the named taxing unit. [verified]",
                  "Market value is the appraiser's estimate of price, land and buildings together, "
                  "before any cap or exemption."),
     "jurisdiction": TAD_PLACE},
    {"node": TAD, "label": "Fort Worth single-family average net taxable value for the city, 2025 roll",
     "measure": ASSESSED, "value": 233538, "unit": "USD2024/dwelling", "year_note": TAD_YEAR,
     "tier": "verified",
     "source": src(TAD, "an average net taxable value, for the city, of $233,538. [verified]", None, PARCEL),
     "scope": src(TAD, "2024 levels for 2025. Net taxable is after the exemptions of the named taxing unit. [verified]",
                  None,
                  "After the homestead cap and the City of Fort Worth's own exemptions; another taxing unit's "
                  "net taxable value for the same parcels differs. Not an assessment ratio times market value."),
     "jurisdiction": TAD_PLACE},
    {"node": CENSUS, "label": "New single-family house price per square foot of floor, census South, lot excluded",
     "measure": SALE_PRICE, "value": 146.94, "unit": "USD2024/ft^2",
     "year_note": "Current dollars of the year of sale, 2024.", "tier": "verified",
     "source": src(CENSUS, "New single-family houses sold in 2024 in the census South fetched a median $146.94 per square",
                   "[verified] The South median was $146.64 in 2023 and $144.89 in 2025. [verified]",
                   "Median."),
     "scope": src(CENSUS, "USD per square foot of floor area, median, new single-family houses sold, census South "
                          "region, lot value excluded",
                  "single-family; attached South median $162.42, detached $145.41. [verified]",
                  "The value of the improved lot is excluded: structure and the builder's margin, net of land. "
                  "Not GDV, which includes the land. Do not set it over the NAHB construction cost line: the two "
                  "describe different houses, and the quotient (0.91) falls below what either definition allows."),
     "jurisdiction": "Census South region of the United States"},
    {"node": NAHB, "label": "Sale price per square foot of finished floor, lot included, typical new single-family home",
     "measure": SALE_PRICE, "value": 251.34, "unit": "USD2024/ft^2",
     "year_note": "Current dollars of homes built in 2024, from a fall 2024 survey; not adjusted for inflation.",
     "tier": "inference",
     "source": src(NAHB, "Per square foot of finished floor, the same sample sold at $251.34 with its lot and $216.94",
                   "without it, against $161.77 of construction cost. [inference]",
                   "$665,298 over 2,647 square feet. Inference: 41 builders, national, and by the report's own "
                   "caveat not representative of the average new home."),
     "scope": src(NAHB, "is the land, the gross development value is the sale price with its lot: 1.55 times",
                  "[inference] The construction cost here includes the permit, impact and design fees that the",
                  "The lot is included: the pro forma's GDV, the value with land in it. The same sample as the NAHB "
                  "construction cost line, which it may be set over (1.55); a reading within one sample, not a "
                  "city's ratio."),
     "jurisdiction": "United States, national average of 41 responding builders"},
    {"node": MATTHEWS, "label": "Dallas–Fort Worth apartment average sale price per unit, Q1 2026",
     "measure": SALE_PRICE, "value": 183000, "unit": "USD2026/dwelling",
     "year_note": "Sales in the first quarter of 2026, as the report gives them; no deflator applied.",
     "tier": "inference",
     "source": src(MATTHEWS, "gives an average price of $183K a unit at a cap rate of 5.8%, with asking rent of $1.5K a",
                   "trades. [inference] Read as an income approach, the cap rate is net income over price. $183K at",
                   "$183K as the report rounds it. Inference, the node's standing: a broker's summary credited to "
                   "CoStar, with no stated method or sample, whose quarter's sales volume is below any sale it lists."),
     "scope": src(MATTHEWS, "USD per apartment unit, average sale price, Dallas–Fort Worth multifamily, Q1 2026, as "
                            "reported from CoStar",
                  "before concessions, which the report calls widespread. [verified]",
                  "A flat's price, land and building together, averaged over all classes in the metro. It is not "
                  "Fort Worth's: the node infers about $188K for a Fort Worth flat from the city's contract rent "
                  "at the metro's 5.8% cap rate, and whether the city trades at that rate is open. Not a new "
                  "flat's price, and not to be set over NAHB's single-family cost."),
     "jurisdiction": "Dallas–Fort Worth–Arlington metro, Texas (CBSA 19100), all apartment classes"},
    {"node": TADC, "label": "Fort Worth low-rise office appraised value per square foot of gross floor, 2025 roll",
     "measure": COMMERCIAL, "value": 115.88, "unit": "USD2025/ft^2", "year_note": ROLL_2025, "tier": "verified",
     "source": src(TADC, "$115.88 for low-rise offices over 10.4 million square feet",
                   "offices over 27.2 million, and $117.20 for all retail classes over 35.8 million. [verified]",
                   "Total over total; the median over parcels is $117.43."),
     "scope": TADC_SCOPE, "jurisdiction": TAD_PLACE},
    {"node": TADC, "label": "Fort Worth mid- to high-rise office appraised value per square foot of gross floor, 2025 roll",
     "measure": COMMERCIAL, "value": 69.70, "unit": "USD2025/ft^2", "year_note": ROLL_2025, "tier": "verified",
     "source": src(TADC, "$69.70 for mid- to high-rise",
                   "offices over 27.2 million, and $117.20 for all retail classes over 35.8 million. [verified]",
                   "Total over total; the median over parcels is $70.61."),
     "scope": TADC_SCOPE, "jurisdiction": TAD_PLACE},
    {"node": TADC, "label": "Fort Worth retail appraised value per square foot of gross floor, 2025 roll",
     "measure": COMMERCIAL, "value": 117.20, "unit": "USD2025/ft^2", "year_note": ROLL_2025, "tier": "verified",
     "source": src(TADC, "$117.20 for all retail classes over 35.8 million. [verified]", None,
                   "Every Retail-* site class, total over total; the median over parcels is $126.38."),
     "scope": TADC_SCOPE, "jurisdiction": TAD_PLACE},
    {"node": TADA, "label": "Fort Worth apartment appraised value per square foot of gross floor, 2025 roll",
     "measure": ASSESSED, "value": 144.32, "unit": "USD2025/ft^2", "year_note": ROLL_2025, "tier": "verified",
     "source": src(TADA, "have an appraised value of $144.32 per square foot of gross building area for the",
                   "million square feet. [verified]",
                   "Individually metered complexes, total over total; the median over complexes is $137.08."),
     "scope": src(TADA, "Taxable value is close to appraised value for a rented flat.",
                  "parcels of $5.16 million or less in 2025, and expires at the end of 2026. [inference]",
                  "Appraised value, and for a rented flat the taxable value too, less any taxing unit's own "
                  "exemptions or abatements: no homestead, and most complexes above the circuit breaker's threshold. "
                  "Per square foot of gross building area; the roll counts no units. The value per flat is its own "
                  "line, from the roll set over the survey's count of flats."),
     "jurisdiction": TAD_PLACE},
    {"node": FLAT, "label": "Fort Worth apartment appraised value per flat, 2025 roll over ACS flats",
     "measure": ASSESSED, "value": 160016, "unit": "USD2025/dwelling", "year_note": ROLL_2025, "tier": "inference",
     "source": src(FLAT, "Dividing gives 1,179 square feet and $160,016 a flat.",
                   "the same stock. [inference]",
                   "The nine apartment classes' appraised value over ACS 2025 1-year units in buildings of five or "
                   "more less owner-occupied, vacant flats included. Inference, the node's standing: a division of "
                   "two sources that it assumes cover the same stock."),
     "scope": src(FLAT, "The city reaches into Denton, Parker, Johnson and Wise counties, and Tarrant",
                  "Tarrant's part is higher. [inference]",
                  "Appraised value per flat, land and building, over every vintage; not a new flat's value and not "
                  "a sale price, so not Matthews' metro price per unit. The survey counts the city's flats outside "
                  "Tarrant, which the roll does not hold, so the figure for Tarrant's part is higher by an amount "
                  "that is open. Do not set it over the BPS cost per 5+ dwelling: a stock of every vintage against "
                  "what was permitted in 2025."),
     "jurisdiction": TAD_PLACE},
    {"node": PARTNERS, "label": "Dallas–Fort Worth office average transaction price per square foot, 12 months to Q1 2026",
     "measure": COMMERCIAL, "value": 320, "unit": "USD2026/ft^2",
     "year_note": "Trades in the twelve months to Q1 2026; no deflator applied.", "tier": "inference",
     "source": src(PARTNERS, "average $320 a square foot and an average cap rate of 8.4%, over 205 deals and $1.8 billion.",
                   "and an average of what traded, not of the stock. [inference]",
                   "Inference, the node's standing: CoStar's figure as a brokerage restates it."),
     "scope": PARTNERS_SCOPE, "jurisdiction": "Dallas–Fort Worth metro, all office property"},
    {"node": PARTNERS, "label": "Dallas–Fort Worth retail average transaction price per square foot, 12 months to Q1 2026",
     "measure": COMMERCIAL, "value": 372, "unit": "USD2026/ft^2",
     "year_note": "Trades in the twelve months to Q1 2026; no deflator applied.", "tier": "inference",
     "source": src(PARTNERS, "Retail sold at an average $372 a square foot at 6.9%, over 991 deals and $1.5",
                   "and an average of what traded, not of the stock. [inference]",
                   "Inference, the node's standing: CoStar's figure as a brokerage restates it."),
     "scope": PARTNERS_SCOPE, "jurisdiction": "Dallas–Fort Worth metro, all retail property"},
]

BPS_SCOPE = src(BPS, "Permit valuation is the cost of construction the builder declares when applying, without the",
                "land. [inference]",
                "The construction cost declared on the permit, land excluded, for the units Fort Worth actually "
                "permitted in 2025. How far it falls short of the full cost is open. The city's own cost: set it over "
                "the Fort Worth roll rather than dividing a Fort Worth value by NAHB's national 1.34.")

COSTS = [
    {"node": NAHB, "label": "Construction cost per square foot of finished floor, typical new single-family home",
     "value": 162, "unit": "USD2024/ft^2",
     "price_year_note": "Current dollars of homes built in 2024, from a fall 2024 survey; not adjusted for inflation.",
     "tier": "inference",
     "source": src(NAHB, "$162 per square foot, the highest in the series. The finished lot was $91,057 (13.7%) and",
                   "floor. [inference]",
                   "About $162, as the report rounds it. Inference, the node's standing: 41 builders, national, "
                   "and by the report's own caveat not representative of the average new home."),
     "scope": src(NAHB, "USD per square foot of finished floor area, average construction cost, typical "
                        "single-family home of the surveyed builders, United States",
                  "are in current dollars, not adjusted for inflation. [verified]",
                  "Includes permit, impact and utility fees and architecture and engineering; excludes the lot, "
                  "financing, overhead, marketing, commission and profit. Set it over the NAHB sale price line only, "
                  "its own sample; never over the Census South price."),
     "jurisdiction": "United States, national average of 41 responding builders"},
    {"node": NAHB, "label": "Construction cost per dwelling, typical new single-family home",
     "value": 428215, "unit": "USD2024/dwelling",
     "price_year_note": "Current dollars of homes built in 2024, from a fall 2024 survey; not adjusted for inflation.",
     "tier": "inference",
     "source": src(NAHB, "lot, the average sale price was $665,298. Construction cost was $428,215 (64.4%), or about",
                   "floor. [inference]",
                   "Inference, the node's standing: 41 builders, national, and by the report's own caveat not "
                   "representative of the average new home."),
     "scope": src(NAHB, "For 41 builders' typical 2024 single-family home, of 2,647 square feet on a 20,907-square-foot",
                  "10.8%. [verified] Construction cost includes permit, impact and utility fees and",
                  "One house of 2,647 square feet: the per-square-foot cost line times that floor. Includes permit, "
                  "impact and utility fees and architecture and engineering; excludes the lot, financing, overhead, "
                  "marketing, commission and profit. It is the cost value_over_cost divides by. A national builder's "
                  "single-family house, not a Fort Worth dwelling and not a flat; set it over neither the Fort Worth "
                  "roll nor the Dallas–Fort Worth apartment price."),
     "jurisdiction": "United States, national average of 41 responding builders"},
    {"node": BPS, "label": "Fort Worth permit valuation per new single-family dwelling, 2025",
     "value": 294051, "unit": "USD2025/dwelling",
     "price_year_note": "Valuations declared on permits issued in 2025, current dollars.", "tier": "verified",
     "source": src(BPS, "carried a permit valuation of $294,051",
                   "a single-family unit and $166,349 a unit in buildings of five or more. [verified]",
                   "Valuation over units; $260,230 in 2024, $276,625 over the two years."),
     "scope": BPS_SCOPE, "jurisdiction": "City of Fort Worth, Texas (Census place 27000)"},
    {"node": BPS, "label": "Fort Worth permit valuation per new dwelling in buildings of five or more units, 2025",
     "value": 166349, "unit": "USD2025/dwelling",
     "price_year_note": "Valuations declared on permits issued in 2025, current dollars.", "tier": "verified",
     "source": src(BPS, "a single-family unit and $166,349 a unit in buildings of five or more. [verified]", None,
                   "Valuation over units; $143,109 in 2024, $151,543 over the two years."),
     "scope": BPS_SCOPE, "jurisdiction": "City of Fort Worth, Texas (Census place 27000)"},
]

# A set's context, curated per the 2026-11-10 amendment to .yidam/decisions/engine-pack.yml: what
# the model node says an engine should read of the set, restated, and held to the node.
ARSW = "model/ahlfeldt-redding-sturm-wolf-quantitative-city.yml"
CICCONE_HALL = "model/ciccone-hall-density-production.yml"
ARSW_SETS = src(ARSW, "Of the three estimated sets, division, reunification and pooled, the authors take the pooled",
                "pooled one (subsection 7.8, Table 7). [verified]")
PRO_FORMA = "model/residual-land-value-pro-forma.yml"
FLOOR_ELASTICITY = "parameter/residual-land-value-pro-forma-floor-supply-elasticity.yml"
FINANCE_RATE = "parameter/residual-land-value-pro-forma-finance-rate.yml"
# Without transit, per the 2026-11-27 amendment: what the model node says a city may read for τ.
ARSW_DRIVING = (
    "A city without transit may read tau as driving times by the fastest route, with traffic, in minutes, as "
    "car-dependent US applications do; a block's own time is its own, not zero.", "inference",
    src(ARSW, "So a city without transit can use driving times by the fastest route, with",
        "traffic, in minutes. A block's own time is its own, not zero. [inference]"))
# A set may carry several contexts since the 2026-11-27 amendment; they are joined in order.
CONTEXTS = {
    (ARSW, "pooled-efficient-gmm-division-and-reunification-of-berlin"): [(
        "The set the authors use: they take the pooled estimates to exploit all the variation in division "
        "and reunification, and run their counterfactuals with agglomeration on it.", "verified", ARSW_SETS),
        ARSW_DRIVING],
    (ARSW, "division-of-berlin-efficient-gmm"): [(
        "Fitted on division alone. The authors take the pooled set, not this one, for their counterfactuals.",
        "verified", ARSW_SETS), ARSW_DRIVING],
    (ARSW, "reunification-of-berlin-efficient-gmm"): [(
        "Fitted on reunification alone, the smaller shock, with larger standard errors. The authors take the "
        "pooled set, not this one, for their counterfactuals.", "verified",
        src(ARSW, "one. Reunification is the smaller shock and gives larger standard errors, so \"to exploit all",
            "pooled one (subsection 7.8, Table 7). [verified]")), ARSW_DRIVING],
    (ARSW, "berlin-2006-replication-matrix"): [(
        "The published counterfactuals keep a block's own density at the weight of its travel time to itself, "
        "and estimation leaves it out. Which an engine follows is its choice; the counterfactuals' is the one "
        "the published results were run on.", "inference",
        src(ARSW, "specification estimated. [inference] The counterfactuals put it back. The replication code",
            "counterfactuals' is the one the published results were run on. [inference]"))],
    (ARSW, "dallas-fort-worth-payroll-jobs-2024-2026"): [(
        "An inflow set outside the model. Given the reservation utility the model fixes the city's total with "
        "its prices, and only the city's own dispersion, floor prices on fixed land and commuting cost, bounds "
        "its draw on the wider economy. The model is static: it says where the total ends, not how fast it "
        "arrives.", "inference",
        src(ARSW, "(section 3.4). [verified] So what bounds the city's draw on the wider economy is the city's",
            "how fast it arrives. [inference]"))],
    (PRO_FORMA, "baum-snow-and-han-2024-us-census-tracts"): [(
        "Measured as a census tract's floorspace growth over 2000-2010 against its house price growth over "
        "2000-2006, a decade's response to six years' price; over 2000-2006 alone it is 0.26.", "verified",
        src(FLOOR_ELASTICITY, "US residential census tracts, floorspace grew over 2000–2010 by 0.42 log points per log point",
            "../finding/baum-snow-han-2024-tract-housing-supply-elasticity.yml). [verified]")), (
        "A tract's response across tracts, not a block's. Where a site does build, the paper's calibration puts "
        "the median tract's new-construction floorspace elasticity at 1.9; when a block builds is not in the "
        "paper.", "inference",
        src(FLOOR_ELASTICITY, "new-construction floorspace elasticity at 1.9, so a block that builds answers more than the",
            "paper. [inference] So the elasticity of"))],
    (PRO_FORMA, "nahb-ad-c-financing-survey-q2-2026"): [(
        "The survey's construction loans are single-family, speculative and pre-sold; it reports none for an "
        "apartment building. Nearest in kind is the speculative loan, a reading of kind and not of rate.",
        "inference",
        src(FINANCE_RATE, "construction loans are single-family ones, speculative and pre-sold, and it reports none for",
            "rents to come, so that is a reading of kind and not of rate. [inference]"))],
    (CICCONE_HALL, "nonlinear-iv-1988-1989"): [(
        "A model that applies q/a = (n/a)^gamma zone by zone, with no capital to move, reads gamma. theta is the "
        "elasticity on the state density index with capital moving, and belongs to a state-level regression.",
        "inference",
        src(CICCONE_HALL, "capital to move reads γ, and θ belongs to a state-level regression in which capital moves.",
            "[inference] The gap of 0.016 is about one and a half of θ's standard errors, 0.010."))],
}

# ── the graph ─────────────────────────────────────────────────────────────────


def unescape(s):
    return re.sub(r"\\(.)", lambda m: {"t": "\t", "n": "\n", "r": "\r"}.get(m.group(1), m.group(1)), s)


def read_graph():
    path = os.environ.get("YIDAM_GRAPH")
    if not path:
        raise SystemExit("engine-pack: $YIDAM_GRAPH not set; the step's reads must admit the corpus nodes")
    nodes = {}
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("#"):
                continue
            f = [unescape(x) for x in line.rstrip("\n").split("\t")]
            if f[0] == "node":
                nodes[short(f[1])] = {"class": f[2], "label": f[3], "props": {}, "links": []}
            elif f[0] == "prop":
                kind, raw = f[3], f[4]
                value = int(raw) if kind == "int" else float(raw) if kind == "float" else raw
                nodes[short(f[1])]["props"][f[2]] = value
            elif f[0] == "link":
                nodes[short(f[1])]["links"].append((f[3], f[4], f[5], f[6] == "true"))
    return nodes


def short(path):
    return path[len(CORPUS):] if path.startswith(CORPUS) else path


_bodies = {}


def body(node):
    if node not in _bodies:
        with open(CORPUS + node, "rb") as fh:
            _bodies[node] = fh.read()
    return _bodies[node]


# ── span checking, as city-engine's check-spans does it ───────────────────────


def positions(haystack, needle):
    out, i = [], haystack.find(needle)
    while i >= 0:
        out.append(i)
        i = haystack.find(needle, i + 1)
    return out


def span_problem(source, tier):
    """None if the source holds; else what is wrong. `tier` None means either tag will do."""
    try:
        text = body(source["node"])
    except FileNotFoundError:
        return f"{source['node']} is not in the input tree"
    span = source["span"]
    governing = source.get("tier_span", span)
    if "[open]" in span or "[open]" in governing:
        return "a span carries [open]"
    at = positions(text, span.encode())
    if not at:
        return f"span not verbatim: {span!r}"
    gov = positions(text, governing.encode())
    if not gov:
        return f"tier_span not verbatim: {governing!r}"
    if not any(abs(s - g) <= REACH for s in at for g in gov):
        return f"tier_span more than {REACH} bytes from its span: {governing!r}"
    tags = [f"[{tier}]"] if tier else ["[verified]", "[inference]"]
    if not any(t in governing for t in tags):
        return f"governing text carries no {' or '.join(tags)}: {governing!r}"
    return None


def cited(pack):
    for m in pack["models"]:
        yield f"{m['node']} formulation", m["formulation"], None
        for s in m["parameter_sets"]:
            for p in s["parameters"]:
                yield from cited_param(f"{m['node']}#{s['id']}/{p['name']}", p)
    for s in pack["scenarios"]:
        for p in s["parameters"]:
            yield from cited_param(f"scenario/{s['id']}/{p['name']}", p)
    for (model, key), entries in CONTEXTS.items():
        for n, (_, tier, source) in enumerate(entries, 1):
            yield f"{model}#{key} context {n}", source, tier
    for e in pack["effects"]:
        yield f"effect/{e['id']}", e["source"], e["tier"]
    for kind in ("values", "costs"):
        for v in pack[kind]:
            yield f"{kind[:-1]}/{v['node']} {v['label']}", v["source"], v["tier"]
            yield f"{kind[:-1]}/{v['node']} {v['label']} scope", v["scope"], None
    for f in pack["fixtures"]:
        t = f["target"]
        yield f"fixture/{f['id']}/target", t["source"], t["tier"]
        if "band_source" in t:
            yield f"fixture/{f['id']}/band", t["band_source"], t["tier"]
        if "source" in f.get("tolerance", {}):
            yield f"fixture/{f['id']}/tolerance", f["tolerance"]["source"], None


def cited_param(location, p):
    yield location, p["source"], p["tier"]
    if "valid_range" in p:
        yield location + "/valid_range", p["valid_range"]["source"], p["valid_range"]["tier"]


# ── generated: models and parameter sets ──────────────────────────────────────


def raw_line(text, prop):
    """The `prop: value` line of a node's properties block, as the file writes it."""
    return re.search(rb"^  " + prop.encode() + rb": .*$", text, re.M)


def value_span(text, props):
    """The verbatim properties text from the first to the last of `props`."""
    found = [raw_line(text, p) for p in props]
    if not all(found):
        return None
    start = min(m.start() for m in found)
    end = max(m.end() for m in found)
    return text[start:end].decode().strip()


def tag_span(text, tier, span):
    """The first line carrying [tier] within reach of the span, cut through the tag. The first,
    because a parameter node's description opens with the sentence that states the value."""
    tag = f"[{tier}]".encode()
    anchor = text.find(span.encode())
    for i in positions(text, tag):
        line_start = text.rfind(b"\n", 0, i) + 1
        cut = text[line_start:i + len(tag)].decode().strip()
        if len(cut) >= 3 and abs(text.find(cut.encode()) - anchor) <= REACH:
            return cut
    return None


def catalog_stem(links):
    for rel, raw, _, _ in links:
        if rel == "cites" and "/catalog/" in raw:
            return os.path.splitext(os.path.basename(raw))[0]
    return None


def set_id_from_catalog(stem):
    """A catalog stem through its year — `weidmann-1993-transporttechnik-…` → `weidmann-1993`."""
    m = re.match(r"^(.*?-(?:19|20)\d\d[a-z]?)(?:-|$)", stem)
    return m.group(1) if m else stem


def slug(text):
    """`Table I` → `table-i`; the signs kept, so `e = +0.02` and `e = −0.02` stay apart."""
    text = text.replace("+", " plus ").replace("−", " minus ")
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def parameter(path, node):
    """(model, set key, set label, named, entry) or (None, reason)."""
    props, links = node["props"], node["links"]
    models = [short(resolved) for rel, _, resolved, ok in links if rel == "parameter-of" and ok]
    if len(models) != 1:
        return None, f"parameter-of resolves to {len(models)} models"
    model = models[0]
    tier = props.get("standing")
    if tier not in ("verified", "inference"):
        return None, f"standing is {tier or 'unstated'}"
    unit = UNITS.get(props.get("unit"))
    if unit is None:
        return None, f"unit {props.get('unit')!r} has no engine unit"
    stem = os.path.splitext(os.path.basename(path))[0]
    model_stem = os.path.splitext(os.path.basename(model))[0]
    name = stem[len(model_stem) + 1:] if stem.startswith(model_stem + "-") else stem
    # A last word of the stem that names the node's set is cut, so `delta-division` in the
    # `division of Berlin, efficient GMM` set is that set's `delta`, as the pooled `delta` is.
    head, _, last = name.rpartition("-")
    if head and last in slug(props.get("parameter_set", "")).split("-"):
        name = head
    name = name.replace("-", "_")
    if not re.fullmatch(r"[a-z][a-z0-9_]*", name):
        return None, f"name {name!r} does not fit the schema's pattern"

    dist = props.get("distribution")
    entry = {"name": name, "symbol": props["symbol"]} if "symbol" in props else {"name": name}
    text = body(path)
    if dist == "point" and "value" in props:
        entry["value"] = props["value"]
        span = value_span(text, ["value"])
    elif dist == "normal" and "value" in props and "spread" in props:
        entry["distribution"] = {"kind": "normal", "mean": props["value"], "sd": props["spread"]}
        span = value_span(text, ["value", "spread"])
    elif dist == "uniform" and "lower" in props and "upper" in props:
        entry["distribution"] = {"kind": "uniform", "min": props["lower"], "max": props["upper"]}
        span = value_span(text, ["lower", "upper"])
    elif dist == "swept" and "value" in props:
        entry["value"] = props["value"]
        span = value_span(text, ["value"])
    elif dist in ("stated-range", "observed-range") and "lower" in props and "upper" in props:
        # A range the node observed is the schema's kind as it stands; a band guidance states
        # is carried by the same kind, and its note says which it is.
        entry["distribution"] = {"kind": "observed-range", "min": props["lower"], "max": props["upper"]}
        span = value_span(text, ["lower", "upper"])
    else:
        return None, f"distribution {dist} without the values the schema needs for it"
    if span is None:
        return None, "its values are not on lines of their own"
    governing = tag_span(text, tier, span)
    if governing is None:
        return None, f"no [{tier}] within {REACH} bytes of its value"
    note = STATED_RANGE_NOTE if dist == "stated-range" else None
    entry.update({"unit": unit, "tier": tier, "source": src(path, span, governing, note)})
    if dist == "swept" and "lower" in props and "upper" in props:
        range_span = value_span(text, ["lower", "upper"])
        range_tag = tag_span(text, tier, range_span) if range_span else None
        if range_tag is not None:
            entry["valid_range"] = {"min": props["lower"], "max": props["upper"], "tier": tier,
                                    "source": src(path, range_span, range_tag,
                                                  "The range the authors swept, not a calibration.")}
    problem = span_problem(entry["source"], tier)
    if problem is None and "valid_range" in entry:
        problem = span_problem(entry["valid_range"]["source"], tier)
    if problem:
        return None, problem

    named = props.get("parameter_set")
    stem_c = catalog_stem(links)
    if named:
        key, label = slug(named), f"{named} ({stem_c})" if stem_c else named
    elif stem_c:
        key, label = set_id_from_catalog(stem_c), stem_c
    else:
        return None, "no parameter_set and no cited catalog entry to name its set"
    return (model, key, label, named is not None, entry), None


def formulation(model, node):
    text = body(model)
    lines = [l.strip() for l in node["props"].get("formulation", "").splitlines() if l.strip()]
    if not lines:
        return None, "no formulation"
    # The first line, governed by the first tag near it; failing that, the first tagged line,
    # which carries its own tag.
    first = lines[0].split("[open]")[0].strip()
    tagged = []
    for l in lines:
        hits = [l.index(t) + len(t) for t in ("[verified]", "[inference]") if t in l]
        if hits and "[open]" not in l[:min(hits)]:
            tagged.append(l[:min(hits)])
    for cut in tagged:
        s = src(model, first, None if cut == first else cut)
        if span_problem(s, None) is None:
            return s, None
    if tagged and span_problem(src(model, tagged[0]), None) is None:
        return src(model, tagged[0]), None
    return None, "no formulation line carries [verified] or [inference]"


def models(graph, omitted):
    sets = {}  # model → key → {"label", "named", "params": {name: (path, entry)}}
    loose = {}  # model → [(key, path, entry)] from parameters with no parameter_set
    for path in sorted(p for p, n in graph.items() if n["class"] == "parameter"):
        result, reason = parameter(path, graph[path])
        if result is None:
            omitted["parameters"].append({"node": path, "reason": reason})
            continue
        model, key, label, named, entry = result
        s = sets.setdefault(model, {}).setdefault(key, {"label": label, "named": named, "params": {}})
        if entry["name"] in s["params"]:
            omitted["parameters"].append({"node": path, "reason": f"set {key} already has {entry['name']}"})
            continue
        s["params"][entry["name"]] = (path, entry)
        if not named:
            loose.setdefault(model, []).append((key, path, entry))

    # A parameter with no parameter_set, in a model that has named sets, is common to them.
    for model, items in loose.items():
        named_keys = [k for k, s in sets[model].items() if s["named"]]
        if not named_keys:
            continue
        for key, path, entry in items:
            del sets[model][key]["params"][entry["name"]]
            for k in named_keys:
                if entry["name"] in sets[model][k]["params"]:
                    omitted["parameters"].append({"node": path, "reason": f"set {k} already has {entry['name']}"})
                else:
                    sets[model][k]["params"][entry["name"]] = (path, entry)
        for key in [k for k, s in sets[model].items() if not s["params"]]:
            del sets[model][key]

    out = []
    for model in sorted(p for p, n in graph.items() if n["class"] == "model"):
        node = graph[model]
        if not sets.get(model):
            omitted["models"].append({"node": model, "reason": "no parameter of it is exported"})
            continue
        fidelity = FIDELITY.get(node["props"].get("model_family"))
        if fidelity is None:
            omitted["models"].append({"node": model, "reason": f"model_family {node['props'].get('model_family')!r} has no fidelity"})
            continue
        form, reason = formulation(model, node)
        if form is None:
            omitted["models"].append({"node": model, "reason": reason})
            continue
        parameter_sets = []
        for key, s in sets[model].items():
            entry = {"id": key, "label": s["label"]}
            if (model, key) in CONTEXTS:
                entry["context"] = " ".join(f"{text} ({source['node']}, [{tier}])"
                                            for text, tier, source in CONTEXTS[(model, key)])
            entry["parameters"] = [e for _, e in s["params"].values()]
            parameter_sets.append(entry)
        out.append({"node": model, "label": node["label"], "fidelity": fidelity, "formulation": form,
                    "parameter_sets": parameter_sets})
    for model in sorted(set(sets) - {p for p, n in graph.items() if n["class"] == "model"}):
        omitted["models"].append({"node": model, "reason": "not in the input tree"})
    return out


# ── assembling and checking ───────────────────────────────────────────────────


def check(pack, graph):
    problems = []
    for location, source, tier in cited(pack):
        problem = span_problem(source, tier)
        if problem:
            problems.append(f"{location} ({source['node']}): {problem}")
    named = {m["node"] for m in pack["models"]}
    for e in pack["effects"]:
        named |= {e["cause"], e["mechanism"], e["measure"], e["source"]["node"]}
    for f in pack["fixtures"]:
        named |= {f["finding"], f["model"]}
    for kind in ("values", "costs"):
        for v in pack[kind]:
            named |= {v["node"], v["source"]["node"], v["scope"]["node"]} | ({v["measure"]} if "measure" in v else set())
            if v["tier"] not in ("verified", "inference"):
                problems.append(f"{kind} {v['label']}: tier {v['tier']!r} is not the schema's")
            per = ("dwelling", "ft^2") if kind == "values" else ("lane-mi*in", "lane-mi", "ft", "mi", "dwelling", "ft^2")
            m = re.fullmatch(r"(1000 )?USD(19|20)[0-9]{2}/(.+)", v["unit"])
            if not m or m.group(3) not in per:
                problems.append(f"{kind} {v['label']}: unit {v['unit']!r} is not the schema's for a {kind[:-1]}")
            if not v.get("value", 0) >= 0:
                problems.append(f"{kind} {v['label']}: a {kind[:-1]} is 0 or more")
    labels = [v["label"] for v in pack["values"] + pack["costs"]]
    problems += [f"label {l!r} appears twice" for l in sorted(set(labels)) if labels.count(l) > 1]
    problems += [f"{n}: not a node in the input tree" for n in sorted(named) if n not in graph]
    sets = {m["node"]: {s["id"] for s in m["parameter_sets"]} for m in pack["models"]}
    problems += [f"context for {m}#{k}: no such set in the pack" for m, k in CONTEXTS if k not in sets.get(m, set())]
    scenarios = {s["id"] for s in pack["scenarios"]}
    for f in pack["fixtures"]:
        if f["model"] not in sets:
            problems.append(f"fixture {f['id']}: model {f['model']} is not in the pack")
        for s in f["parameter_sets"]:
            if s not in sets.get(f["model"], set()):
                problems.append(f"fixture {f['id']}: {f['model']} has no parameter set {s}")
        if f["scenario"] not in scenarios:
            problems.append(f"fixture {f['id']}: scenario {f['scenario']} is not in the pack")
    for kind, items in (("fixture", pack["fixtures"]), ("effect", pack["effects"]), ("scenario", pack["scenarios"])):
        ids = [i["id"] for i in items]
        problems += [f"{kind} id {i} appears twice" for i in sorted(set(ids)) if ids.count(i) > 1]
        problems += [f"{kind} id {i!r} does not fit the schema's pattern" for i in ids
                     if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", i)]
    for e in pack["effects"]:
        if e["sign"] not in ("increase", "decrease", "none", "mixed"):
            problems.append(f"effect {e['id']}: sign {e['sign']!r} is not the schema's")
        if e["tier"] not in ("verified", "inference"):
            problems.append(f"effect {e['id']}: tier {e['tier']!r} is not the schema's")
        if "magnitude" in e and e["magnitude"]["unit"] not in SCHEMA_UNITS:
            problems.append(f"effect {e['id']}: magnitude unit {e['magnitude']['unit']!r} is not the schema's")
        if ("magnitude" in e) == (e["id"] in MAGNITUDE_OMITTED):
            problems.append(f"effect {e['id']}: needs exactly one of a magnitude or a reason for none")
    for m in pack["models"]:
        for s in m["parameter_sets"]:
            if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", s["id"]):
                problems.append(f"{m['node']}: set id {s['id']!r} does not fit the schema's pattern")
            names = [p["name"] for p in s["parameters"]]
            problems += [f"{m['node']}#{s['id']}: {n} appears twice" for n in sorted(set(names)) if names.count(n) > 1]
            for p in s["parameters"]:
                if p["unit"] not in SCHEMA_UNITS:
                    problems.append(f"{m['node']}#{s['id']}/{p['name']}: unit {p['unit']!r} is not the schema's")
                r = p.get("valid_range")
                if r and "value" in p and not r["min"] <= p["value"] <= r["max"]:
                    problems.append(f"{m['node']}#{s['id']}/{p['name']}: value outside its valid range")
        ids = [s["id"] for s in m["parameter_sets"]]
        problems += [f"{m['node']}: set {i} appears twice" for i in sorted(set(ids)) if ids.count(i) > 1]
    return problems


def yaml_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def main():
    graph = read_graph()
    commit = os.environ.get("YIDAM_INPUT_COMMIT", "")
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise SystemExit("engine-pack: $YIDAM_INPUT_COMMIT is not a commit; run this step with `yidam run`")
    omitted = {"parameters": [], "models": []}
    pack = {
        "pack_format": 1,
        "corpus": "urban-land-markets",
        "corpus_commit": commit,
        "produced_by": {
            "kind": "capability",
            "name": "urban-land-markets/.yidam/capabilities/engine-pack.py",
            "note": (
                "Models and parameter sets are generated from the parameter class; effects are curated "
                "in the capability. No scenario or fixture is curated, because no exported model has an "
                "observed target the engine's scenarios can express. The corpus holds no source terms. Values and "
                "costs are curated per .yidam/decisions/dwelling-value-export.yml; a construction cost is never "
                "a value, and no value line is a ratio of value to cost. A set's context is curated, and held to "
                "its model or parameter node like every other source. Every span is checked against the corpus at corpus_commit before the pack "
                "is written. Omissions are listed in .yidam/computed/engine-pack-omissions.yml."
            ),
        },
        "models": models(graph, omitted),
        "effects": EFFECTS,
        "scenarios": SCENARIOS,
        "fixtures": FIXTURES,
        "values": VALUES,
        "costs": COSTS,
    }
    problems = check(pack, graph)
    if problems:
        raise SystemExit("engine-pack: refusing to write a pack whose sources do not hold:\n  " + "\n  ".join(problems))

    out = os.path.join(os.environ["YIDAM_OUT"], ".yidam", "computed")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "engine-pack.json"), "w", encoding="utf-8") as fh:
        json.dump(pack, fh, ensure_ascii=False, indent=2)
        fh.write("\n")

    n_params = sum(len(s["parameters"]) for m in pack["models"] for s in m["parameter_sets"])
    lines = [
        "# What engine-pack left out of .yidam/computed/engine-pack.json, and why. Written by",
        "# .yidam/capabilities/engine-pack.py; see .yidam/decisions/engine-pack.yml.",
        f"input_commit: {commit}",
        "exported:",
        f"  models: {len(pack['models'])}",
        f"  parameter_sets: {sum(len(m['parameter_sets']) for m in pack['models'])}",
        f"  parameters: {n_params}",
        f"  scenarios: {len(pack['scenarios'])}",
        f"  fixtures: {len(pack['fixtures'])}",
        f"  effects: {len(pack['effects'])}",
        f"  effect_magnitudes: {sum('magnitude' in e for e in pack['effects'])}",
        f"  values: {len(pack['values'])}",
        f"  costs: {len(pack['costs'])}",
        "  source_terms: 0",
        "models:" + ("" if pack["models"] else " []"),
    ]
    lines += [f"  - model: {m['node']}\n    sets: [{', '.join(s['id'] for s in m['parameter_sets'])}]"
              for m in pack["models"]]
    for kind in ("models", "parameters"):
        lines.append(f"omitted_{kind}:" + ("" if omitted[kind] else " []"))
        lines += [f"  - node: {o['node']}\n    reason: {yaml_str(o['reason'])}" for o in omitted[kind]]
    lines.append("omitted_effect_magnitudes:")
    lines += [f"  - effect: {i}\n    reason: {yaml_str(r)}" for i, r in MAGNITUDE_OMITTED.items()]
    with open(os.path.join(out, "engine-pack-omissions.yml"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
