# house-price-index

Connector stub. **Declared, not built.**

- **Source:** FHFA House Price Index (US states and metropolitan areas), HM Land Registry Price Paid and UK HPI (England and Wales), OECD Analytical House Price Indicators (national, including rent)
- **Feeds:** `market-measure`, and `finding` where a result needs the price path of its place

Fetches a price or rent index for a place and returns it as a series by period, each value
carrying its place, period and the index's base. It gives market measures an observed path
over time, and gives findings the context of how the market around them moved. Each source
defines its geography differently, so the record names the source's own area code and leaves
matching it to a jurisdiction to the caller.

## Retrieval interface

`src/lib.rs` defines the contract: a query type, a record type, and a `Connector` trait whose
`fetch` returns records or an error. Per the crates conventions, the implementation must be
async-capable, cache locally, and fall back to committed fixtures in offline mode. Nothing here
fetches yet; there is no `crates/Cargo.toml` workspace, so CI does not build this crate.

Approved at bootstrap in [`.yidam/decisions/proposals.yml`](../../.yidam/decisions/proposals.yml).
