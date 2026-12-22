"""ECO346 Lab, Q14 (D2): Fisher-Jenks with 7 classes beside 5. FA24-BED-014."""
from pathlib import Path
import geopandas as gpd
import mapclassify as mc
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import to_hex
from matplotlib.patches import Patch

BASE = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/"
FIG = Path(__file__).resolve().parents[1] / "figures"
FIG.mkdir(exist_ok=True)
ALBERS = "+proj=aea +lat_1=25 +lat_2=35 +lat_0=30 +lon_0=69 +datum=WGS84 +units=m +no_defs"
GRAY, FD = "#bdbdbd", 114

hh = pd.read_csv(BASE + "pslm_hh_subset.csv")
n_hh = hh.groupby("dist_code").size()
v = hh.dropna(subset=["hh_inc_remit_for"]).copy()
v["wy"] = v["hhweight"] * (v["hh_inc_remit_for"] > 0)
g = v.groupby("dist_code")[["wy", "hhweight"]].sum()
dist = pd.DataFrame({"share": g["wy"] / g["hhweight"], "n_hh": n_hh})

world = gpd.read_file(BASE + "geo/pak_districts_pslm2019.gpkg")
world["dist_code"] = world["dist_code"].astype("Int64")
world = world.merge(dist.reset_index(), on="dist_code", how="left").to_crs(ALBERS)

fig, axes = plt.subplots(1, 2, figsize=(15, 9))
for ax, k in zip(axes, [5, 7]):
    fj = mc.FisherJenks(dist["share"].to_numpy(), k=k)
    cls = pd.Series(fj.yb, index=dist.index)
    pal = plt.get_cmap("YlOrBr")(np.linspace(0.10, 0.95, k))
    s = world[world["share"].notna()]
    s.plot(ax=ax, color=[to_hex(pal[cls[int(c)]]) for c in s["dist_code"]], edgecolor="#6f6f6f", linewidth=0.2)
    ns = world[world["share"].isna()]
    ns.plot(ax=ax, color=GRAY, edgecolor="#6f6f6f", linewidth=0.2)
    for geom in ns.geometry:
        p = geom.representative_point()
        ax.text(p.x, p.y, "not surveyed", ha="center", fontsize=5.5, style="italic")
    world[world["n_hh"] < 50].plot(ax=ax, facecolor="none", edgecolor="black", hatch="/////", linewidth=0.2)
    lows = [0] + list(fj.bins[:-1])
    h = [Patch(color=pal[i], label=f"{i + 1}: {lows[i] * 100:.2f} - {fj.bins[i] * 100:.2f}% (n = {fj.counts[i]})")
         for i in range(k)]
    h += [Patch(color=GRAY, label="Not surveyed"), Patch(facecolor="white", edgecolor="black", hatch="/////",
                                                        label="Fewer than 50 households")]
    ax.legend(handles=h, loc="upper center", bbox_to_anchor=(0.5, 0.02), frameon=False, fontsize=8.5)
    ax.set_title(f"Fisher-Jenks, {k} classes")
    ax.set_axis_off()
    ax.set_aspect("equal")
    print(f"k={k} upper bounds (%):", np.round(fj.bins * 100, 2).tolist(), "counts:", fj.counts.tolist())
    print(f"  Kohistan share {dist.loc[FD, 'share'] * 100:.2f}% -> class {cls[FD] + 1}")
fig.suptitle("Households receiving foreign remittances by district (weighted %)\nSource: PBS, PSLM 2019-20")
fig.savefig(FIG / "d2_jenks_5_vs_7.svg", bbox_inches="tight")
