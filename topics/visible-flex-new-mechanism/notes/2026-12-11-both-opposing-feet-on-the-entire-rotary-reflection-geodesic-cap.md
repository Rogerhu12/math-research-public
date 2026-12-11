# The first entire polar field on the height geodesic with both opposing feet

The [script](../scripts/r940_one_free_lid_on_a_sinusoidal_geodesic_with_an_exact_order_four_rotary_reflection.py) and [parameters](../computations/20261211-rotary-reflection-on-the-geodesic-and-its-unique-free-lid.json) for run 48702279396 start from the [analytic geodesic](../results/R940-a-sinusoidal-closed-geodesic-with-a-thick-analytic-belt-carries-the-full-amplitude-by-height-alone.md). All three stages prolong the same actual polar field. The assumed radial metric is varied with the field. The seam has $K=.25$ and the meridian length scale at its initial end is $1.42$. Angles use $x=4u/\pi$. At the common edge the factor $q$ in the analytic description satisfies
$$
 (\log q)_x=2(\pi/4)c^2\sin(2u)\cos(2u)/q^2.
$$
The earlier implementation used twice this value in differentiated seam data and is discarded. In this run the independently differentiated boundary arrays differ by at most $.00000813$ from the physical two-jets on the test indices. The field uses a literal correction for these differences. We obtain $c=.413327922775943$, $p=.83701727737404$ and initial focal ratio $.74047369$.

The problem uses one actual cap and its reflected partner. For the reflected partner one may exchange the two horizontal coordinates and negate height because both vertical mirrors are present. All horizontal signs enter the distance tests. At every training stage use the support of the union for the span cost. With $R=.215$, take each sampled $P=X+hN$ on the first cap in turn, $h=\pm R$, against the nearest point among $Q=Y-hM$ on all copies, including the starting cap. Charge the positive part of $R-|P-Q|^2/(4R)$. For variation of the position let $D_i$ be the tangent vectors dual to the two coordinate derivatives. The derivative of $P$ contracted with $L$ is
$$
 L\cdot\delta X-h\sum_i (D_i\cdot L)(N\cdot\delta X_i).
$$
Each competing foot gets its own differential after undoing its orthogonal transformation. Individual nearest choices enter as active branches.

|stage|spectral peak|focal|minimum area factor|pole height|largest across chord|across tangent-ball ratio|
|---:|---:|---:|---:|---:|---:|---:|
|0|0.5244959|1.3819369|0.7373174|1.0410169|2.1761401|1.1879911|
|1|0.4372177|1.2534394|0.8017142|1.0290278|2.1534265|1.0563089|
|2|0.4220065|1.1543559|0.8000125|0.9938723|2.1623679|1.0339253|

The checks of the full two-by-two Gram and both principal curvatures use 94994 sites per disk. The cross distances and unilateral tangent-ball quotients use separate clouds. At the last stage the sampled one-cap radius falls to $.18721245$ even though the seam focal ratio has ample room. The worst spectral sample is inside, at radial parameter $.32830$ and $x=.783203125$. The largest across chord already exceeds $2.15$. No stage meets the requested accuracy or thickness.

The first directional residual check gives relative discrepancy below $10^{-9}$. The second and third vector checks give order-one discrepancies. The implementation appends contact residuals in active-set order, which can change in these differences. We therefore do not use the latter linearizations as validated estimates. Keep the physical feet but assign each test point and each sign its own fixed row for comparing derivatives and varying the waist.

Output SHA-256, geodesic-lid-0.npz through geodesic-lid-2.npz respectively

- e695f82865a65223dd70b8ebd61da77dbef03c2604485ca567e98d2640bca8f6
- f7df6651a3977ff598974b0d7408e114cadcdc8554a8f0a0248533ab85970cd2
- b09e8c2a59895fca4ae53a0f5ad8191e3a299d4b5e7878ca3e4d06664c4259e2
