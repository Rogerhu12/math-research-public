# Two physical steps reduce the fixed-metric error on all five layouts and raise the two held bending peaks

[Run 47540045443, job 145736037971](https://github.com/Rogerhu12/math-research-public/actions/runs/47540045443/job/145736037971) started from the [circulation-adjusted physical sphere](2026-12-05-47539107317-changing-the-whole-spindle-rotation-by-its-binding-circulations-halves-the-position-obstruction-on-the-working-graphs.md) and its frozen induced initial metric. It optimized the actual position directly. At a trial derivative $P$ with physical baseline $C$, an upper Gram cut uses the true largest eigenvalue of $P^\top P$, and the lower cut uses $C^\top P+P^\top C-C^\top C\preceq P^\top P$. The bend constraints compare the norm of the new material acceleration, after subtracting the baseline tangential connection, to the same affine lower Gram in each tested direction. The three working layouts contributed new extreme rows after each solve. All candidate amplitudes were tested on the true evolving physical jets.

Three rounds of four finite models completed. Rounds one and two each admitted a 1/64 physical step. None of the four last model proposals passed the full spatial acceptance checks at a tested amplitude. The three-layout worst actual Gram error moved from .1847780453 through .1842253370 to .1834995532.

| Layout | Previous fixed-metric error | New fixed-metric error | New maximum absolute principal curvature | New maximum opposed-ball excess |
|---|---:|---:|---:|---:|
| 0 | .184778 | .182910 | 1.514472 | .006486 |
| 1 | .184329 | .182811 | 1.517549 | .006466 |
| 2 | .184625 | .183500 | 1.511932 | .006226 |
| 3, held | .185273 | .184174 | 1.570854 | .006629 |
| 4, held | .184461 | .183790 | 1.539677 | .007256 |

Both held curvature maxima and ball excesses increased. The candidate remains outside the target geometry and common-metric tolerance. A separate spatial tree considered pairs within $2r+.08$ on each of fifteen working slices and required their initial reference chord to be at least $\pi r/\sqrt{1-10^{-6}}$, with $r=.716$. None passed this sufficient lower-distance screen. The computation therefore added zero far-chord rows. Other intrinsically distant pairs can have shorter initial Euclidean chords, and the finite tree does not certify the global tube.

The twelve finite matrices and solutions, two physical coefficient increments and five complete final films are in the [157,473,176-byte artifact 15941850431](https://github.com/Rogerhu12/math-research-public/actions/runs/47540045443/artifacts/15941850431), SHA-256 `78511cfb7b538adde992830e741c163ac863bd32a2c36ed85f8692e66b202b46`. The 93,005-byte summary has SHA-256 `e299548fca0fd50aafc2bad8a89601489ab70495068d2356c94ea8f53aefee2c`. The [source](../scripts/r939_exchange_the_finite_metric_bending_and_separated_chord_constraints_on_the_actual_pole_separated_spindle.py) has blob `d4253a350281898d5f1bc535c4e6b3b431031aad`, with its [parameters](../computations/actual-fixed-spindle-full-metric-bending-and-separated-chord-bands-20261205.json) at `b24ad26d271f5258a5c9ca3d68bde14d68c15442`.
