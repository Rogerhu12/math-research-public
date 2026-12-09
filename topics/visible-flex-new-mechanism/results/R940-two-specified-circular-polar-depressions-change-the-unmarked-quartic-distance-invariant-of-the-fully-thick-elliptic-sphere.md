# Two explicit polar depressions on the fully thick elliptic sphere

On the [certified fifty-step surface](R940-the-current-entire-elliptic-waist-world-has-a-continuous-metric-and-reach-test-on-its-actual-spline-and-periodic-shoulder-functions.md), take the northern planar polar face $y=H$ with horizontal coordinates $q=(x,z)$. Specify $d=1/8$, $b=1/32$, $a=2^{-18}$ and
$$
 \eta(q)=a\sum_{\sigma=\pm1}\left(1-|q-(\sigma d,0)|^2/b^2\right)_+^3 .
$$
Replace $y$ by $H-\eta$ in the fixed material polar disk and rotate this entire patch by angle $\theta$ about the $y$ axis. Elsewhere use the bare material clock of the original result, which agrees with the rigid polar rotation on the open joining annulus. The time interval is $0\le\theta\le\pi/2$. The following bounds concern this specific profile and phase.

**Geometric certificate.** The two supports are disjoint and contained inside the true flat disk of radius $3/10$. The profile is $C^2$ across each support boundary and depends continuously in $C^2$ on rotation. Its sup height is $a$, gradient norm at most $6a/b$ and Hessian norm at most $30a/b^2$. For a graph over the plane these bound the absolute principal curvatures by $30a/b^2$. At $r=19/20$ the resulting focal ratio is below $.111329$. Both depressions lie strictly on the inward side and have depth smaller than the already embedded inward normal collar, hence remove exactly their subgraph layers.

Let $A$ be the original positive diagonal matrix, $A_h=\max(A_x,A_z)$ and $v=6a/b$. The outward graph normal is $(\nabla\eta,1)/\sqrt{1+|\nabla\eta|^2}$ in horizontal/vertical order. At every point of either depression, for every phase, its support $N\cdot A(X-rN)$ is bounded below by
$$
 \frac{A_y(H-a)-A_h(d+b)v}{\sqrt{1+v^2}}-r(A_y+A_hv^2)>2.19068 .
$$
The numerator of the first term is positive. The actual height satisfies $3.4641872873400<H<3.4641872874152$. Elsewhere the original geometric certificate applies. The same one-matrix global flow theorem gives reach at least $.95$ throughout. All modified bodies lie inside the original body, which is inside the radius-$4.75$ ball. The actual initial diameter is smaller than $9.50$. The unchanged material waist tips still give registered motion at least $3.05$ at $\theta=\pi/2$ in both rigid components.

**An unmarked invariant.** For a solid $B$ set $I_4(B)=\iint_{B\times B}|x-y|^4dx\,dy$. This is invariant under translations, rotations and reflections. Write $E$ for the two removed layers and $R$ for the quarter rotation. The two end solids are $\Omega\setminus E$ and $\Omega\setminus RE$. The two dent self-interactions agree. In the integral of $\int_\Omega |p-y|^4dy$ over the two layers, all terms odd in either horizontal coordinate disappear because $E$ has both coordinate symmetries; no corresponding symmetry is required of $\Omega$. Terms depending only on $|p|$ and $p_y$ agree after rotation. Expanding the remaining quadratic term $4\int_\Omega(p\cdot y)^2dy$ yields
$$
 I_4(\Omega\setminus RE)-I_4(\Omega\setminus E)
 =8\left[\int_\Omega(x^2-z^2)\,dV\right]\left[\int_E(x^2-z^2)\,dV\right].
$$
Roundness of each component about its own center gives the second factor $d^2|E|=d^2\pi b^2a/2$. The result remains valid if the original rounded Fourier shoulder lacks either horizontal mirror.

For the first factor, the divergence of $y(x^2-z^2)e_y$ is $x^2-z^2$. The exact waist cylinder has zero flux. Each centered round planar polar disk contributes zero by its own circular symmetry. On the two finite shoulders the previously certified tangent perturbation $v_0<.000064$ gives $|N_y|\le2v_0/(1-v_0)$. Their total area is at most $2(.08)(2\pi R)(1+v_0)^2$, with $R<3.45$ and $|X|<4.75$; the absolute combined flux is below $.051$. On the full upper free annulus use the actual integrand $y(x^2-z^2)(z_s x_t-x_s z_t)$ in the elliptic angular parameter $t$. Its six-jet enclosure is the original Fourier/spline interval formula, with arbitrary signs of the small end-correction bounds in each quadrant. Reflection of the lower cap is exact. Directed Riemann rectangles over the four oriented quadrant charts and two halves then give
$$
 164.00494 < \int_\Omega(x^2-z^2)\,dV <982.82879,\qquad
 I_4(\Omega\setminus RE)-I_4(\Omega\setminus E)>1.1996289\,10^{-7}.
$$
This difference is a moment in units of length to the tenth power. The positive Hausdorff-orbit displacement follows because a sequence of rigid motions reducing the Hausdorff distance to zero has bounded translations and a convergent subsequence of orthogonal factors. An exact boundary congruence would carry the bounded complementary component to the other bounded component and preserve $I_4$.

The profile, its size and the time interval are fixed. The proof supplies a reproducible full-time geometric and simultaneous motion result on the fifty-step physical object. The free annulus still needs the full common metric. Refinement of a different physical state requires its own tube and moment inequalities.

Source [directed integral](../scripts/r940_price_the_whole_elliptic_body_inertia_and_two_rational_round_polar_dents_by_directed_surface_integration.cpp), trigger 0f973e170e88ec01d490e356d8180580d72147ff, run 48257931132/job 148144178935, artifact 16260284499 (413 bytes, SHA-256 dfb8c3818edd17c98fd7d470e17bc13800283f2d86b4b49f8006b4f32b9e06d3). It reused the earlier actual field.txt from artifact 16258896199. The successful grid had 9696 integration rectangles. The first compile-only job 148142865246 did no integration.
