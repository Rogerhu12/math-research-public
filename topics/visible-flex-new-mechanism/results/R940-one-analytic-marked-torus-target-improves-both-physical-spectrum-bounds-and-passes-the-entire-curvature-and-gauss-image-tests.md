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

## A global comparison chart

For a pulled target $h=\Phi^*(\lambda H^{-1})$, factor the comparison chart into periodic degree-one maps $x\mapsto x+\xi(x)$. With $H$ constant and $\lambda=Ae^u/\int e^u$, each factor leaves the intrinsic curvature extrema, marked periods, and total area of $h$ unchanged. It changes the matrix in the original material coordinates and hence changes the full three comparisons to the measured world, including its shear and density. For an increment after the current chart, write $w=D\Phi\,v$. Its true directional derivative is
$$
D\log h[v,v]=\nabla u(\Phi)\cdot\xi(\Phi)+2\,\frac{(H^{-1}w)\cdot D\xi(\Phi)w}{w^TH^{-1}w}.
$$
The local radial and axial directions enter the same expression. The Fourier coefficients of each accepted $\xi$ are frozen binary numbers. A rational upper estimate $L$ on $\sup\|D\xi\|_2$ below one yields $\Phi$ globally injective modulo the period lattice, orientation preserving, and of degree one at every point; it also gives the common factor $1-L$ for inverse-Lipschitz estimates. An actual comparison step is accepted only after re-evaluating every retained registered pair. Because $\Phi$ belongs solely to the comparison target, the physical marked points and the initial diameter do not move.

Eighteen accepted increments on the same 17 phases and 3426 material points moved the measured extrema to $[0.5923008457223228,1.4076700579724737]$. This gives a finite relative error of $0.4076991542776772$ for a single globally defined positive target. The global diffeomorphism certificate for each increment preserves the preceding intrinsic curvature bound, positive-curvature integral, marked energy and total area. The world positions were fixed throughout these chart steps.

[Full comparison chart and analytic derivatives](../scripts/r940_design_the_common_torus_metric_in_a_variable_global_conformal_chart_with_a_rigorous_degree_one_diffeomorphism_at_every_accepted_step.py), blob `f399b1e9eddc3bbc182d43c19fbee09760daa5ef`, trigger `7dae07a81e7419c7a9b0c3ce1fde2ecdc2f6bbbc`, native `48188501566`, job `147909806883`, artifact `16229194693`, 25201 bytes, SHA-256 `f6471176cffea4c64177b1afb2ed908fae779d0b004ba58fbb60b3df8cbab3eb`.
