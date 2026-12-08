# An analytic comparison metric passes both intrinsic curvature tests on the complete torus

On the same 17 physical phases and 3426 registered sites of the endpoint-corrected torus, a new fixed analytic target gives a largest relative spectral error of $0.408946017$. The previous $13\times15$ target gave $0.42769830$ and [fails the one-ppm thickness requirement](R940-the-smooth-shared-comparison-metric-of-the-endpoint-corrected-torus-exceeds-its-permitted-intrinsic-curvature-at-a-certified-material-point.md). The new target has an exact marked conformal class and total area, a directed full-domain curvature bound, and a certified positive-curvature integral greater than $4\pi$. The physical spectral comparison is still a finite measurement.

## The metric and its exact invariants

Use the original period-one coordinates $z\in\mathbb T^2$. Fix the stored binary numbers $a=0.29089866711260437$, $b=-0.291408912238707$ and $A=14.785136667670283$. Define

$$
H=\begin{pmatrix}a&b\\b&(1+b^2)/a\end{pmatrix},\qquad
g=\lambda H^{-1},\qquad
\lambda=Ae^u/Z,\qquad Z=\int_{\mathbb T^2}e^u\,dz.
$$

Here $u$ is one real trigonometric polynomial with 120 frozen cosine and sine coefficients. The two coordinate differentials are harmonic because the conductivity $\sqrt{\det g}\,g^{-1}=H$ is constant. Their marked energy matrix is exactly $H$. The area density is $\lambda$, with integral exactly $A$. The fixed binary values and the exact determinant-one definition above specify the target without a quadrature convention.

Put $f=-\operatorname{div}(H\nabla u)$. The conformal curvature formula and zero mean of $f$ give

$$
K=\frac{f}{2\lambda},\qquad
\int_{\mathbb T^2}K_+\,dA=\frac14\int_{\mathbb T^2}|f|\,dz .
$$

Any embedded torus must cover all supporting normal directions with its nonnegatively curved part, so the latter integral must be at least $4\pi$. A bounded-curvature immersion with reach at least $r$ also requires $r^2|K|\le1$.

## Full material domain

The calculation encloses $Z$ in $[1.1257033085463657,1.1257033085464054]$. It integrates a Taylor polynomial in $u$ on a uniform grid exceeding its trigonometric degree in each direction. The two exponential tails bound the difference between the integrals of the complete exponential and its grid rule. A fixed $\{-1,0,1\}$ function on $40^2$ squares gives an independent directed lower bound on $\int |f|$ by integrating each Fourier mode against its squarewise sign. The resulting bound is

$$
\int K_+\,dA >14.1988437932294 >4\pi.
$$

At $r=0.26358670381769816$, greater than the required initial radius on the measured B endpoints, Taylor bounds on $u$ and $f$ in dyadic squares give $r^2|K|\le0.9996123409508613$ on the entire torus. The four successive levels examined $256,1024,1992,1848$ squares and left zero unresolved. The sine and cosine range reduction uses rational Machin bounds for $\pi$ and a directed Taylor remainder. Every exponential is range reduced and resquared with outward rounding. On the separate $151^2$ diagnostic grid the scaled maximum was $0.89605506$.

The same change of the comparison target leaves the [measured endpoint diameter and signed motions](R940-the-complete-forward-charts-of-the-endpoint-corrected-torus-certify-its-true-initial-diameter-and-unmarked-physical-image-motion.md) attached to the original world family. The two intrinsic inequalities are necessary conditions for an embedded common metric. They do not produce an isometric immersion or a full-time tube for the corrected B world.

## Reproduction

[Actual metric design](../scripts/r940_optimize_one_complete_torus_log_density_with_exact_marked_periods_and_area_inside_true_curvature_and_global_physical_spectral_constraints.py), blob `cd0a1ff2cee1550e08ba857f258a6cd9b1dd033a`, trigger `7b7ed7b15f98841f68949350732db6b08d888fcc`, native `48188192251`, job `147908720941`, artifact `16229798951`, 3358 bytes, SHA-256 `b943975e447c10ef5132edd57a2c39663c2021c27c54e64c0b8ae468fe2efced`.

[Independent continuum certificate](../scripts/r940_certify_the_entire_curvature_and_positive_curvature_mass_of_a_periodic_common_torus_log_density_with_a_fixed_harmonic_tensor.py), blob `768c5e4cf0f2e45879828d0edb48ed9c456799cd`, trigger `9a8c23f81b77356d3bc66675aa5cca6ccb444ad2`, native `48188494629`, job `147909779580`, artifact `16228994820`, 738 bytes, SHA-256 `6f5a380c3de6375af086dab72f68219a9185c2f315911e3b0ab1f4e9024243c4`.
