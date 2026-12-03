# The free spherical bridge can preserve strict support on the entire J12 sphere

Use branch II of the [registered J12 sphere construction](a-genuine-embedded-sphere-joining-the-full-J12-shoulder-to-a-shallow-positive-polar-disk.md), with \(P=.37,\ h=1.41,\ \tau=7/50,\ V=-19/20\). There exists a \(C^2\) completion preserving the true endpoint material jets, the genuine upper shoulder and whole positive polar disk, and the strict diameter bound \(D<2.94\), for which the outward origin support is strictly greater than \(r=.30\) on the **entire closed sphere**. The construction below proves support, including on the free annulus. Control of its two curvatures is a separate problem. If their absolute values are everywhere strictly below \(1/r\), the already-proved global support condition gives reach at least .30 and hence \(>.10D\). The bridge is also where its circle-phase metric defect must be removed.

Write \(\lambda\) for latitude angle on the unit sphere, \(\eta=\sin\lambda\), \(\phi\) for longitude and \(R(\omega)\) for the physical radius. For \(\nu\) the outward normal of a radial graph, put
\[
 f=\arccos(r/R),\qquad X\cdot\nu=R/\sqrt{1+|\nabla_{S^2}\log R|^2}.
\]
For \(R>r\), the strict support inequality is exactly \(|\nabla_{S^2} f|<1\). We construct \(f\) on the strip with a uniform strict Lipschitz margin and with the correct end germs. All Lipschitz constants below use the geodesic distance on the unit sphere.

**The lower rim.** Write its horizontal polar radius as \(b(\phi)\). The support of the horizontal plane curve with its outward normal is
\([X_h,e_h]/|e_h|>.319\) by the shoulder estimates. Extrude that curve vertically and close it using horizontal planes at \(\pm2\). This auxiliary radial surface is given by the minimum of \(b(\phi)/\cos\lambda\) and \(2/|\sin\lambda|\), with the usual infinite values at the axes. Its support on each smooth face is at least .319 and its radius is uniformly bounded above. The convexity of the horizontal curve is unnecessary. Its radius is \(>r\) everywhere. Every smooth branch active in the minimum has a uniform strict gradient bound for its corresponding \(f\). At any seam this remains a local Lipschitz bound by the minimum representation and continuity of the active faces. Integration along shortest arcs, or the local-to-global length-space property, makes this a global Lipschitz bound strictly below one. The constant-height auxiliary faces do not reach the prescribed upper rim, so its \(f\)-trace agrees with the true physical rim's values.

**The upper rim.** Retain the genuine disk on its pole-side spherical domain. On its equator-side complement in the northern hemisphere extend its \(f\) as \(f_{\rm rim}(\phi)\), constant in latitude at fixed longitude. The disk's own support \(>.35h\) supplies a strict uniform bound throughout its part. At the rim, if \(\rho_h\) is the horizontal radius and \(P\) the true boundary speed, the angle estimates of the shallow-disk theorem give
\[
 \frac{\rho_h}{P}\,\phi_u
 =|E_h|\sin\angle(X_h,E_h)
 \ge\cos(A/2)\cos A>.82(.35),\qquad A=\kappa_*T_D<1.204.
\]
Here \(E=X_u/P\). Using \(|R_u|\le P\) and \(\cos\lambda_{\rm rim}=\rho_h/R\) we obtain
\[
 \frac{|(f_{\rm rim})_\phi|}{\cos\lambda_{\rm rim}}
 \le \frac{r}{\sqrt{R^2-r^2}\cos(A/2)\cos A}
 <\frac{.30}{\sqrt{1.165^2-.30^2}(.82)(.35)}<.94 .
\]
Cosine only increases on the extension down to the equator. Reflecting this auxiliary scalar through the equator gives a global function of Lipschitz constant \(<1\), including across the two seams, by the corresponding piecewise length bound. Thus every pair *on* this prescribed boundary satisfies the true global spherical chord-angle Lipschitz condition.

**Across the gap.** For any lower-rim point the height is \(>.01+.353\sqrt{1-.0336^2}>.362\), since the true upper outlet has \(t=t_*+.028>.353\). Its horizontal radius exceeds .357, hence \(R>.508\). The upper rim has \(R>1.165\), and both rims have \(R<1.47\). Consequently their values satisfy
\[
 .93 < f <1.367 .
\]
The lower rim latitude is \(<.800\); the upper rim latitude is \(>1.24\). Any pair on opposite boundaries has spherical distance \(>.44\) and \(|\Delta f|<.437\), including arbitrary differences in longitude. These elementary decimal inequalities also follow from the alternating Taylor bounds for sine and cosine on this interval. This proves a single Lipschitz constant strictly below one on the union of the two rim curves.

**Exact boundary jets and smooth extension.** Each true smooth retained collar has support \(>r\), and radial projection is locally a diffeomorphism. Continue it as a \(C^2\) radial graph slightly across its boundary using a collar extension. On compact neighborhoods the resulting two \(f_i\) have smoothness \(C^2\) and uniform gradient \(<1\). The union of sufficiently narrow closed collars carries a trace with Lipschitz constant \(k<1\) in ambient spherical distance. To see this, choose \(k\) strictly above the two uniform neighborhood gradient bounds and the union-of-rims trace constant. If shrinking collars violate that \(k\), take limiting points on their rims. Distinct points contradict the trace bound by a positive margin. Coincident points lie on the same rim, and their short minimizing geodesic stays inside the fixed neighborhood on which that \(f_i\) has the uniform gradient bound.

Extend by the scalar formula \(\inf_y (f(y)+k\,d_{S^2}(\omega,y))\) over that compact collar union. Clamp between constants strictly inside \((0,\arccos(r/1.47))\) which contain both collars' values. The extension is globally \(k\)-Lipschitz and is exactly the selected \(C^2\) functions on the collars. Average its rotations over a smooth approximate identity in \(SO(3)\). The averages are smooth with Lipschitz constant at most \(k\), uniformly approach the extension, and remain inside the same constant interval. Use a fixed smooth cutoff supported in the collar interiors to restore the two exact \(C^2\) functions near the actual rims. The convex combination of the two gradients stays below \(k\); the additional gradient term is bounded by the cutoff derivative times the uniform approximation error. Select the averaging radius sufficiently small. The restored function has gradient uniformly below one and radius uniformly below 1.47. If needed, average the final functions over the finite half-turn symmetry, which preserves all the boundary data and the strict bounds.

Invert \(R=r/\cos f\) and use this graph between the true rims. The increasing meridian density and degree-one longitude construction of the [two-rim annulus theorem](an-embedded-world-bridge-with-two-prescribed-rim-jets-in-a-spherical-annulus.md) recovers the prescribed material coordinates. Its \(q\) and angular map can agree with the actual collar coordinates near the ends (or can match their two-jets); the radial function just constructed agrees with their actual spatial germs. This step changes no world points. The full sphere now has the asserted origin support.

For determining the remaining curvature of a proposed bridge, let \(h_0\) be the unit spherical metric. In the convention of positive curvature for an outward round sphere, its exact first and second forms are
\[
 I=R^2(h_0+\tan^2f\,df\otimes df),\qquad
 II=\frac{R}{\sqrt{1+\tan^2 f\,|\nabla f|^2}}
       (h_0-df\otimes df-\tan f\,\nabla^2_{S^2}f).
\]
Indeed, the radial-graph second form is \(R(h_0+d\log R\otimes d\log R-\nabla^2\log R)/\sqrt{1+|\nabla\log R|^2}\). Thus the unresolved pointwise curvature condition is exactly the pair of strict two-dimensional inequalities \(-I/r<II<I/r\) on the free bridge. Smoothing a Lipschitz extension alone does not establish those Hessian bounds or the fixed metric.