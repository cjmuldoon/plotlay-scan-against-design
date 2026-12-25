# A laser scan of a classroom checked against its building model

A laser scanner measured 42.5 million points on the walls, floor, ceiling and glazing of a real classroom at the University of Texas at Austin (a point cloud). In [Plotlay](https://www.getplotlay.com) those points were lined up with the building model (BIM) the room was designed from, every point was measured to the nearest surface of the model, and every part of the model was banded: within 10 mm, 10 to 25 mm, over 25 mm. **Live version:** [getplotlay.com/showcase/scan-against-design](https://www.getplotlay.com/showcase/scan-against-design/)

![Each element checked, in its band, over the scan](visuals/elements.jpg)

- **17 of 31 parts of the model sit more than 10 mm from the scan** by the median of their points, 1 of them over 25 mm. Most are the curtain wall's mullions and panels.
- **The four room walls and the floor slab sit within 8 mm** (7.3 mm at most).
- **The lineup:** three matched points (34 mm out on average), then a best fit to the walls, floor and columns, 10 mm across 22,071 points.
- **1,850,742 points checked against 171 model elements in 0.8 s** in the browser; 1,003,452 were within the 50 mm search distance.

[![Open in Plotlay](https://img.shields.io/badge/Open_in-Plotlay-1d4f91)](https://app.plotlay.io/?example=scan-against-design)

## The data and its terms

Room L3_C110 of the **LivingBIM Dataset** (Alsuhaibani, A., Rojas, J., Leffel, C., Ma, J. W. and Leite, F., version 5, Zenodo, 2025, [doi:10.5281/zenodo.17934615](https://doi.org/10.5281/zenodo.17934615)), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). LivingBIM pairs the as-designed Revit models of an academic building at the University of Texas at Austin, exported to IFC, with terrestrial laser scans of its rooms as built.

- `model/L3_HW_C110.ifc`: the room's model, unchanged (IFC2X3, in feet): the slab, five walls, two columns, the ceiling, the curtain wall and 135 beams of the floor above.
- The scan, `L3_C110.pts` (42,504,924 points, x y z in metres in the scanner's frame, intensity and colour; 1.55 GB) is not copied here: `python3 data/download.py` fetches the room's zip from Zenodo (1.1 GB) and checks it.

## Method

1. The .pts was read with Plotlay's own point cloud reader (the code the app runs in the browser) and thinned to one point per 5 mm, 2.0 million points, then brought into the app as a LAS file beside the IFC model.
2. **Line it up with the design**: three matched points (a corner on the scan, the same corner on the model, with heights), then **Best fit**: a point-to-plane fit to the walls, floor and columns, turning about the vertical only.
3. **Check against the design**: each point to the nearest model surface within 50 mm; per element its points, mean, median, P95, furthest and the mean shift east, north and up. Elements with fewer than 30 points are not judged (140 of 171, almost all beams outside the scan).
4. Banded by the **median**. In a furnished room, points within 50 mm of a wall include what stands against it, which pushes every element's P95 towards the search distance.

## Results

`results/deviations.csv` has a row per element with its IFC GlobalId; `results/report-sheet.svg` and `.png` are the A3 sheet Plotlay saves; `results/numbers.json` holds the figures quoted here. `python/scan_against_design.ipynb` reads the CSV and checks the headline.

| Element | Kind | Points | Median mm | P95 mm | Band | Which way |
|---|---|---:|---:|---:|---|---|
| Wall 5 | Wall | 29,025 | 29 | 45 | over 25 mm | 22 mm low and 16 mm south |
| Panel 5 | Curtain wall panel | 2,369 | 24 | 47 | 10 to 25 mm | 13 mm north |
| Covering 1 | Ceiling | 4,079 | 23 | 46 | 10 to 25 mm | 17 mm south |
| Panel 2 | Curtain wall panel | 2,677 | 22 | 45 | 10 to 25 mm | 12 mm north |
| Member 3 | Curtain wall mullion | 1,012 | 22 | 47 | 10 to 25 mm | 10 mm high |
| Column 2 | Column | 15,099 | 20 | 47 | 10 to 25 mm | 11 mm south |
| Member 14 | Curtain wall mullion | 1,182 | 20 | 46 | 10 to 25 mm | 6 mm east and 13 mm north |
| Member 1 | Curtain wall mullion | 883 | 18 | 47 | 10 to 25 mm | 6 mm high and 5 mm north |
| Member 7 | Curtain wall mullion | 220 | 16 | 41 | 10 to 25 mm | 9 mm high and 12 mm south |
| Member 9 | Curtain wall mullion | 4,024 | 16 | 44 | 10 to 25 mm | 7 mm west and 15 mm south |
| Member 4 | Curtain wall mullion | 218 | 16 | 40 | 10 to 25 mm | 11 mm high, 5 mm west and 11 mm south |
| Member 11 | Curtain wall mullion | 597 | 16 | 32 | 10 to 25 mm | 14 mm high and 8 mm south |
| Member 12 | Curtain wall mullion | 517 | 16 | 31 | 10 to 25 mm | 14 mm high and 6 mm south |
| Member 13 | Curtain wall mullion | 635 | 15 | 48 | 10 to 25 mm | 5 mm east and 7 mm north |
| Member 2 | Curtain wall mullion | 360 | 13 | 33 | 10 to 25 mm | 8 mm low |
| Member 10 | Curtain wall mullion | 315 | 13 | 32 | 10 to 25 mm | 10 mm low |
| Panel 6 | Curtain wall panel | 2,047 | 11 | 38 | 10 to 25 mm | 14 mm east and 8 mm south |
| Covering 5 | Ceiling | 73,341 | 9 | 35 | within 10 mm | 9 mm low |
| Covering 2 | Ceiling | 232,530 | 8 | 18 | within 10 mm | 7 mm low |
| Wall 1 | Wall | 122,955 | 7 | 21 | within 10 mm | where drawn (no consistent shift) |
| Member 15 | Curtain wall mullion | 850 | 7 | 25 | within 10 mm | 12 mm west |
| Panel 1 | Curtain wall panel | 9,192 | 6 | 44 | within 10 mm | 16 mm west |
| Member 8 | Curtain wall mullion | 271 | 6 | 25 | within 10 mm | 5 mm high and 9 mm west |
| Member 16 | Curtain wall mullion | 520 | 4 | 28 | within 10 mm | 11 mm high and 8 mm west |
| Wall 4 | Wall | 20,131 | 2 | 34 | within 10 mm | where drawn (no consistent shift) |
| Column 1 | Column | 4,661 | 2 | 44 | within 10 mm | 5 mm high and 9 mm south |
| Slab 1 | Floor slab | 313,854 | 2 | 15 | within 10 mm | where drawn (no consistent shift) |
| Wall 2 | Wall | 101,196 | 2 | 17 | within 10 mm | where drawn (no consistent shift) |
| Wall 3 | Wall | 17,256 | 2 | 35 | within 10 mm | where drawn (no consistent shift) |
| Panel 3 | Curtain wall panel | 20,111 | 2 | 25 | within 10 mm | where drawn (no consistent shift) |
| Panel 4 | Curtain wall panel | 21,325 | 2 | 25 | within 10 mm | where drawn (no consistent shift) |

![The report sheet](results/report-sheet.png)

## Read it carefully

- The model is as designed, not as built: a difference here is between the design and the room, plus the scan's own error and the error of lining it up. Nothing here is a finding about the building's construction.
- How close these figures are to the truth depends on the scan (the scanner, its range, how its stations were joined) and on how the cloud is lined up with the design. Where a contract asks for a licensed surveyor's check, their survey and sign-off are what count.
- The one element over 25 mm is a short wall 3.0 to 3.7 m up, above the ceiling line, which the scanner barely sees: its points are mostly the ceiling's edge.
- The room's long north wall is not in this model file (it belongs to the corridor's model), so it is not checked: 83% of the scan on that side, 1.2 to 2.4 m up, is more than half a metre from any surface in the file.
- Glass and shiny metal scan poorly: the curtain wall figures are the least certain.
- The scan was thinned to 5 mm before the check.

## Licence

Code: MIT (`LICENSE`). Results and pictures: CC BY 4.0 (`LICENSE-DATA`), crediting the LivingBIM authors for the data. See `NOTICE`.
