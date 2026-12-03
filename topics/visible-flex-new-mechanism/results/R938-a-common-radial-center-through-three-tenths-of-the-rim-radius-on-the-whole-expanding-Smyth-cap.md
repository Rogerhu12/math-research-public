# A common radial center through three tenths of the rim radius on the whole expanding Smyth disk

Consider the harmonic-two disk with nonnegative boundary value $\tau$ with physical rim radius $P>0$ and inward slope $0\le V<1$ in the [expanding polar-disk construction](a-complete-even-polar-disk-can-receive-any-expanding-rim-and-both-small-curvature-signs.md). Use its regular radial variable $0\le s\le S$, with $w>\tau$ before its first descending crossing $w(S)=\tau\ge0$. This includes the parabolic and positive-curvature receiving rims. The estimates apply to every such disk already obtained by the shooting or another existence argument. They do not assert a shooting solution for arbitrary prescribed $\tau,V$. Write
$$
 w_{ss}+s^{-1}w_s=-\sinh w,\qquad b=-S w_s(S)=2(1+V),\quad c=S e^{\tau/2}/(2P).
$$
Choose the surface normal $N$ for which $dN$ has positive principal values relative to $dX$ in the interior. The closed material disk admits the single Cartesian center $O=X(0)-N(0)/c$ and satisfies
$$
       N\cdot(X-O)>0.305P,\qquad \kappa_{\max}<2.294/P .
$$
Consequently the entire material disk projects locally diffeomorphically onto the unit sphere from $O$, simultaneously for every signed parallel $X_d=X+dN$, $|d|\le0.30P$. This includes the center, the turning latitude, and the physical rim. The statement gives local regularity and strict signed support across the entire radial interval. A sufficient boundary test for global injectivity follows below.

## A uniform upper bound for the first zero

Let $F(s)=-s w_s=\int_0^s x\sinh w(x)\,dx$. The integrand factor $\sinh w$ decreases, so $F(s)/s^2$ decreases. Hence with $z=(s/S)^2$,
$$
      U(s):=w(s)-\tau\ge\frac b2(1-z)\ge 1-z .
$$
Take $\phi(s)=J_0(js/S)$, where $j<2.405$ is the first positive zero of $J_0$. Both $U$ and $\phi$ are positive, decreasing and convex as functions of $z$ up to their common zero at $z=1$. Indeed $U_z=-S^2 F(s)/(2s^2)$ increases. The Bessel equation gives the same argument for $\phi$, replacing $\sinh w$ by the positive decreasing function $(j/S)^2\phi$. For a convex decreasing function $f$ with $f(1)=0$, the chord inequality gives that $f(z)/(1-z)$ is nonincreasing. It follows that $U\phi/(1-z)^2$ is nonincreasing.

Multiply the radial equations for $U,\phi$ by $s\phi,sU$, respectively, and integrate by parts. Both boundary terms vanish. Since $\sinh(\tau+U)-e^\tau\sinh U=e^{-U}\sinh\tau\ge0$, in the probability measure proportional to $U\phi\,dz$ this gives
$$
          \frac{j^2}{S^2}=\left\langle\frac{\sinh(\tau+U)}{U}\right\rangle
                  \ge e^\tau\left(1+\tfrac16\langle(1-z)^2\rangle\right)\ge 1.1e^\tau.
$$
For the final inequality, in the measure proportional to $(1-z)^2dz$ the functions $U\phi/(1-z)^2$ and $(1-z)^2$ are both nonincreasing, hence have nonnegative covariance by the two-point integral formula. The mean of the second function in that measure is $(1/5)/(1/3)=3/5$. Thus $S e^{\tau/2}<2.405/\sqrt{1.1}<2.294$. The exact disk gives principal curvatures $c(1\pm e^{-w})$, so $\kappa_{\max}\le2c<2.294/P$.

## The support estimate

Put $Z=X-N/c$. In any unit material tangent direction, $dZ$ is tangent to $X$ and has norm $e^{-w}$. Indeed the endomorphism $I-c^{-1}dN$ in the physical tangent frame has eigenvalues $+e^{-w}$ and $-e^{-w}$. Along a unit-speed radial meridian its true arclength and the following two scalar functions are
$$
 dt=e^{w/2}\,ds/(2c),\qquad g(s)=e^{-w/2},\qquad
 f(s)=\cosh(w/2)=(g+g^{-1})/2 .
$$
Thus $|Z_s|=g/(2c)$ and $|N_s|\le f$. Since $Z_x$ is orthogonal to $N(x)$, for $x\le s$ its projection on $N(s)$ is bounded by
$$
 |N(s)\cdot Z_x(x)|\le \frac{g(x)}{2c}
      \sin\!\left(\min\!\left(\frac\pi2,\int_x^s f(y)\,dy\right)\right).
$$
Here $f$ decreases and $g$ increases. For $L\ge0$ the function
$$
 v\longmapsto v\sin\!\big(\min(\pi/2,L(v+v^{-1})/2)\big),\quad 0<v\le1 ,
$$
is nondecreasing. Before the sine is capped, its derivative is at least $\sin z-z\cos z\ge0$ for $z=L(v+v^{-1})/2\le\pi/2$. On the capped part the derivative is one. Taking $L=s-x$ and using $g\le1$ shows
$$
 2c\,|N(s)\cdot Z_x(x)|
       \le \min\{g(x),\ \sin(\min(\pi/2,s-x))\}.
$$
After integration the upper bound is largest when $s=S$, since the integrand and integration range both increase with the terminal $s$. If $S\le1$, its integral is at most $1-\cos1<0.46$. If $1<S<2.294$, on $[0,S-1]$ the convex chord bound for the exponential and $w\ge1-(x/S)^2$ give
$$
 g(x)\le 1-(1-e^{-1/2})(1-x^2/S^2).
$$
Its integral on this first segment is
$$
 (S-1)\left[1-(1-e^{-1/2})
                 \left(1-\frac{(S-1)^2}{3S^2}\right)\right]<0.84.
$$
The bound increases in $S$; substitute $S=2.294$ and $1-e^{-1/2}>0.393$. On the remaining segment the sine bound integrates to $1-\cos1<0.46$. Therefore $2c|N(s)\cdot(Z(s)-O)|<1.30$. We obtain
$$
 N(s)\cdot(X(s)-O)>0.35/c=0.70P/(S e^{\tau/2})>0.305P .
$$
The derivation holds uniformly in the genuine meridian angle. At the center it follows directly from the definition of $O$. For $|d|\le0.30P$, all eigenvalues of $I+d\,dN$ in tangent coordinates are positive and $N\cdot(X_d-O)>0.005P$. These two facts give the asserted regular radial projection of each entire signed parallel, including at regular Cartesian polar coordinates.

## Sufficient one-rim tests for injectivity

Write $\Psi_d=(X_d-O)/|X_d-O|$. For a fixed $d$ it is sufficient that the spherical projection of the physical rim be a regular Jordan curve traversed exactly once. Indeed $\Psi_d$ is a local diffeomorphism in the interior and on a neighborhood of every boundary point, with the domain restricted there to one side. Along the embedded rim this side is consistent. Attach the opposite target spherical Jordan disk along the common rim to the material disk. The resulting map of a topological sphere into the unit sphere is a local homeomorphism, including along the seam. Compactness and simple connectivity of the target make it a one-sheeted covering. Thus $\Psi_d$ identifies the original disk with the corresponding spherical Jordan domain and $X_d$ is embedded.

Separate injectivity for each $d$ allows a further boundary test across all offsets. A convenient sufficient version uses spherical longitude about the known pole direction $N(0)$. Suppose the projected rim avoids both longitude poles, has nonzero longitude derivative, and winds once for every $d$ in the offset interval. Then its latitude is single valued, say $\lambda_d(\varphi)$. The image of the original disk is the side containing $N(0)$, since $\Psi_d(0)=N(0)$. If $d\mapsto\lambda_d(\varphi)$ is monotone for each fixed longitude (either direction, or constant), the feasible offsets for each ray form an interval. At an interior feasible ray of direction $\omega$, its radius $R$ has
$$
                  \frac{\partial R}{\partial d}\bigg|_\omega
                       =\frac1{N\cdot\omega}>0 .
$$
Indeed differentiating $O+R\omega=X+dN$ at fixed ray leaves a tangent vector to the parallel and the explicit $N$. The formula extends to the rim by its regular one-sided inverse. On a plateau of boundary latitudes the same differentiation applies along the rim. The true pole ray is treated in an ordinary spherical chart. On each feasible interval the radius is strictly increasing, so fibers with distinct $d$ do not meet. The longitude, winding and monotonicity hypotheses are boundary tests; this result does not claim they have been verified. Even after these tests, pairs belonging to different pieces of a closed surface require their own control.

There is a second, independent sufficient cross-offset test when the single-valued rim latitude fails to be monotone. At fixed longitude $\varphi$ let $R_b(d,\varphi)$ be the distance from $O$ to the rim point at that longitude. Assume instead that $\partial_d R_b(d,\varphi)\ge\epsilon>0$ throughout the compact offset-longitude cylinder. All the earlier single-offset longitude and winding hypotheses still apply. For any fixed ray off the longitude poles, extend its radius to the infeasible offsets by $R_b(d,\varphi)$. These definitions agree at every transition because there the ray hits the rim at that longitude. The function is locally Lipschitz. In an interior angular chart the true radius has a smooth local continuation across the rim by the regular inverse function theorem, and the exterior branch $R_b$ is smooth. Two such Lipschitz branches glued where they agree remain Lipschitz, even when their switching set has infinitely many components (compare the two values through an intervening transition if they come from different branches). On the open interior feasible offsets its derivative is $1/(N\cdot\omega)\ge1$. On the other offsets the extended function agrees with $R_b$, so its derivative agrees with $\partial_d R_b$ almost everywhere there; this follows at density points of their equality set where both derivatives exist. Absolute continuity gives a lower increment of $\min(1,\epsilon)(d_2-d_1)$. The pole ray is feasible throughout and the opposite ray is always outside because the rim is a single longitude graph and its image is the side containing the true pole. Thus this alternative also suffices to prevent collisions between distinct signed offsets. Neither boundary derivative condition has been assumed for the genuine disk family in the support estimate.
