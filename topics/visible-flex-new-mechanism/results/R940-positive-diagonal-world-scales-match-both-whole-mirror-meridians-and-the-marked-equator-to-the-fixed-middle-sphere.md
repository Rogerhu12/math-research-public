# Three full marked arcs can be matched while the middle sphere stays fixed

**Proved.** Let a mirror sphere have regular arcs in the \(xz,yz,xy\) planes. Use the full pole-to-waist arc on each vertical mirror and the full first-quadrant waist arc. Assume that neither coordinate derivative on any arc vanishes identically. Prescribe three positive lengths from one fixed reference. The following computable test produces a unique positive diagonal change of the physical sphere, arbitrarily refinable from its original position data, making all three lengths exact.

Write \(D_x=\operatorname{diag}(e^{x_1},e^{x_2},e^{x_3})\). For each arc evaluate \(f_i(x)=\log(\operatorname{len}(D_x\gamma_i)/L_i)\). At zero let \(J=Df(0)\), \(N=\|J^{-1}\|_\infty\), \(y=-J^{-1}f(0)\). If a positive number \(d\) satisfies
\[
 N(\|y\|_\infty+d)^2<d,
\]
then the solution lies in the closed cube of radius \(d\) about \(y\). In the reference pose the solution is zero. Exchanging both horizontal axes exchanges the two horizontal scale parameters when the reference has equal meridians. The construction preserves all three mirrors and the marked arc endpoints as material labels.

## The Jacobian and a quantitative existence test

At a material point of an arc, put \(p_j=(e^{x_j}\gamma_j')^2/|D_x\gamma'|^2\). Give the arc probability measure \(E=|D_x\gamma'|\,ds/\operatorname{len}(D_x\gamma)\). Its row of \(Df\) is \(E(p_j)\). With the stated ordering the rows are
\[
 (a,0,1-a),\qquad(0,b,1-b),\qquad(c,1-c,0)
\]
with \(0<a,b,c<1\). The determinant is \(-a(1-b)(1-c)-(1-a)bc<0\). In any direction \(v\),
\[
 D^2 f_i(x)[v,v]=2E\operatorname{Var}_p(v)+\operatorname{Var}_E(E_pv)
 \le 2\operatorname{Var}_{E,p}(v)\le(\max v-\min v)^2/2 .
\]
The formula follows by differentiating the pointwise log speed and then the log of its integral. Taylor's integral remainder from zero consequently satisfies
\(0\le f_i(x)-f_i(0)-(Jx)_i\le\|x\|_\infty^2\).
Writing this remainder as \(R_i(x)\), the map \(y-J^{-1}R(x)\) sends the given cube strictly inside itself. Brouwer supplies a root. On a fixed vertical scale, each prescribed meridian determines at most one horizontal scale. Both horizontal scales decrease strictly as the vertical scale increases wherever they exist. Their common domain is an interval since a meridian can be solved exactly when its target exceeds the vertical scale times the total vertical variation. The horizontal waist length decreases strictly on that interval. This proves global uniqueness; the quantitative cube already proves existence. The invertible Jacobian gives smooth dependence locally. Vertical bisection with nested horizontal bisection, or validated Newton iteration within the certified neighborhood, evaluates the same root to higher precision.

The result also applies to a smooth full family whenever the input inequalities and labels hold throughout. A uniform cube at each time and uniqueness give a single continuous branch. Three exact lengths leave the shear, the pointwise arc speeds and the interior metric to be determined.

## Transfer of the stated geometric margins

If the old reach is at least \(r\) and \(\|x\|_\infty\le s\), the new reach is at least \(r e^{-3s}\). Indeed the distance of a transformed chord from the transformed tangent plane is at most \(e^s\) times its old value, and its squared length is at least \(e^{-2s}\) times its old squared length. Apply Federer's two-point reach criterion. Initial diameter grows by at most \(e^s\). When both endpoint marked configurations lie in a common origin-centered ball of radius \(B\), their minimax displacement for each rigid sign decreases by at most \(2B(e^s-1)\), by the triangle inequality uniformly over that sign and translations. Against the same middle metric, the two global spectral bounds acquire factors \(e^{-2s}\) and \(e^{2s}\).

For the [five actual embedded spheres](./R940-five-entire-thick-spheres-at-9-6-ppm-by-two-levels-of-physical-position-cubics.md), use their original two dyadic coefficient members and their unchanged center. The quarter relation places the two marked endpoint configurations in the same ball. The three arc lengths, their horizontal derivatives and the cube test use true positions, including the cubic increments on the waist. Along a degree-five physical meridian the local velocity is polynomial. Integrate \(\sqrt{S}\) and \(V_i^2/\sqrt{S}\) for \(S=\sum V_j^2\) by binomial expansion around a positive dyadic midpoint with a bound for the entire geometric tail. On the equator include the original trigonometric tangent and both differentiated cubics. The discarded velocity remainder costs at most its norm for speed and twice its norm for \(V_i^2/|V|\), since this last homogeneous function is globally 2-Lipschitz. The [interval evaluator](../scripts/r940_directed_meridian_and_equatorial_lengths_of_the_five_thick_fixed_middle_spheres.py) implements both integrals.

### Comparison with geodesic registration

On the original five positions, integrate the true geodesic and normal Jacobi equations on 640 triangles up to material latitude \(v=.972\). The fixed central metric is the one used in the 9.6 ppm theorem. The two independent noncentral positions represent the remaining four by quarter exchange. At 1,440 angular panels and 64 radial integration steps per shot, the largest two-sided fan eigenvalue deviations in ppm are \(57.42,75.19\) at the initial position and \(156.05,152.97\) at the intermediate position. Adjusting admissible mesh vertices by at most \(6\cdot10^{-7}\) gives \(57.85,80.62\) and \(161.21,149.90\). The worst side-length error changes from \(3.1970\) to \(3.2131\) ppm at the initial position and from \(2.8587\) to \(2.8011\) ppm at the intermediate position. Endpoint shooting residuals are below \(3.0\cdot10^{-12}\). The maximum side-length-ratio change from 32 to 64 steps is still \(0.8480\) and \(0.7679\) ppm, respectively. These values evaluate the specific fan registration at finite resolution. Directly comparing the original material labels gives the rigorously smaller 9.6 ppm bound over the whole sphere. The [shooting calculation](../scripts/r940_shoot_actual_shared_material_geodesics_and_price_the_fixed_nine_ppm_middle_disk.py) uses the same two physical coefficient members.

## One material registration matches the entire metric on the three mirror circles

Suppose the registered material sphere has the usual three coordinate reflections and the two metrics are induced by equivariant \(C^2\) embeddings. Matching the three lengths above matches the intrinsic lengths of all the corresponding mirror edges by reflection. A single equivariant \(C^2\) orientation-preserving diffeomorphism fixing all six labeled vertices then makes the **full bilinear forms equal at every point of the mirror circles**. In particular, the transverse stretch and shear there are fixed. The same construction applies continuously in a compact parameter family with continuous \(C^2\) embeddings. At an identical reference use the identity.

On each edge take the unique increasing arclength registration fixing both endpoints. Reflection across the endpoint extends it to a \(C^2\) diffeomorphism \(f\) of that complete mirror circle. Use the round unit tangential and normal directions on the material circle. Reflection forces the tangential-normal entries of both metrics to vanish on it. The desired transverse multiplier is
\[
 \lambda(s)=\sqrt{g_{\perp\perp}(s)/G_{\perp\perp}(f(s))}>0 .
\]
Thus the proposed one-jet takes the tangent to \(f'\) times its target tangent and the normal to \(\lambda\) times its target normal. At a vertex each edge's normal is the other edge's tangent, so these proposals coincide. In signed round arclength centered at that vertex the two edge maps are odd and the two transverse multipliers are even. In particular \(f''=\lambda'=0\) there. These facts control the second-order compatibility required to realize the one-jets.

For details, on each oriented great circle interpolate its degree-one lift with the identity by \(f_t=(1-t)\mathrm{id}+t f\), using the lift fixing the labeled vertices. Set \(\lambda_t=1-t+t\lambda\). These paths agree to first order at shared vertices for all \(t\). In round normal-distance coordinates \((s,n)\) on each open edge specify the time-dependent vector field along its target edge by
\[
 V^s_t(f_t(s),0)=\dot f_t(s),\quad V^n_t(f_t(s),0)=0,\qquad
 \partial_n V^s_t=0,\quad
 \partial_n V^n_t(f_t(s),0)=\dot\lambda_t(s)/\lambda_t(s).
\]
Tangential derivatives through order two are obtained from the trace and the mixed derivatives by differentiating these normal derivatives. Choose the two pure normal second derivatives zero in the displayed coordinates. At a crossing, take round normal coordinates centered there. Its two circles are straight axes parametrized by round arclength. The change from edge Fermi coordinates has identity first jet (up to coordinate interchange and signs) and zero second jet at the origin. Since \(V_t=0\) there, the zero second-order compatibility also holds for vector-field components in the common chart. The two one-jets agree, all second derivatives at the origin vanish by the parities, and all specified second derivatives are continuous along each incident edge.

These are \(C^2\) Whitney data on the union of the edges. Along one axis the remainder estimates follow by integrating the continuous specified derivatives. For points on distinct incident axes the sum of their distances to the vertex is at most a fixed multiple of their mutual distance; compare each Taylor jet first to the common vertex jet. A fixed linear Whitney extension in a finite atlas and a partition of unity now give a \(C^2\) field on the sphere. Average under the finite reflection group to preserve equivariance. This construction acts continuously on the indicated jets, also for an additional compact family parameter. The flow exists on the entire compact sphere. On each edge its restriction solves the prescribed scalar flow \(f_t\). Its normal derivative solves the scalar variational equation with coefficient \(\dot\lambda_t/\lambda_t\), hence equals \(\lambda_t\). The time-one diffeomorphism realizes the required jets.

The world image and the marked vertex positions survive this change of material labels. For a finite set of registered poses, or for any such compact continuous family, continuity gives an open positive-width neighborhood of this fixed mirror graph on which the relative metric error is below any prescribed positive tolerance. The width may shrink with tolerance. The interior of each complementary spherical octant still needs its own estimate. The \(9.6\) ppm bound on the original global comparison, or its affine transfer above, describes the registration before this graph adjustment.

### Directed lengths before correction

Run 48957738821 gives the three lengths of the reference, in the order \(xz,yz,xy\), as \(2.2846855862104989\pm6.33\cdot10^{-17}\), the same value on the other mirror by symmetry, and \(1.5822285586253860\pm2.37\cdot10^{-17}\). The interval evaluator used 192-bit ball arithmetic, 720 waist panels and ten angular Taylor coefficients. It used the full 59-span radial union on each meridian. The following entries are \(10^6((L_i/L_{18})^2-1)\); each displayed number is within \(0.000000002\) of the exact value.

| Physical index | First pole meridian | Second pole meridian | Quarter waist |
|---:|---:|---:|---:|
| 0 | −0.190591340 | +0.068004549 | −0.943604965 |
| 9 | −0.040093486 | +0.006179242 | +0.104876893 |
| 18 | 0 | 0 | 0 |

Under a registration carrying each of these complete labeled arcs to its corresponding arc, any upper and lower comparison with \(F_{18}^*e\) must contain the squared length ratio of that arc. This gives a \(0.9436049647\) ppm strict lower bound for the original physical pose 0 on this restricted class of registrations. It leaves \(0.0563950353\) ppm below the one-ppm limit. This particular obstruction disappears after the simultaneous physical changes proved above whenever their input cube closes.

## Five genuinely changed thick spheres with three exactly common arc lengths

**Proved on the actual coefficients.** Apply the cube test to the signed length data above, leaving index 18 fixed. Run 48958321067 produced archive 16610751240 with SHA-256 1a8218e028857e32aad777d80e515d13b4d21d09267064cbd1d084566f9cd796. The following entries are enclosure centers rounded for display; the final column bounds the distance of the exact solution from each displayed center in the maximum norm.

| Index | Horizontal weights on the two meridians and quarter waist | Trial log scales \(x,y,z\), in \(10^{-6}\) | Radius about displayed triple |
|---:|---|---|---:|
| 0 | .49560704, .50286018, .81311078 | .522137795, .252806634, −.324111360 | \(2.294\cdot10^{-12}\) |
| 9 | .46912096, .48269149, .68882593 | −.038487852, −.083319968, .071771908 | \(5.4\cdot10^{-14}\) |

The directed inverse row norms are bounded by \(4.204567\) and \(3.827746\). All five log scales have magnitude below \(5.221401\cdot10^{-7}\). The registered physical positions are the exact unique real roots acting on the original dyadic surfaces. The three whole lengths therefore coincide exactly. Applying the full geometry transfer at these roots gives
\[
 D_0<2.986251560,\qquad \operatorname{reach}F_j>.2986535321,\qquad
 d_{\pm}>.8964344390>.3D_0.
\]
The strict reach exceeds \(D_0/10\) on every one of the five spheres. In the original registration the complete relative tensor error against the unchanged \(F_{18}^*e\) is less than \(10.644291\) ppm. This is a whole-domain upper bound on these new spheres before changing the material graph registration. The latter registration yields exact equality of all three Gram components on the three mirror circles; its global price over the eight open faces remains to be determined.

A small genuine motion can preserve the complete registered graph while changing the unmarked image. On the corrected last sphere select an embedded patch separated in space from the mirror graph and all six marked vertices. Choose a smooth ambient field supported near this patch, with positive integrated outward normal component. Average over the three reflections, using a patch whose orbit stays separated from the graph. The derivative of enclosed volume in its ambient flow is the unchanged positive flux sum, up to the averaging factor. The last sphere has the same volume as the corrected initial one by the quarter exchange. Thus at every sufficiently small positive flow time the image is incongruent to the initial image. Its compact rigid-motion orbit has positive Hausdorff separation at each such fixed time; translations can be confined to a bounded set when computing this distance. The marked positions survive exactly, as do all world jets on the graph. The reach remains larger than \(D_0/10\) by the strict starting margin and the two-point criterion for a \(C^2\)-small ambient deformation. This proves simultaneous marked and unmarked displacement on a final neighborhood. It supplies no intervening path between the five positions at one ppm.

## Two frozen-center inputs after a global positive material correction

**Numerical evidence.** Keep the same physical middle position at index 18. In addition to the original two levels of position cubics, test the [84-angle anchored physical step](../notes/R940-getting-an-entire-closed-motion-in-one-conformal-class-from-the-five-control-disk-data.md#holding-the-middle-of-the-96-ppm-solution-fixed-while-changing-all-four-neighbors), using its first output local-0.npz SHA-256 ef16da5e7262893c9a2a7fd0afd9b6f7f98b64e7df4d9d4ae688233887ef251f. The two existing levels agree entry by entry with the previous world, and the entire central block of the third level vanishes identically. For each input evaluate its own complete mirror meridians and equator, solve its three length equations and pull back by the smooth spherical map \(n\mapsto\operatorname{diag}(e^{-x},e^{-y},1)n/|\operatorname{diag}(e^{-x},e^{-y},1)n|\). The latter exactly cancels the two horizontal physical scale changes at the pole. On the two 84-angle poses the numerical log scale triples in ppm are \((.402211,.227371,-.284919)\) and \((-.071854,-.062683,.049566)\). The maximum evaluated relative arc-length residual is less than \(3\cdot10^{-16}\) across both families. Only the original, two-level input has the directed whole-sphere geometry and three-arc root boxes above.

Compose the spherical map with two-component material cubics on 26 radial and 28 angular spans. The coefficient bound is \(3\cdot10^{-6}\); the actual largest coefficient is below \(1.80\cdot10^{-7}\). Uniform cubic derivative differences give a Lipschitz norm for the displacement in the flat \((v,\phi)\) rectangle bounded by a fixed norm factor times \(2(26+56/\pi)\,3\cdot10^{-6}<.001\). The radial component is odd at the equator, the angular component is odd at the two mirrors, and the fields have a cubic zero at the pole; reflection gives a degree-one positive \(C^2\) map on the whole sphere. Each trial used the actual three Gram components and both spectral signs. The following held-out 211-by-233 resolutions include extra polar latitudes and the mirror boundaries. Entries are lower and upper relative errors in ppm.

| Input and pose | Original labels and image | After world scale and polar map | After the material steps |
|---|---:|---:|---:|
| Two levels, 0 | 7.0210 / 8.1973 | 7.2087 / 8.5147 | 8.6961 / 8.9797 |
| Two levels, 9 | 6.9841 / 6.8925 | 7.0904 / 6.8155 | 7.7084 / 6.9353 |
| Three levels, 0 | 6.3113 / 7.0261 | 6.3165 / 8.0996 | 7.7840 / 8.8124 |
| Three levels, 9 | 7.2980 / 7.3294 | 7.4751 / 7.1857 | 7.2802 / 6.4402 |

The four work fits took 9, 6, 7 and 4 accepted steps. Only the three-level pose 9 reduces both errors on this held-out set relative to the raw input. Working-set minimization alone misses the changed maxima. This computed spline registration preserves the mirror circles as sets; it was free along the circles and differs from the exact full-graph registration proved above. The [full physical and material calculation](../scripts/r940_price_and_change_two_global_positive_material_maps_on_the_five_genuine_fixed_middle_disks.py) and [parameters](../computations/20261212-compare-calibrated-mirrors-on-the-two-fixed-center-families.json) define the two outputs of run 48958980223, archive 16610763169, SHA-256 94f6c3d68ad052f9794bcb9eccbc9021441644f578843d153b74d985eff87a57.

## An entire 118-interval closed-sphere motion with a common marked mirror graph

**Proved.** Start from the [certified 118-chord motion](./R940-a-complete-thick-sphere-motion-on-118-affine-intervals-at-914-ppm.md). Keep its static mixed tensor \(W=.69G_9+(.31/18)\sum_{j=0}^{18}d_jG_j\). For each physical time there is a unique positive diagonal matrix that makes the two marked meridians and the quarter waist have exactly their \(W\)-lengths. It depends continuously on time and analytically on each physical chord. Reflecting the second half in time interchanges its two horizontal scale factors. The resulting closed sphere has
\[
 D_0<2.987208792,\quad \operatorname{reach}F_t>.2985234614,\quad
 d_{\pm}>.8970482977>.3D_0 .
\]
A late time has the two marked bounds and positive unmarked Hausdorff separation simultaneously. The complete mirror graph has exactly the fixed metric \(W\) in the equivariant material registration constructed above, uniformly through all times. In the original registration, after the physical corrections, the whole-sphere, all-time error is less than \(1622.158\) ppm. The exact graph registration has a separate price in the eight open material faces. This first uniform estimate was subsequently sharpened to the required radius in the [complete two-part calculation](#full-normal-tube-of-the-calibrated-motion). The directed calculation gives \(.298922551\) as a sufficient tube radius on the original movie to obtain the required tube on every corrected time. Chord-dependent sufficient radii can be smaller.

### Enclosing the two-parameter computation

On each meridional spatial span the physical velocity is a degree-four polynomial in its local coordinate. On each equatorial spatial panel we use a degree-eleven Taylor polynomial with its twelfth-order velocity remainder enclosed on the whole panel. The time dependence of the physical velocity \(V(u)\) within each of the 118 chords is affine. The nineteen original dyadic controls, rational chord endpoints and cosine cardinal weights are those of the cited input. Form the reference meridian speed as the norm of the concatenation of the nineteen original physical velocities with coefficients equal to the square roots of their metric weights. On the equator every original control has the same material speed, so its \(W\)-speed is exactly that constant. The interval reference lengths are \(2.286170309431882\pm1.22\cdot10^{-16}\) on both meridians and \(1.5932973804618084084\pm2\cdot10^{-20}\) on the quarter waist.

To cover unsampled times, write \(L(u)=\int|V(u)|\), \(\dot V=V(1)-V(0)\), \(V_c\) for the middle control at index 9, and \(\epsilon=.000914\). That control is also an actual time on the old certified motion. The old tensor comparison gives \(|V(u)|\ge\sqrt{(1-\epsilon)/(1+\epsilon)}\,|V_c|\). Integrate a directed upper bound
\[
 0\le L''(u)\le B=\sqrt{\frac{1+\epsilon}{1-\epsilon}}\int\frac{|\dot V|^2}{|V_c|}.
\]
The meridional integrands use the binomial interval method above. For the equator, \(|V_c|\) is constant in the material angle, so direct integration of the squared velocity polynomial and its signed remainder envelope suffices. Cauchy–Schwarz gives \(\int|\dot V|\le\sqrt{B L_c}\), with \(L_c=\int|V_c|\).

On each quarter of a physical time chord, convexity bounds \(L(u)\) above by the maximum endpoint length; its lower bound is the minimum endpoint length minus \(B/(8\cdot4^2)\). For each of the three arcs the derivative of the weight \(w=\int V_i^2/|V|\,/L\) has magnitude at most \(3\sqrt{BL_c}/L\), by the 2-Lipschitz numerator and \(0\le w\le1\). Enclose the two endpoint weights and enlarge by this derivative bound times \(1/8\), the greatest distance to the nearer evaluated endpoint. This encloses the true three Jacobian rows for every time in that subinterval. Compute the entries of \(-J^{-1}f(0)\) by its signed adjugate, retaining the positivity of the two determinant terms. If \(y\) bounds the infinity norm of this vector and \(N\) bounds the inverse norm, \(4Ny<1\) gives a self-mapping cube by taking \(s\) just above \(2y/(1+\sqrt{1-4Ny})\) and enclosing the root coordinatewise by its linear trial plus or minus \(Ns^2\). Every subinterval passed. These bounds use the original 914 ppm theorem to enclose a physical speed in the time remainder.

The largest absolute corrected log scale over the full movie is below .000353630451. On each time cell use its actual interval \(x\) to bound the reach loss \(e^{\max x-2\min x}\), then use only the initial scale box for the changed diameter. The marked half-chord difference is computed directly from the original opposite intercepts times their respective enclosed horizontal scales. The corrected adjacent positive initial-axis intercept changes by more than .0083026341, hence the corrected reversed final chord also has different endpoint intercepts. The original spatial immersion is strict, the diagonal scales are positive, and the physical equator remains the entire zero-height section. On the last chord its intercept function is real analytic: each uncorrected tangent is affine in time, its norm stays uniformly positive, and both the integral and the nondegenerate three-scale root are locally analytic in time. The function is therefore nonconstant in every final neighborhood. The [finite-placement lemma](./R940-three-material-reflections-give-the-exact-marked-optimum-and-allow-a-sign-changing-waist.md#finitely-many-placements-within-an-unmarked-congruence-class) leaves times arbitrarily close to the endpoint with a noncongruent image. Continuity preserves the positive marked margin, which at the terminal pose exceeds .0008856602.

The [whole-time calculation](../scripts/r940_calibrate_the_three_complete_mirror_arcs_on_every_time_of_the_certified_118_chord_motion.py) used the [original controls for this run](https://github.com/Rogerhu12/math-research-public/blob/d4a1ad993b4ea7ebde35031d2212e7757af8c0e9/topics/visible-flex-new-mechanism/computations/20261212-all-time-three-arc-correction-on-the-118-piece-closed-motion.json) with 180-bit balls and 96 angular panels. Run 48960273783 produced archive 16610932007 with SHA-256 71094b26325a609919714232f1d32dcf5f6258e6e84222b7c1aef5b44143c41b. Its per-chord bounds distinguish the calibrated motion from the original 914 ppm movie and from the five separately corrected near-center poses.

## A positive whole-sphere implementation of the three mirror clocks

Use the octant coordinates \(n_i\ge0\) of the round material sphere. On the \(ij\) mirror write \(n_i=\cos a,n_j=\sin a\), and let \(k\) be the missing index. The arclength clock \(f\) and the orthogonal transverse speed ratio \(\lambda\) specify the three logarithms
\[
 S_i=\log(\cos f/\cos a),\qquad S_j=\log(\sin f/\sin a),\qquad S_k=\log\lambda .
\]
At an endpoint use the corresponding one-sided derivative of \(f\). The three edge vectors have mutually consistent vertex values \(V_i\) for the exact lengths, as proved above. Set \(w_i=n_i^2,\ A_{ij}=w_i+w_j,\ a_{ij}=\operatorname{atan2}(|n_j|,|n_i|)\). Define
\[
 L=\sum_iw_iV_i+\sum_{i<j}A_{ij}^3
 [S^{ij}(a_{ij})-\cos^2(a_{ij})V_i-\sin^2(a_{ij})V_j],
 \quad P_i=n_i e^{L_i},\quad n' =P/|P|.
\]
Use zero for the corresponding summand at \(A_{ij}=0\). Clamped even endpoints of the edge cubics give a reflection-equivariant \(C^2\) field. At the opposite vertex the summand has size \(O(A_{ij}^3)\), and its derivatives through order two tend to zero. The adjustment from an adjacent mirror vanishes quadratically in its missing angular coordinate at these mirror traces. On an \(ij\) edge the resulting map sends \(a\) to \(f(a)\). Differentiation in \(n_k\) gives speed \(\lambda\), since the tangent-plane projection leaves the \(k\) direction unchanged and the two nonzero unnormalized components there have squared sum one. This proves the common full one-jet for the exact edge data; a finite cubic interpolation of those data has its own error.

The global positivity check is simple. If a unit tangent \(u\) lies in the kernel of \(d(P/|P|)\), then \(u+\operatorname{diag}(n)dL(u)=cn\). Projecting onto \(n^\perp\) would give \(1\le\|dL\|\). A bound \(<1\), valid also on the continuous interpolation from zero to \(L\), gives a positive diffeomorphism. The implementation bounds each derivative of an edge cubic by its coefficients on the entire span, then sums the contributions of the three edges. This is a finite-coefficient estimate, evaluated in binary64.

On the two actual corrected five-pose inputs, each vector trace used 1,440 cubic spans. The table gives the negative and positive spectral errors in ppm at independent points. The edge check used 8,643 nonvertex sites per independent pose. The full-grid check used 237 by 257 offset samples, together with exact mirrors and additional polar latitudes. The middle stayed fixed; the other two poses in each family follow by reflection.

| frozen family and pose | estimated bound on \(\|dL\|\) | edge errors | full-grid errors |
|---|---:|---:|---:|
| two position corrections, 0 | .001943 | .13475 / .11566 | 96.357 / 104.011 |
| two position corrections, 9 | .002133 | .23747 / .20579 | 99.543 / 101.580 |
| with the 84-angle correction, 0 | .001710 | .13368 / .11450 | 89.235 / 97.782 |
| with the 84-angle correction, 9 | .001807 | .22651 / .19430 | 106.576 / 106.755 |

The full-grid strain rose above the original registration. No proposed clamped \(22\)-by-\(24\) interior update lowered both the training and guard tests. The exact mirror graph has therefore been implemented on the whole sphere, but these cubic maps do not establish the required bound in the eight open faces. The position and image geometry are unaffected by the positive reparametrization. The [implementation](../scripts/r940_rebuild_the_entire_mirror_graph_clock_and_adjust_only_the_open_faces_of_the_calibrated_spheres.py) and its two changed world inputs produced run 48962208024, archive 16611493284, SHA-256 4df6834e59fb42f2bbb921bc7b477ad5c4e628cee629ff390af8cfab3d0ad2be.

### Localizing each clamped mirror-clock band

For each saved vector trace subtract the vertex interpolant on its edge. Interpolate the remainder by even, endpoint-clamped cubics on successively 8, 24, 72 and 240 angular spans. Take the differences of these functions, finishing with the difference to the full 1,440-span trace. Each difference vanishes to first order at both endpoints. In the formula above multiply each difference by
\[
 \chi_{jk}(n_k)=\left(1+\frac{m_j^2n_k^2}{(\pi c/2)^2}\right)^{-1}.
\]
Here \(m_j=0,8,24,72,240\) on the five successive bands. Choose \(c\) separately for tangential vector components and the missing normal component. Each multiplier has value one and zero normal derivative on its own mirror. Thus all previous mirror one-jets survive. The extra gradient cost of a scalar band of amplitude \(A\) is bounded by \(0.65 A m_j/(\pi c/2)\); this follows from the global maximum of \(2|x|/(1+x^2)^2\). The bandwise cubic derivative calculation also includes the exact sine and cosine vertex interpolant.

The best of fifteen width pairs on the 111-by-143 working grid was frozen before evaluating a separate 263-by-281 offset grid with additional mirrors and polar latitudes. The maximum spectral departures of the two actual neighbors on the independent grid were as follows, in ppm.

| family and pose | tangential / normal width multiplier | lower / upper departure | estimated \(\|dL\|\) bound |
|---|---:|---:|---:|
| two position corrections, 0 | .25 / .25 | 12.264 / 16.722 | .003237 |
| two position corrections, 9 | 4 / .5 | 18.132 / 22.999 | .002922 |
| with 84-angle correction, 0 | .25 / .09 | 9.328 / 13.590 | .003335 |
| with 84-angle correction, 9 | 1 / .5 | 14.878 / 13.089 | .002587 |

Localizing the edge-normal fluctuations substantially reduced the full-face cost of imposing the three clocks. Each independent full-face maximum still exceeds the original fixed-label peak. The [evaluator](../scripts/r940_extend_the_clamped_high_frequency_mirror_clocks_only_over_the_distance_of_each_band.py) used the existing saved clocks and their original physical inputs; run 48963292038 produced archive 16611834815 with SHA-256 110b91310b76f95b66e70138c48c6618a0e35d31b42dfcc99f346cadfd914329.

## Fine held-out contacts on the four open-face material changes

The next material layer has cubic zero traces along every mirror, preserves the graph jets and allows two-coordinate changes on a nonuniform grid concentrated near the mirrors. Nine accepted updates on each physical input kept previously selected contacts in the constrained solve. A separate denser offset grid exposed additional peaks. The entries below are the largest lower and upper departures from the same whole middle-sphere metric, in ppm. Each pair compares the preceding frequency-clamped map with the new map on this last grid.

| physical input and pose | preceding map | new map |
|---|---:|---:|
| original, 0 | 12.264 / 16.722 | 29.466 / 18.706 |
| original, 9 | 18.132 / 23.007 | 13.664 / 39.421 |
| center-locked update, 0 | 9.646 / 13.707 | 27.563 / 17.000 |
| center-locked update, 9 | 14.878 / 13.696 | 19.006 / 39.161 |

The largest retained-grid peaks for the new maps were 10.048, 9.507, 9.650 and 10.388 ppm, respectively. All four new maps remain orientation preserving by their clamped coefficients and global derivative bounds (the added spherical derivative is below .002026). These finite prices show why retaining previously known peaks failed to establish a whole-face improvement. The physical images and exact mirror clocks were unchanged. The [source](../scripts/r940_refit_both_open_face_coordinates_with_clamped_nonuniform_knots_and_permanent_real_contacts.py) and run 48964208023 archive 16612891860, SHA-256 4f79e8faa25a0a29d4142805adbac1830979c127636f4aabec3f2e3691fcc9a1, retain all four complete maps and their accepted steps.


## Full normal tube of the calibrated motion

**Proved.** On the physical movie with the positive diagonal correction giving all three exact lengths, every time has
\[
\operatorname{reach}(F_t)\geq .298721,\qquad
D_0\leq2.987208791422,\qquad
.298721-D_0/10>1.20857\cdot10^{-7}.
\]
This gives the required normal tube on the same family that has the late marked displacement above .8970482977 and strictly positive unmarked displacement. In the original material coordinates its uniform error against \(W\) remains below 1622.158 ppm. The mirror-graph registration gives an exact metric on the graph.

For each of the 59 independent time chords, let \(m\) and \(M\) denote the smallest and largest singular values of the actual diagonal correction at a time on that chord. The verified three-arc bounds enclose \(M/m^2\) over the entire chord. Federer’s two-foot inequality transports an original tube of radius \(R\) to a tube of radius at least \(Rm^2/M\). Round each chord’s required original radius \(.298721\sup M/m^2\) strictly upwards to a multiple of \(10^{-9}\). All 59 such radii are below .298925. For each one, enclose the original physical first and second jets, both focal signs and the global flow criteria from the original 118-chord certificate. The reflected second half exchanges the two horizontal scales and preserves the bounds.

The two angular parts of [run 48961483681](https://github.com/Rogerhu12/math-research-public/actions/runs/48961483681) cover the same 59 independent chords. They discharged 12,596,913 and 12,768,476 positive terminal boxes over 192 initial angular panels each, with zero remaining boxes in either part. The archived outputs are 16612837699, SHA-256 ae7fba826a43e3836d6af9e15e6a4c85494a35046602556cdf76baf4450be7fa, and 16615185343, SHA-256 379fdf55210cb6e99caf533c9dacfaf67c8dc9bd8167500e937ada0450595544. The [source](../scripts/r940_cover_the_additional_original_normal_radius_needed_by_each_exactly_calibrated_true_time_segment.py) checks the input and each angular count before accepting a part.
