# The joint Gauss remainder in the actual phase-bordered material direction

At the explicit R607 field let \((h,\delta\eta,\delta\kappa,\delta\xi)\) be the continuous R618 response to the original Gauss source, both original gauges and zero phase datum. Include the prescribed scalar pulse in \(h\), and put \(\gamma=\delta\eta\,g+\delta\xi\,d_1\). Along \((v+\lambda h,w e^{\lambda\gamma})\), \(0\leq\lambda\leq1\), the complete Gauss Taylor remainder after its full first differential has material \(H^1\)-dual norm **less than \(1.411532\,10^{-10}\)**. The angular test has arbitrary Fourier support. The statement concerns this one direction, in the original annulus and with both original regular polar rows. [Complete direction and the two cut domains](../results/R628-the-complete-material-domain-of-the-actual-phase-bordered-response.md).

| Functional or domain quantity | Outward bound |
|---|---:|
| Minimum \(W\) on the whole path | \(>.6380516353\) |
| Real scalar and metric increments, separate maxima | \(<.000999135335,\ 1.008664\,10^{-8}\) |
| Gradient and value density \(L^2\) prices | \(<1.403076\,10^{-11},\ 2.053114\,10^{-12}\) |
| Both free annular normal terms | \(<1.136697\,10^{-11}\) |
| Divergence-form bulk including both free normal terms | \(<2.554715\,10^{-11}\) |
| Independent Cartan bulk including its two normal terms | \(<1.230407\,10^{-9}\) |
| Two full nonlinear polar primitives | \(<1.156061\,10^{-10}\) |

**Bulk calculation.** Use all 4,119 material cells and the eight component observations of R628, including the independent matching cell. There \(\|h\|_\infty<2.172776\,10^{-11}\), \(\|h_\theta\|_\infty<5.256119\,10^{-9}\), and \(\|h_\tau\|_{L^\infty_\tau L^2_\theta}<5.21238\,10^{-8}\). The finite cosine evaluation costs at most \(\sqrt{709}\). Its three physical Hessian bounds are .000718505, .000755430 and .00000327936 in radial, mixed and angular order. Intersect these bounds with the complete-domain table on this cell. The cell clocks of both input files agree entry for entry.

Write \(J=W^{-3/2}\), \(F=XC-M^2-KW\). The existing true R607 coefficient envelopes on each cell and the physical frame formulas control the path derivatives \(\dot C,\dot M,\dot X,\dot K,\dot W,\dot F,\dot J\). For example,
\[
 |\dot F|\le|\dot X||C|+|X||\dot C|+2|M||\dot M|
                  +|\dot K|W+|K||\dot W|,\qquad
 |\dot J|\le(3/2)W^{-5/2}|\dot W|.
\]
The coefficient of the scalar gradient in the derivative of the cofactor is bounded by
\[
 A_P=J\{\max(|\dot X|,|\dot C|)+|\dot M|\}
       +|\dot J|\{\max(|X|,|C|)+|M|\}.
\]
In the normal trace replace the two row sums by the Euclidean norms of \((\dot C,\dot M)\) and \((C,M)\). Differentiation of the remaining metric and potential coefficients gives the four positive multipliers in the source's function \(\mathrm{majorants}\). It includes the derivatives of \(w^{\pm2}\), \(u\), \(K\) and the three terms from the derivative of \(F W^{-5/2}\). The \(\delta\kappa\) term is affine through the original frozen column. The true \(\gamma,\gamma',\gamma''\) are bounded on their actual supports. The two outer values of \(\gamma'\) vanish.

For a nonnegative cell multiplier \(f_i\) and a point bound \(b_i\) on the paired component, the actual common energy \(B=(1.080154\,10^{-8})^2\) gives
\[
 \int f^2 |y|^2\le tB+\sum_i |I_i| b_i^2 (f_i^2-t)_+
 \quad(t\ge0).
\]
Each entry of the minimum costs a positive upper bound. The calculation intersects it with the direct cell sum. Taylor integration costs \(1/2\) for the uniform second derivative, separately for the gradient and value controls. Combine their squared \(L^2\) norms, then add both normal traces using the two-end trace norm \(<1.26\). The full derivative acts on the same unknown in both coordinates.

**Independent bulk identity.** Set \(R=2v\), \(D=R-(v_\theta/w)^2\), \(W=D-(v_\tau/w)^2\). In the exact first-derivative Cartan representation the weak coefficients are
\[
 {\cal P}=-(v_\tau C+uW)/(D\sqrt W),\quad
 {\cal A}=(v_\tau M+v_\theta W/R)/(D\sqrt W),\quad
 {\cal V}=w^2\sqrt W/R^2-(v_\tau{\cal P}+v_\theta{\cal A})/R .
\]
The complete integral has gradient coefficients \({\cal P},{\cal A}\), value coefficient \({\cal V}\), and boundary term \(-[{\cal P}\phi]\). Compute the ordinary second Taylor coefficient of each full rational product by the product and power rules on the same path. Both estimates use their own exact pair of normal terms before the smaller whole result is selected.

**True polar rows.** On each physical cut write \(s=w\rho|d_A|\), let \(U\) be the R484 normalized \(1.01^j\)-weighted shape and \(m=|\langle h\rangle|/d_A^2\). Include the actual annular slope in the complete polar input. The upper estimates for \(\|h_\theta\|_{1.01}/s\) and the normalized slope are \(U/(3-1.003)\) and
\[
 U/(3-1.003)+(.0431/3+.0141/.9997)U+
                    (.00027/3+1.001/.9997)m+4.53|\gamma| .
\]
The actual northern scale is bounded by \(1.236|\delta\eta|\), and the southern scale is fixed. The complete joint radii are below .000026409930 and .000145159661. Apply the R597 full primitive remainder with constants 6 and 34 and physical scales \(s_S<.000712,\ s_N<.000128\). The two-end trace estimate includes the mean of each row. These are two additional nonlinear rows in the complete weak form. [Polar Taylor theorem and the two moving normal limits](../results/R597-complete-nonlinear-polar-rows-at-the-cauchy-matched-root.md).

The [calculation](r508_physical_material_integral/r628_joint_gauss_taylor.py) uses the merged real-jet file with SHA256 `1fc79fa774a8a02f9089dff4163fb3554d90ca4c07e95ae16b59415ba3a4325c` and geometry file `fa010596c75d6e4fb28e862ee9626a988d7e102b8807f6bfd4534ed38d022bec`. Run 48246788681, job 148107155205, produced artifact 16257490293, ZIP SHA256 `33d8aa1437d0c935073e37a065fea3a344afbc553988c7f1eb74b7b0bb71fa29`. It contains the two full coefficient tables and the JSON prices above. The job read both current instruction files after the actual pull at 2026-12-09 06:49:28.595257576 UTC, commit `de7900f984e8a2f6691d7df70cebcb5e72cc786f`. A further inverse response and a uniform iteration argument remain to obtain an exact nonlinear solution. [Run receipt](https://github.com/Rogerhu12/math-research-public/actions/runs/48246788681).
