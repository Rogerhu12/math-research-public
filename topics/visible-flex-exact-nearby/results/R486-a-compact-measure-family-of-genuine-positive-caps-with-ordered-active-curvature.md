# R486. An infinite-dimensional compact family of genuine positive disks with ordered curvature controls on the full threshold collar

Fix the actual [interior pulse](../notes/2026-12-06-e68bc6c3-matching-interior-volume/amplitude.json) at $t=7/16$, $s=1/4$ of [R422](R422-two-pulse-positive-metrics-with-common-whole-cap-budgets.md), with the complete frozen $Q_*$ of [R407](R407-complete-frozen-negative-mixed-curvature-attained-by-a-genuine-positive-cap.md). There is a compact injectively parametrized family of genuine positive disks indexed by **every** positive Borel measure on $I=[.002,.170]$ of mass at most $.002$. The entire family has the same root metric germ, the same regular spherical polar region, common full-shape bound $7.27$ and meridian length below $1.658139$. Its actual circular traces form a compact set in the uniform norm. Increasing the control measure increases the intrinsic coefficient $\kappa=a^4K$ on the common active collar of [R481](R481-a-positive-scalar-threshold-identity-for-the-complete-frozen-seam.md). A uniform lower estimate for the direct change of the one-level integral expression appears below. The level field also changes when the true disk changes.

## Metric definition and compactness

In the coordinate $z=\int_0^y a^{-2}$ take the base $h=1/a$. Then $dy=h^{-2}dz$, $g=h^{-4}dz^2+h^{-2}d\theta^2$, $h'=-a_y$, $K=h^3h''$, and $\kappa=h''/h$. Let $\chi=1$ for $z\le.185$ and $\chi=0$ for $z\ge.310$. In between it is the degree-nine Bernstein polynomial with coefficients $1,1,1,1,1,0,0,0,0,0$ at $t=(z-.185)/.125$. Its range is $[0,1]$ and it matches the constant branches through four derivatives. Fix any nonnegative even smooth unit-mass convolution kernel $\rho$ supported in $[-10^{-12},10^{-12}]$. For $\mu\ge0$, $\mu(I)\le.002$, set
$$
 F_r(z)=\rho*[(z-r)_+^3\chi(z)],\qquad
 h_\mu(z)=h(z)+\int_I F_r(z)\,d\mu(r),\qquad
 g_\mu=h_\mu^{-4}dz^2+h_\mu^{-2}d\theta^2.                            \tag{1}
$$
The convolution acts in $z$. All metrics agree on neighborhoods of both endpoints in the common chart; the geodesic arclength of the modified cap can differ by an additive shift on its common outer region. Since $F_r\ge0$, $h_\mu\ge h>0$, $a_\mu\le a<1.31$ and the meridian length does not increase.

Weak-* convergence of measures in this mass ball implies uniform convergence of each derivative of the integrated functions in (1). Indeed $(z,r)\mapsto\partial_z^kF_r(z)$ is continuous on a common compact support for every $k$, and a finite uniform net of the corresponding continuous functions of $r$ gives the uniform $z$ assertion. Thus this weak-* compact ball yields compact smooth metrics in the fixed disk chart, including its common polar chart. The parametrization is injective. Before $z=.185-10^{-12}$ the fourth distributional derivative of the added profile is $6\rho*\mu$; its support there lies in $I+[-10^{-12},10^{-12}]$. Equality of two such profiles gives equality of the full compactly supported convolutions. Integrating their equality against successive powers of $z$ and using $\int\rho=1$ recovers all moments of the measures recursively. Polynomials approximate continuous functions on $I$, proving equality of the measures. In the rotational meridian gauge $z$ is fixed by the metric and root. In particular arbitrarily many distinct support points give independent metric parameters within the one mass budget.

## Entire-family certificate in physical arclength

The [integer verifier](../notes/2026-12-06-e68bc6c3-matching-ordered-controls/metric.mjs) reads the R427 physical meridian integrator at blob **4653e66a7d2533a50bc3036c5fdaf2fa12f7feca**. The base amplitude lies in $[3.2235272012,3.2235272034]$ by the strict previous regular-pole energy enclosure. On all 6000 base-arclength cells of $[0,.72]$, it uses that entire amplitude interval and the R427 closed boxes $a_w,v_w,K,K_y,K_{yy}$. An observer after the original first-exit check bounds $dz$ by $\Delta y/a_w^2$. The modified support is entirely within that grid because $z(.72)\ge.72/1.31^2>.31+10^{-12}$.

Evaluate the first four derivatives of the truncated cubic times the cutoff on the entire cell, every $r\in I$, and a convolution translation of size up to $10^{-12}$. Successive derivative coefficients of the cutoff are the successive degree times adjacent Bernstein differences divided by $.125$. De Casteljau evaluation on the clamped interval, with the constant branches included across endpoints, bounds all ordinary terms of the product rule. For the fourth derivative only, the onset also contributes the nonnegative measure $6\delta_r\chi(r)$ before convolution. The program omits this term to obtain a lower bound for $h_\mu''''$; it uses this one-sided bound only with the negative sign of the cofactor formula below. Derivatives of orders zero through three are bounded two-sidedly. An interval for each integrand times $[0,.002]$ contains its integral against **every** measure under consideration. Distinct extrema of the integrands need not occur at the same $r$.

Writing $a,v,K$ for the base, its first four $z$ derivatives of $h$ are
$$
 -v,\quad a^3K,\quad 3a^4vK+a^5K_y,\quad
 12a^5v^2K-3a^7K^2+8a^6vK_y+a^7K_{yy}.
$$
For $H=h_\mu$ the exact expressions tested on the modified region are
$$
 K_\mu=H^3H'',\qquad
 4K_\mu-\frac{\Delta_{g_\mu}K_\mu}{K_\mu}
 =H^3H''-9H^2(H')^2-\frac{7H^3H'H'''+H^4H''''}{H''}.
$$
Indeed $\partial_{y_\mu}=H^2\partial_z$, $b_\mu=-HH'$ and $\Delta_{g_\mu}K=H^4K_{zz}+H^3H'K_z$. The [outward receipt](../notes/2026-12-06-e68bc6c3-matching-ordered-controls/receipt.json) covers 3808 possibly modified base cells, verifies $H''>0$, $K_\mu>.0052731909879$, and gives the cofactor upper bound $52.67915225544$. On the complementary regions the original R422 positivity and strict cofactor upper $52.783402$ apply. The pole and the simple $K_y(0)=2$ germ are the original ones.

The R399 upper-barrier system of R422 is integrated over the first 1750 cells ending at base $y=.21$, in the **new** physical variable $Y=y_\mu$, with
$$
 dY=(1+(H-h)/h)^{-2}dy,\quad a_\mu=1/H,\quad v_\mu=-H',\quad
 \tau'=1/(a_\mu^2p),\quad
 p'=.02+1.07/[a_\mu^2(1-2.14\tau)]
    +v_\mu(a_\mu^2 K_\mu+.237^2/a_\mu^2)/(a_\mu p).
$$
The initial values are $(0,.20)$ for $(\tau,p)$. Enclosing $p,\tau$ on each whole physical cell by their previous values plus $[0,30\Delta Y]$, $[0,5\Delta Y]$ verifies the same bounds on their rates. Every cell has $a_\mu>1$ and $0<v_\mu<1$. At the terminal circle,
$$
 .20999921475110<Y\le.21,\quad \tau<.390586725,\qquad
 I_{\rm upper}-I_{\rm rot}>.27460034712,\quad
 I_{\rm rot}-I_{\rm lower}>.35936241706 .
$$
The two signed integrands are $a_\mu^2K_\mu(1/p-1/\sqrt{1-v_\mu^2})$ and $a_\mu^2K_\mu(1/\sqrt{1-v_\mu^2}-1/(4-2Y))$. Both gains exceed the whole frozen input oscillation $.217$. The lower clock is bounded by $.21/(4-.42)$, and the lower pressure $4-2Y$ has its strict R399 sign since $Q_*''\ge-1.16$, $a_\mu>1$ and $b_\mu>0$. The upper clock stays below $1/2.14$. The positive-cut comparison therefore persists uniformly on small cuts by its strictly separated interface values, the common root germ, and compact coefficients. The boundary pressure lies between the barriers giving trace $<3.8$ on small cuts. The R367 interior maximum test gives trace at most $\sqrt{52.783402}<7.27$. R399 continuation and uniqueness and the R413 classical root argument apply to every measure's genuine disk with this same $Q_*$. With the common root collar and uniform bounds, the R413 compactness and uniqueness argument gives uniform convergence of circular traces for weak-* convergent parameters (as in the compactness step of R415). The original negative geometry and the R395 conditional whole-image assembly estimates thus keep their meridian length and shape budgets. An actual complete circular match is still required for this assembly.

## An ordered control directly seen by the full level expression

Let $U_\mu(x,\theta)=z(y_\mu)$ be the true inverse level of the new disk, extended by zero below the same boundary graph. The R481 rotational comparison localizes every threshold $x\le M$ before $v_\mu=.403$. Throughout $z\le.184$ the cutoff in (1) is identically one throughout the convolution, so $F_r'\ge0$ there. In particular at the base's first $v=.403$ circle, where $z<.184$, $v_\mu=-H'\le v=.403$. The strict curvature makes $v_\mu$ decrease, so all new active levels are again in $z<.184$.

On this interval the base has $\kappa_0\le1.31^4(4.23)$. Since $F_r''\le6(.184+10^{-12})$, all new $\kappa_\mu=H''/H$ are below $12.47$. Also $h_\mu<1.03$ there: on the base, $y\le1.31^2(.184)<.5$ and R471 gives $a>.972$. The added $h$ is at most $.002(.184+10^{-12})^3$. For $\mu_2\ge\mu_1$ one therefore has
$$
 \kappa_{\mu_2}-\kappa_{\mu_1}
 =\frac{\int (F_r''-\kappa_{\mu_1}F_r)\,d(\mu_2-\mu_1)}{h_{\mu_2}}
 \ \ge\ 5.4\int (z-r-10^{-12})_+\,d(\mu_2-\mu_1).                 \tag{1a}
$$
Indeed $6w-\kappa_{\mu_1}w^3\ge[6-12.47(.184+10^{-12})^2]w$ at every positive convolved argument. This order is only required on the active collar; the compensating cutoff returns every metric to its regular common outer region.

For the concrete endpoints $\mu_1=0$, $\mu_2=.002\,\delta_{.002}$, put $D(z)=\int_0^z(\kappa_{\mu_2}-\kappa_{\mu_1})$. Then $D(z)\ge.0054(z-.002-10^{-12})_+^2$. At the true top level of every disk in (1),
$$
 U_\mu(M,\theta)\ge (M-Q(\theta))/(7.27\cdot1.31^3),\qquad
 M>.2153334255,\quad Q(\theta)\le.235228\theta .
$$
This is the integral of $q_z=a_\mu^3 A\le1.31^3(7.27)$ from the true rim. Hence for $0\le\theta\le.77$,
$$
 D(U_\mu(M,\theta)) \ge .0054\left[\frac{.236}{16.35}(.77-\theta)\right]^2.
$$
Apply (5) of the [one-level comparison](../notes/2026-12-06-e68bc6c3-matching-level-source/proof.md). At the first axis, keeping any one of these genuine fields fixed, the measured direct increment
$\mathcal F(U_\mu,\kappa_{\mu_2})-\mathcal F(U_\mu,\kappa_{\mu_1})$
at $x=M$ exceeds $3.2958\cdot10^{-8}$, from integrating the last bound against $\theta\,d\theta$. Its further positive angular integral exceeds $6.5136\cdot10^{-10}$ by integrating against $\theta^3d\theta/6$. These are bounds for the specified finite intrinsic control with the state held fixed. The physical output uses its own $U_{\mu_i}$ at each endpoint. No sign, inverse bound or full zero for this remaining state variation is supplied by (1a) or by compactness.


## What becomes of the apparent one-level Volterra diagonal

For the genuine response the [interior stress calculation](../notes/2026-12-06-e68bc6c3-matching-ordered-controls/state-kernel.md) shows that the kernel in the **location** $r$ of a radial control is smooth on compact strict interior bands, including after the intrinsic-control mollifier tends to a point at the fixed zero-measure base. In contrast the direct variation at fixed $U$, observed at any $\theta_0$ for which $r_0=U(M,\theta_0)\in(.002,.0073)$, starts as $(r_0-r)_+^4/(4h(r_0)|U_\theta(M,\theta_0)|^2)$. The genuine state term cancels this fourth-order corner. More quantitatively the true single-level first variation on $f(r)\cos(Nr)$ is $O_{j,f}(N^{-j})$ in the whole angular supremum norm for every $j$, at a fixed admissible base and smooth compact density $f$. No finite-order negative Sobolev norm of that density admits a uniform inverse bound from this measurement. This still allows the possibility of attaining one particular target in the compact image.

The [two-resolution sampling](../notes/2026-12-06-e68bc6c3-matching-ordered-controls/design.md) separately recomputes the nonlinear Gauss return on actual selected R486 control profiles. Its finite changes are numerical diagnostics; they do not measure the unknown full-return error rigorously.

## A joined full-threshold estimate at the genuine base

At the zero measure both signed physical characteristics and the complete annular and polar comparisons now join with surpluses exceeding $2.08749\cdot10^{-6}$. The [full observation and 432 threshold boxes](../notes/2026-12-06-e68bc6c3-matching-interior-volume/joined.md) give $\sup_{0\le x\le M}|V_g(x)-V_*(x)|\le .000002582773$ for the true frozen input on this fixed disk. This is the two-sided scalar threshold difference in R481, with the entire high tail and interpolation charged. The mass ball still has to attain zero for exact matching.

## Signed controls on every root scale

The [near-root construction](../notes/2026-12-06-e68bc6c3-matching-ordered-controls/root-scales.md) adds a full independent signed compact cube on dyadic physical rings of radii $r_j=2^{-j}/1024$ to this measure family. It retains every root jet, the original polar geometry, physical length and true shape bound $7.27$. Both actual primitive gains lose less than $.000020$. On a single chosen ring $[r,2r]$, any positive radial metric agreeing through three derivatives at the endpoints and using the same R367 sufficient intrinsic budget has $\|a-a_0\|_\infty<.81r^4$. The explicit allowable two-sided displacements reach $10^{-6}r^4$ on each individually selected scale. The simultaneous cube includes its stated rapid factor for uniform smoothness. A true inverse still requires angular response estimates for those coefficients.

On the fixed zero-measure exterior the [full nonlinear twentieth-frequency comparison](../notes/2026-12-06-e68bc6c3-matching-ordered-controls/root-head.md) covers every smooth positive near-root metric agreeing through three jets at the ends of all these rings and paying the stated intrinsic budget, including the signed cube. The genuine frequency-20 discrepancy remains $<-.0001440$ throughout that class. Changes of the exterior metric are still available in the broader matching problem.
