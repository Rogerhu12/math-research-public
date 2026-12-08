# The cost of a finite number of coordinate chords in a common-metric surface movie

Let \(M\) be a connected closed material surface with a fixed positive metric \(H\). Suppose that throughout an actual movie
\[
 (1-\epsilon)H\ \preceq\ dF_t\,dF_t^T\ \preceq\ (1+\epsilon)H,\qquad 0\le\epsilon<1.
\]
Assume there are \(n\) consecutive time intervals on each of which the **complete registered coordinates** pass through the pointwise affine midpoint of their two endpoint maps. An affine interpolation with any common continuous scalar clock satisfies this assumption. The material coordinates at the three times must be the same. The other clocks and the intermediate spatial immersions can be chosen freely.

Write \(A,B\) for the two endpoint derivative matrices, with tangent vectors stored as rows. The midpoint derivative is \((A+B)/2\). Therefore
\[
 {1\over2}(B-A)(B-A)^T
 =AA^T+BB^T-2\Big({A+B\over2}\Big)\Big({A+B\over2}\Big)^T
 \preceq4\epsilon H .
\]
In particular the restriction of \(F_b-F_a\) to any material path is \(\sqrt{8\epsilon}\)-Lipschitz for \(H\). Adding its \(n\) endpoint increments shows that \(W=F_{\rm end}-F_0\) is \(n\sqrt{8\epsilon}\)-Lipschitz. This yields two separate necessary bounds.

* For a specified pair of material points with half-chord change \(m\), suppose some path in the initial surface between them has length at most \(L\). Then
\[
 m\le n\sqrt{\frac{2\epsilon}{1-\epsilon}}\,L,\qquad
 \epsilon\ge\frac{m^2}{m^2+2n^2L^2}.
\]
* For any terminal material displacement modulo translations and \(O(3)\), suppose the intrinsic diameter of the initial surface is at most \(L_*\). Then
\[
 \delta_{\rm mat}\le n\sqrt{\frac{3\epsilon}{1-\epsilon}}\,L_*,\qquad
 \epsilon\ge\frac{\delta_{\rm mat}^{\,2}}{\delta_{\rm mat}^{\,2}+3n^2L_*^2}.
\]
Indeed a minimal enclosing ball of the displacement cloud \(W(M)\) has a center in the convex hull of at most four contact points. Take their nonnegative convex weights \(\lambda_i\) and radius \(r\). The variance identity gives
\[
 r^2=\tfrac12\sum_{ij}\lambda_i\lambda_j|W_i-W_j|^2
 \le(1-\sum_i\lambda_i^2)\operatorname{diam}(W(M))^2/2
 \le 3\operatorname{diam}(W(M))^2/8 .
\]
Translation by this center is an admissible rigid alignment. Both estimates also used \(d_H\le d_{g_0}/\sqrt{1-\epsilon}\). They allow the initial and terminal images and every intermediate shape to change, provided the hypothesized initial path or intrinsic diameter upper bound, macroscopic witness, and registered affine-midpoint property are retained.

This quantifies a limit of the [fixed 47-segment polynomial torus](../results/R940-an-exact-cropped-periodic-biquintic-torus-has-two-certified-terminal-displacements-and-a-fixed-material-metric-obstruction.md). The exact physical width and marked-chord witnesses of that example are available independently. To price its initial intrinsic diameter, the geometric verifier bounds \(|X_u|,|X_v|,|X_u+X_v|,|X_u-X_v|\) from common Bernstein nets in local unit cells. Edges between adjacent material cell centers use one half of each neighboring upper bound in their respective directed step. A point-to-center allowance is one half the larger of the two diagonal bounds, since the norm of a linear combination is convex over the square of allowed velocities. All weights are rounded upward to integers before shortest paths are taken. For the specified pair an alternative shorter upper bound is the exact-control-polygon length along either periodic material arc at the shared latitude.

There is an accompanying consistency estimate. For any actual family with a common \(H\), a linear interpolation between two true sampled maps has Gram matrix
\[
 (1-a)G_0+aG_1-a(1-a)(B-A)(B-A)^T .
\]
If the tangents are Lipschitz in time in the \(H\) norm with constant \(C\), the relative Gram error of this time interpolant is at most \(C^2\Delta t^2/4\). Thus a refining time mesh can approximate a fixed smooth family. The fixed-\(n\) displacement bound concerns a different quantifier. A time-dependent re-registration can change the affine-midpoint hypothesis even when it leaves every image unchanged.

## Numerical price for the exact cropped initial torus

The initial pass of 48040551000, job 147388571860, used only integer upper edge lengths. Including both arbitrary point-to-center allowances, it gives an initial intrinsic diameter upper bound \(L_* =20768046/2^{20}<19.805953\). The material control polygon connecting the two selected rim marks has length at most \(21188284/2^{20}\), so the intrinsic diameter gives a sharper upper for this pair as well. Substitution of the certified \(m\ge2.8794732\) and \(n=47\) into the pair bound gives \(\epsilon>4.784172\times10^{-6}\). For any terminal marks giving \(\delta_{\rm mat}\ge.3D_0\), the same argument using \(D_0\ge9.4811364\) yields \(\epsilon>3.112099\times10^{-6}\). The latter applies to other complete registered movies retaining these length and diameter bounds, the 47 midpoint conditions and the stated displacement, even if they release every spatial coefficient. For the particular polynomial movie, its separate two-phase tensor witness already gives the larger obstruction \(0.149944823\). Neither estimate constrains a nonlinear temporal family that drops the midpoint conditions. The complete geometric calculation is recorded [with the signed focal and remote-foot certificates](../notes/2026-12-08-directed-full-time-focal-and-first-global-normal-contact-on-the-fixed-cropped-biquintic-torus.md).
