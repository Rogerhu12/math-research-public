# Intrinsic derivatives of a physical displacement control the reach of the entire displaced surface

Let $S$ be a compact connected embedded $C^2$ surface without boundary in $\mathbb R^3$, with reach at least $r>0$. Use its induced metric and Euclidean derivatives in the target to bound a vector-valued $C^2$ field $W:S\to\mathbb R^3$ by $M_0=\sup|W|$, $M_1=\sup|d_SW|$ and $M_2=\sup|\nabla_Sd_SW|$. The last two are operator norms taken on unit tangent vectors of the original physical surface. For any $0<a<2$, put $c=2\arcsin(a/2)/a$ and
$$
L=\max\{cM_1,2M_0/(ar)\},\qquad
H=\max\{c^2 M_2+\min(c^2,ac^3/3)M_1/r,\ 4M_0/(ar)^2+2M_1/(ar)\}.
$$
For $|s|L<1$ the map $Y(x)=x+sW(x)$ embeds $S$ and
$$
\operatorname{reach}(Y(S))\ \ge\ \frac{(1-|s|L)^2}{r^{-1}+|s|H}.
$$
This applies to general material displacements, including tangential ones. Subtracting an arbitrary constant from $W$ before taking all three bounds improves the estimate when the displacement includes a translation.

Write $d=|q-p|$ and $\Delta=q-p$. For $d\le ar$, a minimizing unit-speed intrinsic geodesic $\gamma$ from $p$ to $q$ has length $\ell\le2r\arcsin(d/(2r))\le cd$. Its ambient acceleration is normal and has magnitude at most $1/r$. Therefore $|W(q)-W(p)|\le cM_1d$. Taylor expansion along this geodesic bounds the error of replacing $W(q)-W(p)$ by $\ell\,d_SW_p(\gamma'(0))$ by $M_2\ell^2/2$. Denote orthogonal projection onto $T_pS$ by $P$. The cruder estimate $|P\Delta-\ell\gamma'(0)|\le\ell^2/(2r)$ follows by integrating $\gamma''$. For a sharper estimate choose a continuous unit normal along the one geodesic. The shape bound gives $|N(\gamma(v))-N(p)|\le v/r$. Hence $|P\gamma''(v)|\le v/r^2$ and $|P\Delta-\ell\gamma'(0)|\le\ell^3/(6r^2)$. Taking the smaller estimate gives the near contribution to $H$. The length comparison is the metric characterization of reach in [Boissonnat, Lieutier and Wintraecken, 2019](https://doi.org/10.1007/s41468-019-00029-8).

For $d\ge ar$ use $|W(q)-W(p)|\le2M_0$ and $|d_SW_p(P\Delta)|\le M_1d$. Together the two cases give for every ordered pair
$$
|W(q)-W(p)|\le Ld,\qquad
|W(q)-W(p)-d_SW_p(P\Delta)|\le Hd^2/2.
$$
Thus $|Y(q)-Y(p)|\ge(1-|s|L)d$. The same derivative bound yields an immersion, and compactness gives an embedding. Set $A=I+s\,d_SW_pP$. Every new unit normal $\nu$ at $Y(p)$ annihilates $A(T_pS)$. On the old normal line $A$ is the identity. The source two-point inequality gives $|(I-P)\Delta|\le d^2/(2r)$, so
$$
|\nu\cdot(Y(q)-Y(p))|
 \le |\nu\cdot A\Delta|+|s|Hd^2/2
 \le (r^{-1}+|s|H)d^2/2.
$$
Dividing by the new squared chord and applying the two-point characterization of reach proves the claim for all pairs, including the focal limit. Equivalently, any point with two closest surface points at distance $d_*$ gives an ordered pair attaining a quotient $1/d_*$.

For a time family use the uniform bounds over time. The initial diameter grows by at most $2|s|M_0$. Both rigid-motion quotient displacements lose at most $2|s|M_0$ by their triangle inequalities. Separate time-dependent translations do not change these three quantities. In particular a concrete sufficient test for the topic's thickness is
$$
 (1-|s|L)^2\ge (D_0^{\rm upper}+2|s|M_0)(r^{-1}+|s|H)/10.
$$
On the original seventy-five-segment family the directed initial bound is $D_0\le2.665$ and the directed full-time reach is at least $.266501$. This supplies a strict margin of $.000001$ for this estimate at $s=0$. A physical displacement must use the actual material derivatives of that same family. The nonlinear correction restoring the marked conformal class and area is a second physical displacement with its own derivatives. Full-metric errors and any claimed macroscopic step require separate evaluation.

[Original continuous geometry](R940-the-actual-entire-isoperiodic-quartic-torus-is-embedded-at-every-time-and-its-initial-target-has-a-strict-curvature-reserve.md) and [physical spatial third-order chart enclosures](../scripts/r940_bound_the_spatial_least_singular_value_and_all_three_material_derivative_orders_of_the_original_entire_quartic_torus.py).
