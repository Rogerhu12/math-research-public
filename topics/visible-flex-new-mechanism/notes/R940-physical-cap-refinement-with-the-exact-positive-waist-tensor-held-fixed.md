# Physical cap refinement with the exact positive waist tensor held fixed

## First fit excluding all waist first derivatives

Use the [actual positive waist and common transverse speed](../results/R940-a-common-positive-turn-and-the-actual-transverse-speed-in-the-eleven-change-position-fields.md) at $d=.14$ for the full input at every clock, with comparison given by the actual position at 71 after this change. On each grid recalculate this same geometric reference by the same quadrature and differentiation formulas. The angle input, comparison prescription, locations of the marked labels and waist coordinates do not change between grids.

[Source](https://github.com/Rogerhu12/math-research-public/blob/f0d2111bba15ac33d3d2795126117d598a70b09e/topics/visible-flex-new-mechanism/scripts/r940_a_static_solve_on_the_complete_caps_preserving_the_positive_arc_and_its_true_transverse_derivative.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/f0d2111bba15ac33d3d2795126117d598a70b09e/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49397574649](https://github.com/Rogerhu12/math-research-public/actions/runs/49397574649), job 152038270702. Archive 16811476890 SHA-256 e99e3ec462e678bf2e62db4fbd88469de53fea98e7073b8cd27b137eab669b0b. The waist-fixed-cap-updates.npz SHA-256 is 291a360c316e00d8e72038b1911d2f70f557cd7133a1ad484f81501e7f87db74, control digest 873025d03fd6bc157fa13cc218df80c209ca6f4ae9344aa0d7f6ffb7016b3021.

The additive position field consists of the earlier tensor-product Cartesian cubic space with all 102 original radial spans, 120 angular spans and the polar coefficients. Of 36343 columns, freeze 601 which contribute to the value or either first derivative on the waist. All others vanish there through first order. For these spline traces this follows already by evaluation at the 480 angular intervals, since every cubic has at least four distinct evaluation sites per span. For every measured pose the actual maximum change in the three jets at the waist on the finer independent grid was numerically zero. The joint tensor relative discrepancy there remained below $8\cdot10^{-10}$ ppm.

Keep the affine lower and quadratic upper metric tests, and apply the [whole-direction covariant curvature separation](../results/R940-frozen-tangent-projections-of-all-chords-and-independent-static-solves-for-the-whole-induced-metric-motion.md) from the pre-step surface. At each of six selected clocks fit a separate physical increment for 16 iterations with a target of 80 ppm. The reported errors measure the actual nonlinear Gram tensor after the increment. The focal ratio in the last column uses the original position reader, which is separate from the covariant constraint.

| time | before, 1200 by 8 | fit, 960 by 6 | fit, 1200 by 8 | focal ratio on finer grid |
|---:|---:|---:|---:|---:|
| 0 | 210.48240 | 111.56146 | 111.85318 | 0.9991331 |
| 29 | 269.70080 | 118.34633 | 118.32154 | 0.9967960 |
| 35 | 293.52953 | 120.82268 | 120.85629 | 0.9970550 |
| 39 | 279.65606 | 122.17502 | 122.03279 | 0.9978089 |
| 55 | 241.75338 | 80.00946 | 82.23055 | 0.9971668 |
| 57 | 110.65968 | 80.00041 | 80.18315 | 0.9893862 |

All errors are in ppm. The first sampled radius on the finer grid was 1.49321993 and the marked gain .89645533611. The maximum estimated position deviation from the earlier tube guide over the tested six clocks was below .00013101. These six fits alone have no continuous-time assertion. All peak values are mesh diagnostics. The whole-sphere one ppm target remains open.
