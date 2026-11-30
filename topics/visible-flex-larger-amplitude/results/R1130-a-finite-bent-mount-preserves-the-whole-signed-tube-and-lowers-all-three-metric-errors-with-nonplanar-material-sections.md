# R1130. A finite bent mounting preserves a whole signed tube and has a strictly smaller three-row error after a genuine nonplanar material registration

We work on the dimensions and the family of initial metrics of R1124–1128. We first give the limitation on every *moving*, possibly nonparallel plane of exact sections. The estimated total rotation of its normal is \(<.036\) on the actual lower protector when the required thickness holds. R1108's full-turn argument concerned mutually parallel section planes. The normal estimate here allows all section shapes, poses and in-plane registrations to vary. It forces a genuinely nonplanar material correction for a finite tilt. We then give one explicitly. Its closed whole-image stroke and fixed grip exceed the requested ratios, it has a positive quotient even by reflections, and its whole signed normal product is injective through .222 throughout the phase. The uniform three-row error is reduced below .84; one real station still has radial error greater than .73. This is a finite comparison and excludes completion by refining this particular unaltered formula.

## An exact test in the original material, including possible plane rotations

On the original unmodified lower protector use \(g=H^2ds^2+du^2,\ H=1+\kappa_0(s)e(u)\) and the same material period \(L<8.38\). Orient \(u\) to run from wall to lower cap here. If every complete \(s\)-circle of a \(C^2\) isometric embedding lies in a plane, choose its continuous unit normal \(n(u)\) starting from the original axial direction along a strongly continuous isometric family. The plane and its offset are \(C^1\) in \(u\): locally take any three noncollinear marked points on the simple closed section and use their normalized cross product. Write \(F_u=b N_p+\ell n\), with \(N_p\) the outward unit normal within the plane; there is no section-tangent component since \(g_{su}=0\). Thus \(b^2+\ell^2=1\). Take a radial station with \(e_u\ne0\). Differentiating \(|F_s|=H\) gives \(H_u=H\kappa_p b\), with the signed curvature chosen positive on a convex circle, since \(n\) is spatially constant on that circle. Hence the curvature cannot vanish, the embedded complete plane curve is strictly convex, \(b\) has constant nonzero sign, and in its own outward angle \(\vartheta\)
\[
                 {1\over2\pi}\int_0^{2\pi}|b|\,d\vartheta=|e_u|.            \tag{1}
\]
Here \(\int H_u ds=2\pi e_u\) uses the complete original contour, irrespective of the candidate's own registration. The surface-normal curvature of this circle is bounded in absolute value by \(1/r\) if the reach is at least \(r\). Its geodesic curvature has magnitude \(|H_u/H|<.331\), so the radius of curvature in its plane is bounded below by \(\rho=(r^{-2}+.331^2)^{-1/2}\). Since \(D_0>7.10\), \(r\ge.03D_0\) allows the common smaller value \(\rho=.212\).

Put \(k=|n'(u)|\). If \(k>0\), differentiating the plane equation \(F\cdot n=p(u)\) gives \(\ell=p'-F\cdot n'\). Choose the horizontal axis within the plane along \(n'\), with coordinate \(X\), so \(\ell\) decreases at exact rate \(k\) as \(X\) increases. On a convex plane curve of radius of curvature at least \(\rho\),
\[
        X(\vartheta)-X_{\min}\ge\rho(1+\cos\vartheta).
\]
Indeed \(dX/d\vartheta=-R(\vartheta)\sin\vartheta\); integrating from the minimum at \(\pi\) on either semicircle proves the inequality. At a phase with \(\ell\ge0\) on this circle we consequently have
\[
 |b|=\sqrt{(1-\ell)(1+\ell)}
          \ge \sqrt{k\rho(1+\cos\vartheta)},\qquad
                 k\le {\pi^2\over8\rho}\,e_u^2 .                           \tag{2}
\]
At phase zero the plane normal is oriented so that \(\ell=z_u>0\). There can be no first phase at which its minimum on this entire material circle reaches zero: at that phase (2) gives \(k<.040\), while the range of \(\ell\) is at most \(k\) times the section diameter. Its length \(\int H ds=L+2\pi e<8.56\) bounds its diameter by 4.28. Thus \(0\le\ell<.172\) on that circle, giving \(|b|>.98\) everywhere contrary to (1) and \(|e_u|<.082\). This covers \(k=0\) as well. The argument is pointwise in \(u\), so no uniform positive minimum over phases was assumed in advance. The finitely many isolated zeros of \(e_u\) are covered in (2) by continuity. In particular no unobserved change of axial branch at a trough is used.

Integrate (2). The actual parallel coordinate satisfies \(e_u=\sin\theta_p,\ du=\sqrt{1+d'^2}\,d\zeta-.228\,d\theta_p,\ \tan\theta_p=d'\). The two end slopes are zero, so the entire \(\int\sin^2\theta_p\,d\theta_p\) term cancels. Therefore
\[
     \int |n'|\,du
       \le {\pi^2\over8(.212)}\int_0^{2.75}{d'^2\over\sqrt{1+d'^2}}d\zeta
       \le {\pi^2\over8(.212)}{.225^2\over3(2.75)}
       <.036 .                                                          \tag{3}
\]
The last bound is the true two-peak derivative estimate R1113 §1. It applies also between any two interior stations of this unmodified protector. In particular if two genuine material end circles lie in planes at angle greater than .036, no whole-exact, sufficiently thick, continuously plane-section realization can join them through it. This test is not a \(10^{-6}\) argument and does not require actual *spatial* sections to be planar in a potential unrestricted solution.

## Finite bent body avoiding the two curvature resets

Use centered world axes \(x,y,z\) with \(z\) increasing upwards, and abbreviate \(h=-z\) on the lower side. Put \(b_0=1.29,\ B=2.572\). On the lower side interval \(1.13<h<3.07\) use the following two genuine active subintervals:
\[
 I_1=(1.13,2.397),\qquad I_2=(2.490,3.070).
\]
The first and second reset pulses are excluded: for the first the entire core range \(.242\le\alpha\le.258\) has \(h\le .38+2.75(.258)+.019<1.109\); for the second the entire range \(.742\le\alpha\le.758\) has \(2.401<h<2.484\). On the supports which remain \(d''\) is nonnegative and at most \(.90/2.75^2\). Thus for the true horizontal increment as a function of \(z\), \(|e_z|<.082,\ |e_{zz}|<.13\), by \(e_z=\pm\tan\theta_p\) and the exterior-parallel derivative \(|e_{zz}|=(\sec^3\theta_p)|k_c/(1-.228k_c)|\). No estimate \(|e_{zz}|<.13\) on the narrow opposing spikes is asserted.

On each \(I_j\) put a smooth \(w\) equal to six except on its first and last intervals of length .145. On these ramps use \(6P_0(v/.145)\) and its reversal, where \(P_0\) is the R1128 symmetric monotone cutoff, \(0\le P_0'\le1.16,\ P_0(v)+P_0(1-v)=1\); here \(v\) before normalization is distance from the corresponding end. Take \(w=0\) elsewhere. Then \(|w'|\le48\). Define
\[
 k_1=(1-1/\sqrt{1+w})/B,\quad k=t k_1,\quad
 \phi(z)=\int_{-\infty}^z k(\zeta)d\zeta,\quad
 E=(\cos\phi,0,-\sin\phi),\quad U=(\sin\phi,0,\cos\phi).
\]
For \(0\le t\le1\) take \(\Gamma'=(1-b_0 k)U\), with \(\Gamma=ze_z^{\rm world}\) below the support, and the actual ambient map \({\cal B}(X,Y,z)=\Gamma(z)+X E(z)+Y e_y\). The bare lower side has horizontal footprint \(C_0(s)+e(z)n_0(s)=(X,Y)\), \(|X|<1.282\). Its longitudinal factor
\[
             a=1-(b_0+X)k,\qquad 1/\sqrt7\le a\le1,\quad
             |k|\le k_0=(1-1/\sqrt7)/B<.242 .                         \tag{4}
\]
Angular and mixed rows before re-marking are exactly original on the active body. Its genuine unit-radial speed squared is \(A^2=e_u^2+a^2 z_u^2\). At an unchanged reset or an end collar \({\cal B}\) acts by a single Euclidean motion on a neighborhood.

For \(t=1\) write \(\Theta=\int k_1 dz\). Concavity of \(k_1\) as a function of \(w\), the mean-three symmetry of each ramp and the two lengths give
\[
 .376<k_0(1.847-.290)\le\Theta
       \le k_0(1.847-.580)+.580\,{1-1/\sqrt4\over B}<.420 .            \tag{5}
\]
The first inequality uses the line segment below the concave graph. The early interval in the upward traversal is \(I_2\), whose mass is at least \(k_0(.580-.145)\). Its center is a distance \(1.940-.290\) from the final \(z_e=-1.13\); the center of \(I_1\) is a distance \(1.267/2\) from \(z_e\). By their exact symmetries \(\int_{-3.07}^{-1.13}\phi\,dz>.343\). As a result
\[
 \Gamma_x(z_e)=\int\sin\phi\,dz-b_0(1-\cos\Theta)
               >(.970)(.343)-1.29(1-\cos .420)>.219 .
\]
The original rightmost mark of the proximal upper cup has \(z>.38+2.75-.001=3.129,\ X>1.248\): there \(d=d'=0\), the horizontal padding is .25 and the R1107 displacement is \(<.001\). At the terminal phase its new \(x\) exceeds
\(.219+(3.129+1.13)\sin(.376)+1.248\cos(.420)>2.91\).
The entire old physical sphere has \(x<1.282\). Even allowing a .002 change of the actual upper mark from the small genuine nonrigid upper assembly, this gives a held lower bound \(>1.62>.20(7.384)\). No single marked distance is being substituted for distance to the entire original image.

There is also a genuine quotient witness. At \(t=1\) the body volume of the original symmetric bare sphere changes under \({\cal B}\) by
\[
       -\int k_1(z)\int_{\Omega(z)}(1.29+X)\,dX\,dY\,dz .
\]
The centered reference side slices on these active ranges are centrally symmetric and contain the rectangle \([-1,1]\times[-.70,.70]\). Hence the absolute loss exceeds \(1.29(2.8)(.376)>1.35\). Inactive portions undergo local determinant one. The statement uses the global injectivity of \({\cal B}\) on the enclosing strip: its vertical coordinate at fixed \(X,Y\) increases strictly by (4) times \(\cos\phi\), and its horizontal derivative at fixed vertical coordinate is \(1/\cos\phi>0\). The small true upper nonrigid field and lower reciprocal cap motions specified below can retain a volume gap \(>1\). Body volume is continuous for these compact \(C^1\) perturbations, e.g. by the boundary integral of \(F\cdot N/3\). Proper and improper ambient rigid motions both preserve body volume. Compactness of rotations and boundedness of translations along any hypothetical congruence-approximating sequence show that the quotient Hausdorff distance is then strictly positive.

## The entire signed normal tube

First treat the active lower side and every possible pair within it, including normals with an angular-axial slope. Extend the lower *moulding* profile \(e(z)\) by zero beyond both stationary end troughs into infinite straight capped-outline cylinders; their zero jets through order two agree. This is an auxiliary two-ended side, without the plates. On the unaltered high-curvature meridians of the original side the physical normal curvature bound is supplied by its old tube through .2222, or by the explicit exterior-parallel curvature formula R1117. In the auxiliary straight parts the absolute curvature is at most 4. All the following inequalities on varying \(k\) are direct physical ones.

Put \(T_h\) and \(n_h\) for the true unit tangent and outward normal in the instantaneous \((E,e_y)\) plane, \(\rho=1/\kappa_0+e>.2492\). With \(D=(a^2+e_z^2)^{1/2}\) the actual orthonormal directions are \(T_h,(a U+e_z n_h)/D\), and
\[
                 N=(a n_h-e_z U)/D.
\]
Writing \(n_x=n_h\cdot E,\ T_x=T_h\cdot E\) gives the entries of the signed curvature matrix, up to the common choice of orientation,
\[
 b_{11}=-a/(\rho D),\qquad b_{12}=k e_z T_x/D^2,\qquad
 b_{22}=[k n_x(a^2+2e_z^2)+a e_{zz}+(b_0+X)k'e_z]/D^3 .              \tag{6}
\]
For example \(a_z=-(b_0+X)k'-k e_z n_x\) at fixed mark, and \(E'=-kU\). Thus it is not correct to discard the acceleration of the moving span, or to replace \(D\) by the original unit material speed. From the clock one has \(|k'|/a^3\le |w'|/(2B)\): indeed \(a\ge1-Bt k_1\ge(1+w)^{-1/2}\). Consequently
\[
 |b_{11}|<4.014,\quad |b_{12}|\le .242(.082)7<.140,\quad
 |b_{22}|\le .242\sqrt7+2(.242)(.082)^2\,7^{3/2}
                  +.13(7)+.082(48)/2 <3.59 .
\]
The largest absolute eigenvalue is less than 4.16 by the two row sums. In the regions where \(k=0\) on an open neighborhood the surface is exactly in its original rigid pose locally, including the real positive resets. These estimates ensure the regularity of every signed offset surface \(F+\ell N\) for \(|\ell|\le.222\) at every point of the whole auxiliary extended side.

For global injectivity, write such a point as
\(q=\Gamma(z)+(X+\ell a n_x/D)E(z)+(Y+\ell a n_y/D)e_y+\delta U(z)\), \(|\delta|=|\ell e_z/D|<.049\). There is a unique neighboring normal cross-plane of the axis through \(q\). In fact \(f_q(v)=(q-\Gamma(v))\cdot U(v)\) has \(f_q(z)=\delta\) and \(f_q'(v)=k(v)(q-\Gamma(v))\cdot E(v)-(1-b_0k(v))\). For \(|v-z|\le.26\) the horizontal component in this formula has absolute value \(<1.814\): use \(1.282+.222+.049+.26\), \(|\Gamma'|\le1\) and a rotation in the \(E,U\) plane (the \(e_y\) coordinate plays no part). Thus \(f'_q<-.248\), and its zero \(Z\) has \(|Z-z|<.20\). At this plane write \(q=\Gamma(Z)+X'E(Z)+Y'e_y\) with \(|X'|<1.814\). This moving coordinate chart is globally one-to-one on \(|X'|<1.82\): \(1-k(b_0+X')>.247\), and the fixed-height argument giving the positive derivative \(1/\cos\phi\) applies verbatim. In particular the chosen \(Z\) is a single smooth coordinate of \(q\).

The radial dot product at \(q\) is strictly positive:
\[
       N\cdot(q-\Gamma(Z))
           \ge {a\over D}\, n_h\cdot(XE+Y e_y)-.222-.20 >.49 .
\]
Here \(a/D\ge[1+7(.082)^2]^{-1/2}>.977\) and every centered horizontal support along the side is at least \(.70-.0013+.25-.00077>.947\). Since the tangent plane of a regular signed parallel at \(q\) has the same normal \(N\), projection to \(Z\) and the polar angle of \((X',Y')\) is a local diffeomorphism on the entire offset. It is proper on the cylinder, by \(|Z-z|<.20\) and the compact material angular circle. Its image is open and closed and it is a covering. Far down the infinite straight end a signed parallel is just the normal parallel of the strictly convex planar contour of minimum radius .25; it has positive radius of curvature, encloses the center, and each polar ray meets it exactly once. Thus the covering has one sheet for every fixed \(\ell\). Denote its radial graph by \(r(Z,\vartheta,\ell)\). At fixed \(Z,\vartheta\), differentiating the physical graph in \(\ell\) gives \(N\cdot(\partial_\ell r\,\widehat R)=1\), since the changes of material point only add tangential displacement. Hence \(r\) increases strictly with \(\ell\) at *every* common coordinate. The full three-dimensional signed product of the auxiliary side is injective, including pairs with different offsets or different material sections.

To attach both ends without inferring global reach from separate pieces, use transverse physical planes. In the original lower, unaltered straight mounting near \(z=-3.10\), all the signed parallels of the original curved side cross that plane in complete loops from the unchanged material piece. Concretely at the lower proximal lip station \(z=-3.13\), the axial offset is zero because \(e_z=0\); at \(z=-3.07\) it has magnitude \(<.019\). The axial location \(z-\ell e_z/(1+e_z^2)^{1/2}\) varies strictly increasingly there by the original curvature bound. Thus the full intervals of offsets on this plane come from the original product. In the bare lower original convex lip the exterior surface is the core parallel at .228, so a signed offset \(|\ell|\le.222\) lies at height at most \(-3.13\): its core height is \(\le-3.13\) and its outward normal's vertical component is nonpositive with coefficient \(.228+\ell>0\). The original flat plate has the same property. In the upper overlap one can take the physical plane at axis station \(Z=-1.10\), perpendicular to \(U\) of the final mounting. Since at \(z=-1.13\) and \(-1.07\) the original side signed-axial excursions have magnitude \(<.019\), all signed cross loops of that plane again lie in the common rigid overlap. The rest of the upper body above the lower protector is separated from that plane already by its original axial height, by more than .222. On the proximal unchanged side \(z\le-.80\) use the sharper .019 side axial offset until that separation is achieved. The distinction between the two fixed world planes and the auxiliary varying chart introduces no extra intersection: along fixed \(X',Y'\) in the valid auxiliary chart the derivative of the projection onto the chosen end-axis direction is \([1-k(b_0+X')]U(Z)\cdot U_{\rm end}>0\). Thus the specified inequalities in plane height split the physical sets themselves. Between the planes use the already proved signed product of the auxiliary surface, outside them the respective original signed products in their actual rigid poses. On each intersecting plane the full annular cross section is exactly the common product, and the unique offset/foot on the overlap is the same one. This proves injectivity for the entire closed bare physical shell, not just for the graphs of its individual meridians.

For the small distal modifications the order of choices can be made precise. Use the strict width .222 on the desired final family and initially use a slightly larger test width, e.g. .2221, in the preceding argument for the bare reference. All its displayed strict inequalities, plane separations and covering estimates persist there; the original modified upper cap and unmodified lower cap have the old products through at least .2222. On the lower side first cut off the original infinitely flat terminal graph in a sufficiently small existing radial window, as in R1124. Its \(C^2\) cost tends to zero even after differentiating the rescaled fixed cutoff, because all its jets vanish at the face rim. At fixed window take the single fixed amplitude \(\gamma>0\) of the original separated \(P,Q\) sufficiently small. Through the *entire* compact interval \(1\le\lambda\le2\), the two horizontal primitives and vertical change of \(D_\lambda\), including a fixed extension/cutoff in that window, converge in physical \(C^2\) to the flat baseline as \(\gamma\downarrow0\). All derivatives of the fixed bumps are finite; the denominators in the primitive are uniformly positive. The changes occur strictly below the varying mounting. If retaining the four extra R1125 outward sectors, choose a shorter fixed penetration after fixing this \(\gamma\). Their two-jets agree with the separated baseline at the last constant cutoff radius and vary continuously uniformly in \(\lambda\); extending their *difference from the existing cutoff comparison* is harmless in \(C^2\) on a short collar because both the two-jets there and their higher radial jets agree at that radius. For the latter observation the radial cutoff has zero jet of every positive order there and (6) of R1125, with its nonzero denominator, recursively gives the same true normal jets. Multiplying the difference by a rescaled cutoff in a shorter collar then tends to zero in \(C^2\); do this on smaller angular windows for the four outgoing portions. Alternatively keep just the full necessary true lower disk/outer incollar, which requires no sector extension theorem for the tube.

The compact signed products of the finitely parametrized bare mounted family at .2221 have locally nonsingular derivatives and are globally injective as just proved. By uniform inverse estimates in finitely many patches and compact separation of parameter pairs off their diagonals, all sufficiently small physical \(C^2\) changes over the whole family have injective signed products at .222. Small changes localized at the lower cap also preserve separation from the lower cutting plane (there was a .030 bare height margin). The original upper near-state ring, both sides of its wall and its lower sleeve, taken at \(\sigma t\) for one sufficiently small fixed \(\sigma>0\), may be kept rather than the bare original upper sphere: join their small Cartesian differences outside their already paid portions as in R1128, strictly above the active mounting, where the pose is one rigid motion. If a whole upper R1107 disk is included, use a genuine small smooth Dirichlet choice and its earlier proper spatial join, without asserting its eventual exact Cauchy compatibility with an already prescribed different upper sleeve. Compactness also preserves the preceding volume and support margins. The true lower cap is \(D_{1+t}\) everywhere on its original full disk and has its original fixed open grip of diameter \(>1.99\).

These choices concern small parameters already left free in R1124; one fixes the window, \(\gamma,\sigma\) *once* before varying \(t\). If an independently specified numerical member of the R1124 family has been frozen without this full-\(\lambda\) distal smallness, the auxiliary-side product above still holds on that member, and the whole-product argument holds near \(\lambda=1\); the finite distal \(C^2\) comparison for that additional member is a separate condition. We have not retrospectively inferred the full endpoint bound merely from its initial reach. For the fixed member selected here, \(D_0<7.384,\ .222>.03D_0\) on the entire closed shape. No spatial mesh or phase discretization is used for that geometric estimate.

## A material correction with the two other rows actually charged

A radial inverse clock applied separately at each angle is not an isometry: it changes both the cross derivative and the angular speed. Here all three entries admit explicit simultaneous bounds on the above finite physical mounting. On the unchanged lower protector choose the original arclength \(v\) increasing with world \(z\) (reverse the previous lower \(u\) orientation for this calculation only). Thus \(z_v>0,\ z_v^2+e_v^2=1,\ 1\le dv/dz=\sqrt{1+e_z^2}<1.004\). Let \(\psi(v)\) be a fixed smooth cutoff between zero and one, equal to one on the *whole* \(z\)-interval \([-3.07,-1.13]\), tapering to zero within .020 in \(z\) on either side. This is before the actual fixed \(A_-\) collar and outside the changed lower cup. Define, with \(k_1\) pulled back by the true \(z(v)\),
\[
  K_0=\frac{\int k_1(v)dv}{\int\psi(v)dv},\qquad
  J(v)=\int_{-\infty}^v[K_0\psi(q)-k_1(q)]dq .
\]
There is no nonperiodic angular inverse. \(J\) vanishes on open radial collars of both ends, by its actual normalization. Directly from (5) and the \(v/z\) speed bounds,
\[
 .187<K_0<.217,\qquad |J|<.844,\qquad 0\le k_1\le k_0<.242 .
\]
For the first lower bound use \(\int k_1dv>.376558\) and \(\int\psi dv<1.980(1.004)\); for the upper bound use \(\int k_1dv<.41918(1.004)\) and \(\int\psi dv\ge1.94\). For the absolute primitive bound one can simply use \(\int |K_0\psi-k_1|\le2\int k_1dv\).

Fix a smooth periodic *angular* bump \(0\le\omega(s)\le1,\ |\omega'|\le1\) supported on one proper open arc and positive somewhere; scale any nonconstant smooth bump down to meet these fixed bounds. Put \(D_s^{\,0}=4(1+.006\omega(s))\), denoting this scalar by \(D_0(s)\) in the next three displays only (it is not the diameter). The new finite position is the already defined physical surface evaluated at the true inverse material label:
\[
 u=v+tD_0(s)J(v),\qquad
 H_*^{\rm ref}(s,u)=1+\kappa_0(s)e(u),\qquad
                    \widetilde F(s,u)={\cal B}(F^0(s,v(s,u))) .
                                                                         \tag{7}
\]
This expression is for the active lower portion; both ends use the actual small changes already specified and (7) is identically the original registration on their collars. The full target metric is fixed at the zero-phase position in the *original* \((s,u)\), not re-evaluated at \(v(s,u)\). Write \(h=1+tD_0(s)(K_0\psi-k_1)\). Since \(\psi=1\) wherever \(k_1>0\), \(h>.778\); for instance \(1-4.024(.242-.187)>.778\). The inverse is a full diffeomorphism on each copy of the radial interval, and
\[
 v_u=1/h,\qquad v_s=-tD_0'(s)J/h,\qquad |v_s|<.0261,\quad v_u<1.286 .
\]
The actual Gram entries are
\[
    g_{ss}=H(s,v)^2+A^2v_s^2,\qquad
    g_{su}=A^2v_sv_u,\qquad g_{uu}=A^2v_u^2 .                         \tag{8}
\]
In particular the remaining true mixed row is not silently counted as zero.

Here is the uniform relative bound, including simultaneous eigenvalue errors. \(A\le1\) and \(A\ge1-Bt k_1\). On the support of \(k_1\) the lower speed ratio is bounded by
\[
 {A\over h}\ge
 {1-Bt k_1\over1+tD_0(s)(K_0-k_1)}>.418 .
\]
To check the minimum, at fixed \(k_1\) and other constants the fractional-linear function is monotone or constant in \(t\). At \(t=1\) it is fractional-linear in \(k_1\) on \([0,k_0]\). Thus only the admissible extreme corners matter, as well as value one at \(t=0\). At \(k_1=0\) use \(1/(1+4.024(.217))>.533\); at \(k_0\) use \(1/\sqrt7\) in the numerator and \(1+4(.217-k_0)<.901\) in the denominator. In the outside taper \(\psi\in[0,1]\), \(k_1=0\), so the previous zero-curvature-clock bound still applies. This gives
\[
      |g_{uu}-1|<.826,\qquad
      |g_{su}/H_*^{\rm ref}|<.034,\qquad
      |g_{ss}/(H_*^{\rm ref})^2-1|<.250 .                             \tag{9}
\]
For the upper radial bound use \(A/h<1/.778\); on the full active radial range \(.9969<H,H_*^{\rm ref}\le1.1128\), using the actual \(\kappa_0\le4,\ - .00077<e\le.0282\). Then (8) gives the last two bounds including the new angular-speed contribution. A symmetric matrix with diagonal absolute bounds .826,.250 and off-diagonal .034 has operator norm at most
\[
 (.826+.250)/2+\sqrt{[(.826-.250)/2]^2+.034^2}<.829 .
\]
These are in the orthonormal frame of the *original* fixed \(g^{\rm pre}\). Off the re-marked side all bare rigid pieces have zero relative error. The lower true disk/rigid-to-disk spatial interpolation and any retained upper nonrigid sleeve with its outer spatial join tend uniformly in \(C^1\) to the bare fields for the choices already described, hence keep the whole closed relative error \(<.84\). The smallness can be chosen simultaneously with the signed normal, volume and end constraints by compactness. On their paid exact open portions no perturbation bound is needed for the Gram entries. The re-marking does not change any physical image or its reach, and it vanishes on collars of both bounding material regions.

There are genuinely nonplanar *material* sections, even though the image of the active side still admits another foliation by plane curves. At any \(t>0\) choose a station \(v_*\) with \(J(v_*)\ne0\), and take \(u=v_*+4tJ(v_*)\). At all marks where \(\omega=0\), the material section contains the genuine open strictly curved planar arc at that common \(v_*\). Where \(\omega>0\), the inverse differs from \(v_*\) by (7). The point is outside the plane of that open arc: along the source ray at fixed mark the derivative in \(v\) of height projected on \(U(z(v_*))\) is positive, since the main term is \(a z_v U(z(v))\cdot U(z(v_*))\ge(1/\sqrt7)(1/1.004)\cos(.420)\), and the horizontal variation has magnitude \(|e_v|<.082\). Hence only \(v_*\) on that true ray hits the indicated plane. This explicitly releases the plane-section restriction of (3), and (8) charges the cost of doing so in the original angular marks. An arbitrary re-registration without these two computed rows would not give (9).

The radial defect remains large. At \(t=1\) choose a plateau with \(w=6\), the rightmost angular mark \(X>1.248\), and the corresponding true material \(u\) from (7). Then \(a\le 1-(1.29+1.248)k_0<.387\), \(e_v^2<.00673\), and \(h>.778\). It follows that \(g_{uu}<(.387^2+.00673)/.778^2<.260\): the actual error exceeds .740 there. The table of controls is finite and all inequalities hold uniformly in continuous phase, but no refinement of this fixed formula can converge to \(10^{-6}\). It supplies a quantitative reduction of R1128's previously witnessed \(>.90\) with the true new mixed term included, simultaneously with the explicit global tube and actual macroscopic whole-image stroke. Removing that remaining strain requires changing the spatial field beyond this registration. Neither the volume argument nor the planar necessary condition proves existence of the required isometric closed family.
