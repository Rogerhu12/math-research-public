# Only collisions of peak directions matter in the compact spatial limit

**Proved.** Retain the [fixed middle problem, strict margins and graph limit space](./R940-a-positive-limiting-error-forces-spatial-oscillation-of-the-stretch-tensor.md). If $e_*>0$ is the limiting best error, let $K$ be the compact set of limiting graphs of near-maximizing individual poses. Graph points are $(z,C)$ with $C=dY\,g^{-1}dY^t$ before passage to the limit. For $\mathcal G\in K$ let
$$
 \mathcal L_\sigma(\mathcal G,z)=
 \{\mathbb R u: |u|=1,\ Cu=(1+\sigma e_*)u
                          \text{ for some }(z,C)\in\mathcal G\}.
$$
Use unoriented spatial lines. In the compact space of $(\mathcal G,z)$ with $z$ on the underlying surface define
$$
   D=\{\mathcal L_+\ne\varnothing,\ \mathcal L_-\ne\varnothing\},
       \qquad
   B=\{\text{for some sign }\mathcal L_\sigma
                         \text{ contains two distinct lines}\}.
$$
Then at least one of the following holds:
1. At a member of $D$ the two signs have a common line. In particular two matrices at the same foot differ in operator norm by at least $2e_*$, a full reversal of extremal strain in one spatial direction.
2. $D\cap\overline B\ne\varnothing$, where the closure is in the joint space, so the graphs at the branching points are allowed to vary.

In particular, arbitrary oscillations off the two-sign region do not suffice to maintain a positive limit. Even above a simultaneous point the two limiting signed directions can be **nonorthogonal** if they are distinct and unique and there is no nearby branching as above. There is no continuity requirement on the values of the nonextremal eigenvalues at such a point.

## Separation just on peak tests

Suppose both alternatives fail. The graph of each signed line relation is compact by passing to convergent matrix subsequences. Thus $D$ is compact. In an open neighborhood of it there is at most one line per sign. At $D$ the two lines are transverse with uniformly positive angle by compactness. Near each of its points the two signs, whenever present, lie in prescribed small cones about the corresponding two reference lines. This holds also for graphs varying in $K$. All signed lines lie in the tangent plane to the projected limit surface by the uniform tube argument.

For each $\mathcal G\in K$ separate directly on the compact set of triples $(z,\mathbb R u,\sigma)$ of its peak tests. They test a spatial displacement and added squares by
$$
              \sigma(1+\sigma e_*)\bigl(2u\cdot DW(z)u+Q(z)(u,u)\bigr).
$$
Use squared terms supported only in the above neighborhood, with support incidence required on this one graph at first. More explicitly the slice of $D$ in this graph is covered by finitely many balls with closed products of graph neighborhoods and closed balls inside the no-branching region and with the stated line cone bounds. Use small balls within their union away from the mirror walls, with orbit copies in the symmetric case. The spatial derivative of a scalar phase may be any constant covector. We will use the random normal construction, which does not divide by its values on either line.

If no strict inequality is available, the separating positive measure is in equilibrium for all spatial displacements. In the chosen balls away from the mirrors, the signed direction tensor is positive semidefinite by the squared tests. A negative slot there is either alone or transverse to the only possible positive line. Thus no negative mass is possible there. A farthest support point must have both signs by the one-sign radial test. The same local cancellation as in the [spatial release proof](./R940-spatial-rank-one-release-for-a-merely-C1-limiting-parametrization.md) now applies. We record the details affected by using lines from possibly different matrices.

At the farthest point on a mirror each unique signed line is fixed by reflection as an unoriented line. Hence one is tangent to the fixed curve and one perpendicular; independence suffices. On nearby mirror points carrying that sign the choice persists by the cone bounds. The test with a defining coordinate times a shrinking cutoff shows that a transverse slot has no mass on the mirror, since the two spatial forces are independent wherever both occur. At an intersection at most one fixed curve can carry the negative sign. If it does, project the divergence onto its fixed spatial normal. The negative slot contributes zero. The positive spatial line remains uniformly transverse with its projection onto that normal bounded away from zero at positive slots. Consequently the positive mass of a strip of width $s$ is $O(s)$ by the same projected one-dimensional measure estimate. Its component parallel to the mirror tends to zero uniformly at such slots approaching the mirror, by compactness and the reflected line property. Cutting off across the mirror shows the two fluxes vanish separately in divergence. The argument uses line fields only on their own closed supports: all fluxes involve the unoriented square of the spatial unit vector, with its material preimage by the differential of the inclusion in a chart. No extension of an eigenframe through a multiply valued matrix field is needed. This contradicts the two separate radial tests. If there is no mirror through the point the contradiction is immediate.

## Realizing the finite cover with oblique directions

Strict signed inequalities at a graph persist for near-peak tests on nearby graphs by compactness. Take the finite graph cover, supported weights and taper as in the spatial oscillation proof. Keep each closed allowed set sufficiently small that its amplitude incidences in $K$ remain in the joint no-branching region with the small line cones. There is a uniform positive lower bound on the angle between the two signs at such incidences where both are present.

Apply short-line selection and normal displacement with the same finite field list. The change in the primitive construction is as follows. At an active incidence in the joint compact space freeze a pair of unit vectors $a_1,a_2$ representing the two signed lines there. If one sign is absent choose any orthogonal complement to the other in the tangent plane. At a nearby peak the sign that was absent cannot arise on shrinking neighborhoods by compactness. Let $a^1,a^2$ be the dual pair in the span, with $a^j\cdot a_k=\delta^j_k$. Use
$$
     Z_a(z)=\tfrac12\sum_{j=1}^2 a^j\int_0^{Lh}
       (1-s/(Lh))\,\bar E(z+s a_j)(a_j,a_j)\,ds .
$$
The directional derivative calculation of the [short primitive theorem](./R940-pointwise-metric-control-from-short-primitives-near-a-C1-compact-set.md) is identical by duality. Its bounds increase by at most a fixed factor depending on the lower angle bound. Choose the direction tolerances after that factor and the averaging length ratio are fixed.

Cover the joint compact active peak incidences by finitely many smaller products with the desired signed direction accuracies on their larger products. This is possible because each present sign is unique. A sequence of failing near-peak tests approaching a product center would converge along a subsequence to a peak line of the wrong direction or the absent sign. The partial partition used in the oscillation proof now realizes the required diagonal estimates directly on the **tested near-peak directions**. For clarity, the old unit test is represented by a unit tangent $u$ with value $\sigma(u^t C u-1)$, and the metric change is evaluated at $C^{1/2}u$. In a sequence approaching a peak this latter direction after normalization has precisely the same limiting line as $u$, since the limiting vector is an eigenvector. This argument does not require a uniform spectral gap in the approximants. Where a product cutoff acts outside the active supports the fluctuation is zero and the same partial partition estimate applies. Where no product acts and the fluctuation is zero no diagonal check is required.

This proves the same uniform improvement estimate on all high tests as in the oscillation proof. The choice of neighborhood, error cutoff and common $h$, preservation of the geometric margins and polynomial approximation are unchanged. This contradicts $e_*>0$. In the first alternative the matrix difference follows simply by evaluating on the common unit direction. In the second there is no claimed uniform lower bound on the angle between the two lines of the same sign.
