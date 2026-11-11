"""Shared setup for the stamp duty notebooks: data access and chart style."""
from pathlib import Path

import duckdb
import matplotlib.pyplot as plt

RAW = Path(__file__).resolve().parent.parent / "data" / "raw"

COLUMNS = {
    "tid": "VARCHAR", "price": "BIGINT", "sale_date": "TIMESTAMP",
    "postcode": "VARCHAR", "property_type": "VARCHAR", "new_build": "VARCHAR",
    "tenure": "VARCHAR", "paon": "VARCHAR", "saon": "VARCHAR", "street": "VARCHAR",
    "locality": "VARCHAR", "town": "VARCHAR", "district": "VARCHAR",
    "county": "VARCHAR", "category": "VARCHAR", "record_status": "VARCHAR",
}

# Wales uses Land Transaction Tax, so the April 2025 stamp duty change did not apply there.
WALES = (
    "BLAENAU GWENT", "BRIDGEND", "CAERPHILLY", "CARDIFF", "CARMARTHENSHIRE",
    "CEREDIGION", "CONWY", "DENBIGHSHIRE", "FLINTSHIRE", "GWYNEDD",
    "ISLE OF ANGLESEY", "MERTHYR TYDFIL", "MONMOUTHSHIRE", "NEATH PORT TALBOT",
    "NEWPORT", "PEMBROKESHIRE", "POWYS", "RHONDDA CYNON TAFF", "SWANSEA",
    "THE VALE OF GLAMORGAN", "TORFAEN", "WREXHAM",
)

# Chart colours: fixed order, one per series
BLUE, ORANGE, AQUA, YELLOW, MAGENTA = "#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4"
INK, INK_SECONDARY, GRID = "#0b0b0b", "#52514e", "#e4e3df"


def connect() -> duckdb.DuckDBPyConnection:
    """Return a DuckDB connection with a `sales` view over the raw files.

    Adds a `country` column (England or Wales) based on the county.
    """
    con = duckdb.connect()
    glob = (RAW / "pp-*.csv").as_posix()
    wales = ", ".join(f"'{c}'" for c in WALES)
    con.execute(
        f"CREATE OR REPLACE VIEW sales AS SELECT *, "
        f"CASE WHEN county IN ({wales}) THEN 'Wales' ELSE 'England' END AS country "
        f"FROM read_csv('{glob}', header=false, columns={COLUMNS!r}, "
        "timestampformat='%Y-%m-%d %H:%M')"
    )
    return con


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
