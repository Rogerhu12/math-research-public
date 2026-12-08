# Full physical area control at the registered waist

Let a $C^2$ embedded sphere consist of $\Gamma\times[-h,h]$ and two reflected closed caps, each attached with its true spatial two-jet. The top cap lies in $y\ge h$ and meets $y=h$ only at its boundary. Write $P=\mathrm{length}(\Gamma)$ and $A$ for the area of the existing upper half. Two elementary global deformations give different controls on $A$.

## Inserting an exact cylinder

Translate the complete upper cap by $\ell e_y$ and the lower cap by $-\ell e_y$, and give the unchanged cross section the height interval $[-h-\ell,h+\ell]$. For $\ell\ge0$ the result is an embedded $C^2$ sphere. The cylinder and the translated cap still have identical two-jets in a common regular collar coordinate (the new seam is locally a translated copy of the old seam). The images of the two interiors and the cylinder interior are disjoint by their height ranges. An increasing smooth reparameterization of the extended collar identifies the new material disk with the original disk, fixes any prescribed inner collar including $|y|\le h$, and translates the outer cap coordinates. One can construct this identification by inserting density $\ell\psi(v)$ in a free collar parameter, with nonnegative smooth $\psi$ of unit integral compactly supported away from the retained collar. Coordinates on the new surface use the collar continued through the new cylinder.

The upper-half area is exactly $A+P\ell$. Every principal curvature is copied from the old surface or from its waist. In particular, the focal upper bound $r\le1/\|S\|_\infty$ is unchanged. For centrally symmetric bodies, a pointwise diameter budget $d$ on the upper cap becomes

$$
 \ell\le\inf_{p\text{ in upper cap}}\left[\sqrt{d^2/4-|X_h(p)|^2}-y(p)\right].
$$

The new cylinder point condition follows from its two boundary circles. For one diagonal positive $B$, the directed support $N\cdot B(F-rN)$ gains precisely $\ell B_{yy}N_y$ on the upper cap. The cylinder has horizontal normal, so its support stays unchanged. Together with the [two-jet full-tube criterion](R940-two-world-jets-and-a-single-positive-linear-flow-give-a-continuous-polynomial-test-for-the-reach-of-a-closed-sphere.md), these scalar tests price the same new sphere and a chosen $r\ge d/10$ for each candidate insertion. They require continuous original field bounds. When the frozen target has nonzero curvature immediately past its prescribed flat part, the newly inserted flat strip must subsequently be available for physical variation. Fixing it permanently would impose an incompatible local curvature.

## Strictly monotone area adjustment on the original registration

Choose a nonnegative $C^1$ function $k(|y|)$ supported in a free height band above $h$ and below the protected polar cap. Require positive physical area where $k>0$ and $q=1-N_y^2>0$. With $b(y)=\int_0^y k(|t|)\,dt$, the global map $(X_h,y)\mapsto (X_h,y+\lambda b(y))$, $\lambda\ge0$, fixes the original material waist pointwise and translates each polar core rigidly. It is a $C^2$ ambient diffeomorphism. On the upper physical surface its area is

$$
 A(\lambda)=\int_{\Sigma_+}\sqrt{1+q[(1+\lambda k)^2-1]}\,dA.
$$

The first derivative of the integrand is $qk(1+\lambda k)/\sqrt{1+q[(1+\lambda k)^2-1]}$. Its second derivative is $q(1-q)k^2/[1+q((1+\lambda k)^2-1)]^{3/2}$. Consequently the area increases strictly and tends to infinity. For any frozen target half-area $A_*>A$ the unique positive area parameter satisfies

$$
 \frac{A_*-A}{\int k\sqrt q\,dA}\ \le\ \lambda_*\ \le\
 \frac{A_*-A}{\int kq\,dA}.
$$

This scalar can be eliminated from subsequent physical variables. Along a differentiable family of surfaces $F(p)$ with the same protected collars, the implicit derivative at a transverse area root is $\lambda'_p=-\partial_p A/\partial_\lambda A$. For a family over time the unique pointwise roots are continuous when the original areas, the slopes, and the fields are continuous and $A_*\ge A(0)$. The new normal tube and the diameter require their own tests on these roots. Total area alone leaves the full nonconstant material density unconstrained.

For the eleventh actual sphere the two numerical half-areas are 104.1953553 and 104.2220124. With $P=18.88105197$ and nominal frozen half-area 107.2131869, they predict insertion lengths about .15984 and .15842. Those numbers diagnose the scale of a proposed physical correction. A directed area enclosure and a simultaneous geometric budget are still required to certify a particular correction.
