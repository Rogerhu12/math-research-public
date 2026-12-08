# A single scalar test on the full sphere controls its radial metric

Consider a smooth reflected closed physical sphere with a true equatorial waist and a marked pole in each hemisphere, as in the [complete annulus construction](R940-one-whole-normalized-Green-gradient-equation-forces-the-true-polar-and-waist-clocks-and-characterizes-a-fully-interior-physical-minimum.md). The reflection fixes the waist pointwise and exchanges the poles. On the upper disk take the zero-waist Green function with one pole of mass $2\pi$, positive with $u=-\log r+O(1)$ at that pole. Its oriented harmonic conjugate $\theta$ has period $2\pi$; fix the angular phase at the waist. One can equivalently choose the conformal Riemann disk chart with marked pole at its center. Set
$$
q=(\operatorname{sech} u\cos\theta,\tanh u,\operatorname{sech}u\sin\theta),
\qquad P=\frac{\cosh u}{|du|_g}.
$$
Odd reflection of $u$ and even reflection of the angular chart give the full round coordinate sphere. At both poles $P$ extends as the positive conformal factor of this regular coordinate chart, and $g=P^2 g_{\rm round}$ throughout. This construction uses no assumptions on the Green traces at internal cut circles.

For the axial round rotation $\mathcal R=\partial_\theta$ use the full zero-mean Dirichlet dual norm,
$$
2J_{\rm S}=\|\Phi\|_{\dot H^{-1}(S^2)}^2,\qquad
\Phi(\phi)=\int_{S^2}P\,\mathcal R\phi\,dA_{\rm round}.
$$
In upper physical coordinates this work is $\int(\operatorname{sech}u/|du|_g)\,du\wedge d\phi$ with the consistent surface orientation; the same reflected contribution accounts for the lower hemisphere. Thus the conjugate angle is unnecessary for numerical evaluation on a known reflected physical surface. The Riesz solution for the full quantity is even across the waist, hence its upper problem uses zero Neumann data there, modulo the constant mode. Full energy is twice the upper Neumann energy. In an annulus computation the two physical hard pieces must participate in the scalar test; merely replacing the weight on the old zero-test annulus changes both the domain and the boundary condition. The nonrotational part of $P$ vanishes exactly when $J_{\rm S}=0$. The metric then admits the fully registered circle action. In particular it fixes the arclength phase on the equator up to the initial choice, since $P$ is constant on that orbit.

## Explicit uniform error

Suppose $0<m\le P\le M$ on the true sphere, and $[P]_{C^\alpha}\le H_\alpha$ in round distance. For $0<e<\pi$ let $k_e(q,x)=(1-\operatorname{dist}(q,x)/e)_+/Z_e$ with $Z_e=2\pi(1-\sin(e)/e)$. This kernel has integral one and
$$
\|\nabla k_e\|_2=\frac{\sqrt{2\pi(1-\cos e)}}{eZ_e}.
$$
For two points on any latitude choose a covering rotation from the first to the second with angle $|t|\le\pi$. The function $\phi(x)=\int_0^t k_e(R_s q,x)\,ds$, after subtracting its mean, has $\mathcal R\phi=k_e(q,\cdot)-k_e(R_tq,\cdot)$ and norm $\|\nabla\phi\|_2\le\pi\|\nabla k_e\|_2$. Combining the two averages with the Hölder bound yields the full-sphere estimate
$$
\Delta=\sup_{\rm latitudes}\operatorname{osc}P
\le 2H_\alpha e^\alpha+\pi\sqrt{2J_{\rm S}}\,
 \frac{\sqrt{2\pi(1-\cos e)}}{eZ_e}.
$$
This also controls both shrinking polar circles. For fixed regularity bounds the optimized small-energy rate is $O(J_{\rm S}^{\alpha/(2\alpha+4)})$. The target factor given by the longitude mean, $\lambda=(\operatorname{avg}_\theta P)^2$, has relative Gram error at most $2\Delta/m+(\Delta/m)^2$. When it is necessary to preserve the exact flat metric and clock on a hard waist collar at finite error, these bounds alone do not align the given material arclength with the computed nearly axial chart there; an additional clock comparison is required. At exact zero the intrinsic Killing field on the true open flat periodic cylinder is parallel and has no vertical component on the fixed equator. Its period fixes its speed.

If the physical sphere has reach at least $r$, its Gauss curvature satisfies $|K|\le r^{-2}$. The equation $-\Delta_{\rm round}\log P=KP^2-1$ gives an explicit Lipschitz bound. The round inverse Laplacian kernel differentiated in the observation point has norm $\cot(\gamma/2)/(4\pi)$ at round separation $\gamma$. Its integral over the sphere is $\pi/2$. Its vector integral against the constant forcing is zero. It follows that $H_1\le\pi M^3/(2r^2)$. The continuous two-sided bounds on $P$ and a sufficiently accurate *upper* bound for the complete $J_{\rm S}$ are therefore an independent sufficient test for a radial approximation; the small positive two-mesh energies of the earlier annular objective are different quantities. Fixing one single radial target and refining to exactness/solver scale remains a further condition.

The hard metric pieces permit exact extension of the *physical Green potential* from the two already available periodic traces. The waist uses sinh modes and its linear mean, and the polar disk uses the regular powers and its prescribed logarithm. For example in the latter, $t=\log(.07/|\zeta|)$, $b(t)=.07 e^{-t}(1+3C(.07e^{-t})^2)$ is the true conformal arclength per angular radian, and $u=t+$the positive-kernel harmonic extension of the cut trace. In its conformal coordinates, the dual test source on $t>T$ has norm at most
$$
\sqrt{2\pi}\,.07(1+3C\,.07^2)\exp[-\min(u_{\rm cut})-2T].
$$
This follows by Cauchy–Schwarz from $2e^{-u}\ge\operatorname{sech}u$ and the integral of $b(t)^2\operatorname{sech}^2u$; no speed lower bound is used in this tail. Finite quadrature, actual soft geometry, the Green solve, and the remaining Riesz inverse each require their own error analysis. The constrained-local-minimum proof for the zero-test *free annulus* cannot automatically be used for this whole-sphere functional on a class that fixes both hard regions.
