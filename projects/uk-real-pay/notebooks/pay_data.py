"""Shared setup for the real pay notebooks: load data, adjust for inflation, chart style."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

RAW = Path(__file__).resolve().parent.parent / "data" / "raw"
BASE_YEAR = 2025  # real pay is shown in April 2025 prices

# Chart colours: fixed order, one per series
BLUE, ORANGE, AQUA, YELLOW = "#2a78d6", "#eb6834", "#1baf7a", "#eda100"
INK, INK_SECONDARY, GRID, MUTED = "#0b0b0b", "#52514e", "#e4e3df", "#c9c8c2"

TYPES = {
    "countries": "country",
    "regions": "region",
    "local authorities: district / unitary (as of April 2023)": "local authority",
}


def load_cpih_april() -> pd.Series:
    """CPIH index for April of each year, matching the ASHE survey date."""
    cpih = pd.read_csv(RAW / "cpih_monthly.csv")
    april = cpih[cpih["date"].str.endswith("APR")].copy()
    april["year"] = april["date"].str[:4].astype(int)
    return april.set_index("year")["value"]


def load_pay() -> pd.DataFrame:
    """Median full-time weekly pay, one row per area and year.

    Columns: level, name, code, year, pay (nominal £), cv (%), real (£, April 2025 prices).
    """
    raw = pd.read_csv(RAW / "ashe_weekly_pay.csv")
    pay = raw.pivot_table(
        index=["GEOGRAPHY_TYPE", "GEOGRAPHY_NAME", "GEOGRAPHY_CODE", "DATE_NAME"],
        columns="MEASURES_NAME", values="OBS_VALUE",
    ).reset_index()
    pay.columns.name = None
    pay = pay.rename(columns={
        "GEOGRAPHY_TYPE": "level", "GEOGRAPHY_NAME": "name", "GEOGRAPHY_CODE": "code",
        "DATE_NAME": "year", "Value": "pay", "Confidence": "cv",
    })
    pay["level"] = pay["level"].map(TYPES)
    cpih = load_cpih_april()
    pay["real"] = pay["pay"] * cpih[BASE_YEAR] / pay["year"].map(cpih)
    return pay.dropna(subset=["pay"])


def change_with_ci(pay: pd.DataFrame, start: int = 2008, end: int = BASE_YEAR) -> pd.DataFrame:
    """Real pay change between two years for each area, with a 95% confidence interval.

    ASHE publishes a coefficient of variation (CV) for each estimate. Treating the two
    years as independent samples, the standard error of the log change is
    sqrt(cv_start^2 + cv_end^2). This is cautious: ASHE re-surveys many of the same
    jobs each year, so the true interval is probably narrower.
    """
    both = pay[pay["year"].isin([start, end])].pivot(index=["name", "code"], columns="year", values=["real", "cv"])
    out = pd.DataFrame({f"real_{start}": both["real"][start], f"real_{end}": both["real"][end]})
    ratio = out[f"real_{end}"] / out[f"real_{start}"]
    se = np.sqrt((both["cv"][start] / 100) ** 2 + (both["cv"][end] / 100) ** 2)
    out["change_pct"] = (ratio - 1) * 100
    out["ci_low"] = (ratio * np.exp(-1.96 * se) - 1) * 100
    out["ci_high"] = (ratio * np.exp(1.96 * se) - 1) * 100
    return out.dropna().reset_index()


def apply_style() -> None:
    """Quiet axes and grid so the data stands out."""
    plt.rcParams.update({
        "figure.figsize": (11, 5),
        "figure.facecolor": "#fcfcfb",
        "axes.facecolor": "#fcfcfb",
        "axes.edgecolor": GRID,
        "axes.labelcolor": INK_SECONDARY,
        "axes.titlecolor": INK,
        "axes.titlesize": 13,
        "axes.titleweight": "bold",
        "axes.titlelocation": "left",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "axes.grid.axis": "y",
        "grid.color": GRID,
        "grid.linewidth": 0.8,
        "xtick.color": INK_SECONDARY,
        "ytick.color": INK_SECONDARY,
        "lines.linewidth": 2,
        "legend.frameon": False,
    })
