"""Merge sources and create analysis-ready variables."""

from __future__ import annotations

import numpy as np
import pandas as pd

from gdp_mil_freedom.config import END_YEAR, START_YEAR
from gdp_mil_freedom.data.sources import fetch_freedom_data, fetch_wdi


def build_dataset(start: int = START_YEAR, end: int = END_YEAR) -> pd.DataFrame:
    """Merge WDI and Freedom House into a country-year panel."""
    wdi = fetch_wdi(start, end)
    fh = fetch_freedom_data()

    merged = wdi.merge(fh[["iso3", "year", "freedom"]], on=["iso3", "year"], how="inner")
    merged = merged.dropna(subset=["gdp_pc", "mil_exp", "freedom"])

    merged["log_gdp_pc"] = np.log(merged["gdp_pc"])
    merged["freedom_c"] = merged["freedom"] - merged["freedom"].mean()
    merged["log_gdp_x_freedom"] = merged["log_gdp_pc"] * merged["freedom_c"]

    return merged.sort_values(["country", "year"]).reset_index(drop=True)
