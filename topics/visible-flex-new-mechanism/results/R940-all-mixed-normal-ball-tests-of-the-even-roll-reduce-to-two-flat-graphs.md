# All mixed normal-ball tests of the even roll reduce to two flat graphs

Assume the [continuous closure and covering conditions](./R940-a-continuous-family-of-exact-closure-roots-and-global-separation-from-small-transverse-boxes.md) on the [smooth annular domain](./R940-a-fixed-smooth-graph-for-both-full-boundaries-and-the-two-polar-jets-on-the-even-roll.md). For every $0<R\le .92$, all rolling-core pairs already satisfy both ordered surface-normal ball inequalities of radius $R$. Every mixed pair between the return and the curved part of the rolling core has distance greater than $2R$. The remaining mixed normal-ball conditions reduce to four distances from projected points to one fixed flat graph with moving straight cuts, at each return label, with the other graph given by the half turn.

## Core pairs

The planar directrix has speed one, curvature between zero and one, and total turning $2\gamma<\pi$. Take any subarc of length $s$ and turning $\delta$. Put $T_0=(1,0)$ and choose $N_0=(0,1)$ toward the curvature, reflecting coordinates if necessary. The chord is
$$
 (\sin\delta,1-\cos\delta)+\int_0^s (\cos\theta(z),\sin\theta(z))(1-\theta'(z))\,dz,
 \qquad 0\le\theta\le\delta .
$$
Subtract $C=(0,1)$ in the frame centered at the first endpoint. Its remaining first vector is unit and the dot product of that vector with each integrand direction is $\sin(\delta-\theta)\ge0$. Thus the squared distance to $C$ is at least one. The other unit ball is excluded by nonnegative normal projection. Exchange endpoints for the reverse direction. Axial differences add a nonnegative square to the planar squared chord and do not change the normal projection, proving the claim on the core.

## The entire return is outside the end chord

Use $H$ with the sign and origin of the covering test. At the right exit the angle of the material $u$ tangent from $H$ is at most $.432$, since $\cos(.43)\sin\gamma>\cos(.432)$ by the given angle formula. In the near cells of the covering test replace $J$ by $H$ in the same integration. The resulting lower bound
$$
 (\sin(.432+1.078\ell)-\sin(.432))/1.078
$$
is positive for $0<\ell\le1.982$. In the other cells the test already gives positive projection. Thus **every** return point strictly beyond an exit has positive $H$ coordinate. This holds at the other end too by the half turn.

The directrix has zero curvature on $1.725\le |x|\le4.11$ including the smoothing. The $H$ coordinate for $|x|\le1.725$ is at most
$$
 -(4.11-1.725)\sin\gamma<-2.38
$$
by monotonicity on each half. This proves the asserted mixed separation.

## Exact small remaining mixed problem

Use the positive end plate and isometric coordinates $u,v$ in its plane, with frame $T_0,V_0,N_0$. The reference point $(4.11/\cos t,0)$ is the right roll endpoint. For a return point $Q$ with normal $M$, let $b(Z)$ denote the signed distance of $Z$ from this plane along $N_0$, and $(\xi(Z),\eta(Z))$ its projected material coordinates. Put
$$
 D_t=\{(u,v): |v|\le w(u),\quad 1.725\le u\cos t-v\sin t\le4.11\},
$$
in the central material period. For both signs $\sigma$ the exact tests are
$$
 \begin{split}
 \operatorname{dist}((\xi,\eta)(Q+\sigma RM),D_t)^2+b(Q+\sigma RM)^2&\ge R^2,\\
 \operatorname{dist}((\xi,\eta)(Q),D_t)^2+(b(Q)-\sigma R)^2&\ge R^2.
 \end{split}
$$
These follow by orthogonal projection of the two possible families of ball centers. The negative plate follows by applying the half turn also to the return label. If $t=0$ the cut is simply an interval in $u$. Otherwise for each $u$ intersect $[-w(u),w(u)]$ with the interval between $(u\cos t-1.725)/\sin t$ and $(u\cos t-4.11)/\sin t$. Skip an empty intersection. The squared distance to $D_t$ is the minimum of $(\xi-u)^2$ plus the squared distance of $\eta$ to this interval. After switching at crossings of the endpoints and the query height, this is a piecewise polynomial of degree at most ten. Roots of derivatives through degree nine and endpoints suffice for each fixed $Q,t$. Identically constant pieces use just their endpoints. This leaves actual return-return pairs and a uniform check on the remaining plate inequalities, in addition to all the pairs involving caps.
