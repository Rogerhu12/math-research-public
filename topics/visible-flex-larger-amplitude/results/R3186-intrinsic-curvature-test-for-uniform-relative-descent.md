# R3186. Intrinsic curvature test for a uniform relative improvement down to zero error

**Sufficient descent criterion.** Use a fixed $C^2$ initial sphere with induced metric $g$. Suppose that up to a null set the sphere is covered by open charts on which $g$ is analytic. Write $k$ for its Gaussian curvature. On the tangent bundle of each chart let $L$ be geodesic differentiation:
$$
 L=v^i\partial_{x^i}-\Gamma^i_{ab}v^av^b\partial_{v^i}.
$$
Form two binary forms of degrees two and three in $v$,
$$
 A=5(Lk)^2-4k L^2 k+16 k^3 g(v,v),\qquad B=LA.
$$
The intrinsic test is that $\mathcal R=\operatorname{Res}_v(A,B)$ does not vanish identically on any connected chart in this cover. The resultant is the five-by-five Sylvester determinant with the nominal degrees, so it also detects a common zero at infinity. Under chart changes nonvanishing is invariant.

Consider a collection of full continuous movies $X_t$ with this initial map. Use the actual peak $E$ of the absolute relative squared-length error over the entire movie, in ordinary units. Require these properties of the collection.

* The closure of all individual frames is compact in spatial $C^2$ and consists of embeddings. The geometry tests have strict uniform margins.
* For $E>0$ the tensors $S=(X_t^*e-g)/E$ over all frames are precompact in spatial $C^1$. At every limit $(X,S)$ with $E\to0$, require a point $p$ and one orientation with $(X-p)\cdot n>0$ on the set of simultaneous $+1,-1$ eigenvalues of $S$ relative to $g$. This is automatic if that set is empty. Uniformly strict star-shapedness also gives the support inequality.
* **Additional hypothesis following [R3202](R3202-singular-transverse-force.md).** In each limiting pair the double set contains no open arc tangent to an active line with nowhere-zero geodesic curvature and with both active normal curvatures zero throughout. The intrinsic test below handles the other branch of R3202.

Then for constants $\epsilon,c>0$, every movie of the collection with $0<E<\epsilon$ has a correction of norm at most $E$ in the uniform spatial $C^2$ norm which keeps the initial map and full time domain, preserves embedding and the required geometry and gives
$$
 E_{\rm new}\le (1-c)E .
$$
In fact at any chosen sufficiently small relative step $\tau>0$ the correction can have norm at most $\tau E$ with decrease at least $c\tau E$. One finite list of spatial fields suffices, with nonnegative piecewise linear weights on a movie-dependent subdivision. The criterion involves only the **initial** curvature, and requires no bound on how fast the maximizing locations or directions vary in time.

## Exact limiting immersions

Take a limiting frame of a sequence with $E\to0$, so $X^*e=g$. At any label mark the $g$-unit vectors on which $S(v,v)=\sigma$, $\sigma=\pm1$. We claim that there exists a spatial variation $V$ with
$$
 2\sigma\,dX(v)\cdot dV(v)<0
$$
on all marks. If there are none take zero.

Otherwise failure gives the signed equilibrium of R2902 by separation on the compact set of signed marks. Here it is essential to keep the normalized limiting tensor for the **marks** even though the true metric error is zero. The positive-area conclusion of R3154 applies. To check the change of hypotheses, the unsigned directions now have physical length one because $X$ is isometric. The positive and negative lines at a double contact are orthogonal and are $C^1$ off the repeated eigenvalue set. One need only use them near their respective simple active sets. In R3114 the product decomposition uses exactly the equilibrium and this local line regularity. A simple active line continues straight until a double contact or a repeated contact of its own sign. The equations, removal of singular masses and cutting of rays in R3154 use these facts, the two separate signs, the strict support inequality on the double set, the singular-force exclusion of R3202 and the sphere identity of R2962. None uses a positive lower bound on the **unscaled** error. Thus there would be a family of straight segments of positive transverse measure in a regular flow box. They are now geodesics of $g$ at unit speed, by isometry.

Restrict the flow to one analytic chart and shorten the segments there. This is possible with positive transverse measure because the interiors have positive area and the exceptional set is null. At almost every selected label use the R3158 argument with neighboring straight images, on a common compact subinterval. The transverse Jacobi length $b$ is positive and $b''+kb=0$. The transverse derivative of the Euclidean image projected perpendicular to the fixed direction of a given segment is affine in arclength along it, by taking difference quotients through selected labels. Consequently $b(s)=|u+sw|$ there for two constant vectors $u,w$ in a plane. The Jacobi equation yields
$$
 k=-|u\times w|^2/|u+sw|^4 .
$$
This includes the parallel and focused cases. If $u\times w=0$, then $k$ vanishes throughout the subinterval, giving $A=B=0$ along it. Otherwise $f=(-k)^{-1/2}$ satisfies $2ff''-(f')^2=4$. Substitution gives $5(k')^2-4kk''+16k^3=0$. This is $A=0$ on the unit tangent, hence $B=0$ by differentiation along the geodesic. In both cases the resultant vanishes on a positive-area subset. Analyticity contradicts the intrinsic test. This proves the claim.

## Uniformity and iteration

The exact limiting pairs with their marks form a compact problem. At each pair choose a successful field of norm at most one. Its first variations are bounded strictly below zero also on all sufficiently near marks of sufficiently near pairs. This follows by compactness of the signed unit directions. Include zero on neighborhoods free of near marks. Take a finite subcover. By subsequence contradiction, for all sufficiently small $E$ and every frame there is a field in this list giving variation at most $-2c$ wherever $\sigma S(v,v)\ge1-\eta$, with common $c>0$ and $0<\eta<1/2$. The cover can be taken open with this property. Include the zero field near the initial frame where $S=0$. Reflection symmetry, when imposed, is preserved by group averaging for symmetric inputs, reserving a constant norm factor if necessary.

Use the time partition argument of R3168 for the actual continuous pairs $(X_t,S_t)$ at the given positive $E$. This gives a field $V_t$ of norm at most one and zero initially. At $X_t+\tau E V_t$ the normalized directional value changes by
$$
 2\tau\,dX_t(v)\cdot dV_t(v)+\tau^2 E|dV_t(v)|^2.
$$
The two coefficients are uniformly bounded. Choose $\tau$ small enough for the quadratic term to cost at most $c\tau$ and for the total change plus $c\tau$ to be below $\eta$. The claimed drop follows on near marks and their complement. The uniform geometric margins persist by the same compact two-point proof as in R3168. Fixing one such step and reducing $c$ gives the first statement.

If the updates remain in the specified collection at a fixed admissible step, the errors decay geometrically and the modifications sum in the uniform spatial $C^2$ norm, yielding a continuous exact movie with the limiting geometry. The test alone does not prove invariance, give the size of the small-error threshold, or place any of the numerical movies below it. In particular the normalized compactness assumption needs control relative to the **shrinking** error.
