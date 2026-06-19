"""OLS regression specifications."""

from __future__ import annotations

import pandas as pd
import statsmodels.formula.api as smf


def run_ols_models(df: pd.DataFrame) -> dict:
    """
    Estimate two OLS specifications:
      Model 1 — Baseline: military expenditure ~ log GDP per capita
      Model 2 — Interaction: adds freedom and log(GDP) × freedom
    """
    m1 = smf.ols("mil_exp ~ log_gdp_pc", data=df).fit(cov_type="HC1")
    m2 = smf.ols(
        "mil_exp ~ log_gdp_pc + freedom_c + log_gdp_x_freedom",
        data=df,
    ).fit(cov_type="HC1")
    return {"baseline": m1, "interaction": m2}
