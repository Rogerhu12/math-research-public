# R2125. Five phase tests of continuous descent on the R2118 initial metric

Use the R2121 direction and scalar majorant at $p=8$, $\eta=.04$ ppm, with the R2113 radial and angular spline construction. Use the same original initial metric at all phases. Choose the normal diagonal scaling of R2101 with regularizers $2\cdot10^{-8},10^{-9},10^{-10},10^{-11}$ at four successive steps. Training uses three midpoints per cell in each coordinate, with chart boundaries included. Use four points per cell at offset .241 of a subcell plus chart boundaries to approximate the spatial maxima. In this numerical test the per-step spectral limit is rounded up to one ppm. Bisection uses 34 steps for the spectral limit and 45 for the scalar majorant. The geometric limits use .995 as in R2121. The exact coverage statement in R2121 requires actual maxima and strict slack. These numerical positions are checked separately.

## Independent measurements

Test five subcells at offset .411 and both endpoints in every coordinate. Evaluate the two spatial derivatives and all three second derivatives directly. At the pole the angular tangent is $F_{yq}$, with Cartesian Hessian components in the radial frame
$$
 F_{yy},\qquad \tfrac12 F_{yyq},\qquad F_{yy}+\tfrac12 F_{yyqq}.
$$
These identities follow by differentiating a quadratic form on unit radial directions. The derivative calculation agrees on the four-subcell grid with the independent sparse assembly to within $5.4\cdot10^{-16}$ in every tested component.

Values below are peak relative spectral errors in ppm on the five-subcell test grids. The final column is the sampled greatest absolute principal curvature on the finest space.

| $t$ | 34,21,16 | 54,35,23 | 76,49,32 | Original on finest test | Curvature |
|---:|---:|---:|---:|---:|---:|
| .25 | .35421 | .20961 | .19243 | .63603 | 2.92307 |
| .40625 | .42864 | .23746 | .22276 | .72108 | 2.86891 |
| .5 | .43754 | .17590 | .14770 | .71349 | 2.86210 |
| .75 | .28310 | .15794 | .06600 | .67110 | 2.91591 |
| 1 | .51309 | .40759 | .17378 | .77703 | 3.00303 |

All 60 steps completed. The peak decreases on these three grids for each tested phase. On the four-subcell grid of the final space the five sampled changes of position are below .00002070, and all first derivative changes in the initial metric are below .000545 in Frobenius norm. The intermediate phases still show slow peak decay. These three levels give neither a limiting error nor a continuous certificate for the sampled step limits.

## Reproduction

Restore [physical_jets.py and controlled_peak.py](../notes/r2125-156.json), [seam_sweep.py](../notes/r2113-154.json) and [angular_panels.py](../notes/r2101-151.json) with the R1839 loader. Run controlled_peak.py in the R2101 environment with the same R2118 motion. Native run 48835042938, job 150159414406. Artifact 16550751576 contains guard.json with SHA-256 `2b952fdca77e7309afb11abce03fda8cac88ce89fc82cc3a040186b87a137a6f` and guard.npz with SHA-256 `d8ce8a3f6c9efff22d2420f1d76c0cef346d96d88e1a44fb36860776a2e699ba`.
