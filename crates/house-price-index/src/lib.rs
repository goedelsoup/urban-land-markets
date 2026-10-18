//! house-price-index — connector stub. Source: FHFA HPI, HM Land Registry, OECD RHPI.
//! Feeds: market-measure, finding. Declared, not built.

/// Which statistic the index tracks.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Measure {
    SalePrice,
    Rent,
}

/// What to fetch.
#[derive(Debug, Clone)]
pub struct IndexQuery {
    /// The source's own area code (FHFA CBSA code, ONS area code, ISO country code).
    pub area: String,
    pub measure: Measure,
    pub from_year: u16,
    pub to_year: u16,
}

/// One period of an index as the source reports it.
#[derive(Debug, Clone)]
pub struct IndexRecord {
    pub source: String,
    pub area: String,
    pub measure: Measure,
    /// Period as the source states it, e.g. "2019", "2019-Q3", "2019-07".
    pub period: String,
    pub value: f64,
    /// The period the series is indexed to (value = 100), as the source states it.
    pub base_period: String,
    /// Whether the source adjusts for changes in the mix of homes sold.
    pub quality_adjusted: bool,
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
    fn fetch(&self, query: &IndexQuery) -> Result<Vec<IndexRecord>, FetchError>;
}
