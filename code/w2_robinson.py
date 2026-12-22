"""ECO346 Lab, Q13 (W2): 2023 remittances in Robinson beside Equal Earth. FA24-BED-014."""
from pathlib import Path
import geopandas as gpd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import to_hex
from matplotlib.patches import Patch

BASE = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/"
REMIT = BASE + "external/wb_remittances_raw/API_BX.TRF.PWKR.DT.GD.ZS_DS2_en_csv_v2_11345.csv"
FIG = Path(__file__).resolve().parents[1] / "figures"
FIG.mkdir(exist_ok=True)
EE, ROB, GRAY, FOCUS = "EPSG:8857", "ESRI:54030", "#bdbdbd", "BDI"

raw = pd.read_csv(REMIT, skiprows=4)
v23 = raw[["Country Code", "2023"]].rename(columns={"2023": "remit23"}).dropna()

world = gpd.read_file(BASE + "geo/world_ne110.gpkg")
world["key"] = world["ISO_A3_EH"].where(world["ADMIN"] != "Kosovo", "XKX")
world = world.merge(v23, left_on="key", right_on="Country Code", how="left")
world = world[world["CONTINENT"] != "Antarctica"].copy()

EDGES = [0, 1, 2, 5, 10, 20, np.inf]
LABELS = ["< 1", "1 - 2", "2 - 5", "5 - 10", "10 - 20", ">= 20"]
COLORS = plt.get_cmap("YlGnBu")(np.linspace(0.18, 0.98, 6))
cls = pd.cut(world["remit23"], bins=EDGES, right=False, labels=False)
face = [GRAY if pd.isna(c) else to_hex(COLORS[int(c)]) for c in cls]

projected = {"Robinson (ESRI:54030)": world.to_crs(ROB), "Equal Earth (EPSG:8857)": world.to_crs(EE)}
fig, axes = plt.subplots(1, 2, figsize=(16, 5))
for ax, (title, g) in zip(axes, projected.items()):
    g.plot(ax=ax, color=face, edgecolor="white", linewidth=0.3)
    ax.set_title(title)
    ax.set_axis_off()
    ax.set_aspect("equal")
handles = [Patch(color=c, label=l) for c, l in zip(COLORS, LABELS)] + [Patch(color=GRAY, label="No data")]
fig.legend(handles=handles, title="% of GDP", loc="lower center", ncol=7, frameon=False)
fig.suptitle("Personal remittances received, 2023 (% of GDP)\nSource: World Bank WDI; map: Natural Earth 110m")
fig.savefig(FIG / "w2_robinson_vs_equal_earth.svg", bbox_inches="tight")

for title, g in projected.items():
    share = g.area.groupby(g["CONTINENT"]).sum() / g.area.sum() * 100
    print(title, "\n", share.round(1).to_string())
focus = "BDI" if (world["key"] == FOCUS).any() else "PAK"
sel = (world["key"] == focus).to_numpy()
r, e = (g.area[sel].sum() for g in projected.values())
print(f"{focus} area ratio Robinson / Equal Earth: {r / e:.2f}")
