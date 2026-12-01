# Fifth whole-surface decrease, a curvature obstruction, and a repair at spline knots

With the original R395 metric and the common canonical D2 material chart, the whole-surface error of the eight-step corrected field is at most **0.08551746894591929**, strictly below the direct predecessor's certified point lower bound **0.0855720236504585**. The new field also has a pointwise curvature and chord obstruction to the required reach ratio. A subsequent six-step replacement includes the physical curvature knots in the optimization and recovers a numerical curvature margin.

## Same material and two successive fifth groups

The retained band starts with SHA-256 `9ac32734`, the native complement with `d15d7827` and the fixed material map with `f0006a78`. Add the four Cartesian displacement groups `6de70ee5`, `ee6ddef0`, `5bef209f` and `6ad9a830` once each. Complete SHA values and the free-equator parity convention appear in [the preceding certificate](2026-12-01-3f95-open-inner-equator-strict-gram-and-actual-curvature.md).

| Fifth group, 945 controls | SHA-256 |
|---|---|
| Direct predecessor | `b9216abc1d486fa4df374bc07c81ea427e26632a3c9ae5ab7373949bea47ba3e` |
| Eight-step curvature correction, replacing the predecessor | `06cfaff2b4b9ab92cc126ab493b2e04b14272cc6d4162ac81976be8a8b243e78` |
| Six further accepted steps, replacing the eight-step correction | `e7c42f27594cbe0fc8d1beafb577294f9b66c03ff2e12ae2d9c9ad9a4ff97ce7` |

For the comparison between the first two rows, the predecessor's complete Cartesian position was evaluated on chart 5 at phase zero, radius 0.5169966254218223, angle 12416 times 2π/16384 and material tangent (1,−0.044921875). The translated target material arclength lies in [2.2298761439747596, 2.2298825190365656], clear of the marks. On the successor, four-node angular norming uses 1,536 nodes, 2,048 directed panels per meridian reference regime, both signed Rayleigh inequalities and the stationary-mark allowance. From a bare gate of 0.08516 this gives the upper bound in the opening paragraph. The retained band contributes below 0.000000598751.

| Level | Tested | Paid | Still open after testing |
|---:|---:|---:|---:|
| 0 | 176 | 16 | 160 |
| 1 | 320 | 122 | 198 |
| 2 | 396 | 52 | 344 |
| 3 | 688 | 226 | 462 |
| 4 | 924 | 784 | 140 |
| 5 | 280 | 69 | 211 |
| 6 | 422 | 404 | 18 |
| 7 | 36 | 36 | 0 |

The 1,709 terminal intervals total exactly 13273736040497248972947137341947904/2^112 across the three complement charts. The material reflection, phase action and stationary-mark enclosure apply over the other three charts and every phase. From the canonical field directory, the separate commands are

```sh
node scripts/3f95_short_waist_d2_inner_equator_continuation.cjs repair INPUT INPUT/native-knots-rim.json
node scripts/3f95_short_waist_d2_inner_equator_continuation.cjs repaired-gram INPUT repaired-gram.json
```

The second command checks the predecessor and replacement separately, then uses the predecessor's true fifth group for the point evaluation.

## True curvature obstruction on the eight-step correction

At phase zero on chart 5, radius 0.3783278209657105, angle π/2, the true normal curvature in direction (1,0) has magnitude at least 2.6135899064291723. At radius 0.439966777408638 and angle 3π/2 the true opposite chord on the initial surface is at least 3.8287216299626716. The directed product exceeds **10.00670820659748**. A reach of at least one tenth the initial diameter would require this product to be at most ten. Both lower bounds evaluate the actual Cartesian two-jet, true first form and normal, with 4,096 reference panels. The unrelated upper diameter bound 3.831209251939034 plays no role in this exclusion.

The checker is `3f95_short_waist_d2_physical_curvature_point.cjs INPUT native-knots-rim.json SHA t k`. Use the full eight-step SHA above and the two (t,k) pairs (0.3783278209657105,4096) and (0.439966777408638,12288).

## Repricing at the actual physical knots

Inverse arclength locates the original native positions of the interior knots for each of the four distinct radial spline counts 24, 28, 30 and 36. Bisection uses the midpoint of a directed arclength enclosure. These are numerical optimization sites. The earlier witnesses and the new independent observations also include the narrow chart 5 interval near 0.378. The knot generator reproduced all 65, 7 and 32 extra radial sites in the three charts, bit for bit.

```sh
node scripts/3f95_short_waist_d2_curvature_knot_price.cjs INPUT INPUT/cubic-knots-rim.json
```

| Independent meridian and angular grid | Additional physical knots | Gram peak | Largest absolute principal curvature |
|---|---|---:|---:|
| 83 × 131 | — | 0.0840752824101 | 2.595915258 |
| 113 × 173 | — | 0.0841238468094 | 2.596641400 |
| 177 × 213 | — | 0.0841351584180 | 2.596706937 |
| 111 × 192 | All measured knots | 0.0839867766561 | 2.596691988 |
| 131 × 217 | All measured knots | 0.0841748094775 | 2.596747979 |

These five measurements are finite-grid observations on the six-step field. Its whole Gram and normal tube require independent coverage of its own coefficients.
