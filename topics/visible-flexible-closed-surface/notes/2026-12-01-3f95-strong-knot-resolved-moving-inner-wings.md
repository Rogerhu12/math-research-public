# Three Cartesian inner-wing refinements on the fixed b11c metric

Run 46607625668, job 142504336085, used source 67dcda170d45fee32168c2d58795071294e9e0e8. It recomputed two moving inner wings over the same material interval 0≤v≤.15, the whole material circle, and 0≤h≤π/3. The complete released input for this run was c3388f60cb3a7139fcee1b27a4b5abbb5a451a2893498718cafabd89cbf525f5. The reference was b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db. Its outer curvature and its exterior coefficients do not enter the reported wing observations.

The radial interpolation includes the actual changes of the extrapolating analytic background. The time interpolation uses Chebyshev–Lobatto nodes. The two derivative columns were computed from the same finite Cartesian position. The first independent grid used 94 radial, 281 angular and 25 time samples; the second used 111, 349 and 29. The maximum is taken over both upper and lower wings. The position-archive identities and relative spectral errors in parts per million were

| Requested radial cells, angular frequency, time nodes | SHA256 of position archive | First grid | Second grid |
| --- | --- | ---: | ---: |
| 80, 192, 9 | 787b4c48a03da21375eb69fa3b7234fbd0fe248aaed56961b44a37123c7edeaf | .5859368433 | .6103879807 |
| 160, 320, 13 | 3ca5ef95c276cdf34114d2b70dd21fcc9c8eb50a35e32e2213d2e8037477d131 | .2509540990 | .1606153182 |
| 240, 448, 17 | 3e8770e00dc4ba475433307bece9a51f36db2b0f3352a67b348cc65578215ad2 | .2421511331 | .1486311230 |

The last field has physical identity ac1ecca39f6ba4c81e53efa92a2b130b74c4e6bcd5f536279081a1e44e494e46. Its 245 actual radial cells include every prescribed extra break. On the first grid its maximum occurred on the upper wing at v=.00390478723404, u=4.18963243485, h=1.00356431990. On the second it occurred at v=.00465810810811, u=2.09507323032, h=π/3. Corresponding maximum absolute principal curvatures were 2.56892268 and 2.58239778. Both fixed grids decreased on both successive refinements; the improvement between the final two levels was small. The measurements cover a bounded wing on samples. A whole-domain enclosure and convergence to solver tolerance remain open. The complete six-chart test from the separate translated-return experiment is described in the reflected Cauchy wings note, commit 5fb2cdb1a1db65002677497025c9324774bcbe0f.

The reproduce entry is 3f95_strong_waist_knot_resolved_inner_wings.py with the freshly rebuilt exterior NPZ, reciprocal opening NPZ, and an output directory. The workflow 3f95-strong-waist-knot-resolved-inner-wings (trigger 2120652ca68222749ca274941dbdef050f2f194d) pins the complete producer dependency. No large coefficients are needed from CI logs.
