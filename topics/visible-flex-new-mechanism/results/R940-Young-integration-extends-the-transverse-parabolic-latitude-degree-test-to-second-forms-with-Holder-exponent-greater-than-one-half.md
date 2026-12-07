# A transverse parabolic latitude still obstructs Hölder second forms above exponent one half

Let a radial metric be \(ds^2+P(s)^2du^2\), with \(P>0\), smooth in a neighborhood of a latitude \(s=0\). Write \(K=-P''/P\), suppose \(K(0)=0\) and \(K_s(0)>0\). If a \(C^{2,\alpha}\) immersion with \(\alpha>1/2\) realizes this metric, let \(\begin{psmallmatrix}n&m\\m&k\end{psmallmatrix}\) be its shape operator in the orthonormal meridian and angular frame. Assume that on the negative side the principal line which persists into the latitude has negative degree in this frame. The two eigenlines on the standard unit Enneper donor have the same degree \(-2\) as maps to the unoriented line circle. The asserted degree propagates across any connected intervening annulus of strictly negative \(K\).

If both principal curvatures have absolute value at most \(B\), the coexistence of
\[
 P(0)K_s(0)>\max\{0,P'(0)\}B^2
\]
with the preceding hypotheses is impossible. This is the transverse circle test for a weaker regularity class than classical differentiability of the second form. It makes no assertion for arbitrary continuous second forms.

First the shape operator cannot vanish at any point on the latitude. Otherwise both eigenvalues at a radial offset \(h\) would be \(O(|h|^\alpha)\); their determinant would be \(O(|h|^{2\alpha})\), contrary to the given simple zero of \(K\). Thus the nonvanishing eigenline on the circle is continuous and has the stated negative degree. Consider a preimage of the meridional line, at \(u=0\) after changing the angle origin. Here \(n(0,0)=\lambda\ne0,\ m(0,0)=k(0,0)=0\). Work in a neighborhood where \(n\) is bounded away from zero.

The orthonormal Codazzi equations read
\[
 Pm_s=n_u-2P'm,\qquad Pk_s=m_u+P'(n-k).
\]
They hold distributionally for the immersion. Substitute \(k=(K+m^2)/n\) and use the first equation to eliminate \(m_s\) in the second. This yields
\[
 \partial_u(m/n^2)=
 \frac{P K_s}{n^3}-\frac{P'(n-k)}{n^2}
 -\frac{4P'm^2}{n^3}
 -\frac{P(K+m^2)}{n^4}\,\partial_s n.
\]
All products with a differentiated Hölder factor have their usual Young interpretation. One justification is to mollify the \(C^\alpha\) functions locally and pass to any smaller Hölder exponent still above \(1/2\). The product of a \(C^\beta\) coefficient and a derivative in \(C^{\beta-1}\) has a unique continuous distributional extension there since \(2\beta-1>0\); the chain and product rules follow by smooth approximation. In an integral rectangle, products in the \(s\) direction agree with the one-dimensional Young integrals on its vertical segments, by the same approximation and uniform Hölder control.

We estimate the last term directly. Let \(x=|u|>0\) and integrate in \(0\le s\le h\), uniformly for \(|u'|\le x\). On this rectangle \(|m|\lesssim(x+h)^\alpha,\ |K|\lesssim h\), and \(n^{-4},P\) are uniformly bounded and Hölder in \(s\). For \(A=P(K+m^2)/n^4\),
\[
 |A|\lesssim h+(x+h)^{2\alpha},\qquad
 [A]_{\alpha;s}\lesssim h^{1-\alpha}+(x+h)^\alpha+h+(x+h)^{2\alpha}.
\]
Young's estimate, subtracting \(A(0,u')\) inside the integral, gives
\[
 \frac1h\left|\int_0^h A(s,u')\,dn(s,u')\right|
 \lesssim h^\alpha+(x+h)^{2\alpha}h^{\alpha-1}
 +(x+h)^\alpha h^{2\alpha-1}.
\]
Terms with higher powers on a small rectangle are absorbed here. Integrating the identity in \(u'\) from 0 to \(u\), and averaging in \(s\), the left hand side differs from the \(s=0\) trace increment by \(O(h^\alpha)\). The first three terms on the right converge uniformly to \(P K_s/\lambda^3-P'/\lambda\). Choose \(h=x^\beta\) with
\[
   1/\alpha<\beta<2\alpha/(1-\alpha).
\]
Such a \(\beta\) exists exactly when \(\alpha>1/2\); in the Lipschitz case the upper restriction is absent. Then the Young error is \(o(1)\) and the trace error is \(o(x)\). It follows that
\[
 \frac{m(0,u)}{n(0,u)^2}
 =\left(\frac{P K_s}{\lambda^3}-\frac{P'}{\lambda}\right)u+o(|u|).
\]
At the rank-one latitude the local eigenline angle \(\theta\) satisfies \(\tan\theta=m/n\) near this meridional preimage. Hence its actual derivative at each such preimage exists and equals \(P K_s/\lambda^2-P'>0\). All meridional preimages are isolated and have positive local sign. Compactness makes their number finite. The degree cannot be negative, a contradiction.

For the two compact metrics of the previous shoulder experiment the first polynomial piece has length \(3/5\) and uses the exact unscaled Enneper jets at its left end, and \(P=83/25,P'=0,P''=-3\) at its right end. The first root lies at approximately \(s=0.00693769\) with \(-P'''\) approximately \(51.77934\). At the root \(P K_s=-P'''\). The previous low polar disk forces \(r>0.46\), whence \(P'B^2\) is only about \(10.11401\). The proof of the transverse test is independent of that numeric illustration. An independent hard-to-hard short-chord obstruction already excludes that receiver without assuming these metrics or the stated Hölder regularity. A different receiver requires its own checks.
