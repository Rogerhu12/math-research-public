# R2021 Relative spectrum and directional widths on the full product-cap filling

Use R2001 with a new rim continuation. Replace the interpolated panel velocity by the actual secant between Y values w and $w+.247$ at each X. The multiplier of this velocity still vanishes through second order at the rim. Both ends of the secant stay in the correct straight panel on the small axial strips. Use clamped cubic splines dropping three controls at each end.

For each relative Gram eigenvalue penalize $e^2+c e^4$ where e is its difference from one and c is 1, 4 or 8. For each principal curvature k use $.98(\sqrt{1+(b/.7)^2}-1)$ with $b=(|k|-1/.999)_+$. Differentiate also the lower matrix in each generalized eigenproblem, including the changing phase mean. In place of initial radius penalize initial widths above 9.978 in 233 directions with the reflected copies included. Normal signs are soft penalties only. R2005 indicates why reversed signs should be allowed.

Run 48799909500, job 150034855452, completed 100, 180 and 260 iterations using 102, 184 and 262 optimizer evaluations. The three separate directional checks agreed within $2\,10^{-10}$. The independent checks below use 17 phases against the **fixed fitted phase mean** at the check points. Diameter uses all pairs of convex hull vertices of the sampled initial assembly. The last column uses the ball-centre test of R2001.

| Basis | Fitted mesh and phases | Check mesh | Relative spectrum | RMS | Max absolute curvature | Diameter | Nearest |
|---:|---|---|---:|---:|---:|---:|---:|
| 6 | 24 by 20, 5 | 37 by 35 | .3928 to 1.4621 | .08324 | 15.981 | 10.0119 | .2606 |
| 10 | 34 by 30, 5 | 47 by 45 | .6038 to 1.3895 | .08494 | 10.557 | 10.0205 | .5389 |
| 13 | 46 by 40, 9 | 59 by 55 | .6372 to 1.2556 | .09254 | 6.878 | 10.0129 | .5712 |

The relative error is smaller than in R2001 but the raw Gram RMS increases and the thickness tests still fail. Each level refits its metric, so this is not evidence of convergence at one fixed g. Restore the [new source](../notes/r2021-143.json) with the R1839 loader and the R2001 module. Artifact 16528239392 contains spectral_trace.txt, output.json and states.npz with SHA256 values `a299a8e17d0c9a5c4536ef385bbc742f77d9cfb0ab864cb7adf86d9274a35d0a`, `d8a903b74a7478283142394816ac57cc132b5363638deddaf6ab26652c8cc81c` and `cbc3ade3de5149a6ccb6b748d8bdfdb9a60918e9ecb465794552274002c4206c`.
