# R2048. A Cartesian annulus joining the repaired caps localizes its largest strain and curvature beside the inner collar

Use the same balanced endpoint metric as R2016. For each of the seven repaired heights in R2044, recover the actual Cartesian cap position and its first two meridian derivatives at $x=3.2$ by developing the cap metric $g-dZ^2$ with 144 radial panels and 768 angular nodes. The radial derivative of its horizontal speed follows by differentiating $a^2=g_{rr}-Z_r^2$. At $x=27/16$, use the R2016 material position, frame and tensor, the fixed metric connection, and Gauss' equation to obtain the first and second Cartesian meridian derivatives. The material angle is common to both traces.

Each trial represents a physical immersion on the entire outer annulus. Add quintic Hermite end corrections to the two-endpoint affine-position seed. The corrections impose both positions, tangents and second meridian derivatives. Subsequent angular periodic cubic splines multiplied by $u^3(1-u)^3$ times radial Legendre polynomials preserve these six end conditions. All six Euclidean pose parameters of the cap are free. The inner frame stays fixed. Fit the three Gram entries in a fixed-metric orthonormal frame, and reread independent finer grids. Differentiate the same physical interpolant twice to measure the maximum absolute principal curvature in its **own** first fundamental form.

| Physical time | Peak fixed-metric Gram error | RMS Gram error | Peak actual curvature | Smallest area ratio |
|---:|---:|---:|---:|---:|
| .3548576614 | .0572323 | .0155003 | 23.1078 | .96413 |
| .4024548390 | .0606850 | .0162916 | 25.3174 | .96076 |
| .4509914298 | .0627484 | .0157204 | 24.9357 | .95757 |
| .5000000000 | .0615459 | .0154154 | 23.8093 | .96056 |
| .5490085702 | .0624250 | .0175200 | 26.7618 | .95889 |
| .5975451610 | .0612994 | .0163668 | 25.4061 | .96075 |
| .6451423386 | .0574893 | .0155014 | 23.1884 | .96450 |

The table uses degree count 10 and 48 angular controls fitted on 42 meridian panels and 192 angles, with independent 84-panel, 384-angle readback. In all seven cases the worst strain lies at $x=1.7235119$, two fine panels after the inner edge; the maximum curvature also lies on that latitude in all seven, sometimes at a different longitude. At midpoint the inner and outer boundary Gram errors are below $1.0\cdot10^{-12}$ and $1.21\cdot10^{-6}$ respectively. The unconstrained fit reduced the midpoint error from .27578 in its uncorrected seed. The lower 7 by 32 basis gives midpoint errors .07713 peak, .02289 RMS and curvature 19.03, with maxima on the $x=1.7415179$ latitude. The midpoint finer trial gains metric accuracy while increasing actual curvature. Both trials are far outside the $3.014$ curvature budget.

All parameter Jacobians, including moving the cap pose, were checked against an independent centered directional difference. Since the nonlinear optimizer searches a finite trial space, these interior violations exclude these candidates from certification and do not decide existence for the repaired boundary. The fitted physical annuli, both end data sets and the independent metric/curvature readbacks can be reconstructed. Part 1 artifact 16571927175 has SHA-256 `08aedc9e3903dae81dfd7b7e6bbe30e58f6cd13766e5df36b3c267eec4db70e6`; part 2 artifact 16570239452 has `2c43c2c78ec0bccbfc0cd9e9977ff7944440e3de050761d99d3c2499fbfe02c8`. [Public computation](https://github.com/Rogerhu12/math-research-public/actions/runs/48880796229) · [Workflow source](https://github.com/Rogerhu12/math-research-public/blob/48ccc5806fe51b583393414e393438b617d924e8/.github/workflows/larger-6b811939-osc-frozen-metric.yml)
