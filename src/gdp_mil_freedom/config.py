from pathlib import Path

# WDI indicator codes
WDI_INDICATORS = {
    "gdp_pc": "NY.GDP.PCAP.KD",       # GDP per capita, constant 2015 US$
    "mil_exp": "MS.MIL.XPND.GD.ZS",   # Military expenditure (% of GDP)
}

FREEDOM_DATA_URL = (
    "https://ourworldindata.org/grapher/freedom-score-fh.csv"
    "?v=1&csvType=full&useColumnShortNames=false"
)

# Project paths (repo root is two levels above this file)
PROJECT_ROOT = Path(__file__).resolve().parents[2]
OUTPUT_DIR = PROJECT_ROOT / "output"

# Default analysis window
DEFAULT_YEAR = 2022
START_YEAR = 2010
END_YEAR = 2022
