# A full-width hyperbolic belt with reach through the edges

**Proved.** Keep all the moving planar waist curves from the [adjusted five disks](./R940-the-sign-changing-waist-has-a-uniform-exact-annulus-for-the-prescribed-central-disk-metric.md). Change the common Gaussian curvature to $-\lambda^2$ with $\lambda=.064$. On the material annulus
$$
 -W\le r\le W,\qquad W=.425,\quad s\bmod 2\pi C,\quad C=1.0477
$$
there is a continuous motion, smooth in space, exactly isometric for the metric
$$
 dr^2+\cosh^2(\lambda r)\,ds^2.
$$
The reach as a **compact set**, including both boundary circles, is at least $R=.29869$ for the entire motion. The initial diameter is below 2.978. At $t_*=1-1/8192$ the marked difference is above $.897$ for both signs and the unmarked difference is positive. The same assertions apply on any fixed smaller symmetric belt of positive half-width. In particular, on the half-width **.36** every initial inward tangent ball of radius $R$ fits inside the ball of radius 1.49. This last property leaves room in the initial diameter budget for attaching caps. It is not asserted for the wider belt.

The new second radial derivative at the waist replaces the previous transition and leaves the pole data free. The new metric is fixed before any refinement. The two closed complements remain to be constructed.

## A fixed material evolution for all the times

Use the [radial equations and frames](./R940-a-common-curvature-interval-for-the-entire-motion-and-automatic-closure-of-the-cartesian-pole-jet.md) with $b=1$, $a=\cosh(\lambda r)$, $p=a'$, $f=p/a$, $K=-\lambda^2$. At $r=0$ prescribe the linked piecewise affine clock, $X=O_t(s)$, $Q=e_3$, $k=k_0=q_t/C$, $h=0$. The already proved bounds give
$$
                  .0763<k_0<3.285 . \tag{1}
$$
We give a continuation argument with no derivative smallness condition on the turning rate. Work first on $0\le r\le W$. To avoid confusion with material coordinates use $\xi$ for an auxiliary label, initially the normal angle, so $d\xi=k_0 ds$. In particular each time has period $2\pi$ in this label. The answer will be evaluated in $s$.

Let $m=1/k$, $u=h/k$, and move $s=S(r,\xi)$ by $S_r=-u/a$. Use the positive density $J=ak S_\xi$, initially one. Put
$$
 \tan A=u+\lambda m,\quad
 \tan B=\lambda m-u,\quad D=J^{-1}\partial_\xi .
$$
The two functions $A,B$ here are characteristic angles, unrelated to the names of the turn arrays. The complete system in these coordinates is
$$
 \begin{aligned}
 (\partial_r+\lambda D)A&= f\tan B,&
 (\partial_r-\lambda D)B&= f\tan A,\\
 J_r&=-fJ\tan A\tan B,&A(0)=B(0)&=\arctan(\lambda/k_0).
 \end{aligned} \tag{2}
$$
Indeed using $l=(h^2-\lambda^2)/k$ in the radial equations gives at fixed $\xi$
$$
 m_r=-Du+fm(1-u^2+\lambda^2m^2),\qquad
 u_r=-\lambda^2 Dm-fu(1+u^2-\lambda^2 m^2).
$$
Their combinations give (2). Conversely start with (2), recover $m,u$, and integrate $S_r$. The identity
$$
                  (mJ/a)_r=-u_\xi/a
$$
gives exactly $S_\xi=mJ/a$ from the initial data. Thus for positive angles below $\pi/2$ and positive $J$ we have a degree-one diffeomorphism onto the original material circle, since $S$ acquires the same additive period as at zero. The derivative equations above then give the original system in the original coordinates. This includes exact compatibility of the metric.

## Bounds without a frequency cutoff

For both angles a lower bound is $\arctan(\lambda/3.285)$ since their sources are nonnegative as long as both remain positive. A common upper bound $b_0$ is given by
$$
 \sin b_0(r)=\cosh(\lambda r)\sin(\arctan(\lambda/.0763)).
$$
Indeed $b_0'=f\tan b_0$, and comparison along both characteristic families gives the bound. Equivalently start a little higher with a strictly larger right side, exclude first contact, and take limits. Up to $W$,
$$
 \tan b_0=\frac{\lambda\cosh(\lambda r)}
 {\sqrt{.0763^2-\lambda^2\sinh^2(\lambda r)}} <.84375 .
$$
Hence $J$ stays between $\exp(-.84375^2\int_0^W f\,dr)$ and one.

We detail why these bounds give actual solutions. For smooth periodic data with $J$ bounded below and both angles on a compact subinterval of $(0,\pi/2)$, freeze the speeds and sources of (2) at a preceding iterate, solve the transports along their scalar characteristic curves and integrate the third equation with frozen right side. Start with the data constant in $r$. On a sufficiently short interval the values stay in a slightly enlarged compact domain. With a prospective common first spatial derivative bound $M$ greater than twice the initial bound plus one, the next first derivatives are bounded by $(M_0+C_M r)e^{C_M r}$ by differentiation along the frozen characteristics. The second derivative bound satisfies a linear integral inequality with coefficients bounded in terms of the compact domain and $M$, involving the previous and current second derivatives. This follows since a second derivative of a speed multiplies only a first derivative of the transported function. Thus on a shorter interval a common second derivative bound holds. In uniform norm the next difference is bounded by a constant times the interval length times the previous difference, using the common first derivative bound on the change of transport speed. This gives uniform convergence, and interpolation gives convergence in the first spatial derivative. The equation gives the radial derivative. For higher orders the same differentiated transport estimates are linear in the highest derivative once the lower orders are bounded. In detail the suprema of spatial derivatives of order $j$ for the iterates satisfy
$$
 M_{i+1}(r)\le M_0+C_j\int_0^r(1+M_i(v)+M_{i+1}(v))\,dv
$$
with $M_0$ enlarged to cover the initial iterate. A common bound follows by comparison with the solution of $Y'=C_j(1+2Y)$. This proves smoothness on the local interval by induction and interpolation. The uniform difference estimate also proves uniqueness and continuous dependence there.

For continuation, $[\partial_r,D]=f\tan A\tan B\,D$. Applying $D$ repeatedly in (2) gives linear estimates on the top derivatives $D^j A,D^j B$ along the respective characteristics. In the commutator the coefficient $\tan A\tan B$ is differentiated at most $j-1$ times. The other terms involve lower derivatives only, with bounded coefficients. Induction and the integral inequality for the sum of the suprema give bounds on every finite interval under the angle and density bounds. Ordinary first derivatives follow from $\partial_\xi=JD$ and differentiation of the equation for $J$. Inductively this converts each order to ordinary derivatives and bounds that order of $J$ as well. Thus the local construction continues up to $W$. These bounds are uniform over the compact original clock, and continuous dependence and interpolation give continuity in $t$ through each spatial order.

Reconstruct (4) of the radial equations from the waist, then $X$ in the common $s$ coordinate. Reflection to negative $r$ is smooth since $a,k$ are even and $p,h$ odd by the reflected system and uniqueness. In particular the position has the prescribed first derivative through the waist.

The principal curvatures are
$$
 \lambda\cot((A+B)/2),\qquad -\lambda\tan((A+B)/2).
$$
Their product is $-\lambda^2$ and the trace is $2\lambda\cot(A+B)$ by the definitions of $m,u$. Hence the absolute values are bounded by 3.285. Moreover
$$
 |h|\le\lambda,\qquad
 |l|=\frac{2\lambda\tan A\tan B}{\tan A+\tan B}\le .054 .
$$
From $Q_r=-ln$, $n_r=hT+lQ$ we get the convenient estimates
$$
 |X-O_t-r e_3|\le .027r^2,\qquad |n-n_0|\le .084|r|. \tag{3}
$$

## Global clearance including the two boundary curves

Write $d$ for intrinsic distance on the belt. A minimizing geodesic in the full metric cylinder remains in the belt. Indeed a minimizing curve exists by compactness of bounded-length paths with bounded starting point after taking constant-speed parametrizations (the metric dominates the flat cylinder). It is a smooth geodesic by local minimality and its radial coordinate satisfies $\ddot r=aa'\dot s^2$. A positive excursion above both endpoints is impossible by convexity there, and a negative excursion below both by concavity. This also proves the assertion for shorter belts.

For $0<d<\pi R$ take the image of such a unit speed shortest path. Its tangent turns at speed at most $3.285<1/R$. Projection on the midpoint tangent gives chord component at least $2R\sin(d/(2R))$, by integration of $\cos(v/R)$ from the midpoint in both directions. Thus the endpoints have distinct images. If both were closest points to a common center at distance $\eta<R$, the center displacement from the first endpoint would have nonpositive dot product with the initial tangent. At the second endpoint the corresponding dot product with the forward final tangent would be nonnegative. These are one-sided optimality conditions and include endpoints on the boundary. Since both tangents are within angle $d/(2R)$ of the midpoint tangent, the chord component above would be at most $2\eta\sin(d/(2R))$, a contradiction.

For the other pairs put $a_*=1.0004>\cosh(\lambda W)$, $b_*=\pi R/a_*$, $c_*=3.285$. Let $\delta$ be the shorter waist arc length and $v$ the radial difference. The straight parameter segment gives
$$
                 d^2\le a_*^2\delta^2+v^2 .
$$
The waist chord has length at least
$$
 B(\delta)=\frac2{c_*}\sin\left(\frac{c_*}{2}\min(\delta,b_*)\right).
$$
For $\delta\le b_*<\pi/c_*$ this is the same midpoint projection proof. On the compact set of pairs with $\delta\ge b_*$ a minimum either has $\delta=b_*$ or is a common normal chord. For a strictly convex closed plane curve with curvature at most $c_*$ a common normal chord has length at least $2/c_*$. The two normals are opposite and integration of the tangent projection on that direction gives at least $\int_0^\pi\sin u\,du/c_*$. This proves the asserted bound.

If $d\ge\pi R$, the two corresponding points on the straight cylinder $O_t+r e_3$ are separated by at least $B(b_*)$. Indeed for $\delta<b_*$ the squared lower bound
$$
 B(\delta)^2+(\pi R)^2-a_*^2\delta^2
$$
is nonincreasing, since $2\sin(c_*\delta)/c_*\le2\delta$. By (3) the actual separation is therefore at least
$$
 B(b_*)-.054 W^2 > .5987 > 2R .
$$
For example use $3.14159<\pi<3.14160$ and the alternating sine series through power eleven for a lower bound. The two distances together prove injectivity and preclude two closest points at any distance less than $R$. Compactness gives the embedding and the stated reach.

## Diameter, inward balls and displacement

Here is a small refinement of the initial waist radius bound in the linked calculation. On the initial quadrant $|O_0|<1.421$. To reproduce it take $N=2048$, $\Delta=\pi/(2N)$, use the initial array from the linked clock, and denote by $\alpha_i$ its normal angle at $(i+1/2)\Delta$. At every grid index $0\le j\le N$ form
$$
 x_j=C\Delta\sum_{i=j}^{N-1}\sin\alpha_i,\qquad
 y_j=C\Delta\sum_{i=0}^{j-1}\cos\alpha_i .
$$
The maximum of $x_j^2+y_j^2$ is between $1.4198^2$ and $1.4203^2$. For a rational check use $\pi=3.14159265358979323846264338327950$ in the sums and Taylor through degree 113 for sine and cosine. Round each trig output to nearest multiple of $10^{-16}$ before using it, including the inner sine evaluations. All arguments have absolute value below 25.14, so $25.14^{114}/114!$ bounds each truncation, and the total effect of truncation, rounding and the indicated approximation to $\pi$ on each coordinate is less than $10^{-11}$. Each partial midpoint sum has error below $.000002$ by the bound 32 for second derivatives from the waist calculation. Every intermediate point is within $C\Delta/2$ of a grid point, giving the claimed enclosure. This also yields from (3)
$$
                |X_0|\le\sqrt{1.421^2+W^2}+.027W^2<1.489.
$$

For the inward balls, the initial planar curve has radius of curvature everywhere greater than $R$. Its inner parallel curve $O_0-R n_0$ has the same outward normals, with positive radius of curvature. Its support in direction $n_0$ is the original support minus $R$, so $|O_0-Rn_0|\le1.421-R$. For $|r|\le .36$ use (3) to obtain
$$
 |X_0-Rn|+R
 \le\sqrt{(1.421-R)^2+.36^2}+.027\cdot.36^2+.084R\cdot.36+R
 <1.49 .
$$
Here the subscript on $O_0,X_0$ indicates the initial time, and $n_0$ in the parallel curve is the corresponding waist normal. This bounds the balls in the **same** initial container before any choice of closed complement.

At $t_*$ the opposite waist labels have the marked lower bound $>.897$ as in the linked calculation. The waist is intrinsically identifiable on the whole annulus. Any essential closed curve has length at least $\int|ds|\ge 2\pi C$ and equality for a regular curve requires $r=0$ everywhere because $a>1$ off the waist. Hence a set congruence between these embedded annuli would identify the waists. Their unsigned planar curvatures as functions of arclength have different absolute first nonconstant Fourier coefficients, which excludes such a congruence. Compactness modulo bounded translations gives positive unmarked displacement.

The two circles at $r=\pm .36$ now have common first form, connection and exact moving frames supplied by (2) above and (4) of the linked radial equations. An attachment must match those data and second derivatives, handle the change from negative to positive curvature, and preserve the global tube across all pairs. No attached cap is claimed.
