# Every nonzero compact profile on the installed ruled band changes a real asymptotic return to first order

**Proved.** On the [specific thick closed torus carrying the compact fields](R940-an-explicit-thick-closed-torus-supports-infinitely-many-exact-compact-first-bendings-and-a-continuum-of-isometric-images-with-distinct-volumes.md), the derivative of the full return map of the transverse asymptotic lines under \(X+\epsilon Y_\phi\) is a scalar second-order differential operator on the profile \(\phi\). Its leading coefficient is a cubic polynomial with nonzero leading term. For a nonzero smooth compact profile supported on any regular interval of positive ruled-band characteristics, some initial closed characteristic has a nonzero first return velocity. This concerns the extrinsic asymptotic net. Other isometric deformations of its induced metric are a separate question.

## Differentiating the actual return

Use \(u=\sqrt v/(\xi+\omega)\), \(w=v-\kappa u\), the frame and notation of the [full second-order return](R940-four-matched-ruling-moments-do-not-remove-the-second-order-characteristic-period-of-the-actual-compact-bending-band.md). In coordinates \((\sigma,\xi)\) put \(C(\sigma,\xi)=\Gamma+u n\). Primes now differentiate at fixed \(\xi\). The central scalar satisfies \(u'=u(v'-\kappa' u)/(2v)\). An unnormalized normal is \(m=wB+uT\). Then \(m\cdot C_{\sigma\sigma}=0\), \(m\cdot C_{\sigma\xi}=-v u_\xi\ne0\). The tangential acceleration \(C_{\sigma\sigma}=a C_\sigma+b C_\xi\) has
\[
 a=2u'/u,\qquad b=(\kappa w-u+u''-2(u')^2/u)/u_\xi .
\]
The \(B\) and \(n\) components of \(C_\sigma=wT+u'n-uB\) give these identities.

For the perturbed surface choose the asymptotic root \(d\xi/d\sigma\) continuing the zero root. Strict negative curvature and the nonzero mixed coefficient give smooth dependence of this slope and of its return for a full period on any compact regular characteristic interval. At zero amplitude the root is identically zero for all \(\xi\), so its material derivative in \(\xi\) vanishes there. The first return variation is therefore the integral of the slope variation along the *original* closed curve, with the starting \(\xi\) held fixed. The derivative of the unnormalized second-form numerator at zero is \(m\cdot(Y_{\sigma\sigma}-aY_\sigma-bY_\xi)\): differentiating \(m\cdot C_i=0\) accounts for the normal variation against tangential \(C_{\sigma\sigma}\). Hence
\[
 \partial_\epsilon {\cal P}_\epsilon(\xi)|_0
 =\oint\frac{m\cdot(Y_{\sigma\sigma}-aY_\sigma-bY_\xi)}{2v u_\xi}\,d\sigma
 = A(\xi)\phi''+B_0(\xi)\phi'+C_0(\xi)\phi .
\]
Here \(Y=P T+Q B\) is the compact first field from the cited construction. At fixed \(\xi\) it is linear in \(\phi,\phi'\), and only \(Y_\xi\) supplies \(\phi''\). Its coefficient in \(m\cdot Y_\xi\) is \(-(u^2+w^2)/(2\sqrt v)\). Using \(u_\xi=-u^2/\sqrt v\) gives
\[
 4A(\xi)=\oint
 \frac{(\kappa w-u+u''-2(u')^2/u)(u^2+w^2)}
 {\sqrt v\,u^4}\,d\sigma .
\]

## The leading coefficient is known with a strict sign

Put \(y=\xi+\omega\). The identity \(u''-2(u')^2/u=-u^2(1/u)''\) shows that the first factor divided by \(\sqrt v\) is the sum of a constant, a \(y^{-1}\) term, and a \(y^{-2}\) term. The other factor is \(y^4-2\kappa y^3/\sqrt v+(\kappa^2+1)y^2/v\). Their product is polynomial in \(\xi\). Its fourth-degree coefficient integrates to \(\oint\kappa\sqrt v\,d\sigma=0\). The third-degree coefficient of \(4A\), after one periodic integration by parts in \(\oint\sqrt v(1/\sqrt v)''\,d\sigma\), is
\[
 \oint\left[4\kappa\sqrt v\,\omega-3\kappa^2-1-v'^2/(4v^2)\right]d\sigma .
\]
The [directed whole-spine calculation](R940-four-matched-ruling-moments-do-not-remove-the-second-order-characteristic-period-of-the-actual-compact-bending-band.md) already encloses this number strictly between \(-14.49\) and \(-11.80\). No independent profile measurements are needed. In particular \(A\) has degree exactly three.

On sufficiently far positive characteristics \(A\) has no roots, so uniqueness for the ordinary differential equation \(\partial_\epsilon {\cal P}_\epsilon|_0=0\) excludes a nonzero compactly supported smooth \(\phi\) there. More generally, on any regular interval the coefficients \(B_0,C_0\) are analytic, as follows from their formula on the compact analytic circle with \(\xi+\omega\) bounded away from zero. At a simple root of \(A\) a flat solution still vanishes on both adjacent intervals. Indeed, for \(x\) the distance to the root, set \(Z=(\phi,x\phi')\). Then \(|Z'|\le K|Z|/x\) on each side near the root with fixed \(K\), since \(B_0/A,C_0/A=O(1/x)\). Integrating from \(\eta>0\) to \(x\) bounds \(|Z(x)|\) by \(|Z(\eta)|(x/\eta)^K\), which tends to zero for a flat initial germ. A cubic has at most one multiple root. On each component obtained by deleting that single point, uniqueness at regular and simple roots propagates zero from the exterior of the compact support; continuity fills the point itself. This proves the claim for the full regular domain, including intervals not confined to asymptotically large \(\xi\).

Nonzero first derivative means that for all sufficiently small nonzero amplitudes, the return at one material value differs from identity. Closed leaves outside the support still persist, and the argument does not assert the absence of every closed orbit inside the support.