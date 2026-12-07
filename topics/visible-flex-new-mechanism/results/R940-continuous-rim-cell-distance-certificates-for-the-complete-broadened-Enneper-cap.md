# Continuous rim-cell distance certificates for the broadened Enneper reference

Let $C$ be the complementary cap of the certified initial sphere containing the exact Enneper disk $p\leq43/40$. Write $p_i$ for a true rim mark, $P=q(1+q^2)$ for its speed in the polar angle, and $F_t$ for the rotating material immersion on the hard disk. To check the hard-point distance condition throughout $[0,T]$, it suffices to prove the initial complementary distance dominates the largest moving chord for **every pair of rim marks**. The entire initial sphere has reach at least $.4299$ after arbitrarily small relative smoothing. [Rim reduction](R940-the-full-hard-disk-length-test-reduces-exactly-to-its-rim-and-an-Enneper-circle-has-a-uniform-free-near-angle-window.md) · [Certified common initial reference geometry](R940-the-entire-analytic-Enneper-disk-and-two-real-path-barriers-belong-to-one-certified-thick-initial-sphere.md)

## Exact time and angle prices

For endpoint angles $u,v$, put $d=v-u$, $s=\sin(d/2)$ and
$$
A=4q^2s^2+4q^6\sin^2(3d/2)/9+2q^4\sin^2(d),\qquad B=8q^4s^4/3 .
$$
The squared world chord is $A-B\cos(2(u+v)+4t)$. Its supremum over the entire time interval is obtained from the interval endpoints and each interior minimum of the cosine. Replacing each of two angular stations by its cell center costs at most $2\pi P/n$ for an upper bound on the moving chord. The same allowance on an initial cap path extends a center-to-center lower estimate to the full angular rectangle. Directed coordinate evaluation and normalization of each potential also include the world rounding uncertainty at the actual centers. [All-time chord and marked amplitude](R940-two-orthogonal-alignment-branches-and-an-exact-all-time-chord-formula-shorten-the-required-Enneper-motion.md)

If a hard-disk geodesic between the marks has length at most $U$ and $U<\pi r$, that geodesic minimizes even on the whole surface. Its length bounds every later hard chord because the hard metric is fixed. If the geodesic length $L$ exceeds $\pi r$, its initial $\pi r$ segment still minimizes. The triangle inequality gives the whole-surface distance at least $2\pi r-L\ge 2\pi r-U$. Thus $U$ plus a certified future chord upper bound below $2\pi r$ also suffices. On the conformal Enneper disk a straight material segment from $z_0$ to $z_1$ has exact intrinsic length
$$
 |z_1-z_0|\left(1+\frac{|z_0|^2+z_0\cdot z_1+|z_1|^2}{3}\right).
$$
Polygonal material paths therefore give rigorous geodesic upper bounds. The injectivity estimate used here follows by approximation, the curvature bound and the total curvature of a closed geodesic. These comparisons concern individual material rectangles.

## Accounting through angular resolution 4096

The first 512-angle partition has 131,328 unordered rectangles. The initial hard-disk, monotonicity, curvature and two previously directed oblique-potential tests leave 71,006 rectangles for $T=.60$. Twelve adaptive boundary loads supplied 36 additional globally admissible tangent potentials. They reduced that count to 4,883. Repricing all 38 potentials using 811,536 physical tetrahedra, with 248,387 possible sites of the true free cap, left 4,865. Subdivision to 4096 angular cells costs no new spatial approximation. Only 1,374 of the original 131,328 rectangles still have an unsettled subrectangle for $T=.60$, and 1,921 for $T=.62$. Their unequal child counts are 73,075 and 106,371, respectively. [First angular certificate](https://github.com/Rogerhu12/math-research-public/actions/runs/47781698562) · [Thirty-six additional potentials](https://github.com/Rogerhu12/math-research-public/actions/runs/47782526454) · [Refined true tangent domains](https://github.com/Rogerhu12/math-research-public/actions/runs/47784041083) · [Whole-time angular subdivision](https://github.com/Rogerhu12/math-research-public/actions/runs/47784478918)

A separate comparison of both one-sided boundary tangent half-planes settles 37,976 of the original 71,006 pending rectangles for $T=.60$. The two certified axial barriers settle another 38 after this half-plane test. The corresponding counts for $T=.62$ are 38,218 and 12 of the original 72,089. These counts overlap the potential certificates. Actual transverse sections of the same cap settled 1,512 of the 73,075 surviving fine rectangles for $.60$ and 2,595 of the 106,371 for $.62$ before combining with the half-plane or newer potential data. [Boundary tangent proof](R940-the-outward-unit-tangent-half-planes-at-both-rim-marks-give-a-lower-bound-for-any-path-confined-to-the-closing-cap.md) · [Actual half-plane prices](https://github.com/Rogerhu12/math-research-public/actions/runs/47783175540) · [Actual transverse-section prices](https://github.com/Rogerhu12/math-research-public/actions/runs/47785608368)

## Rescaling an actual potential by its value

Let $f$ be a continuous piecewise affine scalar in a volumetric triangulation containing the cap, and partition its value range into consecutive intervals $I_k$. For every tetrahedron where the actual surface can occur, enclose the actual tangent norm of $df$ by its certified normal cone. Take $M_k$ to dominate the resulting norm for every tetrahedron whose four nodal values span a range meeting $I_k$. If $s_kM_k\le1$ for all $k$ and $s_k\ge0$, the increasing continuous piecewise affine function $H$ with $H'|_{I_k}=s_k$ makes $H(f)$ one-Lipschitz along the cap. Indeed, composition with any rectifiable surface path gives the desired derivative bound almost everywhere. On a set of positive measure spent at a level break, the scalar derivative vanishes almost everywhere. The integer implementation takes a global positive lower cutoff for the divisors, then rounds each reciprocal slope downward. Both bounds on an endpoint value are obtained by first enclosing its ambient scalar value using the full spatial derivative and the actual world-point uncertainty, then applying the monotone integer map to that interval. This also covers endpoints on tetrahedron or value-layer interfaces. [Actual value-layer implementation](https://github.com/Rogerhu12/math-research-public/blob/b9fd268e9ea8b7b7c6e14186e64b43277b89b200/topics/visible-flex-new-mechanism/scripts/r940_recalibrate_enneper_cap_material_distances_by_the_actual_tangent_gradient_on_every_potential_value_layer.py)

The 38 true fields were each recalibrated on 400 intervals of their own value range. After intersecting the angular and half-plane certificates, 71,654 fine rectangles remained at $.60$. The level maps closed another 10,338, leaving 61,316. At $.62$ the corresponding count fell from 103,892 to 94,042. The integer tangent bounds were recomputed directly on every active tetrahedron, with the parent-field interpolation exactly prolonged to the dyadic refinement. Runtime was 35.59 seconds. [Complete 38-field calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/47787998584)

## Independent world-path upper tests

An upper test used the same 33,622 directed actual zero-surface vertices and added the exact material endpoints for 94 dispersed oblique pairs unresolved by the lower certificates. Every edge of every chosen route satisfies the short-chord condition, and its true initial intrinsic length is at most $2r\arcsin(d/(2r))$ evaluated with an upward world chord enclosure. All 94 paths were tested against the actual hard chords through $.59$, $.60$ and $.62$. None yielded a contradiction. The closest tested comparison occurred for indices 1077 and 1472 on the 4096 midpoint grid. Its 19 segments have total length at most 1.321618817, and the chord at $t=.400368986$ is at least 1.316357634. This upper test supplies no lower estimate on the shortest path. [World path witnesses](https://github.com/Rogerhu12/math-research-public/actions/runs/47787174437)

## A complete quantitative initial time interval

For this same closed reference and **every** material pair on its entire Enneper disk, the initial intrinsic distance dominates its moving chord throughout $0\le t\le 3/250$. This assertion already covers the full continuous set of angles, including off-diagonal pairs beyond the near-angle interval. The macro condition concerns a much later time near $.60$.

Write $D=F_0(q,v)-F_0(q,u)$ and $d=|D|$. Let $N_i$ be the Enneper normals and $S_i$ the unit radial conormals pointing into the complement at the two feet. Define
$$
e_a=(D\cdot N_a)^2+\min(0,D\cdot S_a)^2,\qquad e_b=(D\cdot N_b)^2+\max(0,D\cdot S_b)^2 .
$$
For a path in the complement the sine of the initial steering angle relative to $D/d$ is $s_a=\sqrt{e_a}/d$. At the other end, with the reversed chord, it is $s_b=\sqrt{e_b}/d$. If $d\ge2r$, the two steering windows of true lengths $r s_a,r s_b$ fit without overlap. For $s=\sin\alpha$, their individual losses in projected travel are at least
$$
 r\int_0^s(1-\cos(\alpha-x))\,dx\;\ge\;r(s-\sin s)\;\ge\;(19/120)r s^3 .
$$
The future chord can exceed the initial chord by at most $2BT/d$, since its square varies by at most $4BT$. Thus the single algebraic comparison
$$
 (19/120)r(e_a^{3/2}+e_b^{3/2})>2BTd^2
$$
suffices for an angular pair through time $T$. The angle cap uses the actual outward tangent half-planes and the proved turning estimate for the complementary geodesic. [Endpoint turning estimate](R940-the-outward-unit-tangent-half-planes-at-both-rim-marks-give-a-lower-bound-for-any-path-confined-to-the-closing-cap.md)

The midpoint angle modulo quadrants and the nonnegative half-difference up to $\pi/2$ are each represented by $c=(1-a^2)/(1+a^2),\ s=2a/(1+a^2)$ for $0\le a\le1$. Only integer interval arithmetic with denominator $2^{50}$ is needed. If the half-difference parameter is at most $.14$, the whole separation is at most $4\arctan(.14)<.56$ and the existing local estimate applies. For $r=4299/10000$ and $T=3/250$, 265,068 boxes were examined. The final partition consists of 32 near cells and 132,504 directly positive cells, with depth at most 22 and zero unresolved cells. Every direct cell also proved $d>2r$. The smallest retained lower bound on the displayed algebraic slack was $182188139/2^{50}$.

The strict sign has a geometric explanation. Write $z_a,z_b$ for the complex material feet, $\delta=z_b-z_a$ and $w=1+q^2$. Direct evaluation gives
$$
w N_a\cdot D=w\Re(\delta^2)+\tfrac23\Re(z_a\overline\delta^3),\qquad
w N_b\cdot(-D)=w\Re(\delta^2)-\tfrac23\Re(z_b\overline\delta^3).
$$
The sum is $(2w-2|\delta|^2/3)\Re(\delta^2)$. For $q<\sqrt3$ the coefficient is positive. If both normal terms vanish for distinct equal-radius feet, first $\Re(\delta^2)=0$, then $z_a\overline\delta$ is real. The points are antipodal on a material diagonal, where the straight segment between the two world points runs into the hard disk at both ends. Consequently no nontrivial rim chord satisfies both outward boundary half-planes with zero steering loss. The nonlocal compact set has a uniform strict gap. The integer comparison supplies its explicit time interval for $q=43/40$.

[Exact integer verification source](https://github.com/Rogerhu12/math-research-public/blob/5668661b513203ac2ad51da4086c2281d8fd6f49/topics/visible-flex-new-mechanism/scripts/r940_bound_the_full_early_material_motion_of_the_Enneper_rim_by_rational_endpoint_tangent_half_planes.mjs)

The eight new two-ended boundary loads on the refined domain used 101,075 potential nodes and all 248,387 potentially active tetrahedra. The 24 retained integer potentials cleared 1,576 of the 4,865 remaining coarse rectangles through $.60$, leaving 3,289 under this comparison alone. The most demanding first targeted pair, coarse stations 154 and 368, attained the directed center distance lower bound 2.899468994. Its complete-cell price was 2.902265168. The fine angular margins can be checked separately. [Actual refined-domain solves](https://github.com/Rogerhu12/math-research-public/actions/runs/47784748686)
