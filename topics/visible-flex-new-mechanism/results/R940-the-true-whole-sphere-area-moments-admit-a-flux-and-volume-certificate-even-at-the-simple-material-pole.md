# Certifying whole-sphere moments by an equilibrated flux and two hard disk averages

This gives an error budget for the [simple-pole normalization and full area-variance test](R940-six-world-coordinate-waves-give-a-finite-physical-descent-test-for-the-whole-spherical-area-functional.md). Every integral and norm in the certificate refers to the actual smooth material surface. A computation that only encloses energies on a fixed flat triangulation still requires a comparison with that material metric.

Consider $W=S+C$, with a simple pole at the marked interior point and $S=\chi(z)/z$ on a known hard flat coordinate disk. For both real components choose the constant in $C$ to match the mean of the approximation. The exact regular part satisfies a whole-sphere scalar Poisson equation. Its weak load is $\int\Delta S\,v\,dA$. In its flat source disk the compact angular vector flux
$$
 A_\theta=i e^{-i\theta}(\chi''-\chi'/r),\qquad A_r=0
$$
has divergence $\Delta S$. The source flux may be extended by zero outside its support, so $\int dC\cdot dv=-\int A\cdot dv$. For arbitrary admissible approximations $C_h$ and two-component scalar stream $\psi_h$ on the actual surface,
$$
 \|dC_h-dC\|_{L^2(h)}
 \le \|dC_h+A^\flat-*d\psi_h\|_{L^2(h)}=:\eta .
$$
Indeed $\delta(dC+A^\flat)=0$ and $\delta(*d\psi_h)=0$, so the exact-gradient error is orthogonal to their difference. Let $P_h$ be a valid Poincaré constant for mean-zero functions. This bounds $\|C_h-C\|_2$ by $P_h\eta=:\delta$. For example, if the whole material representation satisfies $\alpha\sigma\le h\le\beta\sigma$ in a known spherical chart, one may take $P_h^2=\beta\sqrt{\beta/\alpha}/2$. Subtract the round area mean as a trial constant, use the round first eigenvalue $2$, compare area measures by $\beta$ and energy densities by $\sqrt{\beta/\alpha}$ to see this directly.

Now assume a known conformal material disk $|\zeta|<a$ about the second marked point $p$, disjoint from the pole, with $d\zeta(T)=1$ and $h=\rho|d\zeta|^2$, $\rho\ge\rho_*>0$ there. Set $A_0=W(p)$ and $B_0=dW(p)T$. Holomorphicity and disk orthogonality give
$$
 A_0=\frac1{\pi a^2}\int_{|\zeta|<a} W\,dA_E,\qquad
 B_0=\frac2{\pi a^4}\int_{|\zeta|<a}\bar\zeta W\,dA_E .
$$
Compute $A_h,B_h$ by the same integrals of $S+C_h$ rather than pointwise differentiation of the numerical map. Then
$$
 |A_0-A_h|\le\delta/\sqrt{\pi a^2\rho_*}=e_A,\qquad
 |B_0-B_h|\le\delta\sqrt{2/(\pi a^4\rho_*)}=e_B .
$$
Additional numerical quadrature errors must be included. Choose $b_*=|B_h|-e_B>0$. Stereographic inversion in chord distance has derivative $2|dw|/(1+|w|^2)$. Along the straight interpolation of the two normalizing coefficients, the whole map $Q={\rm stereo}((S+C-A_0)/B_0)$ and its actual approximate counterpart therefore satisfy
$$
 \|Q-Q_h\|_{L^1(dA_h)}
 \le b_*^{-1}\big[2\sqrt{|M|_h}\,\delta+|M|_h(2e_A+e_B)\big].
$$
This estimate is valid across the singular source since the same $S$ cancels in the graph numerators and the factor $2|w|/(1+|w|^2)\le1$ controls the denominator derivative. The exact map there extends over the simple pole. For every spherical harmonic, multiply the right-hand side by its Lipschitz constant in the round **chord** distance to bound the error of its true area integral. One may use $(\pi/2)\sup|\nabla_\sigma Y_{lm}|$. The same estimate applies to reconstructed finite analytic pressures, after summing the weighted harmonic errors and enclosing the omitted tail. It does not assume that a piecewise affine trial map is already injective; injectivity of the exact uniformizer follows from its degree-one meromorphic construction. When an actual approximate map is to be used as a registration or physical parameter chart, its own orientation and regularity still matter.

A boundary gauge allows a common open free image by fixing the tangent at a regular hard edge. For the disk averages above one needs a genuine known conformal neighborhood across that edge. If such a neighborhood is unavailable, move the normalized point a sufficiently small distance into the fixed hard material, carrying a nonzero tangent there. The now-normalized uniformizers differ by constant affine target maps converging to the boundary-normalized ones uniformly in time as the interior point returns to the edge. For a fixed compact family, the common free ball persists after shrinking it and taking this distance small. The interior 1-jet likewise fixes the connected hard labels at exact zero defect. An explicit global bound must choose the actual shift, its conformal radius, a quantitative common free patch and the true quadrature and flux error. These quantities are distinct from the positive chart and energy checks on a finite mesh.