# R505. A pointwise twist and a robust physical phase parameter on the full final threefold band

Use the final R487 metric and scalar identified by the SHA-256 state *27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203* and time *86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8*. In the following $C$ is an additive constant in the scalar, distinct from either physical metric parameter and from the Kazdan–Warner border. Increasing material angle is chosen to make the signed square-root term in the positive-foot speed positive. Denote its lift from the southern to the northern turning circle by $f_C$. For every material angle,
$$
 .2219977 < \partial_C f_C(\theta)<11.224
 \qquad\text{in physical radians per unit scalar constant.}             \tag{1}
$$
For the convention $c=-(P+m)/Q$, the physical derivative lies between $-11.224$ and $-.2219977$. The two lifts are interchanged by $f(x)\mapsto-f(-x)$, which negates the signed rotation target. In particular, the negative $\alpha_{1693}$ in the frozen-label implementation is preserved by using its original lift and reversing the endpoint signs in the shooting test below. All defect thresholds and all absolute parameter-change estimates are unaffected.

The lower bound in normalized angle $x=3\theta$ is $.6659933$. This applies to all $|C|\le10^{-8}$ and the true real scalar-jet/metric neighborhood of radius $10^{-5}$ in R501, with the two physical metric parameters inside the R487 certified two-turn window $|\eta|\le10^{-5}$, $|\lambda|\le.000103$. All estimates allow nonzero Gauss residuals. The derivative in (1) holds the selected metric and the nonconstant scalar fixed.

An irrational target in the rotation range of a real parameter interval is attained at exactly one parameter. Its displacement under changes of the complete physical one-foot function obeys the Lipschitz estimate below. No prior conjugacy and no small-divisor inversion are needed for this real assertion.

## The constant column along an individual ray

Write
$$
 W=2v-\frac{v_\tau^2+v_\theta^2}{w^2},\quad
 B=\operatorname{Hess}_g v-g,\quad F=\det_g B-KW,\quad k=Kw^2=-u_\tau .
$$
The components of $B$ below are in the orthonormal material frame. Put $Q=-wB_{\theta\theta}/\sqrt W$, $P=-wB_{s\theta}/\sqrt W$, $S=-wB_{ss}/\sqrt W$, $m=\sqrt{-k}$. Then the positive speed is $c_+=(-P+m)/Q$. Since the scalar shift adds $2C$ to $W$ and leaves all Hessian components fixed, $\partial_C c_+=m/(QW)$. For the characteristic map $f_t$ from the lower turn and $J_t=\partial_\theta f_t>0$, differentiating the flow gives
$$
 \partial_C f_C(\theta)
   =\int_{t_-}^{t_+}\frac{J_{t_+}}{J_t}\frac{m(t)}{Q(t)W(t)}\,dt .
$$
All coefficients in the integral are evaluated along this same characteristic. The trace of $J_t$ at each end is regular: the simple root only introduces a bounded angular velocity with an integrable radial square-root derivative, and its location is independent of $C$.

The exact [off-equation physical optical flux identity](../notes/2026-12-06-e68bc6c3-R487-low-schur-first-order-optical-return.md) also yields
$$
 \frac{d}{dt}\log(QJ_t)=A_0,\qquad
 A_0=u\,\frac{B_{ss}}{B_{\theta\theta}}+
            \frac{Fv_\tau}{B_{\theta\theta}W}.
$$
Indeed $\partial_\tau Q-\partial_\theta P-uS=-wFv_\tau/W^{3/2}$ with this chosen inward normalization, and $\partial_\theta(Qc_+)=-\partial_\theta P$. Dividing by $Q$ gives the claimed formula. Substitution eliminates the source point's $Q$ exactly:
$$
 \partial_C f_C(\theta)=\frac1{Q(t_+,f_C(\theta))}
 \int_{t_-}^{t_+}\frac{m(t)}{W(t,f_t(\theta))}
   \exp\!\left(\int_t^{t_+} A_0(\sigma,f_\sigma(\theta))\,d\sigma\right) dt .
 \tag{2}
$$
This is a signed, strictly positive column for every initial angle. An average of the full two-leg return would not by itself furnish (1).

## Continuous physical prices

The [source](../notes/2026-12-06-e68bc6c3-amplitude-uniform-physical-one-foot-twist.mjs) uses the same dyadic polar clock, support-metric ladder and 848-node physical quintic as [R503](R503-the-physical-border-vanishes-at-every-complete-augmented-root-in-the-final-neighborhood.md), and the first-jet transfers already detailed there. The two genuine roots and their slopes come from the [final Q160 enclosures](../notes/2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json) and the [complete optical row](../notes/2026-12-06-e68bc6c3-R487-low-schur-first-order-optical-return.md). On the central metric band $w_b<1.722$, so $\|\delta k\|\le1.722^2 10^{-5}<.0000301$. The old slopes are below $-20.08$ and above $2.23$ in the two $.0004$ neighborhoods. At distance $.0002$ on either side, these slopes give opposite signs even after the allowed change of $k$. There are exactly two zeros in the stated two-parameter domain by the [two-control certificate](../notes/2026-12-06-e68bc6c3-amplitude-two-control-conformal-turning-certificate.mjs). All true integration intervals are therefore contained in the span of the two reported windows. From the true base action $>.64694512646$ and $|\sqrt{a_+}-\sqrt{b_+}|\le\sqrt{|a-b|}$,
$$
 \int_{t_-}^{t_+}m(t)\,dt>.64694512646-1.561(.005487)>.63837991 .
$$
This estimate compares the positive parts over a common interval containing both pairs of roots. The action is also less than $1.561\sqrt{9.551}$, since $|k_b|<9.543$.

Here are the coefficient transfers used at a perturbed scalar. At the final reference $W_b>.63157593$, $|B_{ss}|<8.152$, $|B_{s\theta}|<1.141$, $-7.525<B_{\theta\theta}<-.38823$. At the new test point use
$$
 W\in[.63144,4.42428],\quad
 B_{\theta\theta}\in[-7.526,-.3879],\quad |F|<.0023,\quad
 |u-u_*|<.00008 .
$$
The first bound follows from the first jets and $W\le2v$ on the real circle. For the remaining ones use the exact [raw joint update](../notes/2026-12-06-e68bc6c3-amplitude-raw-gauss-newton-update.md). In its notation each diagonal of $T_1+T_2$ is bounded by $4.51104\epsilon$ and the mixed component by $1.51202\epsilon$. Thus $e^{-2\gamma}(B+T_1+T_2)$ differs from $B$ by less than $.000209$ on both diagonal entries. Adding [R494](R494-complete-geometry-transfer-to-the-final-phase-corrected-threefold-scalar.md)'s $.014748$ Hessian transfer and the clock allowance bounds the diagonal errors from the actual 848-reference entries by $.0151$. The determinant change before metric scaling costs at most $(8.152+7.525)d+2(1.141)a+d^2+a^2$ with $d=4.51104\epsilon$, $a=1.51202\epsilon$. In the potential term the change including its conformal rescaling has size at most $9.582b+\epsilon(7.002+b)$, where $b=6.04602\epsilon+2(2.21212+\epsilon)(e^{2\epsilon}-1)$. Add the base residual $1.885\cdot10^{-9}+19.164|C|$ and multiply by $e^{4\epsilon}$; the result is $<.002240$. These prices hold on the entire band, with both metric controls and the actual new $F$. Finally $|u-u_*|<.000061757+1.722\epsilon$.

The [interval receipt](../notes/2026-12-06-e68bc6c3-amplitude-uniform-physical-one-foot-twist-receipt.json) covers 369 whole or boundary radial panels and 32 closed angles in the fundamental sector. It forms the Bernstein controls of $\bar v,\bar v_\tau,\bar v_{\tau\tau}$ and their physical angle derivatives, evaluating the first 32 angular harmonics with full trigonometric interval bounds. Every remaining coefficient through 128 is added with its complete derivative factor. It encloses $A_0$ on each full angular and radial panel. Descending signed interval summation gives all suffix integrals; at an unknown endpoint include zero in the time-width interval, and inside the current panel hull its contribution with zero. The interval result over the entire band is
$$
 -.385036<\int_t^{t_+}A_0<.015657,\qquad
 .40154638<\frac{\exp(\int_t^{t_+}A_0)}{W}<1.605751,\qquad
 .69023289<Q(t_+)<1.15469246 .
$$
Multiplication by the actual action and division by the terminal $Q$ prove (1). No full orbit has been approximated in this bound.

## Unique shooting and its $C^0$ stability

Use period $2\pi$ in $x=3\theta$ and the corresponding lifted output. Let $f$ be a positive foot and $f_-(x)=-f(-x)$ its other foot. The return on the upper circle is $f\circ f_-^{-1}$; the lower-circle return is conjugate to it. Choose these lifts throughout. If $g\ge f+d$ with $d>0$ pointwise, then $g_-\le f_--d$, hence $g_-^{-1}\ge f_-^{-1}$ and $g\circ g_-^{-1}\ge f\circ f_-^{-1}+d$. The rotation displacement is a continuous nondecreasing function of such lifts.

For clarity, strict order is enough for strict increase at an irrational displacement $\rho$ even without any conjugacy estimate. Suppose $G\ge F+\delta$ for the two ordered return lifts. For any integer $q\ge1$, $G^q\ge F^q+\delta$. The extrema of $F^q(x)-x$ bracket $q\rho(F)$ by iteration, and continuity gives a point attaining $q\rho(F)$. For irrational $\rho(F)/(2\pi)$ choose integers $q>0,p$ with $0<2\pi p-q\rho(F)<\delta$. At the selected point $G^q(x)>x+2\pi p$. Monotonicity and equivariance under this **integer** number of turns imply $G^{nq}(x)>x+2\pi np$ for every $n\ge1$. Therefore $\rho(G)\ge 2\pi p/q>\rho(F)$. This proves uniqueness for every bracketed irrational target.

For two physical families with the same allowed parameter interval and lower twist $d_*=.6659933$ in normalized angles, suppose $\|f^{(1)}_C-f^{(2)}_C\|_\infty\le h$ on that interval. If family 1 reaches the irrational target at $C_1$, and $C_1\pm h/d_*$ both lie in the interval, the feet of family 2 at these endpoints bracket the family 1 foot at $C_1$ pointwise. Continuity gives a root of family 2, uniqueness follows from (1), and $|C_2-C_1|\le h/d_*$. Only the comparison at $C_1$ is actually needed, because (1) applies along family 2. This is a finite perturbation result, not a differentiation of the rotation number on a rational plateau.

A direct first test uses any actual odd increasing output lift $H$ with $\inf H'\ge b>0$. Put $s=\pi\alpha$, $E(x)=[H(f_{C_0}(x))+H(f_{C_0}(-x))]/2-s$. If the entire real defect is bounded by $e$ and the two parameters $C_0\pm e/(b d_*)$ are admissible, an exact $C$ for the target $\alpha$ lies in that interval. Indeed at the two endpoints the complete even defects have opposite weak signs at every $x$. In the $H$ coordinate the return displacement equals $2s+2E$ at $H(f_-(x))$, so the signs give a true rotation bracket. With $b=.848$ and a full available $10^{-8}$ on each side of the test parameter, a rigorously enclosed real defect $<5.64\cdot10^{-9}$ suffices. This last defect has to be measured on the same physical foot. A sampled fit supplies no such premise.

Once effective analytic labels are available, the local differentiated formula takes an especially simple form. At an exact target write $H(f(x))=T(x)+s$ for the genuine odd degree-one input and output labels. Differentiating a smooth parameter path gives the even compatibility condition, after averaging in $T$,
$$
 0=\left\langle H'(f)\big(\dot f+\partial_C f\,\dot C\big)T'\right\rangle_x .
$$
Indeed the infinitesimal input relabeling is odd, and the average of $\dot H\circ H^{-1}$ vanishes by oddness and translation invariance. The denominator is at least $d_*\langle H'(f)T'\rangle_x$. Thus $|\dot C|\le\|\dot f\|_\infty/d_*$ for normalized angles, agreeing with the finite argument. This calculation neither prescribes the field variation nor suppresses the resulting constant-column contributions to the PDE and both actual cap mean responses. Existence of a complete augmented root, effective analytic conjugacy and invertibility of the full mixed operator remain separate.
