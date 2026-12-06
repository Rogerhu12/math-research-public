# One space–time polynomial on the extended ellipsoidal spindle

The closed reference has aspect (0.72), waist parameter (1.5727236884449778), seam (0.44972636233747915), half-width (0.018), cap bulge (−0.33) and skew (−1). Its previously certified diameter is at most 4.823785856 and its reach is at least .5957977038. The target rolling radius in this experiment is .4824. The common reference tensor is the induced tensor of this same initial body.

The three complete physical spline coefficient arrays define one polynomial in time. For each even angular mode (n), its array at time (s) is the sum of the arrays at (s_i=0.34,0.68,1) with weights ((s/s_i)^d\prod_{j\ne i}(s^2-s_j^2)/(s_i^2-s_j^2)), where (d=1) for odd (n/2) and (d=2) otherwise. The radius factors at both poles give smooth Cartesian harmonics in polar disk coordinates. Reflection reproduces the southern cap, including the sign of the vertical displacement. Three physical predictor roots were .0492526, .0982240 and .143820. This calculation changed the polynomial at all eight fitted times simultaneously. It used the previous four-order field as input and solved no additional variation order.

| Observation | Relative metric error or geometric quantity |
| --- | ---: |
| Initial fit, worst working relative eigenvalue error | 381.454 ppm |
| Last working fit after three accepted steps | 15.713 ppm |
| Independent times 1/16, 2/16, 3/16 | .296215, .583804, .837277 ppm |
| Independent time 1/4 | 1.05915 ppm |
| Independent end time | 17.204221 ppm |
| End-time principal curvature range on the independent grid | [−1.928607, 2.003778] |
| End-time minimum outward radial support on that grid | .91687825 |
| End-time material lower estimate from the eight-point orbit | .14580721 |
| End-time normalized opposing waist-chord contrast | .14500000 |

Re-evaluating the true spatial derivatives on five radial Gauss points per spline interval and 23 azimuths gave the independent rows. The end-time worst metric site had polar coordinates approximately ((.210980,.214199)). A centered difference in the combined space–time coefficients agreed with the full tensor derivative to (5.44\times10^{-11}). Both signed rolling-ball residuals on the sampled pairs were at roundoff at each of the 16 independent times. Those tests permit spatial positions between sample sites to violate a radius condition.

On the independent spatial layout, real-time Bernstein control matrices for the four time quarters gave the following floating lower estimates. The bending column uses the sufficient matrix with a fixed outward reference normal. The last column is the radial support comparison used for the offset surfaces.

| Time interval | Bending matrix | Radial comparison |
| --- | ---: | ---: |
| [0,.25] | .33396156 | .65500979 |
| [.25,.5] | .27149702 | .58223250 |
| [.5,.75] | .18170665 | .50867151 |
| [.75,1] | .06919143 | .43447796 |

The time polynomial is a single spatially (C^2) family. The sampled curvature margins leave room for a spatial interval certificate. The terminal metric error exceeds the requested tolerance. An antipodal pair has numerical half-distance 2.41527212, compared with half the certified initial diameter upper bound 2.411892928. This supplies a candidate unmarked displacement witness for directed evaluation. The marked witness falls well below the required macroscopic scale.

Run 47589422162, job 145892035912, source blob `5ee51fd8e314b1853ba6d47bab86e1f1bae5e5fc`, trigger `6292a8ce7d394d677c38b1c54acbb5adbb3b8175`. Artifact 15961209675 has 345292 bytes and SHA-256 `9a515a789d5b8acb82d14b2966488cd65ad22f704724c5457378b5facb62ca10`. It includes the complete model in `complete-fixed-metric-spacetime-polynomial.npz`, all three accepted coefficient checkpoints and the independent observations. The input four-order field was member `fixed-new-reference-fields-61.npz` of artifact 15960416839, SHA-256 `432ac441f60cb0633660834ba8be41ff5a5f2b40629000092be960a5935aef44`.

[Physical input and solver configuration](../computations/one-joint-space-and-time-closed-spindle-polynomial-20261206.json) · [Space–time solver](../scripts/r940_fit_one_complete_finite_three_mirror_spindle_movie_in_space_and_time_against_a_single_actual_reference_with_simultaneous_shape_bounds.py) · [Numerical run](https://github.com/Rogerhu12/math-research-public/actions/runs/47589422162)
