# R2109. Independent rotation fields on the fixed R2118 motion

The right-hand side in R2105 is exact for **any** rotation field. To find informative tests even when differentiating the approximate time motion gives poor equilibrium, maximize
$$
 \frac{b^2}{\int |R|_{\rm F}^2+\lambda\int |T|_{\rm F}^2}
$$
over independent spline fields. Here the target used in $b$ is the initial first form of R2118. This is a linear solve for each $\lambda>0$, followed by normalization $\int |G|_{\rm F}^2=1$.

In fact, in the notation of R2105, with $u=g_0-a$ the pointwise pairing is $G:uE$. The squared norm of the orthogonal complement of $\{TE:T=T^T\}$ is
$$
 |R|_{\rm F}^2=(G_1\cdot N)^2+(G_2\cdot N)^2+
 \tfrac12(G_1\cdot E_2-G_2\cdot E_1)^2.
$$
Write $A$ for the Gram matrix of these three measurements and $D$ for the Dirichlet matrix. The normal matrix is $(1-\lambda)A+\lambda D$. Use the R2101 radial and angular constructions with the mirror signs reversed in **all three** reflections. At the pole the three jet slots are, in Cartesian order, the first-order sine, the first-order cosine and the second-order sine of twice the angle. This produces global $C^2$ axial vectors. No nonzero constant vector has these parities, so the continuous Dirichlet matrix is definite. The discretization uses a separate quadrature check.

For the test field, the scalar
$$
 d_*=\frac{|b|}{r+\sqrt{r^2+n|b|}}
$$
of R2105 measures a necessary first-derivative change for the exact initial target. The computation evaluates the integrals numerically. It also constructs a single tensor adjustment against the independent tests at all four phases using the R2105 projection formula. No time derivatives are used.

## Numerical test

Run 48834956496, job 150159100486. Restore [dual_probe.py](../notes/r2109-153.json) and [angular_panels.py](../notes/r2101-151.json) using the R1839 loader. Run dual_probe.py with the input and software of R2101. On each of $(22,14,11)$ and $(38,24,17)$ band, disk and quadrant cell counts use three Gauss points in each coordinate per cell to fit the potentials. Evaluate each again at five Gauss points per coordinate per cell. The exterior factor eight accounts for the mirror copies. Use $\lambda=10^{-6},10^{-10},10^{-14}$ at each phase below. All 24 solves completed.

For the larger space at $10^{-14}$ the independent quadrature gives

| $t$ | $10^8 b$ | $n$ | $10^4 r$ | $10^5 d_*$ |
|---:|---:|---:|---:|---:|
| .25 | 11.7894 | 3.8257 | 1.777 | 13.514 |
| .50 | 4.6074 | 3.9574 | 5.263 | 3.827 |
| .75 | 3.2942 | 3.7584 | 2.321 | 5.040 |
| 1 | 5.3672 | 3.1789 | 6.921 | 3.583 |

For these four tests the absolute residual of $\int G:dF=0$ is below $6.6\cdot10^{-10}$ on the five-point rule. On the three-point rule it reaches $5.83\cdot10^{-7}$, larger than the pairings themselves. These are numerical diagnostics, with no interval error estimate.

Project the twelve test pairings separately for each spline space. For the larger space and relative Gram cutoff $10^{-5}$, the sampled RMS and peak Frobenius changes of the common tensor are .11159 and .81385 ppm. The largest remaining pairing has magnitude $1.35\cdot10^{-10}$. At cutoff $10^{-9}$ the corresponding values are .15370 and 1.00674 ppm and $9.13\cdot10^{-12}$ as an upper rounded magnitude. This only fits these tests. No common metric is changed in the fixed-reference refinement.

Artifact 16551591182 contains stress_dual.json with SHA-256 `9fb6be9ea92b9fb285229f51d86dff2a46877610e9d2add473f1ee86e7ee0fd1` and stress_coeff.npz with SHA-256 `b83295414f07f936fd4694f0454d8f83785199e930f7c175536132011c4f04cc`.
