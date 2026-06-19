# GDP, Military Expenditure, and Freedom — Regression Analysis

Academic OLS analysis of the relationship between GDP per capita and military expenditure, with Freedom House scores as a moderating variable.

## Project layout

```
ASP3 Test/
├── run.py                          # run the full pipeline
├── requirements.txt
├── output/                         # generated tables, plots, CSV
└── src/
    └── gdp_mil_freedom/
        ├── config.py               # paths, years, indicator codes
        ├── data/
        │   ├── sources.py          # download WDI + freedom data
        │   └── prepare.py          # merge & create variables
        ├── analysis/
        │   ├── ols.py              # regression models
        │   └── tables.py           # stargazer output
        └── viz/
            ├── scatter.py          # original single-line scatter
            └── theory_plots.py     # interaction-focused figures
```

## Data sources

| Variable | Source | Indicator |
|----------|--------|-----------|
| GDP per capita | World Development Indicators (WDI) | `NY.GDP.PCAP.KD` |
| Military expenditure | WDI / SIPRI | `MS.MIL.XPND.GD.ZS` |
| Freedom score | Freedom House *Freedom in the World* (via [Our World in Data](https://ourworldindata.org/grapher/freedom-score-fh)) | Total score (0–100) |

## Models

1. **Baseline OLS** — Military expenditure (% of GDP) ~ log(GDP per capita)
2. **Interaction OLS** — Adds centered freedom score and log(GDP) × freedom interaction

Both models use HC1 robust standard errors.

## Setup and run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python run.py
```

Optional arguments:

```bash
python run.py --start 2000 --end 2022 --scatter-year 2022
```

## Outputs (`output/`)

- `merged_data.csv` — analysis dataset
- `regression_table.tex` — LaTeX table (stargazer-style)
- `regression_table.html` — HTML regression table
- `scatter_mil_gdp_freedom_YYYY.png` — original scatter (single average slope)
- `plot_marginal_effects_freedom.png` — predicted lines from interaction model
- `plot_faceted_freedom_YYYY.png` — three panels by freedom tercile
- `plot_grouped_slopes_YYYY.png` — one chart, three slopes by freedom group
