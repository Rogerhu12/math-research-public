# A continuum of rolling torus movies with a common material metric and different unmarked images

Take the seven-load torus and the spatial matrix transfer of its harmonic-chart sibling. These are actual integer periodic quintic nets on the same 435 slabs. They have the same endpoints, the same physical material clock, the same early positive scale and the same fixed reference tensor. Only 17 slabs differ. At knot 9 the signed-volume residues of the first and second movies are 57006 and 63185 modulo 65521, whose squares differ. The seven-load torus has a complete rolling radius $r$ equal to one tenth of its proved initial diameter cap, and full relative metric error $U<0.430271$.

Write $X_t$ for this torus, $X_t+V_t$ for the transferred one, and $h(t)$ for the linear interpolant of the indicator of genuinely changed **knots**. The early positive scale is included in both $X$ and $V$. Thus $h=0$ at the two endpoints. A common time factor will apply to every member of the new family.

## The geometric estimate

Suppose the bounds on a changed slab are
$$
 |V|\le vh,\qquad \|dV\|_{G_X}\le ah,\qquad \|\nabla^2_{G_X}V\|_{G_X}\le bh .
$$
If the material straight-coordinate lower singular value of $dX$ is $m$, ordinary coordinate derivative bounds $D_1h,D_2h$ for $V$ and $M$ for the Hessian of $X$ suffice with $a=D_1/m$ and $b=(D_2+D_1 M/m)/m^2$. Indeed the norm of the tangential Christoffel term on two Euclidean unit vectors in the parameter domain is at most $M/m$. On the unchanged slabs $V$ vanishes. In the calculation the initial tangent floor of the original certified world, its upper relative bound $1+2743/8192$, and the new whole-domain lower bound $1-U$ give a common positive $m$. Periodic cardinal derivative identities express the ordinary derivatives as convex combinations of the first and second integer control differences. Combining the knot estimates linearly bounds every intervening time.

For the old chord of length $c<2r$, the intrinsic length of its shortest joining curve satisfies $L\le2r\arcsin(c/(2r))<2c$. Parametrize that geodesic by arc length. Its ambient curvature is at most $1/r$. Write $d$ for the chord and $P d$ for its orthogonal projection onto the initial tangent plane. Taylor's estimate on the geodesic gives
$$
 \big|\Delta V-dV(Pd)\big|\le (b+a/r)h L^2/2.
$$
Here $Pd$ is identified with its unique old tangent vector. The new unit normal annihilates $Pd+\lambda dV(Pd)$. The original remainder is at most $c^2/(2r)$ by the two rolling balls. The new chord has length at least $(1-2\lambda a h)c$. For $c\ge2r$ the new chord has length at least $2r-2\lambda vh$. These two bounds prove injectivity and give the rolling radius of $X+\lambda V$ at least
$$
 r\min\left(\frac{(1-2\lambda a h)^2}{1+4\lambda(rb+a)h},\ 1-\frac{\lambda vh}{r}\right).
$$

Choose $0<\delta$ with $2\delta a<1$ and $\delta v<r$. Let
$$
 q=\max\left(\frac{1+4\delta(rb+a)}{(1-2\delta a)^2},\frac1{1-\delta v/r}\right)-1 .
$$
Both reciprocals of the two radius factors are convex increasing functions of $h\in[0,1]$ for fixed $\lambda\ge0$. The secant bound gives the **same** compensating scale $1+qh(t)$ for every $\lambda\in[0,\delta]$. Consequently the physical movies
$$
 Y_{t,\lambda}=(1+qh(t))(X_t+\lambda V_t)
$$
all have reach at least $r$, and all have the two original endpoints and their verified marked and unmarked motions. Their relative metric error on the frozen reference is at most
$$
 \max\{1-(1-U)(1-\delta a)^2,\ (1+U)(1+q)^2(1+\delta a)^2-1\}.
$$

## Distinguishing the physical images

At knot 9, let $P(\lambda)$ be the signed enclosed volume before the common compensation. The divergence formula makes $P$ a polynomial of degree at most three. The two squared residues prove that it is nonconstant and has a nonzero constant term, since the parent is embedded. Exact signed volumes at $0,1/3,2/3,1$ determine all four coefficients. If $c_m$ is the first nonzero coefficient of positive order, reducing $\delta$ until
$$
 \sum_{i>m}i|c_i|\delta^{i-m}<m|c_m|,\qquad
 \sum_{i>0}|c_i|\delta^i<|c_0|
$$
makes $|P|$ strictly monotone throughout the interval. All members have different absolute volumes at the same knot, including after their common compensation. Hence no pair of these images can be matched by any rigid motion and registration. The interval and its quantitative endpoint separation can be computed directly from the two saved control arrays. The proofs of the input tube and frozen tensor window are in [the two rolling-torus comparison](R940-critical-chords-and-time-dependent-physical-scales-of-two-genuinely-rolling-quintic-tori.md#exact-enclosed-volumes-separate-the-chart-loaded-and-period-loaded-surfaces-by-a-definite-distance).

## Two retained physical endpoint deformations

The independent second-jet repair on the three-world projection, which is a different input, is now fully bound to its original sampling and endpoint test. Its proper initial scale was $16757923/16777216$. Its proved initial diameter cap was $51728501/20000000=2.58642505$. Its two directed marked motions exceed 0.30891606984 and 0.57727621838 times the initial diameter, and its unmarked separation exceeds 0.19221185447 in the stored world coordinates. The comparison on the same finite sites and times changes the parent error 0.3293527967536989 to 0.3186899676004402. All 22 changed slabs passed focal and ordinary two-point tests, and 413 slabs inherit the previous result.

On the coupled inverse-ellipsoid surface the previously saved rational matrices reconstruct choice 3 exactly. The calculation rechecked the initial rolling allowance when released, the full matrix-law inequalities, both marked endpoint bounds and positive unmarked separation. Its common scale is $268358539/268435456$, its certified diameter cap is approximately 2.57789129646, and its rolling radius is at least a tenth of that cap. The directed marked bounds exceed 0.31063542115 and 0.41272106398 times that cap. The fine sampled error is 0.32914483161664243. The minimum sampled error of the donor after optimizing an arbitrary constant spatial scale is 0.3326609988174448. This recovery retains the rational matrices and re-evaluates the two bodies. A continuous-material spectrum bound for that comparison remains open. Run 49034420863, job 150825765085, artifact 16643623454 has SHA-256 `25be15a0afba10c97c7a1981001c6493e500b320f453c8f787c76b262ac41bda`.

## Comparing the harmonic squared-clock movie with its entire constant-scale parent family

The actual retained harmonic torus uses a physical scale with three factors on each registered interval. Its squared value is the common positive constant times a positive linear interpolation of squared knot scales times the square of the known late linear dilation. The product is cubic. Two directed rational material rays impose error greater than 0.32461546655 on the original movie under *every* constant scale, and greater than 0.32200795521 even when the original scale may vary freely with time. On the newly chosen physical law a directed ray gives error greater than 0.32357067940. Its finer sampled estimate of 0.32310864661 missed this ray.

The continuous interval calculation made 823,100,595 visits. The 663/2048 window has 414 remaining boxes. The 2659/8192 window has 402, and 345/1024 has 330. The four terminal counts were 411,643,162, 12, 72 and 330. None of these counts by itself closes a global error window. The reference, geometry and true 435-edge clock are the ones in run 49030107666, job 150811826684, artifact 16644201929 with SHA-256 `fe7f0ac88a94ba775206e36924f441a9403091d27a28425c546f8381a765bd0b`. On the original remaining intervals, the spatial derivative of the moving metric is multiplied by the true cubic. The time derivative also includes the product of the unscaled metric by the derivative of that cubic. Both polynomials have rational Bernstein controls on the physical edge, including the short late ramp.
