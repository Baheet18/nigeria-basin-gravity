# Nigeria basin gravity: Bouguer and isostatic anomalies from WGM2012

Do Nigeria's sedimentary basins show up as gravity lows in open global gravity grids, and does the answer change between the complete Bouguer anomaly and the isostatic anomaly? This small project looks at that question with the WGM2012 grids from the Bureau Gravimétrique International (BGI), using open Python.

The short answer from this dataset: some basins are lows, and some are not. The Sokoto Basin, the Nigerian side of the Chad Basin and the Upper Benue Trough are below the Nigeria median on both grids. The Middle Benue Trough and the Anambra Basin are above the median on the Bouguer grid. The Niger Delta is close to the median on the Bouguer grid but is the strongest low on the isostatic grid. These patterns agree with published gravity work, which describes a broad regional high over the Benue Trough linked to uplift of the Moho. Nothing here is a new discovery, and nothing here is a basin boundary or a prospectivity map.

![Complete Bouguer and isostatic anomalies over Nigeria, with sampled areas marked](figures/fig01_maps.png)

*Fig. 1. WGM2012 complete Bouguer anomaly (top) and isostatic anomaly (bottom) over Nigeria, shown relative to the median value inside Nigeria (86 mGal for Bouguer, 5 mGal for isostatic). Blue is below the median, red is above. Squares are 0.5° x 0.5° sampled areas, not basin boundaries. Maps are shown after a 3x3 median filter that removes isolated spikes (see METHODS.md).*

![Median Bouguer and isostatic anomalies in sampled areas](figures/fig02_sample_areas.png)

*Fig. 2. Median anomaly in each sampled area, minus the Nigeria median. Seven areas are in sedimentary basins and three are on basement or plateau for comparison.*

![North to south profile along 6 degrees east](figures/fig03_profile.png)

*Fig. 3. North to south profile along 6°E. Each curve is shown minus its own median along the profile, so the two curves can be compared by shape. Elevation from the WGM2012 ETOPO1 grid is shown below.*

## Results in brief

Values are medians inside 0.5° x 0.5° squares, relative to the median of all grid cells inside Nigeria (Bouguer 86.5 mGal, isostatic 5.3 mGal). Full numbers are in [`results/sample_areas.csv`](results/sample_areas.csv).

| Sampled area | Centre (lon, lat) | Bouguer, relative (mGal) | Isostatic, relative (mGal) |
|---|---|---|---|
| Sokoto Basin (Sokoto area) | 5.2°E, 12.9°N | -18 | -27 |
| Chad Basin (Nigerian side) | 13.0°E, 12.5°N | -14 | -13 |
| Bida Basin (Bida area) | 6.0°E, 9.1°N | +8 | -18 |
| Upper Benue Trough | 11.0°E, 10.0°N | -16 | -10 |
| Middle Benue Trough (Makurdi) | 8.6°E, 7.75°N | +22 | -2 |
| Anambra Basin | 7.0°E, 6.3°N | +44 | +6 |
| Niger Delta | 6.0°E, 5.6°N | +3 | -49 |
| SW basement (Ibadan area) | 3.9°E, 7.6°N | +56 | +25 |
| N-central basement | 7.6°E, 10.6°N | -17 | +6 |
| Jos Plateau | 8.9°E, 9.8°N | -35 | +12 |

What stands out:

* The sampled basin areas do not share one gravity signature. Sokoto, Chad and the Upper Benue are lows on both grids. The Middle Benue and Anambra are Bouguer highs.
* The Niger Delta sample is close to the Nigeria median on the Bouguer grid, but it is the strongest isostatic low of all the sampled areas. Along the 6°E profile, the Bouguer anomaly rises toward the coast while the isostatic anomaly falls.
* Low Bouguer values are not unique to basins. The Jos Plateau (-35) and the north-central basement sample (-17) are also Bouguer lows.
* Repeating the sampling with larger 0.8° x 0.8° squares gives the same pattern ([`results/sample_areas_sensitivity_0p8deg.csv`](results/sample_areas_sensitivity_0p8deg.csv)).

## Published work used for comparison

* Adighije, C.I. (1981). A gravity interpretation of the Benue trough, Nigeria. *Tectonophysics* 79, 109-128. Reports a broad positive regional anomaly over the whole trough, attributed to Moho uplift, with an axial negative anomaly in the Upper Benue attributed to thick sedimentary fill.
* Bonvalot, S. et al. (2012). World Gravity Map WGM2012. BGI. https://doi.org/10.18168/bgi.23

The Middle Benue Bouguer high and the Upper Benue Bouguer low found here are consistent with Adighije's description. The comparison is qualitative: this project uses small sampled squares on a global model, not the ground survey profiles in that paper.

## Data credit and licence

* Gravity grids: World Gravity Map WGM2012, Bureau Gravimétrique International (BGI). Bonvalot, S., Briais, A., Kuhn, M., Peyrefitte, A., Vales, N., Biancale, R., Gabalda, G., Moreaux, G., Reinquin, F. & Sarrailh, M. (2012). Global grids: World Gravity Map (WGM2012). https://doi.org/10.18168/bgi.23
* BGI states that its global grids are distributed free of charge and asks users to credit BGI. The raw grids are **not included** in this repository. Download them yourself as described below.
* Country boundary: Natural Earth, 1:10m Admin 0 countries (public domain). Cartopy downloads it on first run.
* Code: MIT, see [`LICENSE`](LICENSE). This applies to the code only, not to the WGM2012 grids.

## How to get the data

1. Open the BGI extraction tool: https://bgi.obs-mip.fr/data-products/outils/wgm2012-visualizationextraction/
2. Choose the WGM2012 model and the area longitude 2.5°E to 15°E, latitude 4°N to 14°N.
3. Select the Bouguer, isostatic, free-air and topography grids and download. You should get a zip with files named like `grid_bouguer_2.5_15_4_14.txt`.
4. Unzip them into a folder called `data/` in this repository (this folder is gitignored).

Each file is a text table with comment lines starting with `#`, then columns longitude, latitude and value, on a 2 arc-minute grid.

## How to run

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python nigeria_basin_gravity.py
```

Set `DATA_DIR` if the grids are not in `./data`. The script writes the three figures to `figures/` and the tables to `results/`.

## Files

| Path | Content |
|---|---|
| `nigeria_basin_gravity.py` | Loads the grids, clips to Nigeria, samples the areas, extracts the profile, writes figures and tables |
| `METHODS.md` | Data details, sampled area choices, processing, assumptions, limitations, literature check |
| `figures/` | fig01 maps, fig02 sampled areas, fig03 profile |
| `results/` | sample_areas.csv, sensitivity table, Nigeria summary, profile values |
