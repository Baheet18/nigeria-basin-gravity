# Methods

## Data

* **WGM2012** (BGI) grids at 2 arc-minute spacing (about 3.7 km): complete spherical Bouguer anomaly, isostatic anomaly (Airy-Heiskanen, 30 km crust), surface free-air anomaly, and ETOPO1 topography. The anomalies are derived from EGM2008 and DTU10, with terrain corrections at 1 arc-minute from ETOPO1. The reference density for the Bouguer and isostatic grids is 2670 kg/m3.
* The 2 arc-minute spacing is finer than the real resolving power of the underlying model. EGM2008 resolves features down to roughly 9 to 10 km half-wavelength, so this project only interprets features tens of kilometres across.
* Grid subset used: longitude 2.5°E to 15°E, latitude 4°N to 14°N, downloaded from the BGI extraction tool on 27 Dec 2026.
* Absolute Bouguer values over Nigeria in this grid are positive (median inside Nigeria 86.5 mGal). The same export gives about -440 mGal over Tibet, so the sign is a property of the product and the region. All comparisons here are relative to the Nigeria median.

## Clipping to Nigeria

The Nigeria outline is the Natural Earth 1:10m Admin 0 boundary. Grid cell centres inside the polygon are kept. This gives 67,316 cells, of which 67,276 are above sea level in the ETOPO1 grid.

## Quality check

The Bouguer and isostatic grids contain isolated spikes, mostly in rugged terrain in the south-east toward Cameroon. About 3.8% of cells inside Nigeria change by more than 5 mGal after a 3x3 median filter. The maps in fig01 use the filtered grids for display only. All statistics, the sampled area medians and the profile use the original grids. The sampled squares are not in the spiky south-east.

## Sampled areas

Reliable open basin boundary polygons were not available for this project, so no basin boundaries are drawn. Instead, each area is a 0.5° x 0.5° square centred on a named location. The squares are samples, not outlines, and a square may include basin margin or nearby basement.

| Key | Centre | Why this location |
|---|---|---|
| sokoto | 5.2°E, 12.9°N | Sokoto area, north-west Nigeria, inside the Sokoto Basin |
| chad | 13.0°E, 12.5°N | Northern part of the Nigerian side of the Chad Basin, toward Lake Chad |
| bida | 6.0°E, 9.1°N | Bida area, Bida Basin |
| upper_benue | 11.0°E, 10.0°N | Upper Benue Trough |
| middle_benue | 8.6°E, 7.75°N | Makurdi area, Middle Benue Trough |
| anambra | 7.0°E, 6.3°N | Anambra Basin |
| niger_delta | 6.0°E, 5.6°N | Central Niger Delta |
| sw_basement | 3.9°E, 7.6°N | Basement in south-west Nigeria, Ibadan area |
| n_central_basement | 7.6°E, 10.6°N | Basement in north-central Nigeria |
| jos | 8.9°E, 9.8°N | Jos Plateau, high basement terrain |

For each square, the median Bouguer and isostatic values are computed and compared with the median of all cells inside Nigeria. A sensitivity run with 0.8° x 0.8° squares gives the same pattern: Sokoto, Chad and Upper Benue low on both grids; Middle Benue and Anambra high on Bouguer; Niger Delta near the median on Bouguer and strongly low on isostatic.

Note on the Chad Basin: a square near Maiduguri (13.15°E, 11.85°N) is close to the Nigeria median on both grids (Bouguer +0.5 mGal, isostatic +4.4 mGal relative). The modest low reported for the Chad Basin applies to the northern sampled square, not to the whole basin.

## Profile

A north to south profile along 6.0°E, using the grid column nearest 6°E and only cells inside Nigeria. In fig03 each curve is shown minus its own median along the profile, because the Bouguer and isostatic grids have different absolute levels. The profile passes near the Sokoto Basin, the Bida Basin and the Niger Delta. It also crosses a strong, compact gravity high near 9.6°N, which is not interpreted here.

## Assumptions

* The WGM2012 grids are treated as a consistent regional picture of the gravity field, suitable for comparing large areas.
* The isostatic anomaly removes a modelled effect of crustal roots, so differences between the Bouguer and isostatic grids are read as a sign that crustal thickness contributes to the Bouguer pattern.
* Sampled squares are assumed to fall within the named basin or basement area, based on their location. They are not checked against a mapped boundary.

## Limitations

* Global model grids, not new ground measurements. They cannot resolve local structures.
* Sampled squares are not basin boundaries, and results depend on where the square is placed, as the Chad Basin example shows.
* A gravity low is not unique to sedimentary basins. Basement and plateau areas can also be low on the Bouguer grid.
* No modelling, depth estimation or sediment thickness estimate is made.
* The literature comparison uses the abstract of Adighije (1981). Other published Nigeria gravity maps were not available in full text for this check.

## Literature check

Adighije (1981) describes a broad positive regional anomaly over the Benue Trough attributed to Moho uplift, and an axial negative anomaly in the Upper Benue attributed to sedimentary fill up to about 6000 m thick. In this project the Middle Benue sample is a Bouguer high (+22 mGal relative) and the Upper Benue sample is a Bouguer low (-16 mGal relative). This is consistent with that published description, at the level of a qualitative comparison.
