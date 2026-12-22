# ECO346-LAB-FA24-BED-014
# Name: Areeba Tahir

ECO346 Quiz 4 and Lab Exam, Section B. Registration number 014. Language: Python.
World change **W2**, district change **D2**.

Run: `python code/w2_robinson.py` and `python code/d2_seven_classes.py`
(needs pandas, geopandas, pyogrio, mapclassify, matplotlib). Figures are written to `figures/`.

## W2: Robinson projection
![W2](figures/w2_robinson_vs_equal_earth.svg)

- Africa's share of area in Robinson: **19.2%** (Equal Earth 22.2%)
- Europe's share of area in Robinson: **20.7%** (Equal Earth 17.1%)
- Burundi area ratio, Robinson / Equal Earth: **0.82**

**Against my prediction:** I predicted Burundi smaller and Africa's share falling, and both happened: the ratio is 0.82 and Africa fell from 22.2% to 19.2%, while Europe rose from 17.1% to 20.7%. Robinson is a compromise projection, not equal-area. It inflates high latitudes relative to the tropics, though less than Mercator (Africa 10.2%). Area distortion therefore changes the visual weight of a choropleth without changing any data, so an equal-area projection is the better choice here.

## D2: seven Fisher-Jenks classes
![D2](figures/d2_jenks_5_vs_7.svg)

- Seven-class breaks (%): 0, 1.46, 4.16, 9.57, 15.84, 23.79, 30.02, 37.68
- Districts per class: 60, 21, 20, 14, 5, 4, 2
- Kohistan (3.05%): class **2 of 7** (1.46-4.16%)

**Against my prediction:** I predicted class 2, and Kohistan is in class 2 (1.46-4.16%). The crowded bottom class split as expected: it fell from 71 districts to 60, but still mixes 43 exact zeros with 17 positive districts. More classes show more detail, yet Fisher-Jenks only minimises variation within classes; it does not treat zero as special. The breaks also moved, so class numbers cannot be compared across the two maps, and seven shades are harder to tell apart.
