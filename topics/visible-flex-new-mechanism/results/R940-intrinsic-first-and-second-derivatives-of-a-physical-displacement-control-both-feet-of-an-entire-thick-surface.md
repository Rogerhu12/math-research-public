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

## One nonzero physical displacement on the complete seventy-five-segment family

An outward Cartesian Bernstein calculation covered all 75 time slabs and all $81\times89$ material cells. All 540,675 original cells passed the two tangent bounds with zero subdivisions. For the raw quartic family the least chart singular value exceeded $.9346201$ and the tangent cross-product magnitude exceeded $4.7285750$. Upper bounds on position, the Frobenius norm of the first derivatives, and each individual second and third partial were respectively $2.607429$, $13.047587$, $203.482003$ and $6346.866374$. For each derivative the spatial controls are first differenced and then enclosed over the five time Bernstein matrices. No derivative of a hull of physical position intervals is used. Run 48114419109, job 147647841164, artifact 16192422324, 4,816 bytes, SHA-256 `97cf01c4fe445cd847f8886a262a388812c0708a9ccb47bb21ee716a72f21a9b`. The initial run 48112874261 stopped at a zero lower norm before completing a slab. The corrected program takes the positive endpoint square root only when the relevant endpoint is strictly positive.

Fix the Fourier coefficients saved in artifact 16189633345. The physical velocity on the exact original surface is $W=dX(G^{-1}\alpha)+f_tN$, using the stored Fourier covector, piecewise-linear time interpolation of the stored normal coefficients and the exact material chart of $X$. It is a prescribed field on the corrected surface even though the coefficients were selected numerically. The proof encloses the complete pre-Möbius affine correction by its established operator ball. It includes the pole denominator, the positive final area scale, the chart translation, the unit normal and the dual tangent frame. Chart translations preserve uniform spatial bounds. The bounds are then converted to the original intrinsic norms with the chart singular-value lower bound and the actual connection. The Fourier arithmetic uses the stored binary numbers as rationals and bounds $2\pi$ by $44/7$. The [integer and rational comparison](../scripts/r940_transfer_a_concrete_nonzero_shared_covector_displacement_through_the_entire_certified_quartic_tube.py) makes no new near-pair or remote-pair enumeration.

The exact choice $s=2^{-146}$ gives reach greater than $.2665000202$ throughout the family, initial diameter at most $2.665+4.38\,10^{-43}$, and a reduction of each motion witness of less than $4.38\,10^{-43}$. Thus this specified perturbed family still meets both geometric ratios and the positive image-motion condition. The step was chosen for the global derivative bounds above. It does not establish any discernible reduction of the fixed-metric error. A larger step, or the later composition with a nonzero period-restoring world correction, needs a corresponding bound. Run 48115366956, job 147651206185, artifact 16193705227, 582 bytes, SHA-256 `ed64d702ed7f188df309fe94b6d77fdfa9ed5c584bdb65126ab40bb5453af1a6`.
