# How a sweeping end of a cylindrical turn restricts the transverse curvature series

There is a higher-order obstruction than the [flat ruling bound](./R940-a-flat-physical-continuation-stops-before-two-prescribed-ruling-families-can-intersect.md). It applies even to metrics that try to become negatively curved immediately outside the strip. The hypotheses concern the **unknown extension** in addition to the given two-jets. They do not follow from the general $C^2$ problem.

Use geodesic material coordinates $(u,v)$ on the free side of a straight seam $v=0$, so
$$
 g=J(u,v)^2du^2+dv^2,\qquad J(u,0)=1,\qquad J_v(u,0)=0 .
$$
Assume $J$ smooth up to the edge from this side. Use the same metric in all phases. Suppose for every $u_0$ in an open interval $I$ there is a phase where the portion just to the left of $u_0$ is a true cylindrical turn and the portion just to its right is flat. This means that on the seam in a left neighborhood, in the orthonormal coordinates there, the second form has entries
$$
 a=f(u),\qquad b=q f(u),\qquad c=q^2 f(u),
$$
where $q$ is constant and $f$ is smooth and nonzero on the open side. On the right $a=b=c=0$ at the seam. Only local neighborhoods are required and their lengths may depend on the phase.

We assume smooth expansions from $v\ge0$ along each of the two *open* seam pieces. Here and below $a,b,c$ are the coefficients of the second form in $J^{-1}\partial_u,\partial_v$. For each positive integer $j$ assume that
$$
 \left.(\partial_v-q\partial_u)^j c\right|_{v=0+}
$$
has a common $C^2$ trace in $u$ across the moving endpoint. This is derivative matching along the **old ruling**, not matching of every Cartesian derivative at the moving knot. For example it holds if near this seam the physical map on the free side is a finite sum of products $F_i(u+qv)G_i(v)$ with $F_i$ of class $C^4$ and smooth on either side of the knot, and smooth $G_i$, in a regular chart of the stated kind. In these coordinates $c$ is the scalar normal component of $F_{vv}$ and the directional derivative kills every shifted argument.

**Conclusion.** Every transverse coefficient of $K=-J_{vv}/J$ vanishes identically on $I$. In the finite-order version, to obtain vanishing through order $n$ it is enough to use the stated trace assumptions for $j\le\lfloor(n-2)/2\rfloor$ and the smooth expansions needed below through that order of $K$. In particular, a one-sided analytic metric with the full matching condition is flat near that seam. If analytic on a connected continuation it stays flat there. The conclusion does not exclude a smooth curvature flat to all orders but nonzero at positive distance, or profiles with weaker trace regularity.

## Proof by the first missing coefficient

The Gauss and Codazzi equations are
$$
 ac-b^2=K,\qquad
 a_v=J^{-1}b_u+(J_v/J)(c-a),\qquad
 b_v=J^{-1}c_u-2(J_v/J)b .
$$
They follow by differentiating in the orthonormal frame, whose connection along the second vector is zero. The curvature at the boundary is zero from the given side. Assume all coefficients of orders less than $n$ already vanish on $I$, where $n\ge1$. Then $J=1+O(v^{n+2})$ and $J_v=O(v^{n+1})$ in Taylor coefficients on this interval.

Fix $u_0$ and the indicated phase. On the curved piece the expansions of $a,b,c$ through order $n-1$ are those of the flat continuation
$$
 (1,q,q^2) f(u+qv).
$$
Indeed at each positive order $j<n$, the two differential equations first determine the coefficients of $a,b$ using lower orders and their $u$ derivatives. The determinant equation then fixes the coefficient of $c$ by division by $f(u)\ne0$. This argument is on the open curved piece only. In particular every required ruling derivative of $c$ is zero there.

On the adjacent flat piece write $c=\sum_{j\ge1}v^j C_j(u)$ as a formal series. We claim $C_j$ vanishes there locally for $2j+2<n$. Induct on $j$. When the lower coefficients vanish, the ruling derivative in the trace hypothesis on this side is precisely $j!C_j$, so $C_j$ extends $C^2$ to $u_0$ and both its value and first derivative there are zero. Codazzi gives leading terms
$$
 b=\frac{C_j'}{j+1}v^{j+1}+O(v^{j+2}),\qquad
 a=\frac{C_j''}{(j+1)(j+2)}v^{j+2}+O(v^{j+3}) .
$$
The coefficient of the determinant at degree $2j+2$ is therefore
$$
 D_j=\frac{C_j C_j''}{(j+1)(j+2)}
      -\frac{(C_j')^2}{(j+1)^2}.
$$
If $2j+2<n$ this is zero. On any open nonzero component $|C_j|^{-1/(j+1)}$ then has zero second derivative. Such an affine function cannot diverge at a finite endpoint where $C_j$ vanishes. Every nonzero component on the right has such a left endpoint, allowing $u_0$ itself. This proves the claim.

When $n=2j+2$ for some $j\ge1$, the same calculation gives the coefficient of $K$ equal to $D_j$ on the right, with limiting value zero at $u_0$ by the matching trace. Otherwise the first possible degree from the remaining coefficients is greater than $n$, so the $n$-th coefficient is already zero on the right. In this last statement the terms involving $J_v$ cannot contribute: they are of order at least $n+1$ in the differential equations. In particular at orders one through three one may use $c=O(v)$, $b=O(v^2)$ and $a=O(v^3)$ directly. Smoothness of the common $K$ transfers the result to $u_0$.

Each material $u_0\in I$ has an eligible phase, and the curvature coefficient is intrinsic and the same for all phases. This proves vanishing on the whole open interval, as needed for the induction with tangential derivatives. No smooth dependence of the moving endpoint on time is required.
