# R1930. A top harmonic cannot start inside a monotone portion of a static clock band

**Proved.** Let $P$ be a $C^2$ immersion on a connected band with $g=ds^2+\rho(s)^2dq^2$, $\rho>0$, $q\bmod 2\pi$. Use the second fundamental coefficients $a,b,c$ in the orthonormal frame $\partial_s,\rho^{-1}\partial_q$. The following conclusions hold.

* Where $\rho'$ is nowhere zero on an interval, if $a,b,c$ are trigonometric polynomials of $q$ at **each** $s$, their joint angular degree is constant on that interval. No common bound is needed. This also holds on any interval where $\rho'$ is identically zero.
* Suppose the degrees are locally bounded on the band. If a single orbit has the position and first jet of a rotational parametrization with $q$ its rotation parameter, then the whole band has the **same** axial equivariance. The orbit may be a boundary orbit. In particular this applies at a circular port in a planar collar. No hypotheses on the zero sets of $\rho'$ or $K$ are needed in this version.
* For the second conclusion it suffices to have finite angular degree separately at each $s$ if the critical set of $\rho$ is locally a finite union of intervals and points. This follows from the first assertion and continuity. The assumptions on degree all hold in particular for the corresponding degree condition on the three Cartesian components of $P$ with locally uniform bounds. In fact differentiation and the normal $P_s\times P_q/\rho$ preserve local finiteness under such bounds. A latitude-dependent phase shift does not affect finiteness.

The [closed-sphere proof in R1238](R1238-a-nonaxisymmetric-static-isometric-sphere-with-rotational-metric-needs-infinitely-many-angular-frequencies-in-its-second-fundamental-form.md) supplies the top harmonic identity below. Its endpoint argument needs two ends and a common highest mode. Here the issue is pointwise finite spectra on a single band, with no pole at either end. Neither the Cartesian finite-spectrum assumption of [R1513](R1513-finite-true-angular-spectrum-axis-continuation.md) nor the finite scalar height of [R1676](R1676-single-circle-rigidity-from-finite-angular-height.md) is assumed. Recovering positions by integrating a frame with polynomial coefficients need not preserve finite Fourier degree.

These assertions concern the static surface with a continuously sliding material action. They include nonplanar latitude orbits. They do not assert that numerical Fourier approximations to an infinite series have an error bounded away from zero uniformly in degree.

## The top mode

Use either continuous orientation and $k=\rho'/\rho$. The equations are
$$
 ac-b^2=-\rho''/\rho=K(s),\qquad
 b_s=a_q/\rho-2kb,\qquad c_s=b_q/\rho+k(a-c).
$$
They hold distributionally at this regularity. For instance, mollify the immersion in a local chart and take Gauss in lowered indices, with second derivatives of metric components plus products of first derivatives contracted with the inverse metric. The products converge locally uniformly, and the linear second derivatives converge in distributions. For the displayed metric this gives $-(\rho^2)''/2+(\rho')^2=\rho^2(ac-b^2)$. In particular $\rho$ is $C^2$. The lowered Codazzi identities pass by the same procedure, with linear derivatives of continuous second forms. Fourier projection gives ordinary $C^1$ coefficients for $b,c$ in $s$, even though a derivative of $a$ in $s$ has not been assumed.

On an interval of degree bounded by $n>0$, call the coefficients at $+n$ of the three entries $A,B,C$. Taking frequency $2n$ in Gauss and $n$ in Codazzi gives
$$
 AC=B^2,\qquad B'=inA/\rho-2kB,\qquad C'=inB/\rho+k(A-C).
$$
Where $B\ne0$ put $z=C/B$. Then $z\ne0$, $A=B/z$ and cancellation of both angular terms gives
$$
 z'=k(z+1/z),\qquad 1+z^2=\lambda\rho^2,\qquad
 B'=(in/(\rho z)-2k)B
$$
for one complex constant $\lambda$ on that component.

At any finite endpoint in the band with $k\ne0$, either $|z|$ stays bounded below or $z^2$ has a simple zero, so $1/z$ is integrable up to that endpoint. The linear scalar equation precludes $B$ tending to zero there. For identically zero $k$ on the interval, $z$ is constant and the same conclusion holds at either endpoint. Thus on either kind of interval $B$ either never vanishes or vanishes identically. In the latter case $A=0$ and $\rho C$ is constant. Consequently a highest positive mode present anywhere persists at every point of such a bounded-degree interval, also up to an included endpoint of the indicated kind. Degree zero here includes the vanishing form.

## Pointwise finiteness

Work within either kind of interval. The relatively closed sets $E_j$ on which all coefficients above degree $j$ vanish cover the interval. The union $U$ of their relative interiors is open and dense by Baire's theorem. On $U$ the degree is locally constant by the top-mode argument, hence constant on each connected component. If $D=I\setminus U$ is nonempty, apply Baire to the locally compact space $D$ to get a relative open subinterval $J$ meeting $D$ with $D\cap J\subset E_j$ for some $j$. Each component of $U\cap J$ has at least one endpoint in $D\cap J$. Its constant degree persists to that endpoint by the preceding calculation, using continuity for the upper bound there. Hence it too has degree at most $j$. This puts $J$ in $U$, a contradiction. This argument does not require taking derivatives of a highest-mode index.

## Continuation through arbitrary critical sets under a local bound

At the prescribed orbit the first jet already determines $b,c$ via its tangential derivatives. Hence $b=0$ and $c$ is constant there. If $c$ vanishes, $k$ is nonzero by the circle curvature. On that neighborhood the top-mode calculation rules out $B$ identically from its zero initial value, then $A=0$ and $C$ vanishes by its own initial value. Descending in degree establishes invariance, including that of $a$ at the initial orbit. If $c$ is nonzero, invariance there is immediate from Gauss.

Propagate the initial axial action, including the first jet and invariance of the second form. The set where these data agree with that action is closed. At a point with $k\ne0$ the top-mode calculation gives independence of $q$ on a neighborhood. At a point with $k=0$ on the continuing orbit the ambient circle has radius $\rho$ for unit winding, and its geodesic curvature is zero. Thus $|c|=1/\rho$ there. In a neighborhood with degree bounded by $n$, solve
$$
 a=(K+b^2)/c
$$
and substitute in the last two equations, projecting the right sides to degrees at most $n$. This is a finite-dimensional ODE for the coefficients of $b,c$ with continuous $s$ dependence and locally Lipschitz state dependence wherever $c$ is bounded away from zero on the circle. Every angular translate solves this same ODE with the same initial data, hence agrees with the original. This proves invariance of all three coefficients on the neighborhood, without dividing by $\rho'$.

In either case compare $P(s,q+\tau)$ with the prescribed ambient rotation of $P(s,q)$. Their frames agree on the known orbit. For each $q$ the frame equations along $s$ are one linear system with the same coefficients for both frames. Integrating this system and then $P_s$ proves equivariance locally. The continuing set is therefore open as well as closed. In particular the clock construction with a genuinely noncircular middle and a rotationally matched port must leave these finite-degree classes, even with complete freedom to bend individual latitudes out of their planes.
