# R937. A joint radial spectral fit with a prescribed meridian clock and an intrinsic curvature bound

Fix the physical annulus, its chosen material registration $(t,\theta)$ including both marked hard collars, and a positive radial speed $m(t)$. Fix the origin of $s(t)=\int m(t)\,dt$. No spatial control or coordinate map changes in the following subproblem. R892 gives the general common-matrix test on a single material latitude. Here one pair of radial functions must serve all latitudes, the entire hard traces, and a curvature constraint.

Write $u(s)>0$, $v(s)$, and
$$
P(t)=\begin{pmatrix}m(t)&0\\v(s(t))&u(s(t))\end{pmatrix},\qquad
g=P^\mathsf{T}P .
$$
Thus $u=D$ and $v=Dc$ in the material convention $m^2dt^2+D^2(d\theta+c\,dt)^2$. Let $H(t,\theta)$ be any prescribed positive first fundamental form in these same coordinates. For fixed $0\le\eta<1$ its complete relative Gram constraints are equivalent to
$$
\|P H^{-1/2}\|_{\rm op}\le(1-\eta)^{-1/2},\qquad
\left\| H^{1/2}\begin{pmatrix}u&0\\-v&m\end{pmatrix}\right\|_{\rm op}
                 \le \sqrt{1+\eta}\,m u.                                      \tag{1}
$$
Indeed $(1-\eta)P^\mathsf{T}P\preceq H$ gives the first inequality by congruence. The other order $H\preceq(1+\eta)P^\mathsf{T}P$ is equivalent to $\|H^{1/2}P^{-1}\|_{\rm op}\le\sqrt{1+\eta}$. Multiply by the positive determinant $mu$ to obtain the second. Every matrix and both bounds in (1) are affine in $u,v$ at this point. Each operator-norm inequality $\|B\|_{\rm op}\le d$ is the convex condition $\left(\begin{smallmatrix}dI&B\\ B^\mathsf{T}&dI\end{smallmatrix}\right)\succeq0$. All directions of the two-component material tangent are included.

Use the $s$ coordinate for the radial representation. A local primitive of $v/(mu)$ in $s$ removes the twist from the expression for intrinsic curvature, giving $K_g=-u''(s)/u(s)$. Its two-sided bound $|K_g|\le K_0$ is exactly the pair of affine inequalities $K_0u\pm u''\ge0$. This change of angle for the curvature formula leaves both original hard angular registrations in (1). In particular their relative angle cannot be altered using an unrecorded integration constant.

One may choose independent piecewise Bernstein polynomials for $u,v$ on the free interval. Equalities in their values and first two derivatives at each break give joint $C^2$ traces. At a prescribed cylindrical hard collar the corresponding $u$ is constant, and at a flat circular collar $u$ is affine in outward arclength. Prescribe these functions and the actual twist on the complete hard intervals, or adjoin the free polynomials at their ends with the required full radial jets. A positive uniform lower bound for $u$ and both inequalities $K_0u\pm u''\ge0$ are sufficient throughout a polynomial interval if their degree-elevated Bernstein coefficients are nonnegative (strictly positive for a strict bound). Subdivision improves this sufficient test. Conditions (1) at any given material points, the endpoint and seam equalities, and these complete radial curvature conditions form one convex feasibility problem at fixed $m,\eta$. The true interval form is obtained by requiring (1) at every material point. If the folded-disk normal-area inequality applies on a chosen positive-curvature subinterval, its one-sided bound on $u'$ is affine as well. Prescribing its sign region requires $-u''>0$ there and the remaining hypotheses of that result.

An approximate fit uses measured $H$ and tests (1) again on independent material samples. A design comparison may try several separately specified clocks; the feasible sets above concern one clock at a time. If a new material is selected, the full clock, both radial functions, hard collars, registration and parameter range must be fixed before its subsequent refinement. A finite common fit does not supply a spatial isometric realization or a reach bound. The necessary curvature condition for an exact realization of reach at least $r$ is $|K_g|\le r^{-2}$ by the Gauss equation. Zeroth-order near-equality of the Gram tensors alone gives no such transfer of curvature.
