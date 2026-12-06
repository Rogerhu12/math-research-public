# A hard geodesic fixes the forward shooting direction at finite metric tolerance and tightens both stadium-cap diameter tests

Let $W,H,P$ be three material points, in that order on a minimizing geodesic of a reference closed surface. Write $a=d_0(W,H)$ and $U=d_0(H,P)$. Assume the first segment remains an exact unit-speed geodesic of length $a$ on the new complete surface, with terminal forward unit vector $T$. Suppose both induced metrics lie between $(1-\epsilon)g$ and $(1+\epsilon)g$ for the same metric $g$. Set $\xi=\sqrt{(1-\epsilon)/(1+\epsilon)}$. All their intrinsic distances then compare by factors $\xi$ and $1/\xi$.

Assume the new embedded $C^2$ surface has reach at least $r$, and $a<\pi r$. The short hard segment is globally minimizing. The Gauss equation gives $K\ge -1/r^2$, since the two principal curvatures each have absolute value at most $1/r$. A minimizing geodesic from $H$ to $P$ has length $b\in[\xi U,U/\xi]$ and the third side has length $c=d(W,P)\ge\xi(a+U)$. Call $\delta$ the angle at $H$ between $T$ and the initial velocity of this minimizing geodesic.

Hyperbolic angle comparison and the cosine rule in curvature $-1/r^2$ give
$$
 \sin^2(\delta/2)\le
 \frac{\cosh((a+b)/r)-\cosh(c/r)}
 {2\sinh(a/r)\sinh(b/r)} .
$$
Indeed the angle between the backward hard tangent and the chosen geodesic is at least its hyperbolic comparison angle, and the actual angle is $\pi-\delta$. A collinear equality is included by continuity. This is a distance argument. It uses no derivative estimate on the metric error. A compact embedded surface of reach $\rho$ has injectivity radius at least $\pi\rho$; this also follows by the curvature upper bound and the fact that every closed unit-speed geodesic has length at least $2\pi\rho$ by total curvature. One can use any independently established minimizing reference triple and hard subsegment. For $C^2$ embeddings the curvature comparison follows as a length-space limit of $C^2$-convergent smooth approximations with $K\ge-1/r^2-o(1)$; lengths converge uniformly and the tangent cone is the ordinary tangent plane. The hard subarcs lie on known smooth patches up to their last point. Approximation may first retain a slightly shorter open hard arc, then take its endpoint to $H$. For the reflected reference meridians the local smoothing can retain both vertical reflection planes until the end of the product collar. [Aamari et al., Proposition A.1 and Proposition 2.3](https://doi.org/10.1214/19-EJS1551) · [Lang and Schroeder, hinge and angle comparison](https://arxiv.org/abs/1207.3668).

Along any such minimizing geodesic the spatial unit tangent rotates by at most $l/r$ over arclength $l$. Integration yields
$$
 |P-H-U T|\le4r[1-\cos(b/(2r))]+2b\sin(\delta/2)+|b-U|
 \quad (b<\pi r).
$$
A sharper direction-dependent price applies when $\angle(T,e)\le\alpha-\delta$ for a known world direction $e$ and $\alpha+b/r<\pi/2$. Writing $\Pi_e$ for orthogonal projection onto $e^\perp$,
$$
 |\Pi_e(P-H)|\le r[\cos\alpha-\cos(\alpha+b/r)],\qquad
 r[\sin(\alpha+b/r)-\sin\alpha]\le e\cdot(P-H)\le b .
$$

## Four true meridians on the stronger stadium

Take the original $.18$ reference with its real controlled return and the one-sided cut above $y=1.34$. On each of the four axial material stations $s=0,L/4,L/2,3L/4$ the reference meridian through $y=0,.30,1.34$ is a geodesic, since it is locally fixed by one of the two vertical reflections. The asymmetric cap begins with a product collar; its distant cut does not disturb these meridians. Their combined length is at most $.30+1.175<\pi\cdot.955$, hence is minimizing in the entire original closed reference. At phase $.95$ the hard planar-waist solution with the indicated material shift $\eta=.32$ still preserves the radial geodesics through $.30$. There is no symmetry assumption on the new unknown return above them. The two opposite $s=0,L/2$ marks have initial common return length $U\le1.175$. For the two opposite $s=L/4,3L/4$ marks it is $U\le1.04023$. In either case $U\ge1.04$, since the reference hard meridian of length $.30$ starts at height zero and the receiver has height $1.34$. The lower diameter certificate requires $r\ge.946345$ in the new completed surface. The hard-boundary normal curvature $|II(\partial_v,\partial_v)|<.795$ keeps $T$ within $.2385$ radians of the vertical, by integrating from the vertical waist tangent. Only this last direction estimate uses the **specified** planar hard input.

The initially short pair of hard endpoints at $y=.30$ has terminal separation greater than $8.332$, while the initially long pair has separation less than $3.139$. Each opposite pair has equal terminal height by the true half-turn of the hard band, even with the constant material shift. These are the bare hard-endpoint estimates used in the original two-diameter test. The physical label initially short is $s=0,L/2$. The semi-axes at the initial cap rim are $b=1+22/65$ and $A=1+22\prod_{j=1}^{32}(2j)/(2j+1)$.

Use $r=.946345$, $a=.30$ and $\epsilon=10^{-6}$. With $\xi_*=.999998999999<\xi$, the mean-value theorem bounds the numerator of the angle inequality by
$$
 \big[(a+1.175/\xi_*)-\xi_*(a+1.175)\big]\,
 \sinh((a+1.175/\xi_*)/r)/r.
$$
Bound the denominator from below at $b=\xi_*\cdot1.04$. The result is smaller than $\sin^2(.003)$, so $\delta<.006$. Set $\alpha=.2445$. The transverse displacement of each first-pair endpoint is less than $.838163$ and that of each second-pair endpoint less than $.705139$. The terminal heights of the second pair can differ by at most $.347266$: with equal reference length $U$, subtract the forward projection lower bound at $b=\xi_*U$ from the upper bound $U/\xi_*$; the resulting function increases with $U$. For the *same cap realization in the same placement* its terminal rim chords therefore obey
$$
 D_z>6.65567,\qquad D_x<4.563 .
$$
The first inequality follows by projecting onto the line of the first hard pair. Its direction is horizontal. For the second pair combine the horizontal bound $3.139+2(.705139)$ and the vertical bound in quadrature. Both bounds apply under finite metric tolerance to any closing return and receiving cap retaining these material points, even if that free region loses every reflection.

There is also a reciprocal direction test when a candidate supplies an isometric copy of the entire upper cap. Its initial vertical ruler continues **a further $.10$** into the receiver. Indeed the stadium core has $|x|\le A-.996<3.411$, $|z|\le b-.996<.343$. Through $y=1.44$ the second cylinder gauge is below $.991$, and the oblique gauge is below $.77$, leaving strict space outside both smoothing intervals. The full collar is unchanged there. Applying the same comparison from this end with $a=.10$ gives an angle less than $.0082$ between the connector's terminal tangent and the known cap ruler directed into the cap. A rigid placement of a computed cap may be tested against the forward and backward directions at all four marks together.

[Exact rational Taylor calculation for both cap chords](../scripts/r940_check_the_two_simultaneous_stadium_cap_chord_prices_by_rational_hinge_comparison.js) · [Upper cap whose intrinsic metric is held fixed](R940-a-one-sided-cut-breaks-the-intrinsic-stadium-cap-half-turn-without-sacrificing-the-whole-normal-tube.md) · [Initial-diameter certificate](R940-the-stronger-stadium-reference-has-an-entire-initial-diameter-between-9.4634552-and-9.4634604.md).
