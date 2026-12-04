# A common convex translation window couples every hard meridian budget to the witnessed diameter

**Proved.** Fix two oriented hard pieces on a closed embedded $C^2$ surface. The upper piece is allowed a translation $a$ in a prescribed affine family and has a fixed spatial orientation. Suppose the reach is at least one tenth of the diameter. Write $r=D/10$ and assume an available upper bound $r\le r_1$, for example from a nonzero known principal curvature on a fixed hard patch. Let $U_{ij}$ be an upper bound on the intrinsic distance of a marked pair for every claimed realization. If a fixed reference metric is allowed relative error $\epsilon$, one admissible $U_{ij}$ is $\sqrt{1+\epsilon}$ times the length of any explicit reference path for that pair.

For a unit direction $w$, set $\alpha_i=\arcsin|w\cdot N_i|$ and $\alpha_j=\arcsin|w\cdot N_j|$. For either endpoint take $b_i=\min(\alpha_i,U_{ij}/(2r_1))$ and define
$$c_i=b_i-\sin\alpha_i+\sin(\alpha_i-b_i).$$
Every completion obeys
$$
w\cdot(Y_j+a-X_i)+r(c_i+c_j)\le U_{ij}. \tag{1}
$$
When $U_{ij}\ge\pi r_1$ both coefficients are $\alpha-\sin\alpha$. For any pair $P,Q$ on any of the retained hard pieces, including reflected copies, add
$$ |P(a)-Q(a)|\le10r. \tag{2} $$
Component positions need only be affine in $a$. A reflection of a translated cap is allowed. Constraints (1) and (2), together with $0\le r\le r_1$, form a convex outer approximation of the feasible translations and tube radii. Disjointness certified for a finite selection excludes every proposed translation in that family for the specified metric comparison. Feasibility leaves the untested paths, surface and normal tube open.

To prove (1), let $\ell\le U_{ij}$ be the actual shortest distance on the complete surface and take a unit-speed minimizing geodesic. Reach bounds its ambient curvature by $1/r$. The initial unit tangent is at angular distance at least $\alpha_i$ from $w$, so its projection at arclength $t$ is at most $\cos[(\alpha_i-t/r)_+]$. Measure the second half backward from the other endpoint using the forward tangent there. The same estimate holds with $\alpha_j$. Both cosine bounds are nonnegative. Each integral on $[0,\ell/2]$ can therefore be increased to $[0,U_{ij}/2]$. The first $r b_i$ of this larger interval costs at least
$$ r\int_0^{b_i}[1-\cos(\alpha_i-v)]\,dv=r c_i $$
of projected displacement. Summing gives (1), including when the actual geodesic is shorter than $\pi r$. Completeness matters because the minimizing geodesic is allowed to run through either hard piece. Equation (2) follows directly from the diameter of the entire image. Variations of the unknown interior shape leave all these constraints valid.

There is a finite certificate for disjointness using only linear combinations. Replace any selected norm constraint in (2) by $v\cdot(P(a)-Q(a))\le10r$ with $|v|\le1$. A nonnegative combination of these directional inequalities, the chosen instances of (1), and affine bounds on $a,r$ is contradictory when the variable part cancels and the resulting constant is strictly positive on the left after subtracting the right. In interval arithmetic a small remaining variable coefficient can be charged against the original bounded parameter box. This proves disjointness of the original convex window as well. A finite list of centers or numerical failure of a primal optimizer supplies no such certificate.

The true hard cap translation in [the earlier wide phase comparison](../results/R938-a-translated-nonround-cap-clears-the-full-hard-phase-comparison-at-an-earlier-wide-shoulder.md) was paid there by its full norm. Equation (1) retains its signed projection for every tested direction and couples it to the same diameter variable. This article establishes the general necessary test. It does not report a separating certificate for either translated wide cap.
