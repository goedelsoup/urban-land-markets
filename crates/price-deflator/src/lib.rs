//! price-deflator — connector stub. Source: national CPI series (BLS CPI-U, ONS CPIH, OECD).
//! Feeds: finding, market-measure (via price-rebase). Declared, not built.

/// What to fetch.
#[derive(Debug, Clone)]
pub struct DeflatorQuery {
    /// ISO 3166-1 alpha-2 country code, matching the jurisdiction the price was observed in.
    pub country: String,
    pub from_year: u16,
    pub to_year: u16,
}

/// One year of an index as the source reports it.
#[derive(Debug, Clone)]
pub struct DeflatorRecord {
    pub country: String,
    /// The index series by name, e.g. "CPI-U, all items, US city average".
    pub series: String,
    pub year: u16,
    pub value: f64,
    /// The year the series is indexed to (value = 100), as the source states it.
    pub base_year: u16,
}

/// Retrieval failed, or the connector is running offline with no fixture for the query.
#[derive(Debug)]
pub enum FetchError {
    Unavailable(String),
    NoFixture,
    NotImplemented,
}

/// The retrieval interface every implementation of this connector provides.
pub trait Connector {
    fn fetch(&self, query: &DeflatorQuery) -> Result<Vec<DeflatorRecord>, FetchError>;
}
