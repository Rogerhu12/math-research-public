# Recovering the strong compact scalar jets from a weighted energy bound

Take the R596 type-fixed equation on \(I=[4.29,7.11]\), with physical \(\theta\) and \(X=3\theta\). This estimate accepts either the full scalar field, or an actual Fourier Galerkin equation and field on any fixed signed set \(\Lambda\). Write \(P_\Lambda\) for its projection. Use the positive radial orientation, and write the scalar equation as
\[
 p=P_\Lambda(D y_\tau+S y_\theta),\qquad
 p_\tau=f-P_\Lambda[V y+\partial_\theta(S y_\tau+G y_\theta)] .
\]
Changing the sign convention on \(G,V,f\) does not change the absolute estimates below. Include the actual parameter volume sources in \(f\). There are no internal distributional loads. Endpoint equations and their true traces remain in the problem supplying the energy. The estimate only requires the spatial coefficients through the available one-sided radial regularity.

For a function on the cylinder let \(\|u\|_{s,2}=\sup_{|b|\le s}\|u(\tau,X+ib)\|_{L^2(d\tau\,dX/2\pi)}\). The uniform-in-time version is \(\|u\|_{s,\infty 2}=\sup_{\tau,|b|\le s}\|u(\tau,\cdot+ib)\|_{L^2_X}\). Tuple norms use the Euclidean product inside the integral. Suppose
\[
 E=\|(y,y_\tau,y_\theta)\|_{s,2},\quad
 F_2=\|f\|_{s,2},\quad F_\infty=\|f\|_{s,\infty 2},\qquad 0<3\delta<s\le .015 .
\]
The question of obtaining \(E\) from the source, including all global feedback, is independent of this recovery step.

**Compressed radial inverse on a strip.** Put \(D=(-C)W^{-3/2}\). Both \(-C\) and \(W\) are positive on the real circle and have positive real part throughout the [verified strip](2026-12-08-e68bc6c3-R596-central-fourier-band.md) of width \(r=.07158\) in \(X\). For either holomorphic function \(Z\) the map \((Z(z)-Z(x))/(Z(z)+Z(x))\) sends the disk about real \(x\) of radius \(r\) into the unit disk and vanishes at \(x\). Schwarz's lemma at \(z=x+ib\) gives for \(q=s/r\)
\[
 |\arg Z(z)|\le2\arctan q,\qquad
 \frac{1-q}{1+q}\le |Z(z)|/Z(x)\le\frac{1+q}{1-q}.
\]
The [whole real field bounds](2026-12-08-e68bc6c3-R596-common-anchor-inclusions.md) give \(D(x)>.2431/(4.426)^{3/2}\). Hence
\[
 \Re D(z)\ge \frac{.2431}{4.426^{3/2}}
       \left(\frac{1-q}{1+q}\right)^{5/2}(1-25q^2/2) .
\]
This is positive for all the stated widths. Testing the compressed multiplier against its own complex argument shows that \((P_\Lambda D P_\Lambda)^{-1}\), with its argument in the chosen Fourier range, costs at most \(K=246\), or \(K=58\) if \(s\le.005\). The same estimate holds on unrestricted \(L^2_X\) by multiplication. The projection commutes with the angular shifts. This avoids dividing a projected equation pointwise by its coefficient.

**Rates in the recovery.** In the physical frame \(P=v_\tau/w,\ A=v_\theta/w\), the Codazzi and gradient identities give
\[
 C_\tau=M_\theta+u(X_1-C)-K_g v_\tau,\quad
 M_\tau=(X_1)_\theta-2uM+K_g v_\theta,\quad
 W_\tau=-2w(P X_1+A M)
\]
with \(X_1=B_{11}\), \(K_g\) the physical Gauss curvature, and \(u=\partial_\tau\log w\). The original strip estimates give \((|X_1|,|M|,|C|,|P|,|A|)<(8.356,2.815,36.020,1.565,1.326)\), \(|K_g|<5.001,\ |w|<1.726,\ |\!1/w|<1.112,\ \Re W>.3766\). At each real time \(|u|<4.42\) by the one-sided secant of length .296 and \(|u'|\le5.001(1.726)^2\). Cauchy on \(X\) from .07158 to .015 then gives \(|W_\tau|<58.028,\ |D_\tau|<37576,\ |S_\tau|<4890,\ |S|<12.19\). These estimates require no pure third radial jet of the scalar increment. The bounds 7300 and 32000 are respectively the absolute gradient row sum and the potential bound on the whole larger strip.

Put \(T=2.82,\ L=3/\delta\). Define
\[
 H=(T^{-1/2}+\sqrt T)E,\quad B=(T^{-1/2}+\sqrt T L)E,
\quad P_0=T^{-1/2}\,7300 E+\sqrt T[F_2+(32000+7300L)E],
\quad A_0=K(P_0+12.19 B).
\]
The elementary Hilbert-valued trace inequality \(\sup_I\|z\|\le T^{-1/2}\|z\|_2+\sqrt T\|z_\tau\|_2\) bounds the uniform \(y\) by \(H\). After one loss of \(\delta\), \(y_\theta,p,y_\tau\) have uniform angular \(L^2\) bounds \(B,P_0,A_0\). Indeed the estimate for \(p_\tau\) uses the equation, with angular Cauchy at cost \(L\); the last estimate uses the actual compressed radial inverse. After a second loss, the mixed and angular second derivatives cost \(L A_0,L B\), respectively, and the radial second derivative costs
\[
 K\{F_\infty+32000H+7300L(A_0+B)+37576A_0+4890B+12.19L A_0\}.
\]
This follows by differentiating the definition of \(p\) once and solving with the same projected multiplier. All coefficients and products are estimated on the larger of the two strips involved before differentiating.

One additional loss of \(\delta\) converts these uniform angular \(L^2\) values to suprema by Cauchy–Schwarz on both signed Fourier halves with factor \(\sqrt{2\coth\delta}\). Divide the first derivatives by \(w\), and restore the three covariant entries by adding the \(|u|\)-weighted first derivative and multiplying by \(1/w^2\). Thus the recovery from angularly weighted energy costs \(O(\delta^{-5/2})E\), with \(O(\delta^{-3/2})F_2+O(\delta^{-1/2})F_\infty\). For the full physical angular passage from .005 to .00225 take \(s=.015,\ \delta=.00275\) in \(X\). A real weak inverse alone does not supply the input \(E\) on a positive strip, nor does weak forcing alone bound \(F_\infty\).
