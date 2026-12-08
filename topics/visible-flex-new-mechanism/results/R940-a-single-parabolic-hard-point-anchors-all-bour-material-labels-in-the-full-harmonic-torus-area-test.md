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

## Physical verification of the anchored differential

On the five saved equal-area physical shapes at pitches \(+.30521428,+.10978504,-.08564420,-.28107345,-.47650269\), compare their actual pulled-back Cartesian metrics at common inverse harmonic coordinates. The two experiments use 47 by 57 and 73 by 85 physical points, and 27 by 31 and 39 by 43 off-grid target points, respectively. At the fine level the pointwise unfiltered log density range is 1.047039756, the marked period relative log peak is .068048415, and the actual full two-dimensional registered log peak is 1.115088138. The largest defect from perfect harmonic conformality at those points is \(3.74604\,10^{-6}\), down from .000117465. The full trace of the hard contact still differs by .10755603 in unit-period coordinates after fixing the single anchor. Thus the finite positive registration does not yet preserve the whole hard strip. The sampled full metric shows much more error than the conformality error of its finite chart.

To check orientation of the finite trigonometric chart, compute its determinant on a fivefold grid. Subtract \(h_1^2\|\partial_1^2 d\|_\infty/8+h_2^2\|\partial_2^2 d\|_\infty/8\) from its lowest node value, where \(d\) is the determinant and the derivative bounds use the full finite Fourier coefficient sum. This is the error of successive bilinear interpolation of a smooth scalar function. Across both grid levels the smallest numerical lower estimate is .2381745. The corresponding eight centered finite differences change the actual Cartesian coefficients, re-solve the full area scalar and both harmonic potentials, and invert the moving chart at the same targets. Their errors against the complete physical derivative range from \(2.40\,10^{-13}\) to \(8.32\,10^{-12}\) in absolute value. These are numerical tests; the determinant comparison did not separately enclose floating-point transform roundoff.

Run 48022361318, job 147326349783, artifact 16150027674, 1,555,264 bytes, SHA256 dbbbcb4f3c66ee8f8aca177104db256e0105f92c76fce96aa9cf6c3389a16fcd. The artifact includes full inverse points, actual positions and metrics, the anchored potentials, every physical gradient and both checks. The five shapes were used to verify this differential; the separate [meridian length certificate](R940-three-equal-area-bour-return-families-have-disjoint-length-windows-for-one-fixed-meridian-homology-class.md) rules out their unchanged thirteen-pitch parent as a common-metric solution.
