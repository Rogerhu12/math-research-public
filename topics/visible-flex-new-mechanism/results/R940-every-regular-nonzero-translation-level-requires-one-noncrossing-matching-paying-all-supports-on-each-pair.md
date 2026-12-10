# Every nonzero regular level needs a noncrossing matching, not merely positive totals

Use the [supported quarter](R940-each-vertical-translation-level-must-pay-both-intercept-supports-and-the-axis-height-from-its-own-crossings.md), $P>0$ in its interior, continuous six fields through its boundary, and the [open discrete chart](R940-the-pole-uses-two-sheets-so-each-mirror-that-needs-an-interior-unit-crossing-costs-another-pair.md) there. Assume the nonconstant case. Set $f=t_3$, $u=-\omega_3$, $W=(\omega_1,\omega_2)$, $G^h=(t_2,-t_1)-hW$. The ordering $(f,u)$ has positive orientation. The values of $f$ on the two radii are zero. Let $v\ne0$ be regular for the piecewise $C^1$ oriented rim and not a junction value. Denote the positive and negative crossings by their signs of $f'$.

For any finite list of distinct such levels, pool their crossings in angular order. There is a **single** perfect matching by noninterlacing pairs of opposite signs at equal levels. This includes noninterlacing between pairs belonging to different levels. On **each** oriented pair (positive to negative), write $\Delta$ for the final value minus the initial value. Then
$$
 \Delta u\ge0,\qquad \Delta G_i^{h_-}\ge0,\qquad \Delta G_i^T\ge0,\qquad
 {\Delta G_1^{z_1}\over a_1}+{\Delta G_2^{z_2}\over a_2}\ge\Delta u ,
$$
with $h_-$ the minimum rim height, $T$ the true polar height and $(a_i,z_i)$ the marked rim intercept and height. Any common lower bound on $T$ between $h_-$ and $T$ can be used in the second height test. Summing over pairs gives the old inequalities. In particular no stratum with four or more crossings may trade one failing pair against another unless there is a different valid **simultaneous** matching.

## The actual level lines

First avoid the at most countably many images in the $f$ coordinate of the isolated branch points of the planar quasiregular chart. Every interior level component is a one-manifold, on which $u$ is a local coordinate. Orient by increasing $u$. A circle is impossible. On each open interval $u$ is strictly increasing and bounded. Each end must leave compact subsets of the interior: at an interior limit point the inverse chart continues the level. Its cluster set is connected by nested compact closures of tails, so it is a single point of the finite set of boundary crossings. The two ends are distinct by strict increase.

Distinct components cannot have the same two ends. Their union would bound a subdisk with constant boundary $f$, impossible by the interior openness of the chart. Thus there are finitely many components. Each crossing is approached from the interior by the intermediate value theorem on successively smaller inner arcs.

At each crossing the number of incident arcs is odd. Indeed the ordered sectors between the finitely many incident arcs have alternating signs by the interior chart, and the two extreme signs on the rim are opposite. One may use the planar subdivision by the finite embedded graph consisting of the closed level arcs and the boundary; this argument uses neither rectifiability nor a boundary inverse.

Exclude another countable set of levels. A point incident to at least three arcs contains a topological triod in the closed planar quarter. Triods from distinct levels are disjoint. There are at most countably many disjoint triods: for a given one choose three disjoint small closed rational disks about its three tips, missing the center and the other arms. The same triple cannot work for three disjoint triods. Truncate each arm at its first hit of its designated disk and join these hits radially to the three disk centers. This would embed the nonplanar graph $K_{3,3}$. Consequently at all remaining levels every crossing has exactly one incident arc. The arcs are disjoint and cannot interlace. Their increasing orientation starts at a positive crossing, since the positive $f-v$ side is on the right in the $(f,u)$ chart and the rim is positively oriented.

## Payment along a single component

Let $g$ be any one of $G_i^{h_-},G_i^T$ or $G_1^{z_1}/a_1+G_2^{z_2}/a_2-u$. By the pointwise Jacobian and support inequalities in the [level calculation](R940-each-vertical-translation-level-must-pay-both-intercept-supports-and-the-axis-height-from-its-own-crossings.md),
$$
 df\wedge dg\ge0
$$
throughout the interior in the measure sense. On every local chart rectangle the continuous function $\widehat g=g\circ(f,u)^{-1}$ is nondecreasing along **each** vertical segment. Indeed for any nonnegative smooth test function $\psi$ of compact support in that rectangle, the area formula and weak integration by parts give
$$
 -\iint\widehat g\,\partial_u\psi\,df\,du
 =-\int g\,df\wedge d(\psi(f,u))
 =\int \psi(f,u)\,df\wedge dg\ \ge0.
$$
All pullback integrals are inside the chosen inverse patch; products use only locally square integrable first derivatives. The area formula here is for the orientation-preserving locally quasiconformal homeomorphism on that patch. Alternatively obtain the change of variables for a smooth target test by the signed degree formula, then uniformly approximate the continuous integrand with compact support. Distributional monotonicity passes to every vertical segment by local mollification and continuity.

Follow the component by its increasing $u$ coordinate and take endpoint limits. This proves all inequalities on the same pair. Finally approach any of the originally specified regular values by the generic ones. The finite ordered crossing list varies continuously without collision. For several distinct levels choose such sequences simultaneously, retaining their order. Arcs on different levels are disjoint because they have different $f$ values. Along a subsequence the combined matching pattern is constant, so both the noninterlacing and the non-strict bounds pass to the requested values. No conclusion about a singular level is needed.

## Usable finite test

On an affine six-field polygon between consecutive distinct vertex levels every candidate crossing is affine in $v$. For each opposite pair intersect the six affine nonnegative half-lines with that slab. For an interval of the ordered crossing list, pair its first vertex with each odd-offset opposite vertex. Intersect the allowed set of the pair with the feasible sets on the inside and the remaining suffix, and take the union over choices. The empty list allows the whole slab. This recursion is exact for the polygon test, by noninterlacing. For any finite set of specified levels use the pooled crossing list and require the two endpoints of every pair to have the same level. One may also minimize the largest of the six shortfalls over these matchings at a fixed regular level by replacing union with minimum and intersection with maximum. None of these combinatorial tests converts a floating point polygon into an enclosure of a continuous development.
