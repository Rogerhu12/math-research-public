# R1664. Two short straight rays exclude even a single moving throat

The two planes and aligned far balls of [R1659](R1659-the-two-facing-geodesics-and-the-depth-of-a-double-backing.md) are unnecessary for the next test. It uses the **directions** of two small incoming pieces in both configurations. In particular it applies to one sliding disk over a fixed back.

Use units in which the closed embedded surface has reach at least one in both configurations. Assume all material curve lengths compare both ways within factor $B=1.000003$. Take a pair $P,Q$ with the same oriented normal $N$ and distance $2h$ in the first configuration, where $1\le h\le1.97$. At each mark suppose the last $.25$ of an incoming unit-speed material path is straight with terminal tangent pointing towards the other mark. In the second configuration suppose these incoming paths remain unit-speed geodesics. Assume that each terminal tangent there has component at least $.39$ **away** from the other new mark along their new chord. Then the new distance is strictly less than $5.37$.

## Short geodesics and the direction after changing metric

Every unit-speed geodesic of length below $\pi$ minimizes on either surface. Here are regularity details. Approximate the immersion in $C^2$ by smooth immersions. Their absolute principal curvatures are bounded by $1+o(1)$. The curvature upper bound and the Jacobi comparison theorem give conjugate radius at least $\pi/(1+o(1))$. By the compact injectivity radius theorem the only other limitation is half the length of a closed geodesic, bounded below by the same value by total curvature at least $2\pi$ of its spatial image. The smooth flows converge on bounded time and speed sets to the geodesic flow. Indeed the Jacobi equation with bounded curvature bounds the first derivatives of the flows and inverse flows uniformly in smooth background charts. The connection coefficients converge uniformly. Applying each approximating inverse flow at time $-t$ to any solution of the limiting equation at time $t$ bounds the rate of change by a constant times the sup difference of the two geodesic sprays. This proves convergence and uniqueness. The minimizing inequality passes to the limit by metric convergence.

Continue each straight ray geodesically a further $t=.5$ on the first surface, ending at $P_1,Q_1$. In the second configuration join each mark to its corresponding new endpoint by a minimizing geodesic of length $s\in[t/B,Bt]$. Its initial tangent differs from the new incoming tangent by less than $.07$. We prove this despite having no derivative bound on the **change** of metric.

The broken path comprising the incoming $.25$ and the new minimizing link has excess at most
$$
                  .25+.5B-.75/B<.000005,
$$
by comparison with the minimizing $.75$ on the first surface. This bounds the excess on any subpath. Take $\delta=.025$ on either side of the joint. Their endpoints are at intrinsic distance at least $2\delta-.000005$. By the normal-ball gradient estimate of R1659 their chord is at least $2\sin((2\delta-.000005)/2)$. Equivalently one can integrate the turning bound on a minimizer projected onto its midpoint tangent.

To use this estimate without first-order loss, let $v,w$ be the two **mean** velocity vectors on the short pieces. Each has norm at most one. Thus
$$
 |v-w|\le\sqrt{4-|v+w|^2}
 \le\sqrt{4-(2\sin((2\delta-.000005)/2)/\delta)^2}<.042 .
$$
The error between either mean and its adjacent end tangent is at most $\delta/2$ by the curvature bound. This proves the claim. The numerical bounds follow already from $\sin x\ge x-x^3/6$.

In particular the initial component of the new outgoing link along the separating direction is at least $.32$. Its net advance along that direction is at least
$$
                 .32\sin s-(1-\cos s)>0.
$$
This follows by integrating the turning bound. Thus in the second configuration $P_1,Q_1$ are **farther apart** than the two given marks. We only have to bound the cost of joining the new endpoints in the first configuration, without paying the two initial half-units.

## A shorter bridge including the case of a handle

Use their original midpoint as origin and $PQ$ as vertical. As in R1659 consider the segment $[-N,N]$ in the middle plane. If the segment meets the surface, take that same point for both $W_i$, at vertical distances $y_1=y_2=h$ from the marks. Otherwise the segment lies in one component of the complement. Choose $J=\pm N$ such that the two tangent open unit balls on the side of $J$ from the marks lie in the other component, using equality of the oriented normals. From the two centers travel toward $J$ along their common vertical line to the first intersections $W_i$ with the surface. They are at vertical distances $y_i\in[1,h]$ from the respective marks. In both cases the $W_i$ have mutual distance $2h-y_1-y_2$ and transverse distances at most one from the marks.

The first-phase half-unit geodesic gains between $\sin t$ and $t$ in the required direction with transverse loss at most $1-\cos t$. Its endpoint is therefore within
$$
               d(y)=\sqrt{(y-\sin t)^2+(2-\cos t)^2}
$$
of the corresponding $W_i$. This is less than two throughout the interval. Using the gradient path three times yields a joining cost at most
$$
 f(y_1)+f(y_2)+2\arcsin((2h-y_1-y_2)/2),\qquad f(y)=2\arcsin(d(y)/2).
$$
First increase $h$ in the bound to $1.97$. The resulting expression is convex on the square $[1,1.97]^2$, hence bounded by the largest corner value. We have $f(1)<1.35$, $f(1.97)<2.44$, $2\arcsin(.97)<2.66$, $2\arcsin(.485)<1.02$. For example use $\sin(.5)>.479$, $\cos(.5)>.877$ and the sine Taylor lower bounds through degree seven at $.675,1.22,1.33,.51$. The three corner bounds are $5.36,4.81,4.88$. The second-phase distance of the given pair is thus below $5.36B<5.37$.

## A single sliding disk

Use entrance radius one in the original units. Consider the zero-control opposite folds at contact with
$$
 .477<V<.479,\qquad .694<R<.695,\qquad .302<Z<.306 .
$$
The two opposite central rays end at $(\pm(1-V),0,0)$ and have equal oriented normals by reflection in $x=0$ with the normal in that plane. After sliding by a quarter-turn the same material pair occupies, up to a rigid motion, $(0,\pm R,\mp Z)$ with vertical final tangents pointing in the respective signed height directions. All the incoming meridians are unit-speed geodesics in the warped metric. This application needs only the two stated incoming traces and poses. In particular it does not prescribe the continuation through the missing disk or require the rest of the annulus to be rotational.

If the whole reach is at least $.266$, use $.266$ as the length unit. Then $1<(1-V)/.266<1.97$ and the separating components are $Z/\sqrt{R^2+Z^2}>.39$. But $2\sqrt{R^2+Z^2}>1.50>5.37(.266)$. This excludes the data on **every** closed completion with the two-phase length and reach bounds. It applies in particular whenever $D_0\ge2.66$ at the target reach. For a two-sided backing of unit entrance radius with fixed horizontal planes $1.40$ apart and opposed exterior normals, a putative $\rho=.1D_0<.266$ violates $4\rho\ge\sqrt{1+(.70-\rho)^2}$ by the two internal balls. Thus the smaller single moving face over that fixed bottom still fails.

This obstruction is independent of the local principal-curvature test. For a common pointwise relative metric error in the spectral sense at most two parts per million, the length factor is below the one used here. No estimate of the Christoffel error from the metric error is used.
