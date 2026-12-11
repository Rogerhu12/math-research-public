# One orthogonal map tests both area and every material label

Take two closed embedded spheres of equal area \(A\), with spherical coordinate diffeomorphisms \(\phi_i\). Write \(d\sigma\) for round probability area and \(\rho_i\,d\sigma\) for the image of the physical probability area. Let \(k_i\) bound the ratio of the two singular values of \(\phi_i\) in its physical metric. Suppose a material correspondence makes both metrics lie between \((1-\varepsilon)g\) and \((1+\varepsilon)g\) for the same \(g\). Denote its expression in the spherical coordinates by \(H\). The same orthogonal map which passes the centered-area test must pass the material displacement test below.

Use \(\kappa=(1+\varepsilon)/(1-\varepsilon)\), \(k=k_0k_1\kappa\) and \(M'=\kappa\sup\rho_0/\inf\rho_1\). The [centered-area theorem](R940-a-convex-bound-on-the-reciprocal-radius-gives-a-complete-normal-tube-throughout-a-spherical-movie.md#a-quantitative-rotation-test-for-the-centered-area-measures-of-two-approximately-isometric-closed-spheres) supplies a boost \(B\) with parameter at most \(p<1\) for which \(h=B\circ H\) has zero round mean. Use any certified bound \(\eta^2\) on \(\int |dh|^2\,d\sigma-2\). For example, \(k+k^{-1}-2\) always works; the integral conformal-defect bounds in the linked theorem can be smaller. Put
\[
 C=\sqrt{\tfrac14+\tfrac58(1+\sqrt3)^2},\qquad
 L=1+\frac{1+p}{1-p}\sqrt{kM'}.
\]
For every \(0<d\le\pi/3\) one and the same \(Q\in O(3)\) satisfies
\[
 \sup_{x\in S^2}|H(x)-Qx|
 \ \le\ 2p+Ld+\sqrt2\,C\eta+
 \eta\sqrt{2(1+2C^2)\log\!\frac{\sqrt3}{\tan(d/2)}}. \tag{1}
\]
When \(\eta>0\), taking \(d=\min(\pi/3,\eta/L)\) gives a bound of order \(\eta\sqrt{\log(L/\eta)}+2p\) as \(\eta/L\to0\). If \(\eta=0\) only the term \(2p\) remains. The orthogonal factor \(Q\) also satisfies the Wasserstein bound in the linked theorem, with its given centering error allowance.

Indeed the polar factor of the first round harmonics of \(h\) gives \(\|h-Qx\|_2\le C\eta\) in that proof. Since each component of \(Qx\) is a round eigenfunction of eigenvalue two, integration by parts gives the exact identity
\[
 \|\nabla(h-Qx)\|_2^2-2\|h-Qx\|_2^2=\int |dh|^2\,d\sigma-2.
\]
In particular \(\|\nabla(h-Qx)\|_2\le\sqrt{1+2C^2}\eta\). The physical area comparison gives \(|\det DH|\le\kappa\sup\rho_0/\inf\rho_1\) pointwise, and the ratio of the singular values is at most \(k\). Thus \(\operatorname{Lip}(h-Qx)\le L\), with round distance on the domain and chord distance on the target.

Fix any material point \(x\). Let \(m(s)\) be the vector mean of \(h-Qx'\) over the geodesic circle of radius \(s\) about \(x\), with \(x'\) the circle variable. The annulus \([\pi/3,2\pi/3]\) has probability area \(1/2\). Jensen's inequality supplies a radius \(s\) there with \(|m(s)|\le\sqrt2\,C\eta\). Also
\[
 \int_d^s|m'(v)|^2\sin v\,dv\le2\|\nabla(h-Qx')\|_2^2,\qquad
 \int_d^s\frac{dv}{\sin v}\le \log\!\frac{\sqrt3}{\tan(d/2)}.
\]
The triangle inequality bounds \(|h(x)-Qx|\) by \(Ld+|m(s)|+|m(s)-m(d)|\), and Cauchy–Schwarz bounds the last term. Finally \(\sup_y|By-y|\le2p\), proving (1). These estimates also apply by Lipschitz approximation and polar-coordinate integration to a bi-Lipschitz correspondence satisfying the metric bounds almost everywhere. Whenever the bound for \(h-Qx\) is less than 2, the normalized line segment from \(h\) to \(Qx\) is a homotopy, so the orientation sign of \(Q\) agrees with the degree of \(H\).

To apply (1) to the actual witnesses, let \(b\le2\) be its right side truncated at 2 and
\[
 \Delta=2\sqrt{\frac{A\sup\rho_1\,k_1}{4\pi}}\arcsin(b/2).
\]
The physical inverse coordinate map \(Y=X_1\circ\phi_1^{-1}\) has round-to-physical Lipschitz constant at most the square root in this formula, by the determinant and singular-value-ratio bounds. Therefore \(\sup_x|Y(Hx)-Y(Qx)|\le\Delta\). Each sign-restricted material Procrustes displacement changes by at most \(\Delta\): apply the triangle inequality to the supremum over material points for a fixed rigid placement and take the infimum over translations and that sign of orthogonal placement. Thus any motion meeting both material thresholds must have a **single** \(Q\) passing the centered-area comparison and giving both terminal signed displacements at least \(.3D_0-\Delta\) on the true inverse chart. The unknown material map need not coincide with a spherical rotation. This is a necessary endpoint test; a chart choice used to construct a new registered path must still be checked on that path.
