# R873. A two-sided finite configuration certificate for the distance between complete shell images after Euclidean alignment

## 1. Genuine points in both images

Let $A,B\subset{\mathbb R}^3$ be nonempty compact images, and put
$$
 \delta(A,B)=\inf_{Q\in O(3),\,b\in{\mathbb R}^3}d_H(QA+b,B).
$$
Translation, rotation and reflection are all free. Choose actual points $p_i\in A$ and $q_j\in B$ by any reproducible rule. Their material labels only identify the source of the data. A prospective registration is free to place each point close to any point of the opposite image. Make two lists of slots of total length $k+l$:
$$
  X=(p_1,\ldots,p_k,x_1,\ldots,x_l),\qquad
  Y=(y_1,\ldots,y_k,q_1,\ldots,q_l),
  \quad x_j\in A,\quad y_i\in B .
$$
If $\delta(A,B)\le e$, there is such a pair with
$$
 \big||X_i-X_j|-|Y_i-Y_j|\big|\le2e \quad\text{for every }i,j.       \tag{1}
$$
Indeed the infimum is attained. A minimizing sequence has bounded translations because $A,B$ are compact, and $O(3)$ is compact. At an optimal rigid motion, choose a nearest point for every prescribed point, in each direction. The triangle inequality gives (1) for pairs of forward slots, pairs of backward slots, and a forward with a backward slot. All slots use the same motion. No landmark invariance, convexity, curvature control or assumption about where a closest point lies is needed.

A cover by occupied closed boxes can supply a prescribed point even when its exact coordinates are unavailable: fix any actual point in that source box. In contrast every free slot must range over a cover of its **whole** image. With a triangular surface, using only vertex boxes for free slots can miss the interior of a face. The full triangle is included here. The cross-image test can use points in a depression and points on the opposite outer edge together. The R865 averages of support widths depend only on the convex hull and cannot use that information.

## 2. Certified rejection and a quantitative converse

For boxes $U=[a,b]$, $V=[c,d]$, square their coordinate distance bounds:
$$
 l(U,V)=\sum_m\max(0,a_m-d_m,c_m-b_m)^2,\qquad
 h(U,V)=\sum_m\max(|a_m-d_m|,|b_m-c_m|)^2.
$$
In any product cell for $(X,Y)$, reject when for some pair either $\sqrt{l_X}>\sqrt{h_Y}+2e$ or $\sqrt{l_Y}>\sqrt{h_X}+2e$. In integer lattice units put $2Se=p/q$ for lattice scale $S$. For integer squared extremes $L,H$ this is the exact conjunction
$$
 z=(L-H)q^2-p^2>0,\qquad z^2>4Hp^2q^2.
$$
Every split covers the parent. If all terminal product cells have a rejection, (1) is impossible and $\delta>e$. If the least rigorously rounded positive distance excess over all rejected cells is $2d$, then also $\delta\ge d$. A product that survives the allotted subdivision only records unresolved possibilities. It supplies no matching rigid motion and no upper bound on $\delta$. An unfinished frontier contributes no positive certificate by itself.

These obstructions detect arbitrary noncongruent compact images spanning three dimensions in the limit of fine sampling. More precisely, suppose a finite assignment of actual paired points has distance distortion at most $u$, both diameters are at most $D$, and the prescribed points of each image have covering radii at most $\eta_A,\eta_B$. Among the prescribed source anchors take four whose difference matrix $P=[p_1-p_0,p_2-p_0,p_3-p_0]$ has smallest singular value $s>0$. Let $T$ be the analogous matrix of their partners and $C=TP^{-1}$. The difference of squared lengths of any two paired chords is bounded by $2Du$. Polarization bounds each entry of $T^tT-P^tP$ by $3Du$, so
$$
 \|C^t C-I\|_2\le v=9Du/s^2.
$$
If $v<1$, take the orthogonal polar factor $Q$ of $C$. Both determinant signs are permitted, and $\|C-Q\|_2\le v/(1+\sqrt{1-v})$. For **each** paired slot let $P'=X-p_0$, $T'=Y-y_0$. The same three squared-distance identities bound $\|T^tT'-P^tP'\|_2$ by $3\sqrt3 Du$. Multiplying by $P^{-t}$ gives $\|C^t T'-P'\|_2\le3\sqrt3 Du/s$. Thus this one motion, with $b=y_0-Qp_0$, gives
$$
 \delta(A,B)\le\max(\eta_A,\eta_B)
       +D\,{v\over1+\sqrt{1-v}}+{3\sqrt3 Du\over s}.                 \tag{2}
$$
This converse explains why matching all direct and mixed pairs is stronger than separately matching pairwise extrema. To apply it to unresolved boxes one must bound their diameters and declare them occupied. On a product of sufficiently fine occupied boxes, select one actual point from each free box. The interval for a pair of distances has width at most the sum of the two box diameters, since each bound is attained somewhere in the Cartesian box pair. A surviving product therefore has an actual pairing with $u\le2e+4w$ if every fixed or free box has diameter at most $w$. For any $\delta>0$, sufficiently small $e,w,\eta_A,\eta_B$ would contradict (2). This is an existence statement for finite certificates at some positive threshold. The implemented fixed number of anchors, integer precision and budget need not attain that threshold. The upper bound (2) is not claimed for an unmeasured net radius.

## 3. Consumption of the complete R865 surfaces

The two inputs to the finite consumer are the actual position/face arrays in the already saved R865 unit `r865_same_upper_arrays_new_complete_bottom_two_phase_images`. Each of the two R860 material discretizations has its own R865 unit and its own pair of endpoint surfaces. No phase, face array or point correspondence between the two endpoints is inferred from a rotational symmetry. The data reader binds the provider-verified R865 input identity and the full original semantic key. Retain the whole donor ledger and its own pending operation when the new allocation is attached. No R865 support integration, cap triangulation, old Jacobian or curvature evaluation is repeated by the certificate.

On each image the first anchors are genuine vertices at the two active height extrema, the bottom of each lobe and two stationary side extrema. Distinct anchors survive tie breaking. Extra anchors can be given as an actual face index and integer barycentric coordinates. Their exact convex combinations of the native binary vertices are enclosed by directed grid arithmetic. Dense rational barycentric samples on all faces would give the finite nets in (2). The current search never assumes these six distinguished vertices form such a net. For every free slot, a deterministic binary tree first partitions the entire native face inventory. At a single-face leaf, an exact edge bisection covers that triangle by two triangles. Outward rounding covers both child vertex triples. Float estimates enter only the optional anchor selection or sorting, never the acceptance inequality. The fixed coordinate bound, integer lattice $S=2^{28}$ and local depth limit are checked by the implementation.

A native unit saves each complete search block, its ordered unresolved product stack, each rejected product address, the distinguishing pair, its direction and the exact two integer squared bounds. Saving is atomic under the existing paid book. An actual clock stop retains the next block identity, and reconstructs the stack by reading the preceding completed units. A terminal surviving fine product stops with its full address. A strictly positive registered lower bound is reported only after an empty frontier, separately for each represented pair. A continuous shell can inherit a result $d$ from the PL representatives only with separate complete approximation estimates, giving $\max(0,d-\eta_0-\eta_1)$ if the two Hausdorff errors are at most $\eta_0,\eta_1$. No continuous error estimate or whole-shell metric/reach/holding qualification is supplied by this argument. R865's analytic conditional bound for its ideal fields is separate. None of the new search units has run.
