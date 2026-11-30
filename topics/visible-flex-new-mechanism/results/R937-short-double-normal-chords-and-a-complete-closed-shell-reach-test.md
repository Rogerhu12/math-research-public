# R937. Short double-normal chords and a whole-shell reach test

Let $X$ be a regular $C^2$ immersion of a compact surface without boundary into Euclidean three-space, with all the joins identified as part of that surface. Take $r>0$. After excluding coincidences of distinct material points, suppose the absolute principal curvatures everywhere are at most $1/r$. Then the image has reach at least $r$ if and only if every nonzero chord of length strictly less than $2r$ has a nonzero tangential projection at one of its ends. The condition concerns true surface tangents, at both ends of the chord. Equality at length $2r$ is allowed. Points which represent the same identified seam or pole are one material point.

To see sufficiency, denote a chord by $d=X(q)-X(p)$, and where its signed projection is positive put $R(p,q)=|d|^2/(2n_p\cdot d)$. Both choices of unit normal are tested. A violation of a tangent ball gives some $R<r$. A minimizing sequence for this signed quotient with limit strictly below $r$ cannot converge to the diagonal. Indeed in a local regular $C^2$ graph at $p$, Taylor's formula and $|\mathrm{II}|_{\rm op}\le1/r$ give $2|n_p\cdot d|\le(1/r+o(1))|d|^2$ uniformly as the material points coalesce. Compactness and injectivity then give a distinct minimizing pair and a locally chosen normal with $n_p\cdot d>0$. Write $\rho=R(p,q)$ there. Differentiate $|d|^2-2\rho n_p\cdot d$ while holding $\rho$ fixed. Tangent variations at $p$ yield
$$
 (I-\rho S_p)d_{T_p}=0,
$$
where $S=-dn$ is the shape operator. Its spectrum gives invertibility for $\rho<r$, so $d$ is parallel to $n_p$ and $d=2\rho n_p$. Tangent variations at $q$ yield $(d-\rho n_p)\perp T_q$. Thus the nonzero chord is normal at both ends and has length $2\rho<2r$. Conversely a double-normal chord shorter than $2r$ puts its far endpoint strictly inside one of the two radius-$r$ tangent balls at its source. The two-sided tangent ball characterization of reach for a closed embedded regular surface gives the assertion. The argument can equally be conducted on the compact unit normal double cover.

A domain of pairs can be discarded from this double-normal search using a rigorous upper bound $U$ on material path length in the **actual induced metric**. If $U<\pi r$, take an intrinsic unit-speed minimizing geodesic of length $L\le U$ joining the pair. Its ambient acceleration has magnitude at most $1/r$. Its unit tangents therefore obey $T(0)\cdot T(s)\ge\cos(s/r)$, and
$$
 T(0)\cdot d\ \ge\ r\sin(L/r)>0 .
$$
Only the minimizing geodesic is used in this integral. A separate explicit material path of length at most $U$ suffices to supply the bound. For $L=\pi r$, projection on the midpoint tangent gives $|d|\ge2r$. More generally, for a proven uniform curvature bound $0<K\le1/r$, the same test removes pairs with
$$
 U <[2\pi-2\arcsin(Kr)]/K .
$$
For $L<\pi/K$ use the initial tangent. On $\pi/K\le L <[2\pi-2\arcsin(Kr)]/K$, the midpoint tangent gives $|d|\ge2\sin(KL/2)/K\ge2r$. For this last integration every tangent is at arclength distance at most $\pi/K$ from the midpoint. Compact regular $C^2$ surfaces supply the required minimizer and its $C^2$ ambient geodesic through the first variation, as in R577.

On a product of material cells away from identified points it is enough to establish one of the following alternatives throughout the product. The squared chord length can be bounded below by $4r^2$. One of the two source or two target tangent dot products with the chord can exclude zero. Or an actual path upper bound can give the intrinsic short-pair condition above, with a separate global curvature bound. Normals and the ratio $R$ need not be interval-divided on the product. A lower bound on chord length or a nonzero tangential dot product also excludes a distinct-label coincidence. A pair box certified by the short-path test excludes such a coincidence under the same curvature hypothesis by the tangent or midpoint bounds. A single-material-chart diagonal is treated as a known equality. Reflection, the two full marked caps, their joins and any time-dependent mixed pairs remain part of a whole-family claim. A certificate over just the moving annulus, a subset of its curvature cells, or selected tests gives only the stated partial coverage.

This is a way to apply the focal-curvature and double-normal characterization to a verified closed-shell calculation. It does not assert any numeric reach for a particular accepted iterate.
