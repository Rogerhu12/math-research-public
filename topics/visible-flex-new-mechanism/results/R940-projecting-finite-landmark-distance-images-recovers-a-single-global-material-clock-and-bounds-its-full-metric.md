# A finite distance-coordinate image determines a smooth registration and controls its complete metric

Let \(S_0,S_t\) be smooth closed Riemannian two-spheres. A physical realization may have arbitrary changes of sign of Gauss curvature. For each of finitely many actual marks \(a_{tj}\) define
\[
 \Psi_t(x)_j=\chi(d_t(x,a_{tj})).
\]
Use the same nonnegative smooth cutoff for corresponding marks. Make it a positive multiple of \(s^2\) near zero, strictly increasing until a plateau, and constant strictly before the normal injectivity radius of every selected mark. On a closed subannulus of the strictly increasing region take \(\chi'=1\). This gives smooth *global* coordinates even at the source and the cut locus. Different marks may have different cutoffs fixed over time.

Assume that \(\Psi_t\) embeds each sphere in Euclidean coordinate space. Write \(\Sigma_t=\Psi_t(S_t)\), \(\tau_t=\operatorname{reach}(\Sigma_t)>0\), and \(\delta=d_H(\Sigma_0,\Sigma_t)<\tau_t\). These reaches concern the distance-coordinate images; the reaches of the physical spheres are separate quantities. For \(x\in\Sigma_0\), let \(y\) be its closest point on \(\Sigma_t\), and set \(s=\sup\|P_{N_y\Sigma_t}|_{T_x\Sigma_0}\|\). When \(s<1\) one material map covers the whole surface:
\[
                     F_t=\Psi_t^{-1}\pi_{\Sigma_t}\Psi_0 .
\]
Indeed nearest projection has differential \((I-S_{x-y})^{-1}P_{T_y\Sigma_t}\), where \(\|S_{x-y}\|\le\delta/\tau_t\). The restricted differential has rank two. The map is a covering by compactness, and a connected covering of \(S^2\) is one sheet. For smooth input families with uniform strict bounds this gives \(F_0=\mathrm{id}\) and a family continuous in \(C^2\). It suffices that the coordinate embeddings depend continuously in \(C^3\) on time. One may obtain the tangent-angle bound directly, or use the signature-space estimate
\[
 s\ \le\ \inf_{\ell>0}
 \left[\frac{\ell}{2\tau_0}+\frac{(\ell+2\delta)^2/(2\tau_t)+2\delta}{\ell}\right].
\]
For the latter, take the unit-speed geodesic of \(\Sigma_0\) leaving \(x\) in any unit tangent direction \(v\). Its endpoint differs from \(x+\ell v\) by at most \(\ell^2/(2\tau_0)\). Its projection \(z\) on \(\Sigma_t\) satisfies \(|z-y|\le\ell+2\delta\) and \(\|P_{N_y}(z-y)\|\le |z-y|^2/(2\tau_t)\). Division by \(\ell\) gives the estimate in every normal direction.

At each material point \(p\), choose three coordinates on which \(\chi'=1\) at both corresponding sites. A strict interior margin in coordinate value greater than \(\delta\) on the source annulus suffices. In a \(g_0\)-orthonormal cotangent frame let \(u_j=d\Psi_{0,j}\) and \(v_j=d(\Psi_{t,j}\circ F_t)\) for these three indices. Thus \(|u_j|=1\), and, for \(B=(F_t^*g_t)^{-1}\), one has \(v_j^\top Bv_j=1\) by the distance eikonal equation. The actual differences satisfy
\[
 |v_j-u_j|\le e,\qquad
 e=\sup\|d\Psi_0\|_{g_0}\,[s+\delta/(\tau_t-\delta)] .
\]
This follows from the projection differential and \(\|P_{T_y}-I\|_{T_x}\le s\). A certified direct derivative estimate can replace \(e\). Form the three-row matrix with row \((v_{j1}^2,\sqrt2\,v_{j1}v_{j2},v_{j2}^2)\), and let \(a>0\) be a uniform lower bound on its smallest singular value over the chosen triples. The right hand side of the resulting linear system for \(B-I\) has entries \(1-|v_j|^2\) of magnitude at most \(2e+e^2\). With \(D=\sqrt3(2e+e^2)/a<1\),
\[
 \|B-I\|_{\rm op}\le\|B-I\|_F\le D,\qquad
 \|(F_t^*g_t)-I\|_{\rm op}\le D/(1-D).
\]
All matrices in the last inequality are written in the reference unit frame. This supplies a uniform relative spectral bound on one fixed material sphere and an explicit map realizing it. A three-row bound can be checked using just the reference coordinates: if their smallest singular value is \(a_0\), the perturbed row matrices differ in Frobenius norm by at most \(\sqrt3(2e+e^2)\), so \(a\ge a_0-\sqrt3(2e+e^2)\). Both signs of \(K\), the time interval and all overlap regions are included.

At \(\delta=0\) the nearest projection is the identity on the common coordinate image. Three distinct distance-gradient lines give \(a_0>0\) locally because their symmetric squares span all symmetric two-tensors in dimension two. Thus equality of the complete coordinate images gives an exact material isometry. Such finite coordinates are available on any one compact smooth sphere. At each point choose three sources a common small normal distance away in directions separated by \(120^\circ\), ensure the unit-slope annuli contain the point, and retain a finite cover of the resulting regular neighborhoods. Two of the three functions already supply local injective coordinates. A Lebesgue number supplies a uniform separation scale for this local claim. Add a sufficiently fine finite spatial net of further source functions, positive off their source and constant past a radius smaller than that separation scale. These functions distinguish all remaining widely separated pairs. Compactness then gives a global embedding. To apply the quantitative result to a prescribed family, the same corresponding marks must serve all its positions and the image bounds must actually be verified.

At positive \(\delta\), the terminal image of material mark \(a_{0j}\) is within true intrinsic distance \(\chi^{-1}(\delta)\) of its prescribed terminal position when \(\delta\) is below the plateau. This follows by evaluating its own coordinate, zero at the initial mark. Euclidean displacement is bounded by the same quantity on an isometrically immersed sphere. Thus an already paid strict marked-motion margin may pay this error, with no pointwise modification of the clock. The reparametrization preserves the physical image, its tube, and separation modulo rigid motions. A finite shortest-path cloud using a few marks provides a numerical test of part of the coordinate image. Certification of the cutoffs, the complete images and tangent bounds is needed for the stated uniform conclusion.


## Smooth numerical potentials suffice when their actual first derivatives are checked

The projection uses the coordinate fields and their derivatives. They may instead be arbitrary smooth potentials on the actual surfaces. Keep the embedding and projection checks. At every material point, suppose three selected potentials have squared intrinsic gradient norms in \([1-k,1+k]\) at both sites. With the same derivative error \(e\), the three right hand sides now equal \(|d\psi_{tj}|_{g_t}^2-|v_j|^2\). Each has magnitude at most
\[
                   2k+2\sqrt{1+k}\,e+e^2 .
\]
Replacing \(2e+e^2\) by this quantity in the three-row estimate proves the uniform metric bound. More accurately, the three actual squared speeds on the target may be used separately, with no unit-speed assumption on any potential. Thus a smooth fit to finite distances can be tested using the true derivatives on the surfaces without a claim that the fitted values solve an eikonal boundary problem. Adding a small fixed multiple of the three raw material-sphere coordinates makes a smooth coordinate embedding injective and immersive; the added coordinates enter the nearest-projection bounds.

For an actual local computation of \(F_t\), in target chart coordinates solve
\[
  D\Psi_t(y)^\top(\Psi_t(y)-\Psi_0(x))=0,\quad
  A_{ab}=\partial_a\Psi_t\cdot\partial_b\Psi_t+
                   (\Psi_t-\Psi_0)\cdot\partial_{ab}\Psi_t .
\]
When the nearest branch and \(A>0\) are verified, implicit differentiation gives
\(DF_t=A^{-1}D\Psi_t(y)^\top D\Psi_0(x)\). A single smooth section satisfying these equations throughout the sphere, continued from the initial identity with everywhere nonsingular derivative, also gives a diffeomorphism by compact covering, even without a nearest-branch selection theorem. Its physical Gram follows directly from this derivative. This gives a second way to price the map on true surfaces before invoking a whole-image Hausdorff bound.


## Transport in continuous time uses only an immersion of the coordinate fields

Suppose now that \(t\mapsto\Psi_t\) is smooth and each coordinate map is an immersion. The maps may have coincident image points on different local sheets. At a point of the original parameter sphere put
\[
 W_t=-(D\Psi_t^\top D\Psi_t)^{-1}D\Psi_t^\top\partial_t\Psi_t,\qquad
 \nu_t=\partial_t\Psi_t+D\Psi_tW_t .
\]
The first expression is intrinsic: it describes the unique tangent vector whose image is the negative tangential projection of \(\partial_t\Psi_t\). Thus \(W_t\) is a global smooth time-dependent vector field and its flow \(\phi_t\) starting at the identity is a diffeomorphism for every \(t\) by compactness. The coordinate family in the new registration \(Y_t=\Psi_t\circ\phi_t\) satisfies \(\partial_tY_t=\nu_t\circ\phi_t\). If
\[
                |d\nu_t(v)|\le h(t)|d\Psi_t(v)|
\]
for every tangent vector, differentiating along the initial material sphere and applying Gronwall gives
\[
 \|dY_t-d\Psi_0\|_{g_0}
 \le\|d\Psi_0\|_{g_0}\left(\exp\int_0^t h(s)\,ds-1\right).
\]
Here the norms can be taken at each fixed initial site. Indeed the integral for the derivative difference is bounded by \(\int h(s)\|dY_s\|\,ds\). The corresponding value difference is at most \(\int_0^t\sup|\nu_s|\,ds\). These quantities take the places of \(e\) and \(\delta\) in the three-row metric estimate and the marked-displacement allowance. If the coordinate normal velocity vanishes everywhere, this construction keeps all fields exactly fixed along material trajectories. The conclusion again requires three independently oriented regular distance gradients, or the stated true squared-speed check for general fields, to recover the physical metric. This pathwise procedure avoids estimating the reach of the higher-dimensional coordinate images and has no nearest-point branch to choose.


## Nine positive maps on the fourth physical sphere

Starting from the [twice changed fourth-layer sphere](./R940-projecting-a-winding-triangle-sphere-gives-continuous-intrinsic-distance-calibrations-and-diameter-bounds-after-physical-changes.md#moving-all-six-material-directions-and-both-physical-spheres), the positive space-time clock first joins the identity to the projective interpolation of the three marked angular sites. It then composes nine maps \(p\mapsto(p+tW_j(p))/|p+tW_j(p)|\). Each \(W_j\) is a linear combination of angular Gaussians, with a three-by-three cardinal correction making it vanish at the prescribed terminal sites. If \(\sup|W_j|\le a<1\) and \(\sup|dW_j|\le b<\sqrt{1-a^2}\), every interpolated map has positive differential. Indeed the angle between \(p\) and the normalized image has cosine at least \(\sqrt{1-a^2}\); the projected identity differential loses at most this angle and the additional projected derivative costs at most \(b\). Degree one then gives a global diffeomorphism. For angular Gaussians of rate \(k\) the uniform tangential derivative of each unit basis function is bounded by \(\sqrt{k/e}\). A verified application of these tests to the exact binary controls is a separate arithmetic step.

Six additional matched reporting sites augmented the original three. Smooth fits to the nine actual graph distance fields and the true differential Gram of both physical spheres drove the same nine accepted updates. The final working endpoint log-spectral peak fell from \(3.06631132\) to \(2.43872043\), and the maximum nine-coordinate discrepancy fell from \(5.62817167\) to \(4.47487771\). On independent material sites the latter was \(4.49777980\). Across 17 actual times, the generalized eigenvalues relative to the single frozen arithmetic mean of the two registered endpoint tensors occupied \([0.14666797,3.73380865]\). The endpoint-only values relative to the actual initial geometry occupied \([0.08545431,12.63624188]\). These samples leave substantial error in both material directions.

The three originally fitted labels remain fixed by the corrections at the end. Their computed positional drift in the angular sphere was below \(5.0\,10^{-16}\). Using *all* corresponding material sites of the resulting map supplied a different six-point witness: freely optimizing the positive weights gives weighted Procrustes values \(2.46156106\) and \(2.47245742\) for the two rigid-motion signs, while the sampled initial diameter is \(7.09833408\). The six angular positions, weights, all nine maps and their analytic positivity bounds are saved for independent verification on this actual physical object. These finite geometric and metric measurements belong to this clock; they do not imply a one-ppm common tensor.

[Configuration](../computations/20261212-complete-positive-landmark-registration-of-the-changed-fourth-layer-three-mark-sphere.json) and [physical and material evaluator](../scripts/r940_register_the_entire_changed_spherical_movie_by_smooth_landmark_fields_and_positive_maps_fixing_the_three_true_marks.py). Native run 48949196415, artifact 16605459264, ZIP SHA-256 c7c1628d95c56c19ff3893017370f9b8d243459c94e16921ca439c7b0fbce9e9.


### Six true material marks, both rigid-motion signs and the closed bridge

For the four physical layers, take the 17 saved normalization pairs and interpolate each pair linearly in time, using the original continuously normalized sixth-degree base sphere. The Gaussian time laws are unchanged. On the material sphere the first projective path can be defined exactly by \(A_t=\exp(tL)[I+t(\exp(-L)M-I)]\) for the saved binary logarithm \(L\) and endpoint \(M\). Directed complex arithmetic gave \(\|\exp(-L)M-I\|_F<1.477\,10^{-16}\), so this path is invertible, begins at the identity and ends exactly at \(M\). All nine terminal angular corrections were evaluated using the true normalized centers and the exact cardinal solve. For each correction the interval upper bounds \(a,b\) obeyed \(a^2+b^2<1\). At the six chosen source directions the difference from the previously stored terminal angular vector was below \(2.519\,10^{-16}\).

The six material positions were passed through the two full harmonic endpoint charts, the true base scales and offsets, and all four ambient changes. A positive quaternion-matrix upper bound for each rigid optimization gives lower marked amplitudes **\(2.4615383483\)** and **\(2.4724347055\)**. Propagating the 5,120 initial spherical triangles gave **\(D_0<7.363549352\)**. The two margins over \(0.3D_0\) exceed \(0.2524735427\) and \(0.2633698999\). A terminal chord longer than \(7.5149258673\) also gives **\(\delta_E>0.07568825772\)** by the diameter difference. The ambient derivative and parallel estimates through the complete moving bridge give reach greater than **\(0.02888726673\)**. This lower bound is well below the required tenth of the initial diameter. The positive endpoint witnesses and full-space-time material metric measurements therefore leave both the desired sharp reach and the common one-ppm metric as separate obligations. The instantaneous Steiner curves used for the finite Gram measurements agree with the stored layer normalizations at the chosen nodes up to their numerical quadrature; the stated continuous reach uses the explicit piecewise-linear normalization.

[Directed inputs](../computations/20261212-directed-six-real-registered-marks-and-four-physical-spherical-layers.json) and [binary-to-real evaluation](../scripts/r940_certify_the_actual_six_material_witnesses_of_the_fourth_spherical_shape_and_its_nine_layer_full_positive_clock.py). Native run 48949963973, artifact 16606013692, ZIP SHA-256 6c841eddba86b3c20181f98f87ef0d4115947fcd3a645e58ab003b7bc4f76e2b.


## The physical normal response of a regular landmark distance

For the same moving embedded surface write \(\partial_t X=dX(U)+fN\) and use \(b=-N\cdot D^2X\). On an active smooth short-distance annulus let \(\gamma_j\) be the unique unit-speed geodesic from material mark \(a_j(t)\) to the argument \(p\). Denote its initial and final unit tangents by \(T_0,T_1\). At fixed \(p\) the first variation of length gives
\[
 \partial_t d_j(p)=\langle U(p),T_1\rangle
  -\langle U(a_j)+\dot a_j,T_0\rangle
  +\int_{\gamma_j} f\,b(T,T)\,ds .
\]
Indeed the material metric variation is \(2\operatorname{sym}\nabla U+2fb\). Its tangential integral on a unit-speed geodesic is the difference of the two indicated endpoint terms involving \(U\), and motion of its starting mark contributes the term involving \(\dot a_j\). For a smooth cutoff multiply this row by \(\chi'(d_j)\). The vector of terms at \(p\) equals \(D\Psi(U(p))\) and vanishes under the normal projection defining \(\nu\). Thus one can price the remaining signature velocity using physical normal velocities integrated against normal curvature and the actual marked endpoint velocities. At the cut locus a selected shortest path need not give a two-sided derivative. Using fixed cutoffs supported before the cut, or repricing all competing paths, avoids differentiating across an unexamined switch.

For a fixed finite graph with the short-chord upper price \(2r\arcsin(c/(2r))\), set \(u=c/(2r)\). The exact differential of an edge length is
\[
  dc/\sqrt{1-u^2}+2\{\arcsin u-u/\sqrt{1-u^2}\}\,dr .
\]
On a shortest-path tree with unique paths the derivatives accumulate along its predecessor edges in increasing distance order, at once for all vertices and world controls. Every trial shape can then be checked by finding new shortest paths. The finite graph differentiates its own computed price; the geodesic integral above describes true regular distances on the smooth surface.

## Five physical updates using every branch of nine distance trees

The nine-layer positive registration fixes the material correspondence throughout this experiment. Each candidate moves the embedded surface before recomputing the registered first fundamental form at every working time. Eighteen ambient Gaussian displacements address the paths of the nine endpoint landmarks. Nine more act around interior times $0.375,0.625,0.8125$. At each trial the complete graph is rebuilt on 10,242 surface points, all nine shortest-path trees from the stored landmarks are solved again at both ends, and both extreme generalized eigenvalues are evaluated against one fixed-in-time tensor, the arithmetic mean of the two endpoint tensors of this trial. Each layer also revalues its sampled focal factor, signed radial support and marked displacement. Each of the nine interior controls has a Gaussian time factor multiplied by a quadratic that vanishes at both endpoints. The farthest sampled initial pair sets the working radius. The graph supplies a finite distance comparison conditional on thickness, and its smoothed landmark fields do not provide certified intrinsic distances. At the initial working contacts a full graph recomputation along a combined direction differs from the predicted normalized derivative by at most $5.90\times10^{-6}$.

All five physical updates decreased both working log-eigenvalue extremes and the maximum nine-field discrepancy at every step. On the independent 25-time audit the actual full spectrum relative to this new static target is ([0.15192142,3.63714434]) to the displayed outward rounding. The previous physical shape on its earlier independent 17-time audit gave ([0.14666797,3.73380865]). The independent endpoint field discrepancy decreased from 4.4977798 to 4.4380929. For the changed world the six material witnesses give 2.4600910 for the smaller weighted rigid-motion displacement on this calculation. The sampled initial diameter is 7.05309263, the maximum unsigned focal factor is 0.99983969 and the sampled radial support exceeds the working radius by 0.19581810. The refitted shape needs its own directed validation at the six actual materials, its own upper diameter and its own whole normal tube.

[Physical response of every graph vertex and new registered metric](../scripts/r940_change_the_entire_spherical_distance_signature_by_differentiating_every_shortest_path_tree_and_the_physical_metric.py) and [frozen controls and sampling](../computations/20261212-nine-whole-spherical-distance-tree-derivatives-and-all-registered-physical-gram-components.json). Run 48950489525, artifact 16607280988, ZIP SHA-256 `5291978e78ebfcf82d8b77b8fb838aa2b1817413697eef8156cc3366226ac006`, member `whole-nine-true-distance-tree-and-physical-gram-correction-of-the-fifth-spherical-layer.npz`, with the actual 27 centers, world vectors, time windows, amplitudes, 25 normalization pairs and both recomputed nine-field arrays.

## The upper diameter and physical curvature of the four-layer parent

Propagating 81,920 actual initial triangles, with a strictly enclosed center for every physical vertex and 19,441 direction tests, gives \(D_0<7.153942582\). The terminal chord exceeds 7.5149258673. Hence the unmarked displacement on the registered four-layer bridge exceeds 0.18049164288. Its two strict marked margins above \(0.3D_0\) exceed 0.31535557385 and 0.32625193105. Rebuilding the entire time-dependent angular coefficient field from the consumed dyadics, then subtracting the determinant loss caused by rounding, gives a positive Jacobian lower bound of 0.14930064737 for the original material chart. This check is independent of the nine additional positive clock layers.

A separate reconstruction starts in geometric ray coordinates. Direct evaluation of the Legendre expansion and of all four successive physical deformations at both endpoints agrees with the material-coordinate evaluator within \(4.40\times10^{-14}\) in position. At 65 clocks the search uses both principal curvatures and radial support, followed by local space-time optimization on each side of the saved normalization knots. For \(r=0.715394258155\), the largest focal factors reached on the two signs were 0.90872149 and 0.99346784. The latter occurs near time 0.99724253. The least radial support found exceeds this radius by 0.18449625. These last three extrema are finite searches. The global strict tube from the preceding certificate is 0.02888726673. The fifth world has different physical fields.

[Physical ray reconstruction](../scripts/r940_price_all_four_physical_layers_in_geometric_ray_coordinates_and_isolate_the_actual_focal_peaks.py) and [frozen diameter and extremum searches](../computations/20261212-tight-spherical-diameter-and-signed-extremal-searches-on-the-four-layer-bridge.json). Run 48950771047, artifact 16607386259, ZIP SHA-256 `db4740cb32d3049a2cd22f340f2b995c3c1295e6164f367144644ff4c05f5a64`.

### Second-order endpoint error from first derivatives alone

Let \(X\) be a regular closed \(C^2\) surface, \(N\) its unit normal, and \((u,v)\) a regular chart on a square of half-width \(h\) and center \(c\). Put \(L_X=h(\sup|X_u|+\sup|X_v|)\) and \(L_N=h(\sup|N_u|+\sup|N_v|)\), with the suprema on this square. If \(p\) realizes an extremum of a linear height with unit direction \(w\), then
\[
 |w\cdot(X(p)-X(c))|\ \le\
   e_c=\min\{L_X,\tfrac12 L_XL_N\}.
\]
Indeed \(w=\pm N(p)\), including an extremum that happens to land on a chart boundary. Along the straight parameter segment \(c+\tau(p-c)\), tangent velocity is orthogonal to \(N(\tau)\), and \(|N(p)-N(\tau)|\le(1-\tau)L_N\). Integration gives the second bound. No third derivative or unverified angular extrema enter.

For an actual diameter use \(w=(X(p)-X(q))/D_0\) at the two supports simultaneously. For their containing squares \(i,j\) this gives \(D_0\le |X(c_i)-X(c_j)|+e_i+e_j\). The first-derivative products therefore give quadratic mesh error at both unknown extrema. The implementation outwardly encloses each center and both first derivatives on geometric cube faces. It encloses center rounding in the radii, tests every pair of the resulting integer-ball bounds via a bounding-box tree, and subdivides the cells of unresolved pairs. A diameter claim at a proposed threshold requires no remaining pair. This use of the radii is confined to supporting directions and does not enclose the position of every point in its own center ball.

### All stationary pairs on the actual fourth initial sphere

The directed center and normal-derivative test above closes at \(D_0\le7.127999782562256\) on this physical input. It starts from all 6,144 level-five cube cells. Bounds for all possible support pairs leave 31 cells for refinement. Of their 124 children only two need further division, and all eight grandchildren pass. The final partition contains 6,243 leaves. At the last level 4,778 integer bounding-box pairs and 146,349 individual center comparisons are inspected, with zero residual pair. The cells cover all six cube faces with their exact dyadic areas. Quantized center uncertainties and local stationary errors are included in each integer comparison. The terminal chord established above now yields \(\delta_E>0.19346304237\); the two marked margins over \(0.3D_0\) exceed 0.32313841355 and 0.33403477075. The target radius 0.713 exceeds \(D_0/10\).

The original first-derivative interval evaluation of both normal offsets at this radius covered 130,560 cells through depth seven. It left all 98,304 final cells unresolved. That evaluation supplied no complete initial radius-0.713 tube. Its coefficient export was retained for the centered second-derivative and diameter calculations. The preceding four-stage deformation certificate continues to give a smaller positive all-time tube.

[Stationary-support bounds](../scripts/r940_enclose_the_diameter_by_second_order_support_stationarity_on_actual_geometric_ray_boxes.cpp), [integer pair verification](../scripts/r940_enclose_the_diameter_by_second_order_support_stationarity_on_actual_geometric_ray_boxes.py) and [frozen diameter input](../computations/20261212-the-whole-initial-diameter-from-the-real-surface-normals-and-their-first-derivatives.json). Run 48952957902, artifact 16608420525, ZIP SHA-256 `98f0631f6dd8ba3dcf5428d90fc2ffb30a26c2350189613e56162393ec0de066`.

## Six strict witnesses of the fifth physical layer

The exact six materials, the nine positive clock layers, the two rigid signs, the fifth Gaussian physical change, its final parallel and its scale have been reconstructed at both endpoints. The two signed displacement lower bounds are 2.46006641709 and 2.47069632236. The initial diameter is below 7.270541262, the terminal chord exceeds 7.49296864867 and the unmarked distance exceeds 0.11121369347. The signed margins above three tenths of the initial diameter exceed 0.27890403857 and 0.28953394384.

For this diameter proof the initial last signed parallel is wider than the inherited conservative normal tube before it. The initial raw Gaussian stage was enclosed by 81,920 triangles. An absolute position bound for both final parallel offsets adds at most 0.06647904303 after scaling. This gives the initial diameter independently of any normal-tube assertion for the fifth sphere. At all times the coarse inherited lower bound before the last parallel is only 0.00011380924, while the absolute last offset can be as large as 0.12654708938. That transfer does not establish a positive tube for the complete fifth movie. The four-stage result above pertains to the other embedded bridge.

[Five physical layers and exact material witnesses](../scripts/r940_validate_the_fifth_real_world_layer_with_nine_global_distance_fields_and_six_strict_material_witnesses.py) and [directed frozen input](../computations/20261212-six-true-material-witnesses-after-all-nine-distance-trees-change-both-physical-spheres.json). Run 48953452735, artifact 16608306743, ZIP SHA-256 `605f64378cbaec31fb269ef5c523dc59711ac28d87436d4aaafed0723b497f24`.

## The entire fourth initial sphere has reach at least 0.713

On the same fourth sphere whose initial diameter is at most 7.127999782562256, write \(X_s=X+sN\). The intervals certify \(X\cdot N>0.713\), the positive oriented area of \(X\), and, for each \(s=\pm0.713\), both the positive oriented area of \(X_s\) and \(X_u\cdot(X_s)_u>0\). The last two inequalities give positivity of the \(g\)-self-adjoint tangent map \(I+s\,dN\), by the two-dimensional principal-minor test. By convexity this holds throughout the interval of offsets. Every \(X_s\) has positive radial support. Its radial projection is a proper local diffeomorphism of the sphere, hence one-sheeted. At fixed radial direction \(e\) the radial coordinate has derivative \(1/(N\cdot e)>0\) in \(s\); thus unequal offsets are disjoint. These facts give a tube of radius 0.713, strictly larger than one tenth of the true initial diameter.

On each angular cube face the enclosures intersect the natural first-jet interval with its center value plus a mean-value bound from interval second jets. For \(A=(X_s)_u,\ B=(X_s)_v\), differentiation of \(N\cdot(A\times B)\) adds only \(N\cdot(A_i\times B+A\times B_i)\), since \(A,B\perp N\). Among 98,304 depth-seven cells the first pass certifies 97,903, leaving 304 on face 1 and 97 on face 2, solely for the negative-offset determinant. Their 1,216 and 388 dyadic children pass every strict test with zero remainder. The complete partition has 99,507 leaves. The root and first-pass coefficient enclosure and the physical input coincide across both passes. Positivity persists on a time neighborhood of the initial position by continuity; no quantitative width is asserted by this initial-only computation.

[Centered angular interval program](../scripts/r940_enclose_the_true_spherical_offsets_with_centered_first_and_second_angular_derivatives.cpp), [terminal input](../computations/20261212-centered-interval-two-jet-cover-of-the-two-true-initial-offsets-remaining-401.json). First pass 48952948015, artifact 16607798272, ZIP SHA-256 `54a518127531eb99e8a80f546a4045aae1c95159e4b04fa86d64adb6d1dbe287`; final pass 48954108517, artifact 16608587003, ZIP SHA-256 `b0c9da315ae59378181216b05e9b0c45ad8da4b77841bbaa40db830d4c15d944`.

### Positive time intervals at both actual ends

On each of the closed physical time intervals \([0,1/1024]\) and \([1023/1024,1]\), every position of the literal fourth movie has reach at least \(0.713>D_0/10\). The endpoint material and unmarked witnesses above are thus on a terminal sphere with the required tube, as well as an initial sphere with the required tube.

The raw reciprocal-radius base controls are polynomials of degree at most four in time. Restricting their Bernstein controls to each time cell encloses all coefficients. The area and mean-curvature normalization uses the directed endpoint values of \(M,E=M^2-4\pi A\) separately, enlarged by \((h-l)^2\sup|M''|/8\) and \((h-l)^2\sup|E''|/8\); \(E>0\) is checked before dividing. The four outer physical Gaussian fields range over the whole time cell. Their four normalization pairs use the specified continuous piecewise linear interpolation of the saved seventeen knots. The centered angular test above then applies simultaneously to every time in that cell.

After depth eight in angle, 1,255 cells in the initial interval and 3,829 cells in the terminal interval remained, all for the inward offset determinant. Already accepted cells are valid on every time subinterval. At the initial end breaking time into four intervals of length \(1/4096\) closes the entire spatial remainder without further spatial subdivision. At the terminal end, eight intervals of length \(1/8192\) and at most one extra angular subdivision close all the remainder. The time lengths sum exactly to the two parent lengths. The middle open interval still has only the smaller all-time tube proved for this shape.

[Time-interval coefficient bounds](../scripts/r940_enclose_the_entire_four_layer_sphere_on_true_continuous_time_intervals_in_geometric_ray_coordinates.py), [inherited-cell refinement](../scripts/r940_restrict_the_actual_continuous_spherical_time_intervals_to_the_remaining_signed_angular_cells.py) and [frozen input](../computations/20261212-the-true-continuous-spherical-time-intervals-after-signed-angular-exceptions.json). Initial cover 48954461232, artifact 16608498124, ZIP SHA-256 `65d71545e8797581e0c6c2fe8e8ff758980ed2444eaa772e824654b757cb3405`; complete refinement 48955444363, artifact 16608298961, ZIP SHA-256 `b6c7f47189bdd3bd5502b62cd2148785f7775d3963e65b875a23a9b04cf50ae5`.
