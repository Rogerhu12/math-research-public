# A matched angular trace and polar crossing for the moving outer trial

Use the full true R422 strip \(t=0,\ 0\le s\le1/16\), the right-hand translated-gate interface \(b=.6284977435660741\), the physical radius \(y_b=b+.005s\), and the center coordinate \(w_b=y_b-(L_s-L_0)\) from the pole-shift note. All metrics agree exactly in the exterior after this translation. Denote the true common metric values at the interface by \(a_b,v_b\).

## A single-interface gluing inequality

Let \(c_n(s)\) be the \(n\)-th cosine coefficient of \(a_b^2[U_{\rm gate}(b)-U_0(w_b)]\), for the even positive indices \(n\le128\). On the copied exterior R431 trial add the harmonic potential
\[
 H(y,\theta)=\sum_{n}c_n
 \left[\frac{a/(1-v)}{a_b/(1-v_b)}\right]^n \cos(n\theta).
\]
After adjusting an additive scalar, the angular traces of the two trial potentials agree exactly at the circle. The normalization of each original potential is \(a^2 U+\int a\,m\,dy\). At the interface \(H_y=-\sum n c_n\cos(n\theta)/a_b\). Thus the difference \(A_{\rm gate}-A_{\rm ext}\), where \(A=q_y/a\), has constant term \(m_{\rm gate}-m_0\) and cosine coefficient
\[
 (2v_b+n)(U_{\rm gate}-U_0)_n
  +a_b(\partial_y U_{\rm gate}-\partial_y U_0)_n.
\]
These formulas use \(U_0,\partial_y U_0\) at the translated center coordinate \(w_b\).

Partition \(s\) into the 32 closed cells \([j/512,(j+1)/512]\). For each of the 64 coefficients evaluate the three material Hermite polynomials exactly at \(b\). Subtract the R431 center at \(b\) before constructing the quadratic parameter polynomial. Pay the displacement to \(w_b\) by the derivative bound over the entire intervening interval from the pole-shift note. The center uses its original Hermite nodes. Do the same for the normal derivatives and mean, using their next radially differentiated Hermite polynomials. The extrema of the original piecewise affine weights on the two circles are evaluated independently, split at all nearby true knots. Full sums of absolute mode bounds give
\[
 \|A_{\rm gate}-A_{\rm ext}\|_\infty<7.29309\,10^{-7},\qquad
 \|A_{\rm gate}-A_{\rm ext}\|_\infty+W_0(w_b)-W_{\rm gate}(b)<7.28563\,10^{-7}.
\]
Consequently any outer extra weight can be connected by an inner extra weight exceeding it by \(7.28563\,10^{-7}\). The upper potential has outward normal derivative at most its inner normal derivative, and the lower has the reversed inequality. This is the distributional sign required by the elliptic comparison, with coincident tangential derivatives. The exact sums also give \(\sum|c_n|<2.516\,10^{-6}\) and \(\sum n|c_n|<5.176\,10^{-6}\).

## Polar end of the exterior trial

Put \(\kappa=1/40,\ R=a/(1-v),\ R_b=a_b/(1-v_b)\) and \(\lambda=c_2/(4R_b^2)\). Choose \(k\) uniquely near the R431 parameter \(k_0\) by
\[
 k-k^{-1}=k_0-k_0^{-1}+4\sqrt{40}\,\lambda .
\]
The fixed-point bounds give \(.8683<k<.8685,\ |k-k_0|<.000025563\). On the two center polar comparison circles at \(w=1.1806324723003123,\ 1.489060476292595\), the true circumference is respectively below .466 and .158. At such a circle use the exact R403 spherical polar potential \(P_k\). Its difference from \(P_{k_0}\) must be compared to the whole \(H\), including the mean of the polar difference.

For \(u=\sin^2\theta,\ \rho=a^2/40\),
\[
 \partial_k P_k=\frac{\sqrt {40}}{k^2}
  \left[1-\frac{\sqrt{1-\rho}}{\sqrt{(1-u\rho)(1-k^2u\rho)}}\right].
\]
The constant and second cosine coefficients of its term linear in \(\rho\) are \(a^2(k^{-2}-1)/(4\sqrt{40})\) and \(a^2(1+k^{-2})/(4\sqrt{40})\). After integration in \(k\), the latter equals \(a^2\lambda\), whereas the harmonic second mode has coefficient \(a^2\lambda[2/(1-v)]^2\). All higher modes of \(H\) cost at most \(\sum_{n\ge4}|c_n|(R/R_b)^4\). To bound the remainder, let \(F\) denote the square-root ratio in the displayed formula. Then \(F\le(1-\rho)^{-1}\), \(|(\log F)'|\le(2+k^2)/[2(1-\rho)]\) and \(|(\log F)''|\le(2+k^4)/[2(1-\rho)^2]\), with derivatives in \(\rho\). Taylor's formula bounds the discarded contribution by \(\sqrt{40}|k-k_0|\rho^2 F( |(\log F)'|^2+|(\log F)''|)/(2k^2)\), using the stated upper bounds.

The full errors \(\|H-(P_k-P_{k_0})\|_\infty\) are below \(8.629\,10^{-8}\) and \(8.425\,10^{-9}\) at the two circles. Together they cost below \(9.472\,10^{-8}\). Applied to the two strict R431 polar gaps, this leaves positive upper clearance exceeding \(5.4228\,10^{-7}\) and negative lower clearance of magnitude exceeding \(1.0428\,10^{-7}\). Any additional nonnegative exterior comparison weight increases the signed gain between the two polar circles and preserves these bounds.

The normal gluing and the polar crossing above are uniform for the whole stated parameter strip. The true nonlinear comparison on the intermediate exterior annulus for the perturbed trial is a separate verification. These two endpoint computations alone do not imply a full boundary moment sign.

## Reproduction

Use the R431 center input and the two generated translated-gate inputs. Regenerate the receipts as follows.

~~~sh
node harmonic-boundary.mjs "$WORK/translated-annulus.json.gz" "$WORK/inner.json.gz"
node harmonic-polar.mjs "$WORK/trans-geometry.json" harmonic-boundary-receipt.json
~~~

