# An intrinsic test on two disks for the complete sphere and its prescribed circle action

Let $F$ be an actual closed embedded sphere with induced metric $h$. Assume the induced metric has at least $C^{1,\alpha}$ regularity and the embedding is $C^2$. On an open cylinder around the equator it has the registered coordinates $(s,y)$, period $P$ in $s$, and metric $ds^2+dy^2$. These hypotheses hold in particular for a smooth candidate for the bare carrier. Geometry of the inserted moving panel is checked separately. Write $\sigma=2\pi/P$. Cut at $y=0$ into the two closed topological disks $D_+$ and $D_-$. On each disk use the boundary orientation in which $s$ increases. The two disks can be oriented independently for this computation.

Solve the single complex Dirichlet problem separately on each actual disk,
$$
\Delta_h U=0,\qquad U(s,0)=e^{i\sigma s}.
$$
All interior choices of material coordinates give the same solution on the physical disk. The convex hull principle gives $|U|\le1$, by applying the real maximum principle to its projections onto all lines. Put $A=\operatorname{area}_h D$ and define
$$
 E=\frac12\int_D |dU|_h^2\,dA_h,\qquad
 M_{pq}=\frac1A\int_D U^p\overline U^{\,q}\,dA_h,\qquad p,q\ge0.
$$

**Criterion.** A registered isometric circle action on the whole sphere which acts on the open cylinder by $(s,y)\mapsto(s+t,y)$ exists if and only if on **both complete disks**
$$
 E=\pi,\qquad M_{pq}=0\quad(p\ne q).
$$
Each energy satisfies $E\ge\pi$. One bounded nonnegative functional of the physical shape can be used by adding the two energy excesses and the two series $\sum_{p\ne q}4^{-(p+q)}|M_{pq}|^2$. Truncating a series after total degree $N$ omits at most $4^{-N}((N+2)/3+1/9)$. Exact vanishing, or a convergence proof for one fixed limiting shape, matters. A finite list of small moments gives a diagnostic.

### Why the criterion is sufficient

Write $U=u+iv$. Stokes and the prescribed boundary give $\int_D du\wedge dv=\pi$. In an oriented orthonormal frame the difference between the Dirichlet energy density and $du\wedge dv$ is one half of a squared Cauchy–Riemann residual. Thus $E=\pi$ implies that $U$ is holomorphic in the complex structure of $h$. Its boundary degree is one. For every point inside the unit disk, the number of preimages counted with positive holomorphic multiplicities is one, by the argument principle. This gives a conformal diffeomorphism of the interiors, without zeros of its derivative. Its boundary derivative has tangential length $\sigma$ and conformality supplies the nonsingular normal derivative.

The normalized pushforward measure $\mu=U_*(dA_h/A)$ has a continuous positive density in the disk coordinates. The moments $M_{pq}$ are its integrals of $z^p\bar z^q$. Rotation multiplies these integrands by $e^{i(p-q)\theta}$. The stated moments vanish precisely when every rotation preserves $\mu$, since polynomials in $z$ and $\bar z$ are dense in the continuous functions on the closed disk. Conformality now makes the whole metric $b(z)|dz|^2$, and $b$ is its area density. It therefore depends only on $|z|$. Each map $U^{-1}(e^{i\sigma t}U)$ is an isometry of the disk.

On either true flat half-cylinder the coordinate $\zeta=e^{-\sigma|y|+i\sigma s}$ is holomorphic in the chosen disk orientation. There $U(\zeta)-\zeta$ is holomorphic and equals zero on the entire boundary circle. Every Laurent coefficient vanishes by integrating on concentric circles and taking the radius to one. Thus the two disk actions agree with the prescribed translation on open collars and glue to one periodic action on the actual sphere. This also gives a whole conformal coordinate without a global nonlinear registration: use $U_+$ on one hemisphere and $1/\overline{U_-}$ on the other, and use the reciprocal chart at its pole. The standard round conformal factor in each unit disk coordinate is $4/(1+|z|^2)^2$. The area density $b$ therefore gives the actual radial target factor $b(z)(1+|z|^2)^2/4$. The material equator and hard clock are preserved exactly.

### Why the criterion is necessary

A registered circle action preserves each hemisphere, its metric and area. Uniqueness for the harmonic equation with the fixed boundary gives $U(I_t x)=e^{i\sigma t}U(x)$. This already proves the moment identities. To check its energy, take one time whose ratio to $P$ is irrational. Its disk homeomorphism has a fixed point by Brouwer, in the interior because its boundary map is a nontrivial rotation. Density of its powers makes this point fixed by the entire action.

In a local isothermal parameter the action is holomorphic. There is a local holomorphic coordinate at the fixed point on which the group acts linearly by rotations. Indeed its character on the tangent is multiplication by $e^{ik\sigma t}$; averaging an initial coordinate vanishing at the point against $e^{-ik\sigma t}$ gives a coordinate with the same nonzero differential and exactly this transformation rule. The character is nontrivial: a finite-order holomorphic germ fixing the point with identity differential is the identity, by looking at its first nonzero higher Taylor term under composition. If the character were trivial, this would hold for all rational rotation times and then for all times by continuity, contrary to the prescribed boundary clock. The harmonic map $U$ has holomorphic Hopf differential $(u_z^2+v_z^2)\,dz^2$ in isothermal coordinates. Equivariance makes this quadratic differential invariant under all the local rotations. No Taylor coefficient of $z^jdz^2$ with $j\ge0$ is invariant. It vanishes near the fixed point and hence on the whole disk. The harmonic functions locally have holomorphic $U_z$ and $\overline U_z$ (the latter denotes $(\bar U)_z$); their product is the Hopf coefficient. The resulting conformal or anti-conformal orientation is fixed globally by continuation and the positive boundary degree. This gives $E=\pi$.

### Quantitative necessary tests for every permitted re-registration of a fixed shape

Suppose some metric $g$ on the same material disk admits the prescribed circle action, has the registered boundary, and satisfies $K^{-1}g\preceq h\preceq K g$, $K\ge1$. This includes a proposed isometry into standard material coordinates after pulling back the target metric with any permitted interior relabeling. In dimension two the Dirichlet energy forms $a_h,a_g$ have the same bound $K^{-1}a_g\le a_h\le K a_g$. The two eigenvalues of the coefficient of $a_h$ measured against $a_g$ are the square roots of the ratios of the two relative metric eigenvalues. The area measures have ratios in $[K^{-1},K]$ as well. In this paragraph $a$ sums the component energies and has no factor $1/2$.

The harmonic solution $U_g$ for $g$ has energy $\pi$ by necessity. The minimum principle therefore gives
$$
 \log K\ \ge\ \log(E_h/\pi).
$$
A second bound makes any one actual area moment usable at a finite tolerance. Put $w=U_h-U_g$, which is zero on the entire boundary. Harmonicity gives
$$
 a_h(w,w)=(a_g-a_h)(U_g,w).
$$
The operator norm of $a_g-a_h$ in the $a_h$ energy norm is at most $K-1$. It follows that $\|dw\|_{L^2(h)}\le(K-1)\sqrt{2\pi K}$. If $\lambda_1>0$ is the first Dirichlet eigenvalue of this physical disk, Poincaré gives $\|w\|_{L^2(h)}\le\|dw\|_{L^2(h)}/\sqrt{\lambda_1}$. The polynomial $z^p\bar z^q$ is bounded by one and has Lipschitz constant at most $p+q$ on the unit disk. Its integral for $(U_g,dA_g)$ is zero when $p\ne q$. Changing the function and then the measure proves
$$
 |M_{pq}|\ \le\ (K-1)\left(1+(p+q)\sqrt{\frac{2\pi K}{A\lambda_1}}\right)\qquad(p\ne q).
$$
For a relative spectral tolerance $\epsilon$ one may safely take $K=(1-\epsilon)^{-1}$. A certified violation excludes the given physical shape at that tolerance for every interior coordinate choice. Discrete disk energies, moments, eigenvalue estimates or omitted high modes require their own error bounds before that conclusion can be used.

The interior measure is essential. A nonradial conformal factor supported away from the seam preserves the harmonic coordinate and every massless boundary Dirichlet-to-Neumann datum of the flat disk while changing its area moments. The two separate observations together recover the entire intrinsic symmetry. These equations characterize candidates and their global distortion. They do not produce a new carrier or establish that the positive and negative hard cores can be completed. The registered cylinder, diameter, continuous normal tube, genuine rigid panel, and freezing a target for subsequent refinement retain their previous requirements. [Fixed-metric curvature formulation and regularity upgrade](R940-one-global-mean-curvature-equation-characterizes-the-frozen-metric-sphere-carrier.md) · [Panel transfer and the two quantitative endpoint tests](R940-the-moving-panel-retains-its-normal-tube-at-smaller-radii-and-its-removed-volume-detects-unmarked-change.md)
