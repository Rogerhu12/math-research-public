# The area-preserving parallel torus of greatest rolling radius

For a closed oriented embedded $C^2$ torus $Y$, let $U,V>0$ be its outward and inward cut radii. Positive signed distance points outwards. Let $A$ be the area and $h=A^{-1}\int H\,dA$, where the shape operator is $-dN$. Fix any desired area $A_*>0$. Among all regular parallels $Y+dN$, $-V<d<U$, followed by the positive dilation giving area $A_*$, the greatest two-sided reach is
$$
 R_{\max}=\sqrt{A_*/A}\;\frac{U+V}{2\sqrt{1-h(U-V)}}.
$$
It is attained uniquely at $d=(U-V)/2$. Both directed cut radii are finite on an embedded torus. The bounded interior has finite inradius. The torus cannot bound a convex body, so its exterior also has a cut at finite distance (a closed set in Euclidean space having unique nearest point everywhere is convex). Equivalently, a nonconvex boundary admits a chord strictly on the outward side of a supporting tangent plane at a point, yielding a finite outward Federer quotient.

## Parallel cut radii

Write $D$ for signed distance to $Y$. For $-V<d<U$, signed distance to its $d$-level surface is $D-d$ on the whole ambient space. The 1-Lipschitz property gives the lower absolute-distance bound. For the reverse inequality, take a nearest foot on the original surface. When $d$ lies between $0$ and $D(x)$, the corresponding point on that nearest segment has signed distance $d$. When the segment must continue away from the surface up to $d$, its extension is valid up to $d$ by the directional cut-radius assumption. For a point on the other side, join through its original nearest foot and continue on the same straight normal. This also proves the assertion at multiple-foot points. The positive and negative sides are given by $D>d$ and $D<d$.

Consequently the closure of the set where signed distance fails to have a unique gradient is the same ambient set for both surfaces. Its signed coordinates are translated by $-d$. The directed cut radii become $U-d,V+d$. This accounts for distant second feet as well as focal limits.

The two principal multipliers $1-dk_i$ are positive throughout this interval. Gauss–Bonnet gives the area $A(1-2hd)$. Positivity up to either end implies $-1/(2V)\le h\le1/(2U)$. After the required dilation the reach is
$$
 \sqrt{A_*/A}\,\min(U-d,V+d)/\sqrt{1-2hd}.
$$
Up to the positive common denominator $(1-2hd)^{3/2}$, the derivatives of the $V+d$ and $U-d$ branches are $1+h(V-d)$ and $-1+h(U+d)$. The first is positive on $(-V,U)$ and the second is negative there by the preceding bounds on $h$. The branches cross once. This proves the formula without using a local curvature estimate in place of global reach.

## A whole movie and its original material chart

On a compact $C^2$-continuous embedded movie, the two reciprocal cut radii are maxima of the corresponding positive and negative Federer chord quotients, with their directional normal curvatures on the diagonal. The blown-up pair space is compact and the two signed functions are continuous. Hence $U,V$ and the midpoint are continuous for a torus. With fixed target reach $r$, the admissible values of $d$ at area $A_*$ form a closed interval around the maximizing midpoint whenever $R_{\max}\ge r$. An imposed initial $d=0$ must itself satisfy the initial radius condition. Restricting $d$ to a closed subinterval of $(-V,U)$ simply clips the maximizing midpoint to that subinterval.

If a parametrized movie already has a $C^2$ unit normal as a map of its material labels, a regular parallel retains this additional regularity. The two maps become $(Y+dN,N)$. A $C^3$ ambient diffeomorphism $\Psi$ sends them to $(\Psi(Y),D\Psi(Y)^{-T}N/|D\Psi(Y)^{-T}N|)$ when it preserves orientation. Both material maps remain $C^2$. Thus any finite succession of regular parallel surfaces and such ambient changes admits the original material labels and their two spatial derivatives. A $C^2$ material diffeomorphism preserves this statement. The endpoint-moving Bour construction begins with a $C^3$ or smoother immersion and uses these operations. An arbitrary $C^2$ parametrization need not have a $C^2$ normal.

## A previous physical obstruction even with a free positive scale

The [independent exact focal witness](R940-a-single-exact-terminal-focal-point-excludes-the-undilated-compact-parallel-body-at-its-true-diameter.md) applies to a specific area-normalized compact parallel endpoint. Its area is exactly its initial area by its physical definition. If these *two endpoint images* are retained up to arbitrary independent positive similarities of scales $s_0,s_1$, thickness at the terminal time requires $s_1/s_0>q=1.000016444023$. Any common metric with relative tolerance $\epsilon$ requires $s_1^2/s_0^2\le (1+\epsilon)/(1-\epsilon)$ by integration of both area forms. Therefore
$$
 \epsilon>(q^2-1)/(q^2+1)>0.0000164438877.
$$
This excludes 1 ppm for these two similarity classes under every material registration and every intervening movie. A change of parallel offset or a true Cartesian change of either endpoint may alter the conclusion. In particular the later seven endpoint-moving fields have different terminal geometry.
