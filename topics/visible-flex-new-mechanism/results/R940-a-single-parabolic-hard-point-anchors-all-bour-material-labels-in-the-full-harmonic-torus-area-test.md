# One marked hard point fixes the Bour registration at an exact common metric

Consider the complete two-torus with the two oriented material periods and its connected open Bour patch. In the patch use the common coordinates \((s,u)\), with metric \(m^2\,du^2+f^2(ds+g'\,du)^2\). Take the two harmonic one-forms with identity periods, integrate to \(U_t:M\to\mathbb R^2/\mathbb Z^2\), and normalize the additive constants by \(U_t(p)=0\) at the same registered material point \(p=(0,0)\). The harmonic maps are single-sheeted conformal coordinate maps into their respective flat marked tori. For example, the complex one-form given by a normalized Abelian differential on a genus-one Riemann surface has no zero, and its normalized real periods give degree one. This construction uses the orientation component of the identity.

Write \(H_t\) for the marked \(2\times2\) Dirichlet matrix. It is positive definite of determinant one in the smooth problem. In \(U_t\) coordinates the actual metric is \(\rho_t(y) H_t^{-1}\), where \(\rho_t\,dy=(U_t)_*(dA_t)\) is the **unnormalized** area measure. Indeed the Dirichlet matrix in isothermal linear coordinates is \(\sqrt{\det g}\,g^{-1}\), unaffected by the conformal scalar, and the coordinate fundamental cell has area one. Thus equal \(H_t\) and equal pushforward measures in this particular anchored chart give exact global isometries \(\Phi_t=U_t^{-1}U_0\). Equality of all Fourier coefficients, including the zeroth, is an equivalent condition on the measures. A smooth family in these coordinates gives the corresponding continuous material registration.

This registration automatically fixes the whole connected hard patch under the actual Bour data. In the coordinate \(s+g\), the Gaussian curvature is \(K=-(f'/m)'/(fm)\). Set \(f=F+b\sin(2u)+c\sin(4u)\), \(d=f'\), and \(w=-\sin u-3h\sin(3u)\), so that \(m^2=d^2+w^2\). The saved exact binary parameters satisfy \(F>0,\ 2b+4c>0,\ 1+9h>0\). At \(u=0\), 
\[
 d=2b+4c,\qquad w=0,\qquad w'=-1-9h,\qquad
 K(0)=0,\qquad K'(0)=\frac{(1+9h)^2}{F(2b+4c)^3}>0 .
\]
The anchored isometry fixes \(p\), and maps a neighborhood inside the hard patch into that patch. In its registered coordinates it is an orientation-preserving local isometry of one smooth metric. Its derivative fixes the nonzero gradient of curvature, hence is the identity. Local uniqueness on geodesics with prescribed initial velocity gives identity on a neighborhood. The set of hard points where the map and derivative equal the identity is relatively closed and also open by the same argument. Consequently it is the entire connected patch. In particular no infinite list of additional circle-trace constraints is needed **at an exact zero of this anchored measure and period test**. A translation that matches density without fixing this same material point does not satisfy these hypotheses. In an approximate calculation the entire hard trace, actual registered Gram and physical marker displacements must still be measured.

## Pointwise physical differential

Let \(x\) be the original two unit-period material coordinates, \(y=U(x)\), \(J=DU\) with output components as rows, and \(g=T T^T,\ T=(F_{x_1},F_{x_2})\). Define
\[
 \eta(y)=\log\sqrt{\det g(x)}-\log\det J(x),\quad
 g_y=J^{-T}g(x)J^{-1},\quad x=U^{-1}(y).
\]
The second identity evaluates the full registered metric of the actual numerical chart even if its finite harmonic approximation has a conformal defect. At fixed \(y\),
\[
 \delta\eta=\delta_x\log\sqrt{\det g}
 -\operatorname{tr}(J^{-1}D\delta U)
 -(J^{-T}\nabla_x[\log\sqrt{\det g}-\log\det J])\cdot\delta U .
\]
The derivatives of \(\sqrt{\det g}\) use the true first and second Cartesian derivatives. For a finite periodic trigonometric potential, the interpolation transpose sends the last two loads to the nodal harmonic potentials. The value load has an extra opposite mass at the anchored node since \(U(x)=x+P(x)-P(0)\). The gradient load is unchanged by anchoring. Two adjoint periodic Poisson solves per time return the shape load through the varying coefficient \(\sqrt{\det g}\,g^{-1}\). Add the direct load \(g^{-1}T\) on the actual tangents at the inverse points. If a second physical scalar maintains the total area, its own area derivative is included by the implicit-function rule. The implementation stores both the exact finite interpolation adjoint and the off-grid full metric in the same coordinate convention.

The pointwise evaluator and adjoint are commit 6ad8614cc37bbc2c3a02fd681f5d933a27a9a9d9, blob e583529b4da6ab11da3d7a52cc286d4a3e7dbb24. The independent physical comparison is commit 99360ae113bc4199890edae51c67af8490b29a40, blob 400d0eed62ea124f1d03ce40510dc6be5516013b.