"""
Theory-driven figures for the freedom interaction hypothesis.

The baseline scatter hides the story because a single average slope is flat.
These plots show how the GDP → military spending link changes with freedom.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import statsmodels.formula.api as smf
from matplotlib.lines import Line2D

FREEDOM_COLORS = {
    "Low freedom": "#c0392b",
    "Medium freedom": "#e67e22",
    "High freedom": "#27ae60",
}


def _resolve_year(df: pd.DataFrame, year: int) -> tuple[pd.DataFrame, int]:
    cross = df[df["year"] == year].copy()
    if cross.empty:
        year = int(df["year"].max())
        cross = df[df["year"] == year].copy()
        print(f"Note: using latest available year ({year}) for cross-section plots.")
    return cross, year


def _add_freedom_tercile(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["freedom_group"] = pd.qcut(
        out["freedom"],
        q=3,
        labels=list(FREEDOM_COLORS.keys()),
    )
    return out


def plot_marginal_effects(df: pd.DataFrame, output_dir: Path) -> None:
    """
    Predicted military spending vs log GDP at low, average, and high freedom.

    Directly visualizes the interaction model: slope is steeper where freedom
    is lower and flatter where freedom is higher.
    """
    model = smf.ols(
        "mil_exp ~ log_gdp_pc + freedom_c + log_gdp_x_freedom",
        data=df,
    ).fit()

    freedom_mean = df["freedom"].mean()
    freedom_levels = {
        "Low freedom (25th pct)": float(df["freedom"].quantile(0.25)),
        "Average freedom": freedom_mean,
        "High freedom (75th pct)": float(df["freedom"].quantile(0.75)),
    }

    x_grid = np.linspace(df["log_gdp_pc"].quantile(0.05), df["log_gdp_pc"].quantile(0.95), 200)

    sns.set_theme(style="whitegrid", context="paper", font_scale=1.1)
    fig, ax = plt.subplots(figsize=(9, 6))

    ax.scatter(
        df["log_gdp_pc"],
        df["mil_exp"],
        c="0.75",
        s=12,
        alpha=0.25,
        linewidths=0,
        label="Country-years (background)",
    )

    line_colors = ["#c0392b", "#34495e", "#27ae60"]
    for (label, f_val), color in zip(freedom_levels.items(), line_colors):
        f_c = f_val - freedom_mean
        y_hat = (
            model.params["Intercept"]
            + model.params["log_gdp_pc"] * x_grid
            + model.params["freedom_c"] * f_c
            + model.params["log_gdp_x_freedom"] * (x_grid * f_c)
        )
        ax.plot(
            x_grid,
            y_hat,
            color=color,
            linewidth=2.5,
            label=f"{label} (score ≈ {f_val:.0f})",
        )

    ax.set_xlabel("Log GDP per capita (constant 2015 US$)")
    ax.set_ylabel("Military expenditure (% of GDP)")
    ax.set_title("Predicted Military Spending by Freedom Level\n(interaction model, full panel)")
    ax.legend(loc="upper left", framealpha=0.95)
    ax.set_ylim(bottom=0)

    plt.tight_layout()
    path = output_dir / "plot_marginal_effects_freedom.png"
    fig.savefig(path, dpi=200, bbox_inches="tight")
    plt.close(fig)
    print(f"Marginal effects plot saved to {path}")


def plot_faceted_by_freedom(df: pd.DataFrame, year: int, output_dir: Path) -> None:
    """
    Three side-by-side panels (low / medium / high freedom) with separate fits.

    Makes it easy to compare slopes across freedom groups in one snapshot year.
    """
    cross, year = _resolve_year(df, year)
    cross = _add_freedom_tercile(cross)

    sns.set_theme(style="whitegrid", context="paper", font_scale=1.05)
    fig, axes = plt.subplots(1, 3, figsize=(14, 4.5), sharey=True)

    for ax, group in zip(axes, FREEDOM_COLORS):
        subset = cross[cross["freedom_group"] == group]
        color = FREEDOM_COLORS[group]

        ax.scatter(
            subset["log_gdp_pc"],
            subset["mil_exp"],
            c=color,
            s=45,
            alpha=0.8,
            edgecolors="white",
            linewidths=0.4,
        )

        if len(subset) >= 5:
            x_range = np.linspace(subset["log_gdp_pc"].min(), subset["log_gdp_pc"].max(), 50)
            fit = smf.ols("mil_exp ~ log_gdp_pc", data=subset).fit()
            y_hat = fit.params["Intercept"] + fit.params["log_gdp_pc"] * x_range
            ax.plot(x_range, y_hat, color="black", linewidth=2, linestyle="--")
            slope = fit.params["log_gdp_pc"]
            ax.set_title(f"{group}\n(slope = {slope:+.2f})", fontsize=11)
        else:
            ax.set_title(group, fontsize=11)

        ax.set_xlabel("Log GDP per capita")
        ax.set_ylim(0, min(cross["mil_exp"].quantile(0.98) * 1.1, 12))

    axes[0].set_ylabel("Military expenditure (% of GDP)")
    fig.suptitle(
        f"GDP and Military Spending by Freedom Group ({year})",
        fontsize=13,
        y=1.02,
    )

    plt.tight_layout()
    path = output_dir / f"plot_faceted_freedom_{year}.png"
    fig.savefig(path, dpi=200, bbox_inches="tight")
    plt.close(fig)
    print(f"Faceted freedom plot saved to {path}")


def plot_grouped_regression_lines(df: pd.DataFrame, year: int, output_dir: Path) -> None:
    """
    Single scatter with three colored regression lines (one per freedom tercile).

    Combines the raw data view with the theory: same chart, three slopes.
    """
    cross, year = _resolve_year(df, year)
    cross = _add_freedom_tercile(cross)

    sns.set_theme(style="whitegrid", context="paper", font_scale=1.1)
    fig, ax = plt.subplots(figsize=(9, 6))

    for group, color in FREEDOM_COLORS.items():
        subset = cross[cross["freedom_group"] == group]
        ax.scatter(
            subset["log_gdp_pc"],
            subset["mil_exp"],
            c=color,
            s=50,
            alpha=0.75,
            edgecolors="white",
            linewidths=0.4,
            label=f"{group} (n={len(subset)})",
        )

        if len(subset) >= 5:
            x_range = np.linspace(subset["log_gdp_pc"].min(), subset["log_gdp_pc"].max(), 50)
            fit = smf.ols("mil_exp ~ log_gdp_pc", data=subset).fit()
            y_hat = fit.params["Intercept"] + fit.params["log_gdp_pc"] * x_range
            ax.plot(x_range, y_hat, color=color, linewidth=2.5)

    ax.set_xlabel("Log GDP per capita (constant 2015 US$)")
    ax.set_ylabel("Military expenditure (% of GDP)")
    ax.set_title(f"Military Spending and GDP: Slopes Differ by Freedom ({year})")
    ax.set_ylim(0, min(cross["mil_exp"].quantile(0.98) * 1.1, 12))

    legend_handles = [
        Line2D([0], [0], color=c, linewidth=2.5, label=g) for g, c in FREEDOM_COLORS.items()
    ]
    ax.legend(handles=legend_handles, loc="upper left", framealpha=0.95)

    plt.tight_layout()
    path = output_dir / f"plot_grouped_slopes_{year}.png"
    fig.savefig(path, dpi=200, bbox_inches="tight")
    plt.close(fig)
    print(f"Grouped slopes plot saved to {path}")


def plot_all_theory_figures(df: pd.DataFrame, year: int, output_dir: Path) -> None:
    """Generate all three theory-driven alternative figures."""
    plot_marginal_effects(df, output_dir)
    plot_faceted_by_freedom(df, year, output_dir)
    plot_grouped_regression_lines(df, year, output_dir)

