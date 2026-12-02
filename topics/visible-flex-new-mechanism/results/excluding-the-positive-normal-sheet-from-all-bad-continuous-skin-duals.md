# Only the negative interior normal sheet can produce a low-gradient zero

Consider the continuous half-shrink skin with all marked generators \(c=P-rn\) of the validated closed Frenet ribbon and the twelve auxiliary sites with their directed cap reductions. Let \(w_i=2q_i^2\); all \(q_i\le r\). At each true label, \(c+2rn=P+rn\) is in the closed power cell of \(c\). This says precisely
\[
 |c+2rn-z|^2-2q_z^2\ge |2rn|^2-2r^2
\]
and follows for the other original labels from the full two-label rolling proof and for all twelve additional sites from the directed continuum caps. The original condition \(r\|\mathrm{II}_P\|_{\mathrm{op}}<1\) was checked in the successful pair calculation. Consequently the map \(c=P-rn\) is a regular \(C^1\) immersion everywhere on the material ribbon, with tangent plane \(n^\perp\).

Take an interior original label that is a power minimizer at \(a\). The weight of all original labels is constant, so differentiating in the two open label directions gives \(a-c\perp dc\), hence \(a=c\pm t n\). At \(0\le\theta(a)\le 2\rho^2<2r^2\) one has \(t=\sqrt{2r^2+\theta(a)}<2r\). For \(a=c+tn\), the power difference of a competitor \((z,2q_z^2)\) and \(c\) is affine along the whole segment \([c,c+2rn]\). At \(c\) it is
\[
                          |z-c|^2+2(r^2-q_z^2).
\]
This is strictly positive except at an identical center and weight. At \(c+2rn\) it is nonnegative by the earlier full contact results. At the stated strict interior point every nonidentical competitor has positive difference, even without a uniform gap as \(z\to c\). Thus the active convex hull is the singleton center, and \(|a-c|^2-2\theta(a)=2r^2-\theta(a)>0\). It cannot yield a low-gradient zero of the whole level.

In a contradiction argument about such a zero, every possible active center from the interior of the ribbon therefore belongs to
\[
             a=c-t n,\qquad \sqrt{2r^2}\le t\le\sqrt{2r^2+2\rho^2}.          \tag{1}
\]
This is an exclusion of one **sign** for continuum interior labels using the completed rolling certificate. It gives no comparable sign restriction on the two genuine boundary curves or on the twelve auxiliary sites.

At a boundary label \((s,\pm w)\), differentiation of the original power gives
\[
 (a-c)\cdot c_s=0,\qquad
 (a-c)\cdot c_u\le0\quad(u=-w),\qquad
 (a-c)\cdot c_u\ge0\quad(u=+w).
\]
The two edges are enumerated as their own one-dimensional panels. The two-dimensional panels cover the open interior, using their ordinary outward-rounded closed boxes as enclosures. An edge point that fails the interior test remains represented by its separate edge segment.

For a full true panel with spacings \(d_s,d_u\), every normal lies within \(e_n+((1+C_{ss})d_s+d_u)/2\) of one rounded corner normal. Indeed \(|n_s|\le\sqrt{1+K^2}\le1+C_{ss}\), \(|n_u|\le1\), and a corner can be selected within half a step in each coordinate. The constant \(C_{ss}\) here is the input's fixed positive analytical bound \(K\sqrt{1+w^2}+w+rN_{ss}\), rounded upwards. Hulls of those corner boxes and the existing center boxes therefore enclose the complete negative normal image in (1) by outward interval products with the positive interval of \(t\). Three exact interval products also check \((a-c)\times n=0\), and a fourth checks the sign \((a-c)\cdot n<0\). If the lattice upper power target was rounded upwards it must still be strictly below \(2r^2\), as the code verifies.

For each edge segment its same-edge center difference quotient in \(s\) has Euclidean derivative error at most \(C_{ss}d_s/2+2e_c/d_s\) at every point of that segment. The maximum mean distance between an endpoint-domain position and a uniformly chosen position in an interval is \(d_s/2\). For the edge's true \(u\) derivative take the oriented inward adjacent-grid secant at each longitudinal endpoint, always with numerator oriented in the increasing \(u\) direction. Choose the nearer longitudinal endpoint. With \(d\) the fine transverse step, the bound is
\[
           C_{uu}d/2+C_{su}d_s/2+2e_c/d,\qquad C_{su}=1+r(C_{ss}+w).
\]
This uses \(P_{su}=B'=-N\) and \(|n_{su}|=|\kappa(N+uT)/d_0^3-uB/d_0^3|\le K+w\), \(d_0=\sqrt{1+u^2}\). The Cartesian hulls of the two derivative proposals with these outward errors contain the true tangent directions. Exact interval dot products with \(a-c\) can eliminate only panels violating one of the required signs.

All regular nearest-site witnesses remain available to bound \(\theta\) from above, including any site excluded as a potential **bad active** site. In the low-gradient contradiction, every actual active center must occur among the retained candidates, so the previous variance and separation proofs still apply. The input wrapper verifies that the successful pair return addresses the identical true core/specification and radius, and obtains all twelve cap weights afresh from the same directed support return. This refinement resumes the archived dual boxes with their existing target and corrected generator family.
