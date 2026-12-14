# A continuous symmetric shape path forces an exact isometry of its endpoint metrics

Let $H$ be a finite group acting by the same material diffeomorphisms on a compact manifold $M$. Suppose there is a sequence of physical motion families with induced metrics $G_{n,t}$ for $0\le t\le1$. The group $H$ acts isometrically on every $(M,G_{n,t})$. The intermediate physical images may change arbitrarily with $n$. The initial and final metrics tend uniformly in the same material coordinates to positive definite metrics $g_0,g_1$. Assume $\operatorname{Isom}(M,g_0)$ is a compact Lie group. This holds for the sphere metrics considered below, for example by centering a conformal parametrization and using the resulting closed subgroup of $O(3)$.

Suppose that, for some continuous material reparametrizations $\phi_{n,t}$ and time-independent metrics $h_n$,
$$
 (1-e_n)h_n\le\phi_{n,t}^*G_{n,t}\le(1+e_n)h_n,\qquad e_n\longrightarrow0 .
$$
**There must be an exact isometry $I:(M,g_0)\to(M,g_1)$ commuting with each specified element of $H$.** The endpoint conclusion allows the metrics $h_n$ to vary and does not require compactness of the intermediate second fundamental forms.

### The finite group along the whole path

Compose on the right by $\phi_{n,0}^{-1}$ and transform $h_n$ accordingly. Then $\phi_{n,0}$ is the identity. The conjugated action
$$
 \rho_{n,t}(h)=\phi_{n,t}^{-1}h\phi_{n,t}
$$
acts on $g_0$ with both Lipschitz constants bounded by $1+o(1)$ uniformly in $t,h$. Indeed compare $\phi_{n,t}^*G_{n,t}$ with $G_{n,0}$ through the same $h_n$, and use the uniform convergence to $g_0$. All conjugated maps, including their inverses, therefore lie uniformly close as $n\to\infty$ to exact isometric representations of $H$ on $(M,g_0)$. Otherwise select violating times. By Arzelà–Ascoli the finite list of maps has a simultaneously converging subsequence. The limit maps are isometries, with exact inverses and multiplication relations. Here proximity of representations means the largest uniform distance between corresponding maps for $h\in H$.

Write $G=\operatorname{Isom}(M,g_0)$. Each orbit of the identity component $G^0$ acting by conjugation on $\operatorname{Hom}(H,G)$ is open. To see this, take two nearby representations $\rho,\sigma$. The transformations $u\mapsto\sigma(h)u\rho(h)^{-1}$ form an isometric action on $G^0$ for a bi-invariant Riemannian metric induced by an $\operatorname{Ad}(G)$-invariant inner product. They preserve this component because each $\sigma(h)\rho(h)^{-1}$ belongs to it. The orbit of the identity lies in a sufficiently small metric ball. The sum of squared distances to the orbit has a unique global minimizer: it has strictly positive definite Hessian near this ball, and the triangle inequality confines every minimizer to a slightly larger ball within that same convex neighborhood. This minimizer is fixed by the action, hence conjugates $\rho$ to $\sigma$ in $G^0$.

The representation space is compact in $G^{|H|}$. Its open conjugacy orbits are compact, so there are finitely many, with positive pairwise separation. This also holds in the topology of uniform convergence on $M$, in which $G$ is a compact group. The path $t\mapsto\rho_{n,t}$ begins at the original representation and is continuous. Uniform proximity to the union of these separated compact sets keeps it near that single orbit throughout the path. At $t=1$ the material maps and their inverses have a limiting isometry $I_0:(M,g_0)\to(M,g_1)$ after passage to a subsequence, using endpoint convergence. The representation $I_0^{-1}h I_0$ is in the original conjugacy orbit. Composing $I_0$ on the right with its conjugating isometry gives the asserted $I$. In particular no discreteness assumption on $G$ is needed.

The same proof allows the material representations themselves to vary continuously with $t$. Write them as $\eta_{n,t}:H\to\operatorname{Isom}(M,G_{n,t})$. It suffices that the two labelled endpoint representations converge uniformly to $\eta_0,\eta_1$. Apply the argument to $\phi_{n,t}^{-1}\eta_{n,t}(h)\phi_{n,t}$ after the same initial normalization. The resulting isometry satisfies $I\eta_0(h)=\eta_1(h)I$ for every $h$. In particular an embedded movie invariant under the three fixed ambient reflections has the required time-continuous actions by pulling back those labelled reflections through each physical embedding. No choice of a common equivariant parametrization of the intermediate images is required.

### The sphere with three coordinate mirrors and an axis exchange

Suppose the three mirrors form the eight material octants, with $H=(\mathbb Z/2)^3$. Suppose the terminal position is the initial position composed with a material exchange $J$ and an ambient isometry, where $J$ swaps the first two mirrors and preserves the third. Then $g_1=J^*g_0$. The isometry $U=JI$ of $g_0$ exchanges precisely the designated pair of mirrors. Compose $U$ with a member of $H$ to preserve one chosen open octant. The new $U$ still implements the same permutation because $H$ is abelian. Its square fixes each of the three axial vertices of the octant, and it preserves orientation. An orientation-preserving conformal automorphism of the sphere fixing three points is the identity. Thus the initial surface metric must admit an actual **involution** exchanging its labelled axes. This is a requirement on the entire initial metric.

In particular the Gaussian curvatures at its $x$ and $y$ axial vertices must agree. For the spatially $C^2$ embedded spheres here, the continuous intrinsic Gaussian curvature is preserved by a distance isometry, equivalently by invariance of curvature measure and area measure. The signs chosen for the axial vertices have no effect, by the coordinate reflections. Any continuous labelling of exact isometric realizations satisfies the same conclusion by the constant sequence argument.

### A required initial curvature change on the eleven-patch input

For the actual eleven-patch sphere the two initial axial curvatures are $8.32758101$ and $.93493871$ to the displayed precision. The twelve-patch sphere agrees nearby. Under the [physical calibration of the three entire mirror arcs](./R940-calibrating-the-three-complete-mirror-arcs-on-the-macroscopic-eleven-patch-motion.md), they still differ by more than $7.39$. In fact on axis $i$ the outward normal is parallel to the axis. The area and normal transformation under $D_\alpha$ give
$$
 K_{\rm new}=\frac{K_{\rm old}}{(\det D_\alpha)^2|D_\alpha^{-T}N|^4}
          =e^{2(\alpha_i-\alpha_j-\alpha_k)}K_{\rm old},\qquad
 \|\alpha\|_\infty<36\cdot 10^{-6}.
$$
[Interval evaluation of the original axial curvatures](./R940-three-nonconstant-mirror-curvatures-and-one-changing-arc-force-a-physical-shape-correction.md#checks-on-the-physical-positions).

Consequently a sequence preserving either of these pairs of physical endpoint metrics, its three mirrors and the endpoint exchange has a strictly positive refinement floor, even when the intermediate surfaces and all material maps are free. Exact matching of all three mirror lengths removes the earlier arc-length obstruction and leaves this endpoint obstruction. The argument also covers endpoints converging uniformly in their metrics to that same pair.

There is a quantitative requirement for a new **exact** candidate which changes the initial shape. Assume all old and new absolute principal curvatures at those two labelled axes are at most $3.35$. Sort each pair of signed physical principal curvatures using the outward normal. If their largest entrywise change across the two feet is $d$, the change in each product is at most $2\cdot3.35d$. Making the two products equal requires $4\cdot3.35d>7.39$, hence $d>.5514$ at some axial foot. The same conclusion applies to the limit of an initially $C^2$-compact sequence with that curvature bound and nondegenerate embedded limit. This estimate is in physical curvature units and does not presume a pointwise curvature bound from a small metric error at one finite tolerance.

The result leaves open initial-position changes which alter the axial two-jets, a different endpoint relation, and paths which break the common reflection action. A physical construction with flat open mirror strips has zero Gaussian curvature on all six axial neighborhoods and therefore clears this particular pair-of-values test. The full initial exchange symmetry and the common metric on the moving complementary disks remain independent conditions.
