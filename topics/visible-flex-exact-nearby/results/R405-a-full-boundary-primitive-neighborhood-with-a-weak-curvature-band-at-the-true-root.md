# R405. An explicit neighborhood of full boundary primitives with a weak circular-curvature enclosure on the zero-curvature root

Fix the cap metric and inward sign convention of [R399](R399-finite-amplitude-full-physical-mixed-curvature-chart-on-the-R395-disks.md). Let $Q_{48}$ be the exact trigonometric primitive of [R403](R403-a-certified-full-circular-curvature-row-on-a-finite-amplitude-strict-positive-cut.md), measured with the limiting root radius $a_*$. Let $Q$ be any smooth even $\pi$-periodic boundary primitive admitted by an existence box of R399 and write $\delta=Q-Q_{48}$. Suppose
$$
 \operatorname{osc}\delta\le.00004,\qquad
 \|\delta'\|_\infty\le.0022,\qquad \|\delta''\|_\infty\le.32. \tag{1}
$$
For all sufficiently small strict cuts $\epsilon>0$, prescribe the entire $Q$ on $y=\epsilon$. The disks of R399 have
$$
 P(\epsilon,\theta)-(.085-.62\epsilon)\ \le\
 a_\epsilon C_\epsilon(\theta)\ \le\
 P(\epsilon,\theta)+(.085-.62\epsilon) .                         \tag{2}
$$
The specified even trigonometric polynomial $P(0,\theta)$ is the first row of [the root constructor](../notes/2026-12-05-a95a6ced-positive-cap/root-design.mjs). Each selected binary coefficient is taken as an exact real. Its radial extension $P(y,\theta)$ is defined below. For the unique weak-* rim output of R399 this gives
$$
 P(0,\theta)-.085\ \le\ a_*C_Q(\theta)\ \le\ P(0,\theta)+.085
 \quad\text{for almost every }\theta .                           \tag{3}
$$
The limiting assertion (3) also holds for every $C^{1,1}$ primitive in the same R399 boxes satisfying (1) with the essential second-derivative norm. The proof covers arbitrary boundary frequencies in (1). The conclusions for the true negative waist trace depend on independently verifying (1) and its R399 existence box for that input. A classical root value at a given axis and equality with the negative circular-curvature row remain open.

## Hamilton--Jacobi comparison up to a simple root

Use inward arclength $y$, $b=a_y/a$, and set $\rho=.085-.62y$ on $[0,.08]$. For $s=-1,+1$ put $P_s=P+s\rho$ and
$$
 f(y,\theta,p)=\frac{a^2K+p^2/a^2}{P_s},\qquad H_y=f(y,\theta,H_\theta).
$$
All denominators $P_s$ are strictly positive in the interval computations. Start with $H(\epsilon,\theta)=Q(\theta)$. With $p=H_\theta$, $w=p_\theta$ and $D=\partial_y-f_p\partial_\theta$, the characteristic equations are $Dp=f_\theta$ and
$$
 Dw=f_{\theta\theta}+2f_{\theta p}w+f_{pp}w^2.
$$
Here the subscripts of $f$ are partial derivatives of its explicit three-variable formula. For $\epsilon>0$ one has $f>0$, and R399's exact signed residual is
$$
 F[H]=(P_s)_y-w/a^2-bf.                                        \tag{4}
$$
The upper potential uses $s=-1$ and $F>0$. The lower uses $s=+1$ and $F<0$.

Select the root trial independently of the unknown $H$. At each physical knot the constructor gives cosine coefficients $P,P_y,\bar q,\bar q_y$. Each nonconstant coefficient of $\bar q$ and each coefficient of $P$ uses cubic Hermite interpolation in physical $y$. At $y=0$ replace all nonconstant $\bar q$ coefficients by the corresponding exact coefficients of $Q_{48}$, setting the higher modes to zero. The mean derivative is $a$ times the separate Hermite cubic through the selected mean radial-curvature values and slopes. Fix its additive constant by $\bar q(0)=Q_{48}$. Write $p_0=\bar q_\theta$, $w_0=\bar q_{\theta\theta}$. The two defects at $p=p_0$ are
$$
 R_0=(p_0)_y-f_\theta-f_pw_0,\qquad
 R_1=(w_0)_y-f_p(w_0)_\theta-f_{\theta\theta}
                         -2f_{\theta p}w_0-f_{pp}w_0^2 .
$$

For clarity, the following are the scalar first-exit estimates used by the [continuous enclosure code](../notes/2026-12-05-a95a6ced-positive-cap/root-validate.cjs). On a closed radial-angular cell take trial error bounds $E_0,E_1$ on $|p-p_0|,|w-w_0|$. Write $T=|p_0|+E_0$, $J=2/(a^2P_s)$, $U=2T|(P_s)_\theta|/(a^2P_s^2)$ and $G=2(P_s)_\theta^2/P_s^3-(P_s)_{\theta\theta}/P_s^2$. Subtract the characteristic equations along the true $p$-characteristics. Taking absolute values gives speed bounds
$$
 \begin{aligned}
 d_0&=|R_0|+(U+J|w_0|)E_0,\\
 d_1&=|R_1|+[2U+J(2|w_0|+E_1)]E_1\\
    &\quad +[2T|G|/a^2+4|(P_s)_\theta w_0|/(a^2P_s^2)
                                      +J|(w_0)_\theta|]E_0 .
 \end{aligned}                                                     \tag{5}
$$
For example $\partial_p f_{\theta\theta}=2pG/a^2$, $\partial_p f_\theta=-2p(P_s)_\theta/(a^2P_s^2)$, and the difference of the two transport speeds costs $J|p-p_0|$. These identities account for all five coefficient bounds in (5). Also $|f(p)-f(p_0)|\le J T E_0$.

First start at $0$. Use initial error bounds $.0022000001,.3200000001$. If a cell has width $d$ and preceding endpoint errors $e_0,e_1$, enclose its interior by $E_0=e_0+.8d,\ E_1=e_1+18d$ with outward padding. The computed suprema in (5) satisfy $d_0<.8,\ d_1<18$. First exit therefore gives the full cell bounds and the next endpoint errors $e_i+d\,d_i$, using the supremum separately for each coefficient in (5). The bounded $w$ also ensures continued single-valued characteristics. Their angular-label derivative solves $j'=-(f_{p\theta}+f_{pp}w)j$, $j(0)=1$, and stays positive. At the physical Hermite knots apply the same argument consecutively; the required derivatives of the trial are continuous there.

To verify (4), substitute $w_0,f(p_0)$ and pay $E_1/a^2+|b|JTE_0$. To track the potential without differentiating the unknown boundary data further, integrate the resulting lower and upper bounds for $f(p_0)-\bar q_y\pm JTE_0$ at fixed $\theta$. Denote the integrated interval by $I_s(y)$. Thus $H_s-\bar q-\delta\in I_s(y)$. On the whole $[0,.08]$, the signed residuals obey $F[H_-]>.11101$ and $-F[H_+]>.16329$, where subscripts denote the sign in $P_s$.

## Joining both inequalities to the already certified interior

Use the two R403 strict-cut comparisons $\widehat q-f_c$ and $\widehat q+f_c$ with $(f_c)_y=aW$ on $[.02,.08]$, which lies inside the R403 verified annulus. No boundary condition for the current $Q$ is imposed on that previous strict cut. At the two overlap circles the nonconstant part of $\bar q-\widehat q$ lies respectively in $[-.000529222,.000320532]$ and $[-.000494099,.000284655]$. The change across them of the mean of $\bar q-\widehat q$ is between $-.000005913$ and $-.0000059124$, and $\int_{.02}^{.08}aW<.000057004$.

For the upper branches compare $H_-$ with $\widehat q+f_c$. The minimum of their difference on the second circle exceeds its maximum on the first by more than $.00048294$. For the lower branches compare $H_+$ with $\widehat q-f_c$: the minimum on the first exceeds the maximum on the second by more than $.00036077$. Indeed, for the upper gap the checker adds the lower ends of $I_-(.08)$ and of the nonconstant difference there, subtracts the two upper ends at $.02$, adds the signed mean gain, and subtracts the $aW$ gain and $\operatorname{osc}\delta$. The lower gap uses the reversed differences, subtracts the signed mean gain, and pays the same two costs. The two R403 interior comparison functions may each be shifted by a constant. The strict crossings permit their respective minimum and maximum with the present upper and lower branches. Thus both comparisons extend to the regular pole using the existing exact spherical-tail construction.

For a positive start $\epsilon\downarrow0$, the initial angular jet errors have respective bounds $.0022+O(\epsilon),.32+O(\epsilon)$ by the smooth fixed trial. They are below the strictly larger initial first-exit bounds for all sufficiently small $\epsilon$. Apply (5) from $\epsilon$ using the same positive majorants, including the initial partial cell. The bounds for $I_s$ change by $O(\epsilon)$ from the deleted interval, and the additive angular initial difference from $\delta$ is also $O(\epsilon)$ in sup norm. All constants depend on the fixed trial and the bounds (1). Hence the computed strict signs and overlap order persist. The scalar maximum principle on the actual disk gives $H_+\le q\le H_-$ near its rim. The three primitives agree on that rim. Inward differentiation and the identity $aC=(a^2K+Q_\theta^2/a^2)/q_y$ give (2) pointwise there. Testing (2) against each smooth nonnegative angular function and using R399's weak-* convergence gives (3).

For a $C^{1,1}$ primitive, smooth the whole $Q$ by an even angular approximate identity. R399's existence boxes are preserved by this positive convolution. Relative to the fixed $Q_{48}$, the three left sides of (1) are bounded by the corresponding right sides plus $o(1)$, since $Q_{48}$ itself converges in $C^2$ under convolution. The initial jet allowances strictly exceed $.0022,.32$, and the overlap computation pays $.000040000001$ for the oscillation. Thus sufficiently fine approximants obey the very same first-exit and crossing tests; one may reserve half the initial strict slack for small positive cuts. The weak-* continuity for uniform convergence of admissible primitives in R399 gives (3) for $Q$.

## Reproduction and arithmetic

Run the original R403 generator to obtain its strict trial, run the root generator for the new trial, then evaluate the root checker on those two inputs in the order shown.

```sh
node design.mjs strict.json
node root-design.mjs root.json
node root-validate.cjs root.json strict.json
```

The new checker imports the pinned R403 fixed-point metric enclosure, exact dyadic coefficient conversion and trigonometric table. It splits the first root Hermite intervals into 32 pieces and inserts both overlap boundaries, giving 307 closed pieces through $.08$. In each piece, exact interval polynomial translation bounds each Fourier coefficient on the full radial range. On each of 1024 angular subintervals of the reflection quadrant it evaluates the midpoint trigonometric series at a table node, adds the absolute first derivative times the angular half-width and bounds the second derivative remainder by its full coefficient sum. The two end intervals use the same half-width. An accumulated coefficient-radius allowance covers the whole radial cell. Trig errors below $10^{-14}$, dot products of length at most 97, and coefficient magnitude sums are covered by the explicit $10^{-10}(1+\mathrm{norm}(1+192\,\mathrm{rad}))$ padding. Each binary interval arithmetic operation extends each endpoint by $2\cdot10^{-13}(1+\max|\mathrm{endpoint}|)$. Positive scalar bounds in (5) use additional $5\cdot10^{-12}(1+|\mathrm{value}|)$ padding. These bounds cover roundoff in the at most 20 elementary operations between paddings. No denominator with nonpositive interval lower endpoint is divided into. The overlap mean and weight gains use the pinned R403 polynomial integration and split all participating physical knots. The R403 angular test bounds the nonconstant differences at both complete circles.

The R403 interior trial SHA256 is `7ea2f27e7605b028157959ae4af681cb9d3bd441ca9d82204880fe4f673c6ccf`. The new selected root trial SHA256 is `35709a7df95843338835daf7d0d955d3fa29eb726b8887f0393cc73c371296bc`. Both are required inputs to the verifier.

Native Node.js v24.22.3 reproduced both trial files and the complete 307-piece checker with exit 0. The root generator SHA256 is `b195afda0404b6d9a095fa460754a9b6d6a68ca4d3f1e02eedd96a544aacfb34`. The root checker SHA256 is `afd75d4bd99c6ed2c43b0f1195f73ac004ee44c282dee934768242f7be6f48a0`. Its full stdout SHA256 is `53929fbb1b87510373cb5de1bbd5f917937dd719993543e43082e60efeae0e3d`.
