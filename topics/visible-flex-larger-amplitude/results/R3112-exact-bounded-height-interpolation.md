# R3112. Exact bounded height interpolation with gradients and an all-time cone test

**Proved.** In R3088–R3104 the quadratic cost near zero can reject an admissible smooth height even on two points. The following replacement is necessary and sufficient for the bounded $C^{1,1}$ ambient interpolation at a fixed time. It preserves the three regularity budgets **without any multiplicative loss**. It adds one three-vector per point or box. The thirteen static solves in R3104 remain independent.

## Exact interpolation at a fixed time

Use the unscaled constants $d,b,A$ of R3088. At arbitrary ambient points $x_i$ prescribe nonempty closed intervals $[l_i,u_i]\subset[-d,d]$. The index set may be infinite. Seek a scalar function $f$ on all of $\mathbb R^3$ with
$$
 |f|\le d,\qquad |\nabla f|\le b,\qquad
 \operatorname{Lip}(\nabla f)\le A,\qquad l_i\le f(x_i)\le u_i .
$$
Such a function exists if and only if there are vectors $p_i$ satisfying
$$
 |p_i|\le b,\qquad l_i+\frac{|p_i|^2}{2A}\le d,\qquad
 u_i-\frac{|p_i|^2}{2A}\ge-d, \tag{1}
$$
and for every ordered pair
$$
 l_i-u_j+\frac{|p_i|^2+|p_j|^2}{2A}
 \le C\left(\left|x_i-x_j+\frac{p_i+p_j}{A}\right|\right), \tag{2}
$$
where $C$ is precisely the R3088 cost. Zero vectors recover that test. For singleton intervals this criterion also interpolates the prescribed gradients $p_i$. With wider intervals the vectors only certify feasibility.

**Necessity.** Take $p_i=\nabla f(x_i)$. Taylor's lower bound at $x_i$ is at least
$$
 l_i+\frac{|p_i|^2}{2A}-\frac A2|y-x_i-p_i/A|^2 .
$$
Its maximum gives the second inequality of (1). Apply the same argument to $-f$ for the third. At every $y$ the lower bound can be increased using $f(y)\ge f(z)-b|y-z|$ for every $z$. Thus with $H(v)=\min_w\{\tfrac A2|w|^2+b|v-w|\}$,
$$
 L_i(y)=l_i+\frac{|p_i|^2}{2A}-H(y-x_i-p_i/A)
 \le f(y)\le
 u_j-\frac{|p_j|^2}{2A}+H(y-x_j+p_j/A)=U_j(y).
$$
Minimizing the sum of the two translates of $H$ at the midpoint gives (2).

**Sufficiency.** Put $L=\max(-d,\sup_i L_i)$, $U=\min(d,\inf_i U_i)$. Equations (1) and (2) give $L\le U$ everywhere. With $Q(y)=A|y|^2/2$ we have convex $L+Q$, concave $U-Q$ and $b$-Lipschitz $L,U$. Also $L_i(x_i)=l_i$ and $U_i(x_i)=u_i$ since $|p_i|\le b$. Use the R3088 envelope $f=\operatorname{conv}(U+Q)-Q$. It lies between the two obstacles, is $b$-Lipschitz and has centered second differences bounded in absolute value by $A|v|^2$ at increment $v$. To see the claimed differentiability directly, smooth by compactly supported probability mollifiers. The resulting gradients are uniformly bounded by $b$ and $A$-Lipschitz by the second differences. Local uniform subsequential convergence of the gradients and integration on line segments prove the stated bounds for $f$. At a singleton interval $L_i$ touches $f$ at $x_i$ and its gradient there is $p_i$.

**Strict gain.** Take any two points on the initial sphere separated by $r=b/A=.0025$. Such points exist by connectedness and the initial reach bound. Indeed the inward tangent ball of radius $.3$ lies in the enclosed body, so its width in any direction is at least $.6$ and the two extremal points are on the surface. Let $e$ point along this chord and $m$ be its midpoint. The smooth height
$$
 f(y)=\frac{2b^2}{A}\sin\left(\frac{A}{2b}e\cdot(y-m)\right)
$$
satisfies all three budgets. Intervals about its values of half-width $b^2/(4A)$ already fail the zero-vector test. Their required difference is $(4\sin(1/4)-1/2)b^2/A>b^2/(4A)=C(r)$. This demonstrates a strict gain for the interpolation problem on actual material points. It gives no assertion that the metric intervals at a particular clock demand these heights.

## A robust second-order cone constraint

Let the simultaneous chord $x_i-x_j$ range over a closed Euclidean ball of center $v$ and radius $\rho$. Require (2) for the entire ball with the same endpoints and vectors. Put
$$
 D=Av+p_i+p_j,\qquad r=A\rho.
$$
The minimum of the right hand side is $C((|D|-r)_+/A)$. The condition is exactly the existence of scalars $t,s,w$ with
$$
 \begin{aligned}
 &t\ge |D|,\quad s\ge0,\quad w\ge0,\quad w\ge t-r-2b,\\
 &4A(l_i-u_j)+|p_i-p_j|^2+(t-s)^2+2rs+w^2
   \le A^2|v|^2+2A v\cdot(p_i+p_j). \tag{3}
 \end{aligned}
$$
Indeed $4AC(h/A)=h^2-(h-2b)_+^2$ for $h\ge0$. Move its quadratic part to the left after expanding $|D|^2$. The remaining penalty at $t=|D|$ is
$$
 t^2-(t-r)_+^2+(t-r-2b)_+^2
 =\min_{s\ge0}\big((t-s)^2+2rs\big)+(t-r-2b)_+^2 .
$$
It is nondecreasing for $t\ge0$, proving equivalence. All rows in (1) and (3) are second-order cone constraints, using rotated cones for the squared norms. The formula includes $\rho=0$. In particular a quadratic term on the right of (2) does not cause a nonconvex constraint.

## Application to the entire clock

Use R3104 on each clock interval. For each of its thirteen static controls choose one tangent field, and on every material box a scalar interval and vector satisfying (1). Test the directional rows at both endpoints of the interval as there. For box pairs use (3) on balls containing the actual simultaneous chord differences throughout the interval. For instance enclose the seven Bernstein coefficients of the position difference in a common ball, using the spatial box enclosures of both endpoints. The chord lies in the ball by convexity. One can cover the chords by several balls and test each separately. A pair is automatic if every chord has length at least $.611$, since then the shifted norm in (2) is at least $.611-2b/A=.606$ and $C(.606)>2d+b^2/A$.

At a real time take the degree-twelve Bernstein averages of the tangent fields, endpoints and vectors. The averaged inequalities (1) and (3) follow by convexity on the same balls. Every label can use its assigned box, choosing just one when the boxes overlap. Apply the exact interpolation criterion, and then R3104's directional argument. Mollification to arbitrary uniform accuracy and time selection as in R3092 give the same final $.01$ ppb, tube, initial map and displacement conclusions if the tests pass. No actual gradient selection in time is required.

For a fixed tangent dictionary the finite rows of R3100 combined with (1) and (3) form a second-order cone program. Strict feasibility of the static directional test below the reduced R3104 threshold with some bounded ambient $C^{1,1}$ field at each time suffices for finite certification after adequate subdivision and dictionary enlargement. To see this, at one time scale that field and the tangent field slightly toward zero. Use its values and gradients on the moving surface for singleton intervals and vectors. Scaling retains strict directional slack and makes the three bounds in (1) uniformly strict by convexity and the zero choice. Expand both interval ends by the same sufficiently small positive amount. This gives a uniform margin in (2), including for coincident points. Pick representatives in sufficiently small boxes. Uniform continuity and the shrinking Bernstein chord balls preserve the margins on short intervals and sufficiently small spatial boxes, just as in R3100 and R3104. The finite subcover argument then applies. This removes the zero-gradient restriction even in the strict-feasibility reduction. Feasibility at the required price on the original movie is still open.

