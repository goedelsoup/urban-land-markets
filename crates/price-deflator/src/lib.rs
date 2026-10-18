//! price-deflator — annual consumer price indices for restating a price in another price-year.
//!
//! Built for the United States from the BLS LABSTAT flat file `cu.data.1.AllItems`, catalogued
//! as `.yidam/catalog/bls-cpi-u-all-items.md`. Retrieval is not this crate's job: `yidam
//! catalog-fetch` fetches the file, records its digest and files the bytes in the vault, and
//! this crate parses those bytes. ONS CPIH and OECD series are declared and not built.

use std::fmt;
use std::path::Path;

/// The national CPI-U series: all items, U.S. city average, not seasonally adjusted.
pub const CPI_U_NATIONAL: &str = "CUUR0000SA0";

/// The period code BLS uses for an annual average in a monthly series.
const ANNUAL_AVERAGE: &str = "M13";

const HEADER: [&str; 5] = ["series_id", "year", "period", "value", "footnote_codes"];

/// What to fetch.
#[derive(Debug, Clone)]
pub struct DeflatorQuery {
    /// ISO 3166-1 alpha-2 country code, matching the jurisdiction the price was observed in.
    pub country: String,
    /// A BLS series id to read in place of the national CPI-U, such as `CUURS49BSA0` for San
    /// Francisco–Oakland–Hayward. `None` reads [`CPI_U_NATIONAL`].
    pub series_id: Option<String>,
    pub from_year: u16,
    pub to_year: u16,
}

/// One year of an index as the source reports it.
#[derive(Debug, Clone, PartialEq)]
pub struct DeflatorRecord {
    pub country: String,
    /// The index series by name, e.g. "CPI-U, all items, U.S. city average, not seasonally
    /// adjusted".
    pub series: String,
    /// The source's own identifier for the series.
    pub series_id: String,
    pub year: u16,
    /// The annual average. `None` where the source publishes a dash in place of a value.
    pub value: Option<f64>,
    /// The reference period the series is indexed to (value = 100), where this crate knows it.
    /// The flat file does not state it; it is held only for series whose base is documented.
    pub base_period: Option<String>,
    /// The source's footnote codes for this observation, verbatim.
    pub footnotes: String,
}

/// One row of the flat file, any period.
#[derive(Debug, Clone, PartialEq)]
pub struct Observation {
    pub series_id: String,
    pub year: u16,
    /// `M01`–`M12` for months, `M13` for the annual average, `S01`–`S03` for half-years.
    pub period: String,
    pub value: Option<f64>,
    pub footnotes: String,
}

/// Retrieval failed, or the bytes in hand do not answer the query.
#[derive(Debug, Clone, PartialEq)]
pub enum FetchError {
    /// The file could not be read.
    Unavailable(String),
    /// No source for this country is built yet.
    UnsupportedCountry(String),
    /// The series does not appear in the file at all.
    NoSeries(String),
    /// A line did not have the shape the flat file documents. `line` is 1-based.
    Malformed { line: usize, reason: String },
}

impl fmt::Display for FetchError {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            FetchError::Unavailable(why) => write!(f, "source unavailable: {why}"),
            FetchError::UnsupportedCountry(c) => write!(f, "no price index source built for {c}"),
            FetchError::NoSeries(id) => write!(f, "series {id} is not in the file"),
            FetchError::Malformed { line, reason } => write!(f, "line {line}: {reason}"),
        }
    }
}

impl std::error::Error for FetchError {}

/// The retrieval interface every implementation of this connector provides.
pub trait Connector {
    fn fetch(&self, query: &DeflatorQuery) -> Result<Vec<DeflatorRecord>, FetchError>;
}

/// The BLS `cu.data.1.AllItems` flat file, parsed.
#[derive(Debug, Clone)]
pub struct BlsFlatFile {
    observations: Vec<Observation>,
}

impl BlsFlatFile {
    /// Read the file from disk — the vault copy `yidam catalog-fetch` filed, or a fixture.
    pub fn from_path(path: impl AsRef<Path>) -> Result<Self, FetchError> {
        let path = path.as_ref();
        let text = std::fs::read_to_string(path)
            .map_err(|e| FetchError::Unavailable(format!("{}: {e}", path.display())))?;
        Self::parse(&text)
    }

    /// Parse the file's text. BLS serves it with CRLF line endings; LF is accepted too.
    pub fn parse(text: &str) -> Result<Self, FetchError> {
        let mut lines = text.lines().enumerate();
        let header: Vec<&str> = match lines.next() {
            Some((_, h)) => h.split('\t').map(str::trim).collect(),
            None => {
                return Err(FetchError::Malformed {
                    line: 1,
                    reason: "empty file".into(),
                })
            }
        };
        if header != HEADER {
            return Err(FetchError::Malformed {
                line: 1,
                reason: format!("header is {header:?}, expected {HEADER:?}"),
            });
        }

        let mut observations = Vec::new();
        for (i, line) in lines {
            let n = i + 1;
            if line.trim().is_empty() {
                continue;
            }
            let fields: Vec<&str> = line.split('\t').map(str::trim).collect();
            if fields.len() != HEADER.len() {
                return Err(FetchError::Malformed {
                    line: n,
                    reason: format!("{} fields, expected {}", fields.len(), HEADER.len()),
                });
            }
            let year = fields[1]
                .parse::<u16>()
                .map_err(|e| FetchError::Malformed {
                    line: n,
                    reason: format!("year {:?}: {e}", fields[1]),
                })?;
            let value = match fields[3] {
                "-" => None,
                v => Some(v.parse::<f64>().map_err(|e| FetchError::Malformed {
                    line: n,
                    reason: format!("value {v:?}: {e}"),
                })?),
            };
            observations.push(Observation {
                series_id: fields[0].to_string(),
                year,
                period: fields[2].to_string(),
                value,
                footnotes: fields[4].to_string(),
            });
        }
        Ok(Self { observations })
    }

    /// Every row, any period, in file order.
    pub fn observations(&self) -> &[Observation] {
        &self.observations
    }
}

impl Connector for BlsFlatFile {
    /// Annual averages (`M13`) of the requested series, for years in the query's range.
    fn fetch(&self, query: &DeflatorQuery) -> Result<Vec<DeflatorRecord>, FetchError> {
        if query.country != "US" {
            return Err(FetchError::UnsupportedCountry(query.country.clone()));
        }
        let id = query.series_id.as_deref().unwrap_or(CPI_U_NATIONAL);
        let mut found = false;
        let mut records = Vec::new();
        for o in self.observations.iter().filter(|o| o.series_id == id) {
            found = true;
            if o.period != ANNUAL_AVERAGE || o.year < query.from_year || o.year > query.to_year {
                continue;
            }
            records.push(DeflatorRecord {
                country: query.country.clone(),
                series: series_name(id),
                series_id: id.to_string(),
                year: o.year,
                value: o.value,
                base_period: base_period(id),
                footnotes: o.footnotes.clone(),
            });
        }
        if !found {
            return Err(FetchError::NoSeries(id.to_string()));
        }
        Ok(records)
    }
}

/// A name for the series, read off the BLS series-id layout: `CU`, seasonal code, periodicity
/// code, a four-character area code, then the item code.
fn series_name(id: &str) -> String {
    if id == CPI_U_NATIONAL {
        return "CPI-U, all items, U.S. city average, not seasonally adjusted".into();
    }
    match id.get(4..8) {
        Some(area) if id.starts_with("CUU") && id.ends_with("SA0") => {
            format!("CPI-U, all items, BLS area {area}, not seasonally adjusted")
        }
        _ => format!("BLS series {id}"),
    }
}

/// The base period, held only where BLS documents it for the series: 1982–84 = 100 for the
/// national CPI-U. Area series do not all share it, so nothing is assumed for them.
fn base_period(id: &str) -> Option<String> {
    (id == CPI_U_NATIONAL).then(|| "1982-84=100".into())
}

#[cfg(test)]
mod tests {
    use super::*;

    const FIXTURE: &str = include_str!("../fixtures/cu.data.1.AllItems.excerpt");

    fn us(from: u16, to: u16, series_id: Option<&str>) -> DeflatorQuery {
        DeflatorQuery {
            country: "US".into(),
            series_id: series_id.map(String::from),
            from_year: from,
            to_year: to,
        }
    }

    #[test]
    fn the_fixture_keeps_the_crlf_bls_serves() {
        assert!(
            FIXTURE.contains("\r\n"),
            "fixture was normalized; see .gitattributes"
        );
    }

    #[test]
    fn national_annual_averages_as_the_source_states_them() {
        let file = BlsFlatFile::parse(FIXTURE).unwrap();
        let recs = file.fetch(&us(1900, 2100, None)).unwrap();
        let years: Vec<u16> = recs.iter().map(|r| r.year).collect();
        assert_eq!(years, [1913, 1984, 1990, 1999, 2019, 2023, 2024, 2025]);
        let y2019 = recs.iter().find(|r| r.year == 2019).unwrap();
        assert_eq!(y2019.value, Some(255.657));
        assert_eq!(y2019.base_period.as_deref(), Some("1982-84=100"));
        assert_eq!(y2019.series_id, CPI_U_NATIONAL);
    }

    #[test]
    fn the_range_is_inclusive() {
        let file = BlsFlatFile::parse(FIXTURE).unwrap();
        let recs = file.fetch(&us(1990, 2019, None)).unwrap();
        let years: Vec<u16> = recs.iter().map(|r| r.year).collect();
        assert_eq!(years, [1990, 1999, 2019]);
    }

    #[test]
    fn a_dash_is_a_missing_value_with_its_footnote() {
        let file = BlsFlatFile::parse(FIXTURE).unwrap();
        let oct = file
            .observations()
            .iter()
            .find(|o| o.series_id == CPI_U_NATIONAL && o.year == 2025 && o.period == "M10")
            .unwrap();
        assert_eq!(oct.value, None);
        assert_eq!(oct.footnotes, "X");
    }

    #[test]
    fn an_area_series_carries_no_assumed_base() {
        let file = BlsFlatFile::parse(FIXTURE).unwrap();
        let recs = file.fetch(&us(2019, 2019, Some("CUURS49BSA0"))).unwrap();
        assert_eq!(recs.len(), 1);
        assert_eq!(recs[0].value, Some(295.004));
        assert_eq!(recs[0].base_period, None);
        assert_eq!(
            recs[0].series,
            "CPI-U, all items, BLS area S49B, not seasonally adjusted"
        );
    }

    #[test]
    fn lf_line_endings_parse_the_same() {
        let lf = FIXTURE.replace("\r\n", "\n");
        let a = BlsFlatFile::parse(FIXTURE).unwrap();
        let b = BlsFlatFile::parse(&lf).unwrap();
        assert_eq!(a.observations(), b.observations());
    }

    #[test]
    fn a_series_not_in_the_file_is_named() {
        let file = BlsFlatFile::parse(FIXTURE).unwrap();
        let err = file
            .fetch(&us(2000, 2020, Some("CUUR9999SA0")))
            .unwrap_err();
        assert_eq!(err, FetchError::NoSeries("CUUR9999SA0".into()));
    }

    #[test]
    fn other_countries_are_refused_not_guessed() {
        let file = BlsFlatFile::parse(FIXTURE).unwrap();
        let mut q = us(2000, 2020, None);
        q.country = "GB".into();
        assert_eq!(
            file.fetch(&q).unwrap_err(),
            FetchError::UnsupportedCountry("GB".into())
        );
    }

    /// Against the whole file `yidam catalog-fetch bls-cpi-u-all-items` filed in the vault:
    /// `PRICE_DEFLATOR_BLS_FILE=<vault path> cargo test -- --ignored`.
    #[test]
    #[ignore = "needs the fetched flat file; set PRICE_DEFLATOR_BLS_FILE"]
    fn the_whole_file_parses() {
        let path = std::env::var("PRICE_DEFLATOR_BLS_FILE").expect("PRICE_DEFLATOR_BLS_FILE");
        let file = BlsFlatFile::from_path(path).unwrap();
        let recs = file.fetch(&us(1913, 2100, None)).unwrap();
        assert_eq!(recs.first().map(|r| r.year), Some(1913));
        assert!(recs.iter().all(|r| r.value.is_some()));
    }

    #[test]
    fn a_wrong_header_is_malformed() {
        let err = BlsFlatFile::parse("a\tb\n").unwrap_err();
        assert!(matches!(err, FetchError::Malformed { line: 1, .. }));
    }
}
