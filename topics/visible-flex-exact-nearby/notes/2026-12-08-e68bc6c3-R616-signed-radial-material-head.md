# The signed radial cap between a material turn and exterior optical orders

At the explicit R607 field with the R609 labels let \(B_e^{\rm rad}\) be the scalar signed impedance component of R616, in its double Frobenius normalization. Use the actual material height column \(V_e\) of [R615](../results/R615-complete-trace-coordinates-and-the-inhomogeneous-material-comparison.md), with physical modes 0 through 354 and normalized physical \(L^2\). The following are strict bounds for \(\|\Pi_J B_e^{\rm rad} V_e\|\) and for its Hilbert adjoint. In particular, the input includes the constant material height.

| \(J\) | South | North |
|---:|---:|---:|
| 65536 | 1.697e-6 | .000293847 |
| 131072 | 7.440e-9 | 1.289e-6 |
| 262144 | 3.262e-11 | 5.650e-9 |
| 524288 | 1.431e-13 | 2.477e-11 |
| 1048576 | 6.272e-16 | 1.087e-13 |
| 4194304 | 3.335e-18 | 8.238e-16 |
| \(2^{30}\) and above | 2.491e-21 | 1.302e-20 |

For an arbitrary opposite optical input supported on the nonconstant sector, the respective bounds at \(2^{42}\) are .000030638 and .001184276, and at \(2^{46}\) they are .000012159 and .000469981. Restriction of that input to the optical orders \(1\le|j|\le355\) gives at \(2^{21}\) the prices \(2.327\,10^{-10}\) and \(3.621\,10^{-9}\). The full cap retains its four additional summands in R616.

Write \(T h=(\psi')^{5/6}h\circ\psi,\ H=-9\partial_y^2+V,\ A=1+(H+v)/9\), with \(v\ge\|V\|_\infty\). The present \(\psi,\Phi,W\) belong to the specified end. Let \(W_*=D_Z^{1/2}R_*^{-1/2}\). Formula (1) of R615 gives the exact cancellation
\[
 T^*W_* V_e f=(2/3)^{1/3}g,\qquad
 g(y)=\sqrt{\beta q/(wW(y))}\,f(\Phi^{-1}(y)).
\]
The material column is followed through the full curvature coordinate. Its real norm obeys \(\|g\|^2=\int\beta(-C)W^{-3/2}|f|^2\,dX/(2\pi)<49\|f\|^2\). On the root material strip \(|\Im X|\le.0072\), the R607 joint-foot root boxes give \(.53<|W|<2.2,\ |C|>.404\) and \(w>.995\). Thus \(|(\Phi^{-1})'|=|q\sqrt W/(wC)|<3.75\). Continuation from each real center covers \(|\Im y|\le.0019\) within that material strip. For unit \(f\), evaluate its finite cosine sum there by \(\sqrt{709}\exp(354\cdot3.75\cdot.0019)\). Including the amplitude yields \(|g|<850\). By the R612 complex potential bounds, \(|1+(V+v)/9|<38\) there. Apply \(A\) successively on \(n\) equal strip losses. For every true Sturm projection onto indices at least \(k\),
\[
 \|P_{\ge k}g\|\le\min\left(7,\ \min_{1\le n\le16}
 850\left[\frac{38+2(n/.0019)^2}{1+k^2}\right]^n\right).
\]
The exterior \(W_*\) costs at most \(c_*|D_Z|^{1/6}\), \(c_*=3^{-1/3}r_c^{-1/2}\). Replacing the opposite endpoint by the exact cancellation therefore costs \((2/3)^{1/3}/c_*=2^{1/3}\sqrt{r_c}<1.782\) relative to the common R616 factor \(Q_e\).

Split the signed scalar multiplier by the very same physical Sturm intervals at both ends. On each finite interval the high column of \(|R_0|^{1/2}\) uses the minimum of the \(H^{1/6}\) interpolation bound and the first eight integer integration-by-parts bounds of R616. An arbitrary opposite optical column uses the \(s=1/6\) case of the localized interpolation estimate, with the inhomogeneous first derivative bounded by \(\sqrt{(L_1+a/\sqrt{1+k^2})^2+L_0^2/(1+k^2)}\). For a finite optical head one may also apply \(A\) once to \(T^*\): with \(\chi=\psi^{-1}\), \(T^*u=(\psi'\circ\chi)^{-1/6}u\circ\chi\), and the first two derivatives use the measured \(m,M,B,C\). For the true material column use the analytic projection just proved. Cauchy–Schwarz on each projected pair bounds the contribution by the geometric mean of its two squared prices. Sum these bounds and optimize the terminal split at which the R616 scaled infinite tail takes over. The same spectral sign contraction proves the transposed estimate. All physical Sturm channels, including zero and the signed northern near-cut window, are retained. [Directed calculation and normalization](2026-12-08-e68bc6c3-R616-sturm-to-material-and-label-heads.mjs).
