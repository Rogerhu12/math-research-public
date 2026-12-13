# Weighted normal turning along a geodesic and a third comparison for the flat spine tube

**Proved.** On any closed $C^2$ embedded surface of reach at least $r$, suppose two points at chord distance $d<2r$ have oriented unit normals $N_0,N_1$ and let $e$ be the unit chord direction. Put $\Delta=|e\cdot(N_0-N_1)|$. For an upper bound $U$ on their intrinsic distance $L$, define
$$
 m=\min\left(1,\ \max_{\xi=d,U}
          \left(\frac{rd\Delta}{\xi^2}+\frac{\xi^2}{12r^2}\right)\right),
 \qquad V(x)=\frac{(1+x)^3}{48}-\frac{x^3}{12}.
$$
Then
$$
               L^2\le d^2+\frac{U^4}{r^2}
                        \left(V(m)+\frac{U^2}{360r^2}\right).          \tag{1}
$$
One can start at $U=2r\arcsin(d/(2r))$ and retain the better bound at each step. There is no plane section or graph condition in (1). For the [torus with four noncircular crossings](./R940-four-noncircular-crossings-on-the-boundary-of-a-thickened-flat-ribbon.md), a **different pair**, untouched by the corrections at angular distance $.21$, forces error above $2400$ ppm even if the metric on the rest of each disk may be changed arbitrarily. Thus retaining the two solved comparisons there does not suffice, and the width on the negative side in particular needs reconsideration.

## Proof of (1)

Parametrize a minimizing geodesic at constant speed $L$ on the unit interval. Denote its unit tangent by $T(u)$ and its consistently oriented surface normal by $N(u)$. Put $\lambda=L/r$. Then
$$
       T'=\lambda f N,\quad |f|\le1,\qquad |N'|\le\lambda,\qquad
       \bar T=\int_0^1 T=\frac dL e .
$$
Indeed the spatial acceleration is normal and the shape norm is bounded by $1/r$. The initial upper bound follows by the [short-chord argument](./R940-a-two-mark-test-on-the-round-trip-requires-releasing-one-of-the-two-registered-arcs.md).

Integrating $T'$ from each end and dotting with the corresponding normal gives the exact identity
$$
   \bar T\cdot(N_0-N_1)=\lambda\int_0^1 f(u)
          N(u)\cdot\big((1-u)N_0+uN_1\big)\,du .
$$
The weight differs from one by at most $\lambda^2 u(1-u)/2$ since $1-N(u)\cdot N_i=|N(u)-N_i|^2/2$. Thus
$$
 \left|\int_0^1 f\right|\le rd\Delta/L^2+L^2/(12r^2)\le
 \max_{\xi=d,U}\left(rd\Delta/\xi^2+\xi^2/(12r^2)\right)
$$
by convexity as a function of $L^2$. In particular $|\int f|\le m$. This avoids assuming that geodesic torsion vanishes.

The variance identity for a primitive gives
$$
 1-d^2/L^2=\lambda^2\iint_{[0,1]^2}
    H(u,v) f(u)f(v)N(u)\cdot N(v)\,du\,dv,\qquad
 H(u,v)=\min(u,v)-uv.
$$
To verify it, integrate the squared differences of $T$ over ordered pairs of parameters, inserting the integral of $T'$ between them. The measure of intervals containing both $u,v$ gives $H$. Replacing the normal product by one costs in the double integral at most
$$
       \frac{\lambda^2}2\iint H(u,v)(u-v)^2\,du\,dv=\lambda^2/360.
$$
The resulting scalar integral equals the variance of a primitive of $f$. This primitive is 1-Lipschitz, with endpoint difference of magnitude at most $m$. The [scalar range and traversal estimate](./R940-an-endpoint-normal-bound-for-short-paths-and-the-clipped-four-crossings.md) bounds its variance by $V(m)$. Multiplication by $L^2$ and use of $L\le U$ give (1).

## The third material pair

Take the initial high axis and its meridian arclength $v=-.17$ together with the waist point at angular separation $s=.21$ into the same plateau. These are outside the smoothing collars and restorations. The high plateau has length $.27$ before smoothing. In the frame at the axis use
$$
 \begin{gathered}
 D=.012,\quad R=.267,\quad \alpha=.95,\quad \phi=(v+D)/R,\quad
 \xi=-D+R\sin\phi,\quad \eta=R(1-\cos\phi),\\
 l=\sqrt{\alpha^2+k^2},\quad A=(1-\cos(ls))/l^2,\quad b=\sin(ls)/l,\\
 X=(0,\xi,\eta),\qquad Y=(b,-\alpha A,-kA),\\
 N_X=(0,-\sin\phi,\cos\phi),\qquad N_Y=(kb,-k\alpha A,1-k^2 A).
 \end{gathered}
$$
In the round pose $k=\sqrt{1-\alpha^2}$. In the initial pose $k=(1-\alpha\cos p)/\sin p$ with $p=.003\arccos(.95)+.997(.015)$. Thus in the round pose
$$
             .25652631<d<.25652634,\qquad \Delta<.28946,
$$
and the initial chord is greater than $.2644199$. These bounds follow by substitution with the sine and cosine series through degree 18 (error below $1/19!$), bounding the arccosine by $.31756042929,.31756042930$ via cosine. The marked positive-edge roundings contain the extreme $x$ points at separation at least $2(.99551+.267\cdot .10457+.012\cdot.99396+.267)>2.60$ by the [shortened trip values](./R940-the-shortened-tilted-trip-has-room-for-a-ribbon-at-the-spine.md). Hence use $r=.260$ for any completion at the requested thickness.

The starting bound is below $.269$. For each upper bound from $d$ to $.269$ we may take $m=.37451$ since the maximum of the convex function on the whole interval occurs at its lower end with these estimates. Inserting successive upper bounds into (1), rounding upwards, gives
$$
             .269\ \longrightarrow\ .26437\ \longrightarrow\
             .26384\ \longrightarrow\ .26378 .
$$
But $.26378\sqrt{1.0024/.9976}<.2644199$. This proves the claim by comparison with the initial chord. It applies to the negative and flat waist variants. The test requires the two normals in the round pose, the two chords and the initial diameter lower bound, and does not fix an interpolation of the complementary metric.
