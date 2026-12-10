# R1576. Compactness of every fixed finite-dimensional second-form search on a closed material surface

**Proved.** Fix a smooth connected closed oriented Riemannian surface $(M,g)$. All second forms below are in material coordinates, with a continuous unit normal. No convexity, curvature-sign assumption, thickness bound or embedding condition is needed. "Closed" is indispensable. In particular a cut from a noncompact realization such as [R1571](R1571-complete-quadratic-radius-saddle-and-closed-shortcut.md) does not qualify.

1. Let $h_i$ be $C^1$ second forms of actual isometric immersions of $(M,g)$ into $\mathbb R^3$. There are no $a_i\to+\infty$ for which $h_i/a_i$ converges in $C^1$ to a **nonzero** tensor. In particular blowup of $\|h_i\|_\infty$ forces the corresponding sup-normalized sequence to have no $C^1$ convergent subsequence.
2. In any fixed finite-dimensional real space $V$ of $C^1$ symmetric two-tensors, the set of second forms so realized is compact. On a material sphere it is precisely the full real algebraic set in $V$ given by Gauss and Codazzi.
3. A polynomial family of second forms, or a finite sum of polynomials times real exponentials in the parameter, cannot give a nonrigid closed motion, even if the immersions are only required on a nonempty open interval. The same applies to a rational formula having any nonremovable real pole, including the point at infinity. In affine dimension at most two, any nonconstant continuous path in the set in (2) must lie on an ellipse, with the entire ellipse realized. The ellipse is a condition on second forms, different from the position pencil excluded by [R1264](R1264-every-exact-single-frequency-circle-pencil-on-a-closed-surface-is-a-rigid-movie.md).

We do not deduce rigidity of a general $C^2$ family, exclude compact nonlinear components, or use a Galerkin cutoff of the angular variable as an exact identity.

## The rank-one limit has complete geodesic generators

Put $A=\lim g^{-1}h_i/a_i$. Gauss gives $\det A=0$, and $A$ is self-adjoint and Codazzi by linearity. On the nonempty set $U=\{A\ne0\}$ take a local orthonormal pair $T,E$ with $AT=0$, $AE=\lambda E$, $\lambda\ne0$. These fields are $C^1$. In
$$
 (\nabla_T A)E=(\nabla_E A)T
$$
the $T$ component shows $\nabla_T T=0$ and the $E$ component gives
$$
 T\lambda=-\lambda\,\langle\nabla_E T,E\rangle .
$$
Fix a unit kernel geodesic on its maximal interval in $U$ and start at an interior point parameterized by zero. This is an intrinsic geodesic in a complete metric. It remains to exclude its exiting $U$ at a finite endpoint.

Start neighboring unit kernel geodesics on a transversal with initial velocity of the transversal $E$. On each compact subarc in $U$ these are the integral curves of the local field $T$, with orientations continued along the arc. This uses only $C^1$ dependence of the initial data and smooth geodesic flow. On self-intersections take the time-parametrized local branches. The normal scalar $J$ of the variation in the parallel $E$ direction satisfies
$$
 J''+K_g J=0,\quad J(0)=1,\quad
 J'=J\langle\nabla_E T,E\rangle .
$$
The last relation follows from commutation of variation and time derivatives and $\nabla_T T=0$. Hence $J\lambda=\lambda(0)$ on the maximal interval. The Jacobi equation has bounded coefficients and finite solutions on every finite time interval; $\lambda$ is also bounded. A finite exit from $U$ would require $\lambda\to0$, impossible. This proves completeness along the entire unit kernel geodesic, not a claim of global smooth orientability of the line bundle.

## A moving eigenline is needed, not just the limiting geodesic

Choose an arc of that geodesic of length $L>\operatorname{diam}_g M$. In a neighborhood of its compact trace, $|\lambda|$ is bounded away from zero. By the spectral gap, the small-eigenvalue lines of $g^{-1}h_i/a_i$ tend to the kernel line in $C^1$ there. For example the projections are the affine polynomials in the endomorphism which take values $1,0$ at the two eigenvalues, and the roots are simple. Integrate their unit fields with the initial signs close to $T$. The curves $\gamma_i$ exist for $0\le s\le L$, stay in the neighborhood and converge in $C^1$ to the chosen arc by ordinary ODE dependence on a finite succession of line charts. Their intrinsic accelerations tend uniformly to zero by convergence of the fields and their first derivatives.

The other eigenvalue of the **unscaled** $g^{-1}h_i$ has modulus at least $c a_i$ on this neighborhood for some $c>0$. Gauss bounds the small eigenvalue there in modulus by $\|K_g\|_\infty/(c a_i)$. Thus for any realizing immersion $F_i$, the Euclidean unit-speed curves $X_i=F_i\circ\gamma_i$ satisfy $\sup|X_i''|\to0$. Testing their chords in direction $X_i'(0)$ gives
$$
 \operatorname{diam}_g M\ \ge\ |X_i(L)-X_i(0)|\ \ge\
 L-\tfrac12 L^2\sup|X_i''| ,
$$
a contradiction. On the fixed limiting arc alone, convergence of $h_i/a_i$ would not have controlled the **unscaled** normal acceleration. This distinction allows even growing off-diagonal terms.

## Finite searches, including the period equations

An unbounded sequence in $V$ would give the excluded nonzero limit by equivalence of norms and finite-dimensional compactness after normalization. For closedness take a convergent sequence of realizable forms. Gauss and Codazzi pass to the limit. On the universal cover integrate the compatible Gauss-Weingarten equations from a fixed initial Euclidean frame and position. For every deck loop the ending frame and position equal the starting ones by continuous dependence along the fixed loop and the equality for all approximants. Thus the limit descends, proving compactness. On the sphere no periods are needed. The linear Codazzi residuals and quadratic Gauss residuals take values in a finite-dimensional span (the images of a basis, its pairwise polarized determinants and the fixed curvature). Taking scalar coefficients there gives finitely many real polynomial equations.

For a real-analytic parameter formula, Gauss and Codazzi continue by the identity theorem wherever the formula continues along the real line. The isometric immersion also continues there: for each fixed loop the frame and translation holonomy are real analytic by the convergent iterated-integral series of the linear frame system in homogeneous coordinates. The series is locally normally convergent after complexifying the parameter. These periods vanish identically where connected to the interval of realization. A nonconstant finite real-exponential polynomial into $V$ is unbounded at at least one real end after grouping identical exponents. A rational formula with a nonremovable real pole is unbounded at a finite boundary of the pole-free interval or at infinity. Both contradict compactness. A constant second form, together with $g$, gives Euclidean congruence on the connected surface by the same frame integration.

Consider a path of affine dimension two in the plane of tensors that it spans. The Codazzi equations hold on the entire plane. The restrictions of the Gauss equations are polynomials of degree at most two in the plane coordinates. If all vanish identically, pick an actual second form $h$ on the path and a nonzero direction $b$ in the plane. Then $\det_g b=0$ and the mixed determinant of $h,b$ vanishes everywhere. The rank-one argument above applies directly to $b$, giving a complete unit kernel geodesic. Along it the mixed determinant says $h(T,T)=0$. This would be an entire straight line in the compact image of the actual immersion. This contradiction does not need period continuation on the plane. If a nonzero equation exists, its zero set is a conic or lower degree. An infinite path on a line gives the entire line by analytic continuation of all equations and periods; boundedness excludes it. For a pair of lines one contains infinitely many path points with finite accumulation (the realized set is compact), giving the same contradiction. On an irreducible nonsingular real conic the image belongs to a connected component. All equations and periods continue along that component from accumulating distinct path values. Only an ellipse is bounded. This also proves the affine-line case without requiring differentiability of the original path.

Consequently in a two-coordinate second-form search there is a useful pointwise gate before any further continuation. Write the surviving ellipse as
$$
 h=h_0+B\cos t+C\sin t
$$
and denote the polarization of $\det_g$ by $D$. Then
$$
 D(h_0,B)=D(h_0,C)=D(B,C)=0,\qquad
 \det_g B=\det_g C,\qquad
 K_g=\det_g h_0+\det_g B.
$$
Where $B,C$ are independent their common determinant is negative, since the determinant form on real symmetric two-by-two matrices has signature $(1,2)$. There the center is either zero or definite. These conclusions do not require that the original motion traverse the whole ellipse nor that the angular parameter be a physical time.

## A refinement for analytic material spheres

In fact if the material surface is a sphere and the plane consists of real-analytic forms in one analytic structure with real-analytic $g$, even the ellipse is impossible. The following argument is local up to the explicit continuation step.

A compact immersed surface has an elliptic point, by comparison at a farthest point from a fixed ambient origin. In the ellipse, $\det_g B=\det_g C\le0$ (in the dependent case both are null or zero). Thus $h_0$ is definite on a nonempty open set. Work on a component of definiteness and choose $h=\pm h_0>0$ there. Both $B,C$ are trace-free relative to $h$. In an oriented isothermal chart for $h$, write $h_{z\bar z}=\Lambda$ and $F=B_{zz}$. On the open set where $B\ne0$, $C_{zz}=\pm i F$ locally by the polarization equations. This set is dense by analyticity. All connection symbols below are those of $g$. Put $a=\Gamma^z_{zz}$, $b=\Gamma^z_{\bar z z}$. The $zz\bar z$ Codazzi comparison for $B$ reads
$$
 \partial_{\bar z}F=bF-\Gamma^{\bar z}_{zz}\overline F .
$$
Applying the same identity to $C$ gives $\Gamma^{\bar z}_{zz}=0$ on the dense set and hence everywhere on the component. Codazzi for $h$ gives $a=(\log\Lambda)_z+\bar b$. If $d=\det_g h$, the volume connection equation gives
$$
 (\log\sqrt d)_z=(\log\Lambda)_z-(a+\bar b)=-2\bar b .
$$
In particular $d^{1/4}F$ is holomorphic. To use the sphere topology one must still prevent degeneracy of $h$ at the edge of this component.

The same connection identities and symmetry of $\nabla^g h$ give
$$
 \nabla_i h_{jk}=\omega_i h_{jk}+\omega_j h_{ki}+\omega_k h_{ij},
 \qquad \omega=\tfrac14\,d_{\rm ext}\log d .
$$
Indeed the pure $zzz$ component vanishes by $\Gamma^{\bar z}_{zz}=0$; the $zz\bar z$ component is $-2\Lambda\bar b$, and conjugation gives the other two. Here $d_{\rm ext}$ denotes exterior differentiation. Along any unit $g$-geodesic with velocity $v$ inside the component, $h(v,v)d^{-3/4}$ is therefore constant.

If the component is proper, choose a small open $g$-ball inside it tangent to the complement at a point $y$: center it sufficiently close to the complement and take the distance to the complement as radius, smaller than the injectivity radius. Approach $y$ along a radius from inside. At these approaching points use two $g$-orthogonal unit vectors making angles $\pm\pi/4$ with the inward radius. For a common short positive time both geodesics stay inside the ball and end in a compact subset of it. This follows by smoothness of distance to the center near $y$ and the strictly negative initial radial derivatives, uniformly near $y$. The two constants of motion are bounded by evaluating them at these endpoints. Consequently $2\sqrt d\le\operatorname{tr}_g h\le C_0 d^{3/4}$ along the approach. This contradicts $d\to0$ required by continuity at a boundary of definiteness. Thus $h$ is definite on the entire sphere with the chosen sign. We now have a global holomorphic quadratic differential with coefficient $d^{1/4}F$ in the complex structure of $h$. It is zero (the square of the canonical bundle on a sphere has degree $-4$). This forces $B=0$, a contradiction.

This final argument uses analyticity only to ensure that on a component of definiteness the nonvanishing locus of $B$ is dense. None of the above proves a no-go result for unrestricted smooth or spatially $C^2$ movies. The [separate fixed-meridian numerical development](../notes/2026-12-10-full-static-polar-gc.md) uses nonlinear angular and radial refinements, not an exact low-dimensional tensor path.
