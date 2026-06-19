#!/usr/bin/env python3
"""Entry point: fetch data, run regressions, write outputs."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

# Allow imports from src/ without installing the package
sys.path.insert(0, str(Path(__file__).parent / "src"))

from gdp_mil_freedom.analysis import make_regression_table, run_ols_models
from gdp_mil_freedom.config import DEFAULT_YEAR, END_YEAR, OUTPUT_DIR, START_YEAR
from gdp_mil_freedom.data import build_dataset
from gdp_mil_freedom.viz import plot_all_theory_figures, plot_scatter


def main() -> None:
    parser = argparse.ArgumentParser(description="GDP–Military Expenditure OLS Analysis")
    parser.add_argument("--start", type=int, default=START_YEAR, help="Start year")
    parser.add_argument("--end", type=int, default=END_YEAR, help="End year")
    parser.add_argument("--scatter-year", type=int, default=DEFAULT_YEAR, help="Year for scatter plot")
    args = parser.parse_args()

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    print("Fetching WDI and Freedom House data...")
    df = build_dataset(args.start, args.end)
    df.to_csv(OUTPUT_DIR / "merged_data.csv", index=False)
    print(f"Merged dataset: {len(df)} country-year observations, {df['country'].nunique()} countries")

    print("\nEstimating OLS models...")
    models = run_ols_models(df)

    for name, model in models.items():
        print(f"\n=== {name.upper()} MODEL ===")
        print(model.summary())

    make_regression_table(models, OUTPUT_DIR)
    plot_scatter(df, args.scatter_year, OUTPUT_DIR)
    plot_all_theory_figures(df, args.scatter_year, OUTPUT_DIR)

    print(f"\nAll outputs written to {OUTPUT_DIR.resolve()}")


if __name__ == "__main__":
    main()
