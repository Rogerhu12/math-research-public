# R2170. Measure the effect of releasing the waist marker

**Numerical control experiment.** Retain all of [R2162](R2162-two-physical-sections-with-all-rim-couplings.md), including its initial map and induced metric. Change just one constraint in the moving field. At the waist point $x=q=0$, the marker fixes the horizontal $X$ coordinate. In the normal solve with matrix $H$, replace
$$
 x-H^{-1}b\frac{b^Tx}{b^TH^{-1}b}
$$
by $x$ for both right hand sides at every step. The discarded vector is along a single direction for a fixed linearization. Subsequent nonlinear steps and the IRLS weights are recomputed separately. This tests whether prescribing the marker causes the stall.

Use A and B of R2162, C at $5/256$ and D at $1$. The first and second settings are $(140,96,51)$ and $(214,144,70)$. Reuse the stored constrained solutions in A and B and fit both variants in C and D. Both columns are step-six independent relative spectral maxima in units of $10^{-12}$. The last column is the physical change in the free marker in units of $10^{-9}$.

|Section|Clock|Setting|Constrained|Free|Marker shift|
|---:|---|---:|---:|---:|---:|
|0|A|1|376.919737|376.919732|79.10|
|1|A|2|363.100878|363.101958|90.33|
|2|B|1|432.396124|432.394182|266.36|
|3|B|2|387.374815|387.371809|252.44|
|4|C|1|350.730591|350.731720|79.51|
|5|C|2|315.224710|315.226590|88.88|
|6|D|1|493.036804|493.070922|100.23|
|7|D|2|423.027663|423.069164|102.67|

The measured changes in the largest residual are below $4.2\cdot10^{-14}$ in absolute magnitude. No tested release removes a significant part of the error. This is evidence about the stated sequence of damped updates at these times. It does not rule out a different solution branch with another marker schedule.

[release.py](../scripts/r2170/release.py) prints the program, under the R2162 environment with SECTION 0 through 7. [Run 48890646545](https://github.com/Rogerhu12/math-research-public/actions/runs/48890646545), output ZIPs by section with SHA-256.

```
Free 0 16577640560 54da54f96d65f71d3845c3f31241ccd487e696508e14e6b995364135379c70ba
Free 1 16576287514 c0e4eec208c8e4890cb3b3fec2d4ef43ac0a075303e15b9678d15b0fc529cf88
Free 2 16577755180 602a8d60e14ab54a098cf081278ac86957850495427c3f8ffa20901236b1057f
Free 3 16577541138 9ca904ec07642eede254f63bf0fc4c9c3efd2f2b5ec690e48a3d6dd44ec6f5dd
Free 4 16577975006 4cca4005c01614b71f208866804dab2ddd0f7caccb1f60351a0062011ffa7c48
Free 5 16577980372 f5a21410b31187a6a23adc0f59631121683f0b0dfe8b9e375baf55fe1ae46f78
Free 6 16576577112 15ddf5619e6df06fef6ea07316afdf32302c7d83ff65506aff22018881ae2ae1
Free 7 16576836958 63c9976c630fbe5d6526eeaae23bb921e5ee0e46fef2b6094def7e1b1ed7440f
```
