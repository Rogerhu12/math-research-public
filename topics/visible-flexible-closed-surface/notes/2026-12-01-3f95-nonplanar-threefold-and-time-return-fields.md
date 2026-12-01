# Closed continuations of the two moving space equators

The fixed metric is b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db. Each entry refers to a position defined at every phase of the closed-surface motion. The measured maxima below concern finite grids.

## First equator, nine incoming phases

Start with the 36dfd3406d6301080ed83d44da6d42a51278bec764aafdc4873054bb0c6ef05b registered Cauchy family. Its incoming physical front uses 96 angular modes. The Cartesian quintic controls affect only native latitudes $.902<v<.973$ of charts 0 and 5. The first three and last three radial coefficients vanish, giving the original two-jet at both ends. Cubic time interpolation in rotating coordinates defines positions between the nine phases. Two grids directly tested nonlinear metric and curvature after each proposed correction. The 18 chart/phase solves accepted 62 steps in total. Archive 66ba2b3906b0e1cedd869dca1cd42369b5638886c4b1335ef2178276af2661e1 defines physical field bc4ec776f926f2fd063594f43b1aac5a8cd578d82094be3da5ece7d2705f5ba5.

The independent observer evaluated 19 phases of both parents on the same material sites. It reevaluated charts 0 and 5, including the spline breaks and half-intervals. On charts 1 through 4 it bound the unchanged position and the 89-radial/153-angular observations to the 17ff3fa3 ancestor with a source hash and one hash for each chart/phase record. The 114 records cover 2,263,280 points per position. The largest absolute normalized Gram eigenvalue fell from .015017529728098588 to .008992815573971136. The child peak is on chart 5 at $x=.12473684210526316$, $u=2.0824513897822503$, $h=\pi/3$. The maximum absolute principal curvature in both fields is 2.801085517246227 on chart 1. On the sampled $K_g>10^{-10}$ sites the minimum principal curvature signed using the initial branch is $-.034398629525442016$, and the maximum positive-part deficit relative to $K_g/2.7$ is .06767045468280761. Both extrema are outside the open support of this correction. Continuous control of the metric and a normal tube for this new child remain open.

## Explicit height wave of amplitude .02

Use the other R459 equator, with initial planar curve and final height $.02\cos(3\theta)$. The unmodified patch outside $v>.22$ retains the original registered field. The signed-meridian-length Hermite return begins at $.65$. The spatial correction has 15 cubic cardinal spline intervals with coefficients for positions in the rotating polar frame. On each radial basis row the radial and vertical components use $\cos(3k(u-h))$ through $k=5$ and the tangential component uses $\sin(3k(u-h))$ through $k=5$. This gives 204 scalar position coefficients per side and time. They vanish through two derivatives at both ends of the support. The time spline operates on the polar coefficients and is natural cubic. Both world first derivatives and all three second derivatives are obtained from that position. The native meridian is evaluated with 2048 ODE intervals and numerical arclength quadrature. No enclosure for these numerical evaluations is used here.

Five equally spaced phases on each side accepted a total of 93 corrections. The little-endian float64 coefficient hash is 7a325ebb156e5b2dbdf93352a63623cd40d05dcff8d75fae40fe9f59f6103d22. The separate 19-phase outer-wall survey found a Gram peak of .03768707803 and an absolute curvature peak of 4.079441478. The latter was missed by the fitting meshes. The next stage used nine actual phases per side, including the original five, both signed principal-curvature gradients, spline-break neighbors, and angular symmetry faces. Its 104 accepted corrections yield coefficient hash 6ac3c0d5243a8cfe6e45f1edff187a4fc8928ce5418095cbef622371c9928f99.

The separate 23-phase, 117-radial, 49-angular outer-wall survey, augmented with true break neighbors, gave a Gram peak of .03790388680342508 and a curvature peak of 2.7342737799170154. The most negative signed curvature is $-.0669257866944275$. The largest curvature-budget deficit is .1312721266849839. This correction addresses the large missed curvature peak. The observed Gram peak increased, and the sampled curvature and branch conditions still have deficits.

Reproduction uses the registered R459 return sources. The two JavaScript commands regenerate both true control tensors from the meridian/curve formulas and write only into the chosen local output directory.

```sh
node scripts/3f95_strong_waist_space_return_threefold.cjs coarse RETURN_DIRECTORY
node scripts/3f95_strong_waist_space_return_threefold.cjs knots RETURN_DIRECTORY
python scripts/3f95_strong_waist_cauchy_return_paired_observer.py FIELD ORIGINAL_CHART_RECORDS OUTPUT F105 EXTERIOR TENSOR REFINED FRONT --grid 20 37
```
