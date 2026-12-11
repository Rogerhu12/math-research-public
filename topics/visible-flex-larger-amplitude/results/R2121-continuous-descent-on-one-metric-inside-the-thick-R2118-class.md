# R2121. Continuous descent on one metric inside the thick R2118 class

**Proved.** Starting at R2118 we give a sequence of whole spatially $C^2$ films, each using exactly its original initial metric $g$ as target on the original domain and time interval. At each phase any finite number of the steps below preserves embedding, reach above $.1D_0$, both displacement thresholds and the one ppm requirement. A fixed sampled $L^p$ objective strictly decreases at each phase where its gradient in the chosen trial space is nonzero. There is no assertion that the ultimate error vanishes.

## A displacement estimate for the entire normal tube

Write $P$ for any single original phase, $a$ for its induced metric, $R=.3308$ for the R2118 reach bound, and $r=.33069$. The following suffice for $F=P+V$:
$$
  \sup|V|\le .00009,\qquad \sup\|dV\|_{a,\rm op}\le .005,\qquad
  \max|\kappa_i(F)|\le 3.0239 .
$$
Indeed $F$ is immersive. For two labels write $\ell$ for their intrinsic distance under $P$. When their original chord $c<2R$, one has
$$
 \ell\le 2R\arcsin(c/(2R)).
$$
For completeness the two normal balls at each point imply that the ambient distance $f$ to the second point has tangential gradient at least $\sqrt{1-f^2/(4R^2)}$ where $0<f<2R$. Follow its unit downhill field. The length bound follows by integration, with compactness giving the endpoint.

If $\ell>\pi r/1.005$, the new chord has length greater than $2r$, since
$$
 R\sin\left(\frac{\pi r}{2R\cdot1.005}\right)-.00009>r.
$$
For instance the angle differs from $\pi/2$ by less than .0084. Otherwise the new intrinsic distance is $L\le\pi r$. Follow a unit speed minimizing geodesic of the induced metric between the labels. Its ambient tangent $T(s)$ turns at rate at most $1/r$, since $3.0239r<1$. This uses only $C^2$ immersion regularity. In a local chart the energy equation for a minimizer first gives absolutely continuous momentum and then continuous acceleration.

For the new chord $d$, put $\alpha=L/(2r)$. Projection onto $T(L/2)$ gives $|d|\ge 2r\sin\alpha$. For any unit $u$ perpendicular to $T(0)$, projection onto
$\sin\alpha\,T(0)-\cos\alpha\,u$ gives at least
$\int_0^L\sin(\alpha-s/r)\,ds=0$, because the comparison angle never exceeds $\pi$. Thus $d$ lies in the cone of half-angle $\alpha$ about $T(0)$. In particular
$$
 |N(0)\cdot d|\le |d|\sin\alpha\le |d|^2/(2r).
$$
Both cases preclude coincident images and give the normal-ball inequality at every label. A point within distance $r$ cannot have two closest points, by expanding the two squared distances. This proves reach at least $r$.

The initial position will remain fixed. Thus $D_0<3.3068$ gives $r>.1D_0$. Changing each later phase by at most .00009 costs at most that much in either quotient comparison to the initial phase. The R2118 lower bounds .6649 and .0666 suffice.

## A continuous metric correction

Use the same finite spatial trial space at every phase of one step, for example R2113. At each sample let $B$ be the rows of $dF$ in a $g$-orthonormal frame, $Z=BB^T-I$. Use the objective
$$
 \sum_i \bigl(\eta^2+|Z_i|_{\rm F}^2\bigr)^{p/2},\qquad p\ge2,\quad\eta>0.
$$
Its derivative with respect to position is computed in the fixed frame. Let $U$ be the Gauss–Newton correction for linearized residuals, with squared weights $(\eta^2+|Z_i|_{\rm F}^2)^{p/2-1}$ and any continuous positive definite quadratic regularization of the update. The coefficients of $U$ vary continuously in $t$. Put $D=dU$, $L=BD^T+DB^T$, $Q=DD^T$ at each point.

For $0\le b\le1$ minimize the following sum, with all norms Frobenius:
$$
 \sum_i \Big[\eta^2+|Z_i+bL_i|^2
       +2b^2|Q_i|(|Z_i|+b|L_i|)+b^4|Q_i|^2\Big]^{p/2}.
$$
Each term is convex. This majorizes the actual objective at $F+bU$, agreeing through first order at zero. When $U\ne0$, the derivative there is strictly negative by the positive definite normal equations, and the sum is strictly convex. The positive minimizer depends continuously on the data. At $U=0$ any bounded multiplier gives the same continuous update $bU$.

## Keep the estimates in force for every real time

Use initially $F=P$. Inductively maintain strict slack for the three geometric bounds above using Frobenius norm for the first derivative. For a proposed step impose the following extra upper limits. Divide .995 by the maximum over the surface of each of
$$
 \frac{|U|}{.00009-|F-P|},\qquad
 \frac{|dU|_{a,\rm F}}{.005-|d(F-P)|_{a,\rm F}},\qquad
 \frac{|\nabla^h dU|_{\rm F}+2K|dU|_{h,\rm F}}{K-\max_i|\kappa_i(F)|},
 \quad K=3.0239 ,
$$
where $h$ is the current induced metric. Zero ratios give no restriction. For the last bound take an $h$-unit tangent and project the covariant Hessian of $F+bU$ on the new normal. Its modulus is at most $\max_i|\kappa_i(F)|+b|\nabla^h dU|_{\rm F}$. Divide by the squared new tangent length, at least $1-2b|dU|_{h,\rm F}$. This proves the claimed curvature control. All three clipped limits vary continuously and remain positive.

At step $j\ge1$ also limit $b$ to the interval containing zero on which
$$
 \max_{M}\bigl(\|Z+bL\|_{\rm op}+b^2\|Q\|_{\rm op}\bigr)
 \le 10^{-6}(1-10^{-5}2^{-j}).
$$
The left side is convex and continuous. The original bound .99999 ppm and the increasing thresholds give strict slack at zero. Hence the upper endpoint, clipped to 1, is positive and continuous, by convexity and compactness. The true spectral error obeys this bound.

Take the minimum of these limits and the scalar minimizer. Every positive shortening still decreases the majorant from its value at zero. At time zero $Z$ vanishes and $U=0$. Induction now gives strong spatial $C^2$ continuity in time, the same initial position, and all the asserted properties. This definition uses exact spatial maxima. Finite sampling of those limits needs a separate verification. Neither strict descent nor the ability to choose successively richer trial spaces gives a rate towards zero.