# A physical change on six planar vertices and twelve cylindrical edges gives a common flat neighborhood throughout a closed thick motion

Consider the [continuously calibrated 118-interval closed spheres](R940-positive-diagonal-world-scales-match-both-whole-mirror-meridians-and-the-marked-equator-to-the-fixed-middle-sphere.md#an-entire-118-interval-closed-sphere-motion-with-a-common-marked-mirror-graph). There is an arbitrarily small spatial \(C^1\) change of this movie, continuous in time with values in spatial \(C^2\), for which a single material open neighborhood of **all twelve mirror edges and all six vertices** is exactly isometric at every time to the same flat surface. The physical change preserves the three reflection symmetries and restores the three original edge lengths exactly. Any strict whole-surface normal-radius, diameter and displacement inequalities of the input persist if the change is sufficiently small. Its norm relative to the *previous* whole-surface metric changes by arbitrarily little in the previous labels. The exactly flat registration and this last whole-surface comparison use separate material maps.

The [earlier distance-coordinate construction](R940-three-reflection-mirrors-give-one-marked-neighborhood-of-certified-width-on-an-entire-thick-sphere-movie.md) gives a numerical width and a small finite error without changing the images. Here the new images have an exact flat neighborhood of positive width. No numerical lower bound for its width is needed in the construction below.

## Flattening the six intersections

Choose a smooth cutoff \(\eta\) equal to zero on \((-\infty,0]\) and one on \([1,\infty)\), with \(0\le\eta\le1\). For \(0<h<1\) set
\[
 \lambda_h(d)=\eta\!\left({\log(d/h^2)\over|\log h|}\right),\qquad \lambda_h(0)=0.
\]
It is zero for \(d\le h^2\), one for \(d\ge h\), and
\[
 |d\lambda_h'|+|d^2\lambda_h''|\le C/|\log h|.
\]
Lengths in this formula are expressed in any one fixed length unit.

The tangent plane at a vertex is perpendicular to its coordinate axis. Use Euclidean coordinates \(x,y\) in that tangent plane, with origin at the moving vertex. The actual surface is a graph of a \(C^2\) height \(p(x,y)\) with \(p(0)=0\) and \(Dp(0)=0\). Replace \(p\) by \(\lambda_h(\sqrt{x^2+y^2})p\). The result contains a planar disk of radius \(h^2\) at the original vertex and coincides with the input beyond radius \(h\). On the intervening disk its gradient tends uniformly to zero. Its Hessian differs from \(\lambda_h D^2p(0)\) by \(o(1)\) uniformly, since \(p=O(d^2)\), \(Dp=O(d)\) and the second jets are equicontinuous in the time-compact family. The two sheets at antipodal vertices and all reflections use the corresponding translated orthonormal frame. This step preserves strict two-sided curvature margins at every vertex.

## Developable strips on the twelve edges

Fix the first modification sufficiently small and regard its positive planar disks as fixed for the next limit. Along an edge in a reflection plane let \(e\) be the unit perpendicular to that plane. The scalar \(z=X\cdot e\) is a regular transverse coordinate. Use an even longitudinal material coordinate \(u\) along the edge and keep \(z\) as the second coordinate. In these coordinates the position is
\[
 X(u,z)=p(u,z)+ze,\qquad p(u,-z)=p(u,z)\in e^\perp.
\]
An even material coordinate is obtained by extending an edge parameter and averaging it with its reflection. Near the flat endpoint disks use instead the longitudinal Cartesian tangent coordinate. The two choices can be joined along the interval by coordinates with positive longitudinal derivative, shrinking the transverse collar as necessary. Concretely one can interpolate their longitudinal derivatives by positive functions on the edge, integrate, and use an even extension agreeing with the Cartesian collar at its ends. A time-dependent edge parameter here serves only to describe a physical change. Time-compactness gives uniform collar widths.

Keep \(ze\) and replace \(p\) by
\[
 \widetilde p(u,z)=p(u,0)+\lambda_k(|z|)\,[p(u,z)-p(u,0)] .
\]
Now take \(k\) arbitrarily small compared to the planar vertex radius. Near either endpoint, turn this modification off inside the planar disk. There both positions already coincide exactly in the Cartesian longitudinal coordinate. Off these disks the different strips can be chosen disjoint. Along \(|z|<k^2\) the strip is the exact cylinder \(\gamma(u)+ze\), including at both joins to its planar pieces.

Uniformly on each transition, the positions and first derivatives approach the old ones. The \(uu\) Hessian approaches \(p_{uu}(u,0)\), the mixed derivative approaches zero and the \(zz\) derivative differs from \(\lambda_k p_{zz}(u,0)\) by \(o(1)\). Indeed \(p_z(u,0)=p_{uz}(u,0)=0\), \(p(u,z)-p(u,0)=O(z^2)\), \(p_u(u,z)-p_u(u,0)=o(|z|)\), and the derivative losses of the cutoff are bounded as above. In an orthonormal tangent frame at the mirror the limiting second form is diagonal. Only its transverse entry is multiplied by a number in \([0,1]\). Every strict two-sided principal-curvature margin at the old mirror therefore persists for sufficiently small \(k\).

## The two-foot test for the complete changed images

For clarity, take any \(r<R_0\) where \(R_0\) is a verified uniform reach of the full input. Use an intermediate strict focal radius in \((r,R_0)\), first at the vertices and then at the edges. For sufficiently small changes the resulting whole-surface principal curvatures have absolute value \(\le k_*<1/r\). Each source surface remains embedded by uniform \(C^1\) closeness to the original time-compact embedded family. The same compactness yields common local tangent-plane graphs of as small a slope \(m\) as desired for every sufficiently small modification: the original tangent planes are uniformly continuous and every new first jet converges uniformly to the original family in each successive limit. Choose the graph size uniformly, so every sufficiently close material pair lies in the inner graph disk and its projected straight segment lies in the graph domain. In these graphs \(\|D^2 f\|\le k_*(1+m^2)^{3/2}<1/r\). Taylor's inequality at either foot gives the two signs of the rolling-ball chord test. For every remaining pair the unmodified images have chord lengths bounded away from zero and a strict two-foot margin at \(r\), by compactness and the inequality at \(R_0\). Their margins persist by \(C^1\) convergence. This verifies the full normal tube for the perturbed closed surfaces, including pairs in different strips or opposite caps.

## Restoring the arc lengths and identifying the fixed flat surface

The physical change varies all three edge-length integrals by \(o(1)\). Their Jacobian with respect to the three positive diagonal spatial scales is the matrix of the normalized integrals of the squared coordinate velocities, exactly as in the [original calibration](R940-positive-diagonal-world-scales-match-both-whole-mirror-meridians-and-the-marked-equator-to-the-fixed-middle-sphere.md). The Jacobians of the new integrals converge uniformly to the invertible original matrices, together with their derivatives with respect to these scales in a fixed compact neighborhood of the identity. The uniform implicit function theorem restores the original three lengths by diagonal scales tending uniformly to one, continuous in time. Apply this last step with enough reach slack, or use its singular-value radius factor \(\sigma_{\min}^2/\sigma_{\max}\). The scaling preserves the planar vertices, both mirror planes of each vertex and the perpendicular straight generators of every cylindrical strip.

At each vertex take a square in its exact tangent plane. Along every edge use the true arclength of its new middle curve and the true signed length along its straight generators. The first fundamental form of \(\gamma(\ell)+de\) is \(d\ell^2+dd^2\), since \(e\) is constant and orthogonal to \(\gamma'\). Where a strip enters a square its centerline is a straight coordinate axis. The charts agree in that plane up to the fixed oriented exchanges of the two axes. Choose one uniform positive half-width inside all these open pieces. The twelve edge lengths, six planar crosses and incidence relations determine exactly the same glued Euclidean metric for every time, including along every circuit of the graph. The edge and vertex maps extend to an isotopy of the material sphere by taking a narrower closed neighborhood inside the constructed one and applying isotopy extension. The reference flat metric likewise extends smoothly to the rest of the sphere. The exact comparison proved here is on the specified open neighborhood. The eight remaining faces have genuine moving boundary data.

The [full tube of the actual three-length input](R940-positive-diagonal-world-scales-match-both-whole-mirror-meridians-and-the-marked-equator-to-the-fixed-middle-sphere.md#full-normal-tube-of-the-calibrated-motion) allows any \(r<.298721\), initial diameter below any fixed number greater than \(2.987208792\), and terminal signed displacements above any fixed threshold less than \(.8970482977\). A strict lower bound on the registered whole-surface strain is not required by the argument: in the previous material coordinates any upper error greater than \(1622.158\) ppm remains available. The four equatorial marked vertices stay at their original positions during both surgeries and move by \(o(1)\) under the final diagonal recalibration. The old same-time marked and unmarked positive margins persist at a fixed common witness time by uniform convergence. This establishes a single genuine closed family with the asserted local exactness; the material registration attaining one ppm on all eight faces, and fixed-input global refinement, remain to be constructed.

## One whole-sphere registration that is exact on the marked equatorial annulus

For the calibrated input the original parameter is \((v,\phi)\), where \(v=0\) is the equator and \(r_p=1-v\) vanishes at the pole of either cap. The frozen comparison \(W\) at the equator is \(L_0^2\,dv^2+C_0^2\,d\phi^2\), with both speeds constant. This follows directly from each of its nineteen original Cartesian immersions. Their first vertical speed is \(L_0\), the horizontal meridional velocity is zero, and the common waist speed is \(C_0\). The scalar constants include the common original spatial scale.

Let \(b_t\) carry angle \(a\) to that point of the calibrated equator having arclength \(C_0a\) from its fixed axis mark. Write \(s=.000353630451\) and \(\epsilon=.000914\). The original uncalibrated equatorial Gram lies between \((1\pm\epsilon)W\), and the true three-axis multipliers lie between \(e^{-s}\) and \(e^s\). Consequently
\[
 e^{-s}/\sqrt{1+\epsilon}\ \le b'_t\le e^s/\sqrt{1-\epsilon},
 \quad \|b'_t-1\|_\infty<.000813,\quad
 d=\|b_t-a\|_\infty<.000639 .
\]
The last inequality uses the two fixed endpoints of each quadrant. In the arbitrarily small twelve-edge surgery the bounds persist with an arbitrarily small addition. In a literal equatorial surgery that leaves the waist curve unchanged these estimates are unchanged.

Extend this waist angle by \(\theta=a+\chi(r_p)(b_t(a)-a)\). The cutoff is one outside a polar neighborhood and zero very close to the pole. Using the logarithmic cutoff of the planar construction gives \(\sup |r_p\chi'|\) as small as desired and keeps the map exactly the identity near each pole. Its angular derivative is positive everywhere.

Near the equator solve \(Z_t(V,\theta)=L_0v\) for \(V\) in the true physical height of the altered surface. The vertical jet at the waist of the calibrated input is \(L_0 A_{zz}(t)>0\), independently of angle. The additional twelve-edge surgery perturbs this jet by arbitrarily little. Extend \(V-v\) to zero on a slightly wider equatorial strip by a second logarithmic cutoff. The changes satisfy
\[
 |V-v|=O(v),\qquad |\partial_a V|=o(1),\qquad
 |\partial_v V-1|\le e^s-1+o(1).
\]
Here the errors are uniform in time as the surgery and both equatorial widths shrink, and \(o(1)\) includes the cutoff derivative loss. For the mixed derivative one uses \(Z_t(0,\theta)=0\), regularity and \(\inf\partial_v Z_t>0\). Use the radial correction where the angular cutoff is exactly one. The new map is a diffeomorphism: the angular map has positive angular derivative, the radial extension has positive radial derivative, and the two transition supports are disjoint. At \(v=0\) use signed \(v\) by the actual waist reflection. On a uniform positive strip its image is the true cylinder, with complete induced tensor \(L_0^2dv^2+C_0^2 da^2\).

Here is an explicit price for the rest of this same map. Normalize \(W\) in the coframe \((dv,r_p\,da)\), writing the matrix \(\overline W\), and define
\[
 c=\sup {|W_{va}|\over\sqrt{W_{vv}W_{aa}}}<1,\qquad
 P=\sup\|\overline W^{-1/2}(\partial_a\overline W)\overline W^{-1/2}\|,\qquad
 D=.000813\sqrt{(1+c)/(1-c)} .
\]
The normalized coefficients stay bounded and uniformly positive up to the regular polar jets, and the angular derivatives used here have one-sided bounds there. The definition uses just the fixed tensor \(W\). If \(D<1\), then for every \(\eta>0\), with sufficiently fine spatial transitions, a single static smooth comparison and a single material registration for the whole motion have the following two-sided whole-sphere multipliers, up to an additive \(\eta\) on either boundary:
\[
 (1-.001622158)e^{-.000639 P}(1-D)^2,\qquad
 (1+.001622158)e^{.000639 P}(1+D)^2 .
\]
On the positive-width marked cylinder both multipliers can be replaced by exactly one.

Indeed the normalized differential of the material map is diagonal up to \(o(1)\): the angular cutoff gives an entry bounded by \(d\sup|r_p\chi'|\), and the height adjustment gives \(\partial_aV/r_p=o(1)\) on its equatorial support. The pullback coframe ratio \((1-V)/(1-v)=1+o(1)\) there and is one everywhere else. For a diagonal perturbation with coordinate entries bounded by .000813, conjugation by the square root of a positive matrix costs at most \(\sqrt{(1+c)/(1-c)}\): first normalize its two diagonal entries and then use the eigenvalues \(1\pm c\) of the resulting correlation matrix. Changing the angle by at most \(d\) costs \(e^{\pm Pd}\) in the Loewner order. The arbitrarily small radial displacement in a fixed equatorial chart costs \(1+o(1)\) by continuity. Multiply by the old-coordinate whole-surface estimate. Finally change \(W\) to its constant waist value on a smaller fixed strip, blending through positive tensors on the remaining narrow strip. This changes either comparison by \(o(1)\), and gives the stated exactness on the common annulus. If a smooth static reference is needed away from the strip, a smooth approximation in quadratic-form norm preserves the strict multipliers with the same allowance. The finite price still involves the two stated suprema on \(W\); the earlier 1622.158 ppm alone does not price this new common registration.

### Directed whole-reference price for the actual material clock

For the actual frozen nineteen-sphere \(W\), the inequalities above now have a complete directed price. On 384 angular panels of a quadrant and every radial spline span, 13,484 positive rectangles with no remainder give \(c<.878785\) and \(P<69.901219\). The full-sphere multipliers can consequently be chosen inside
\[
                 [.94866,\ 1.05410]
\]
in a *single* continuous material registration and relative to a *single* static smooth metric that is exactly realized on the whole positive-width equatorial annulus. All four equatorial material witnesses are in the exactly matched region. The twelve-edge surgery continues to give exactness on its full graph neighborhood in its graph registration. Its true-world upper strain in the original labels and the stated simultaneous whole-sphere bound in the equator registration have different meanings.

At each material point compute the components \(a,b,c_0\) of the reference tensor and their angular derivatives directly from all nineteen Cartesian position jets with their original positive weights. The correlation bound uses \(|b|/\sqrt{a c_0}\). After diagonal normalization the smallest reference eigenvalue is at least one minus this correlation. The derivative row-sum bound consequently bounds both generalized eigenvalues in absolute value. On the polar span divide the azimuthal physical jet by \(1-v\) using its exact Bernstein endpoint zero before taking intervals. Elsewhere any angularly constant coordinate rescaling preserves both computed quantities. Each failed box is subdivided at fixed radial Bernstein polynomials or in its angular Taylor interval. The [evaluator](../scripts/r940_enclose_the_actual_gauss_curvature_through_a_registered_waist_collar_of_the_full_118_chord_motion.py) in run 48967626036, archive 16614551291, SHA-256 c6b5d5ec28b97cfe929c22dd7bc64a1bae4d433fd4c909e5741c7967532908b2, records the unrounded multipliers .94866259142579 and 1.05409118945513 before taking the small transition allowance.

## Two real shape changes control total area and integrated mean curvature off the protected neighborhood

Retain a smaller open neighborhood of all twelve edges and all six vertices inside the flat neighborhood just constructed. Let \(A\) be area and \(M=\tfrac12\int\operatorname{tr}S\,dA\), with the convex sphere positive. For a physical velocity with normal component \(f\) the two derivatives are \(\int 2H f\,dA\) and \(\int K f\,dA\).

Choose an even transverse bump \(\eta(z)\ge0\) on the two sides of the exact equatorial cylinder, beyond the smaller protected width but inside the available cylinder; let \(m=\int\eta(z)\,dz>0\). On the equatorial centerline take \(\chi(\ell)=1\) wherever the planar curvature can be nonzero, cutting it down to zero inside the planar neighborhoods of the four intercepts before reaching the other protected mirror strips. On this true cylinder \(dA=d\ell\,dz\), \(K=0\), and \(2H\) is the signed planar curvature with total integral \(2\pi\). Thus a velocity \(V_1=\eta\chi N\) has derivative column \((2\pi m,0)\). A second cutoff \(\xi\), between zero and one, is one outside the larger flat neighborhood and zero near the protected smaller one. For \(V_2=\xi N\), Gauss–Bonnet gives \(M'[V_2]=4\pi\); on the whole transition of \(\xi\) the Gaussian curvature vanishes. Also \(|A'[V_2]|\le 2A/r\). The determinant of these two columns is \(8\pi^2m\) at every time.

For a spatially \(C^2\) parent, the normal fields themselves need only be \(C^1\). Approximate the two vector fields uniformly in space and time by velocities which are smooth in the material coordinates, keeping the first inside the open cylindrical bands and the second off the smaller protected neighborhood. Equivariant cutoffs and averaging retain the reflections. The first mean-curvature derivative remains exactly zero since its support has \(K=0\); the other entries approach the stated columns. The first variations hold for this regularity by smooth approximation of the immersion in \(C^2\), or by differentiating the surface-jet integrals first and integrating by parts after approximation. The two columns of the actual smooth velocities therefore still have uniformly bounded inverse. The implicit function theorem on the compact time interval makes any sufficiently small *continuous pair* of target area and total-mean-curvature changes exact by continuous real position coefficients. The complete protected neighborhood, including its marked vertices, is fixed pointwise by the alterations. Strict physical margins may be imposed by restricting the coefficient box.

For a concrete sufficient target radius let \(L\) bound the actual inverse Jacobian, \(H_2\) the second parameter derivative of the moment map in compatible operator norm on a box of radius \(b\), and choose \(LH_2 b\le1/2\). Both targets within \(b/(2L)\) in that same norm are achieved by the contraction with the inverse Jacobian at zero. The target range shrinks when the available cylindrical band shrinks. Attainment of a particular constant pair over the present numerical movie still needs its actual deficits and capacity.

### Independent full-time numerical moment correction on the three-length input

For the actual calibrated 118-chord closed family *before* inserting the cylindrical areas, a separate computation changed twelve explicit Cartesian fields supported inside the open faces. Three radial bump intervals and two angular intervals carry horizontal-radial or vertical vectors. Their supports avoid the complete mirror graph, so the three lengths and all mark positions survive. At 119 first-half clocks the code fitted both area and integrated mean curvature to their initial values. The second half is obtained by the physical quarter exchange; the middle coefficients were symmetrized. An independent spatial quadrature with doubled radial and angular resolution and 237 first-half clocks evaluated the stored piecewise-affine coefficients. The physical three-axis lengths were re-solved on each quadrature. The observed values on the second grid were

| quantity | three-scale input | with twelve face fields |
|---|---:|---:|
| area | 23.6874899155 to 23.6893753149 | 23.6877598288 to 23.6879239754 |
| integrated mean curvature | 18.1247005141 to 18.1271124541 | 18.1260567751 to 18.1261406670 |
| maximum relative departures from the new quadrature’s initial \(A,M\) | | 6.922 ppm and 3.226 ppm |
| two relative eigenvalues against the fixed \(W\), over all sampled directions | | .97872430766 to 1.03189502635 |

The smallest sampled singular value of the two relative response rows exceeded .01608320. The largest absolute coefficient was .00229113. The finer grid found a principal curvature of magnitude 3.36032591, whose product with .298721 exceeds one. The physical change therefore failed the fine focal screen, in addition to increasing the complete tensor error. These findings are separate from the uniform small-target theorem on the *cylindrical* physical family. The [full evaluator](../scripts/r940_enclose_the_actual_gauss_curvature_through_a_registered_waist_collar_of_the_full_118_chord_motion.py) and run 48967973009, archive 16614515766, SHA-256 76615f0fcb2a9b42fc9135fb5a3013645146daef05a2fd5bdc30f0f40aba7b0f, retain both quadratures, all position coefficients and the physical scale roots.


## The exact open mirror neighborhood with the required whole-motion thickness

Apply the physical construction to the [three-arc family with its full normal tube](R940-positive-diagonal-world-scales-match-both-whole-mirror-meridians-and-the-marked-equator-to-the-fixed-middle-sphere.md#full-normal-tube-of-the-calibrated-motion). Choose the changes sufficiently small that the new closed motion has reach at least .29872095, initial diameter less than 2.987209 and late marked displacement greater than .897048. Since \(.29872095>2.987209/10\) and \(.897048>.3(2.987209)\), both strict scale tests hold for this changed motion. Fix a late time of the input with strictly positive unmarked Hausdorff displacement and the strict marked bound. A sufficiently small uniform displacement of both images preserves these strict inequalities at that same time. Thus the exact common open neighborhood of all twelve edges and six vertices occurs on one closed motion with its own required tube and both macroscopic tests. The eight complementary disk interiors still need a whole-surface, one-ppm metric estimate.


## A finite-width cylinder from two moments of the transverse acceleration

Here the modification is made only at the waist. It keeps the complete equatorial curve at every time. Let \(F=(H,Z)\) in the original material coordinates \((v,\theta)\), where \(H\) is the two-component horizontal position. On either side \(0\le v\le L_*=.001\). For the physical three-arc family choose \(B\ge1\) and \(0<\mu\le1\) so that
\[
 |\partial_v^i\partial_\theta^jF|\le B\quad (0\le i\le3,\ 0\le j\le2),\qquad
 Z_v(0,\theta)\ge\mu,\quad |H_\theta(0,\theta)|\ge\mu.
\]
These are one-sided derivatives on the first spatial spline span. Mirror symmetry gives \(H_v(0,\theta)=0\) and \(Z(0,\theta)=0\). Put \(R=.298721,\ r=.29872095\). Choose
\[
 0<L\le\min(L_*,5\cdot10^{-11}\mu^3/B^2),\qquad
 0<q\le10^{-9}\mu^2/B,\qquad a=qL .
\]
Let \(\alpha\) equal one through \(v=a\), decrease linearly to zero at \(2a\), and vanish afterwards. In \(x=v/L\), take the two continuous triangular functions of height one, bases \([1/8,3/8]\) and \([5/8,7/8]\), and centers \(1/4,3/4\). Denote them by \(\psi_1,\psi_2\). For \(K=H_{vv}\) define the two vector moments \(D_0=L^{-1}\int\alpha K\,dv,\ D_1=L^{-2}\int v\alpha K\,dv\) and the new horizontal acceleration
\[
 \widetilde K=(1-\alpha)K+b_1\psi_1+b_2\psi_2,\qquad
 b_1=16(3D_0/4-D_1),\quad b_2=16(D_1-D_0/4).
\]
The two hats have mass \(1/8\) in \(x\), and their first moments equal their masses times their respective centers. Hence the zeroth and first moments of \(\widetilde K-K\) both vanish. Twice integrate \(\widetilde K\) with the original position and zero horizontal speed at the waist. The resulting \(\widetilde H\) agrees in position, first and second derivatives with \(H\) beyond \(L\). It is identically \(H(0,\theta)\) through \(a\). Keep \(Z\) exactly. The new upper and reflected lower pieces form a closed \(C^2\) surface, continuously in time. The construction commutes with the three spatial reflections.

Here are estimates used to select the thickness and the physical size. The same two moment identities hold after up to two angular derivatives. Each derivative of \(D_0,D_1\) has norm at most \(2qB,2q^2B\), respectively. The disjoint positive bumps therefore contribute at most \(32qB\) to the transverse acceleration or either of its first two angular derivatives. Taking \(q\le1/32\) gives position change \(d\le BL^2\), transverse first-derivative change at most \(2BL\), and angular first-derivative change at most \(BL^2\). The new differential differs from its original waist differential by at most \(4BL\) in operator norm. The minimum waist singular value is at least \(\mu\). Projecting the waist normal into the new tangent plane and using continuity of its orientation gives a new-to-waist normal difference at most \(16BL/\mu\). Comparing the old differential with the same waist gives an old-to-new normal difference at most \(n=24BL/\mu\).

Use the waist-coordinate diagonal form with entries \((1-\alpha)b_{vv}(0),b_{\theta\theta}(0)\), where \(b\) is the old second form. The waist normal is horizontal and \(b_{v\theta}(0)=g_{v\theta}(0)=0\). Thus the two signed forms \(g(0)/R\) plus or minus this diagonal tensor are positive semidefinite. The entries of the new second form differ from this tensor by at most \(64B^2L/\mu+32Bq\). For the transverse entry, the factors are the old change of \(H_{vv}\) across \(L\), the two compensation terms, and the change of normal. For the mixed and angular entries the change of position derivatives adds at most \(2BL\) and \(BL^2\), respectively. The new Gram differs from \(g(0)\) by at most \(16B^2L\) and has minimum eigenvalue at least \(\mu^2/2\). Since \(R>.29\), these estimates give both principal curvatures in absolute value at most
\[
 R^{-1}+512B^2L/\mu^3+256Bq/\mu^2 < r^{-1}.
\]

For the global two-foot check put \(b_*=R/8\). On an old chord of length \(c\ge b_*\), the new chord square is at least \(c^2-4dc\), and twice \(r\) times its absolute projection on the new foot normal is at most \((r/R)c^2+2rnc+4rd\). Our choices give
\[
 2d<b_*,\qquad (4d+2rn)/b_*+4rd/b_*^2<1-r/R.
\]
For \(c<b_*\), the old intrinsic distance is at most \(2R\arcsin(c/(2R))\) by the reach bound. The new differential stretches old lengths by at most two, so a shortest path between these material points in the new metric has length \(\ell<\pi r/2\). Its space curvature is at most \(1/r\). Integrating its tangent relative to the initial normal gives absolute normal displacement at most \(r(1-\cos(\ell/r))\). Integrating the scalar products of its tangents at each two arclengths gives squared chord at least \(2r^2(1-\cos(\ell/r))\). This excludes self-coincidences and proves both normal-ball inequalities. The compact new immersion is embedded and has reach at least \(r\).

Its initial diameter is less than \(2.987209\). The equator remains the entire zero-height set, and the certified time-varying horizontal intercepts are untouched. The finite-placement argument in the three-arc result therefore still gives positive unmarked displacement and the original marked bound at a common late time. The differential change relative to the old one is bounded by \(4BL/\mu\), so in the old labels the full-sphere error against the original tensor is below 1622.159 ppm. In the exact cylindrical waist, the common height half-width is at least \(\mu a/2\), since \(Z_v\ge\mu-BL\). Actual equator arclength and world height give exact product coordinates there. The price across the rest of the sphere in an extension of that arclength registration is a separate comparison.



### A numerical lower bound for the literal common cylinder

On the actual continuously calibrated three-arc movie, the directed first-span calculation gives \(B=116593086\) and \(\mu=.98\). It covers all 59 independent chords and all 384 original angular panels, with 22,656 chord–angle panels. The resulting construction has material half-width \(a>2.85155\times10^{-44}\) and physical height half-width greater than \(1.39726\times10^{-44}\). Its entire closed motion has reach at least .29872095, initial diameter below 2.987209 and the two strict macroscopic displacements at one time. The conservative width comes from using a single bound for all derivatives through radial order three and angular order two. It gives no additional accuracy on the eight open faces. The localized focal increase is at most \(2.8161\times10^{-7}\), the far two-foot budget costs less than \(1.582\times10^{-16}\), and the position change is below \(1.398\times10^{-45}\). The [directed 180-bit calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/48971280963) produced artifact 16615898644, SHA-256 0c0fa772730942fa2357eb0ecbc0dbed509ad446f9ce150cccea93e24fa6929a.

## A parallel and axial change that keeps the full equator length

On the actual calibrated sphere write \(P\) for the common equatorial length, \(S=dN\) for the outward shape operator, \(K=\det S\) and \(H_2=\operatorname{tr}S\). Define
\[
 Y=\frac{P}{P+2\pi s}\operatorname{diag}(1,1,k)(X+sN),\qquad k>0 .
\]
The entire horizontal equator is a strictly convex plane curve of turning number one. On its regular outward parallel its length is \(P+2\pi s\), so the final equatorial length is exactly \(P\). In the positive parallel branch, write \(a=P/(P+2\pi s)\), \(V=P_{TX}e_z\) and \(d=1+(k^2-1)|V|^2\). The finite formulas for the new area and integrated mean curvature are
\[
 A_Y=a^2\int\sqrt d(1+sH_2+s^2K)\,dA,\quad
 2M_Y=ak\int\!\left[H_2-(k^2-1)\langle SV,V\rangle/d
       +sK(2-(k^2-1)|V|^2/d)\right]dA .
\]
Indeed the axial map on the old tangent plane has Gram \(I+(k^2-1)V\otimes V\). Its normalizing factor on normals is \(\sqrt d/k\). The parallel transformation contributes \(\operatorname{adj}(I+sS)S=S+sKI\) to the integrated trace. This also gives the actual physical Gram and principal curvatures using only the original two-jet. Here \(|s|<.003\) at every fitted clock, whereas the input has reach at least .298721.

**Numerical evidence.** Fit \(A_Y,M_Y\) to the corresponding initial values at 119 times on the independent half of the actual motion, save the resulting coefficients, and linearly interpolate them in chord time. A second run over 237 times with eight radial Gauss nodes per spline span and 128 angular panels gives sampled relative errors \(6.950\) and \(3.015\) ppm against the independently integrated initial values \(23.6877600131,18.1260822091\). The minimum sampled signed parallel area factor is .9853577. The new fixed-\(W\) generalized eigenvalues on this grid range from .985008965 to 1.021015482, with sampled \(.298721\max|\kappa|=.986476345\) and positive horizontal flow at every sample. Resolving both finite integral equations independently at each fine clock instead gives \(s\in[-.00246576,.00087380]\), \(\log k\in[-.00176071,.00056285]\), minimum singular value .02982055 for the relative moment Jacobian and sampled generalized eigenvalues .984960205 to 1.021085864. The frozen interpolant and the newly resolved fine roots are different fields. The complete one-ppm metric, the global tube and equality of the exact continuous integrals remain open for this changed shape. The source can be recovered with the [run and its frozen arrays](https://github.com/Rogerhu12/math-research-public/actions/runs/48968809719). Artifact 16614774011 has SHA-256 ca04716b02589a4e92a3ecd3f65962e41831a781b59cdbd241ef955b48f78323.


### Eighteen material-supported normal fields with the same three arcs

The independent normal-field experiment uses six meridional supports and three angular supports. Its actual positions are \(X+\sum c_j f_jN_X\), where each \(f_j\) vanishes on neighborhoods of the three mirrors. The marked arc curves and their three calibrated lengths are unchanged. The first two derivatives of \(N_X\) are calculated from the real first three derivatives of the interior position field. This gives both new fundamental forms. In a weighted least-squares step the two moment gradients impose the desired changes, while the three components of the complete fixed-reference Gram penalize excess strain. Independent focal and global-flow samples veto proposed steps on the working grid.

At 119 working times the maximum relative deviations of area and integrated mean curvature from their initial values were .344 and .212 ppm. After fixing those material coefficients and linearly interpolating in chord time, the 237-clock finer recomputation gave 6.942 and 4.423 ppm. These are sampled residuals in the two integrals. The independent generalized eigenvalues over the full physical faces range from .9970508726 to 1.0024395047. The sampled maximum of \(.298721|\kappa|\) is .99467937, with positive sampled height derivative and horizontal flow. The 18 fields retain the three arcs and greatly reduce the sampled full-tensor cost of the axial parallel correction. A continuous whole-tube certificate and a whole-surface one-ppm estimate are still needed for this new movie. The [run](https://github.com/Rogerhu12/math-research-public/actions/runs/48969312529) stored its two quadratures, physical coefficients and evaluation times in artifact 16615058477, SHA-256 a77c013d94dfe77e4a310b81c4a5c774299ac40c6e18edf3667bb1a655e3f7ab.


## Positive separation of the mirror halves preserves the entire normal tube

Let \(S\) be one of the closed three-mirror spheres above, with its actual cylindrical collars and planar neighborhoods at the six double intersections. Write \(C_i=S\cap\{x_i=0\}\) and \(P_i=\operatorname{length} C_i\). Each \(C_i\) is a single simple closed curve. Every pair of mirror planes meets \(S\) in exactly two points. For \(s_i\ge0\), translate each open octant by \((\operatorname{sgn}(x_i)s_i)_{i=1}^3\). Fill a cut along a single mirror by its product with \([-s_i,s_i]\). At a double cut fill the rectangle with those two factors. The origin lies inside the enclosed body, so there is no triple cut on \(S\). The old cylindrical and planar collars match the added pieces to second order. Collapsing each inserted coordinate interval recovers the original labeled point. Local cylinder and plane coordinates give an embedded closed sphere, including when a width is zero. For widths and input depending continuously on time one obtains a fixed material sphere with a continuous \(C^2\) movie. In each original collar stretch a smaller central interval using a smooth strictly increasing function, smoothly equal to translation at its outer edges. Combine the two coordinate stretches on the flat rectangles.

**The new sphere has reach at least any common old radius \(r\), for all nonnegative widths.** At an original point \(p\), applying the two signed tangent-ball inequalities to its reflection in the \(i\)-th plane gives \(|p_i|\ge r|N_i(p)|\) when \(p_i\ne0\). For \(p_i=0\) reflection equivariance of the exterior normal gives \(N_i(p)=0\). The new normal at a point projecting to \(p\) is still \(N(p)\). For any two new points write their chord as \(d+\delta\), where \(d=q-p\) joins the original projections. Coordinatewise \(d_i\delta_i\ge0\). If \(\delta_i\ne0\) and \(p_i\ne0\), then \(q_i\) is zero or has the other sign, so \(|d_i|\ge|p_i|\ge r|N_i(p)|\). Inserting this into the old inequality gives
\[
 |d+\delta|^2\ge |d|^2+2r\sum_i|\delta_i N_i(p)|
               \ge 2r|(d+\delta)\cdot N(p)|.
\]
This includes pairs in the same inserted fiber: their entire difference is perpendicular to \(N(p)\). The two-foot characterization gives the assertion.

Write \(A\) for total area and \(M=\int\operatorname{tr}(dN)\,dA/2\). Cylinders and rectangles give the exact finite formulas
\[
 A(s)=A+2\sum_iP_i s_i+8\sum_{i<j}s_i s_j,\qquad
 M(s)=M+2\pi\sum_i s_i .
\]
The two rectangles at each pair of mirrors each have area \(4s_i s_j\). Along a full cylindrical strip the signed plane curvature integrates to \(2\pi\). Equivalently, with \(f_i=\operatorname{sgn}(X_i)N_i\), integration of \(\Delta_g X_i=-\operatorname{tr}(dN)N_i\) over the positive half gives \(\int f_i\operatorname{tr}(dN)\,dA=2P_i\). The signed Gauss area gives \(\int f_iK\,dA=2\pi\): on the positive half use \(n_i\,d\sigma=\tfrac12d(n\times dn)_i\) and the unit turning number of the oriented mirror curve. The two integral identities apply to the original smooth mirror sphere as well.

For the real calibrated lengths \(P_x=P_y=P_L\) and \(P_z=P_S<P_L\). At any time set \(\mu=(M_*-M)/(2\pi)\). With \(s_x=s_y=u,\ s_z=\mu-2u\), and \(0\le u\le\mu/2\),
\[
 A(s)-A=2P_S\mu+[4(P_L-P_S)+16\mu]u-24u^2 .
\]
For \(0\le\mu<(P_L-P_S)/2\), the right hand side is strictly increasing. A prescribed pair \(A_*,M_*\) thus has a continuous nonnegative choice of all three widths whenever
\[
 2P_S\mu\le A_*-A\le 2P_L\mu+2\mu^2 .
\]
Strict inequalities can absorb sufficiently small changes of the physical spheres during collar preparation. This construction gives exactly both integrals and preserves the old global tube. The new initial diameter is \(2\max_{p\in S_0}\sqrt{\sum_i(|p_i|+s_i(0))^2}\). Its relation to \(10r\), the late marked displacements, and the cost of re-registering the longer mirror arcs have to be priced on the resulting motion. The initial diameter bound for the unexpanded family does not certify them.


### The initial diameter required by the positive moment correction

The ratio of the two long-axis widths can be prescribed at the initial time. Write \(w=s_x+s_y\), \(\lambda=s_x/w\), and \(s_z=\mu-w\). The range of the area increment for this ratio is
\[
 [2P_S\mu,\ 2P_L\mu+8\lambda(1-\lambda)\mu^2].
\]
Indeed the increment is \(2P_S\mu+2(P_L-P_S)w+8w(\mu-w)+8\lambda(1-\lambda)w^2\); its derivative is positive for \(\mu<(P_L-P_S)/4\). If the initial allocation has \(0<w(0)<\mu(0)\), continuity gives a time neighborhood where its original ratio works. Move that ratio smoothly to \(1/2\) within this neighborhood. The upper endpoint only increases, while the lower endpoint stays fixed. Use the symmetric ratio thereafter and exchange the long axes on the reversed half. Thus strict feasibility of the two symmetric inequalities over the full first half and a strictly interior initial \(w(0)\) suffice for the entire allocation, even if \(s_x(0)=0\).

On 237 sampled times of the actual three-arc family, the fine-quadrature unexpanded integrals permit initial widths \((0,.00072248505,.00038473359)\). The two sampled symmetric area slacks are both \(1.00\,10^{-5}\) up to rounding, and the minimum required total width is .00094325. At the initial time the length of the full meridian is 9.14468124 and the waist perimeter is 6.37318952. The sampled initial diameter grows from 2.98655835 to 2.98743474. The signed marked displacement still exceeds three tenths of this sampled diameter by .00009542. Its tenth exceeds the currently certified radius .29872095 by .00002252. These measurements use the full polar and angular range including the true mirror vertices. The diameter is a sampled lower estimate; the geometric proof requires an upper estimate and a larger certified radius. The continuous moment inequalities also need verification.

For comparison the unconstrained minimum-diameter trial had a zero upper area slack. Making the ratio vary linearly over that entire half left an absolute area residual of .000001705. The short initial transition in the proof above uses the strict initial allocation and avoids that artifact. Both the positive-slack trial and the zero-slack trace are retained in [the calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/48971916362). Archive 16615954144 has SHA-256 889ae8d56da677a0a3e9cbd4a94eb9503bb504e8738f3d00eb1b67fab529cad1.


For the specific positive widths \((0,.000723,.000385)\), 5,871 directed radial-angular leaves with no remainder give \(2.9874377175030<D_0<2.9874594659726\) and a marked lower bound .89632520230. The upper bound uses a radial Bernstein enclosure of the squared norm, with the linear width increments enclosed on each child; the lower bound uses a true evaluated point. This confirms that the old certified radius .29872095 is smaller than the new required tenth. The [directed calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/48974753677) has archive 16617032632, SHA-256 10eae8a464476878e1f463a061908275e6ecf89015939277bc45d2e83a5446cc.

### Time interpolation of the physical two-moment corrections

Retaining the 119 stored eighteen-component controls and interpolating them *quadratically on each original chord* gives sampled relative area and integrated-mean-curvature residuals of .344 and .259 ppm on 473 times, using ten radial nodes on each span and 144 angular panels. First fitting the two finite-quadrature equations on 237 times, then using the resulting quartic on each chord, gives independent residuals of .000091 and .661 ppm. The second comparison uses one fixed continuous choice of the physical coefficients. On that choice the sampled generalized eigenvalues are [.99703949,1.00245764] and the largest sampled product of the old certified radius with physical principal curvature is .993564. The curvature integral is more sensitive to the working spatial quadrature than area in this experiment.

Resolving the two equations on each of the 473 fine times gives relative residuals below \(5.0\,10^{-12}\) at those times. The minimum singular value of the sampled relative two-row Jacobian exceeds .08321. This last calculation supplies independent starting points for a joint physical update. [Run 48972172644](https://github.com/Rogerhu12/math-research-public/actions/runs/48972172644) stores both the fixed interpolant and the separately corrected controls in archive 16615644158, SHA-256 9270f0b6e2c9610621322a6740ce8c91664f8f21f2090d1e93e0951523ace611.

A separate step on the original calibrated spheres used 54 true compact physical fields, comprising the normal and both coordinate tangents on each of the 18 supports. Its discrete area and integrated-curvature derivative agreed with a central physical difference in the tested direction to \(9.68\,10^{-11}\) in relative units. After 279 accepted weighted optimization steps, 237 independent times gave the following results.

| Quantity | Original calibrated spheres | Changed physical positions |
| --- | ---: | ---: |
| Sampled lower and upper generalized eigenvalues | .99898243, 1.00137253 | .99865401, 1.00144560 |
| Maximum relative area deviation, ppm | 68.192 | 44.022 |
| Maximum relative integrated-mean-curvature deviation, ppm | 76.226 | 81.438 |

The tensor bounds and the curvature integral both worsened on the independent grid. An optimization that uses the two integrals as equality constraints can instead start from the saved 473 corrected states. [Run 48972353471](https://github.com/Rogerhu12/math-research-public/actions/runs/48972353471) preserves the physical controls and original and changed values in archive 16616895196, SHA-256 1545ce3ef11f8a3b094725ea5ba77fddc02604c1e7027f38387978a2ba8e8c55. The geometry and all integral and spectral estimates in this subsection are sampled.


Starting instead from the stored 473 physically corrected states, a constrained update kept both finite-quadrature moment differentials as equality rows in the contact optimization. Each trial step was then retracted by recomputing and correcting both nonlinear integrals. There were 351 accepted working steps. Chordwise interpolation of the new controls was fixed before testing 237 times on an independent eleven-node radial and 144-panel angular grid. The largest absolute generalized eigenvalue deviation there fell from .00295453 to .00252180; the upper eigenvalue separately rose from 1.00245179 to 1.00245399. The two new relative moment residuals were .01137 ppm for area and .40431 ppm for the integrated mean curvature. The sampled normalized focal maximum rose from .994487 to .997476. This is an actual changed position field preserving the mirror arcs. Its strict all-time tube and its complete one-ppm metric estimate remain open. [Run 48974202493](https://github.com/Rogerhu12/math-research-public/actions/runs/48974202493) retains both grids and the physical controls in archive 16617426580, SHA-256 d5a6167a7b19bc701ffdcda4111b9c51328c95c34fc1be891235970885ea405f.

### Five simultaneous integral equations on the physical movie

A positive diagonal world map \(D\) before the mirror expansion supplies three further controls. On an old orthonormal tangent frame \(J\), let \(B=J^TD^2J\) and let \(\mathrm{II}\) use the exterior convention. The diagonal image has area \(\det D\int|D^{-1}N|\,dA\) and integrated mean curvature \(\frac12\det D\int\operatorname{tr}(B^{-1}\mathrm{II})\,dA\). Its \(i\)-th mirror curve has length \(\int_{C_i}|D T|\,d\ell\). Inserting the three widths then increases this perimeter by \(4\sum_{j\ne i}s_j\). Consequently the complete nonlinear equations for three common perimeters, total area and integrated mean curvature can be priced from the physical two-jet. Each positivity and initial-diameter constraint still applies to the resulting shape.

At 119 times on the three-arc-calibrated movie, jointly solving for the log diagonal and positive widths gave maximum absolute residual below \(3.56\,10^{-15}\) in the five finite-quadrature equations. The new perimeter targets were \(9.14859245878,9.14859245878,6.37658941040\); the area and mean-curvature targets were \(23.7103571088,18.1348963725\). The smallest singular value of the two moment rows after eliminating the perimeter constraints exceeded .63052 in the coordinates of the calculation. All three widths exceeded .00001356 on this grid; the initial widths were .00042498607, .00042498607 and .00055281919. The largest absolute log diagonal was .00214639. Its minimum sampled two-sided radius transfer factor was .99707092. The resulting transferred radius estimate .29784597 falls below one tenth of the available initial-diameter upper estimate 2.98884220. There is no uniform five-equation or reach certificate for this changed movie.

The quadrature used the uncut physical positions. To pass to a \(C^2\) movie with inserted strips one must prepare the cylindrical mirror neighborhoods and control the changes of these integrals and the rank on the whole interval. [Run 48972826495](https://github.com/Rogerhu12/math-research-public/actions/runs/48972826495) saved the entire projected response and the solved diagonal and widths in archive 16616507748, SHA-256 b35e8e014af04a5979712de842b8cf4cd7492139b3ceceda41d929c3d0819a4e.


## One square root matches all five complete sphere quantities

Let \(X_t\) be a continuous \(C^2\) motion of the prepared three-mirror spheres above, with uniformly positive reach \(r_t\). Use the exterior normal \(N\), the integrated mean curvature \(M=\frac12\int\operatorname{tr}(dN)dA\) and the three complete mirror lengths \(P_i\). At one time first take the parallel image \(dX+zN\), where \(d>0\) and \(|z|<d r_t\), and then insert nonnegative widths \(s_x,s_y,s_z\). Set
\[
 a=(M,P_x,P_y,P_z)^T,\quad u=(z,s_x,s_y,s_z)^T,\qquad
 B=\begin{pmatrix}
 4\pi&2\pi&2\pi&2\pi\\2\pi&0&4&4\\2\pi&4&0&4\\2\pi&4&4&0
 \end{pmatrix}.
\]
The four linear quantities and the area of the new image satisfy the **exact finite identities**
\[
 a'=d a+B u,\qquad A'=d^2 A+2d\,a^T u+u^TB u.
\]

Indeed the parallel image is an embedded sphere equivariant under every original reflection. Injectivity identifies its mirror fixed sets with the old fixed sets. On a mirror curve \(T\) is a plane unit tangent and \(N\) is the outward normal of the bounded plane domain. The parallel derivative is \((d+z\kappa)T\), with positive factor by the reach and with total signed curvature \(2\pi\). Hence its length is \(dP_i+2\pi z\). The Steiner identities give parallel area \(d^2A+2dzM+4\pi z^2\) and mean \(dM+4\pi z\). Each subsequent insertion adds a length \(4s_j\) to each mirror \(i\ne j\), and adds \(2\pi s_j\) to \(M\). The two rectangles at each pair of cuts and the three strips give precisely the displayed area. Parallelizing a cylindrical or flat open patch retains a cylindrical or flat open patch.

The parallel *image* of a \(C^2\) sphere admits a continuous \(C^2\) material parametrization. To see this also for a merely \(C^2\) original immersion, choose unit transverse fields \(V_t\) smooth in material coordinates and uniformly \(C^1\)-close to \(N_t\). Finite-group averaging before normalization gives reflection equivariance. In particular \(V_t=N_t\) at the six axis vertices. On the compact range \(|z/d|<r_t\) with a uniform strict margin, solve the signed-distance equation \(\operatorname{dist}_{\rm signed}(X_t(p)+wV_t(p),X_t(S^2))=z/d\) near \(w=z/d\). The signed distance is \(C^2\) in the tube and its transverse derivative stays positive. The resulting map is a small \(C^1\) perturbation of the degree-one normal parallel diffeomorphism onto that same image, giving the required global parametrization with the same axis points. The material stretches for the inserted strips can then be taken in their prepared cylindrical coordinates.

On the two directions of spatial coordinate sum zero the lower \(3\times3\) block of \(B\) has eigenvalue \(-4\), and its remaining eigenvalue is \(8\). The scalar Schur complement is \(4\pi-3\pi^2/2<0\). Define
\[
 J(X)=A-a^TB^{-1}a .
\]
Cancellation gives \(J(X')=d^2J(X)\). Consequently, whenever \(J_t\) has the same strict sign as \(J_0\), for any chosen initial \(u_0\) and \(d_0=1\) there is exactly one positive scale and one set of the other four real controls that preserves the initial values of **all five quantities**:
\[
 d_t=\sqrt{J_0/J_t},\qquad u_t=u_0+B^{-1}(a_0-d_ta_t).
\]
These controls depend continuously on the true integrals. They give an actual continuous \(C^2\) motion whenever the resulting three widths are nonnegative and the parallel offsets stay in the old tubes. The zero-invariant case requires the separate compatibility \(J_t=0\) everywhere and does not determine a scale.

For the original calibrated sphere the sampled initial values give \(J_0=0.31585339805\). Write \(b_t=B^{-1}(a_0-d_ta_t)\). Each initial cut width can be taken as \(\max_t(-b_{t,i})_+\), plus any desired positive guard. For a fixed choice of these widths, the required initial diameter for a proposed \(z_0\) equals
\[
 D(z_0)=2\max_{p\in S^2}\left\|\,|X_0(p)+z_0N_0(p)|+(s_x(0),s_y(0),s_z(0))\,\right\|_2 .
\]
The absolute value inside the norm is coordinatewise. This function is convex in \(z_0\). The required original **two-sided** reach, \(\max_t[D(z_0)/10+|z_0+b_{t,0}|]/d_t\), is convex as well. With separate original inside and outside radii one can test \((D/10-z_t)/d_t\) and \((D/10+z_t)/d_t\) on the corresponding sides. These are sufficient transfer tests. For the two equal long meridians the two width increments agree at each time. Equal initial long widths preserve the quarter-exchange relation, and the parallel offset cancels from the difference of the two initial horizontal intercepts.

The same surface quantities monitor nonconvex shapes. For example, for an additional fixed positive diagonal \(D\), put \(q=N^T D^{-2}N\) and \(h=X\cdot N\). The closed-surface Minkowski formula and the spherical Jacobian of \(N\mapsto D^{-1}N/\sqrt q\) give
\[
 M(DX)=(\det D)^{-1}\int hK q^{-2}\,dA,\qquad
 M(D(X+sN))=M(DX)+sM(D S^2).
\]
The coefficient of \(s\) follows from the degree-one Gauss map; the positive parallel branch is required. This extension allows the axis ratios to change in a subsequent physical step. The one-root construction by itself matches the five global quantities; complete local metric control on the eight faces remains an independent requirement.


## A volume witness at the terminal material displacement

Let \(\Omega\) be the bounded region enclosed by one of these three-mirror spheres. Write \(A_i\) for the area of \(\Omega\) in mirror plane \(i\) and \(L_{ij}\) for its length on the line of intersection of planes \(i,j\). Each of the three lines meets the surface at just its two axis vertices, and the origin is interior. Under positive insertions \(w\) the enclosed volume is exactly
\[
 V(w)=V+2\sum_i A_iw_i+4\sum_{i<j}L_{ij}w_iw_j+8w_xw_yw_z .
\]
Indeed, collapse the inserted interval in each real coordinate to zero and translate its two exterior intervals back. The enclosed region agrees, up to a null boundary, with the inverse image of \(\Omega\). The one-dimensional pushforward of length is ordinary length plus \(2w_i\) times the unit point mass at zero. Expanding the product of the three measures gives the formula, including for a nonconvex bounded region.

Suppose the two original endpoint images exchange the two horizontal axes, and let the initial positive horizontal intercepts be \(x_0>y_0\). The terminal intercept at the positive \(x\)-axis is \(x_T=y_0\). After adding the same positive widths throughout the movie, keep the two \(x\)-axis material vertices at the centers of their inserted intervals in the other coordinates. Their endpoint chord lengths differ by \(2(x_0-y_0)\), independently of both new widths. Thus the registered endpoint displacement remains at least \(x_0-y_0\) after **every** rigid alignment, including reflections.

Consider the two constant choices \(w=(0,b,0)\) and \(w=(0,b,b)\). For each choice subtract initial enclosed volume from terminal volume. The difference of the two resulting differences is \(4b^2\Delta L_{yz}\), since \(\Delta A_z=0\). Here \(|\Delta L_{yz}|=2(x_0-y_0)\). At least one of the two movies therefore has a terminal volume gap of at least \(4b^2(x_0-y_0)\). Both movies inherit the entire old normal tube and increase either endpoint diameter by at most \(2\sqrt2\, b\). If the input has all five global quantities constant, both movies retain their constancy by the preceding finite identities. If its mirror edges have a common exact flat neighborhood, their new quarter lengths are still time-independent and the same strip coordinates give a common exact neighborhood.

For the actual prepared 118-interval family one may take \(r=.29872095\), \(D_0<2.987209\) and \(x_0-y_0>.89704820\). Make the preparation on the first half, equivariantly under exchange at the midpoint, and reflect it onto the second half. The unique three-length diagonal correction respects that relation. Taking \(b=10^{-7}\) gives a genuine choice with
\[
 D_0'<2.987209283,\qquad
 r>D_0'/10,\qquad
 \delta_{\rm marked}>.3002964D_0',\qquad
 |V_T'-V_0'|>3.58819\,10^{-14}.
\]
These two witnesses occur at the **terminal** time. The five-quantity correction from the preceding section is optional here; this conclusion uses the independently verified geometry of the prepared input. On a new five-quantity path the diameter and radius must first satisfy their own strict budgets.

For an explicit unmarked bound, the initial and terminal spheres each lie in a centered ball of radius \(2.987209283/2\). The radius-\(r\) tube has volume \(2rA+8\pi r^3/3\) by the normal Jacobian, so the area of either endpoint is below 40.37. Also \(|M|\le A/r\). If two such spheres have Hausdorff distance \(\delta<r\) after a rigid alignment, their bounded sides lie in each other's outward \(\delta\)-parallel sets by the [signed-distance comparison](R940-a-slow-material-transition-controls-the-full-first-form-and-both-principal-curvatures-of-a-copied-surface-disk.md). Hence
\[
 |V_T'-V_0'|\le A_{\max}\delta+|M|_{\max}\delta^2+4\pi\delta^3/3 .
\]
For \(\delta\le10^{-6}\) the right side is below \(41\delta\). Taking the infimum over rigid alignments gives \(\delta_E>8.7\,10^{-16}\).


### A fixed material metric for the whole positively expanded movie

For constant widths, the volume witness retains the complete old spectral estimate with arbitrarily small additional error. Assume the original reflection actions are fixed on the labeled material sphere and preserve the reference \(g\), as they do for the actual \(W\). Cut this sphere along the mirrors and attach the material strips and rectangles of the chosen widths. Use \(g\) on the old octants, \(g|_{C_i}+dw^2\) on a strip, and the Euclidean metric on a rectangle. Reflection makes the seam tangent and normal perpendicular. Unit normal coordinates for \(g\) give a continuous positive tensor on the glued sphere. At a double mirror use the two signed \(g\)-distances as coordinates near its transverse intersection. On either mirror the other signed distance is local arclength, since the mirrors are orthogonal geodesics. This also gives a consistent smooth structure for the glued material charts.

Map each old octant to its translated physical placement, send each strip point to the old labeled mirror curve plus \(w e_i\) and the appropriate fixed shifts in the other coordinates, and use a Euclidean translation on each rectangle. This gives one continuous, piecewise \(C^1\) registration onto the actual expanded sphere. On every closed piece its singular values in the new reference metric lie in the original interval \([\sqrt{1-\varepsilon},\sqrt{1+\varepsilon}]\). On a seam, its two differentials have the same tangential column and positive transverse columns parallel to the same space unit vector. At a corner all neighboring differentials are positive diagonal matrices in a single pair of orthonormal frames. Reflection in both mirrors gives these column directions for the original placement. Thus **their entire convex hull** satisfies the same two singular-value bounds.

To obtain spatial \(C^2\) maps without moving the physical images, express these piecewise registrations in existing \(C^2\) material parametrizations of the true expanded spheres. Smooth the resulting maps in fixed material charts, using a partition of unity and a smooth tubular retraction for the fixed material target sphere. Average equivariantly over the finite reflection group. The new maps converge uniformly; locally their first derivatives, expressed in the physical target frames, differ by \(o(1)\) from convex combinations of the neighboring differentials. This follows from uniform continuity of the chart derivatives on all closed pieces and the \(C^1\) physical parametrizations; the partition derivative terms multiply position differences tending to zero. Compactness in time permits a single smoothing radius. For every prescribed positive tolerance the lower singular value stays positive, and degree one gives a diffeomorphism. The two central representatives of the \(x\)-axis markers remain fixed by their two reflections and closeness selects the original member of each pair. A smooth invariant approximation to the continuous reference tensor, chosen once for the whole movie, changes the spectral error by arbitrarily little.

For the two constant-width terminal candidates this gives the complete old whole-sphere bound with arbitrary strict slack. In particular the genuine volume and marked witness above can coexist with a full-time, all-directions bound strictly below **1622.160 ppm**, using a single static reference and a single \(C^2\) registration on the entire expanded material sphere. The separate exact flat-neighborhood registration uses arclength on the full moving mirror graph. If an input already has a smooth exact common metric and exact cylindrical and planar neighborhoods in that metric, the identical flat intrinsic patches glue smoothly and preserve the exact common metric everywhere. Widths that vary with time introduce an extra transverse speed in the material strips and require their own global estimate.


### A terminal witness from one marked axis on any of these thick movies

The constant-width construction also applies before a three-length calibration. Suppose a closed three-mirror movie has a strictly certified full metric window on a fixed mirror-invariant reference, strict normalized reach and marked-amplitude margins, a single Jordan section in each mirror, and just two surface intercepts on each coordinate axis, with the origin inside. Assume that the two endpoints have different distances between their two material intercepts on the $x$-axis. Let their signed change be \(\Delta L_{yz}\). The other sections and the endpoint volumes can change arbitrarily in this statement.

Prepare the six axis vertices and twelve intervening curves with the flat and cylindrical neighborhoods proved above. The preparation can be taken arbitrarily small in the established metric and diameter estimates, while preserving the two intercepts or their strict separation. Keep its actual quarter lengths; no equality of these lengths across time is needed for the full spectral statement. For each subset of the $y,z$ directions insert a fixed positive width $b$ in the directions in that subset. The mixed difference of terminal-minus-initial volumes of the four complete physical movies is exactly
\[
  \Delta V(0,b,b)-\Delta V(0,b,0)-\Delta V(0,0,b)+\Delta V(0,0,0)
  =4b^2\Delta L_{yz}.
\]
Consequently at least one has \( |\Delta V|\ge b^2|\Delta L_{yz}|>0\) at the very same terminal time at which the axis chord changes by \( |\Delta L_{yz}|\). A single rigid alignment of the two axis endpoints can reduce their largest displacement to no less than \( |\Delta L_{yz}|/2\). The same two material labels are maintained on each new sphere by the equivariant smoothing above. Choose any sufficiently small *fixed* $b>0$ to keep the initial diameter, reach and normalized marked bounds strict. Each of the four physical candidates then retains the full-time original spectral tolerance with arbitrarily small added slack. Its unmarked gap follows either from the volume difference and compactness of rigid alignments, or from the tube-volume estimate above.

For symmetry-exchanged endpoints the earlier two-choice constant is stronger. The four-choice result also covers new approximate solutions that have the required marked axis change but no exact endpoint exchange. It does not establish constancy of the individual section lengths or the existence of a smooth exact common metric across an originally curved mirror. The exact gluing statement above retains its product-neighborhood hypothesis.


### Five true integral values on the calibrated 118-interval motion

The first numerical application of the single-root formula uses the physically calibrated three-arc path, evaluated at 237 clocks. The actual invariant ranges from \(0.31543421628405\) to \(0.31864142722169\), with initial value \(0.315853405508264\). The resulting common scaling varies over \([0.99561553065459,1.00066424317182]\). With a positive width guard of \(10^{-6}\), the selected initial normal offset is \(-0.0015438836964240\) and the three initial half widths are \((0.0005725049810232,0.0005725049810232,0.0010327410930273)\). Across the 237 evaluated clocks the normal offset reaches \(+0.000335343195895\); the first two half widths reach \(0.002602061181451\) and the third reaches \(0.006088720793288\). All five residuals against the same five target values have absolute size below \(1.43\,10^{-14}\) at these clocks.

The sampled initial diameter is \(2.985791435718\), with marked margin \(0.0013108982141\) over \(0.3D_0\). The inherited two-sided radius test requires an original radius of \(0.300229357279\), above the established \(0.298721\). The smallest conservative transferred radius is \(0.297072746088\). This test leaves the new shape's normalized reach open. Guards \(10^{-5}\) and \(5\,10^{-5}\) also give positive widths and require slightly larger original radii. These figures use floating-point quadrature and the actual physical clock paths. They supply finite design parameters for the exact identity. Uniform enclosures of the input quantities and an independent radius test are still needed for the new path.

The accepted source and configuration are tied to native run 48975658040, job 150636399640, artifact 16617208221, SHA-256 `3d41b3506f1d37e4a45b070b5003c64befb1c3b1ed7da9d0fcadb6c5827c9df7`.


### How small a true two-moment residual suffices for the five-quantity correction

On a three-mirror physical family whose actual periods are already fixed, write \(m=M_t-M_0\), \(\eta=A_t-A_0\), \(e=(1,0,0,0)\), \(v=B^{-1}a_0\) and \(b=B^{-1}e\). The exact scalar remaining after the four linear equations satisfies
\[
 J_t-J_0=\eta-2v_0m-b_0m^2,\qquad
 u_t-u_0=(1-d_t)v-d_t m b,\qquad d_t=\sqrt{J_0/J_t}.
\]
These formulas require only continuous true integral values. For example, assume \(J_0>.31\),
\[
 |v|\le(.56,.37,.37,1.06),\quad |b|\le(.45,.36,.36,.36),\quad
 |\eta|\le5\,10^{-7},\quad |m|\le10^{-5}
\]
componentwise and uniformly over the complete physical movie. Then \(|J_t-J_0|\le.000011700045\). Applying both signs to the positive square root gives \(|d_t-1|<.000018872\), and substitution in the displayed formula bounds the four absolute changes by
\[
 (.000015069,\ .000010584,\ .000010584,\ .000023605).
\]
Choose \(z_0=0\) and initial half widths \((.000011,.000011,.000025)\). The three widths stay strictly positive throughout. If the actual input has two-sided reach at least .298721, the new two-sided radius from parallel displacement, scale and positive insertions is strictly greater than .29870029. An independent initial expanded diameter at most 2.987 suffices for the new normalized reach requirement. If the initial and terminal placements exchange horizontal axes and have the same five inputs at the endpoints, the terminal signed horizontal chord gap is retained since the two initial horizontal widths agree. A further arbitrarily small constant insertion can, under strict physical margins, give a simultaneous unmarked witness as above while retaining all five common values.

The 54-field constrained physical motion has small sampled area and integrated-curvature residuals. A complete application requires its own all-time reach, the stated integral bounds on the true surface, and any necessary preparatory cylindrical neighborhoods while preserving their strict slack. Those obligations do not transfer from its unchanged starting pose. The all-directions metric on the faces and the material registration across time-dependent widths are also separate from this five-quantity result.


### The actual initial mirror sections select a single terminal witness

In the calibrated physical initial pose, each vertical mirror cuts out one Jordan domain. With \(x\) the positive horizontal coordinate on the mirror plane and \(z\) the height, its full area is \(4\int x\,dz\) over the upper material radius. This follows from planar Green's theorem and the two spatial reflections and does not require monotonicity of \(x\). The true position evaluator and the certified initial diagonal give degree-five Bernstein polynomials \(x,z\) on each radial knot interval. In its local unit parameter, \(z'\) has the five coefficients \(5(z_{j+1}-z_j)\). The integral of the exact degree-nine Bernstein product is the arithmetic mean of its ten coefficients. Interval evaluation of the two actual angular endpoint jets and all radial knots gives
\[
 A_y\in[6.5622\mathbin{\pm}0.0000358],\qquad
 A_x\in[4.3290\mathbin{\pm}0.0000132],\qquad
 A_y-A_x>2.23318521458.
\]
Here \(A_y\) is the \(y=0\) plane containing the longer \(x\) intercept. Independently subtracting the printed roundings is unnecessary; the final difference comes directly from the interval run.

Take the equivariant preparation sufficiently small to retain \(A_y-A_x>2.23318\); continuity follows from the physical mirror curves in \(C^1\). The prepared endpoints still exchange the horizontal axes. For the one specified constant insertion \(w=(0,10^{-7},0)\) the absolute terminal volume difference therefore exceeds \(4.46636\,10^{-7}\). Its diameter has increased by at most \(2\,10^{-7}\). On this same physical family the inherited tube and metric estimates above apply. The one-sided parallel-volume comparison, with coefficient strictly below 41 for distances up to \(10^{-6}\), gives
\[
 \delta_E>1.089\,10^{-8}
\]
at the terminal time. The two original marked axis vertices can still realize a material displacement above .89704820 there. Native run 48976487765, job 150639029467, artifact 16618084175, SHA-256 `d61e61b19f85af3265487a17b0c62e2105450498b06e62e5f78514b8596a3457`.


For comparison the uncalibrated original 118-piece world has measured initial mirror periods \(9.14500496138,9.14482793025,6.37318952185\). Applying the positive five-quantity root directly to this different physical input at 237 clocks gives \(0.31551885118\le J\le0.31836418155\), and \(0.99607894317\le d\le1.00056015357\). With width guard \(10^{-6}\) the sampled initial diameter is 2.9863461552 and the five discrepancies are below \(1.43\,10^{-14}\). The transferred radius test still requires a two-sided original radius of 0.29995424368. Native run 48976208098, job 150638151304, artifact 16618620271, SHA-256 `6dd1f4751a2acfbd5493457eed1cb1f8d70062041c61ab00535d29d18fc3a380`.


### Full material registration when the three inserted widths change with time

Fix one prepared sphere at one time and two sets of nonnegative insertion widths \(w,v\). Denote the two actual closed spheres by \(S_w,S_v\) and suppose the reference \(S_w\) has reach at least \(r\). Set \(a=\lVert v-w\rVert_2<r/2\) and \(x=a/r\). Every \(Y\in S_v\) has a point \(P\in S_w\) with *the same outward normal* and \(|Y-P|\le a\). On an old octant use its same old point. In a mirror strip use the same point of its generating curve and the same fraction of the inserted interval. At a rectangular corner use the same flat vertex and the respective fractions in the two intervals. A vanishing comparison width collapses the interval to its generator, whose normal still agrees by the reflection and the prepared collars.

Let \(Q\) be the closest point to \(Y\) on \(S_w\). Then \(|Y-Q|\le a\) and \(|P-Q|\le2a\). The reach chord-arc bound gives an intrinsic arc from \(P\) to \(Q\) of length at most \(2r\arcsin x\). Since the reference shape operator has norm at most \(1/r\), the angle between \(N_Q\) and \(N_Y=N_P\) is at most \(2\arcsin x\). The derivative of closest projection is the tangent projection followed by the inverse of the signed parallel differential at \(Q\). The tangent projection has singular values \(1\) and \(\cos\angle(N_Q,N_Y)\ge1-2x^2\). Both signs of the normal distance satisfy \(|Y-Q|\le a\). Thus the closest projection \(S_v\to S_w\) is a local orientation-preserving diffeomorphism everywhere. Compactness and simple connectivity of \(S_w\) make it one-to-one and onto. The singular values of its inverse belong to
\[
 \left[1-x,\ \frac{1+x}{1-2x^2}\right].
\]
The projection argument only needs the reach of the reference member. The earlier insertion result separately preserves the reach of the physical candidate.

Apply this estimate at each time with reference widths fixed to \(w=u_0^{\rm widths}\) and actual widths \(v_t=u_t^{\rm widths}\), on the time-dependent physical sphere after dilation and signed parallel displacement but before insertion. First apply the fixed-width material construction above to that sphere. Then compose with the inverse closest projection. Uniformly approximate this \(C^1\) family in smooth material charts in \(C^1\) if a spatially \(C^2\) registration is required; the strict slack can be arbitrarily small, and the mirror-axis labels are fixed by equivariance. This gives a single reference tensor on a single fixed expanded material sphere for the entire movie. The cost depends on *absolute width differences*, even for very small minimum widths.

For the uniform sufficient window above the three changes have Euclidean norm below .000027951 and the projection reference has radius greater than .29870029. The original differential of \(d_t X_t+z_tN_t\) distorts lengths by factors between \(d_t-|z_t|/.298721\) and \(d_t+|z_t|/.298721\). Combining these factors with the inverse projection yields the following concrete conditional benchmark. If the complete input relative spectrum is in \([1-.0025218,1+.00245399]\) and the true reach and integral hypotheses of the preceding window hold uniformly, the expanded five-quantity movie has a complete fixed-reference spectral error below .002848, including a strict allowance for registration smoothing. The displayed spectrum has so far been measured on a finite grid of the constrained input. The statement specifies which additional uniform enclosures would suffice. For a sequence whose input spectral and two-moment defects tend to zero, the extra differential costs tend to zero as well. Using the same smooth intrinsic target throughout such a sequence additionally requires the earlier fixed-reference gluing hypothesis or a separate common smoothing construction.


A shrinking-width version preserves a preassigned smooth material tensor throughout refinement. Suppose a sequence of prepared movies uses the same smooth \(g\), the initial diameters and the two macro witnesses have uniform strict margins, and the reaches are bounded below away from zero with strict normalized slack. Assume the induced metric defects tend uniformly to zero and the uniform oscillations of the actual integrated mean curvatures also tend to zero. Assume further that \(|J_0|\) stays bounded away from zero and the four input values are uniformly bounded. The material mirror curves are fixed, so the complete metric window implies that the oscillations of their actual lengths tend to zero, as does the oscillation of actual area. No rate for the mean curvature is inferred from the other conditions. If preparations are necessary, their small \(C^1\) changes must be chosen to preserve the uniform bounds on all five true quantities. On a fixed labeled sphere this holds for the mean curvature under \(C^1\) convergence and uniformly bounded second fundamental forms: in each fixed graph chart the integrated mean curvature density is linear in the graph Hessian with coefficients continuous in its gradient, and the bounded Hessians converge weakly to that of the limit. A direct physical integral bound can instead be used.

At each approximation level take \(z_0=0\) and each initial width just above the maximal negative part of the corresponding increment \(B^{-1}(a_0-d_t a_t)\). Since \(a_t-a_0\to0\), \(A_t-A_0\to0\), and \(|J_0|\) has a uniform gap, one has \(d_t-1\to0\), \(z_t\to0\), and *all three absolute widths tend uniformly to zero*. Use the unexpanded parallel sphere as \(S_w\), with \(w=0\), to register the expanded result back to the original fixed material manifold. The interval collapse still provides an equal-normal companion in every strip and rectangle. The preceding singular-value bounds cost \(1+o(1)\) and refer directly to the original smooth \(g\), without changing the comparison tensor between levels. This gives five time-constant quantities on each complete corrected movie and preserves uniform refinement against that very same \(g\). The five constants themselves can depend on the approximation level. If the input physical candidates converge, the extra displacements from the five-quantity correction converge uniformly to zero. Any original strict unmarked witness then persists. A terminal volume witness produced *only* by a shrinking insertion need not have a uniform positive lower bound. This conclusion is a conditional improvement to a refining sequence, not a construction of its initial near-isometric sequence.


### A larger fixed width with its own certified diameter and terminal volume gap

Set \(b=.0002\). For the larger pair of widths \((0,b,b)\), 5,808 outward-rounded Bernstein leaves with no unresolved rectangle give
\[
  2.98680536748267 < D_0(0,b,b) < 2.98720048180105.
\]
The centered physical diameter is twice the maximum of \(\lVert |X_0|+w\rVert_2\), nondecreasing in each nonnegative width. The same **upper** bound therefore holds for the specified single-width candidate \(w=(0,b,0)\). After sufficiently small preparation its actual initial diameter is below **2.987201**. The inherited all-time radius .29872095 exceeds one tenth of this new diameter. The displayed initial lower bound pertains to the double-width candidate.

Choose the two central representatives of the material \(x\)-axis vertices. Their \(x\) coordinates stay unchanged under the \(y\)-insertion at both endpoints. Their changing chord supplies marked displacement above .89704820. The certified initial mirror section area difference gives
\[
 \delta_{\rm marked}(1)>.3002972D_0,\qquad
 |V_1-V_0|>.000893272,\qquad
 \delta_E(1)>.000021787>.000007293D_0.
\]
The terminal diameter is less than \(2.987209+2b<2.987610\) by endpoint exchange before insertion. The two endpoint bounded regions are centered. Their areas are below 40.01 by the radius-.29872095 tube bound. For any rigid alignment with Hausdorff error \(\delta\le.0001\), the one-sided parallel-volume inequality consequently gives \(|\Delta V|<41\delta\). Larger errors already imply the displayed conclusion. On this same selected single-width physical movie the full-time fixed-reference metric error is below 1622.160 ppm, and the separate mirror-graph registration has a common flat neighborhood. The complete one-ppm requirement remains open.

Native run 48977475411, job 150642171009, artifact 16618757117, SHA-256 `370ba0f6e7ab2042ee5b2ba507844b4a54c04fe3a37646dbf8e3e54952498836`.


### Directed area and total mean curvature of the complete initial sphere

On the complete calibrated initial sphere, 19,614 directed spatial rectangles with six-point Gauss quadrature in each axis enclose
\[
 A_0=23.687760013\ \mathbin{\pm}\ 2.14\,10^{-10},\qquad
 M_0=18.1260822\ \mathbin{\pm}\ 8.99\,10^{-8}.
\]
The integral uses its physical diagonal solving the three arc-length equations, all 192 angular panels, every radial knot interval and all eight reflected octants. On the last radial interval the exact polar factors are removed from both forms before integration. Normalized derivatives through order twelve on each entire rectangle bound the two tensor quadrature remainders. A panel failing the remainder or positive-area test is bisected. The previous attempt at angular resolution 72 stopped while checking positive waist turn and supplied no integral bound.

Combine these directed enclosures with the earlier true mirror-period enclosures. Write \(P_\Sigma=P_x+P_y+P_z\) and
\[
 v_0=\frac{M_0-\pi P_\Sigma/4}{4\pi-3\pi^2/2},\qquad
 v_i=\frac{P_\Sigma-6\pi v_0}{8}-\frac{P_i-2\pi v_0}{4}.
\]
Substitution, with outward rounding and \(J_0=A_0-(M_0,P_x,P_y,P_z)\cdot v\), gives
\[
 .31584871<J_0<.31585812,\quad
 .55577334<v_0<.55577343,\quad
 .36014513<v_x,v_y<.36014546,\quad
 1.05301806<v_z<1.05301838 .
\]
Thus the hypotheses on the true *initial* invariant and dual vector in the sufficient window above are now certified. These initial data also apply to physical corrections whose actual initial coefficients are exactly zero. The time-dependent residuals and the radius of a changed movie require separate estimates. Native run 48977288399, job 150641577458, artifact 16618209865, SHA-256 `7b6c2d31aeab862cdaa29c25b7fc9e23a3d6a1e7d4f2e1b8838aff778a7f7753`.

### The free initial parallel offset and the best inherited diameter margin

Use \(d_0=1\). Denote the parallel and three width *increments* supplied by the five equations by \(j_t,s_i(t)\), with zero initial values. A constant initial parallel displacement \(z\) and constant initial half-widths \(w_i\) add to these increments. Any \(w_i\ge\sup_t[-s_i(t)]\) gives nonnegative widths. An arbitrarily small strict enlargement supplies positive widths when required.

For a closed embedded surface of reach at least \(r\), its oriented parallel at distance \(z\), \(|z|<r\), has support function precisely \(h(n)+z\) in every unit direction \(n\). A maximizing support point has outer normal \(n\) and gives the lower bound. For \(z\ge0\) the upper bound follows from \(n\cdot N\le1\). For \(z<0\) the ball of radius \(-z\) about \(X+zN\) lies in the enclosed body, giving \(n\cdot (X+zN)-z\le h(n)\). For the mirror insertions the support adds \(\sum_i w_i|n_i|\). Reflect an old support point into the closed orthant of \(n\) and select the outward translated representative at a strip or corner. All inserted points satisfy the reverse bound by folding to an old point. These formulas hold with nonconvex original images. If \(D_w\) is the true initial diameter after these same insertions at \(z=0\), the actual initial diameter with parallel \(z\) is therefore **exactly** \(D_w+2z\).

Write \(r_t\) for any available lower bounds on the actual precursor reaches and set
\[
 B=\inf_t(d_t r_t-j_t),\qquad C=\inf_t(d_t r_t+j_t).
\]
On the admissible parallel branch the previously proved transfer gives a new all-time reach at least \(\min(B-z,C+z)\). After subtracting one tenth of the actual new diameter this certificate gives
\[
 \min(B-1.2z,C+.8z)-D_w/10.
\]
Its maximum occurs at \(z=(B-C)/2\) and equals \(.4B+.6C-D_w/10\). The same formula applied to lower bounds for \(B,C\) gives a specified sufficient choice. A positive resulting margin and a positive predicted reach put every parallel on its regular branch. Increasing any of the widths increases \(D_w\) monotonically, so the least allowed widths optimize this particular guaranteed margin. Each later geometrical property, including the terminal marked inequality after moving the initial surface, uses its corresponding corrected body.

There is a cancellation for this actual three-arc initial sphere. Let \(v=(B_{\rm mat}^{-1}a_0)_0\) and \(b=(B_{\rm mat}^{-1})_{00}=(4\pi-3\pi^2/2)^{-1}\), with \(B_{\rm mat}\) the five-quantity matrix above. If the three periods stay fixed, write \(x=A_t-A_0,\ m=M_t-M_0,\ J=J_0+x-2vm-bm^2,\ d=\sqrt{J_0/J}\). The parallel increment is \(j=v(1-d)-dbm\). For either sign \(p\in\{-1,1\}\), put \(w=[\sqrt{J_0}(\sqrt J+\sqrt{J_0})]^{-1}\). Algebra gives
\[
 dr+p j-r
 =d\big[-w(r-pv)x+(2wv(r-pv)-p b)m+w(r-pv)b m^2\big].
\]
Use the directed enclosures for \(J_0,v\) above and \(-.446821<b<-.446819\). Under the sufficient true all-time windows \(|x|\le5\,10^{-7},\ |m|\le10^{-5}\) one has \(d<1.0000184,\ 1.582974<w<1.583052\). For \(r=.298721\), the three absolute coefficient bounds inside the brackets are respectively \((.406929,.005502,.181825)\) for the plus sign and \((1.352711,1.056784,.604421)\) for the minus sign. These inequalities follow by multiplying the indicated scalar intervals, with \(r-v<0<r+v\). Thus \(B>.29870975,\ C>.29872074\). The explicit fixed parallel \(z=-.000005495\) guarantees reach \(>.298715245\) and decreases the actual initial diameter by .000010990. It suffices that **\(D_w<2.9871634\)** before this initial parallel shift. The integral windows and the precursor tube remain hypotheses for the changed continuous movie. The coefficients and the diameter improvement use the certified initial sphere, and the time test involves both moments with their signs intact.

### The changed physical field supplies all three strictly positive initial widths

The 54-field movie with 351 accepted constrained steps has identically zero added coefficients at its initial position. In particular the directed initial surface integral bounds above apply to its literal precursor. At the 237 independent saved positions the maximum sampled absolute differences from that initial area and total mean curvature are \(2.694\,10^{-7}\) and \(7.329\,10^{-6}\). Choose initial widths \((11,11,25)10^{-6}\) and initial parallel zero. Solving the five equations then gives the sampled ranges
\[
 .99999995736<d<1.00001289221,\qquad
 -3.891\,10^{-6}<j<1.294\,10^{-8}.
\]
Both horizontal half-widths exceed \(3.7851\,10^{-6}\), and the vertical half-width exceeds \(8.8524\,10^{-6}\). The largest of the five algebraic residuals is below \(1.07\,10^{-14}\) on the retained moment values. All drawn positions obey the original spectral sample \([.99747820,1.00245399]\); transferring the two focal forms through the sampled dilations and parallels bounds the octant metric there by \([.99747819,1.00250095]\) before the strips are attached. With an assumed original radius .298721 the smallest sampled inherited reach is .29872087347. These are finite temporal and spatial samples of this changed family.

For the **same three specified initial widths**, a directed enclosure of the complete physical initial surface gave 5,801 accepted angular/radial boxes and no remainder. Reflection and monotonicity of the Euclidean norm give
\[
 2.98660361645264<D_w<2.98699473967023 .
\]
This meets the preceding strict diameter threshold **2.9871634**. The margin in the diameter remains positive under sufficiently small mirror preparation. Applying the five corrections throughout this particular movie still requires a uniform tube for the actual 54-field precursor and outward-rounded bounds on its two moment changes for all times and all material points. The tabulated peak .99747541 for radius times curvature checks only the sampled local focal forms.

Native run 48978377859, job 150645058214, artifact 16618789416, SHA-256 `5199a836754183e735fa25b1e4134c9dc3fe78ae3f11c9eae984406d5a257769`.

### One specified terminal-volume witness on the whole 610 ppm motion

The [eighteenth-degree physical sphere](./R940-one-polynomial-thick-sphere-motion-with-the-whole-material-and-time-error-below-610-ppm.md) satisfies the three mirror hypotheses throughout time, with initial diameter \(<2.98824\), reach \(\ge .298832\), and terminal exchange of the horizontal axes. On its unmodified initial body the areas of the two enclosed vertical sections satisfy
\[
  A_y=6.58291584862790493\ \mathbin{\pm}\ 10^{-16},\qquad
  A_x=4.32599488191678951\ \mathbin{\pm}\ 10^{-16},
 \qquad A_y-A_x>2.2569209667111 .
\]
Use the same arbitrarily small mirror-equivariant planar and cylindrical preparation on the two exchanged endpoint shapes before inserting any widths. Choose it sufficiently small to retain \(A_y-A_x>2.2569199\), tube .2988315, and the strict diameter allowance below. Insert the single fixed half-width \(w=(0,.00003,0)\) throughout time. The real initial diameter increases by at most .00006 besides the arbitrarily small preparation cost, giving \(D_0<2.988301\) and \(\operatorname{reach}\ge .2988315>D_0/10\). Central representatives of the two opposite \(x\)-axis labels retain their unexpanded \(x\) coordinates. The two actual endpoint intercepts differ by \(>.8971152410730\). Hence the complete corrected movie has at the terminal time
\[
 \delta_{\rm marked}>.3002091D_0,\qquad
 |V_1-V_0|>.00013541519,\qquad
 \delta_E>.0000033028>.0000011052D_0 .
\]
Indeed the volume difference is \(2w_y(A_y-A_x)\) in absolute value. Each endpoint, including its reflected preparation and the single insertion, lies in the ball of radius \(2.988301/2\): the initial and terminal **unexpanded** diameters agree, and the same insertion bound applies to both. The two-sided tube formula bounds each endpoint area by 40.025. For any rigid alignment with Hausdorff error at most .0001 the one-sided parallel-volume formula thus gives \(|V_1-V_0|<41\delta\). Larger errors already exceed the asserted lower bound. The positive-width registration and the regularization proved above give one smooth static glued reference with full-time, whole-surface relative spectral error below **610.001 ppm**. The initial tensor of the original unexpanded sphere and the reference of this single-width candidate are separate.

The same physical computation evaluated the changed initial member of the [54-interval correction](https://github.com/Rogerhu12/math-research-public/commit/a9b28aad71be0e52e2cc4b5683ed147c899a9b34). Its true physical control increment is added after scaling the unperturbed position. The initial intercepts are \(1.35870360325031705\) and \(.46159106293042471\), each within \(10^{-16}\). Here \(A_y=6.58288875985738695\pm10^{-16}\), \(A_x=4.32795507764825392\pm10^{-16}\), and \(A_y-A_x>2.2549336822091\). Its own terminal exchange would give a single-width volume gain above .00013529602 before preparation. Full-motion tube and spectral estimates for the 610 ppm parent do not certify the changed trajectories.

The calculation recovers the two true cubic angular endpoint coefficients from the pinned sparse physical packing, includes every old and new radial knot, evaluates the degree-five positions on each of the 53 resulting intervals by directed Bernstein interpolation, and integrates the degree-at-most-nine product \(4x\,z'\) exactly in that representation. Native run 48979816522, job 150649785419, artifact 16620096832, SHA-256 `a8a6318a8642f35ac92451c015fb0a59a23c1299110c767b4db613d63dfcdfa3`.

### A larger normal radius on the entire calibrated three-arc motion

The same complete calibrated 118-chord movie now satisfies
\[
 \operatorname{reach}(X_t)\ge .298750,\qquad D_0<2.987208792 .
\]
For this increase from .298721, all 59 independent physical chords required a new geometry check. The two pieces cover 192 distinct angular panels apiece before the exact reflection of the remaining movie. Respectively 12,645,487 and 12,819,603 positive leaves, with depths at most ten and nine and resolution at most five, leave no unresolved cell. The total is **25,465,090** accepted leaves.

Take the specified single half-width \(w_y=.000349\). The earlier actual double-width enclosure at .0002 bounds the corresponding single-width initial diameter above by \(2.98720048180105\). The extra .000149 in one width adds at most .000298 in diameter. With sufficiently small symmetric preparation \(D_0<2.987499\) and the new full-time reach is at least .29874995, strictly above \(D_0/10\). The changing \(x\) intercepts and two exchanged vertical sections give at the same terminal time
\[
 \delta_{\rm marked}>.3002672D_0,\qquad
 |\Delta V|>.0015587596,\qquad
 \delta_E>.0000380185>.0000127258D_0.
\]
Indeed \(2(.000349)(2.23318)=.00155875964\). The one-sided volume bound \(41\delta\) follows from the centered endpoint diameter bounds: the terminal unexpanded body is the rotated initial one and this single insertion adds at most .000698 in diameter. Constant-width attachment and regularization give one fixed reference with whole-material, whole-time error below 1622.160 ppm. The 54-field family changes the later surface and requires a separate tube proof.

Native run 48973625184. Job 150629864067, artifact 16618330234, SHA-256 `997d129d84b8b1896b253993cd44e604e5d83fbf162bf1f8af5f8c92db8142a4`. Job 150629864253, artifact 16620410985, SHA-256 `96cb90aef94bff1e7923e28b2bc41a0c06e47d5271ec2c7d75e1642319e8cdc1`.
