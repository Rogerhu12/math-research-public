# R866. A physical error floor on the four feedback sleeves and an exactly isometric common-material replacement

The R863 sleeves have a fixed, positive, independently measurable part of their true initial-metric error. This persists if every central density coefficient is changed, even though the entire sleeves meet the requested \(10^{-6}\) tolerance. A different sleeve replaces this floor with an identity. Its true curves have the same nonzero angular turn, finite physical width and corrected two endpoints, and their image is an extension of the existing negatively curved ruled core. The new identity pays all three Gram entries. It does not extend that identity to the two central connectors.

## 1. A lower bound on every R863 fit

Use the actual material angle \(\psi_c=\psi_0(1.10)\) of R861. Its spherical geodesic curvature in the initial and final phases satisfies \(\kappa_0<-3\), \(0<\kappa_1=\tan(.10)<.101\). At the true end of a physical R863 sleeve, \(l=L_s=.0095\), the angle has returned to zero. Its two deterministic arclength integrals satisfy
\[
 0<f\le .0095,\qquad .000106<2(.17)(1-\cos(.025))\le j<.000132 .
\]
The lower bound follows from \(1-\cos x\ge x^2/2-x^4/24\). With \(S^2=(a\lambda)^2+d^2,\ d=10^{-7},\ \lambda>.825\), the actual curvature-sensitive component is \(K_i=\lambda(\kappa_i j-e d f/S)\). Since \(df/S<1.2\,10^{-9}\) and \(j>.000106\),
\[
 |K_0|>2.9999\lambda j,\qquad |K_1|<.1011\lambda j,\qquad
 K_0^2-K_1^2>8.98\lambda^2j^2 .
\]
The determinant \(W_0\) of the true physical initial metric at this point equals \(C^2+K_0^2\) with \(C/S\le1+.0095/a\). R863 gives \(|K_0|/S<.000792\). Hence \(W_0<1.020S^2\), and \(S^2/(a\lambda)^2<1+2\,10^{-14}\). The true relative Gram operator error on the actual terminal phase at this same material address is strictly greater than
\[
 {8.98\,(\lambda j)^2\over1.020 S^2}
 >{9.8\,10^{-8}\over a^2}.                                        \tag{1}
\]
In particular it exceeds \(9\,10^{-8}\) for the inner lip and \(2\,10^{-8}\) for the outer lip. The inward construction on the lower rim is a vertical translate, so the conclusion holds there too. This intrinsic error of the specified R863 field coexists with its strict \(6.4\,10^{-7}\) continuous upper bound. Subdividing the same curve cannot drive (1) to zero. Its public positive-tolerance experiments continue to assess the other conditions and their actual numerical convergence.

## 2. Use a genuine negatively curved core extension as the sleeve image

Continue the same core formula \(X(r,\eta)=P(\eta)+r u(\eta)+b e_z\) slightly past its physical radial boundary \(r=a\). The lower copy is \(X-H e_z\). Here \(\eta\) is the actual angular material label of this core. Its metric in these coordinates is exactly
\[
 dr^2+2h\,dr\,d\eta+(h^2+S(r)^2)d\eta^2,\qquad
 S(r)^2=(r\lambda)^2+d^2 .
\]
All its coefficients are common to the whole macroscopic phase interval. Choose the actual same R863 physical turn \(\gamma(l)\) on \(0\le l\le L_s\). Solve the scalar radial ODE and one quadrature
\[
 r(0)=a,\quad \xi(0)=0,\qquad
 \xi_l={\sin\gamma\over S(r)},\qquad
 r_l=e\cos\gamma-h\,{\sin\gamma\over S(r)}.                         \tag{2}
\]
Define the new sleeve by \(F_\alpha(l,\psi)=X_\alpha(r(l),\psi+\xi(l))\) with the same clock and solution on both vertical copies. This actually changes the physical transverse curves. It evaluates the director and primitive at their displaced label at every \(l\), including both angular derivatives. It is not a replacement of a derivative on the old fixed-label curve.

Equation (2) has a unique global solution on the whole physical interval. On \(r\ge .9904\), \(S(r)>.817\), \(|h|<1.01\,10^{-6}\), hence \(|r_l|\le1.000001\) and \(e r_l>.99968\). Starting from \(1\) or \(2\), the radius cannot leave \(|r-a|\le .009501\), which closes the estimate; the label shift is bounded by \(0<\xi(L_s)<.000291\). The radius is strictly monotone, so \((l,\psi)\mapsto(r,\eta)\) is a regular coordinate map onto this whole true annulus. Its outward unit tangent is
\[
 F_l=e\cos\gamma\,u+\sin\gamma\,E(r),\qquad
 E(r)=(r\lambda t+dN)/S(r).
\]
It leaves the original rim with \(F_l=e u,\ F_{ll}=0\). At its new rim the angle and its first derivative again vanish, giving the actual complete matching first and second transverse jets for a central trace starting at \(e u(\psi+\xi(L_s))\).

At every true sleeve point and phase the **entire** physical metric is
\[
 g_{ll}=1,\qquad g_{l\psi}=eh\cos\gamma+S(r)\sin\gamma,\qquad
 g_{\psi\psi}=h^2+S(r)^2 .                                         \tag{3}
\]
No spherical curvature coefficient occurs. Both radial solutions and label shifts are phase independent. The lower inward coordinate \(L-l\) reverses the mixed sign in every phase together. There is no shrinking parameter or prescribed metric tolerance in this identity. In particular this physical field pays exact isometry through the two open sleeves rather than just two terms of a rim expansion. The image of each sleeve by itself is a ruled-core continuation: its new material curves bend within that image. This claim does not make it a new nonruled isometric image beyond the core.

## 3. All shape directions on these true sleeves

In the orthonormal frame \(U=e u,\ E(r)\), choose \(B=u\times E(r)\) as the world normal. The shape components of the open core extension are
\[
 {\rm II}_{UU}=0,\qquad {\rm II}_{UE}=-e\lambda d/S(r)^2,\qquad
 {\rm II}_{EE}=\lambda\kappa/S(r)+h\lambda d/S(r)^3.
\]
These follow by differentiating \(X_r=u,\ X_\eta=h u+S E\), keeping the true angular vectors, then subtracting the \(h u\) component twice in the last tensor entry. With \(r\ge .990499,\ |\kappa|<5.99\), the operator norm is at most \(|{\rm II}_{EE}|+|{\rm II}_{UE}|<6.05\). Thus both actual principal curvatures throughout all four full new sleeves are strictly below \(1/.1422\). This statement concerns also their angular and mixed directions.

The transverse curve's own curvature remains below the original full \(1/.17\) budget. Its signed geodesic curvature has magnitude \(\left|\gamma_l+e r\lambda^2\sin\gamma/S^2\right|\), by differentiating the orthonormal moving frame in (2); the radial derivative of \(E\) is purely normal. The R863 clock has \(|\gamma_v|<.18\): the first branch maximum is bounded by \(.025(144)(1/8)(7/8)^7<.18\), the second by \(.05(12012)/4096<.147\). Hence \(|\gamma_l|\le .18/(.17(.18)+.001)<5.697\). The extra geodesic term is below \(.025/.990499<.026\). The normal curvature of this almost-radial tangent is bounded by \(2|{\rm II}_{UE}|\sin\gamma+|{\rm II}_{EE}|\sin^2\gamma<.0038\), so the full ambient curve curvature is below \(5.727<1/.17\).

## 4. The actual two new central endpoints

With \(r_*=r(L_s)\), \(\xi_*=\xi(L_s)\), the two ends of each central connector are
\[
 P_\alpha(\psi+\xi_*)+r_*u_\alpha(\psi+\xi_*)+b e_z,\qquad
 P_\alpha(\psi+\xi_*)+r_*u_\alpha(\psi+\xi_*)+(b-H)e_z .
\]
They differ by exactly \(-H e_z\) and have identical angular derivatives. The two sides need their own fixed solutions \(r_*,\xi_*\), since \(a,e\) differ. Replacing only the phase of a Fourier word without changing the true geometric primitive and all these incident derivatives would give different endpoint data. At the two original rims (2) uses \(\eta=\psi\), so the fixed open grip on the upper original core stays fixed.

As one actual choice of central field, the R855 three-arc construction still has its full real length \(L_c=.881\), the still-common target displacement \((-eH\sin\beta,H\cos\beta,0)\) in the frame at \(\eta=\psi+\xi_*\), and its fixed .17 curvature reservation. R863's residual margin \(>.029\) and \(d'_y>.0094\) remain valid at **every** shifted true label because the bounds were uniform in latitude. This gives endpoints, both true two-jets, exact physical arclength and the transverse curvature bound. Its material initial Gram in the interior must still be compared to every phase on the same \(\psi\). The exact collar change alone does not solve that independent interior equation.

The entire initial diameter and entire-image displacement estimates also persist. The two small extensions are the same two original ruled images with a slightly larger radial interval. They satisfy the R849 angular envelope exactly. On each central piece apply the same positive-density cone and endpoint ellipse at the true source label \(\eta=\psi+\xi_*\) and radius \(r_*\). Its horizontal source component exceeds .43, \(|V|\le .235\tan(.12)\), and the source latitude is an upper bound. The sharp centered coefficient of the outer central lip is at most \(2+.009501+.881/2-.17(\pi-2)/2<2.353\); the inner one is smaller. With the true skew primitive the resulting full diameter is \(<4.73\), the old crest is at distance \(>.9587\) from the entire true final image, and the fixed grip has diameter at least one. The two central second forms, whole normal tube and image-quotient identification for the particular chosen central trace still require their own arguments.
