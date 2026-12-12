# A single surviving chord and an exhaustive search over both physical endpoints

The two-step thick sphere admits a strict material-displacement witness with just two equal-weight points, but their original distance windows are disjoint. [Actual directed coordinates and lengths](R940-one-fixed-material-annulus-through-all-the-macro-marks-can-be-made-common-to-arbitrary-precision-at-every-physical-time.md#two-original-marks-suffice-for-both-rigid-signs). A replacement can use **any two labelled points in each endpoint**, with no restriction on which other points the eventual material map matches.

On each closed physical endpoint form a finite list of pairs \((i,j)\). Store a Euclidean chord \(c\) and lower and upper intrinsic distances \(L,U\). For example, the world chord and its two endpoint tangent cones give lower bounds; a chain of actual world points with successive chords below twice a verified reach gives an upper bound by summing \(2r\arcsin(c_e/(2r))\). On a tentative changed surface such chain bounds can instead be conditional on the reach demanded of that surface.

Set \(k=\sqrt{(1+\varepsilon)/(1-\varepsilon)}\). For two endpoint pairs to be compatible with the common tensor, it is necessary that \(L_1\le k U_0\) and \(L_0\le k U_1\). Their two-sign material witness has size \(|c_0-c_1|/2\). Sort the initial pair list by \(U_0\) in increasing order. While advancing through it insert terminal pairs in increasing order of \(L_1\), whenever \(L_1\le kU_0\). Maintain the minimum and maximum terminal chord over every suffix of the terminal \(U_1\) coordinates. Querying \(U_1\ge L_0/k\) now gives exactly the two required chord extrema for this initial pair. Including both signs of \(c_0-c_1\) and scanning the whole initial list gives the maximum possible two-point witness among **all** window-compatible candidates in the two finite lists. An indexed prefix tree on the decreasing \(U_1\) ranks takes \(O(m\log m)\) time for lists of at most \(m\) pairs. This exhausts pair correspondences up to the supplied intrinsic bounds; it does not assume the matrix of shortest graph paths equals the true distance.

For a continuous upper test, suppose every surface point has an assigned sampled point within proven intrinsic distance \(e_i\) on endpoint \(i\). Every true pair distance and every world chord differs from the corresponding sampled quantity by at most \(2e_i\). Expand the sampled intrinsic intervals by \(2e_i\) on each side and add \(e_0+e_1\) to the maximum computed witness. The result bounds every continuous two-label witness compatible with those endpoint images. A verified Euclidean covering radius \(h_i<2r_i\) suffices, using \(e_i=2r_i\arcsin(h_i/(2r_i))\). Sampled extrema without this covering and directed geometry are finite design data.

## A genuine conformal world change

The special conformal maps
\[
 \Psi_b(X)=\frac{X+b|X|^2}{D_b(X)},\qquad
 D_b(X)=1+2b\cdot X+|b|^2|X|^2
\]
give the identity at \(b=0\). Away from their pole they have length factor \(1/D_b(X)\), and the two-point chord factor is \((D_b(X)D_b(Y))^{-1/2}\). For an additional scale \(s>0\) put \(\lambda=s/D_b\). The physical area and the two principal curvatures change by
\[
 dA'=\lambda^2 dA,\qquad
 k'_i=\bigl(k_i-N\cdot\nabla\log D_b\bigr)/\lambda
\]
with the outer positive-sphere convention \(S=dN\). The shape-operator formula follows from the connection of the ambient metric \(\lambda^2g_{\rm Eucl}\). The choice \(s=(A_*/\int D_b^{-2}dA)^{1/2}\) restores the target physical area. An endpoint total mean-curvature condition then imposes one further scalar equation on \(b\). Numerical roots of this equation require integral error control. Chord changes are actual changes of the physical images.

If a parent sphere has two tangent balls of radius \(R\) at \(X\) with centers \(C=X\pm RN\), and its pole lies outside their closures, \(\Psi_b\) followed by scale \(s\) maps them to two balls of radii
\[
      sR/(D_b(C)-|b|^2 R^2).
\]
Completing the square in the sphere equation gives this formula; the denominator is positive by the pole condition. Their images remain tangent on opposite sides of the mapped surface. A uniform positive lower bound of these radii therefore gives a two-sided rolling-ball bound for the new physical sphere. A larger desired tube still needs its own verification. [Physical pair sweep, mean curvature and changed spheres](../scripts/r940_match_all_endpoint_pairs_by_their_intrinsic_intervals_and_move_the_endpoint_conformally.py).


## Exhaustive finite return on the actual two endpoints

The independent material grids contain 2,565 points per endpoint and \(3,288,330\) pairs each. The sweep checks the exact finite combinatorics of approximately \(1.08\times10^{13}\) correspondences. The shortcut weights and tangent corrections in this run are floating-point diagnostic values conditional on radius .70537. On a smaller subsample the two extrema agreed with explicit enumeration. At the two angular chart poles we independently differentiated the same Cartesian position at steps .00006 and .00003, with maximum difference below \(6.1\,10^{-8}\) on the two endpoint surfaces. No pole rows were dropped.

With zero allowance the greatest half-chord contraction is 2.02790088 (initial indices 1867/2410, terminal 592/2198 on the saved fine array). The corresponding chords are 6.80634486 and 2.75054310. The initial intrinsic window is [7.04764838,7.45933660] and the terminal one [3.24428097,7.04997693]: only .00233 of overlap remains even in this finite test. The greatest half-chord expansion is 1.78158190. The required physical value is 2.12992937. For allowances .04, .10, .18 and .27 on both sides, the contraction extrema are 2.05455557, 2.09296203, 2.13987397 and 2.18233627. These values do not include a certified continuous covering radius.

We also physically changed the terminal sphere at 24 nonzero parameters, preserving finite quadrature area by a positive scale and solving the total-mean-curvature equation on each selected ray. The best coarse raw contraction is 2.12407369 at \(b=(-.00718669,-.02972939,-.03758605)\), scale 1.04103020. This misses the threshold and its independently sampled scaled focal peak is 1.17135175. The full geometric score selects \(b=0\); the unchanged fine audit was therefore repeated identically. A small angular sample of altered endpoints has not been promoted to a no-go theorem. The next change must enlarge a registered chord difference while keeping the two distance windows compatible after new shortest paths are admitted. The scalar output selects no new whole-tube witness.

Reproducible numerical data: native run 48934954180, artifact 16600230875, ZIP SHA-256 57aa7c8f56296d8341146d995cd07b5127b5174a3421f91650c5b71ae781c942, member `exhaustive-newly-matched-physical-sphere-chords.npz`. The [actual controls](../computations/20261212-exhaustive-physical-chord-windows-on-the-complete-two-step-sphere-and-its-conformal-changes.json) and [complete solver](../scripts/r940_match_all_endpoint_pairs_by_their_intrinsic_intervals_and_move_the_endpoint_conformally.py) reproduce the selected surfaces and both mesh audits.


## Moving the actual terminal chord while its shortcut graph also changes

On the original two-step sphere, unconstrained release of the two endpoint correspondences on the fine 2,565-point set had selected the contraction \(1867,2410\mapsto592,2198\). Keep the initial surface fixed. At the terminal positions of the two selected points and of five points along a competing shortest graph path, place Gaussian vector fields of spatial width 1.15. Each field's three-vector coefficient is free. Multiply the total ambient change by physical time, then choose the uniform parallel displacement and positive scale of each resulting closed surface from its own area and integrated mean curvature using the Steiner polynomial. The work quadrature had order 27. The independent normalization and geometry quadrature had order 47. For a given quadrature, the restoration solves its scalar polynomial equations. Continuous evaluation of the integrals and a uniform thickness proof for the new movie remain separate.

Six actual nonzero updates were accepted after re-solving the terminal shortest-path graph at every trial. The terminal chord went from 2.7505430971 to 2.6622199670 on the independent normalization, while the same initial chord remained 6.8063448627. Their half-difference rose from 2.0279008828 to 2.0720624478. The target based on the previously certified initial diameter upper bound is 2.129929371. Thus this pair still has a 0.0578669232 deficit against that sufficient material threshold.

The fixed initial lower distance window for the two materials was 7.0476483778 at the conditional reach radius 0.70537. On an independent 10,242-site grid, the terminal path upper bound through 49 short chords was 6.9773344321 on the old physical endpoint and 7.0221927024 on the new one. Its improvement of 0.0448582703 leaves a deficit of 0.0254556754 even before the negligible one-ppm stretch allowance. The optimizing work grid had instead reported an upper bound 7.0975646992. These are conditional numerical distance tests. Using the original work-grid path alone would have missed an actual competing route. The independent 13 physical times had largest scaled principal curvature 0.999589073 and minimum support margin 0.221281997. Both limiting sampled values occurred at the changed endpoint. The closed all-time tube of the preceding physical sphere has not been proved for this one.

The same calculation also repriced the *original* seven physical poses on 288 material directions against one pointwise free static tensor per direction. At every saddle pose it allowed nonnegative multiples, individually bounded by \(c\), of the two true asymptotic covector squares. After 20 trial directions in the linear program, each returned full 2-by-2 matrix was checked directly. The largest additive eigenvalue defect in the initial orthonormal coordinates and the solid-angle weighted mean were

| \(c\) | maximum | weighted mean |
|---:|---:|---:|
| 0 | 0.3273380084 | 0.2635879130 |
| 0.025 | 0.3263593309 | 0.2578097407 |
| 0.070 | 0.3263593309 | 0.2505735252 |

At \(c=0.07\) the improve-by-one-percent fraction of sampled solid angle was 0.4441052. Of the 288 sites, 186 had a saddle in at least one of the seven poses. These numbers pertain to the bare two-square corrections, and describe additive errors of the fitted matrices. The [mixed normal correction](./R940-a-short-metric-correction-in-an-asymptotic-covector-square-can-be-made-small-in-two-physical-derivatives.md) separately frees the cross entry on each nondegenerate saddle patch. No eigenvalue number here is an all-material error certificate.

The input is [the released two-endpoint configuration](../computations/20261212-two-protected-endpoint-chords-and-recomputed-shortcuts-on-the-moving-thick-sphere.json). The [physical perturbation and independent audits](../scripts/r940_change_the_actual_spherical_chord_and_its_competing_intrinsic_shortcuts_by_smooth_ambient_fields.py) preserve both bodies. The changed coefficients, original seven-pose Gram and second-form tables, and independent shortcut coordinates are in artifact 16602685030, ZIP SHA-256 `4bae9c2d0a459f4d0b3a93653189c18bca72c9862db714d8aed220fe198c20ef`.


## Releasing all three positional correspondences on the changed sphere

On that same six-update endpoint, keep two admissible endpoint correspondences as anchors and release the third physical point independently on each endpoint. The coarse sweep produced 28 distinct oriented anchor pairs using six allowed distance reserves and both orders of the endpoints. For each anchor, both third vertices range independently over all 2,565 fine positions. All three pairwise intrinsic lower/upper windows must meet the selected reserve in both directions.

For three positive masses \(w_0,w_1,w_2\) with sum one, express each triangle in its two edge vectors from vertex zero. Let \(P,Q\) be their real \(2\times2\) Gram matrices and \(W=\operatorname{diag}(w_1,w_2)-(w_1,w_2)^\top(w_1,w_2)\) in column/row notation. The least weighted squared discrepancy after a translation and either rigid sign is
\[
   \operatorname{tr}W(P+Q)-2\sqrt{\operatorname{tr}(WPWQ)
                  +2\det W\sqrt{\det P\,\det Q}} .
\]
Indeed centering supplies \(W\), and the sum of the two singular values of the weighted cross covariance is the displayed square root. Both orthogonal signs give the same minimum since the covariance has rank at most two. For numerical pruning align the two anchor chord midpoints and directions, then rotate about their common line to minimize the third error. If that maximum of the three errors is already no greater than the incumbent, no choice of masses can improve it. The surviving candidates used fifteen positive mass triples; at the recorded extrema an independent spatial singular-value calculation agrees for both signs.

| Required pair-window reserve | Three-label discrepancy for either sign | Smallest observed window margin |
|---:|---:|---:|
| 0 | 2.12901446004448 | 0.00204582 |
| 0.02 | 2.12566739940431 | 0.04186661 |
| 0.06 | 2.10809181581175 | 0.07445198 |
| 0.12 | 2.09697520857807 | 0.14175349 |

At zero reserve the actual initial index triple \((1,620,2465)\) is paired with the changed terminal triple \((37,592,1203)\), with masses \((.36,.36,.28)\). Against the certified initial diameter upper bound the sufficient threshold is 2.129929371, so this recorded triple is short by 0.000914911. Allowing reserve 0.02 gives \((1,620,141)\mapsto(592,37,817)\) with the same masses. These finite necessary windows do not assert equality of the intrinsic distances, and other choices of anchors and continuous weights remain open.

On the same changed physical movie, as a separate first-order diagnostic, its seven poses now admit trial coefficients for both the nonnegative asymptotic carrier squares and a free signed normal displacement \(w\) with coefficient \(2wb\). Recomputing the raw ambient derivative, the complete form and the parallel-surface tensor on 288 material sites gives:

| Carrier coefficient bound | Normal displacement bound | Largest verified matrix defect of these finite fits | Weighted mean |
|---:|---:|---:|---:|
| 0 | 0 | 0.33530251 | 0.26311940 |
| 0.07 | 0 | 0.32852387 | 0.24981537 |
| 0 | 0.04 | 0.31805085 | 0.23092223 |
| 0.07 | 0.04 | 0.30390728 | 0.21768954 |
| 0.15 | 0.10 | 0.28012374 | 0.18029827 |

The error is additive in initial material orthonormal coordinates. The fits use 32 scalar rays and check the two eigenvalues of every returned difference matrix directly. Trial slopes are permitted in a pose only when its second-form eigenvalues have opposite signs of magnitude above 0.01 in those coordinates. The time-dependent signed normal term is permitted also on definite sites. Positive definiteness of every fitted static center was separately checked. This is an algebraic response on the fixed chosen sites; constructing actual spatial normal heights and carriers and proving their curvature budget requires the [physical correction](R940-a-short-metric-correction-in-an-asymptotic-covector-square-can-be-made-small-in-two-physical-derivatives.md). The independent spatial derivatives and the three-point search are in [the released-label source](../scripts/r940_release_a_third_true_material_point_after_the_physical_chord_and_distance_shortcuts_change.py) with [its fixed input](../computations/20261212-three-released-marks-and-slow-normal-corrections-on-the-changed-world.json). Artifact 16603126598 contains the seven-pose tensors, all fitted parameters and returned actual triangles, ZIP SHA-256 `be5d6132b5e60d034b4e5706d11d3c267e8b8c768fbf9937c1361117c7b679ee`.


### Optimizing the three masses gives the exact marked minimax value

For two noncollinear Euclidean triangles with corresponding labelled vertices, the maximum over the closed probability simplex of the squared weighted discrepancy above equals the squared minimum, over Euclidean motions of either prescribed sign, of the largest vertex error. The two signs give identical values. In particular a spanning continuum of rotations, translations and weights can be checked against a single sharp triangle threshold. This assertion concerns just these three point positions.

Indeed the weighted minimum \(f(w)\) is concave as the infimum of affine functions of the mass vector. The minimum among translations is attained at the difference of the corresponding weighted centers, so minimizing translations lie in a common compact set for all masses. At an interior maximum the weighted cross covariance has rank two: at positive masses the centered planar data for either triangle identify the same two-dimensional centered three-point space invertibly with their respective planes. The polar isometry from one triangle's plane to the other is unique. Both extensions to space produce the same three residuals. Differentiation of the attained weighted minimum, or the one-sided minimum rule applied to simplex directions, shows these three squared residuals are all equal at an interior maximum. The minimizing isometry then attains the uniform discrepancy \(\sqrt{f(w)}\), matching the weighted lower bound.

If the maximum lies on an edge and is positive, the two active masses are each \(1/2\) by the explicit two-point formula \(f(w)=w(1-w)(c_0-c_1)^2\). Match their midpoints and the directions of their chords. The two active errors have equal size \(r=|c_0-c_1|/2\). The one-sided derivative of \(f\) toward the third vertex is the minimum, over these optimal two-point placements, of the third squared error minus \(r^2\). It is nonpositive, so a residual axial rotation places the third vertex at error at most \(r\). Concretely its least possible error is the Euclidean norm of the differences of the two signed axial projections and the two perpendicular distances from the anchor lines. The same placement of the triangle vertices extends to a spatial rigid motion of either sign. If the maximum equals zero all three corresponding side lengths agree already. At a lone vertex \(f=0\). This proves the formula including the simplex boundary.

For finite floating-point optimization, any tested weight supplies a lower value and any actual rigid placement supplies an independent upper value for the marked minimax. Their gap reports numerical quality without assuming a local optimizer succeeded. Directed point coordinates and arithmetic are needed to turn a marginal numerical inequality into a certificate.


### A tube and an unmarked endpoint test for the exact stored Gaussian displacement

Let the parent movie \(X_t\) have reach at least \(R>0\) for all \(t\). With fixed centers \(p_j\), width \(\sigma>0\), and world three-vectors \(c_j\), apply the ambient diffeomorphism
\[
 \Psi_t(x)=x+t\sum_j c_j\exp(-|x-p_j|^2/(2\sigma^2)).
\]
Let \(M\ge\sum_j|c_j|\), \(a=e^{-1/2}M/\sigma<1\), \(b=M/\sigma^2\). The first derivative differs from identity by at most \(a\) and the second derivative has norm at most \(b\). For the second assertion the Gaussian tangential and radial Hessian eigenvalues, after multiplying by \(\sigma^2\), are \(-e^{-u^2/2}\) and \((u^2-1)e^{-u^2/2}\), both of absolute value at most one. The ambient map is globally bi-Lipschitz. For any pair of points on the parent surface, its component normal to the old tangent plane is bounded by the old chord squared divided by \(2R\). Taylor's formula and the new tangent plane \(d\Psi_t(TX_t)\) bound the new normal component by \(\big((1+a)/R+b\big)\) times half the old squared chord. The whole new chord is at least \(1-a\) times the old. The two-point reach criterion therefore gives every raw section the same lower radius
\[
 R_{\rm raw}=\frac{(1-a)^2}{(1+a)/R+b}.
\]
A positive scale \(s(t)\) and parallel offset \(q(t)\) with \(\sup|q|<R_{\rm raw}\) then give a complete closed embedded movie with reach at least \(\inf s\, (R_{\rm raw}-\sup|q|)\). For any two regular feet of a parallel the normal at the shifted point is the same as at the parent foot; the whole smaller normal tube is a subset of the old normal coordinates. In particular one may interpolate \(s(t)=1+t(s_1-1)\), \(q(t)=tq_1\) to the *exact stored terminal normalization*. This creates a particular bridge with these physical endpoints. Its area and total mean curvature need not coincide with the continuously Steiner-normalized movie in between.

At the terminal endpoint subtract the one rigid translation \(\frac12\sum c_j\). The displacement of every raw point from its parent is bounded by
\[
 m=\tfrac12\max_{\epsilon_j\in\{-1,1\}}\left|\sum_j\epsilon_j c_j\right|,
\]
since each Gaussian lies in \([0,1]\) and the norm attains its maximum over the coefficient cube at a vertex. Suppose the parent unmarked diameter witness is \(\Delta=|D_1-D_0|/2\). From \(|D_1^{\rm new}-s_1D_1|\le2s_1(m+|q_1|)\), with the initial surface held fixed, every rigid alignment of these endpoint images has Hausdorff distance at least
\[
 s_1\Delta-\tfrac12|s_1-1|D_0-s_1(m+|q_1|).
\]
This uses the original diameter difference; it requires no bound on the distance of the terminal shape from the coordinate origin. The [two-endpoint source](../scripts/r940_change_both_physical_spheres_and_their_competing_marked_routes_while_recomputing_the_initial_diameter.py) evaluates both formulas by rounding each Euclidean coefficient norm upwards using integer square roots, and uses the exact stored binary scale and offset. This calculation applies first to the six-update Gaussian object; additional physical changes must be accounted for separately.


### A verified bridge to the saved six-step endpoint

With outward integer-square-root estimates for the actual stored seven vectors the preceding raw radius exceeds \(0.39743530047760\). The coefficient-norm sum is bounded by \(0.27973014717646\); the sign-vertex translation radius is below \(0.09483953094226\). Using the binary endpoint values \(s_1=0.9964563263725867,\ q_1=0.011090587583745176\) gives the following two exact rational lower bounds, respectively for the unmarked endpoint distance and the all-time reach of the *linearly normalized* bridge:
\[
 \frac{6134719838535064053069442144276502057}{63382530011411470074835160268800000000}>0.09678881290208,\quad
 \frac{758428436411516252003433985965239280093481478183219990625147749840271}{1970068676460412985452182157829969212491379096486464515038542561280000}>0.38497563332369 .
\]
This certifies a positive tube, smaller than the requested one tenth of the initial diameter. The continuously Steiner-normalized bridge and linear bridge share both endpoint shapes. Only the latter's intermediate normalization enters this reach calculation.

### Moving both endpoint surfaces makes the three marked displacements compatible with all six sampled distance inequalities

The continuous-weight minimax and independent rigid placements on the existing endpoints bracketed the four triangle values by gaps below \(7.46\,10^{-8}\). Their weighted lower values were \(2.13578333256,2.12823384128,2.11234988856,2.10209735902\). The corresponding smallest remaining window after the separate 10,242-direction shortest-path computation was \(-0.06127864,-0.02332107,+0.04696789,+0.09092786\). The first triangle crossed the material-amplitude threshold but its initial lower bound exceeded the available terminal upper distance for one side. We used the third triangle, \((1,620,141)\mapsto(37,592,1413)\), with weights \((.39238877,.34157454,.26603669)\), to change the actual initial and terminal surfaces. The physical fields enter the movie with independent coefficients proportional to \(1-t\) and \(t\). The two Steiner equations are solved on the actual changed shape at each sampled time.

After nine accepted steps the independent initial diameter on the sampled points was \(7.09605264644\). Both rigid signs gave weighted displacement \(2.19057519\), an excess of \(0.0617594\) above \(0.3\) times this sampled diameter. The three initial lower/upper distance pairs and their terminal counterparts are:

| marked edge | initial lower | initial upper | terminal lower | terminal upper |
|---|---:|---:|---:|---:|
| 1–2 | 6.77371351 | 7.03253448 | 2.91417656 | 6.83999825 |
| 1–3 | 3.31122617 | 3.41119438 | 3.25141117 | 4.54532057 |
| 2–3 | 3.45516593 | 3.63329443 | 3.52126283 | 3.64589026 |

All six cross-time inequalities have positive slack (smallest \(0.06629158\)) on that graph. They are numerical diagnostics conditional on attaining the tested reach. Both ends now differ from the certified parent. The independent 13-time focal ratio reached \(1.0029847052\), exceeding one although the working grid passed. Radial support stayed above the tested radius by \(0.08306135\) on the audit. The explicit Möbius path obtained from the unique ordered three-point map and its polar decomposition transports all three actual labels on a regular material sphere. Its sampled full relative metric eigenvalues ranged from \(0.07986467\) to \(10.62777500\). Thus the initial diameter, full normal tube and common metric of this new physical path still require work.

For the six-step endpoint, the same execution measured the unequal curvature-window costs of the two local asymptotic waves from the preceding cone fit. At carrier/height caps \(0.07/0.04\) the 675 positive carrier coefficients required periods with minimum, median, 90th percentile and maximum \(0.04882,1.40223,1.85299,3.43385\), using \(T_{\min}=\sqrt{12D_\parallel}(1/a+1/b)\). For caps \(0.15/0.10\) the 761 values gave \(0.05979,1.86346,2.53130,12.91021\). Respectively \(81.97\%\) and \(85.32\%\) of the carrier mass needed period greater than one. This prices a local frozen curvature window and a specified slope variance. It does not bound all physical corrections of the sphere.

[Controls](../computations/20261212-both-changed-physical-spheres-with-their-true-triangle-weights-and-new-initial-diameter.json) and [physical solver](../scripts/r940_change_both_physical_spheres_and_their_competing_marked_routes_while_recomputing_the_initial_diameter.py). The saved physical endpoint coefficients, weights, registered metrics and diagnostics are in native run 48942514389, artifact 16603263671, ZIP SHA-256 049d0141a519cf1cd045f1f5492b5eca6989c8efd2a986933f953f429dfbb46b, member `physical-corrections-of-both-ends-and-recomputed-initial-diameter.npz`.

### The material vertices of all six shortest-path competitors move on both changed surfaces

We varied the two actual endpoint coefficient amplitudes over 42 pairs. For each pair the time-dependent physical field interpolated between those endpoint coefficients, and the two Steiner multipliers were recomputed on its own changed positions. Eight contenders and the original pair were compared by all six marked distance windows. Multipliers \(1.25\) at the initial end and \(0.35\) at the terminal end gave the lowest sampled focal cost among the contenders passing those windows.

On those surfaces the 10,242-direction graph supplied six chains. Every interior material direction on each chain was released in its own two-dimensional spherical chart. The derivative uses the true tangent after both ambient transformations, differentiating the parallel offset by \(dX\,G^{-1}b\). Each additional material midpoint is normalized on the raw unit sphere, then mapped to the actual physical surface. For every optimization step the test retains the smallest actual sum \(\sum 2r\arcsin(|X_{j+1}-X_j|/(2r))\) with every individual edge below \(2r\). A smooth spacing cost regularizes the optimization and is excluded from the reported length. Both the parent chain and the subdivided chain remain available.

| edge | initial graph | initial released | terminal graph | terminal released |
|---|---:|---:|---:|---:|
| 1–2 | 7.05009495 | 7.01013576 | 6.84849147 | 6.80750487 |
| 1–3 | 3.42740924 | 3.41622480 | 4.53125588 | 4.49691416 |
| 2–3 | 3.63536221 | 3.60347041 | 3.67904517 | 3.65210989 |

Both rigid signs gave \(2.16885102\). The independently sampled initial diameter was \(7.0952848812\), leaving \(0.04026556\) above its nominal marked threshold. The six cross-endpoint slacks after relaxing the path vertices were \(0.02196007,1.17258342,0.19619352,4.00761689,0.14019434,0.04436266\). The 25-time, order-57 independent audit improved the signed-absolute focal peak from the previous physical object's \(1.00298471\) to \(1.00065536\), with radial-support margin \(0.17358158\). This final peak still exceeds one. All distance inequalities above use the reach-based path estimate conditionally at the tested radius. A passing set of six windows does not give common intrinsic distances for all material points.

[Physical controls](../computations/20261212-two-endpoint-shape-scales-and-continuously-relaxed-marked-shortcuts.json) and [complete source](../scripts/r940_repair_the_changed_three_marked_spheres_and_relax_the_actual_material_nodes_of_every_competing_intrinsic_path.py). Native run 48944571139 saved the complete six final material routes and both physical shape multipliers in artifact 16604348841, ZIP SHA-256 524dc1244e88db062e216e59310e847938b35b0793d64dd45f73eb371c371af0.


### Directed diameter, marked motion and changed image for the nine-step position

The two independent triples have now been fixed as exact normalized binary raw radial directions on their respective physical surfaces. This removes the tabulated material chart from the proof. Each of the six world positions and both normals after every ambient Gaussian layer are enclosed anew. The directed initial-diameter upper bound is \(7.30008818626\), while an actual terminal chord exceeds \(7.51991\). For the positive weights recorded above the centered three-by-three cross-covariance \(C\) has rank at most two. Either sign of the ambient rigid motion therefore has the weighted distance lower bound
\[
 \sqrt{E-2\sqrt{\|C\|_F^2+2\|\operatorname{cof}C\|_F}},
 \qquad E=\sum w_i\bigl(|x_i-\bar x|^2+|y_i-\bar y|^2\bigr).
\]
It exceeds \(2.19049>0.3D_0\). The directed endpoints also give unmarked Hausdorff distance greater than \(0.10995\) after every rigid alignment. To realize the specified correspondence on one abstract sphere, the unique orientation-preserving Möbius transformation of ordered triples is joined to the identity through its polar decomposition. Its intermediate registration leaves the physical geometry of each section unchanged.

With the two ambient coefficient groups interpolated in physical time, and each layer's scale and parallel distance interpolated between its stored endpoint values, the resulting closed movie has complete reach greater than \(0.11446367693\). The previous \(0.38497563\) bound applies to a different one-layer bridge; the two-layer calculation uses its own derivative budgets. The fully time-dependent Steiner normalizations used in the sampled optimization can differ between these same physical endpoints. The requested radius remains larger than this two-layer proof. [Directed endpoint source](../scripts/r940_enclose_both_changed_spherical_triangles_their_true_initial_diameter_and_a_normal_tube_between_the_physical_endpoints.py). Native run 48945414262, artifact 16605075585, ZIP SHA-256 c3f638adffd1e8463b611a39a38fa8f047f834c155d6f2bf1d406a4e2b94723b.

### A third physical layer repairs the independent focal excess on the rescaled object

Starting instead with the rescaled \(1.25,0.35\) object above, ten time-dependent Gaussian vector fields were centered at the independently observed world contacts. Their directions were the corresponding outward normals. Each scalar is multiplied by a Gaussian in time. After recalculating both Steiner integrals for the actually changed positions, the first physical step was accepted. The independent 29-time, order-65 audit gave signed scaled curvature extrema \(-0.89717095,\ 0.98091436\), and the minimum radial-support excess was \(0.19466284\). The independently sampled initial diameter was \(7.095226716\); the two signed marked lower values both gave \(2.16637488\), with \(0.03780686\) excess over its sampled threshold. The six competing marked-distance slacks after taking the better of the preceding relaxed material route and a fresh graph were \(0.01674428,1.17648296,0.19014577,3.99591391,0.12824917,0.04805504\). The curvature, support, diameter and distance data in this paragraph are finite audits on this three-layer physical shape. The separate directed result for the nine-step shape does not certify its changed vertices or its all-time radius.

[Controls](../computations/20261212-real-time-localized-focal-repair-on-the-both-changed-three-point-spherical-endpoints.json) and [true physical update](../scripts/r940_remove_the_independent_focal_contacts_of_the_changed_three_mark_sphere_with_time_localized_world_fields.py). Native run 48945692088, artifact 16605490060, ZIP SHA-256 f9e640c97ad5906aa0f72033b78e0012cb74235c1843dbbd301d454036679b70. [Continuous mesh distance and diameter criteria](R940-projecting-a-winding-triangle-sphere-gives-continuous-intrinsic-distance-calibrations-and-diameter-bounds-after-physical-changes.md).
