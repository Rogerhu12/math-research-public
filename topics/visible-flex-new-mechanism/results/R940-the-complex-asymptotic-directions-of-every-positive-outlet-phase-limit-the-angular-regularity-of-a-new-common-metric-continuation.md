# Complex asymptotic directions at the strictly positive outlet constrain the common-metric continuation

At the real d025-c040 outlet \(s_b=1.25\), every azimuthal normal curvature is strictly positive. Nevertheless, an infinite family of complex characteristic points detects whether a proposed new common Fermi metric can leave the original analytic continuation with uniformly analytic one-sided radial jets. The obstruction already appears quantitatively for the short nonradial transition that has actually been constructed.

Write \(P_b=P(s_b)\), \(w=(1-P_b^2/4)^{-1/2}\), \(A=.4w\), \(B=c/w\). The native orthonormal azimuthal coefficient is
\[
 k_{b,t}(u)=A+B\cos(2(u+t)),\qquad A^2-B^2=K_b/w^2>0 .
\]
Thus \(k_{b,t}\) has the two complex zeros
\[
 u=\pi/2-t\pm i\zeta\pmod\pi,\qquad
 \zeta=\tfrac12\operatorname{arcosh}(A/B).
\]
The directed intervals \(1.451499<P_b<1.451626\) and \(.04777<K_b<.04807\) from the [full positive disk](R940-seven-radial-metric-disks-with-angular-mean-curvature-cross-from-negative-to-positive-curvature-and-two-scaled-cuts-have-complete-normal-strips.md) give \(.131<\zeta<.134\). For example use \(A/B=(1-K_b/(.16w^4))^{-1/2}\) and monotonicity.

**First radial jet.** Compare two one-sided common Fermi continuations with those same genuine hard two-jets at their entire material circle. One can be the original two-harmonic analytic continuation. Denote the differences of their first one-sided radial derivatives by a subscript 1. The Fermi Codazzi equations on the incoming circle fix the first derivatives of \(m,k\) from its true traces, their angular derivatives and \(P,P_s\). Differentiating \(K=nk-m^2\) therefore gives
\[
                  \Delta K_1(u)=k_{b,t}(u)\,\Delta n_{1,t}(u).
\]
If both sides extend holomorphically to a common connected angular strip containing \(\operatorname{Im}u=\zeta\), evaluating at the moving zero on this line gives \(\Delta K_1=0\) on a nontrivial segment. It vanishes identically there and on the real material circle. This uses only a nonconstant interval of phases. Since \(k_{b,t}>0\) on the real circle, the normal second form has the same first radial derivative as well. In particular, the different common curvature derivative of the [constructed nonradial phase collar](R940-a-single-nonrotational-metric-continues-every-positive-rim-phase-and-its-curvature-trace-detects-unmarked-motion-in-any-closed-completion.md) requires loss of the above angular regularity for at least one one-sided first radial derivative. Its proven smaller analytic strip is consistent with this exact obstruction.

**Higher orders.** Suppose each required one-sided radial jet of the metric and native shape coefficients extends holomorphically to such a strip. The equality of lower jets inductively fixes \(\partial_s^j m,\partial_s^j k\) by taking \(j-1\) radial derivatives of Codazzi. The Gauss equation leaves precisely \(\Delta\partial_s^jK=k_{b,t}\Delta\partial_s^j n\). The same complex zero arc fixes \(\partial_s^jK,\partial_s^j n\); the Jacobi equation \(P_{ss}=-KP\) fixes \(\partial_s^{j+2}P\). All common radial jets must then equal the original continuation at the circle. If they determine their actual functions, as with one-sided real analyticity in \(s\), the original local metric and shape family coincide with the proposed continuation. This reasoning imposes no uniqueness on a \(C^2\) continuation without the stated angular regularity of its radial jets, nor on a smooth change flat to all orders in \(s\). Merely extending each angular slice without control of its radial derivatives does not supply the hypothesis.

**Quantitative spectral cost on the specific nonradial collar.** Set \(q=e^{-2\zeta}\) and \(\delta=10^{-11}\). With \(T=(s-s_b)/\delta\),
\[
 \frac1{A+B\cos2(u+t)}
   =\frac{1}{\sqrt{A^2-B^2}}\sum_{j\in\mathbb Z}(-q)^{|j|}e^{2ij(u+t)} .
\]
The actual first \(T\)-derivative difference of \(n\) has this denominator and numerator \(-K_b[1+.25\cos u+.125\sin2u]/4-\delta K'_{\rm old}\). Here \(K'_{\rm old}>0\); substituting \(w'/w=P'(w^2-1)/P,\ c'/c=2(w-P')/P\) in \(K'=4(.16)w^3 w'-2cc'\) already shows this using \(P'>.999,\ 1.45<w<1.455\) on the rim. At phase zero and even frequency \(2j>2\), the first harmonic contributes nothing and the sine contribution is purely imaginary, whereas the constant contribution is real. Therefore the magnitude of this Fourier coefficient is at least
\[
   \frac{w\sqrt{K_b}}4 e^{-2j\zeta}.
\]
At \(j=40\) this is greater than \(1.6\,10^{-6}\) using only the outward numbers above. No trigonometric polynomial of degree less than 80 can approximate this particular rescaled radial derivative difference uniformly to \(10^{-6}\). This is a cost for an actual derivative of the second form. It is not a lower bound on the prescribed metric error or a universal Fourier cutoff for numerical immersions.

The non-Fermi central annulus and a common-metric correction with a narrow material analytic strip remain open. The complex root calculation singles out a concrete limitation of all-phase analytic expansions at the real positive outlet.