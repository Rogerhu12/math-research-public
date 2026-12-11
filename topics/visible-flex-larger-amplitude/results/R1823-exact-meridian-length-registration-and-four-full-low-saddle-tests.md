# Exact material registration by meridian length and four complete low saddle tests

**Status.** The two-ended meridional registration below is exact for a smooth moving shoulder and preserves the two hard boundary jets. All four finite tests on the embedded low saddle sphere returned large errors in the full first form and in rolling. The experiments used the same belt and disk ports as [R1811](R1811-a-positive-radial-graph-on-the-entire-registered-low-saddle-shoulder.md).

## A single physical length per meridian

Let $F_t(u,q)$ be an immersed shoulder with $0\le u\le L$ and $q$ periodic. Assume smooth spatial data up to both edges from the free side and strong spatial continuity through time in the differentiability used below. Let $a_t=|(F_t)_u|>0$,
$$
 A_t(u,q)=\int_0^u a_t(v,q)\,dv,\qquad \ell_t(q)=A_t(L,q).
$$
Choose $b(s)=\sin^2(\pi s/L)$. For every phase and angle, there is a unique real $\lambda(t,q)$ such that
$$
 \int_0^L a_0(v,q)e^{\lambda b(v)}\,dv=\ell_t(q).
$$
The left side is strictly increasing, goes to zero as $\lambda$ goes to $-\infty$ by dominated convergence, and goes to infinity as $\lambda$ goes to $+\infty$. Its strictly positive derivative gives smooth dependence by the implicit function theorem. Define $B(s,q)$ by the same integral from $0$ to $s$ and set
$$
 \sigma(s,q)=A_t(\,\cdot\,,q)^{-1}(B(s,q)),\qquad \widetilde F_t(s,q)=F_t(\sigma(s,q),q).
$$
This gives a genuine periodic material diffeomorphism with positive radial derivative. In particular $\widetilde g_{ss}=a_0^2e^{2\lambda b}$. The entire meridional row is exact at this angle if and only if $\ell_t(q)=\ell_0(q)$. At the boundary of the present actual belt and disk $a_t=1$ and $\partial_u a_t=0$ at every phase and angle by their common arc coordinates and the two-jet match. Since $b=b'=0$ there, differentiation gives $\sigma_s=1$ and $\sigma_{ss}=0$ at both ends. The constant boundary values of $\sigma$ and $\sigma_s$ give $\sigma_q=\sigma_{qq}=\sigma_{sq}=0$ there. The reparametrization extended by the identity on the hard pieces preserves both position jets. The image, its reach and the hard material witness are preserved exactly.

For the other rows let $E,F,G$ denote the unreparametrized first form. At the correct physical parameter $\sigma$ the two rows are
$$
 \widetilde g_{sq}=\sigma_s(F+E\sigma_q),\qquad
 \widetilde g_{qq}=G+2F\sigma_q+E\sigma_q^2 .
$$
Here $\sigma_q=(B_q-(A_t)_q(\sigma,q))/a_t(\sigma,q)$, with partial angular derivatives at fixed integration endpoints. In particular $(a_t)_q=(F_t)_u\cdot(F_t)_{uq}/a_t$. The angle derivative of $\lambda$ is
$$
 \lambda_q=
 \frac{\partial_q\ell_t-\int_0^L(\partial_q a_0)e^{\lambda b}\,dv}
 {\int_0^L a_0 b e^{\lambda b}\,dv}.
$$
These formulas retain the angular shear introduced by the actual clock.

## Parameter words and complete independent returns

The new world shape uses the radius $\rho=|P|$, the vertical slope $p=z/r_h$, and $\epsilon(t)=\max(1-4t,0)^4/4.981$. Fit the log variable $w=\log(\rho/(1-\epsilon\rho))$ as a function of the normalized actual slope between the two rims. Its endpoint values and first two derivatives are obtained from the actual Cartesian hard jets at fixed world azimuth. With $u$ the normalized slope, the starting interpolation at each end uses
$$
 w_i+\gamma\tanh\big((w'_i(u-i)+w''_i(u-i)^2/2)/\gamma\big),\quad i=0,1 .
$$
A quintic blend and four angular/radial control rows preserve both endpoint jets. Three increasing slope maps use the envelope $40v^4(1-v)^4$ on their respective subintervals. The maximum absolute derivative of the envelope is below one. Four angular perturbations are compositions at fixed slope with absolute angular derivative of the perturbation below $.66$. These preserve oriented degree one, the positive slope construction of R1811, and hence full radial embeddedness. The fitted radius is $\exp w/(1+\epsilon\exp w)$, with no radius ceiling after the first quarter of the motion. Every word uses the low, aligned placement. The four choices of $(L,\gamma)$ are $(5.2,.38)$, $(4.6,.65)$, $(5.2,.65)$, and $(5.2,.65)$, respectively in table order. The third word increases both curvature and rolling weights.

The clock computation uses positive trapezoidal quadrature, monotone inversion on that discrete length grid, and the differentiated angular integrals above. The metric fit uses whitening by the mean over the fitted times. The independent tables below compare against the actual initial metric instead, dividing the three entries by $E_0,\sqrt{E_0G_0},G_0$. The hard ray terms use the inner far and outer near ball intersections of [R1819](R1819-a-closed-low-saddle-sphere-avoiding-every-hard-unit-normal-ball.md) at radius $.997$. The objective also tests free normal centers against other free surface points. These are sampled values. The analytic selection theorem of R1819 does not make these fitted shapes satisfy its hard inequalities.

All four jobs in run 48725277969 completed. The first fit used 17 radial points, 24 angles and 5 times with a 40-iteration limit. The second used 25 radial points, 40 angles and 7 times with a 62-iteration limit. Both had two additional near-end radial pairs. The final independent evaluation used 49 radial points, 80 angles, 13 times and three near-end pairs.

| Word | Final $ss$ | Final $sq$ | Final $qq$ | $\max\lvert\ell_t-\ell_0\rvert$ | $\max\lvert\kappa_i\rvert$ | Worst inner ray deficit |
|---|---:|---:|---:|---:|---:|---:|
| soft_shape | 31.638 | 4.655 | 11.198 | 9.055 | 14.469 | 1.549 |
| short | 66.082 | 11.791 | 16.177 | 14.467 | 42.363 | 2.064 |
| rolling | 124.156 | 23.462 | 26.740 | 18.586 | 36.917 | 1.965 |
| middle | 74.669 | 10.904 | 17.270 | 14.450 | 45.374 | 2.081 |

Table entries round upwards. Across the four final evaluations the length-root error was below $7.11\times10^{-15}$. The minimum sampled unsigned support was between $.269$ and $.594$. The minimum sampled area element was between $.054$ and $.074$. The independent initial radii stayed below $4.78$, while the all-phase sampled maxima ranged from $8.37$ to $13.39$. The physical belt implementation agreed with the original hard producer within $4.89\times10^{-15}$. The reported finite-difference comparisons at the ends were measured before substituting exact hard values into the radial quadrature, and reached $7.01\times10^{-5}$ at the belt. The tiny scalar root errors do not correct the actual differences of meridian length or the independent transverse and mixed errors.

The [producer](../scripts/r1823/meridian_star.py) uses the unchanged [physical geometry](../scripts/r1815/star_port_geometry.py), [shared fields](../scripts/r1815/star_port_fit.py), and [original four-turn rim](../scripts/r1789/four_turn_rim.py). Put the four files in one import directory. The [parameters and output identities](../notes/2026-12-11-r1823-actual-meridian-lengths.json) record the native jobs, exact software versions, bytes, and SHA-256 values for every output.
