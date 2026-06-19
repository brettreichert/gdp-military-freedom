"""Download raw data from WDI and Freedom House (via Our World in Data)."""

from __future__ import annotations

import numpy as np
import pandas as pd
import wbgapi as wb

from gdp_mil_freedom.config import FREEDOM_DATA_URL, START_YEAR, WDI_INDICATORS, END_YEAR


def fetch_wdi(start: int = START_YEAR, end: int = END_YEAR) -> pd.DataFrame:
    """Download GDP per capita and military expenditure from WDI."""
    raw = wb.data.DataFrame(
        list(WDI_INDICATORS.values()),
        time=range(start, end + 1),
        skipBlanks=True,
        labels=True,
        numericTimeKeys=True,
    )
    raw = raw.reset_index()
    year_cols = [c for c in raw.columns if isinstance(c, (int, np.integer))]
    id_vars = ["economy", "Country", "series"]
    long = raw.melt(id_vars=id_vars, value_vars=year_cols, var_name="year", value_name="value")
    long = long.dropna(subset=["value"])

    code_to_name = {v: k for k, v in WDI_INDICATORS.items()}
    long["variable"] = long["series"].map(code_to_name)
    wide = long.pivot_table(
        index=["economy", "Country", "year"],
        columns="variable",
        values="value",
        aggfunc="first",
    ).reset_index()
    wide = wide.rename(columns={"Country": "country", "economy": "iso3"})

    # Keep real countries only (3-letter ISO codes)
    wide = wide[wide["iso3"].str.len() == 3]
    wide["year"] = wide["year"].astype(int)
    return wide


def fetch_freedom_data() -> pd.DataFrame:
    """Download Freedom House scores via Our World in Data (ISO3 codes)."""
    fh = pd.read_csv(FREEDOM_DATA_URL)
    fh = fh.rename(
        columns={
            "Entity": "country",
            "Code": "iso3",
            "Year": "year",
            "Total democracy score": "freedom",
        }
    )
    fh = fh[["iso3", "country", "year", "freedom"]].copy()
    fh = fh.dropna(subset=["freedom", "iso3"])
    fh = fh[~fh["iso3"].str.startswith("OWID_")]
    fh["year"] = fh["year"].astype(int)
    return fh
