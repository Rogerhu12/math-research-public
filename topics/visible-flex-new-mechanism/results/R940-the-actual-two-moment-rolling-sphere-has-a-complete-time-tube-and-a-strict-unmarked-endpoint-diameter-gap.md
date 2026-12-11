# A complete rolling sphere with a uniform tube, equal area and total mean curvature, and different endpoint diameters

Use the anisotropic entropy kernels \(K_t\) of the [connected-saddle construction](R940-a-saddle-on-the-axial-support-of-the-rolling-core-joins-two-pi-of-positive-curvature-and-admits-a-two-moment-closure.md). The eroded front has radius \(r_c=.955\), fixed ends \((-5.92,5.18)\) and corner rounding of width .00008. The sphere constraint has center \((.67,0,.91)\) and radius \(3.77+5.4(.86)t\). The mandatory cloud rotates in the developed plane by \(.86(1-t)\). The two distinct ellipsoid semiaxes \(h,y\), with \(h\) used in both horizontal directions, interpolate their logarithms at equally spaced knots:
\[
 (2.6,2.6),(2,.5),(2,.5),(2,.5),(1.5,.12),(.3,.3),(1.5,.12),(1.5,.12),(1.5,.12).
\]
Here \(A_t,M_t\) denote the actual boundary area and integral of outward mean curvature of the *inner kernel*. Put \(E_t=M_t^2-4\pi A_t\) and
\[
 s_t=\sqrt{E_0/E_t},\qquad R_t=1.195+(M_0-s_tM_t)/(4\pi),\qquad L_t=s_t K_t+R_t\mathbb B.
\]

The new movie of the boundaries of \(L_t\) has exactly one area and one signed integral of mean curvature. Every physical phase satisfies
\[
 .74592597<s_t<1.16073125,\qquad 1.00362481<R_t<1.56104722.
\]
The initial diameter is at most **9.93**, so the complete tube has more than **.01062481** of reserve above \(D_0/10\). The final diameter is greater than **9.98190389**. Consequently the Hausdorff separation of the two boundary images after any rigid motion is greater than **.02595194**.

### Whole-body inclusions

Use the 176-bit [anisotropic phase enclosure](../scripts/r940_enclose_the_actual_anisotropic_steiner_controls_on_finite_rolling_phase_intervals.py). In a slab \([a,b]\), every site moves by at most \(5.25(.86)(b-a)/2\) from its midphase position. Each site is evaluated on the true directrix, with lattice error \(<1/3000\). Let \(e\) be the sum of these two errors. On each slab the minimum and maximum of each axis are attained among its endpoints and enclosed control knots. For the inner polytope take midphase lattice cloud sites and points displaced from chosen support winners in the ellipsoid directions \((h^2n_x,y^2n_y,h^2n_z)/|\operatorname{diag}(h,y,h)n|\), using the lower axes. For every new vertex the norm of the lattice displacement in these axes plus \(e/\min(h,y)\) is explicitly tested. Its half square plus \(\sigma\log N\) is below \(1/2-2\nu\). Here \(\sigma=5\,10^{-7}, N<3000,\nu=10^{-6}\). Convexity gives inclusion of the complete inner cloud polytope in the entropy constraint. Outer support requires only midphase rounded cloud support, \(e|n|\), and the support of the maximal ellipsoid. The original core uses the two smooth maxima of the cylinder gauge, sphere quadratic and entropy potential.

The inner sphere vertices lie strictly inside the smallest sphere by .0005. The transverse front has 9,801 sites on the exact smooth part. Its contracted polygon pays more than .0008 in support by an integer facewise inradius test. This covers lattice error and the two smooth-max costs of the gauge. The upper transverse support adds the actual arclength half-gap, lattice error and the corner allowance .0004. For each physical side we intersect the rational planes by the existing [directed polar method](R940-the-true-reverse-roll-area-parameters-separate-total-mean-curvature-and-a-strict-curvature-maximum-rules-out-frozen-refinement.md). The new dual lattice scale is 262144 and the relative support allowance .0001, larger than the dot-product rounding on radius 20. Integer supporting faces, complete edge incidences, and directed face areas and edge angles enclose the actual convex intrinsic volumes. Monotonicity holds independently for area and mean width.

The [continuous cover](../scripts/r940_cover_every_phase_of_the_anisotropic_steiner_movie_by_true_convex_intrinsic_volumes.py) started with 96 equal slabs and bisected seven. Every accepted slab has \(E_t>0\). To retain correlation in the tube bound, write \(s_t M_t=\sqrt{E_0}/\sqrt{1-4\pi A_t/M_t^2}\). The resulting expression for \(R_t\) decreases with \(M_0\), increases with \(A_0\) and decreases with \(A_t/M_t^2\). Its correctly paired endpoints and the direct interval expression give the displayed 103-slab enclosure. For any convex \(K_t\) the boundary of \(s_tK_t+R_t\mathbb B\) has reach at least \(R_t\) by unique projection to the core. Initially \(s_0=1\) and \(R_0=1.195\), so the enclosing initial ball has radius at most \(3.77+1.195=4.965\).

### Unmarked separation

At \(t=1\), the top site of the disk about \((-2,3.125)\) and bottom site of the disk about \((2.05,-3.20)\), each of radius 1.34, have axial difference 9.005. They are actual sites on the front with \(s=-2,2.05\). The transverse curve starts at \(V(-3.88)=(0,.955)\), whose distance from the transverse sphere center is below .672, and its transverse speed is at most one. For these two sites the transverse distance is thus below 2.552 and 6.602 respectively. Adding the axial components in quadrature gives spatial radius below 8.02, inside the true final sphere of radius 8.414. Both sites satisfy the entropy margin since their normalized distance to the cloud vanishes. Hence the unchanged cylindrical gauge is the active side and the two sites belong to \(K_1\).

Independently enclosed endpoint bounds give \(M_0>33.16803941\), \(M_1<38.14647318\), \(s_1>.78841308\). The width of a Minkowski sum is additive, so
\[
 D_1\ge 9.005s_1+2R_1
 =2.39+M_0/(2\pi)+s_1\bigl(9.005-M_1/(2\pi)\bigr)>9.98190389.
\]
For compact sets, the diameter difference is at most twice the Hausdorff distance. This gives the unmarked separation for both rigid-motion components.

The optional new local saddle must be reinstalled on this actual sphere. A small such installation, with the two actual global parameters retuned and strict reserves respected, can preserve the geometry and diameter gap by continuity. The signed material fits 3.379039 and 3.351746 at the clock \((-.30,-.58)\) come from the independent finite 17-phase comparison at this same .24 additional outer offset. The directed hard-foot domains are given in the following section.

[Endpoint and narrow-slab parameters](../computations/20261211-directed-inner-and-outer-anisotropic-steiner-cores.json), [directed endpoint intervals](https://github.com/Rogerhu12/math-research-public/actions/runs/48727214427/artifacts/16493005816), archive SHA-256 4240f0112b5b16dc713f3bb3141f44704f65ab559d2fd5fe0eb0bb5bf387a17b. [Full-cover parameters](../computations/20261211-a-complete-phase-cover-of-the-true-two-moment-rolling-core.json), [complete phase cover](https://github.com/Rogerhu12/math-research-public/actions/runs/48727689053/artifacts/16492179731), archive SHA-256 0678f056cbcc6bfcf0e55d133e11b34e74de38e54152531d82b7c20962cdb63c. [Finite signed material fits for the larger parallels](https://github.com/Rogerhu12/math-research-public/actions/runs/48726843936/artifacts/16491884813), archive SHA-256 a9b250ea7123dee17a1f40af2248946c955862f08414be9596918ccab3f27e50.

### Two registered terminal motions on the true exposed surface

For this same smooth convex family both signs now have strict same-phase material witnesses. Five positive-sign marks and seven negative-sign marks give weighted optimal-alignment distances respectively greater than **3.00446155112** and **3.10399021258**. Both exceed \(.3D_0\le2.979\). The material clock is the single plane rotation \(\Theta(t)=.86(1-t)-.23t\) with longitudinal bias \(-.5t\). The exact material positions and normalized weights are in the [reproducible input](../computations/20261211-enclose-the-actual-two-moment-hard-mark-pairs-and-their-whole-time-addresses.json). They are shared by the continuous exposure and signed endpoint calculations.

To enclose the arclength inverse on one time slab, write the scalar at a prescribed transverse foot \(v\) in either form
\[
 s(v-.955\theta)+R\theta
 =s\left[v-(.955+M_t/(4\pi))\theta\right]+(1.195+M_0/(4\pi))\theta .
\]
Both expressions contain the same true coefficients. Intersect their corner bounds and invert the strictly increasing clock using directed bisection. Its derivative is \(s(1-.955\kappa)+R\kappa>0\). This yields \(v\in[v_l,v_h]\) and corresponding true axial coordinate interval for each mark. The procedure uses the genuine piecewise-arc primitive with its smooth-step position error and a .000021 allowance on the turning angle.

At midphase take the true rounded cloud, and augment it with 716 directional ellipsoid contacts on the lower semiaxes, choosing the support winners in normalized ellipsoid coordinates. The displacement plus cloud drift is tested for every vertex inside the actual dual entropy sublevel at every time of the slab. True integer supporting facets of this inner convex polytope then suffice for the entire address box. For each of eight subintervals of \([v_l,v_h]\), the transverse center curve lies within \((\Delta v)^2/2\) of its endpoint chord: its arclength is at most \(\Delta v\) and its unit tangent turns by at most \(\Delta v\). More explicitly, after interpolation by fraction of segment arclength the chord interpolation error is bounded by segment length times the oscillation of its unit tangent. The product even admits the factor \(1/4\) by pairing tangent integrals from the two sides of the interpolation point. Rounding and the stated sag allowance are both subtracted in every exact integer facet dot product. The axial coordinate endpoint is chosen according to the true facet-normal sign. The same transverse chord test prices the sphere constraint. All **103 of 103** slabs passed for every mark; the printed smallest physical cloud and sphere clearances were about .010927 and .006149. The positivity tests themselves were directed.

The endpoint calculation re-encloses the two smooth kernels using 4,096 directional plus six axial proposals and 12,001 transverse sites. It subdivides the actual \(s_1,M_1,M_0\) parameter boxes into \(16\times3\times3\) cells. For each cell the actual arclength inverse and position balls are enclosed. With centered moment matrix \(C\), the variational bound
\[
 \|C\|_* \le \tfrac12\big(\operatorname{tr}P+\operatorname{tr}(P^{-1} C^T C)\big)
\]
uses a verified positive definite \(P\); if the determinant has the other sign, twice the independently certified least singular value is removed from the admissible signed maximum. Subtracting weighted RMS position radii on both ends gives the two stated lower bounds. Distinct material neighborhoods of the twelve addresses remain exposed by strictness and compactness. On each one the literal rolling coordinate formula has exactly Euclidean Gram for every \(t\). The combined inverse chart on these neighborhoods is a single continuous family of embeddings. Extending its marking by isotopy gives a marking of the whole closed sphere. No metric estimate on the rest of that extension is implied.

All strict physical inequalities persist for sufficiently small insertions of the [genuinely moving associate saddle disk](R940-a-noncongruent-equal-metric-associate-disk-fits-the-thick-two-moment-rolling-sphere-while-preserving-both-signed-Gauss-masses.md). Its support is disjoint from the hard feet; after the true two-moment adjustment the inverse clock and both endpoint fits vary continuously. The nonconvex family therefore has the stated two physical moment invariants, fixed signed Gauss masses, strictly positive unmarked separation, the full tube, and both material displacement inequalities, in addition to the true intrinsic metric on its active associate disk. The entire material complement and fixed-data refinement remain unproved. The arbitrarily small-graft limit cannot supply that last step by compactness and convex rigidity.

[Directed exposure and signed endpoint source](../scripts/r940_enclose_both_signed_hard_motions_and_their_complete_ellipsoidal_phase_addresses.py), [all true endpoint boxes and all time-address decisions](https://github.com/Rogerhu12/math-research-public/actions/runs/48729908351/artifacts/16493073767), archive SHA-256 e497fb43a45f9e8be6e74249ddb4f7d3f828507b1027e41709a182a309a0c0b6. Earlier numerical screening: [narrow equal-parameter chord filter](https://github.com/Rogerhu12/math-research-public/actions/runs/48728696452/artifacts/16493671464), [complete three-dimensional cloud candidates](https://github.com/Rogerhu12/math-research-public/actions/runs/48729419266/artifacts/16494471865).

### A shortcut on this very same closed sphere excludes one ppm

Two of the preceding retained material marks are \(p=(-2.37,2.905)\) and \(q=(3.995,-2.51)\). Their actual terminal chord is greater than **7.4799678772**. On the actual initial surface there is a path joining the same labels of length below **7.3326163069**. Thus for this physical sphere with these hard labels, and every choice of comparison metric, the maximum two-end relative Gram error is greater than **.01989348896**. A re-registration that fixes these two endpoint correspondences leaves the inequality unchanged.

Indeed the convex body \(K_0+1.195\mathbb B\) is contained in the infinite cylinder obtained by adding a 1.195-ball to its entire enclosing transverse cylinder. Both marks belong to the common exposed boundary. Let \(\gamma\) be the original outer unit-speed directrix, \(V=\gamma-.955n\), and \(\theta'=\kappa\). The full parallel cross-section has circumference at most
\[
 P=(5.18+5.92)-.955(\theta(5.18)-\theta(-5.92))
   +|V(5.18)-V(-5.92)|+2\pi(1.195)<15.4746054121 .
\]
Near both cuts the front is straight. Rounding a corner by the prescribed convex interpolation of the two tangent vectors cannot increase this length. The difference of total turning angles is unchanged by the symmetric smoothing of the interior curvature jumps. Write \((\Delta \xi,\Delta\eta)=\operatorname{Rot}_{.86}(q-p)\). On the developed enclosing cylinder, the single opposite winding has length at most \(\sqrt{(P-\Delta\xi)^2+\Delta\eta^2}\). The true circumference exceeds \(\Delta\xi\): the smooth corners lose at most .00032 of arclength in total and the chord and angular errors above are much smaller than the slack of seven length units. Projection to the contained convex body maps this path to its boundary with fixed endpoints and cannot increase length. The terminal lower bound in the [directed pair computation](../scripts/r940_enclose_the_cross_phase_backside_shortcut_between_two_of_the_actual_two_moment_marks.py) uses the actual smooth moment brackets and a \(20\times3\times3\) covering for the arclength inverse. If \(c,L\) denote the chord lower and path upper bounds, a common relative error \(\varepsilon\) would imply \(c/L\le \sqrt{(1+\varepsilon)/(1-\varepsilon)}\).

This obstruction is stable for the [two-moment associate insertions](R940-a-noncongruent-equal-metric-associate-disk-fits-the-thick-two-moment-rolling-sphere-while-preserving-both-signed-Gauss-masses.md) when their global \(C^1\) change and retuning are sufficiently small. For any larger candidate in the same marking, let \(\alpha\) be an upper bound on the fractional increase of the length of this initial material path, and let \(\delta\) bound the terminal chord loss in world length. At one ppm the necessary inequality is
\[
 \delta+\sqrt{(1+10^{-6})/(1-10^{-6})}\,L\alpha
 \ \ge\ c-\sqrt{(1+10^{-6})/(1-10^{-6})}\,L > .14734.
\]
The two signed macroscopic material bounds, image separation, equal moments, and tube certificates above remain valid for their stated objects. A new physical route has to pay this finite change or use different marked placements and metric geometry. This two-label result does not bound the distortion of every unrelated registration.

[Actual marks and outward reference scalar bounds](../computations/20261211-the-literal-two-moment-mark-pair-and-its-initial-projected-return.json), [directed result](https://github.com/Rogerhu12/math-research-public/actions/runs/48731079710/artifacts/16493399401), archive SHA-256 dd3ca33163832f0c08ac9a097ee7645101b6ecc4a7895aa7c9f481bde058a760.


### Opening the two physical returns and checking their shortcuts

Scale all 36 curvature entries, including their smooth transitions, by \(\lambda\). Retain the exact developed arclength and move the actual two cuts to \(-6.35,5.57\). At \(\lambda=.94\) the total turn changes from \(3.28726\) to \(3.09003\), and the gap between the two eroded endpoint positions increases from about \(.00551\) on the old cuts to \(.882\). The three-dimensional cloud, anisotropic entropy cap, sphere clipping, two moments and induced material clock are recomputed. The weights used to test either sign are selected on the new physical placements.

For the sampled convex core with developed transverse perimeter \(P_t\), a pair with flattened coordinates \((\xi_i,\eta_i)\) has a winding comparison of length \(\sqrt{(P_t-|\xi_1-\xi_2|)^2+(\eta_1-\eta_2)^2}\). For each of four physical choices and three terminal clocks, compare this length to the same pair's spatial chord at every other sampled time. The union of the two signed witness supports is used for each comparison. All twelve sets of marks pass this particular screen on 25 phases. The largest chord minus winding length ranges from \(-1.01706\) to \(-.20008\).

The best joint score uses \(\lambda=.955\), common parallel addition \(.19\), and terminal rotation and translation \((-.30,-.58)\). The winding slack is \(.40407\), the two signed fits are \(2.88856,2.86651\), and the conservative initial size budget is \(9.83\). The smaller fit falls \(.08249\) short of \(0.3(9.83)\). The terminal scale and rolling radius are approximately \(.7779741,1.4923617\). At \(\lambda=.94\) and parallel addition \(.15\), the same clock gives winding slack \(.69747\) and fits \(2.85492,2.80284\) at initial size budget \(9.75\).

These finite computations distinguish the cost of physically opening the return from relabeling a frozen closed body. Shorter paths on the true three-dimensional boundary, unsampled phases, and the full common metric require further control. The preceding directed inequalities apply to the earlier closed object.

[Physical coefficients and temporal/material parameters](../computations/20261211-genuinely-longer-opened-rolling-cores-with-the-two-physical-closure-invariants.json), [all twelve computed configurations](https://github.com/Rogerhu12/math-research-public/actions/runs/48731465106/artifacts/16494837618), archive SHA-256 a0a8e607c507c377148e72025a3d128447483aa6b2911bf621be7e0badcc2e74.


### One opened return recovers both material bounds on the finite cover

The next carrier scales all curvature entries by \(.985\), uses the two wider cuts above, and changes the last three ellipsoid knots to \((1.7,.22)\). Its common parallel addition is \(.095\). The actual terminal material rotation and translation are \((-.29,-.76)\). At 25 phases, 984 proposed three-dimensional normals and 3,323 retained material points, the selected four positive and six negative marks give fitted distances \(3.14270355\) and \(3.02236205\). The initial enclosing-ball diameter budget is \(9.64\), with threshold \(2.892\). All sampled backward winding comparisons among the ten marks have slack at least \(.07428826\). The sampled minimum rolling radius is \(1.05\). The terminal moment approximation gives \(s_1=.77247111,\ R_1=1.33422547\).

There are separate finite and continuous questions here. These computations provide the physical inputs and marked measures for this opened return, with a margin of \(.13036\) at the smaller fit. They do not certify the exact Steiner control intervals, exposure between phases, or absence of shorter three-dimensional routes. For an exterior section test, let \(C\) be the true compact convex body, \(p,q\) two exposed material points on its boundary, and \(B\supset C\) a convex polyhedron including the actual supporting planes at \(p,q\). In any plane through the chord cutting the interior of \(B\), the two boundary arcs of \(B\) in this section are exterior to the interior of \(C\). Each projects under nearest-point projection to a path in \(\partial C\) from \(p\) to \(q\). Both arc lengths separately bound the true intrinsic distance from above. A chord lying in one common supporting facet gives the straight path. This test can use both spherical and oblique cloud supports, even when the old cylindrical winding comparison has positive slack.

[New shape, clock and fitted cloud parameters](../computations/20261211-open-return-roll-with-physically-thicker-terminal-clouds-and-smaller-common-offsets.json), [all 24 trials and the two signed measures](https://github.com/Rogerhu12/math-research-public/actions/runs/48732380792/artifacts/16494759583), archive SHA-256 cc1f7790b983ec738a4099c73ef3732925072731bd35c4f3d0013a0f04362b00.


### Finite changes required of the earlier obstructed sphere

Let \(C\) be the earlier true **initial surface** with rolling reach \(R=1.195\). The exposed initial labels \((4.28,.245),(-3.415,-1.275)\) alone have axial difference \(7.695\sin(.86)+1.52\cos(.86)>6.8\), using \(\sin(.86)>.757,\ \cos(.86)>.65\). In any new admissible closed movie whose initial surface \(Y\) lies within Hausdorff distance \(d<R\) of \(C\), its reach is at least \(r=(6.8-2d)/10\) by its own diameter condition.

Let \(h\) be signed distance to \(C\) on \(Y\). Along each unit-speed geodesic of \(Y\), \(|h''|\le A=(R-d)^{-1}+r^{-1}\): the signed distance Hessian has norm at most \((R-d)^{-1}\) on the tube and the normal acceleration of the geodesic has norm at most \(r^{-1}\). For either sign of \(h\) follow the geodesic in the direction of increasing that sign with speed \(|\nabla_Y h|\) in the signed-distance coordinate. Integrating the bound over length \(|\nabla_Y h|/A\) and using \(|h|\le d\) gives \(|\nabla_Y h|^2\le2A(d-|h|)\). Existence of these finite-length geodesics follows from compactness and the continuous geodesic equation; uniqueness is unnecessary.

If \(2Ad<1\), projection to \(C\) is locally invertible on \(Y\). Compactness and simple connectivity of \(C\) give a diffeomorphism. Its inverse expands lengths by at most
\[
 K=\max\left(1+d/R,(1-2Ad)^{-1/2}\right).
\]
Indeed the normal projection to the old tangent space contracts by at most the reciprocal of the normal cosine, and the tangent scale of the distance-\(h\) parallel is at most \(1+|h|/R\). The square of their product is bounded by \((1+x/R)^2/(1-2Ad+2Ax)\) at \(x=|h|\); this quadratic-over-positive-affine function is convex on \([0,d]\), so its maximum is attained at an endpoint.

Use the previous registered initial path bound \(L=7.3326163069\) and terminal chord lower bound \(c=7.4799678772\). If both initial protected labels stay at their original physical points and the terminal chord is at least \(c\), the new admissible movie must have initial Hausdorff displacement **greater than .0084**. Otherwise the projected inverse provides a material path at most \(KL\); one-ppm Gram comparability requires \(c\le\sqrt{(1+\epsilon)/(1-\epsilon)}\,KL\). For \(d=.0084\), \(r=.67832\), the squared margins
\[
 (1-\epsilon)c^2 v-(1+\epsilon)L^2
\]
exceed \(.00468\) for each \(v=1-2Ad,(1+d/R)^{-2}\), by direct substitution of the displayed decimals as rationals.

Even if the two marks also move, some endpoint has **marked** displacement greater than .0068 from the old movie, allowing independent rigid alignments at those endpoints. In fact let \(d=.0068\) bound the full marked displacements. The new terminal chord is at least \(c-2d\). For each changed initial mark, project the straight segment joining it to its original location onto \(C\). The segment stays in the \(d\)-tube and its projected length is at most \(d/(1-d/R)\). The two added segments followed by the original path lift to a path on \(Y\). The preceding squared test with \(c-2d\) and \(L+2d/(1-d/R)\) has margins exceeding \(.02326\) for both choices of \(v\). These are explicit finite lower bounds for a change of physical input around the earlier obstructed sphere, including nonconvex alterations respecting their own required reach.

### Plane sections and material rays on the opened world

The three-dimensional finite section test uses 25 phases and 20 planes through every pair of protected labels. It intersects the transverse cylinder, sphere and ellipsoidal cloud halfspaces before taking the support of the outer polyhedron and adding the normal-parallel radius. On the earlier sphere six of 66 pairs have a positive chord excess. The largest is approximately \(.86724\): the labels \((-4.65,1.005),(4.28,.245)\) have initial chord \(6.97165\) and a section path of length \(6.10442\) at \(t=2/3\). On the opened \(.985\) sphere none of the 45 pairs has positive excess above \(10^{-6}\); equalities occur on one common planar face. This is a finite directional comparison. [Computed pairs and addresses](https://github.com/Rogerhu12/math-research-public/actions/runs/48734384325/artifacts/16494784881), archive SHA-256 a3fe60bec2251108d0725bf4b9e3cffb0e9d4034c161b254d1504d4678eefb76.

The actual normalized entropy kernel, two smooth maxima, outer normal and parallel surface differential were also evaluated at three phases. The ten explicit rolling positions agree with the single implicit world to \(1.82\,10^{-14}\) or better. A material map fitting only their center positions gives sampled deviations \([-.8742,8.050]\) at \(t=.5\), \([-.9707,22.818]\) at \(t=1\), relative to its own initial induced tensor. The raw-to-physical ray Newton inversion leaves respectively 5, 7 and 12 of 58 addresses unresolved across the three phases. Its center constraints impose no material derivative at those centers, whereas the true developed rolling map has a specified full tangent isometry there. These facts identify defects of the particular numerical chart and cannot certify a common metric or exclude another registration. [Three physical ray fields and registered tensors](https://github.com/Rogerhu12/math-research-public/actions/runs/48734385748/artifacts/16495389045), archive SHA-256 b21f0eaf9bda873dd704b24d243c27e1d69ceac3f324b6b83887af4046532dbc.


### The opened sphere passes the continuous tube, image and both marked tests

Retain the exact opened input with all original curvature entries multiplied by \(197/200\), cuts \(-6.35,5.57\), axial ellipsoid axis .22 on the last three knots and rolling addition .095. The transverse eroded curve has nonnegative curvature and positive speed. At its ends the two determinants with the return chord exceed .175. The total front turn is strictly between \(\pi\) and \(2\pi\), and the two positive corner turns complete one revolution. Its smoothed closed plane section is convex. The initial radius is \(R_0=.955+.095=1.05\).

The [directed calculation on this particular surface](../scripts/r940_certify_the_opened_two_moment_roll_with_its_actual_ten_material_labels_and_three_dimensional_diameter_gap.py) uses 192 bits, 14,501 transverse points and 6,500 proposed three-dimensional directions at each endpoint. It bounds the actual initial core area between \(63.74294\) and \(64.07753\) and its mean integral between \(33.96913\) and \(34.02778\). The final corresponding intervals lie in \((76.11528,76.53251)\) and \((39.35318,39.42484)\). As above these are inner and outer polyhedral bounds for the actual smooth kernels. The area and mean integral of each **normalized surface** agree exactly with their initial values by the Steiner equations.

The whole-time calculation starts with 144 intervals, bisects 46 times and covers \([0,1]\) by **190 accepted intervals**, with zero unresolved intervals. On every interval \(R_t>.965001495\). The centered initial ball gives \(D_0\le2(3.77+1.05)=9.64\). Thus
\[
 \operatorname{reach}(\partial L_t)>.965001495>.964\ge D_0/10 .
\]
All ten labels in the [actual parameter file](../computations/20261211-directed-opened-985-roll-and-all-registered-physical-conditions.json) remain in the unchanged exposed face of the true smooth body. The integer face inequalities test the whole ranges of the inverse material clock and the axial positions. The minimum displayed cloud and sphere margins on these intervals were .00743 and .08687. Splitting the correlated endpoint controls in 16 scale and three-by-three moment intervals then gives the signed-movement lower bounds
\[
  3.11370855439,\qquad 2.99303868907,\qquad .3D_0\le 2.892 .
\]
For either sign, its weighted RMS bound is also a lower bound for the maximal displacement over the original ten material points, under every rigid alignment of that sign.

For the unmarked separation use the actual sites \((-2,4.465)\), \((2.05,-4.54)\) in the final raw cloud. At the same transverse positions add respectively \(+.218,-.218\) in the axial direction. The ellipsoid cost is at most \(\tfrac12(.218/.22)^2+\sigma\log N<.499998\), and both sphere constraints are strictly negative. The cylinder remains at its unmodified boundary, so these two shifted sites are in the true raw body. Their axial separation is \(9.441\). The resulting lower bound \(2R_1+9.441s_1\) is evaluated with the common controls in the form
\[
 2R_0+M_0/(2\pi)+s_1(9.441-M_1/(2\pi))>9.9243 .
\]
Hence \(D_1>9.9243\) and \(\delta_E>.14215\) under either orientation. The same-world signed material witnesses and total curvature integrals are independent of this diameter argument.

The different endpoint diameters also preclude an exact common metric on these two fixed convex images by convex-surface rigidity. The sampled three-dimensional return test above addresses one specific finite-error obstruction. A physical change of the complementary surface is still required for frozen refinement, including constructions using nonconvex phases.

[Complete directed phase cover and endpoint computations](https://github.com/Rogerhu12/math-research-public/actions/runs/48735565190/artifacts/16496877305), archive SHA-256 71c7979e1f30bba801481d180228e8719dbf207f5c78402df5680499add6bc70.


### The actual radial geometry and both developed tangents

On the same opened surface the true normal parallel \(sK+R\mathbb B\) admits a single physical ray from the center \(sC\) through each spherical direction \(u\). For difficult rays one can find the last point on that ray by maximizing \(t\) in the four real variables \((y,t)\) subject to the convex inequalities \(F_K(y)\le0,\ |y-C-tu|^2\le(R/s)^2\). At a regular optimum the outward normal is the direction of \(C+tu-y\). The differential in direction coordinates is \(\rho(I-un^\top/(n\cdot u))\), where \(\rho=st\). A logarithmic barrier gives numerical ray recovery including the tightly rounded portions without selecting one Gauss-parameter branch.

At a flat exposed rolling label the two material derivatives are also known. With material angle \(\phi\), transverse unit tangent \(T\) and unrolled axial unit \(e_y\), they are \(\cos\phi\,T+\sin\phi\,e_y\) and \(-\sin\phi\,T+\cos\phi\,e_y\). The next numerical registration fits both physical tangents and the position at each of the ten labels. At all three computed phases the convex return solved all 58 requested radial addresses. The largest relative Gram deviations on the ten labels fell below \(1.2\,10^{-11}\). The interpolated global angle map, however, has sampled signed Jacobians as low as \(-.13933\) and \(-1.78610\) at the two later phases and therefore fails as a material registration. This is an actual sign reversal on that numerical candidate. The physical radial data, spherical radius gradients and Hessians are retained separately from the angle interpolation.

[All three physical ray fields and their angle derivatives](https://github.com/Rogerhu12/math-research-public/actions/runs/48736120444/artifacts/16497525680), archive SHA-256 32276a5e6931cd4e6e614e5ebef459409c5474788dc4e7ab62608b64246af713.


### An orientation-preserving clock and a common physical saddle

For a smooth separated family of marked directions on the sphere, interpolate the velocities at those directions with a smooth tangent vector field and integrate it. For any residual positive tangent isomorphism at the transported marked point, use its polar decomposition and apply the flows of its symmetric logarithm and its rotation generator in a small gnomonic disk, with cutoffs equal to one near its center. Each flow fixes that center and realizes the exponential as its derivative there. Disjoint disks preserve all the other jets. This constructs a positive extension of the positions and both moving tangent vectors. It does not control the metric away from the interpolation data.

On the three physical sections of the opened roll the radial solver recovered all 58 requests per section. The smallest sampled material Jacobians were \(1,.21715668,.08966510\). The largest two-direction Gram error on the ten marked tangent pairs was \(3.33\,10^{-12}\) (the comparison uses first spatial derivatives of the embedding). Away from these points the largest sampled relative eigenvalue errors were \(6.21689\) and \(15.29714\).

A modification of the image is independent of this choice of material extension. In unit-sphere directions \(p\), write the actual position as \(O+\rho(p)p\), and use its spherical derivatives. Then
\[
 G=\rho^2\sigma+d\rho^2,\qquad
 B=(\rho^2\sigma+2d\rho^2-\rho\nabla^2\rho)/\sqrt{\rho^2+|d\rho|^2}.
\]
At a selected common material address choose \(T\) with \(G\)-principal values \(-.10,.23\). In the physical spherical tangent plane take \(A=\sqrt{\rho^2+|d\rho|^2}(B-T)/\rho\), extended by zero in the radial direction. Add
\[
 h(p)=\tfrac12 p^\top A p\,[(p\cdot c-\cos d)/(1-\cos d)]_+^4
\]
to the radius, where \(c\) is the transported address and \(d\) is smaller than its separation from all protected directions. This field is \(C^3\), vanishes with its gradient at \(c\), and changes the Hessian there by \(A\). Thus the new shape has \(K=-.023\) there, with the same position, normal and first fundamental form. If \(s=(1-p\cdot c)/(1-\cos d)\), then \(\sin^2\angle(p,c)\le 2(1-\cos d)s\) and \(\max_{0\le s\le1}s(1-s)^4=256/3125\). Hence \(\|h\|_\infty\le(256/3125)(1-\cos d)\|A\|\). This prescription also works on any compact smooth time interval on which the transported address is separated from the protected ones. Choose a smooth tangent frame along its path and a positive smooth support radius below that separation to preserve the two principal values.

The three numerical physical sections admitted a common address (41) with radius \(d=.58\) and the specified saddle. The bounds on the three radial displacements from this single patch were \(.029302,.030576,.027604\). Nine further actual radial steps supported away from its center and all ten protected addresses reduced the sampled spectral peak from \(15.29714\) to \(15.07629\); the two later cumulative donor coefficient norms were \(.077657,.080075\). On the fitted mesh, the largest absolute principal curvature was \(.964575\). A separate 174-point set per phase had scaled focal maximum \(.873169\) at test radius \(.969861\). The smallest support relative to the chosen radial center was \(1.30180\) across the reported sets. These three sections use numerical moment controls. The continuous two-moment certificate above applies to the convex parent. The deformed object's complete tube, intrinsic spectra and common metric still require their own estimates.

For any such radial perturbation of the certified parent that avoids its marked directions and has endpoint displacement bounds \(a_0,a_1\), its initial diameter is at most \(9.64+2a_0\) and its unmarked endpoint separation is greater than \(.14215-a_0-a_1\). The latter follows by subtracting the two Hausdorff changes before minimizing over rigid motions. These are exact transfer inequalities when the physical perturbations are based on the certified moment controls. The numerical costs above leave approximately \(.00517\) in the second inequality; using computed controls as exact controls would require a separate comparison.

[Three physical sections, spherical flows and finite nonconvex deformations](https://github.com/Rogerhu12/math-research-public/actions/runs/48737279768/artifacts/16498080629), archive SHA-256 8f2d853f3e49ff31001b1d07c24fcca3e2373a9ad4c33c45c228f8a65b3bbf8b.


### Closed-surface eigenvalues of the finite physical deformations

Four outer-polytope and triangular surface refinements provide an unregistered diagnostic on the three finite saddle sections. On each ray from the fixed interior center, the computation solves for its intersection with the normal parallel of the approximating polytope, then adds the actual stored saddle and donor profile on that ray. It assembles the full scalar linear finite-element stiffness and consistent mass matrices. For the finest mesh, with 1,700 core directions and 10,242 surface vertices, the six positive area-scaled eigenvalues were

| Time | \(\lambda_1 A\) | \(\lambda_2 A\) | \(\lambda_3 A\) | \(\lambda_4 A\) | \(\lambda_5 A\) | \(\lambda_6 A\) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 15.3711 | 28.8972 | 37.4037 | 55.2865 | 56.9633 | 76.1909 |
| 1/2 | 15.7538 | 28.4821 | 37.1466 | 52.6570 | 59.5997 | 76.7716 |
| 1 | 14.2620 | 31.7411 | 37.6689 | 52.3592 | 59.4052 | 72.4703 |

At fixed core resolution, the 2,562-vertex values of \(\lambda_2 A\) were 28.9242 and 31.7474 at the endpoints. A material diffeomorphism preserves the continuous spectrum, while changing the physical image can change it. The tabulated polyhedral approximations do not provide validated continuous eigenvalue intervals.

The full shape derivatives of the stiffness, mass and area matrices, and the signed polyhedral Schläfli derivative for total mean curvature, gave radial directions supported away from all ten protected directions and the saddle center. Two linear equality rows preserve the individual area and mean curvature to first order in the shape step. Actual recomputation reduced the six-mode peak logarithmic discrepancies from .04873106 to .04757927 at the half phase and from .09386740 to .09370806 at the terminal phase. The derivative errors in the two independent central differences were below \(1.26\,10^{-11}\). The actual finite changes in area at the full steps were .0018001 and .0021846. Neither the first-order moment equations nor these discrete spectra establish a common metric.

[Four refinements and both accepted spatial shape directions](https://github.com/Rogerhu12/math-research-public/actions/runs/48738659243/artifacts/16497704809), archive SHA-256 00bd97495bbf614581a8ced57cc4bf08c4a29b608a9da53432bf39e21041175a.


### Directed marked and unmarked bounds for the literal finite nonconvex endpoints

Use the binary coefficients from the three-section saddle construction, including the actual stored center of each radial chart. At the initial endpoint that center is approximately \((.9745644302,0,1.2068070141)\), which differs from the center \((.67,0,.91)\) of the containing ball. The terminal physical controls are \(s=.77247111214034958\ldots\) and \(R=1.33422546976180500\ldots\). This endpoint calculation uses those controls themselves.

For each compact perturbation cap \(c,d\) and each true marked unit ray \(v\), an interval evaluation of \(\cos d-c\cdot v\) gives lower bounds .02204078 and .02932335 at the two endpoints. The positive-part tapers therefore vanish in a neighborhood of every marked ray. The cloud and sphere inequalities for all actual marked positions were verified independently at both ends. For the quadratic coefficient, project its symmetric part onto \(\hat c^\perp\) and bound the two eigenvalues by its trace and squared trace. A literal stored center need not have norm exactly one. With \(\eta=|\|c\|-1|/(1-\cos d)\), the taper is at most \([1+\eta-x]_+^4\), \(x=(1-p\cdot\hat c)/(1-\cos d)\). Thus the tangential quadratic contribution is at most
\[
 \frac{256}{3125}(1-\cos d)(1+\eta)^5
 \,\|\Pi A\Pi\|,\qquad \Pi=I-\hat c\hat c^\top .
\]
The omitted normal terms contribute at most \(2\|A\hat c\|(1+\eta)^4\). The full radial displacement bounds are .029301299160 and .107677261940. Every resulting endpoint is still a positive-radius embedded closed sphere: the centered ball of radius \(R\) belongs to its convex parallel parent, and both displacement bounds are strictly smaller than their respective \(R\).

The same raw axial witnesses separated by 9.441 give two points in the terminal parent solid at separation at least \(9.441s+2R\). Changing its radial function by at most \(a_1\) changes every supporting width by at most \(2a_1\). With \(a_0\) the corresponding initial cost, directed arithmetic gives
\[
 D_0<9.698602599,\qquad D_1>9.745996185,\qquad
 \delta_E>.02369679352 .
\]
The two endpoint weighted Procrustes evaluations at the true hard marks give bounds \(3.14266184648\) and \(3.02231964484\), both greater than \(.3D_0\). These inequalities are independent of the positive-flow numerical angle interpolation on the free shell. They apply to the two specified perturbed endpoints. The common metric and the continuous tube through a connecting family are still to be supplied.

For future finite changes it suffices to protect the *two physical radial directions* through the known points of the terminal solid. Their outward extreme points along those rays have opposite signed axial components. An inward cost \(a\) already paid for each such extremum remains valid under any subsequent radial perturbation which vanishes on the two rays. In particular a large inward move elsewhere need not consume additional terminal axial-width budget.

[Directed endpoint position, angular clearance and all displacement bounds](https://github.com/Rogerhu12/math-research-public/actions/runs/48739622621/artifacts/16497958070), archive SHA-256 fc4ceb72d49b1912c629441e915ed48edad6b59096b07b66b6505d0d51093582.


### Finite physical changes with two width directions protected

The two terminal axial witnesses allow free inward deformation over most of the physical shell. The implementation fixes neighborhoods of their two radial rays, the finite saddle center, and all ten marked directions. There are 122 remaining physical radial profiles at the half phase and 119 at the terminal phase. Their values, spherical gradients and Hessians enter the signed focal inequalities. The metric target in this step consists of six complete area-scaled Laplace eigenvalues together with the total area and signed integrated mean curvature of the initial surface approximation.

A first-order linear program at each step uses the full physical derivatives of these eight quantities, sampled lower and upper focal bounds and a lower bound on radial support. Every accepted step is recomputed with the actual new radius on its working mesh. The direct radial limit .35 in this example was a trust choice. The half phase accepted thirteen steps and the terminal phase accepted six. On the half-phase fitting mesh all six logarithmic spectral differences had absolute value below \(2\,10^{-11}\), and the area and mean-curvature logarithmic differences were below \(2\,10^{-11}\). On the independent 2,400-core-direction, 10,242-vertex validation mesh the largest spectral difference was .000660103, down from .04752046; the area and mean-curvature logarithmic differences were \(-.000363072,-.000205827\). The new terminal six-spectrum discrepancy fell from .09390996 to .04345739 on that independent mesh. Its area and integrated mean-curvature logarithmic differences were \(+.00553149,+.00076572\).

The largest radial changes on the independent mesh were .35041 and .35170. The working limit therefore must not serve as a uniform displacement bound. The old saddle sections and their certified marked and unmarked inequalities, these numerical world changes, and any subsequent tube proof refer to their respective physical fields. Small errors in these eight intrinsic and extrinsic integrals do not give a pointwise common metric.

[Full physical controls for both sections, accepted steps, and independent mesh recomputation](https://github.com/Rogerhu12/math-research-public/actions/runs/48740043053/artifacts/16497873566), archive SHA-256 539ebc0a4d0cbc469c1cab4ba5b2391de45bc264d3eed786f1abf41e2ec8f19c.


### Two actual solid rays certify the complete terminal width after the spectral steps

Fix the previous two raw axial sites and add signed radial ball shifts \(\pm R e_y\) after scaling. For such a point \(P_\pm\) inside the convex parent define its actual radial direction \(v_\pm=(P_\pm-C)/|P_\pm-C|\), with \(C\) the stored physical ray center. The extreme points on these two rays are at least as far apart axially as \(P_+,P_-\), because \(v_{+,y}>0>v_{-,y}\). If \(b\) is the entire saved nonconvex radial perturbation, their new axial separation is at least
\[
 9.441 s+2R+b(v_+)v_{+,y}-b(v_-)v_{-,y}.
\]
The exact evaluation includes the first saddle, all of its donors, the small spectral update and the subsequent six real terminal steps. The final term lies in \([.00002469,.00002474]\). All extra caps have positive dot-product clearance greater than .0194448 from all ten true marked directions.

For the positive-radius condition, interval halfspaces and the containing sphere check that the actual chart center lies inside the raw kernel at both endpoints. The center of the physical chart and the center of the constraining sphere are distinct. The parent radial function is at least \(R\). On each normalized face of the cube, bound the square of every parameter in its signed rational interval before taking any square root. Every taper input must have finite bounds before taking its positive part. Across 618 boxes of maximum depth six, the total additional spectral perturbation is greater than \(-1.126101\) everywhere. Subtracting also the earlier .107678 cost still gives a true terminal radius greater than .1004. This full-sphere positivity establishes an embedded terminal radial graph. An earlier chart-box calculation that could discard a nonfinite taper input does not supply this bound.

Combining the directed two-ray inequality with the new initial radius bound and the true endpoint marks gives
\[
 D_0<9.698602599,\quad D_1>9.9613753,\quad
 \delta_E>.13138640,\quad
 d_+>3.14266184648,\quad d_->3.02231964484 ,
\]
where \(d_\pm\) are the worst marked motions after alignment of each determinant sign. This time the inequalities apply to the spectrally updated endpoints themselves. The full upper and lower focal bounds of the altered shell and the common metric over time remain independent conditions.

[Full-sphere positivity, evaluated true width rays and both hard signed bounds](https://github.com/Rogerhu12/math-research-public/actions/runs/48740991649/artifacts/16498079278), archive SHA-256 40c5827d96bfd84e8b436d65a4b9ee4941aa95938cf2ddccda319e4f2f013dc7.

## Additional true smooth normal addresses

On the same three physical sections, the saved entropy kernel, exact parallel offset and every accepted radial field were evaluated at an independent set of normal addresses. At a raw physical point the kernel shape operator is transformed under scaling and the parallel offset by `k -> k/(s+Rk)`. Its spherical radius gradient and Hessian are recovered before differentiating the added physical fields. Each section uses 326 prescribed normals and 642 additional near-uniform intended directions. The directions with the largest displacement from these targets and the largest signed focal ratios were also inverted on the actual surfaces. All 70, 71 and 72 difficult addresses respectively returned a physical point.

| Time | True smooth addresses | Maximum of .969861 times absolute principal curvature | Addresses over 1 | Minimum measured support |
|---|---:|---:|---:|---:|
| 0 | 1038 | 1.442662 | 14 | 1.301807 |
| 1/2 | 1039 | 1.454125 | 23 | 1.258444 |
| 1 | 1040 | 1.155651 | 10 | 1.437707 |

The maximum addresses are respectively ((.606825,.237086,.758652)), ((.500060,.308827,.809053)) and ((.783452,.346153,.516122)) in the original spherical ray coordinates. These new physical evaluations invalidate using the earlier smaller sampled focal maximum to certify these nonconvex shapes. The true analytic endpoint diameter and marked-displacement inequalities retain their original scope. The normal evaluations use floating point root solves. Their largest reported position residual was below (1.43\,10^{-8}).

[Three true spherical-jet banks with both signed principal curvatures](https://github.com/Rogerhu12/math-research-public/actions/runs/48741330541/artifacts/16499494603). The ZIP SHA-256 is `0a5cc3713a84006e3b02539f82faad2e9d865ba6b6f156ce7756a1e5354ea4ff`.

## Free area-centered registrations of these same three physical spheres

On each triangulated world, one cotangent stiffness factorization gives eight real Green dipole fields. They use four separated faces and the two directions in each face. Each complex field is normalized by three common anchor values. The four spherical images are blended with weights proportional to the cubed distance in dot product from the respective pole direction. A conformal automorphism then centers the physical area barycenter. This procedure supplies trial registrations of the three worlds with all ten original material correspondences released.

Three refinements gave 1,300, 5,140 and 20,500 faces per sphere. Each of the nine charts had positive numerical orientation on every face and total signed solid angle (4\pi) to floating point. On the finest mesh the 99th percentile of the variance between independently normalized charts was below .000551 at all three times. For each trial rotation the positions and their two material derivatives were recovered in the actual containing triangles by homogeneous barycentric inversion. Both signs of orthogonal alignment were tested using separately optimized nonnegative measures.

At the finest resolution the identity rotation gave maximum absolute log relative eigenvalue .616218 at the half phase and .609736 at the terminal phase. The two terminal material-fit lower bounds were .482798 and 2.81313. A second rotation gave terminal displacement bounds 3.60590 and 4.50917, with maximum absolute logarithmic metric error 2.62513. Thus the rotation giving the smaller measured distortion fails the requested pair of material displacements, whereas the alternative still needs a substantial physical or material correction. These are tests on the triangulated approximations. They do not transfer the earlier ten-label displacement proof to new correspondences.

[The nine sphere charts and paired physical positions with the actual witness weights](https://github.com/Rogerhu12/math-research-public/actions/runs/48744703378/artifacts/16500322327). ZIP SHA-256 `128abf8c8e08140801d5d2a604da9588a2fe9d34ce44d1775dd5e2f791cad1be`.

## Physical repair at the independently recovered addresses

The three previous smooth sections were changed in physical space at the measured high-curvature locations. At a center (c), use scalar radial changes given by the fourth power of a truncated affine function of (p\cdot c), multiplied by a constant or one of the three tangential quadratic forms in (p). The changes have continuous derivatives through order three across each support boundary. The actual radius, spherical gradient and spherical Hessian enter both principal-curvature inequalities. Compact supports avoid the ten marked neighborhoods, the common material saddle center and the two terminal axial width rays. For each step both curvatures were reevaluated on every smooth address saved at that time.

| Time | Physical addresses | Accepted steps | Previous sampled focal maximum | New sampled maximum | Remaining addresses above 1 |
|---|---:|---:|---:|---:|---:|
| 0 | 1270 | 3 | 1.442662 | .9997450 | 0 |
| 1/2 | 1271 | 1 | 1.454125 | 1.208132 | 19 |
| 1 | 1272 | 1 | 1.155651 | .9966824 | 0 |

The radius used in this table is .969861. The upper bounds on the sums of the individual radial displacements were approximately .075, .075 and .0119993. The maximum permitted tube radius must be calculated from the changed initial sphere's own diameter. A bound obtained only by adding twice .075 to its previous diameter upper estimate gives a required working radius below .985. It does not justify using .969861 as the final verification radius. The midpoint section still fails even the lower working test. The three reported minima of Gauss curvature are −.17522, −.36408 and −.30680.

Here is a sharper complete-sphere displacement budget for further physical corrections. For an exactly unit center (c), tangential symmetric (A) with (Ac=0), cap radius (d), (a=1-\cos d), and (x=(1-(1-p\cdot c)/a)_+),
\[
  \left|x^4\,p^TAp/2\right|
  \leq \lVert A\rVert a\,x^4(1-x)
  \leq \frac{256}{3125}\,\lVert A\rVert a .
\]
The first inequality uses (1-(p\cdot c)^2\le 2a(1-x)) on the support. The second maximizes at (x=4/5). For numerical centers and quadratic coefficients one must also pay their unit-length and tangency defects. This budget allows the signed contributions of a previously accepted coefficient and its new correction to cancel at the coefficient level.

[Three complete physical correction fields and the retained physical focal tests](https://github.com/Rogerhu12/math-research-public/actions/runs/48746254549/artifacts/16500299112). ZIP SHA-256 `f5727992565e08fdd3bf04e71a46914c86ce89df4eb0f4b42d747244e302d3f1`.

## A larger physical test radius after changing the initial sphere

Continue from the saved first repairs. The accumulated quadratic coefficients may change sign and the midpoint can spend additional physical displacement. All active cap radii still have positive guard distance from the ten fixed positions, the saddle center and the terminal axial witnesses. The optimizer uses the earlier tangential-quadratic maximum, previously used for the original saddle, to budget the full coefficient sum.

Using the larger physical radius **.988**, the initial, midpoint and terminal sections respectively accepted one, two and one further steps. The new maximum focal ratios on their 1270, 1271 and 1272 true physical addresses were **.99613830, .99600005 and .99604734**. The measured minimum supports were 1.301807, 1.258444 and 1.437707. The lowest observed Gauss curvatures were −.1741334, −.3148222 and −.3068011. The summed absolute radial budgets were .05242420, .06842493 and .01067501. All of the previously detected focal violations are removed at the larger radius. A proof between physical addresses and a continuous-time tube still require control of the whole surface.

This step changes the initial world, so earlier strict diameter and marked inequalities must be applied with new directed displacement and support bounds. The new angular registrations in the next calculation use this repaired three-section geometry and measure both marked motions again.

[Complete accumulated physical fields and every retained normal address](https://github.com/Rogerhu12/math-research-public/actions/runs/48746749164/artifacts/16502036046). ZIP SHA-256 `d6697cbe7f7ec3d40b7423657ca9cc4f7e0b3fb7c4e97451399e12545cacbd0c`.

## Simultaneous physical changes and positive material maps after curvature repair

Use the three repaired physical sections with the four-dipole area-centered sphere charts. The initial world stays at the repaired physical shape. For the later sections use new compact radial functions, with disjoint support from all ten old marked rays, the saddle center and the protected terminal width rays. The material registration is now allowed to move the original ten material labels. An angular update on the unit sphere uses a sum of tangent fields with compact scalar factors. Each small projected Euler increment is divided until its derivative norm is below .19. Its value is uniformly less than .19 as well. The straight homotopy before normalization has positive radial Jacobian: the error from the unperturbed oriented area vector is at most twice .19 plus .19 squared, with a further contribution at most .19 times this error from the radial dot product. Each normalized increment is thus a global degree-one diffeomorphism. These positive increments are composed with the initial triangulated charts.

A search through 255 rotations and the identity compared actual material pairs for both determinant signs. At each subsequent step the solver differentiates the physical triangular positions and both material derivatives, the two signed Procrustes costs, and both principal curvatures at the retained smooth physical addresses. In the terminal derivative check the largest error among the two directional eigenvalue derivatives was below 0.00000000471. The errors in the two signed displacement derivatives were below 0.000000000066.

| Time | Accepted physical and material steps | Initial and final working log spectral peaks | Independent log spectral peak | Two independent displacement lower bounds |
|---|---:|---:|---:|---:|
| 1/2 | 6 | .616218 to .278380 | .367638 | .354385, 2.65631 |
| 1 | 14 | 2.637481 to 1.300282 | 1.391631 | 3.759084, 4.519159 |

Here the comparison uses every component of the metric induced by the same repaired initial position. The working and independent material grids contain 642 and 2,562 sites. At the terminal step the retained true smooth curvature test with radius .985 had maximum .993023. The displayed new material displacements are computed in the piecewise planar approximations. A strict corresponding smooth-surface statement requires enclosing the radial positions of the newly chosen marks. The positive chart corrections alone do not make the initial triangulated map a certified smooth registration. The remainders remain far above one part per million.

[The actual physical and angular coefficients, registered pairs and both witness measures](https://github.com/Rogerhu12/math-research-public/actions/runs/48747322897/artifacts/16502600605). ZIP SHA-256 `90de6ee3e8c0419e0693180970cd2bc02a68df6297c31fee027e2abe98ae467c`.

## The newly registered marked motions on the actual smooth endpoints

Choose the twelve material samples in the union of the supports of the two new signed measures. For each sample and each endpoint, take the direction from the actual physical chart center to its registered triangular position. Evaluate the original smooth nonconvex surface on this exact direction. This specifies new material pairs on the smooth endpoints. The minimum of the pairwise chord distances among their unit directions exceeds .0623 initially and .0475 terminally, so there is a smooth sphere registration of these labels. For instance, transport one labeled ray at a time along an arc disjoint from the other finitely many rays with a supported smooth vector field; temporary unused destinations avoid collisions. This argument specifies endpoint material correspondence and gives no small metric error for the extension.

For the rounded inner world \(sK+R\mathbb B\), the certificate reconstructs inner and outer polyhedra for the true convex kernel \(K\). A numerically proposed point \(y\) is contracted toward a certified interior center until it satisfies every exact inner halfspace. Intersection of the chosen ray with the ball \(B(sy,R)\) gives a lower radial bound. Nonnegative weights on actual outer halfspaces produce another valid support halfspace; adding \(R\) times its normal length gives an upper bound on the same ray of the rounded world. The radius interval then receives the actual saddle, spectral, curvature-repair and joint physical corrections. The largest initial and terminal radial interval widths were below .095 and .113 respectively. Interval signed Procrustes costs use both the true point boxes and translation minimization.

The signed endpoint lower bounds for these twelve new labels are **3.7558596555** and **4.5054843771**. The changed initial diameter is strictly below **9.823889821**, so its required displacement is below **2.947166947**. The terminal diameter exceeds **9.9613753**. Both of its solid axial rays have positive clearance greater than .0581977 from all new width-sensitive caps. Therefore the unmarked endpoint Hausdorff separation after any rigid motion exceeds **.0687427397**.

A directed whole-sphere bound for the initial curvature repair is .062643611, and for its terminal counterpart .012795319. These conservative bounds include the round-off in tangency and the unit lengths of the saved physical directions. The true terminal radius remains greater than .08760468 after every additional joint physical term. The smooth endpoints are consequently embedded radial graphs. The radius .985 used in the sampled geometry tests exceeds one tenth of the new certified initial diameter. The estimates here do not establish the full tube, a positive near-isometric global material correspondence, or the same inequalities between intermediate times.

[True per-mark radius certificates, both signed costs and the unmarked diameter gap](https://github.com/Rogerhu12/math-research-public/actions/runs/48748539150/artifacts/16502900070). ZIP SHA-256 `6073fd982c164a85e6191db657bcb0c44e49dfd7158d23f678a66f1d1a90f9ec`.
