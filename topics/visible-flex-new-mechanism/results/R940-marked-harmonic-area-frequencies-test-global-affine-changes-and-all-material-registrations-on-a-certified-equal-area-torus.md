# Full harmonic area measures under independent world affinities

Consider the two complete rational torus endpoints and their [exact area normalization](R940-an-all-time-area-envelope-on-the-certified-rational-torus-tests-a-genuine-equal-area-physical-family-with-both-marked-displacements.md) and [true harmonic period matrices](R940-exact-area-registration-preserves-both-marked-points-but-the-harmonic-periods-of-the-complete-rescaled-torus-still-require-a-physical-change.md). The conformal class records two real parameters. Its harmonic coordinates also carry a full area measure. This gives an independent quantitative check on the world correction needed after matching the two periods.

Write $C_j=\sqrt{\det G_j}\,G_j^{-1}$ and $Z_j(v)=\int e^{2\pi i v\cdot U_j}\,d\mu_j$ for the harmonic coordinate lift $U_j$ in the fixed periodic atlas, with normalized physical area measure $\mu_j$. A translation of that lift preserves $|Z_j(v)|$. Suppose two invertible world affine maps and an arbitrary material registration give the two phases relative tensor error at most $\epsilon$ from a common metric. Put $k=(1+\epsilon)/(1-\epsilon)$, $K=\operatorname{cond}A_0\operatorname{cond}A_1$, $L=Kk$ and $B=Kk^2$. In a common material chart the two original energy tensors are within factors $L^{\pm1}$ of each other. Each world's affine surface-area factor is $|\det A|\,|A^{-T}n|$, with maximum-to-minimum ratio at most $\operatorname{cond}A$. The two original normalized area measures are thus within factors $B^{\pm1}$ after registration.

Let $v$ and $Wv$ be corresponding integral period directions. Subtract the initial harmonic lift in direction $v$ from the pullback of the terminal lift in direction $Wv$. The result $w$ is periodic. Testing its derivative against the two minimizing harmonic forms gives
$$
 \|dw\|_{C_0}\le(L-1)\sqrt{L\,H_1[Wv]} .
$$
In the unit-square atlas put $P_j=\sup(d\mu_j/dx)/\inf\lambda_{\min}(C_j)$. The flat torus Poincaré inequality, after removing the additive flat mean, gives $2\pi\|w-\bar w\|_{L^2(\mu_0)}\le\sqrt{P_0}\|dw\|_{C_0}$. Applying the Lipschitz estimate for complex exponentials and, independently, the inverse material correspondence yields
$$
 \big||Z_1(Wv)|-|Z_0(v)|\big|
 \le B-1+(L-1)\sqrt{L\min\{P_0 H_1[Wv],P_1 H_0[v]\}} .
$$
This estimate uses the infimum of the actual energy tensor over the *whole* original torus. The directed integration multiplies local Bernstein derivatives by the correct full-period factors, including after a subdivision.

For a periodic quartic trial with exact affine periods, its harmonic-coordinate difference is bounded in the same way using $v^T(M-H)v\le(1-1/\det M)v^TMv$, where $M$ is the complete trial energy. No diffeomorphism assumption on that trial is needed. The two components of the actual trial Fourier integral are enclosed on every patch. The integrand is the true normal area times the sine or cosine of the true trial lift. Positive four-point Gaussian values and interval eighth derivatives in both coordinates give an enclosure after adaptive subdivision. All area normalizations and comparisons of moment gaps are rational, using upper and lower rational square roots. The integral-basis enumeration is inherited from the full marked-energy comparison with cut-off $3/2$; each retained basis receives its own energy or Fourier witness.

This analysis applies equally after arbitrary positive spatial similarities, which preserve the normalized area measure in harmonic coordinates and preserve the marked harmonic energy. It places no restriction on general non-affine world changes, whose normalized area factors require separate control. [World quadrature](../scripts/r940_integrate_the_complete_true_rational_torus_harmonic_area_modes_and_bound_the_periodic_trial_errors.cpp) · [Integral-basis tests](../scripts/r940_bound_all_small_affine_world_changes_and_arbitrary_material_registrations_by_the_true_full_harmonic_area_modes_of_the_rational_torus.py)


## The completed two-endpoint test

The calculation integrated 18 true area frequencies on each whole surface. The directed trial determinants are below $1.000000001516$ initially and $1.000000005478$ at the terminal phase. The Poincaré factors $P_0,P_1$ are below $101.777641$ and $93.906860$. Four absolute frequency gaps survive the integration and harmonic trial error in the identity class, with largest gap greater than $0.05061206$.

For the identity period correspondence the $(0,1)$ mode alone proves that relative error $0.001005730$ is impossible when both spatial world changes are similarities. Testing the 120 possible integral bases and excluding all remaining bases gives the same strict lower bound over *every* material correspondence. This applies to the entire interval because its two endpoints already violate the condition.

At $\epsilon=10^{-6}$, all integral bases fail whenever $\operatorname{cond}(A_0)\operatorname{cond}(A_1)\le1.002094910$. This includes independent contractions, expansions, shears and orientation reversals. The condition number product is a necessary minimum size for this class of physical correction. The original registered affine lower bound of $.095499926$ had a fixed material correspondence. The present all-registration test bounds the original equal-area images and a quantified neighborhood of genuine affine changes.

Native run 48076774913, job 147513744386, artifact 16173739833, 10,619 bytes, SHA-256 cd4eb2a20eb3144770e1683e63f9089ee7094d1d752c7dcae2d616efa261bf07. Each retained basis has its own fully identified rational witness in the artifact. The separate 95-phase world-control run addresses the two harmonic periods and the physical area; its full tensor must also meet this area-distribution test.
