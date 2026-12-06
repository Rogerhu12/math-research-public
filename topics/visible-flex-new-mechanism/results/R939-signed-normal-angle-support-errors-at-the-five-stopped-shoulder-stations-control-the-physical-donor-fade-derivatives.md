# Signed support errors at the stopped shoulder stations

In the lower initial bridge a stopping clock reaches its final value \(Z_*\) before the fade to a retained periodic Hermite curve begins. The two curves used in this fade are a single exact native section at \(Z_*\) and its specific frozen approximation. The two large positive supports can be compared by integrating their **difference** along their common normal angle.

For an actual positively curved plane section, let its point with unit outward normal \(n(\phi)\) be \(X(\phi)\), with \(e(\phi)=n'(\phi)\), support \(h\), and curvature radius \(\rho=h+h''>0\). Then \(X'=e\rho\). At a target angle \(\theta\), any nearby known point \(P=X(\phi)\) therefore gives
\[
 h(\theta)-n(\theta)\cdot P=\int_{\phi}^{\theta}\rho(t)\sin(\theta-t)\,dt,\qquad
 h'(\theta)-e(\theta)\cdot P=\int_{\phi}^{\theta}\rho(t)\cos(\theta-t)\,dt.
\]
For \(|\theta-\phi|<\pi\), the first integral lies in \([0,\rho_{\max}(1-\cos(\theta-\phi))]\). The second has magnitude at most \(\rho_{\max}|\theta-\phi|\). For \(d=|n(\phi)-n(\theta)|\le1\), the two bounds \(1-\cos(\theta-\phi)=d^2/2\) and \(|\theta-\phi|\le(\pi/3)d\) require only the two actual normal vectors. The latter follows by integrating the chord-to-angle derivative or by convexity of arcsine between 0 and 1/2. Intersecting the actual native material line with the fixed height \(Z_*\) is unique on the whole required support window by the [directed native support atlas](R939-all-five-actual-stopped-native-shoulder-stations-have-a-single-valued-support-atlas-in-physical-height-and-horizontal-normal-angle.md). An approximate choice of the material angle is sufficient whenever the resulting directed bounds are tight.

Write \(d(\theta)=h_n(\theta)-h_f(\theta)\) for the exact live-minus-frozen signed difference at this fixed height. On any normal-angle cell of width \(b\), set \(q=\rho_n-\rho_f\), with a directed bound \(|q|\le Q\). With directed endpoint estimates \(|d(0)|\le D_0,\ |d'(0)|\le D_1\), the oscillator identity \(d''+d=q\) gives the full-cell bounds
\[
 |d|\le D_0+bD_1+\tfrac12 b^2Q,\qquad
 |d'|\le bD_0+D_1+bQ .
\]
The formula uses the exact angular units of the stored Hermite definition. For a dyadic period \(P\) these are related by \(x=P\theta/(2\pi)\), so a tabulated first derivative is multiplied by \(P/(2\pi)\). The forcing interval comes from the native and frozen curvature radii on the entire cell. Either endpoint can supply the starting data.

The subsequent mirror normalization uses \(A(z),B(z)>0\) and the axial supports of each of these curves separately. Let \(a_i=h_i(0)\), \(b_i=h_i(\pi/2)\), \(D_i=\operatorname{diag}(1/a_i,1/b_i)\), \(v=(A\cos\theta,B\sin\theta)\), and \(\widehat h_i(y)=|y|h_i(\arg y)\). The actual normalized live-minus-frozen difference is
\[
 \widehat h_n(D_nv)-\widehat h_f(D_fv)
 =\widehat d(D_nv)+\widehat h_f(D_nv)-\widehat h_f(D_fv).
\]
The two arguments differ by the *signed* axial support discrepancies divided by the positive products of the axial supports. Along their segment \(y\), the gradient of the frozen homogeneous support has magnitude \((h_f^2+(h'_f)^2)^{1/2}\), and the operator norm of its Hessian is \(\rho_f/|y|\). These control the value and gradient change caused by the different normalizations. For the signed term itself, \(\nabla\widehat d=d\,n+d'\,e\). Thus the error multiplying the second derivative of the radial fade is small when the two original stopped shapes agree closely, even if the two separately bounded supports are both large. The same signed value and gradient errors control the first-fade-derivative terms after differentiation in height or angle. On all five physical supports the diagonals \(D_n,D_f\) are constant over their fade intervals. These estimates concern that part of the lower bridge and use no assumption on the normalized shape outside it.

The cut where a Hermite radial axis is substituted for an original native axis is a different transition. For \(D(z)=h_{\rm poly}(z)-h_n(z,\phi_0)\) and a fixed mirror direction \(\phi_0\), one may use the endpoint primitive bounds \(D'(z)\in D'(z_0)+(z-z_0)[D'']\), \(D(z)\in D(z_0)+(z-z_0)D'(z_0)+(z-z_0)^2[D'']/2\) on each actual radial span. The location \(z_0\) is the first polynomial knot. The original donor supplies the entire segment between the lower support interface and that knot. These expressions also control the derivatives of the 0.0002-wide open-collar restoration there.

## Directed calculation on the five retained native sections

Run 47588203841, job 145888131806, enclosed 2,048 actual normal-angle nodes on each of the five stopping heights. At a fixed sampled material angle the radial variable was bracketed on both sides of the requested physical height. The true angular normal at that point was enclosed before transferring support and tangent to the prescribed normal angle. All 10,240 node brackets succeeded. The largest normal chord was below \(5.209\times10^{-9}\). The maximum absolute discrepancy of the support value at any node was below \(3.448\times10^{-12}\); the angular derivative discrepancy was below \(6.378\times10^{-8}\). On the full angle cells, the forced-oscillator enclosure above gave the following upper bounds.

| Stopping station | Complete cell support error | Complete cell angular derivative error |
|---|---:|---:|
| Main normalized shoulder | .000004667 | .003043 |
| Released arm 1 | .000004233 | .002760 |
| Released arm 2 | .000004448 | .002900 |
| Released arm 3 | .000004411 | .002875 |
| Released arm 4 | .000004038 | .002632 |

At the first radial Hermite node the support-value discrepancies on the two axes had absolute bounds \(9.326\times10^{-15}\) and \(2.449\times10^{-13}\). The corresponding physical height derivatives differed by less than \(7.985\times10^{-10}\) and \(8.983\times10^{-10}\). These are signed enclosures of the true initial native donor and its frozen coefficients. The bounds may be propagated through the actual fade, the support normalization, the radial gauges, and the compact physical fields to test curvature. They alone do not bound the curvature of the entire closed surface. Archive 15962185142, 291816 bytes, SHA-256 6a82881e60e728649a81f2226f22ca13b27d9b428d6bf8e9a748ecfa32223e54, retains the separate signed node and full-cell arrays. Runtime was 331.408269121 seconds.
