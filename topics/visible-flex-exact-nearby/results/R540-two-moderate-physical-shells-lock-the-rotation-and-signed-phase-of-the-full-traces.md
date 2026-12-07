# Two moderate physical shells fix both phases of the complete threefold traces

For each of the two certified scalar quintics $q_m$ of R536, $m=3,7$, there is a metric and trial scalar for which the physical return has rotation number $\alpha_{1693}$ **and** the signed finite-part coefficient has exactly its R515 value $b_*$. Both statements refer to the complete physical angular traces. A first-order complete-foot comparison sharpens the enclosures of the two separately selected points.

| Scalar trial | First shell $|x|$ | Second shell $|y|$ |
|---|---:|---:|
| $m=3$ | $6.316261\,10^{-8}$ | $4.802485\,10^{-7}$ |
| $m=7$ | $6.179434\,10^{-8}$ | $4.668478\,10^{-7}$ |

The nonconstant angular coefficient, the remaining wave operator, and the full nonlinear Gauss residual of each new trial require their own estimates. The shell transitions have conformal-time width $1/2048$. This width alone gives no cutoff for a bound on the complete wave operator.

## The two physical families

Keep the complete physical state and metric of R497, including its original nonzero amplitude and radial metric parameters. Use the scalar component $q_m$ of the R536 quintic and the same fixed R528 dyadic cosine polynomial $a_m(\theta)$. The additional meridional, southern, and auxiliary parameters are zero. Write $R$ for the northern turning time, put $t=R-\tau$ and set
\[
 v=v_b+q_m+\Gamma a_m,\qquad w=w_b e^\Gamma,\quad u=u_b+\Gamma_\tau,\quad k=k_b-\Gamma_{\tau\tau},
 \qquad \Gamma=x d_1+y d_2.
\]
Take $h=1/64$, $\ell=7/32$, $e=1/32$, $a_1=1/16$, $a_2=1/4$, $d_i=h^2\psi_i(t/h)$. The unsmoothed second derivative of $\psi_i$ takes the values $+1,-1,+1$ on adjacent intervals of lengths $\ell,2\ell,\ell$ starting at $a_i$. Convolve it with the probability density supported on $[0,e]$ obtained by rescaling $\exp(4-1/[s(1-s)])$ on $0<s<1$. Take both primitives to vanish to the left. The zeroth and first moments of the step function vanish, so both primitives have compact support. The union lies in $1/1024\le t\le37/2048$. On the whole parameter rectangle
\[
                  |x|\le 2\,10^{-6},\qquad |y|\le 10^{-5}
\]
the metric and field have exactly the R536 germs at both turning circles, and the same two Dirichlet traces and genuine filled caps as $v_b+q_m$. Both original roots remain simple. Indeed the entire support is in one pure quadratic curvature chart with $-k_b=t(\kappa_1-\kappa_2t)>.0021$ there, whereas $|k-k_b|\le .000012$. In the displayed lower bound one can use strict concavity and the two endpoints.

[Original trial, physical conventions and cap domains](R536-two-nonlinear-physically-locked-trials-with-complete-projected-weak-error-bounds.md) · [Original signed coefficient and the finite comparison at $x=y=0$](../notes/2026-12-07-e68bc6c3-R538-finite-broad-signed-phase.md)

## The signed derivatives and the physical shooting derivatives

The entries enclose derivatives throughout the rectangle, for either quintic. The last column applies to **every entering angle**. Here $f$ is the positive foot in the material angle and $Q_N$ is evaluated at its actual outgoing point. This common positive multiplier cancels in eliminating the first column.

| Direction | $\partial_i b$ | $Q_N(f)\partial_i f$ |
|---|---:|---:|
| $d_1$ | $(10004.86008,23722.80136)$ | $(.00517308525,.00678948008)$ |
| $d_2$ | $(83.43528,1021.53421)$ | $(.00144162564,.00262130078)$ |

For the signed integral write $q=-k$, $C=B_{\theta\theta},M=B_{s\theta},X=B_{ss}$, $P=v_\tau$, $W=2v-(P^2+v_\theta^2)/w^2$, $Q=-wC/\sqrt W$, and $\Delta=XC-M^2$. Set $g=-u+2P\Delta/(WC)$ and $L=(\log W)_\theta$. The integrand, averaged in physical angle and divided by $3\pi$, is
\[
 {Qq_t^2\over32q^{5/2}}-{Qgq_t\over8q^{3/2}}+
 {Qg^2/8-3w^3\Delta/(2W^{3/2})\over\sqrt q}
 -\left({w\over2\sqrt W}+{L^2\over8Q}\right)\sqrt q .
\]
Only a compact subinterval of the negative band varies. No turning-time or finite-part subtraction varies with either parameter. On the closed support the exact original $q=\kappa_1t-\kappa_2t^2$ and $q_t=\kappa_1-2\kappa_2t$. The checked window contains the actual starting times and smoothing supports in all three frozen Hermite charts. It lies to the right of the earlier compact metric column. The two root constants, $u_N,w_N$, and the scalar time-polynomial integration use the R497, R498 and R515 enclosures. For each parameter the program differentiates this complete integrand, including the actual $d_i a_m$ field contribution to $W,C,M,X$, and the log-metric changes. The endpoint subtractions already enter the comparison of $b(v_b+q_m,g_b)$ with $b_*$.

For the foot differentiate its physical speed $c=(-P_{\rm opt}+\sqrt{-k})/Q$ along each full characteristic. With $F=\Delta-k W/w^2$ and $A_0=uX/C+FP/(CW)$ the exact response is
\[
 Q_N(f)\partial_i f=\int e^{\int_\tau^R A_0}
 \left[\frac{d_i''}{2\sqrt q}+
 \frac w{\sqrt W}\left(\dot M-\frac MC\dot C\right)
 +\sqrt q\left(-d_i-\dot C/C+\frac{\dot W}{2W}\right)\right]d\tau .
\]
Primes on $d_i$ here are material time derivatives. The dotted fields are full derivatives for the pair $(d_i a_m,d_i)$. The largest absolute value of $A_0$ on the support union and the remainder up to the true root is below $.030364$.

Both integrations use 512 closed angle cells. The price for the first direction uses 730 closed radial leaves and the second uses 722. Every scalar clock break and translated step corner is included. For the term $q_t$ the derivative of the smoothed step is the common translated four-atom expression with weights $(1,-2,2,-1)$ in inward time. Partition the smoothing coordinate into 64 closed cells, enclose the four signed terms together, and integrate against the same normalized nonnegative density. The values of a translated step itself are bounded by its exact values $-1,0,1$ or their convex hull when a jump meets a cell. The positive and negative integrals in the foot formula retain their signs before applying the exponential enclosure. The remainder includes the scalar part and all metric and $W$ terms. Angular averages include $1/(dy/d(3\theta))$ because the angular cells are uniform in the Möbius variable $y$. Grid sums and reciprocal square roots use outward balls. The state reader verifies the SHA256 hashes of both original physical jet files.

[Complete numerical enclosure](../notes/2026-12-07-e68bc6c3-R540-moderate-shell-prices.json) · [Replay program](../notes/r508_physical_material_integral/moderate_shell_lock.py) · [Profile evaluator](../notes/r508_physical_material_integral/moderate_profiles.py)

## Simultaneous selection

The complete finite-part comparison at $x=y=0$ costs $|b-b_*|<.00014134$. On both $x$ edges the opposite signs of $b-b_*$ persist for every admissible $y$, since $10004.86(2\,10^{-6})>.00014134+1021.54\,10^{-5}$. The map is continuously differentiable by differentiation under the compact integral. Strict positivity of $\partial_x b$ gives a unique $x(y)$ throughout the closed $y$ interval, with
\[
 |x(0)|<1.412714\,10^{-8},\qquad x'(y)=-b_y/b_x.
\]
On this curve the complete foot derivative at each fixed input has
\[
 Q_N(f)\frac{df}{dy}>.00144162-.00678949\,\frac{1021.54}{10004.86}>.00074838 .
\]
The unchanged R536 northern trace bounds give $.69023238<Q_N(f)<1.154693$ and hence $df/dy>.00064812$. At $y=0$ the change of the whole foot from moving $x=0$ to $x(0)$ costs at most $1.390\,10^{-10}$. The original deviations of the two feet at $(0,0)$ from the R516 truly locked positive foot are bounded by $2.787072\,10^{-9}$ and $4.681640\,10^{-9}$. The endpoint displacements in opposite directions, respectively $.00064812(4.515\,10^{-6})$ and $.00064812(7.439\,10^{-6})$, strictly exceed these two bounds after adding $1.390\,10^{-10}$.

Thus the positive foot at opposite endpoints strictly brackets the genuinely locked foot pointwise. Reflection determines the negative foot on this same family. The complete two-foot lifts preserve the strict ordering of R505/R536, with the appropriate reversal if the opposite return convention is used. Continuity of rotation number yields the original irrational value at an interior point. Strict monotonic order separates irrational levels here by the circle-map comparison in R505. The displayed bounds on the corresponding $x$ follow by integrating $|x'|<1021.54/10004.86$. At those two selected points, $|\Gamma|<9.62\,10^{-11}$, $|\Gamma_\tau|<2.82\,10^{-8}$, $|\Gamma_{\tau\tau}|<8.23\,10^{-6}$, and $|\delta k|/w^2<3.30\,10^{-6}$.

[Order and true two-foot comparison](R505-a-uniform-one-foot-twist-and-robust-physical-phase-shooting.md) · [The original exact irrational lock](R516-two-analytic-angular-labels-and-the-differential-at-the-actual-physical-lock.md)

[Complete all-angle strong and weak error with both genuine caps](../notes/2026-12-07-e68bc6c3-R540-complete-material-residual.md)

[Sharper true-lock enclosures and projected residuals from the first variation of the physical foot](../notes/2026-12-07-e68bc6c3-R540-first-order-physical-foot.md)
