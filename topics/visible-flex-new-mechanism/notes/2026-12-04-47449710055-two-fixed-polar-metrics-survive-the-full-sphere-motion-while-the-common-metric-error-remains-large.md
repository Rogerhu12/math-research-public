# Two fixed polar metrics survive the full sphere motion while the common metric error remains large

Official Actions run **47449710055**, job **145448072290**, attempt 1, succeeded on trigger `0edf3cbda656b42b7ac9ae857cfab948030f9d4a`. The three-dimensional sphere, its first frame and every later frame, and the common reference are recoverable from the [source](../scripts/r938_deform_bent_spheres_with_a_fixed_polar_metric_area_and_distance_and_a_balanced_positive_gauss_measure.py), [registration](../computations/registered-bent-bisphere-two-fixed-pole-caps-and-total-positive-curvature-20261204.json) and returned controls. Source blob `f027adbe0a1fb08a15b9af85d680a46c7f79e009`, configuration SHA-256 `dea67dd3df87e06b00762021083eb4cd0aa9f058626ed330833cac79fbbc9ea3`. The recorded scientific wall time including imports was 14.400 seconds.

## Actual inputs

The physical center turns by $1+3.4t$, $0\leq t\leq1$. Both terminal axisymmetric caps contain open unit-sphere patches. A straight-axis corridor next to each cap makes eight complete signed meridian-angle swings throughout this family, including the last frame. The exact area equation chooses the varying central cross-section radius. The cap-to-cap meridian gives the same minimizing distance between the material poles. The positive Gauss mass consists of $4\pi$ on the caps, twice the center turning on the bent middle, and the positive variation of the sine of the meridian angle on the corrugated corridors. The last quantity compensates the center turning.

On the nine sampled frames, the input radius went from $1.00000004167$ to $.73383054238$. The pole distance was $7.14259265359$, the normalized area was $7.00005525009$ and the positive Gauss mass was $21.56637061436$. The physical chords joining these *same two* poles were $6.39831433769$ initially and $2.00936637984$ finally, giving a floating two-mark displacement lower bound $2.1944739789$ after all Euclidean registrations. The pole patches stay fixed up to rigid motions under all the reported correction fields.

## Joint changes to the world coordinates and one reference

The 99 actual position controls use three time weights, eleven angular/meridian functions and three Cartesian directions. Another 21 controls change one reference shared across all time. It starts with the pointwise average of the first and last metrics under the same registration. The working maximum relative metric error was $.69546646$. Three genuinely different directions were computed. Each was tested at amplitudes $1,.62,.36,.18,.08,.03$. The first two accepted $.08$ and the third rejected all six. The last accepted working error was $.69526619$. The original physical configurations and the trial amplitudes are distinct.

| Independent layout | Times | Worst relative Gram error | Smallest relative eigenvalue | Largest absolute principal curvature | Largest sampled signed ball penetration at $.69$ |
|---|---:|---:|---:|---:|---:|
| $103\times29$ and protected layers | 9 | .6959087720 | .3041009219 | 1.406203616 | $-4.20\,10^{-12}$ |
| $157\times41$ and protected layers | 9 | .6963077062 | .3037337435 | 1.406154343 | $-5.27\,10^{-11}$ |

The metric misses the required tolerance on both independent evaluations. The new reference and position coefficients represent one candidate. The original area's and positive-curvature-mass identities apply to its uncorrected analytic parent. The pole-pair and exact hard patch survive the corrections because their position increments vanish in open pole neighborhoods. Instance-wide one-part-per-million accuracy, all-time continuous normal injectivity for the corrected family and refinement on a fixed reference remain open.

The 6,098-byte archive has artifact ID **15900443760**, SHA-256 `e98682fbb6ba6791a372ba2bde8f151b94ed5e41304b03f7200aadc28bbcd700`. Its 17,662-byte summary has SHA-256 `a262e5feac49155eb5efa90004e3125ee563585629bb7d621d1e8521342e4dd2`. It also contains the complete selected basis, coefficients, common initial metric prescription and two material pole records.
