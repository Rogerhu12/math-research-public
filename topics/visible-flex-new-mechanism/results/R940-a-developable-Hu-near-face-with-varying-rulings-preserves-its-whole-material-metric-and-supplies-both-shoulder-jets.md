# A developable near face with variable rulings on the actual Hu elbow

The near face of the changed Hu initial meridian has the Euclidean material metric \(ds^2+dz^2\) for \(|s|\le .4, |z|\le .032\). This construction keeps that metric at every phase and allows a spatially varying mixed second form. It joins the face to both actual shoulders of the [relative-pose movie](../computations/20261212-hu-nine-physical-rigid-poses-and-direct-seventeen-time-tube-pricing.json).

Take real functions \(n(u),a(u)\) and an oriented orthonormal frame satisfying
\[
 C'=E_1,\quad E_1'=nN,\quad E_2'=naN,\quad N'=-n(E_1+aE_2).
\]
Fix the pose at \(u=0\) from the moving original central line. For each true material point solve \(s=u-za(u)\) and put
\[
 Y(s,z)=C(u)+z[E_2(u)-a(u)E_1(u)].
\]
On the full real longitudinal line the fitted functions are polynomials in \(\tanh(u/.4)\). Their recorded coefficient bound gives \(|a|\le .35\), \(|a'|\le1.2\) at every time, including the interpolated times. Thus for \(|z|\le .352\) the material equation is strictly increasing onto the real line. Since \((E_2-aE_1)'=-a'E_1\), implicit differentiation gives \(Y_s=E_1\), \(Y_z=E_2\). The second form in the same material frame is
\[
 \frac{n}{1-za'}\begin{pmatrix}1&a\\a&a^2\end{pmatrix}.
\]
These identities are exact for the frame ODE. In particular the near face is an isometric immersion for the whole continuous clock with both its orthogonality and its two lengths fixed. The spatially varying mixed curvature changes the boundary data of the [directed zero-mixed-curvature obstruction](./R940-the-half-opened-Hu-cylinder-forces-a-curvature-excess-on-a-causal-sector-for-every-C2-exact-isometric-ramp.md). This local formula establishes no all-pairs thickness for the closed caps.

At 17 times the source measures the signed derivatives of the orthonormal tangents along the actual central line of the nine-pose world. It fits the curvature and ruling slope in five functions of \(\tanh(u/.4)\) and interpolates their coefficients. The factor \(n=-\kappa_{\rm front}(1+d)\) keeps the actual initial circular curvature and final straight line. On both shoulders a quintic cutoff subtracts the old middle-time near-face displacement and installs the difference between the ruled face and the old exponential planar extrusion. Its value is one on the whole central face, with both transverse derivatives zero there. It reaches zero with its first two derivatives .32 from either seam. The original end sections and the entire far face keep their positions and two-jets.

At six interior test times the old central face had numerical metric discrepancy .06358014. On the ruled face the largest checked entry discrepancy was \(1.70\times10^{-10}\) and the largest second-form determinant discrepancy was \(2.42\times10^{-15}\). Directional finite differences taken from the actual world position inside the face and both shoulders differed from its first and second jets by less than \(2.04\times10^{-9}\) and \(2.65\times10^{-7}\), respectively. The complete 17-time shoulder sample gave relative spectral error .293918086, focal ratio 1.192862432, and largest ordered-foot ratio 1.163116025 over 101,584,860 pairs. Its focal maximum was on the opposite shoulder at \(t=.5625,s=.4,v=2.3736806303\). The induced initial metric in these comparisons is the fixed metric of the convex-averaged initial shoulder. The remaining task on this construction is to correct the full transition while retaining the exact face.

[Position and jet implementation](../scripts/r940_install_an_exactly_flat_Hu_near_face_with_nonconstant_ruling_direction_and_reprice_both_shoulders.js) · [Actual functions, error checks and independent contact addresses](../computations/20261212-hu-flat-near-face-with-varying-mixed-second-form.json)
