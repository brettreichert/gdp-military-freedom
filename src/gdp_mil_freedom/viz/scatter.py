"""Scatter plots for the GDP–military expenditure relationship."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import statsmodels.formula.api as smf


def plot_scatter(df: pd.DataFrame, year: int, output_dir: Path) -> None:
    """Scatter: military expenditure vs log GDP, colored by freedom."""
    cross = df[df["year"] == year].copy()
    if cross.empty:
        year = int(df["year"].max())
        cross = df[df["year"] == year].copy()
        print(f"Note: using latest available year ({year}) for scatter plot.")

    sns.set_theme(style="whitegrid", context="paper", font_scale=1.1)
    fig, ax = plt.subplots(figsize=(9, 6))

    scatter = ax.scatter(
        cross["log_gdp_pc"],
        cross["mil_exp"],
        c=cross["freedom"],
        cmap="RdYlGn",
        s=60,
        alpha=0.85,
        edgecolors="0.3",
        linewidths=0.4,
    )

    x_range = np.linspace(cross["log_gdp_pc"].min(), cross["log_gdp_pc"].max(), 100)
    m1 = smf.ols("mil_exp ~ log_gdp_pc", data=cross).fit()
    y_hat = m1.params["Intercept"] + m1.params["log_gdp_pc"] * x_range
    ax.plot(x_range, y_hat, color="navy", linewidth=2, label="OLS fit (baseline)")

    cbar = fig.colorbar(scatter, ax=ax, pad=0.02)
    cbar.set_label("Freedom House score (0–100)")

    ax.set_xlabel("Log GDP per capita (constant 2015 US$)")
    ax.set_ylabel("Military expenditure (% of GDP)")
    ax.set_title(f"Military Expenditure and GDP by Freedom Level ({year})")
    ax.legend(loc="upper right", framealpha=0.9)

    plt.tight_layout()
    fig_path = output_dir / f"scatter_mil_gdp_freedom_{year}.png"
    fig.savefig(fig_path, dpi=200, bbox_inches="tight")
    plt.close(fig)
    print(f"Scatter plot saved to {fig_path}")
