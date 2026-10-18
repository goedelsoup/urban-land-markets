# price-deflator

Connector. **Built for the United States**; ONS CPIH (United Kingdom) and OECD consumer price
indices are declared and not built.

- **Source:** the BLS LABSTAT flat file `cu.data.1.AllItems`, catalogued as
  [`bls-cpi-u-all-items`](../../.yidam/catalog/bls-cpi-u-all-items.md)
- **Feeds:** `finding`, `market-measure`, and through them the `price-rebase` calculator

Returns the annual average (BLS period `M13`) of a CPI series as records keyed by year, so that a
price observed in one price-year can be restated in another. This corpus holds no price without
its place and price-year, and without this series no two prices from different years can be
compared. The choice of index (CPI against a house-price or construction-cost index) changes
what a rebased price means, so each record carries the series' name and id, not just its values.

## How it gets its bytes

This crate does no network I/O. `yidam catalog-fetch bls-cpi-u-all-items` fetches the file,
records its digest on the catalog entry, and files the bytes in the vault cache; the crate
parses a path to those bytes (`BlsFlatFile::from_path`). Retrieval and its provenance are
therefore yidam's, and the crate is a parser with a fixture — the offline mode the crates
conventions ask for is the only mode it has.

## What it returns

- The national series by default: `CUUR0000SA0`, CPI-U, all items, U.S. city average, not
  seasonally adjusted, base 1982–84 = 100.
- Any other series in the file by id, such as `CUURS49BSA0` (San Francisco–Oakland–Hayward).
  An area series carries no `base_period`: BLS does not index every area to 1982–84, and the
  flat file does not say which.
- A dash in the source is a missing value (`value: None`) with its footnote code kept — BLS
  published no October 2025 index, footnote `X`.
- Any country but `US` is refused by name, not guessed.

## Tests

`cargo test` runs against a verbatim excerpt of the file in `fixtures/`, kept with the CRLF line
endings BLS serves (see `.gitattributes`). To check the whole fetched file:

```
PRICE_DEFLATOR_BLS_FILE=<vault path of the artifact> cargo test -- --ignored
```

Approved at bootstrap in [`.yidam/decisions/proposals.yml`](../../.yidam/decisions/proposals.yml).
