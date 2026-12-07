# A genuinely area-preserving continuation of the prescribed disk velocities

Let \(S_0\) be the fixed \(C^4\) nonreal sphere with its induced metric, and use the orientation for which the radial hard tangent \(T\) turns into the positive unit circular tangent \(E\) under the parallel right-angle operator \(J\). In the analytic disk \(g=ds^2+P(s)^2du^2\), set \(h_s=P(s)\) and \(h=0\) at the protected radius \(P_*=3.999\). Then \(J\nabla h=P E\), exactly the material velocity of the prescribed angle shift. It is smooth through the pole by the regular radial polar expansion.

## A fixed extension and all seam jets

In the [genuine regular rim tube](R940-two-complete-cartesian-mcshane-starts-on-the-actual-nonreal-sphere-measure-the-moving-seam-and-the-free-metric-defect.md), let \(\eta(x)\) be the nearest angular parameter, \(C(u)\) the rim, \(T(u)\) the initial unit radial tangent, and
\(\ell=(x-C(\eta))\cdot T(\eta)\).
Write \(n(u)=N\cdot F_{ss}\) on the original rim. With \(P,P_s,P_{ss}\) evaluated there, the exterior collar scalar is
\[
 h_{\rm col}=P\ell+\tfrac12P_s\ell^2+\tfrac16(P_{ss}+P n(\eta)^2)\ell^3 .
\]
Along the native unit radial geodesic from \(u\) through the rim, \(\eta=u+O((s-s_*)^2)\). In the third-order expansion of \(\ell\), all angular-foot terms vanish through order three because \(C'\cdot T=0\) and \(T'\cdot T=0\). Since \(T\cdot F_{sss}=-|F_{ss}|^2=-n^2\),
\[
 \ell=(s-s_*)-\frac{n(u)^2}{6}(s-s_*)^3+O((s-s_*)^4).
\]
The collar scalar therefore has the native value and all first three native radial derivatives on the entire circle. Angular differentiation of the lower-order identities gives all mixed derivatives through total order three. The defining \(C^4\) initial surface agrees with the native surface on an exterior neighborhood of that circle.

Use the degree-seven transition \(f(z)=35z^4-84z^5+70z^6-20z^7\) in squared distance to the rim, constant outside physical radii 0.055 and 0.445. Set the exterior scalar to \((1-f)h_{\rm col}+fU\), where \(U\) is the registered ambient quadratic and compact radial-polynomial combination. Both support radii lie below the certified rim reach. The resulting \(h\) is \(C^3\) on the whole sphere. Its vector field \(V=J\nabla h\) is \(C^2\) and complete. Its flow \(\phi_t\) matches the genuine prescribed material shift on the disk, preserves \(dA_{g_0}\) pointwise, and gives the \(C^2\)-continuous family \(F_t=F_0\circ\phi_t\). Its image is stationary, so its unmarked Hausdorff displacement is zero. It preserves the original geometric reach throughout. This is a material initialization for measuring shear.

## Intrinsic strain and the actual fit

In an oriented orthonormal tangent frame write \(A=\operatorname{Hess}_{g_0}h\). The covariant velocity derivative is \(JA\), and the metric derivative is \(JA-AJ\). Its spectral radius is
\[
 \sqrt{(A_{11}-A_{22})^2+4A_{12}^2}.
\]
For an ambient representative \(U\), the actual surface Hessian is \(D^2U|_{TS_0}+(\nabla U\cdot N)II\), with \(II=N\cdot D^2F_0\). The fit used both independent components of this strain on all 24,335 registered free sites. Its ambient scalar used 218 coefficients. The sampling uses the actual previous world locations and nominal mixed-cell second form; there is no claimed uniform bound for the smoothed surface Hessian from these sampled tensors.

| Measured instantaneous strain | Zero free coefficients | Selected 218-coefficient Hamiltonian |
| --- | ---: | ---: |
| Maximum | 155.5784466 | 11.9585635 |
| Area-weighted RMS | 23.5784649 | 3.8628519 |
| 99th percentile | 119.3813641 | 9.3018902 |

For a physical perturbation of \(3\times10^{-5}\), centered differences on ten selected collar/far sites gave maximum first-derivative error \(1.45\times10^{-9}\) and second-derivative error \(4.52\times10^{-8}\). Differences at three step sizes are in the receipt. The native values used in the registered computation were \(P_s=2.0528340633626376\) and \(K=-0.015132862085072085\). The initial strain comparison does not certify any small finite-time Gram discrepancy.

Run **47785842967**, job **146515723334**, attempt 1, trigger `9e46aed9fdadd40e7a0c2cd82741a387bbbbfe57`, cost 3.764248542 s. Source `2e699527a98f7505460b4234d708e71273455924`, config `1cd29af79907859e4ad426651104d97522c6211a`. Artifact **16043922733**, 746,719 bytes, SHA-256 `00556b43c155b12e8c9468f448b22f01a2a5342881cf60c14b88c60305c8fde3`, contains the complete field, its two cutoff radii, all coefficients, world sensors and measured pointwise strains.
