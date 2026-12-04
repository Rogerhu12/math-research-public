# Forty joint spatial and material directions on the complete polar surface

The saved spatial annulus and its two true material labels were varied together on the frozen rotational metric of run 474278. The two independent full layouts contained 56,277 and 69,715 spatial sites. Of 40 new linear programs, 31 supplied accepted changes after the full nonlinear position, both curvature eigenvalues, two normal balls, horizontal support and radius were read again. Both material derivatives and all six spatial jets came from the same updated Cartesian position and coordinate functions.

| Quantity | First layout, initial | First layout, final | Second layout, initial | Second layout, final |
|---|---:|---:|---:|---:|
| Maximum relative Gram error | .18385702 | .15217514 | .18525180 | .15217606 |
| Smallest target-normalized eigenvalue | .83210127 | .86795586 | .83198549 | .86795839 |
| Largest target-normalized eigenvalue | 1.18385702 | 1.15217514 | 1.18525180 | 1.15217606 |
| Maximum absolute physical principal curvature | 3.51846835 | 3.38896662 | 3.51915157 | 3.38908612 |
| Largest first signed ball penetration, radius .36 | .03437737 | .02069076 | .03437737 | .02069114 |
| Largest opposite signed ball penetration | .00740584 | .00287034 | .00739704 | .00287068 |
| Minimum horizontal support margin | .02360578 | .000000171 | .02360737 | .000017337 |
| Maximum distance to the origin | 1.79660310 | 1.79999927 | 1.79660310 | 1.79999613 |

The spatial changes reached .018508 and .018506. The changes in the radial and angular material labels reached .012176/.015241 and .012179/.015257. The minimum Jacobians of the new relative material maps were .882170 and .881558. A centered derivative test varied all five field groups together. Its largest measured log-eigenvalue change was .15163120 and its maximum discrepancy from the analytic derivative was $3.73\,10^{-11}$. The curvature peaks occurred at different material sites on the two layouts. The final nonlocal frame bounds had positive excesses .46309/.45643, and the three-point bounds had positive excesses .000281/.000312.

The final proposal of the forty was accepted at half amplitude. The sustained changes improved both the metric and the two physical ball measurements, while the common origin ball of radius 1.80 and the horizontal support condition became active. Across 63 full trial evaluations the recorded rejection reasons included 18 horizontal-support failures, 12 radius failures, 10 curvature failures and 17 failures to improve the combined score. One rejected trial can have several reasons. These counts refer to full evaluations rather than the preliminary evaluations used to select their amplitudes. The retained annulus still violates the radius-.36 local curvature threshold $1/.36$ and has positive sampled ball penetrations. The metric error remains above the requested tolerance. The full scope is the checked field, unchanged hard pieces and finite independent layouts.

## Reproduction

- Run 47446205050, attempt 1, job 145436181507, push `3f237b1cecd8085ff5ed3c105510155009b2977c`. The scientific timer recorded 1440098035744 ns.
- [Five-field continuation source](../scripts/r938_continue_the_actual_polar_curvature_and_both_material_coordinates_under_joint_whole_surface_metric_and_ball_budgets.py) at blob `1853ebd213794ffe8d0e5db701a5fd6301bbdbd1`, [frozen configuration](../computations/20261204-full-polar-metric-and-both-material-labels-after-the-curvature-and-three-point-updates.json) at blob `f5da680cdfb16e0e0fb27dd69a9bf4c278253a66`, workflow blob `e0d2d9d00845f38acd5fe59bf63009d135b163af`.
- Artifact 15901955719, 42335969 bytes, SHA-256 `3f0e85a7f4b606a90e77d6f73e609acdfeb11591f5a3887a1577c93ea7adfd0e`. The summary contains 109865 bytes, SHA-256 `f470a3f1e18e4934bc7720298a983388326ea9d8f7878bd62e4a9735e52b6e9c`.
- Joint definition `complete-joint-polar-world-and-both-registered-material-coordinates.npz`, 6263 bytes, SHA-256 `498ade92791ad382fe0eb2115195cd83cddf771ce989515ffc5b1fe7caf41016`. Its coefficient vector and spline data identify the continuous update relative to the two complete archived parents.
- Layout 1 holds all six material and working Cartesian derivatives, the two complete original-to-final label jets, physical normals, curvatures and metric eigenvalues in `joint-polar-position-and-two-new-registered-labels-0.npz`, 18551960 bytes, SHA-256 `2d0fa7a9ca9b2f95773f0f386d3bbc635ebb9fca55ec5795813003959160fc17`.
- Layout 2 holds all six material and working Cartesian derivatives, the two complete original-to-final label jets, physical normals, curvatures and metric eigenvalues in `joint-polar-position-and-two-new-registered-labels-1.npz`, 23768079 bytes, SHA-256 `e6bd255a1306522b442ea2ec731e5f1b0dbf693a3f97df62291ed934529e27c9`.
