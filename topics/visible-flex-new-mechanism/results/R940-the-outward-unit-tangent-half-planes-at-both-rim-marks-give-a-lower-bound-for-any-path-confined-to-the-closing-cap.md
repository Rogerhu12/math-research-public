# The two outward tangent half planes constrain every shortest path on the closing cap

Let $C$ be a compact smooth surface with boundary $\Gamma$ in Euclidean three-space. At two endpoints $a,b\in\Gamma$ take the unit boundary tangent $E$ and the unit conormal $S$ pointing **into $C$**. For any world unit vector $w$ define
$$
 A_a(w)=\arccos\sqrt{(w\cdot E_a)^2+((w\cdot S_a)_+)^2},\qquad
 A_b(-w)=\arccos\sqrt{(w\cdot E_b)^2+((-w\cdot S_b)_+)^2}.
$$
These are the least angles to the endpoint velocities allowed for a path staying in $C$, at departure and at reversed arrival. Both lie between zero and $\pi/2$.

Write $r$ for any radius such that the principal curvatures of $C$ and the **space curvature of its boundary curve** are bounded in absolute value by $1/r$. For a length test $\ell>0$, choose $0\le x\le A$ and $0\le y\le B$ with $r(x+y)\le\ell$, where $A=A_a(w)$ and $B=A_b(-w)$. Then the strict inequality
$$
w\cdot(b-a)>\ell-r\big[x-\sin A+\sin(A-x)+y-\sin B+\sin(B-y)\big]
$$
proves $d_C(a,b)>\ell$. The vector $w$ need not be the chord direction. The test still applies when one or both of the endpoint turning intervals would otherwise overlap.

### Why curvature controls the whole shortest path

For a compact smooth Riemannian surface with smooth boundary the obstacle-geodesic regularity theorem gives a continuous unit tangent and one-sided accelerations. On interior geodesic arcs the space curvature is bounded by the norm of the second fundamental form. On boundary arcs it is bounded by the actual space curvature of the boundary. The regularity theorem also handles an accumulation of switches. [Alexander, Berg and Bishop, *Geometric curvature bounds in Riemannian manifolds with boundary*, pp. 704–705](https://doi.org/10.2307/2154294)

There is an elementary verification in the actual Enneper application. The fixed initial hard patch extends past the rim by a nonzero radial collar. In that collar the metric is $ds^2+P(s)^2du^2$ with $P$ strictly increasing. Between consecutive boundary contacts a minimizing segment staying inside the collar has length at least $P(s_q)$ times its total angular change. A shorter rim arc realizes the minimum between its endpoints. Equality forces the whole segment to lie on the rim. Thus between two distinct boundary-contact components the free path must exit the collar. The radial cost of that excursion has a fixed positive lower bound, so a finite minimizing path has only finitely many such excursions. At any junction use a flattened boundary coordinate chart. Two distinct unit tangent limits making a corner can be shortened by replacing a sufficiently small corner segment by its chord inside the coordinate half plane, because the metric there tends uniformly to its value at the junction. The tangents therefore agree. On interior arcs the minimizing path is an ordinary surface geodesic and on rim intervals it has the known boundary tangent. This gives the same global bound $1/r$ for the speed of the tangent on the unit sphere.

Consequently a minimizing path of length $L$ satisfies
$$
 w\cdot(b-a)\le I(L)=\int_0^L
 \min\{\cos((A-t/r)_+),\cos((B-(L-t)/r)_+)\}\,dt .
$$
This upper bound is nondecreasing in $L$: when the upper limit increases, the second integrand bound increases on the old interval and both bounds are nonnegative on the new interval. At $L=\ell$ charge the first $rx$ and last $ry$ intervals separately. Integrating the two cosines gives the asserted price.

For $q=43/40$, $P=q(1+q^2)$ and $\kappa_\Gamma\le\sqrt{(q+3q^3)^2+16q^4}/P^2<1.25$. The relatively smoothed sphere can preserve an open part of the analytic collar at the prescribed rim, with full reach at least $.4299$. All bounds therefore apply with $r=.4299$. They also hold for the limiting continuously prescribed initial sphere by convergence of the metrics in relative smooth approximations. Geodesics are being priced on the closing cap. An arbitrary shortest geodesic on the full material sphere is subject to the separate hard-rim reduction. [The complete initial sphere](R940-the-entire-analytic-Enneper-disk-and-two-real-path-barriers-belong-to-one-certified-thick-initial-sphere.md) · [Hard-rim reduction](R940-the-full-hard-disk-length-test-reduces-exactly-to-its-rim-and-an-Enneper-circle-has-a-uniform-free-near-angle-window.md)
