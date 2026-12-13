# The two material annuli need more than 56.382 units of area together

Suppose a closed embedded torus of reach at least .866 retains the two marked simple closed geodesics at \(88/192\) and \(121/192\), with the orientations and complementary sides of the three-pole handle. Include the [width-.60 panel](R940-a-moving-rectangular-panel-of-area-1854-and-a-rigid-cylindrical-outlet-on-the-second-meridian.md), the retained south return and the [third capped disk](R940-the-two-original-poles-and-a-complete-third-hemisphere-are-joined-on-one-exactly-isometric-thick-handle.md). At every pose the annulus containing the south return needs **area greater than 22.1290**. The other annulus needs **area greater than 34.2538**. The sum exceeds **56.3828**. The small losses allow the original meridian to be the actual controlled geodesic and the rigid seams to be smoothed. At relative Gram error one part per million the same annuli for the comparison metric have areas greater than \(22.1290/1.000001\) and \(34.2538/1.000001\).

## Which signed Gaussian curvature the two annuli must supply

The material longitude meets both oriented geodesics once. The [two resulting annuli](R940-two-homologous-marked-geodesics-force-area-on-both-sides-of-the-three-pole-handle.md) have their sides fixed by that longitude. Let \(E\) be the outward panel direction at the second convex meridian and \(e\) the corresponding positive axis in the first reference polar frame. Write \(H_v(n)=\mathbf1_{v\cdot n>0}\) on the unit sphere. In the annulus extending from \(+E\) to \(-e\), the two outward conormals at the planar reference circles are \(-E,+e\). With the chosen physical surface normal \(N\), the circle of outward normals along the convex boundary winds once with tangent \(E\times N\) on the first circle and with the reverse of \(e\times N\) on the other. The prescribed cylinder along the second convex geodesic gives its outward planar normal even on straight segments. These segments have constant normal and give the same oriented boundary curve with multiplicity one.

The Gauss image counted with the sign of \(K\) and with multiplicity has density \(\eta=H_E-H_e\) on the south annulus and \(-\eta\) on the north annulus. Indeed, the difference between the Gauss image and the two hemispheres with the indicated orientations is a closed two-dimensional integral current on the connected sphere. Its density is a constant integer. Gauss–Bonnet gives total signed mass zero on an annulus with geodesic edges, and the hemisphere areas cancel. This forces the integer to vanish. For a \(C^2\) surface the Gauss map is \(C^1\) and the area formula applies.

For the controlled waist, the true normal loop is uniformly within \(\delta\) of the reference loop. The lengths of both loops are bounded by the true arclength bound divided by the rolling radius, up to an arbitrarily small slack. Joining corresponding normals by the unique short spherical arcs sweeps mass at most \(C\delta\) times the sum of these lengths. Add this strip with its induced sign before taking the difference of closed currents. Its total mass tends to zero, so the remaining integer multiple of the entire sphere vanishes. The resulting error in the signed density has \(L^1\) norm tending uniformly to zero. The same argument applies to the complete fixed entrance circle of the third polar disk. There the outward conormal is \(-T_*\), its normal circle has tangent \(T_*\times N\), and Gauss–Bonnet gives \(2\pi\). Its entire signed Gauss image is exactly \(H_{T_*}\), including the curvature of both signs on the toroidal collar.

Take any retained subdomains \(B\) of one of the annuli \(A\), with mutually disjoint interiors. Let \(\nu\) be their signed Gauss measure and \(\eta_A\) the signed measure of the full annulus. Since \(|K|\le r^{-2}\), the unaccounted part costs at least \(r^2\|\eta_A-\nu\|_{\rm TV}\) in area. In particular, if the target density equals one on a region \(\Omega\) on which the known density is nonpositive, then
\[
 |A|\ \ge\ |B|+r^2\left(\int_B K\,dA+2|\Omega|\right)-o(1).
\]
This follows by taking the total variation of a measure of total mass \(-\int_B K\) whose positive part has mass at least \(|\Omega|-o(1)\).

## The two actual missing regions

The [directed computation](../scripts/r940_charge_the_two_complementary_gauss_map_hemispheres_to_the_two_actual_material_annuli.js) uses all six convex profiles and the physical moving frame, on every one of the 24 pitch groups. The clock cover used 790 visits and 407 accepted intervals, with largest certified axial scalar product below −.55001742. It proves \(E\cdot e<-.55\) throughout the motion.

* On the south take the [negative-curvature return and spherical sector](R940-an-exact-positive-curvature-pole-and-more-than-15-27-units-of-return-area-on-the-same-moving-handle.md) and the area \(1.854\) of the second cylinder. The hyperbolic panels of curvature \(-.1\) supply area above \(5.5168+1.6551\). The sphere on \(70^\circ\le x\le260^\circ\) supplies area above \(6.0790\) and total \(K\) above \(4.0164\). Count just that azimuthal range of the sphere. Outside it take the \(170^\circ\) in longitude at south latitude \(\beta\ge57^\circ\). There \(e\cdot n<0\) and \(E\cdot n\ge .55\sin57^\circ-\sqrt{1-.55^2}\cos57^\circ>0\). Thus the required density is one, and the retained positive sector supplies none of it. The cylinder has \(K=0\), and the hyperbolic panels can only give negative contributions. This costs twice the missing spherical area \(u_S=(170\pi/180)(1-\sin57^\circ)\) in the total-variation bound.
* On the north take the [positive elbow](R940-two-genuine-polar-disks-on-the-same-exactly-isometric-thick-punctured-torus.md) and the full third cap beyond \(s_*=155^\circ\). Their areas exceed \(6.3271\) and \(12.0729\). The original elbow has net curvature \(k_b=(\pi/2)(\cos224^\circ-\cos86^\circ)\). Its outward normals have \(e\)-component \(-\sin x\sin t\le |\sin224^\circ|\) throughout. For the third disk \(T_*=u\sin155^\circ+v\cos155^\circ\) in the fixed frame of its defining semicircle. The directed \(e\)-component lies between \(-.462416\) and \(-.462414\). The cap of spherical radius \(27^\circ\) around \(e\) therefore has \(T_*\cdot n<0\), \(E\cdot n<0\) and \(e\cdot n>0\). Its target density is one. The entire signed Gauss image of the third disk vanishes there, and the elbow misses it. Its area is \(u_N=2\pi(1-\cos27^\circ)\).

At \(r=.866\) the two bounds before the freely small regularizations are
\[
 \begin{aligned}
 A_S&> 7.1719(1-.1r^2)+6.0790+4.0164r^2+1.854+2r^2u_S>18.29713130,\\
 A_N&> 6.3271+12.0729+r^2(2\pi+k_b+2u_N)>23.20971395.
 \end{aligned}
\]
The strict displayed conclusions retain slack for the modifications. Each changed seam has area tending uniformly to zero and curvature uniformly bounded by the rolling budget, so its signed Gauss mass tends to zero as well. These are necessary area bounds for the two actual closed annuli. Their construction with the requested reach and common first fundamental form remains open.

## First normal moments of the same signed measures

For any oriented patch \(D\), write \(S_D=\int_D N\,dA\) and \(W_D=\int_D NK\,dA\). The pushforward \(\mu_C=N_\#dA_C\) and the signed Gauss image \(\eta_C=N_\#(K\,dA_C)\) of the remaining material \(C=A\setminus B\) satisfy \(\mu_C\ge r^2|\eta_C|\) as measures. On a region \(\Omega\) where \(\eta_C\ge1\), the measure
\[
 \mu_C+r^2\eta_C-2r^2\mathbf1_\Omega\,d\omega
\]
is nonnegative. Its mass therefore dominates the length of its first vector moment. The extra term in the preceding area bound is at least
\[
 \left|S_A+r^2W_A-(S_B+r^2W_B)-2r^2\int_\Omega n\,d\omega\right|.
\]
If the Gauss homotopy strip contributes total variation \(\epsilon\), the displayed measure has negative mass at most \(2r^2\epsilon\). The first-moment estimate loses at most \(4r^2\epsilon\) in addition to the change in the displayed vector. This vanishes uniformly with the controlled crossing widths.

Stokes' theorem gives \(S_{\rm south}=A_1E-\pi e\) up to the uniformly small first-jet error, where \(A_1\) is the planar area of the convex meridian at \(88/192\). Since it is a radius-\(.9\) outer parallel of a convex core and has perimeter 8.55, \(A_1\ge .9(8.55)-\pi(.9)^2=A_{\min}>5.15030\). Also \(W_{\rm south}=\pi(E-e)\) up to the same small error. On the north both signs reverse. Project the north moment onto \(e\), and the south one onto \(-e\). The common positive term is at least
\[
 C_*=\pi+.55A_{\min}+r^2\pi(1+.55).
\]
For the third capped disk the boundary vector area is \(\pi T_*\), so \(S_B=W_B=\pi T_*\) for that part. The \(e\)-projection of the elbow's \(S_B+r^2W_B\) is
\[
 P_b=\int_{86^\circ}^{224^\circ}\big[-2\sin x+(1+r^2)\sin^2x\big]\,dx .
\]
Here and in the following angular integrals the differentials are radians. The projection of the cap around \(e\) is \(\pi\sin^227^\circ\). Thus the north area bound gains at least
\[
 C_*-P_b-\pi(1+r^2)(e\cdot T_*)-2r^2\pi\sin^227^\circ>11.04424349 .
\]

The south return's negative-curvature panels contribute a nonnegative \(e\)-projection of \(S_B+r^2W_B\) because \(N\cdot e=G(s)\ge0\) and \(1-.1r^2>0\). Write \(w=190\pi/180\), \(s=1.98\), \(H=\cosh(s/\sqrt{10})\), \(G=\sinh(s/\sqrt{10})/\sqrt{10}\). The south sphere has radius \(a=H/\sqrt{1-G^2}\). Its retained sector contributes exactly \(-w[H^2+r^2(1-G^2)]/2\) in that projection. The flat panel contributes at least \(-1.854\sqrt{1-.55^2}\), since its normals are perpendicular to \(E\). Finally \(\int_{\Omega_S}e\cdot n\,d\omega=-(170\pi/180)\cos^257^\circ/2\). Together the directed bounds give a south gain greater than \(3.83208685\). The same calculation leaves reference lower bounds of \(22.12921816\), \(34.25395745\), and \(56.38317561\) for the two areas and their sum. All three stated bounds in the first paragraph allow positive smoothing widths.

## Area forced by the fourth spherical panel

Retain the [larger fourth panel](R940-a-round-disk-of-angular-radius-eighteen-degrees-on-the-moving-fourth-pole-panel.md) on the south annulus, as well as the three earlier poles. At any pose and \(r=.866\), the south area must then exceed **23.1197** and the north area **34.2538**. At the initial pose the two exceed **23.6629** and **34.7042**, respectively, with sum greater than **58.3671**. If the marked annuli of an actual filling have relative Gram error at most \(\epsilon\) against a common metric, their areas for that metric exceed the initial bounds divided by \(1+\epsilon\). Their actual areas at all other times exceed the initial bounds times \((1-\epsilon)/(1+\epsilon)\).

Let \(F\subset S^2\) be the normal directions of the fourth spherical patch before taking arbitrarily small inward smoothings. Its material area is \(a^2|F|\) with \(a=.9\), and its signed Gauss image is \(\mathbf1_F\,d\omega\). In its moving frame let \(E\) be the cylinder axis and \(n_c\) the normal at the central longitude at the equator. A longitude measured from this direction is denoted by \(\phi\), and latitude by \(\beta\). For each symmetric row \(-b\le\phi\le b\), \(u\le\beta\le v\) of the fourth-panel table, its solid angle \(f\) and the components \(Z,X\) of its first moment in the directions \(E,n_c\) are
\[
 f=2b(\sin v-\sin u),\quad Z=b(\sin^2v-\sin^2u),\quad
 X=2\sin b\big[(v-u)/2+(\sin 2v-\sin 2u)/4\big].
\]
The other component vanishes by symmetry. The total values are enclosed by \( .896177<f<.896179,\ .611187<Z<.611190,\ .553269<X<.553271\).

The [clock and band evaluation](../scripts/r940_integrate_the_fourth_spherical_panel_into_the_two_required_annular_areas.js) uses the six original physical convex profiles. Their normalized directed prefix lengths to the exposed vertex give the longitude at arclength 5.32. The physical frame is the frame already used for the three earlier polar regions. The 24 clock groups close in 232 visits and 128 accepted intervals. Throughout the motion,
\[
  -.632< E\cdot e<-.55,\quad n_c\cdot e>.19,\quad
  f+Z(E\cdot e)+X(n_c\cdot e)>.635 .
\]
The last estimate uses both components at the same clock. In the rows with \(|\phi|\le50^\circ\), the component in the third direction has magnitude at most \(\sqrt{1-.55^2-.19^2}\). Thus \(e\cdot n>-.807>-\sin 57^\circ\) throughout these rows, by Cauchy–Schwarz in \((\sin\beta,\cos\beta)\). On the full polar row the lower bound is \(-.632-\sin(.5^\circ)\). Consequently \(F\) is disjoint from the south gap \(\Omega_S\).

The preceding lower estimate for the south annulus tested the first moment against \(-e\). Adding the fourth spherical material to \(B\) increases the scalar area term by \((a^2+r^2)f\) and its projected first-moment term by \((a^2+r^2)\int_F e\cdot n\,d\omega\). The full earlier positive compensation on \(\Omega_S\) still applies. Together the increase exceeds **.99057205**. We omit the small extra stem from this accounting. At the initial pose the tester gives \(E\cdot e<-.610\), and the weighted solid angle exceeds .6437. In the common projection term this replaces .55 by .61 for both annuli, gaining \(.06(A_{\min}+\pi r^2)\) each. The projected bound on the area-1.854 panel also gains \(1.854(\sqrt{1-.55^2}-\sqrt{1-.61^2})\) for the south. The reference initial sum exceeds 58.36736628, leaving the stated allowance for smoothing.
