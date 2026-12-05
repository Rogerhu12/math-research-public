# Vector area moments and an affine center-velocity functional enclose the area and volume of a whole spatial latitude sphere

**Proved.** Let $X=C(s)+R(s)Q(s,u)$ be an oriented closed sphere, with a periodic angular material variable $u$, a regular interior, and two regular poles where $Q=0$. Suppose $R\in SO(3)$, $C'=Rp$, and $R'=R[\omega]_\times$. Write
$$
 W=Q_s+\omega\times Q,\qquad V=p+W,\qquad D=Q_u\times V,\qquad A=\tfrac12\int Q\times Q_u\,du.
$$
Use $X_u\times X_s$ as the oriented area vector. The full signed volume and intrinsic area are
$$
 {\cal V}=\int\left[p\cdot A+\tfrac13\int Q\cdot(Q_u\times W)\,du\right]\,ds,\qquad
 {\cal A}=\iint |D|\,du\,ds.                                           \tag{1}
$$
For fixed $Q$ and $\omega$ the signed volume is affine in the true center velocity $p$. The absolute volume is an invariant of the unmarked embedded image under all translations and orthogonal transformations.

To verify (1), use the signed flux of the position field divided by three. Periodicity and angular integration by parts give $\int R(Q_u\times V)\,du=-(RA)'$. The center term in the flux becomes $\int p\cdot A\,ds/3$ after integration by parts. The boundary term $-[C\cdot RA]/3$ vanishes at the two poles. The term $\int Q\cdot(Q_u\times p)\,du/3$ contributes another $2p\cdot A/3$. This also identifies precisely the boundary term required for a truncated annulus. The area formula follows by orthogonality of $R$. For two embedded endpoint spheres, distinct absolute volumes imply positive quotient Hausdorff distance. Indeed, if that distance vanished, some sequence of isometries converging uniformly on compact sets would identify the two closed images. Orthogonal parts lie in a compact group, and bounded source and target images bound the required translations. The bounded complementary regions would then have equal volumes.

## Enclosing the norm without differentiating through a square root

For each rectangle $B$ in $(s,u)$ write $\langle\cdot\rangle_B$ for its normalized integral. Jensen's inequality, followed by Cauchy–Schwarz, gives the two true bounds
$$
 |B|\,|\langle D\rangle_B|\ \le\ \int_B|D|\ \le\
 |B|\sqrt{\langle D\cdot D\rangle_B}.                              \tag{2}
$$
Thus the four scalar moments $(D_1,D_2,D_3,D\cdot D)$ provide lower and upper bounds on the physical area, even when the normal direction varies within a cell. If all position sections have angular degree at most seven, $D$ has degree at most fourteen and $D\cdot D$ has degree at most twenty-eight. The angular bin mean is exactly the Fourier interpolation of 57 equiangular values, with the $k$-th coefficient multiplied by $\sin(k\Delta/2)/(k\Delta/2)$ and evaluated at the bin midpoint. The cubic volume integrand is integrated exactly in angle from 43 equiangular values. No spatial development of $C$ or $R$ is needed for either quantity.

For rigorous radial integration on an analytic piece, use a panel of half-width $h$, its concentric complex disk of radius $\rho>h$, and a bound $M$ there on the modulus of the integrand. Any positive unit-mass quadrature rule exact on polynomials through degree $d$ encloses the panel mean with error at most $2M(h/\rho)^{d+1}/(1-h/\rho)$. Expand at the midpoint and use Cauchy's coefficient bound and the triangle inequality for the two positive unit-mass averages. The proof holds in a finite-dimensional Hilbert space and applies directly to the vector moment. The bound also applies to the angular bin mean when it is uniform in the real angle. One can integrate these moments across a true analytic piece even when adjacent pieces have different analytic continuations.

For the [two conjugated rotations of a unit tangent](R939-two-finite-rotations-give-nonplanar-closed-material-latitudes-and-reduce-one-complete-sphere-metric-to-six-spatial-velocities.md), suppose $a$ is constant on a radial piece, the real-variable tangent $e$ has mean zero, and $Q=a\,{\cal I}_u e$ is its centered periodic primitive. The four Euler angles $\alpha_j$ determine
$$
 S=\exp\sum_j|\Im\alpha_j|,\quad
 |e|\le S,\quad |Q|\le a\pi S/2,\quad |Q_u|\le aS,\quad
 |Q_s|\le a\pi S\sum_j|\alpha_j'|/2 .
$$
Each Euler rotation at a complex angle has complex operator norm at most $\exp|\Im\alpha_j|$. Its differentiated factor contributes at most one additional $|\alpha_j'|$. The real angular basis changes remain orthogonal for the real angles used in the integration. The periodic centered primitive has operator norm at most $\pi/2$ on bounded vector-valued functions. These estimates bound $D$, $D\cdot D$ and the integrand of (1) by products and sums. Here $D\cdot D$ is its complex bilinear continuation; on the real axis it equals $|D|^2$.

Finally, suppose two true materials admit registrations with the same positive definite $g$ and relative spectral error at most $\varepsilon<1$. On a two-dimensional material, their area densities relative to $g$ each lie in $[1-\varepsilon,1+\varepsilon]$. Consequently
$$
 \varepsilon\ \ge\ \frac{|{\cal A}_0-{\cal A}_1|}{{\cal A}_0+{\cal A}_1}.
$$
This lower bound allows every choice of both material registrations. It concerns the two specified physical surfaces. A new shape step can change their areas and volumes independently. [Center-reduced spatial family](../notes/2026-12-05-47476173460-eliminating-center-velocities-reduces-the-nonplanar-sphere-error-and-the-endpoint-volumes-separate-after-the-diameter-test-fails.md)
