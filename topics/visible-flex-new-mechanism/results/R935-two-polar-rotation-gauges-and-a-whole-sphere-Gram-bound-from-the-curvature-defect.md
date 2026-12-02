# R935. Two polar rotation gauges turn a small global curvature defect into a whole-sphere physical Gram bound

Use the unit round metric $g_*$ on the material sphere as an auxiliary metric, with area form $dA_*$. Let $X_0:S^2\rightarrow\mathbb R^3$ be a smooth immersion with its own target metric $g=dX_0^Te\,dX_0$, oriented unit normal $n_0$, and oriented second form $B_0$. Write $m,M$ for positive constants with
\[
 m|v|_*\le |dX_0(v)|\le M|v|_* .
\]
Given a smooth candidate symmetric second form $B$, use the relative ambient $\mathfrak{so}(3)$ connection of [R940B11](R940B11-one-mean-curvature-field-on-the-fixed-material-sphere-and-recovery-of-the-full-position.md),
\[
 \Omega_v z=\omega_v\times z,\qquad
 \omega_v=-n_0\times dX_0\!\left(( (B-B_0)(v,\cdot))^{\sharp_g}\right).
\]
Use the Euclidean operator norm for each skew matrix, equal to the Euclidean length of its axial vector. For a matrix-valued one-form use the supremum over unit round material vectors. For a two-form take its value on an oriented round orthonormal pair. Define
\[
 \mathscr F=d\Omega+\Omega\wedge\Omega,\qquad
 f=\|\mathscr F\|_{\infty,*}.
\]
The wedge is the matrix product on form coefficients, so its evaluation on a pair is the commutator. If $B$ is exactly Codazzi, the only component of $\mathscr F$ is a rotation about $n_0$ of magnitude $|\det_g B-K_g|\,dA_g$ on material pairs. Thus $f=\sup|\det_gB-K_g|\,dA_g/dA_*$ in that case. In general $f$ also includes the two Codazzi curvature components. This follows by expressing the Euclidean reference connection on $TM\oplus\mathbb R$ in the global reference frame and replacing $B_0$ by $B$, as in R940B11.

**Theorem.** If $f<1/4$, a smooth field $Q:S^2\to SO(3)$ can be constructed with
\[
 \|dQ-Q\Omega\|_{\infty,*}\le15 f.
\]
Let $Y$ be the componentwise spherical Hodge position with chosen mean and differential equal to the exact part of $QdX_0$. Then
\[
 \|dY-QdX_0\|_{\infty,*}\le15\pi M f,\qquad
 \sup_{v\ne0}\frac{\big||dY(v)|^2-g(v,v)\big|}{g(v,v)}
 \le 2a+a^2,\quad a=15\pi(M/m)f .
\]
The supremum ranges over the entire sphere and all material directions. When $a<1$ the position is an immersion. Large pointwise values of $\Omega$ do not enter these constants. They may affect the numerical integration of the rotations.

## The two regular polar gauges

Let $\theta\in[0,\pi]$ be round colatitude and $\phi$ its longitude. For the north and south poles form $Q_N,Q_S$ by solving
\[
 \partial_\theta Q_i=Q_i\Omega_\theta
\]
along each meridian, with a constant initial rotation at its own pole. Use the northern solution through $\theta=2\pi/3$ and the southern one down to $\theta=\pi/3$. Both are smooth over their starting poles. Indeed the meridian to each point in a cap is its unique radial geodesic from that pole in its normal coordinate disk, smoothly depending on its tangent endpoint vector. The ODE on the rescaled unit parameter interval has smooth coefficients even at the zero endpoint vector.

Set $A_i=dQ_iQ_i^{-1}-Q_i\Omega Q_i^{-1}$, with $(A_i)_\theta=0$. Differentiation at a regular latitude gives
\[
 \partial_\theta (A_i)_\phi=-Q_i\mathscr F_{\theta\phi}Q_i^{-1}.
\]
The angular coefficient vanishes at the starting pole because $\partial_\phi$ is zero there as a material vector. Since the round area element is $\sin\theta\,d\theta d\phi$, integration yields
\[
 |(A_N)_\phi|\le f(1-\cos\theta),\qquad
 |(A_S)_\phi|\le f(1+\cos\theta).
\]
Thus on the portions of the respective caps up to angular distance $2\pi/3$ their round one-form norms are at most $\sqrt3 f$.

On the overlap $T=Q_S Q_N^{-1}$ is independent of $\theta$. Left multiply $Q_S$ by a single constant rotation so that $T(0)=I$ at longitude zero, where the two frames now agree on the whole common meridian. One has
\[
 T_\phi T^{-1}=(A_S)_\phi-T(A_N)_\phi T^{-1},\qquad |T_\phi T^{-1}|\le 2f.
\]
Measure distances in $SO(3)$ by the rotation angle, equivalently by the bi-invariant norm of an axial velocity. Either angular arc may be used to reach a given $\phi$; the shorter has length at most $\pi$. This gives $d_{SO(3)}(I,T)\le2\pi f<\pi/2$. The principal skew logarithm $L(\phi)=\log T(\phi)$ is smooth and periodic, and $|L|\le 2\pi f$.

On rotation angles $r\le\pi/2$ the logarithm differential for a right- or left-trivialized velocity has norm at most two. Indeed the differential of the exponential is the average of conjugations by $\exp(sL)$, $0\le s\le1$, after translating to the identity. On the axial line it acts isometrically. On its perpendicular plane the two singular values are $2\sin(r/2)/r$, obtained by integrating the planar rotations of angles $sr$. Consequently $|L_\phi|\le4f$. The same exponential differential has norm at most one at any real skew input.

Choose a fixed smooth cutoff $\chi(\theta)$, zero near and below $\pi/3$, one near and above $2\pi/3$, increasing between these levels, with $|\chi'|\le6/\pi$. Such a cutoff is obtained by integrating a smooth nonnegative bump of integral one and height at most twice the reciprocal of the interval length. In the middle use
\[
 Q=\exp(\chi L)\,Q_N .
\]
Extend by $Q_N$ on the smaller north cap and by $Q_S$ on the smaller south cap. This is one smooth map, including at the boundaries of the belt and at both poles. In the belt the $\theta$ coefficient of $dQQ^{-1}-Q\Omega Q^{-1}$ has norm at most $|\chi'|\,|L|\le12f$. Its $\phi$ coefficient is bounded by $|L_\phi|+|(A_N)_\phi|\le(4+3/2)f$. Since $\sin\theta\ge\sqrt3/2$ there, the round one-form norm is at most
\[
 f\sqrt{12^2+(11/\sqrt3)^2}<15f.
\]
Outside the belt the previous cap bounds apply. Multiplication by $Q$ is isometric and proves the claimed one-form estimate.

## The true position

Write $\beta=QdX_0$. Symmetry of $B-B_0$ gives $\Omega_u dX_0(v)=(B-B_0)(u,v)n_0$. Therefore the skew-symmetrization in the material slots vanishes. On an oriented round orthonormal pair,
\[
 d\beta(u,v)=(dQ-Q\Omega)(u)dX_0(v)-(dQ-Q\Omega)(v)dX_0(u),
 \qquad \|d\beta\|_{\infty,*}\le30 M f .
\]
Since $S^2$ has no first cohomology, $\beta-dY$ is its coexact part. For a vector-valued one-form on the unit round sphere this part has uniform operator norm at most $(\pi/2)\|*d\beta\|_\infty$. Indeed it is a rotated gradient of the mean-zero Green inverse of $*d\beta$; this scalar source has mean zero componentwise by Stokes. The round Green gradient has $L^1$ norm $\pi/2$ in the other variable. One can check it directly from $|dG|=(4\pi)^{-1}\cot(\theta/2)$ and the round area, and the same bound applies using the Euclidean norm of a vector-valued source. This is the [spherical Hodge estimate](R935-spherical-Hodge-derivatives-and-a-whole-time-material-and-reach-test.md). It gives the asserted bound on $dY-\beta$. Since $|\beta(v)|=|dX_0(v)|$, expansion of the squared norm gives $2a+a^2$. The operator norm of the relative symmetric Gram error equals the supremum of its absolute quadratic values, which includes the mixed components in any orthonormal material frame.

For a smooth time-dependent candidate $B_t$ with a single reference $X_0$, use a fixed cutoff, north base frame and longitude for the southern normalization, and the same mean as $X_0$. If $B_{t_0}=B_0$ and the north base frame is the identity then $Q_{t_0}=I$, $Y_{t_0}=X_0$. The ODE solutions, the logarithm on the displayed open ball, and Hodge projection depend smoothly on smooth data. Continuous dependence in a spatially smooth topology also suffices for a continuous path in that topology. A uniform full-space and full-time $f$ bound therefore proves the stated uniform Gram estimate for these actual positions with the same target metric $g$. The construction does not alone establish the two-point reach bound, the registered motion or an unmarked change of image. Vanishing curvature defect gives an exact primitive. A single positive error level requires its own fixed-metric refinement if accuracy tending to solver tolerance is claimed.

## Comparison with development from the equator

There is a position comparison for an exact continuous version of the equatorial reconstruction used in the Hopf calculation. Start at $\theta=\pi/2,\phi=0$ in the same frame as $Q_N$ and develop along the equator with the true $\Omega_\phi$. Let $M_e$ be its left monodromy. The north gauge has angular defect at most $f$ on the equator; comparison of the two angular developments therefore gives $d(I,M_e)\le2\pi f$. Multiply the equatorial developing frame on the left by $\exp[-\phi\log M_e/(2\pi)]$. The resulting equatorial frame is smooth and periodic, with angular defect at most $f$. Extend it by the meridian ODE towards both poles, denoting the bounded frame away from the tips by $Q_E$.

On each meridian the relative rotation of $Q_E$ and either available cap gauge is constant along $\theta$. At longitude zero both comparisons are the identity. On the equator the angular derivative of each relative rotation has norm at most $2f$. Consequently its distance to the identity is at most $2\pi f$ at every longitude. In the transition belt the interpolation $Q=\exp(\chi L)Q_N$ introduces at most another $2\pi f$. Hence almost everywhere $\|Q_E-Q\|_{\rm op}\le4\pi f$, since the operator norm of a rotation difference is at most its angular distance. The bounded one-forms $Q_EdX_0$ and $QdX_0$ differ by at most $4\pi M f$ in round norm.

For the two zero-mean Hodge positions, integration by parts in the Green formula bounds their uniform position difference by $(\pi/2)4\pi M f=2\pi^2 M f$. This last estimate uses the $L^1$ Green gradient against the difference of the one-forms themselves and remains valid for the merely bounded equator-developed field at the two tips. The whole-sphere differential estimate in the theorem pertains to the smooth two-cap gauge. Passing from a sampled equatorial development or a finite spherical expansion to these continuous positions requires its numerical and spectral errors.
