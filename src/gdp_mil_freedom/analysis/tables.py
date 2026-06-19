"""Stargazer-style regression tables."""

from __future__ import annotations

from pathlib import Path

from stargazer.stargazer import Stargazer


def make_regression_table(models: dict, output_dir: Path) -> None:
    """Export stargazer-style regression table to LaTeX and HTML."""
    stargazer = Stargazer(list(models.values()))
    stargazer.dependent_variable_name("Military expenditure (% of GDP)")
    stargazer.covariate_order(
        ["log_gdp_pc", "freedom_c", "log_gdp_x_freedom", "Intercept"],
        restrict=True,
    )
    stargazer.rename_covariates(
        {
            "log_gdp_pc": "Log GDP per capita",
            "freedom_c": "Freedom (centered)",
            "log_gdp_x_freedom": "Log GDP $\\times$ Freedom",
            "Intercept": "Constant",
        }
    )
    stargazer.add_custom_notes(
        [
            "Robust standard errors (HC1) in parentheses.",
            "Freedom score from Freedom House Freedom in the World (0–100).",
            "GDP per capita from WDI (constant 2015 US$).",
            "Military expenditure from WDI/SIPRI (% of GDP).",
        ]
    )
    stargazer.significant_digits(3)
    stargazer.show_degrees_of_freedom(False)

    latex_path = output_dir / "regression_table.tex"
    html_path = output_dir / "regression_table.html"

    latex_path.write_text(stargazer.render_latex(), encoding="utf-8")
    html_path.write_text(stargazer.render_html(), encoding="utf-8")

    print("\n--- Regression Table (console) ---")
    print(stargazer)
