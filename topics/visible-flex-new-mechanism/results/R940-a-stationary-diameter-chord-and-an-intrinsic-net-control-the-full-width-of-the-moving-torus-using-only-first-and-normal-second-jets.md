# A second-order diameter bound from an intrinsic material net

Let $S$ be a compact complete $C^2$ embedded surface without boundary and suppose all principal curvatures have absolute value at most $B$. Let $P\subset S$ be finite and suppose each point of $S$ is within intrinsic distance $\ell$ of $P$. Then
$$
 \operatorname{diam}_{\mathbb R^3} P
 \ \le\ \operatorname{diam}_{\mathbb R^3} S
 \ \le\ \operatorname{diam}_{\mathbb R^3} P+B\ell^2.
$$
This uses an intrinsic covering net, whose size can be certified using a known material parametrization. The inequality controls the entire extrinsic diameter even when the surface has high genus.

Take a diameter pair $p,q$, and its unit chord direction $v=(p-q)/|p-q|$. Each foot is stationary for the respective support functional, so $v$ is orthogonal to both tangent planes. Along a unit-speed shortest geodesic from either foot to its nearest net station the absolute second derivative of $v\cdot X$ is bounded by $B$, with first derivative zero at the foot. This gives a support loss at most $B\ell^2/2$ at each end. The difference of the two station projections is at most their Euclidean distance, proving the upper bound. For $C^2$ embeddings the first variation and the continuous ambient normal curvature suffice along the minimizing geodesic.

For the current torus, the two forms $G\pm\mathrm{II}/2$ give the preliminary bound $B=2$. The proof requires only the normal part of the second spatial derivative. On a rectangular material subpatch, a coordinate path to its center has length bounded by half the sum of the two side lengths times the corresponding suprema of $|F_u|$ and $|F_v|$. The implementation refines both conditions until $\ell\le3/125$. It encloses the actual physical position of each subpatch center using the frozen rational polynomial nets and the directed bounds for every following world transform. An integer spatial tree maximizes the pair-distance upper bound of all the resulting boxes. All box comparisons and squared distances use 128-bit integer arithmetic. The term added to the resulting diameter upper bound is $2(3/125)^2=0.001152$.

The [physical covering program](../scripts/r940_certify_the_complete_initial_torus_diameter_using_stationary_diameter_feet_and_a_directed_intrinsic_cover.py) and [directed subdivision and integer diameter evaluation](../scripts/r940_certify_the_complete_initial_torus_diameter_using_stationary_diameter_feet_and_a_directed_intrinsic_cover.cpp) operate on the complete changed initial surface. The independent short bound on the original third world's two macroscopic motions remains [available separately](R940-the-three-step-physical-torus-has-both-macroscopic-motions-at-the-same-time-for-its-two-actual-released-markers.md). A numerical net without physical covering, normal-curvature and position enclosures does not provide this diameter certificate.
