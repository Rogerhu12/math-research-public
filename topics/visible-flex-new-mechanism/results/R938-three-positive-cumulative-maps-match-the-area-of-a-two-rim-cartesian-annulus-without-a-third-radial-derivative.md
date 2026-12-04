# Three positive cumulative maps match the area of a two-rim annulus

Fix a cylinder $0\le t\le L$ of angular period $2\pi$. Let $f_0,f_1$ be strictly positive densities for $dt\,du$, with equal total integrals. Assume that both are continuously differentiable, that their first two angular derivatives are continuous, and that they agree on open collars at both ends. On these collars their common value must admit a positive $C^2$ extension to a neighborhood of each chosen smaller closed collar. For a Cartesian annulus given by a $C^2$ radial Hermite position and finitely many smooth angular modes, $f_0=|X_t\times X_u|$ has the required interior regularity wherever the position is immersed. For $f_1$ one can use the density of the fixed target pulled back by an existing positive material registration.

There exists an explicit $C^2$, degree-one, positive-Jacobian diffeomorphism $D$ with $D^*(f_1\,dt\,du)=f_0\,dt\,du$. It fixes both smaller open collars pointwise. When the two densities have the vertical mirror symmetries, the construction preserves those symmetries and the marked axes. Its evaluations use positive one-dimensional integrals and strictly monotone inversions. No radial third derivative of $X$ occurs. The earlier [physical area correction and relative Moser flow](../../visible-flex-larger-amplitude/results/R1190-a-physical-expansion-restores-the-original-area-form-of-the-entire-thick-shell-with-two-finite-moving-caps.md) and [area-corrected three-dimensional caps](R938-released-three-dimensional-caps-with-the-original-pole-to-seam-distance-and-area-form.md) give the area-preserving marking in other constructions. The formulas here address the broken third radial derivative of a single finite complete annulus, keep both prescribed boundary labels, and reduce the inverse to three cumulative maps.

## The intermediate densities

Write $M_i(u)=\int_0^L f_i(t,u)\,dt$. Choose a $C^2$ function $b(t,u)>0$ agreeing with the common density on the chosen end collars and satisfying
$$
                     B(u)=\int_0^L b(t,u)\,dt<\min(M_0(u),M_1(u)).
$$
For existence take slightly larger collars inside the region of agreement. On their complement, away from smooth cutoffs inside the agreement region, take a sufficiently small positive constant. Indeed the common collar contribution with either cutoff is identical for both densities, and the integral of either density over a fixed free interior interval has a positive lower bound uniform in $u$. Choose $h(t)\ge0$, smooth, supported away from those smaller collars with integral one. Then
$$
       s_i(t,u)=b(t,u)+h(t)\big(M_i(u)-B(u)\big)>0.
$$
For fixed $u$, $s_i$ and $f_i$ have the same radial integral. For fixed $t$, $s_0$ and $s_1$ have the same angular integral because the full integrals of $f_0,f_1$ agree. Both intermediate densities equal the prescribed common one on the smaller collars.

For $i=0,1$ define $T_i(t,u)=(v_i,u)$ by
$$
       \int_0^{v_i}s_i(r,u)\,dr=\int_0^t f_i(r,u)\,dr .
$$
The derivative $v_{i,t}=f_i/s_i(v_i,u)$ is positive. Each radial map fixes its entire left and right smaller collar, including the right collar by subtracting its cumulative integral from the common column total. Differentiating its implicit relation twice uses only $f_{i,t},f_{i,u},\int_0^t f_{i,uu}\$, and derivatives of the smoother intermediate density. It therefore defines a global $C^2$ map even at a radial interface where $f_{i,tt}$ is undefined. Next at fixed $t$, define $S(t,u)=(t,w)$ by
$$
       \int_0^w s_1(t,a)\,da=\int_0^u s_0(t,a)\,da .
$$
This $C^2$ angular map is strictly increasing, commutes with a lift by $2\pi$, and is the identity on both collars. The new material map is $D=T_1^{-1}\circ S\circ T_0$. Pulling back the three differentials yields the claimed identity. If the densities are even and $\pi$-periodic, choose $b$ with the same symmetries. Each quadrant has the same angular mass by reflection and the half-turn. Thus the angular primitive based at zero also fixes the opposite mirror axis.

For a continuous family of such data in these derivative norms, with uniform positivity and common collars, one may use the same cutoff functions and a uniformly small constant. Inversion has a positive lower derivative uniformly on the compact parameter domain. The resulting maps and their inverses vary continuously in $C^2$. If the input comes from measured finite donors, equality on the protected collars and equality of total mass require their own checks. A residual on either collar remains an error of the physical input.

## Application to one frozen target and one physical change

For an upper-annulus position $X$ and existing registration $\Psi$, take $f_0=|X_t\times X_u|$ and $f_1\,dt\,du=\Psi^*dA_g$. The mark $\Psi\circ D$ gives the physical map $X\circ(\Psi\circ D)^{-1}$ with the exact target area form. The Euclidean image, normal balls and curvature of the world are unchanged. If two complete physical worlds of a continuous family have areas strictly below and above the fixed target, continuity gives a member with equal area. For an affine interpolation of the two positions, their common origin ball is preserved by convexity. If the entire interpolation is required to consist of embedded degree-one graphs, the azimuth and flow determinants must be bounded throughout the interpolation. Their degrees in the interpolating parameter are at most two and three respectively. The Fourier–Bernstein enclosures on the radial and angular cells can be extended to this single extra interval, or its subintervals. Matching endpoint certificates alone does not establish positivity between the shapes.

After area matching let $H=g^{-1/2}I_Xg^{-1/2}$ use the new material labels. It has determinant one at each point. The remaining maximum relative Gram error at a point is determined by $e=\operatorname{tr}H-2\ge0$:
$$
          \|H-I\|_{\rm op}
          ={e+\sqrt{e^2+4e}\over2}.
$$
In particular the one-part-per-million bound is equivalent to $e\le10^{-12}/(1+10^{-6})$ at every point in the area-matched region. When the true hard collars agree with the target this is a whole-annulus reduction. Neither a small integral of $e$ nor the existence of the area marking certifies that uniform bound.
