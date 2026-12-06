# Exact finite transport of an ordered normal chord

Let $P,Q$ be distinct points on a registered surface, let $N$ be the outward unit normal at $P$, and put $d=|Q-P|$, $u=(Q-P)/d$. The two signs $\sigma\in\{-1,1\}$ give the ordered scalar $k=2\sigma N\cdot u/d$. The squared excess of the radius-$r$ ball at the source equals $d^2(rk-1)$ with the convention that positive excess indicates intrusion.

Let the spatial map be $Y(X)=X+V(X)$, where $V$ is $C^2$ along the segment and is differentiable near the source on the actual surface. Put
$$
A=I+DV(P),\qquad
J=\int_0^1(1-t)D^2V(P+td u)[u,u]\,dt,\qquad m=A^{-T}N.
$$
Assume $A$ is invertible, the transported physical normal has the orientation $m/|m|$, and the transformed endpoints are distinct. Taylor's integral remainder gives $(Y(Q)-Y(P))/d=Au+dJ$. Since $m\cdot Au=N\cdot u$, the **complete finite** signed chord is
$$
 \boxed{\ k_{\rm new}
 =\frac{k+2\sigma m\cdot J}{|m|\,|Au+dJ|^2}\ }. \tag{1}
$$
Only the previously evaluated $k$ contains a division by the short length $d$. The change of two ambient positions and the change of the normal need not be subtracted at that scale. The target normal enters the separate, reversed ordered test.

For one direction $Y_c(X)=X+c e f(X)$, write $g=\nabla f(P)$, $j=\int_0^1(1-t)u^TD^2f(P+td u)u\,dt$. The derivative of (1) at $c=0$ is
$$
 \boxed{\ \frac{dk}{dc}
 = k\{(N\cdot e)(N\cdot g)-2(u\cdot e)(u\cdot g)\}
   +2\{\sigma(N\cdot e)-kd(u\cdot e)\}j\ }. \tag{2}
$$
Indeed, $m'(0)=-g(e\cdot N)$ and the derivative of $Au+dJ$ is $e(g\cdot u+dj)$. These identities give the numerator derivative $2\sigma(N\cdot e)j$ and the denominator derivative $-(g\cdot N)(e\cdot N)+2(u\cdot e)(g\cdot u+dj)$. An arbitrary finite set of spatial columns gives one such derivative for each column. Several columns with the same physical coefficient contribute additively, including its reflected lower-body copy. For finite amplitudes their $DV(P)$ and $J$ add before the inverse transpose and normalization in (1).

For a finite positive line test after one update, the condition is $r[k+2\sigma m\cdot J]\le |m|\,|Au+dJ|^2$. It can be tested directly with interval bounds on the original signed chord and on the true derivatives in the segment. Keeping an interval for the original dot product remains essential when the endpoints themselves have coordinate uncertainty comparable with $d^2$.

## Integrating a compact quadratic on the actual segment

For a quadratic carrier $f(X)=\tfrac12(v\cdot(X-C))^2(1-|P_*(X-C)|^2/R^2)_+^5$, the cutoff is determined by a scalar quadratic along the segment. Split at its real intersections with the support ellipsoid. The Hessian in the chosen direction then has degree at most ten on each active subinterval. Six-node Gauss–Legendre integrates the product with $1-t$, of degree at most eleven, exactly with ideal arithmetic. The same rule applies when the central quadratic is anchored at a different point or has a flat cutoff core with outer cutoff given by the usual quintic in the squared radius. For the latter, split also at the inner sphere. The inactive portions contribute zero. The roots, input controls and Gauss nodes and weights require enclosures for a directed calculation.

Even when the two endpoints are in disjoint compact supports, (1) remains valid if the integral includes each intersected field. Conversely, if an entire interior support is crossed but the field and its derivative vanish at both endpoints, its $J$ vanishes by the same Taylor identity. With the original unit-speed chord shrinking to a regular point along a surface tangent, $j$ tends to half the directional Hessian. Formula (2) therefore retains the second-order bending response in the short-chord limit.

Equations (1) and (2) apply to particular endpoint pairs in a fixed spatial model. A finite scan may select active ordered pairs for a physical update. A continuum tube certificate additionally needs control over the omitted endpoint pairs.

## The area-constrained positive axial speeds

Suppose the current physical height is $Z=\Psi(z)$, with $\Psi'=v>0$, and a column adds a height displacement $F_j(z)$ with $F_j'=B_j$. The signed source and target in (1) now refer to the current shape. The heights $z_P,z_Q$ on the previous shape are retained with their material indices, including any reflection. In terms of the current height the column derivative is $B_j(z_P)/v_P$, where $v_P=v(z_P)$. Put $\Delta z=z_Q-z_P$. Its scalar $j$ from (2) equals
$$ j_j=\left(\frac{\Delta z}{d}\right)^2
 \int_0^1(1-s)\left[B'_j(z_P+s\Delta z)
 -\frac{B_j(z_P)}{v_P}\,v'(z_P+s\Delta z)\right]\,ds. \tag{3}$$
To verify this, subtract $(B_j(z_P)/v_P)\Psi$ from $F_j$ as a function of the old height. Its first derivative vanishes at $z_P$, and its second derivative is the expression in brackets. Dividing its Taylor remainder by the square of the current physical chord length gives (3). This avoids a numerical inverse of the height map or subtraction of endpoint displacements. For $\Delta z=0$ the integral contribution vanishes exactly.

The row for that coefficient is
$$
 k(N_z^2-2u_z^2)\frac{B_j(z_P)}{v_P}
   +2(\sigma N_z-kd u_z)j_j .
$$
For the actual quintic spline speed controls and degree-six positive root profile, the integrand in (3) has degree at most six between the true knots, support endpoints and zero height. Four-node Gauss–Legendre on each such interval suffices in exact arithmetic. The resulting row can be composed with the derivative of the independent measured-area root before fitting the physical speed controls. A finite amplitude still requires the nonlinear area solve and the complete signed checks on the resulting surface.
