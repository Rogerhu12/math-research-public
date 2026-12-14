# A two-center radius equation on the actual 142-link sphere

The [79-ppm closed motion](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md) cannot use the [one-center radius test](./R940-an-RMS-squared-radius-test-without-antipodal-symmetry-recovers-the-whole-physical-spindle-sphere.md) with its actual initial position. At a true northern mirror foot with original polar parameter \(v=.18855,\phi=\pi/2\), interval arithmetic gives
\[
 X=(0,.6955479522\ldots,.3033075340\ldots),\quad
 N=(0,.1845756561\ldots,-.9828183083\ldots),\qquad
 N\cdot X=-.1697149777692482177423640509\ \pm 6\,10^{-29}.
\]
The product of the three mirror symmetries supplies the opposite foot with position \(-X\) and normal \(-N\). Their supports about any translated center have the same negative average. The [certificate source](../scripts/r940_a_negative_signed_support_at_one_actual_material_foot_of_the_initial_79_ppm_sphere.py) uses the original physical layers and the normalized tangent cross product. The terminal log of [run 49293707740](https://github.com/Rogerhu12/math-research-public/actions/runs/49293707740) gives the position, normal and outward sign. At this same foot the support about \(C=(0,0,.70)\) is \(+.5182578380517120\ldots\).

## A whole disk with prescribed seam position and two derivatives

Fix an upper material disk \(P\), a metric \(g\) on it, a center \(C\), and a positive radius \(r\) with \(u=r^2/2,\ b^2=r^2-|du|_g^2>0\). Both derivatives in this section are spatial. Prescribe the boundary two-jet of an actual reference position \(X^b\) defined in a collar. Assume that its two-jet reflects to a \(C^2\) full position across the equator in the chosen material coordinates, that \(j^1 g=j^1[(X^b)^*g_{\rm Euc}]\) and \(j^2r=j^2|X^b-C|\) along the boundary. Suppose \(n^b=(X^b-C)/|X^b-C|\) is a regular angular collar with simple closed boundary on the unit sphere. The disk and the chosen complementary round disk have matching orientations. All inputs and collar identifications vary continuously with time, with a common positive collar width and immersion margin. Use smooth data on each closed side, continuous in at least \(C^3\) there.

Put \(h=(g-dr^2)/r^2\). Its value and first derivatives agree on the seam with \((n^b)^*\sigma\), by differentiating the polar identity for \(X^b\). Attach the actual complementary round disk by this collar identification to obtain an angular metric \(H\) on a whole material sphere. It is \(C^{1,1}\), smooth on the two open pieces. In the weak curvature equation there is no measure supported on the seam because the metric and its first derivatives match. Suppose initially \(r=|X_0-C|\) for a true initial \(g\)-disk with positive support and an injective spherical radial projection onto the other complementary disk. Then \(H_0\) is round. These hypotheses can be tested on a genuine disk and require data on the original seam only.

Use the centered uniformization \(H=e^{2w}n^*\sigma\). For positive \(p\), the curvature-error integral of this doubled angular problem is solely the integral over \(P\),
\[
 \frac{1}{4\pi}\int_P r^{4p-3} b^{1-4p}
   \big|\det_g(g-\nabla_g^2 u)-K_g b^2\big|^p\,dA_g .
\]
Here \(p=2\) and any \(p>2\) give the bounds on \(A=\|w\|_\infty\) and \(d w\) of the one-center test. Its Green estimates apply to the weak round Poisson equation. A centered isothermal coordinate for a \(C^{1,1}\) metric is \(C^{2,\alpha}\), \(0<\alpha<1\), by the elliptic coordinate equation in local charts. Centering and phase vary continuously by the same normalized construction. Uniform \(C^{1,1}\) bounds and \(C^1\) continuity give \(C^{1,\alpha}\) continuity of the coefficients on compact subintervals. In particular the angular coordinate has continuous first and second derivatives through the seam.

On the planted round disk write \(G=n\circ(n^b)^{-1}\), taking \(n^b\) there to be the round identification itself. Then \(G^*\sigma=e^{-2w}\sigma\). Choose a spherical rotation to match its value and normalized frame at one interior point. There is a uniform constant \(C_P\) such that
\[
 \|G-\mathrm{id}\|_{C^2}\le C_P(\|w\|_\infty+\|dw\|_\infty)
\]
for sufficiently small right side. Indeed the conformal connection formula gives \(|\nabla dG|\le 3e^{|w|}|dw|\) in the source and target spherical connections. Along bounded-length paths in this round disk the value and differential solve the corresponding frame equations; comparison to the identity, starting with aligned frames, gives uniform \(C^1\) error. Converting the connection estimate to a finite atlas gives the second derivative bound. The constant includes the path length bound and chart margins.

Extend \(G\) across the rim as a \(C^2\)-small diffeomorphism \(I\) of the entire round sphere. For example use the position-vector displacement \(G(n)-n\) in \(\mathbb R^3\), extend in the smooth normal boundary coordinate by three reflected evaluations chosen to match orders \(0,1,2\), cut off in the fixed collar, and normalize back to the sphere. Small \(C^1\) norm gives global invertibility by local invertibility and degree one. Keep \(I=G\) on the entire planted disk. The aligned angular chart \(I^{-1}n\) agrees there with the prescribed chart, including both derivatives on its boundary. Thus
\[
 Y=C+r\, I^{-1}n\quad\text{on }P
\]
has exactly the prescribed two-jet, and reflecting it gives a continuous family of \(C^2\) closed immersions of the original material sphere. At time zero one can take \(I=\mathrm{id}\). If the relative metric error of \(I^{-1}\) is at most \(\eta\), the physical error from the common \(g\) is bounded by \((1+\eta)e^{2A}-1\), directly from \(dr^2+r^2 (I^{-1}n)^*\sigma\). For an actual numerical tolerance both terms require a quantitative estimate.

## Curvature and the two reflected layers

Curvature of \(Y\) is computed from its true derivatives, including the two derivatives of \(I^{-1}\); the [one-center first derivative comparison](./R940-two-scalar-radii-replace-the-entire-spindle-boundary-in-a-whole-sphere-recovery-test.md) prices the step before the diffeomorphism. Here is an additional sufficient check for a common tube radius \(R\). Assume on the upper disk
\[
 (Y-C)\cdot N>R,\qquad |\kappa_i|<1/R,\qquad
 Y_z>R|N_z|\quad\text{off the seam}.
\]
Assume its seam and its signed offsets for \(|\lambda|\le R\) are simple regular plane curves, depending by regular homotopy on \(\lambda\), and that radial projection about \(C\) embeds each such boundary curve in the unit sphere. The latter follows for any simple regular plane curve when \(C_z\ne0\). Each layer \(Y+\lambda N\) projects locally diffeomorphically about \(C\), by its strict support and focal bounds. The map at \(\lambda=0\) is globally embedded because \(I^{-1}n\) is a global angular coordinate. Along the offsets the angular map of the disk has a simple embedded boundary, so the integer count of sheets on each complementary side is unchanged: follow two moving points, one on either side, use the boundary isotopy, and use local invertibility and compactness. The initial counts are one and zero. The layer is embedded, including at the boundary by local injectivity and the two counts. The strict \(z\) inequality separates reflected halves away from their joint rim. Each signed layer is a complete embedded sphere. Outward normal speed is everywhere one. The enclosed domains are strictly nested for sufficiently close levels by the tubular neighborhood theorem and then for any levels by subdivision. This pays the complete two-sign tube. The one-sided inequality and boundary conditions are additional physical tests.

## A weak curvature correction on the same complete angular sphere

A continuous auxiliary scalar \(V\), initially zero, can be priced before uniformizing. Use \(\bar H=e^{2V}H\). The area-normalized curvature error to price is exactly
\[
 \|\bar K-1\|_{L^p(dA_{\bar H}/4\pi)}^p=
 \frac1{4\pi}\int e^{(2-2p)V}\,
 |K_H-\Delta_H V-e^{2V}|^p\,dA_H .
\]
The preceding argument for \(\bar H=e^{2\bar w}n^*\sigma\) uses \(w=\bar w-V\) on the complete glued sphere. Both the physical Gram budget and the collar cost use this actual difference. One may take \(V=0\) on the planted disk, with matching jets at its boundary. This permits cancellation of signed high-frequency curvature errors while charging the size and gradient of the chosen \(V\). It gives a test in terms of second derivatives of the two trial fields. With \(D=dr,\ q=|D|_g^2,\ k=g-D^2\), in two dimensions
\[
 \Delta_h V=r^2\operatorname{tr}_{k}
 \left(\nabla_g^2V+\frac{\langle dr,dV\rangle_g}{1-q}\,\nabla_g^2r\right),\qquad
 k^{-1}=g^{-1}+\frac{D^\sharp\otimes D^\sharp}{1-q}.
\]
Indeed the connection difference of \(k\) and \(g\) is \(-D^\sharp\otimes\nabla^2_g r/(1-q)\); conformal rescaling in dimension two has no first-order term in the scalar Laplacian.

## Prices on the physical motion

[Run 49293919313](https://github.com/Rogerhu12/math-research-public/actions/runs/49293919313) used both physical halves, 143 samples per half, \(C_z=.70\), and both true initial and true middle metrics. On that mesh their minimum \(b^2\) exceeds .1924. Maximum weighted RMS values of the uncorrected squared radii are respectively .35170 and .27776 rounded upward. These are sampled estimates on the cap, using the mirror-disk area weight described in the script. The diagnostic uses eight mirror copies. The single upper disk has four copies, so its own contribution to the auxiliary-sphere RMS is the reported value divided by \(\sqrt{2}\). The first-order budget on this input is separate from its small actual Gram error. No radius field meeting the recovery tolerance, seam cost, focal test and half-space test throughout time has been obtained.