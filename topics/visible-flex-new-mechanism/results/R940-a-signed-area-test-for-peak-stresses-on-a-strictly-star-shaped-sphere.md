# A signed area test for peak stresses on a strictly star-shaped sphere

**Proved.** Consider the [fixed comparison problem](./R940-straight-segments-cannot-hold-a-zero-area-peak-of-the-fixed-metric-error.md) on a smooth material sphere. At each maximizing time separately, write $X$ for the position and $A$ for its first form, with $0<e<1$ the global error. Suppose $X$ is strictly star-shaped about some point (the point may depend on time). It is enough to assume that every **same-sign scalar contact**
$$
                  A=(1+e)g\quad\text{or}\quad A=(1-e)g
$$
has strictly positive Gaussian curvature on $X$. Then one polynomial in time and world coordinates strictly decreases the global error to first order at the same fixed $g$. The same conclusion holds if there are no such contacts. In particular the whole region where the two opposite extreme stretches occur simultaneously may have positive area. No analyticity or size information on the contact sets is required.

The regularities here are $C^2$ for the embeddings, continuously in time, and $C^1$ for $g$. A nonzero obstructing stress on a strictly star-shaped maximizing pose would have to contain a same-sign scalar contact at a nonelliptic point **in its support**. This is distinct from requiring a point of simultaneous opposite contacts.

## A closed vector measure

It suffices to exclude a nonzero equilibrium on a single maximizing pose, by the compact time argument of [whole-time physical descent](./R940-strict-physical-descent-on-the-entire-time-interval-at-one-fixed-analytic-metric.md). Put the star center at the origin and orient the parameter sphere so that $X\cdot(X_1\times X_2)>0$ in positive coordinates. For a putative positive measure of signed active directions let $\lambda$ denote its base pushforward, and let $S^{ij}$ be the signed tensor measure obtained by projecting $\sigma v^iv^j$ with $|v|_g=1$. We have
$$
         \int X_i\cdot W_j\,dS^{ij}=0,\qquad (A-g):S=e\lambda.            \tag{1}
$$
There are no atoms of $\lambda$. Use a test vanishing at a chosen point with arbitrary derivative, cut off at radius $r$ and equal to the original test at radius less than $r/2$. The first derivative stays uniformly bounded. Let $r$ go to zero in (1), use immersion to exclude a tensor atom, then the second identity. Testing with a multiple of the normal gives $\mathrm{II}:S=0$. In the neighborhood of a same-sign scalar contact at strictly positive curvature only its sign can occur and the second form is definite, so the measure is zero there.

Thus in a neighborhood of the compact support the two eigenvalues of $A$ relative to $g$ are distinct. In local smooth coordinates choose $C^1$ unit sections for the larger and smaller eigenvalues. The positive and negative slot masses $\lambda_+,\lambda_-$ multiply precisely the squares of these sections in $S$, with opposite signs.

In oriented charts introduce the vector-valued distributional one-form
$$
      \omega_1=-X_1 S^{12}-X_2 S^{22},\qquad
      \omega_2= X_1 S^{11}+X_2 S^{12}.
$$
Here the tensor density is expressed relative to the coordinate area element. Equivalently contract the divergence-free vector flux $X_i S^{ij}$ into the coordinate area form, so the one-form is global. Equation (1) and symmetry give
$$
                     d\omega=0,\qquad X_1\times\omega_2-X_2\times\omega_1=0 . \tag{2}
$$
For smooth densities the signed area of this form against $X$ is $X\cdot(X_1\times X_2)\det S$. We need the corresponding argument even for measures on curves.

## Averaging without losing the sign

Use an auxiliary round structure on the material two-sphere. Average pullbacks of $\omega$ by rotations within distance $h$ of the identity, using a smooth nonnegative kernel of integral one, supported in that ball and bounded below on the concentric half ball by $c h^{-3}$, above everywhere by $C h^{-3}$. Such kernels follow by rescaling a bump in local rotation coordinates and normalizing against Haar probability. Write $\omega_h$ for the result. It is smooth and closed. For detail, at a point $p$ use local smooth rotations carrying the north pole to $p$ and to a neighboring $q$. Rotations taking $p$ to $q$ are the product of the second rotation, a rotation fixing the north pole, and the inverse of the first. Integration in Haar measure in these coordinates is integration over round area in $q$ and uniform angle in the stabilizer, up to normalization, by invariance. Thus the resulting kernels are smooth also for input measures, and pullback commutes with the exterior derivative in distributions. The corresponding scalar averages $\lambda_{\pm,h}$ of the two densities satisfy
$$
 c h^{-2}\lambda_\pm(B(p,ch))\ \le\ \lambda_{\pm,h}(p)
              \ \le\ C h^{-2}\lambda_\pm(B(p,Ch)).
$$
Indeed the allowed stabilizer interval has length at most $Ch$ and contains an interval of length $ch$ for $q$ in the smaller ball. Constants may change from line to line. Write $\lambda_h$ for their sum. Then
$$
      \int\lambda_h=\lambda(M),\qquad h^2\int\lambda_h^2=o(1).           \tag{3}
$$
The second assertion follows from the upper bound and uniform decay of masses of small balls for an atomless finite measure on a compact space.

Since the sphere is simply connected, $\omega_h=dY_h$ for a smooth vector function normalized by zero mean. Its $L^2$ norm is bounded uniformly. In fact $\|dY_h\|_1$ is bounded by a constant times $\lambda(M)$. The $L^1$ Poincaré bound follows by integrating differences along coordinate segments in rectangles and comparing averages on overlapping rectangles of a finite connected cover. For a compactly supported function in a planar chart, its square is bounded by the product of the integral of $|\partial_1 f|$ on the horizontal line and that of $|\partial_2 f|$ on the vertical line. Integrating and using cutoffs gives the claimed $L^2$ estimate.

In any of finitely many relatively compact smooth charts the second expression in (2) for $\omega_h$ is bounded by $Ch\lambda_h$, as $dX$ changes by $O(h)$ under the rotations. Stokes applied to the global one-form $X\cdot(Y_h\times dY_h)$ therefore gives
$$
                 \int X\cdot(Y_{h,1}\times Y_{h,2})=o(1),               \tag{4}
$$
where the integrand is a coordinate density. Indeed twice the integral has absolute value bounded by $C\|Y_h\|_2 h\|\lambda_h\|_2$.

There is a one-sided pointwise estimate for (4) in units of round area:
$$
 X\cdot(Y_{h,1}\times Y_{h,2})
        \ \le\ -c\lambda_{+,h}\lambda_{-,h}+Ch^2\lambda_h^2 .           \tag{5}
$$
To see this expand the quadratic expression on the two contributing slots in the average, using its symmetric polarization. A slot is a rank-one vector times a covector, with both factors $C^1$ in the foot before pullback, times its positive mass and sign. The polarization on $u\otimes a,w\otimes b$ is
$X\cdot(u\times w)(a_1 b_2-a_2 b_1)/2$. For equal signs both alternating factors are $O(h)$ by the smooth frames and the rotation size. For opposite signs the value on the diagonal of the two feet with identity rotations is strictly negative, by the determinant formula after (2): the two unit directions are transverse, their squares have opposite signs, and the support function is strictly positive. It is bounded away from zero on compact subcharts in the support neighborhood. This persists for all small rotations. A finite cover proves (5). Away from that neighborhood the averages vanish. The calculation is independent of the local choices of signs of the sections.

Combining (3)–(5) proves
$$
                         \int\lambda_{+,h}\lambda_{-,h}\longrightarrow0. \tag{6}
$$
This gives more than mutual singularity. Concentration on a crossing of two lines could be mutually singular without satisfying (6).

## Removing jumps of the characteristic fluxes

Use the $C^1$ coordinates of the [zero-area argument](./R940-straight-segments-cannot-hold-a-zero-area-peak-of-the-fixed-metric-error.md), writing $X_x=aU$, $X_y=bV$ with orthogonal unit vectors. The positive coordinate fluxes $\mu,\nu$ are locally equivalent with bounded weights to $\lambda_+,\lambda_-$ and satisfy
$$
 \partial_x\mu=-(V\cdot U_y)\nu,\qquad
 \partial_y\nu=-(U\cdot V_x)\mu,\qquad
 \partial_x(U\mu)=\partial_y(V\nu).
$$
On compact interior rectangles now use ordinary nonnegative smooth convolutions of radius $\delta$, denoted by subscripts $\delta$. By (6) one has $\int\mu_\delta\nu_\delta=o(1)$ there. Indeed the coordinate convolutions are bounded above by fixed multiples of the respective round averages with $h=C_0\delta$ for sufficiently large fixed $C_0$, using the small-ball lower estimate and local bi-Lipschitz coordinates.

The first two equations give $|\partial_x(\mu_\delta^2)|+|\partial_y(\nu_\delta^2)|\le C\mu_\delta\nu_\delta$. Thus $\partial_x\mu=\partial_y\nu=0$. Explicitly on each horizontal line the oscillation of $\mu_\delta$ is at most the square root of the integral of $|\partial_x(\mu_\delta^2)|$ on the line, by nonnegativity. Its integral in the transverse variable tends to zero by Cauchy–Schwarz. Subtracting a horizontal constant on each line proves the distributional claim. The vertical argument is identical. This square estimate prevents jumps at other singular characteristics.

Moreover $\mu$ and $\nu$ are mutually singular since any common positive submeasure has its smoothed square bounded by the smoothed product, which forces zero mass on every interior rectangle. Consequently $U_x\mu=V_y\nu$ gives $U_x=0$ $\mu$-almost everywhere and $V_y=0$ $\nu$-almost everywhere. At an exposed point of the compact support, the localized test
$$
       W=\chi(|X-Q|^2/2)(UU^t-VV^t)(X-Q)
$$
of the zero-area proof now gives a strictly positive integral in (1). Indeed the derivatives of the matrix factor vanish in the tested components by the two identities just proved. Each remaining component contributes the corresponding positive speed times $\chi$ plus a nonnegative multiple of $\chi'$. The point and cutoff may be chosen exactly as there by translating the auxiliary distance center $Q$. This contradiction proves the assertion.

In particular a positive limiting error with uniform geometric slack and $C^2$ compactness among strictly star-shaped embeddings in the [polynomial-middle search](./R940-one-polynomial-middle-sphere-and-a-stress-alternative-for-global-best-errors.md) requires an actual nonelliptic scalar contact on some limiting maximizing pose. This is a necessity on a limit, not a convergence claim.
