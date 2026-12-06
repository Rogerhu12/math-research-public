# Directed initial focal tests on the remaining 638,607 physical cells

Run 47638043944 (job 146045697582) reused the five genuine native stationary-support enclosures at 4,096 angles each. It considered only the residual of the preceding initial-surface calculation. Its initial normalized parameter area was exactly

```
4845961495553969283797427857522900689 / 43556142965880123323311949751266331066368
```

At each radial row the code compared two new directional bisections on five representative angular cells. It then processed **every** child in the selected direction. The trial scores only decide which way to split. Removal always requires a positive directed lower bound for the final focal determinant of the true initial shape at radius 0.356055. The candidate selector, the already saved native support intervals, and the additional restricted Bernstein bounds are recorded in source `1b487631cc5971b8c3b836a0b8c7ccdaba7f7244`.

| Stage | Normalized fraction of this incoming domain already certified | Remaining mixed-resolution cells |
|---|---:|---:|
| 0 | 0.876798407934 | 161,265 |
| 2 | 0.984531215283 | 79,728 |
| 4 | 0.995515247336 | 91,262 |
| 6 | 0.998968811208 | 82,189 |
| 8 | 0.999709617123 | 80,757 |
| 9 | 0.999742345741 | 143,310 |
| 10 (partial) | 0.999750109888 | 155,933 |

The ten complete levels and the partial eleventh examined 2,971,904 children. They certified 1,968,626 positive children and used 3,041,374 directed evaluations including the two-way selection trials. The final 155,933 mixed-resolution cells have the following exact normalized parameter area.

```
34417492481419715025 / 1237940039285380274899124224
```

This certifies **99.97501098878021% of the incoming residual area**. The remainder contains cells carried intact from the previous level and newly subdivided cells. Child counts therefore cannot serve as an area fraction. No tested cell had a negative upper determinant at either the construction radius or the smaller comparison radius. The most recent partial level had a worst lower determinant of −0.000307606347. The sign on the outstanding cells, the rest of the global tube obligations, and the positive-time shapes retain their separate scopes.

The final subdivision checkpoint was recorded after 8,512.242363101 seconds of directed calculation. The whole science entry, including construction of the static enclosure tables and import, took 8,685.249695894 seconds. Artifact 15987524233 is 53,071 bytes with SHA-256 `aa1e1544043bf9316f5ce3b1a0a292427b65608e3bf082d3caddb136ca69045c`. Its member `remaining-initial-spindle-after-adaptive-directional-sectors.json` retains every outstanding height interval and angular sector. The preceding work remains valid on the already certified parts of this same initial geometry.

[Registered configuration](../computations/registered-directional-remainder-of-the-initial-spindle-with-genuine-native-station-controls-and-restricted-polar-bernstein-coordinates-20261206.json) · [Directed subdivision and restricted Bernstein controls](../scripts/r940_certify_only_new_children_of_the_remaining_initial_spindle_cells_with_saved_native_stations_and_restricted_bernstein_blossoms.py)
