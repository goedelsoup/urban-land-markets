# price-deflator

Connector stub. **Declared, not built.**

- **Source:** national consumer price index series — BLS CPI-U (United States), ONS CPIH (United Kingdom), OECD consumer price indices for other countries
- **Feeds:** `finding`, `market-measure`, and through them the `price-rebase` calculator

Fetches an annual price index for a country and returns it as a series keyed by year, so that a
price observed in one price-year can be restated in another. This corpus holds no price without
its place and price-year, and without this series no two prices from different years can be
compared. The choice of index (CPI against a house-price or construction-cost index) changes
what a rebased price means, so the record carries the index's name, not just its values.

## Retrieval interface

`src/lib.rs` defines the contract: a query type, a record type, and a `Connector` trait whose
`fetch` returns records or an error. Per the crates conventions, the implementation must be
async-capable, cache locally, and fall back to committed fixtures in offline mode. Nothing here
fetches yet; there is no `crates/Cargo.toml` workspace, so CI does not build this crate.

Approved at bootstrap in [`.yidam/decisions/proposals.yml`](../../.yidam/decisions/proposals.yml).
