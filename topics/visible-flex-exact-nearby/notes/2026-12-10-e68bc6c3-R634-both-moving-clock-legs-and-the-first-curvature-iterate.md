# Both moving-clock legs and the first curvature iterate at the R607 field

The [nonlinear causal slope estimates](2026-12-10-e68bc6c3-R634-a-common-angular-width-for-causal-iteration-across-the-negative-annulus.md) extend to the full rectangle $|\eta-\eta_{487}|\le1.337\,10^{-10},\ |\xi|\le6\,10^{-6}$, with the original eight physical slots in their .001 tube. The reference log metric, broad phase control and all four jumps of the smoothed short control are retained.

| From $5.45176731631273$ towards | South turn | North turn |
|---|---:|---:|
| Positive outward variation of $\log(k)/2$ | .948121 | .356782 |
| $\int\sup u_+$ | .174204 | .289498 |
| $\int\sup u_+ k_+$ | .055246 | .019928 |
| $\int\sup u c^2,\ \int\sup ukd^2$ | .226581, .218975 | .087813, .078987 |
| Real multiplier on both Riemann slopes | 10.601 | 2.226 |
| Complex multiplier on the causal strips | 20.660 | 2.887 |
| Divisor for a common curvature-angle width | 1.589 | 1.190 |

These are strict upper bounds. The outward clock integrand takes its pointwise supremum before time integration, so even the clock envelope is common to the rectangle. Near each true moving root the outward derivative of $k$ is negative throughout every cell whose lower $k$ endpoint crosses zero. The limiting slope price has no singular charge there. The unweighted reciprocal density on the terminal strip costs at most $1.276\|d_{\rm mid}\|+40.926\max\|L_{\pm,\rm mid}\|$ south, $1.0891\|d_{\rm mid}\|+4.876\max\|L_{\pm,\rm mid}\|$ north, by the drift equation. A final Cauchy estimate recovers its first angular derivative at the genuine end. At an actual zero of the three curvature rows, [orthogonal frame reconstruction](2026-12-10-e68bc6c3-R634-curvature-evolution-and-reconstruction-of-the-same-physical-scalar.md) gives the same physical scalar.

**Moving metric.** The [directed calculation](r508_physical_material_integral/r634_clock_variation_on_the_moving_metric_rectangle.mjs) applies the order-two [R549 amplitude time model](2026-12-07-e68bc6c3-R549-projected-finite-part.mjs) to the full stored analytic metric. Each cell encloses $u,k=u',k'$ and their three amplitude variations. The short pulse contributes at most $(.00342,1,24207.37)|\xi|$, with the last term only on its four translated transition intervals. This uses the actual smoothing mass bound and the two jumps of magnitude two. [Physical pulse input](2026-12-07-e68bc6c3-R549-expanded-smooth-x-column.md) · [Original clock and support](2026-12-08-e68bc6c3-R617-explicit-wave-clock.mjs)

There are 2212 closed cells on the south leg and 3089 on the north. On positive cells sum length times the positive outward $k'$ divided by twice the lower $k$. Both true root brackets are included. The reference R607 pulse amplitude is below $1.699863\,10^{-7}$, and its amplitude offset from R487 is below $8.449\,10^{-13}$. Thus $|\Delta\log w|<2.385\,10^{-10}$, $|\Delta u|<2.436\,10^{-8}$. The full field tube gives $|\Delta C|<.001000044,\ |\Delta M|<.001000019,\ |\Delta W|<.006478002$ by the same conformal subtraction as in the common-width estimate. That argument now uses the separate leg integrals in the table for all real and complex prices, allowing the complete R607 integrated Gauss error on each leg.

**A concrete first step.** Launch $y_\pm=s_{A,\pm}$ at the original physical middle circle. On each actual negative leg solve the first frozen-coefficient iterate in physical angle
$$
 (\partial_t+s_{A,\mp}\partial_\theta)y_\pm
 =-u(1+P_A)y_\pm+(u/2+k'/4k)(y_\pm-y_\mp),
 \qquad P_A=c_A^2-kd_A^2.
$$
Its two complete changes from the actual $s_{A,\pm}$ in real supremum are below **.00050339 south** and **.00020200 north**. In particular the single-step changes in $c$ and in $\sqrt{k}\,d$ satisfy those bounds all the way to the roots.

Indeed the residuals of $s_{A,\pm}$ are $f_c\pm\sqrt{k} f_d$, where
$$
 f_c=-uc_AF_A/C_A^2-(F_A/C_A)_\theta/C_A,\qquad
 f_d=-d_AF_A[u/C_A^2+p_A/(C_AW_A)].
$$
Their complete time integral of spatial supremum is below .00013064. Use the full [physical Gauss integrals](2026-12-08-e68bc6c3-R607-time-integrated-negative-gauss-residual.md), $3.121527\,10^{-8}$ on the real circle and $4.014875\,10^{-8}$ at physical width .0018. On that strip $|C_A|>.456$ by the [R609 state and comparison](../results/R609-analytic-characteristic-labels-at-the-explicit-physical-rotation-lock.md), whose physical width .002352 covers it. Apply Cauchy's formula directly to the quotient $F_A/C_A$, then divide by the real .385 floor. The remaining factors use $|p_A|<2.65,\ |M_A|<1.142,\ W_A>.630,\ \sqrt{k}\le4$ and the full physical reciprocal-density inventory. The two-sign row maximum on the response has outward integrated growth at most $U_S+A_S+V_S$ towards the south, $B_N+V_N$ towards the north, where $V$ is the positive clock variation. For instance in forward time the positive $u/2$ difference row cancels the diagonal $-u$, leaving at most $ukd_A^2+(k'/2k)_+$. Solve first on compact inner legs and pass to each limiting root. This first iterate concerns the two acoustic combinations. The two-ended Gauss equation, original grip, parameter and rotation conditions still govern the physical zero.
