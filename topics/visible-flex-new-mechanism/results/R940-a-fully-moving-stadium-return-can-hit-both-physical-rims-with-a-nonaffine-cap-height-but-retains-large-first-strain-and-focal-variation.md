# A free physical return between the true moving waist and the convex cap rim

The independently moving cap supplies a vertical rim speed with peak $.76406341$ in the finest weighted solve. The smooth cylindrical trace and the velocities of the 64 original cap vertices agree within $3.17\,10^{-13}$. The two boundary traces have small first strains. Inside the return the maximum absolute eigenvalue of the relative first metric variation is $.83739483$ at $(y,s)=(.33333333,4.95184895)$, and its largest physical shape-operator variation is $3974.92$. These are derivatives per unit stadium phase at the original reference.

## Two fixed material ends and free interior coordinates

The true initial return covers $.30\le y\le1.34$. At the lower end prescribe the retained physical negative-belt value, two first derivatives and three second derivatives. The natural waist coefficient is one and nine four-mark-preserving waist coefficients can change. Angular Hermite interpolation enforces all six previously evaluated lower traces at their original 384 labels.

At the upper end let $B(s)$ use full-circle sine and cosine modes with a constant. Feed its 64 samples to the [initial cap transfer](R940-the-actual-initial-convex-stadium-caps-have-a-full-vertical-rim-response-and-require-nonaffine-heights-for-the-natural-horizontal-motion.md) and allow the three horizontal rigid velocities separately. At those vertices let $A=T\cdot V_h$ and $A'=kN\cdot V_h$, where $T_s=kN$, $k>0$. A periodic Hermite interpolant matches both quantities using shared second and third derivatives, so $A$ is $C^3$. On the smooth cylindrical side use the actual first order isometry
$$
Z=A T+B e_y+\frac{A'}{k}N,\qquad
 Z_y=-B'T-\frac{B''}{k}N,\qquad Z_{yy}=0.
$$
The same expressions give all angular and mixed derivatives. The value hits each of the 64 retained velocities. Between those vertices the cylindrical field defines a new smooth trace. A smooth cap carrying that entire trace remains to be constructed.

Radial quintic Hermite functions impose the two endpoints on the return. All three interior Cartesian components can vary independently in a tensor product of periodic quintic angular splines with radial quintic splines. Each interior column vanishes through second order at both ends. Every model uses the same initial world geometry and the natural coefficient stays one. On each site an orthonormal frame built from the actual first derivatives gives all three entries of $\delta G$ and the actual variation of the shape matrix. For the latter the program includes the differentiated physical normal and the changing first fundamental form.

## Complete stored fields

| Interior radial subdivisions and angular splines | Upper Fourier order | Fit | Full RMS first strain | Full peak first strain | Peak vertical rim velocity | Peak shape variation |
|---|---:|---|---:|---:|---:|---:|
| 9, 24 | 5 | area | .393923 | 1.388323 | .750903 | 1292.60 |
| 9, 24 | 5 | reweighted | .421782 | 1.551418 | .842253 | 1387.83 |
| 15, 48 | 8 | area | .339288 | 1.308514 | .730934 | 1821.41 |
| 15, 48 | 8 | reweighted | .354669 | 1.040488 | .784691 | 2753.96 |
| 20, 72 | 10 | area | .324976 | 1.322954 | .696474 | 2547.74 |
| 20, 72 | 10 | reweighted | .338938 | .837395 | .764064 | 3974.92 |

The unweighted RMS here is computed over all 104832 retained reference sites. The first objective uses radial material quadrature and constant angular weights. The second multiplies those weights by a power of the preceding pointwise peak. These fits constrain metric first variation and have no pointwise bound on curvature variation. The growing shape derivative prevents inferring a usable nonlinear thickness margin from these numbers.

On the last field the full lower six-jet discrepancy is $4.05\,10^{-12}$ and the lower relative first strain peaks at $9.28\,10^{-10}$. The upper smooth cylinder value has relative first strain below $3.68\,10^{-14}$. All 665 original triangular-cap edges have first length derivative below $2.97\,10^{-14}$. The upper weak half-diameter derivative is $3.413602$ and was free in the fit. A finite continuation of the cap and a smoothly matching complete upper surface require additional tests. These calculations alone give no one-part-per-million family.

[Source](../scripts/r940_solve_the_three_actual_return_strains_between_the_prescribed_negative_belt_and_an_independently_moving_full_convex_cap_rim.py), [input](../computations/r940-three-return-strains-between-the-moving-waist-and-physical-initial-cap-rim-response.json) and [run 47726386867](https://github.com/Rogerhu12/math-research-public/actions/runs/47726386867). Job 146325527011 used source blob 9929f1f8c7c240ceb992137d388964678a4098a5. Artifact 16020140496 contains 184420936 bytes with SHA-256 6a9c5b59fc01a0f1d962eba5d0c283da89e664ce0f5a62621eec7c9f7201e180. It preserves all six complete fields, the original return, $\delta G$, $\delta S$, normal variation, every cap vertex velocity, both true boundary traces and the coefficients and knots.
