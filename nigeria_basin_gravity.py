"""
Nigeria basin gravity: compare WGM2012 complete Bouguer and isostatic anomalies
across sampled areas in Nigeria's sedimentary basins and basement.

Inputs (not included in the shareable project, see README.md):
  data/grid_bouguer_2.5_15_4_14.txt
  data/grid_isostatic_2.5_15_4_14.txt
  data/grid_topography_2.5_15_4_14.txt
  data/grid_freeair_2.5_15_4_14.txt (optional, used only for a consistency check)

Outputs: figures/fig01_maps.png, figures/fig02_sample_areas.png,
         figures/fig03_profile.png, results/*.csv
"""
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.path import Path as MPath
from scipy.ndimage import median_filter
import cartopy.io.shapereader as shpreader

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.environ.get("DATA_DIR", os.path.join(HERE, "data"))
FIG = os.path.join(HERE, "figures")
RES = os.path.join(HERE, "results")
os.makedirs(FIG, exist_ok=True)
os.makedirs(RES, exist_ok=True)

BOX = "2.5_15_4_14"
HALF = 0.25  # half-width of each sample square, degrees (0.5 x 0.5 degree squares)

# Sample squares. These are small sampled areas placed at named locations,
# NOT basin boundaries. Centres are given in decimal degrees.
SAMPLES = [
    # key, label used in figures, centre lon, centre lat, group
    ("sokoto", "Sokoto Basin\n(Sokoto area)", 5.2, 12.9, "basin"),
    ("chad", "Chad Basin\n(Nigerian side)", 13.0, 12.5, "basin"),
    ("bida", "Bida Basin\n(Bida area)", 6.0, 9.1, "basin"),
    ("upper_benue", "Upper Benue\nTrough", 11.0, 10.0, "basin"),
    ("middle_benue", "Middle Benue\nTrough (Makurdi)", 8.6, 7.75, "basin"),
    ("anambra", "Anambra Basin", 7.0, 6.3, "basin"),
    ("niger_delta", "Niger Delta", 6.0, 5.6, "basin"),
    ("sw_basement", "SW basement\n(Ibadan area)", 3.9, 7.6, "basement"),
    ("n_central_basement", "N-central\nbasement", 7.6, 10.6, "basement"),
    ("jos", "Jos Plateau", 8.9, 9.8, "basement"),
]

# Short labels drawn on the maps (large, few)
MAP_LABELS = {
    "sokoto": "Sokoto\nBasin",
    "chad": "Chad\nBasin",
    "bida": "Bida\nBasin",
    "upper_benue": "Upper\nBenue",
    "middle_benue": "Middle\nBenue",
    "anambra": "Anambra",
    "niger_delta": "Niger\nDelta",
    "jos": "Jos\nPlateau",
}
# label offsets (lon, lat) and alignment for the map labels
LABEL_POS = {
    "sokoto": (-0.45, 0.0, "right"),
    "chad": (0.45, 0.0, "left"),
    "bida": (-0.45, 0.0, "right"),
    "upper_benue": (0.45, 0.0, "left"),
    "middle_benue": (0.45, 0.0, "left"),
    "anambra": (0.0, 0.45, "center"),
    "niger_delta": (-0.5, -0.15, "right"),
    "jos": (0.0, 0.45, "center"),
}

# Profile: north to south along 6.0 E, from 13.6 N to 4.4 N
PROFILE_LON = 6.0


def load(kind):
    path = os.path.join(DATA, f"grid_{kind}_{BOX}.txt")
    d = pd.read_csv(path, comment="#", sep=r"\s+", names=["lon", "lat", "v"])
    return d.pivot(index="lat", columns="lon", values="v")


def nigeria_geometry():
    path = shpreader.natural_earth(resolution="10m", category="cultural", name="admin_0_countries")
    for rec in shpreader.Reader(path).records():
        if rec.attributes.get("ADMIN") == "Nigeria":
            return rec.geometry
    raise RuntimeError("Nigeria not found in Natural Earth countries")


def inside_mask(geom, lon, lat):
    LON, LAT = np.meshgrid(lon, lat)
    pts = np.c_[LON.ravel(), LAT.ravel()]
    inside = np.zeros(len(pts), bool)
    for part in getattr(geom, "geoms", [geom]):
        inside |= MPath(np.asarray(part.exterior.coords)).contains_points(pts)
    return inside.reshape(LON.shape)


def draw_border(ax, geom, **kw):
    for part in getattr(geom, "geoms", [geom]):
        x, y = part.exterior.xy
        ax.plot(x, y, **kw)


def sample_mask(lon, lat, inside, lo, la, half=HALF):
    return (np.abs(lat - la) <= half)[:, None] & (np.abs(lon - lo) <= half)[None, :] & inside


def main():
    B = load("bouguer")
    I = load("isostatic")
    T = load("topography")
    lon = B.columns.values
    lat = B.index.values
    geom = nigeria_geometry()
    inside = inside_mask(geom, lon, lat)

    # QA: isolated spikes, mostly in rugged terrain in the south-east.
    # A 3x3 median filter is used for display only; statistics use the original grids.
    Bf = median_filter(B.values, 3)
    If = median_filter(I.values, 3)
    qa = {
        "bouguer_cells_changed_gt5mGal_pct": 100 * (np.abs(Bf - B.values)[inside] > 5).mean(),
        "isostatic_cells_changed_gt5mGal_pct": 100 * (np.abs(If - I.values)[inside] > 5).mean(),
    }

    ref_B = float(np.median(B.values[inside]))
    ref_I = float(np.median(I.values[inside]))

    rows = []
    for key, label, lo, la, group in SAMPLES:
        m = sample_mask(lon, lat, inside, lo, la)
        rows.append({
            "key": key,
            "area": label.replace("\n", " "),
            "group": group,
            "centre_lon": lo,
            "centre_lat": la,
            "half_width_deg": HALF,
            "n_cells": int(m.sum()),
            "bouguer_median_mGal": round(float(np.median(B.values[m])), 1),
            "bouguer_minus_nigeria_median_mGal": round(float(np.median(B.values[m])) - ref_B, 1),
            "isostatic_median_mGal": round(float(np.median(I.values[m])), 1),
            "isostatic_minus_nigeria_median_mGal": round(float(np.median(I.values[m])) - ref_I, 1),
            "elevation_median_m": round(float(np.median(T.values[m])), 0),
        })
    S = pd.DataFrame(rows)
    S.to_csv(os.path.join(RES, "sample_areas.csv"), index=False)

    # Sensitivity: same centres with larger 0.8 x 0.8 degree squares
    rows = []
    for key, label, lo, la, group in SAMPLES:
        m = sample_mask(lon, lat, inside, lo, la, half=0.4)
        rows.append({
            "key": key,
            "n_cells": int(m.sum()),
            "bouguer_median_mGal": round(float(np.median(B.values[m])), 1),
            "isostatic_median_mGal": round(float(np.median(I.values[m])), 1),
        })
    pd.DataFrame(rows).to_csv(os.path.join(RES, "sample_areas_sensitivity_0p8deg.csv"), index=False)

    summary = pd.DataFrame([{
        "nigeria_cells": int(inside.sum()),
        "nigeria_bouguer_median_mGal": round(ref_B, 1),
        "nigeria_isostatic_median_mGal": round(ref_I, 1),
        "nigeria_bouguer_p5_mGal": round(float(np.percentile(B.values[inside], 5)), 1),
        "nigeria_bouguer_p95_mGal": round(float(np.percentile(B.values[inside], 95)), 1),
        "nigeria_isostatic_p5_mGal": round(float(np.percentile(I.values[inside], 5)), 1),
        "nigeria_isostatic_p95_mGal": round(float(np.percentile(I.values[inside], 95)), 1),
        **{k: round(v, 2) for k, v in qa.items()},
    }])
    summary.to_csv(os.path.join(RES, "nigeria_summary.csv"), index=False)

    # ---------------- Profile ----------------
    j = int(np.argmin(np.abs(lon - PROFILE_LON)))
    pm = inside[:, j]
    P = pd.DataFrame({
        "lat": lat[pm],
        "lon": lon[j],
        "bouguer_mGal": B.values[pm, j],
        "isostatic_mGal": I.values[pm, j],
        "elevation_m": T.values[pm, j],
    })
    P.to_csv(os.path.join(RES, "profile_6E.csv"), index=False)

    make_maps(lon, lat, Bf, If, inside, geom)
    make_bars(S, ref_B, ref_I)
    make_profile(P)
    print(S.to_string(index=False))
    print(summary.to_string(index=False))


def make_maps(lon, lat, Bf, If, inside, geom):
    plt.rcParams.update({"font.size": 15})
    fig, axs = plt.subplots(2, 1, figsize=(9, 17.2))
    panels = [
        (Bf, "Complete Bouguer anomaly", (-40, 60)),
        (If, "Isostatic anomaly", (-40, 40)),
    ]
    for ax, (g, title, (lo_off, hi_off)) in zip(axs, panels):
        v = np.where(inside, g, np.nan)
        # colour scale centred on the Nigeria median so blue = below, red = above
        ref = np.nanmedian(v)
        lim = np.nanpercentile(np.abs(v - ref), 97)
        im = ax.pcolormesh(lon, lat, v - ref, cmap="RdBu_r", vmin=-lim, vmax=lim, shading="auto")
        draw_border(ax, geom, color="black", lw=1.6)
        for key, label, slo, sla, group in SAMPLES:
            if key not in MAP_LABELS:
                continue
            ax.add_patch(Rectangle((slo - HALF, sla - HALF), 2 * HALF, 2 * HALF,
                                   fill=False, ec="black", lw=2.0))
            dx, dy, ha = LABEL_POS[key]
            va = "center" if dy == 0 else ("bottom" if dy > 0 else "top")
            ax.text(slo + dx, sla + dy, MAP_LABELS[key], fontsize=17, fontweight="bold",
                    ha=ha, va=va, color="black",
                    bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.8))
        ax.set_xlim(2.4, 15.0)
        ax.set_ylim(3.9, 14.1)
        ax.set_aspect(1 / np.cos(np.deg2rad(9)))
        ax.set_title(title, fontsize=22, pad=10)
        ax.set_xticks(np.arange(4, 15, 2))
        ax.set_yticks(np.arange(4, 15, 2))
        ax.set_xticklabels([f"{x}°E" for x in np.arange(4, 15, 2)], fontsize=14)
        ax.set_yticklabels([f"{y}°N" for y in np.arange(4, 15, 2)], fontsize=14)
        cb = fig.colorbar(im, ax=ax, orientation="horizontal", fraction=0.05, pad=0.04, shrink=0.85)
        cb.set_label(f"mGal relative to Nigeria median ({ref:.0f} mGal)", fontsize=15)
        cb.ax.tick_params(labelsize=13)
    fig.suptitle("Gravity anomalies over Nigeria (WGM2012)", fontsize=25, fontweight="bold", y=0.995)
    fig.text(0.5, 0.005,
             "Squares are 0.5° x 0.5° sampled areas, not basin boundaries. Maps shown after a 3x3 median filter.\n"
             "Data: WGM2012, Bureau Gravimétrique International (BGI). Boundary: Natural Earth.",
             ha="center", fontsize=12, color="#333333")
    fig.tight_layout(rect=(0, 0.025, 1, 0.985))
    fig.savefig(os.path.join(FIG, "fig01_maps.png"), dpi=130)
    plt.close(fig)


def make_bars(S, ref_B, ref_I):
    plt.rcParams.update({"font.size": 16})
    S = S.iloc[::-1]  # first sample at top
    y = np.arange(len(S))
    h = 0.38
    fig, ax = plt.subplots(figsize=(12, 9.5))
    b1 = ax.barh(y + h / 2, S["bouguer_minus_nigeria_median_mGal"], height=h, color="#4c4c4c", label="Complete Bouguer")
    b2 = ax.barh(y - h / 2, S["isostatic_minus_nigeria_median_mGal"], height=h, color="#d95f02", label="Isostatic")
    ax.axvline(0, color="black", lw=1.2)
    ax.set_yticks(y)
    labels = list(S["area"])
    ax.set_yticklabels(labels, fontsize=16)
    ax.set_xlabel("Median anomaly minus Nigeria median (mGal)", fontsize=17)
    ax.set_title("Gravity anomalies in sampled areas", fontsize=21, fontweight="bold", pad=12)
    ax.legend(fontsize=15, loc="upper center", bbox_to_anchor=(0.5, -0.09), ncol=2, frameon=False)
    ax.grid(axis="x", alpha=0.3)
    ax.tick_params(axis="x", labelsize=14)
    for bars in (b1, b2):
        for r in bars:
            w = r.get_width()
            ax.text(w + (1.2 if w >= 0 else -1.2), r.get_y() + r.get_height() / 2, f"{w:+.0f}",
                    va="center", ha="left" if w >= 0 else "right", fontsize=13)
    xmin = min(S["bouguer_minus_nigeria_median_mGal"].min(), S["isostatic_minus_nigeria_median_mGal"].min())
    xmax = max(S["bouguer_minus_nigeria_median_mGal"].max(), S["isostatic_minus_nigeria_median_mGal"].max())
    ax.set_xlim(xmin - 12, xmax + 12)
    fig.text(0.5, 0.005,
             f"Each value is the median in a 0.5° x 0.5° square. Nigeria medians: Bouguer {ref_B:.0f} mGal, isostatic {ref_I:.0f} mGal.\n"
             "Sampled areas are not basin boundaries. Data: WGM2012, BGI.",
             ha="center", fontsize=12, color="#333333")
    fig.tight_layout(rect=(0, 0.08, 1, 1))
    fig.savefig(os.path.join(FIG, "fig02_sample_areas.png"), dpi=130)
    plt.close(fig)


def make_profile(P):
    plt.rcParams.update({"font.size": 16})
    fig, axs = plt.subplots(2, 1, figsize=(9, 11), sharex=True,
                            gridspec_kw={"height_ratios": [2.2, 1]})
    ax = axs[0]
    ax.plot(P["lat"], P["bouguer_mGal"] - np.median(P["bouguer_mGal"]), color="#4c4c4c", lw=2.8,
            label="Complete Bouguer (minus profile median)")
    ax.plot(P["lat"], P["isostatic_mGal"] - np.median(P["isostatic_mGal"]), color="#d95f02", lw=2.8,
            label="Isostatic (minus profile median)")
    ax.axhline(0, color="black", lw=0.8)
    ax.set_ylabel("mGal", fontsize=17)
    ax.legend(fontsize=14, loc="upper right")
    ax.grid(alpha=0.3)
    ax.set_title(f"North to south profile along {PROFILE_LON:.0f}°E", fontsize=22, fontweight="bold", pad=10)
    # geographic notes along the profile
    notes = [(12.9, "Sokoto\nBasin"), (9.1, "Bida\nBasin"), (5.6, "Niger\nDelta")]
    ymin, ymax = ax.get_ylim()
    for la, txt in notes:
        ax.text(la, ymax - 0.03 * (ymax - ymin), txt, ha="center", va="top", fontsize=14,
                bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.8))
    ax.set_ylim(ymin, ymax + 0.12 * (ymax - ymin))
    ax2 = axs[1]
    ax2.fill_between(P["lat"], 0, P["elevation_m"], color="#bdb76b", alpha=0.8)
    ax2.set_ylabel("Elevation (m)", fontsize=16)
    ax2.set_xlabel("Latitude (°N), north on the left", fontsize=17)
    ax2.grid(alpha=0.3)
    ax2.set_xlim(P["lat"].max(), P["lat"].min())
    fig.text(0.5, 0.005, "Place names mark approximate positions along the line, not basin boundaries.\nData: WGM2012, BGI.",
             ha="center", fontsize=12, color="#333333")
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(os.path.join(FIG, "fig03_profile.png"), dpi=130)
    plt.close(fig)


if __name__ == "__main__":
    main()
