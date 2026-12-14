# Two squared radii suffice for the material motion on a complete free sphere

Put \(S=\arccos(-.157)\), and mark two directions \(p_\pm=(\cos S,\pm\sin S,0)\) on the round parameter sphere. For the actual initial embedding \(X_0(n)=e^{f(n)}n\), assume \(f(p_\pm)=0\) and \(e^f\le1.07\). Thus \(D_0\le2.14\). Write \(g=X_0^*g_{\mathbb R^3}\). On this one fixed metric consider a continuous path in spatial \(C^6\) of positive squared-radius functions \(u_t\), starting at \(e^{2f}/2\). Use
\[
 r=\sqrt{2u},\qquad b^2=2u-|du|_g^2,\qquad
 B=g-\nabla_g^2u,\qquad F=\det_g B-K_g b^2 ,
\]
and the [full-sphere residual norms](./R940-an-RMS-squared-radius-test-without-antipodal-symmetry-recovers-the-whole-physical-spindle-sphere.md)
\[
 \delta_j^j=(4\pi)^{-1}\int_{S^2}r^{4j-3}b^{1-4j}|F|^j\,dA_g.
\]
The following sufficient test uses free fields on the entire sphere. No symmetry, closed hard curve, prescribed open patch or boundary angle is needed.

* Throughout the path require \(b\ge.216,\ \delta_2\le5.8\,10^{-7},\ \delta_4\le.001\), and \(.215\lVert B\rVert_g/b\le.994\), using the symmetric operator norm.
* At the last time require \(r_1(p_\pm)\le.334\) and \(\left|\int b_1\,dA_g/\int b_0\,dA_g-1\right|>10^{-6}\).

Then the recovered actual embedded spheres have uniform relative Gram error \(<.981\) ppm, reach at least \(.215>.1D_0\) at all times, and at the last time both \(\delta_{\rm mat}\ge\sin S-.334>.6535>.3D_0\) and \(\delta_{\rm E}>0\). A refinement on the same \(f,g\) with \(\sup_t\delta_2\to0\), retaining the other bounds, gives physical embeddings with uniform spectral error tending to zero. These are conditional statements. The two field searches linked below have no all-time small residual certificate.

## Physical second form and volume in the original coordinates

The cited recovery gives \(h=r^{-2}(g-dr^2)=e^{2w}\sigma\) in a centered spherical coordinate \(n\), with \(|w|<A=.49\,10^{-6}\). Put \(\omega=e^{-2w}\), \(D=dr\), \(q=|D|_g^2\), \(U=g-D\otimes D\), \(W=\omega+(1-\omega)q\). The recovered position \(Y=rn\) has true metric \(G=\omega g+(1-\omega)D\otimes D\) and positive support \(b'=b\sqrt{\omega/W}\). Indeed \(G^{-1}D=D^{\sharp_g}/W\) and \(b^2=r^2(1-q)\).

The exact two-jet conversion, supplied independently by the C calculation, is
\[
 \mathrm{II}_Y=\frac{\sqrt{\omega/W}}b
  \{B+(1-q)(\omega-1)U+E\},\qquad
 E=r\langle dw,D\rangle_g U-r(1-q)(dw\otimes D+D\otimes dw).
\]
To verify, the difference of the two connections with the last index lowered by \(G\) is
\[
 (1-\omega)(\nabla^2_g r)_{ij}D_k+
 \tfrac12(\omega_i U_{jk}+\omega_j U_{ik}-\omega_k U_{ij}).
\]
Contract with \(rD^{\sharp_g}/W\), substitute \(r\nabla_g^2r=U-B\) and use \(\mathrm{II}_Y=(G-\nabla_G^2u)/b'\) in outward-positive convention. In a \(g\)-orthonormal frame \(D=\sqrt q\, e_1,\ dw=(a,c)\), the \(U\)-normalized matrix of \(E\) is \(r\sqrt q\bigl(\begin{smallmatrix}-a&-\sqrt{1-q}\,c\\-\sqrt{1-q}\,c&a\end{smallmatrix}\bigr)\). Thus
\[
 -\tfrac12|dw|_h\,U\ \le E\le\ \tfrac12|dw|_h\,U.
\]
This bound is continuous at \(q=0\). If \(\epsilon=e^{2A}-1\), then \(G\ge g/(1+\epsilon)\), \(b'\ge b/\sqrt{1+\epsilon}\), and
\[
 \|\mathrm{II}_Y\|_G\le (1+\epsilon)^{3/2}
 \left[\|B\|_g/b+(\epsilon+\tfrac12|dw|_h)/b\right].
\]
Apply the cited gradient estimate with \(p=4,\ p'=4/3\). The Green constant is \([(2\pi/3)/\sin(2\pi/3)]^{3/4}<1.941\), so \(|dw|_h<.00195\). The displayed hypotheses give \(b'>.215,\ .215\|\mathrm{II}_Y\|_G<.996\). The positive radial support and the two strict focal inequalities ensure the whole two-sided tube: for each open offset \(|\lambda|\le.215\) the radial projection is a covering of degree one, and its radial length on each ray grows strictly with \(\lambda\). Distinct offsets are disjoint.

The enclosed physical volume is \(\frac13\int r^3 e^{-2w}dA_h=\frac13\int b\, e^{-2w}dA_g\). Initially \(w_0=0\). Since \(e^{2A}-1<.981\,10^{-6}\), the stated strict interval on \(\int b_1\,dA_g\) ensures the two actual volumes differ. The initial mark separation is \(2\sin S\). Their final physical chord is at most \(r_1(p_+)+r_1(p_-)\), whatever the two recovered directions. Any one rigid registration must leave error at one mark at least half the decrease in this chord. This argument also works for arbitrary marked points with known initial chord.

## An actual spindle origin realizing the two small radii

For the inclined hard spindle, let \(a\in[.66,1]\), \(x=S/a\), and take the star origin on the horizontal symmetry axis at
\[
 d(a)=a\sin(S-S/a)/\sin S.
\]
Subtracting \((d,0,0)\) from either true equatorial marked position gives exactly \(k(a)(\cos S,\pm\sin S,0)\), with \(k(a)=a\sin(S/a)/\sin S\). The final value is \(k(.66)=.33364160277\ldots\). All other directions can be released in the sufficient test above. The full inclined hard patch has a true support margin at this moving origin. In its usual coordinates \(Q=\sqrt{1-a^2\sin^2v}\), \(Z(v)=\int_0^v Q\), the support is
\[
 Q(a\cos v-d\cos(s/a))+aZ\sin v
 \ \ge\ a-d\cos x
 = k(a)\cos(x-S)\ \ge .2098909 .
\]
For \(v\ge0\) the two bounds \(Q\ge\cos v,\ Z\ge\sin v\) give the original \(a\) term. The inclined half-width decreases with \(v\), since the derivative of \((-.157+.29\sin v)/\cos v\) is positive. Since \(d\le0,\ Q\le1,\ \cos x<0\), the displacement term also has the asserted sign. Both positive factors in the final lower bound increase with \(a\). The corresponding numerical margins follow, for example, from \(1.72844856<S<1.72844858\) and sine and cosine Taylor bounds on these arguments.

This center lies strictly inside the [complete arclength-parametrized waist](./R940-the-entire-spindle-return-disk-can-keep-every-azimuthal-material-length-including-nonplanar-latitudes.md), including its returning portion. Use its limiting unsmoothed equatorial construction with front arc \(S\), reverse radius \(c=.208\), \(q_0=\pi-x\), \(P=\pi-S\), \(q\in[q_0,\pi/2]\), rear radius \(R=(a+c)\sin x/\sin q-c\), straight length \(l\). In fact \(q\ge P\): with \(\Delta=x-S\),
\[
 (P+cq_0)\sin S-P(a+c)\sin x
 \ge \Delta\sin S(P/x-c)\ge0 .
\]
Here \(\sin x\le\sin S\), \(a=S/x\), \(P/x>.53\), and the clock uses the increasing function \(q/\sin q\) capped at \(\pi/2\). The rear circle center is \(x_0=(a+c)\cos x+(c+R)\cos q-l\). The inequality \(q\ge P\) gives \(x_0-d\le c\sin(S-x)/\sin S\le0\). Hence throughout the rear arc its support relative to \(d\) is at least \(R\ge(.66+c)\sin(S/.66)-c>.2253\). Along the reversed arc the support plus \(c\) is a linear function of its unit normal. The shorter positive sine interpolation between its endpoint normals has weights whose sum is at least one, and therefore the support is at least the smaller endpoint support. A straight portion has constant support. The entire waist consequently exceeds .2098909 before smoothing. Slightly enlarge the retained front material arc, apply the relative smoothing and period correction from the cited construction, and retain \(>.2098\) throughout, by strict uniform margin. This last conclusion concerns the closed planar waist and the separate hard patch. The remaining free surface still has to meet the global field test.

The initial metric and two terminal values in the sufficient test permit substantially more physical freedom than the returning waist used to produce the input. The [direct global harmonic field calculation](../scripts/r940_fit_the_wholly_free_squared_radius_at_two_material_marks_and_one_true_initial_metric.py) retains only the two marked values and the true initial metric law. A [separate full-disk calculation](../scripts/r940_center_the_actual_arclength_spindle_waist_at_its_two_fixed_material_rays_and_fit_the_remaining_closed_disk.py) starts with the arclength waist at its moving origin. Both search true scalar fields on the entire sphere.