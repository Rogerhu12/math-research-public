# The three high test regions of the 75.4 ppm sphere are separated from its limiting reach

**Proved with interval arithmetic.** Take the [453-pair physical update](./R940-lower-material-errors-on-every-pair-of-the-142-link-motion-by-opening-the-exterior-regions.md#joint-positions-across-the-old-support-boundary-at-754-ppm) and its one smooth comparison. This statement concerns that physical motion specifically. It uses neither the later 1034-pair change nor the polynomial initial sphere from the variational alternatives.

Let $K$ be the material union of the closed pairs
$$
              (48,71),\qquad(54,76),\qquad(55,76)
$$
with all their reflections. All points requiring more than 75.25 ppm in that comparison, if any, belong to $K$. Let $Y_t$ be the actual positions, $M_t$ their unit normals and
$$
 r_*=\min_t\operatorname{reach}(Y_t),\qquad
 Q_t(p,q)=\frac{2|M_t(p)\cdot(Y_t(q)-Y_t(p))|}
                    {|Y_t(q)-Y_t(p)|^2}\quad(p\ne q).
$$
Then
$$
 .298749\le r_* < .299122,\qquad
 \sup_{\substack{p\ne q,\ t\in[0,1]\\p\in K\ \mathrm{or}\ q\in K}}
                  Q_t(p,q)<\frac1{r_*}.                               \tag{1}
$$
Thus the entire material region left above the 75.25 ppm level in the certificate has uniform slack for the sharp whole-motion normal chord test. The latter strict gap also holds on a sufficiently small open neighborhood of $K$. The 75.25 level is an upper-bound classification. This proof does not require that the optimal comparison still exceeds that level.

## Two focal estimates on the actual motion

[Script](../scripts/r940_true_focal_separation_over_the_three_high_pairs_and_their_closed_angular_neighbors.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/dee9490851ba09605af7d1276068fac7d30dc483/.github/workflows/angular-projection-at-seventeen-spheres.yml) at dee9490851ba09605af7d1276068fac7d30dc483, [run 49343852132](https://github.com/Rogerhu12/math-research-public/actions/runs/49343852132), job 151846176489. Restore the four archives in the 453-pair proof. The run checks the component vertex hashes and reconstructs all 453 supports over the original 689-pair position before evaluating any derivatives. Archive 16788945653 has SHA-256 dc5c1a4ea789ce66b9deb78617808c5e038a7330ac54b3afb8c41de00bda01ca and global-focal.json has SHA-256 149461890c294f36001be6783b33dff948f2cbb962dae54105431c5ab772b5d1.

Take the 21 closed pairs obtained by including each immediate angular, meridional or diagonal neighbor of $K$. For each side of each pair use the same verified two signed focal matrices as in the original proof at radii $.299,.300,.305,.315,.340,.38,.46,.6,.9$ in sequence, keeping the last complete success before any failure. The test covers all 43 affine links and 28 true cubics for that side, then the symmetry and time exchange cover the motion. Both physical sides are tested independently. The six results on $K$ are as follows.

| Pair | First radius | Leaves | Reflected radius | Leaves |
|---|---:|---:|---:|---:|
| $(48,71)$ | .300 | 182 | .38 | 104 |
| $(54,76)$ | .300 | 158 | .38 | 170 |
| $(55,76)$ | .300 | 157 | .38 | 118 |

In particular both absolute principal curvatures throughout $K$ are at most $1/.300$. Across the full 42 sides, five had their last successful test at .299, twelve at .300, four at .305, eight at .340, eleven at .38 and two at .46, using 4122 accepted leaves in the retained tests. Failure at a larger radius gives no converse statement.

For an upper witness take the initial pose at the left angular end of cell $85$ on meridian span $53$, with local meridian coordinate $9/20$. Evaluate the five true first and second derivative vectors from the same focal polynomials by taking local angular argument $-1$ and the six degree-five meridian Bernstein weights at $9/20$. In their common frame let $E,F,G$ and $e,f,g$ be the two forms, $D=EG-F^2$ and $T=Ge+Eg-2Ff$. The reciprocal maximum absolute curvature is
$$
        \frac{2D}{|T|+\sqrt{T^2-4D(eg-f^2)}} .
$$
The normal is computed from the first two vectors. Extra tangential terms in the second derivatives vanish against that normal. Directed evaluation gives
$$
       [\,0.2991213333420257846844700\ \mathord\pm\ 7.04\cdot10^{-26}\,].
$$
The script also records the stricter trial comparison with $.299$, which this witness does not meet. The upper bound $.299122$ suffices.

## Excluding nonlocal contact with either endpoint in the high regions

The original position tube applies to the whole 453-pair movie. In particular it gives the lower bound in (1), and the [anisotropic transversality calculation](./R940-an-anisotropic-linear-flow-gives-a-larger-position-and-normal-window-on-all-142-links.md#transfer-inequality) gives, for $L=\operatorname{diag}(1,1,.0491648)$,
$$
              M_t\cdot L(Y_t-.30 M_t)>0 .
$$
Indeed the movement bound $.00014$ lies below the position-only window $.0002174$. Thus $M_t\cdot L(Y_t+s M_t)>0$ for every $|s|\le r_*$. Use the continuous outward normal here.

If the strict supremum gap in (1) failed, take a converging sequence of times and both material arguments with one endpoint in $K$. The sharp normal chord test gives $Q_t\le1/r_*$ everywhere. Coalescing endpoints in the limit are impossible by uniform spatial $C^2$ regularity, regularity of the parametrizations, and the focal inequality on $K$. Otherwise one obtains an empty open ball of radius $r_*$ touching the limiting pose at both endpoints. Its center lies on both normal lines.

When the endpoints are closer than $2r_*$ the [midpoint projection argument](./R940-the-reach-obstruction-for-a-fixed-metric-carries-positive-one-dimensional-measure.md#the-non-diametric-contact) gives the whole shorter ball arc on the sheet. This arc has curvature $1/r_*$ in the surface normal direction at both ends, contradicting the focal inequality at the endpoint in $K$. At distance $2r_*$, the two outward surface normals are opposite because the open ball lies in one component of the complement and has the same side at both smooth contacts. Both normals would have positive scalar product with $L$ applied to the same center, which is impossible. This proves (1). The same compactness argument applies to endpoints tending to $K$.

The argument concerns the minimum reach over **all** times. It does not compare every individual pose's own sharp radius with the strain at that pose, and transferring the gap to a new minimizing sequence would require further estimates.

## The near-limiting label still requires more than 72.9366 ppm

Use [the pointwise derivative reconstruction](../scripts/r940_enclose_the_three_actual_gram_entries_on_every_link_at_a_near_limiting_focal_point.py) at efa34bcb6cd6b1c0380eb05ac8a6ec38ab7f60ea with [its own workflow](https://github.com/Rogerhu12/math-research-public/blob/efa34bcb6cd6b1c0380eb05ac8a6ec38ab7f60ea/.github/workflows/angular-projection-at-seventeen-spheres.yml). [Run 49345479482](https://github.com/Rogerhu12/math-research-public/actions/runs/49345479482), job 151851998090, restores exactly the previous physical positions. Archive 16786447504 has SHA-256 8a253489cac34f715f55be6e65a743134b08e652567ee6ee292300c517ec5ed8 and global-gram.json has SHA-256 da56f0927dbac5e678816fedbcc0f952092317faba1ebae40beef58c8fd2c9c4.

At the initial focal witness $j=85,k=53$, angular coordinate $-1$ and radial Bernstein parameter $9/20$, keep the same two columns of the focal calculation. The second column has an angular sign reversal on the reflected time portion, and the exchange of Cartesian axes on that portion preserves the Gram matrix. The two column scales are fixed at this label. The three entries of $G_t$ satisfy the following outward bounds.

|Entry|Initial value within $10^{-13}$|All 142 links|
|---|---:|---:|
|$G_{11}$|.5019275925286|[.50192610786, .50199874141]|
|$G_{12}$|.0957913916320|[.09576174772, .09580651652]|
|$G_{22}$|.7384092559194|[.73834108297, .73843689038]|

For temporal Bernstein columns $D_i$ of common degree $n=1$ or $3$, the coefficient at $r$ of their Gram matrix is
$$
 \sum_{i+j=r}\frac{\binom ni\binom nj}{\binom{2n}r}
    \frac{D_i^TD_j+D_j^TD_i}{2}.
$$
The run forms all coefficients by interval arithmetic, subdivides each true time link six times dyadically and takes the largest upper bound of $\|G_0^{-1/2}G G_0^{-1/2}-I\|$ over the resulting controls $G$. Convexity bounds the whole motion. The actual final value gives the other side. The full supremum relative to the initial pose is between 143.4285224557 and 143.4285224558 ppm.

Number the actual knots from $0$ to $142$. At the same label the two true knots $142,1$ give
$$
 \lambda=\lambda_{\max}(G_1^{-1/2}G_{142}G_1^{-1/2})
           >1.0001458839050432 .
$$
Thus **any** one positive comparison at this label requires error at least $(\lambda-1)/(\lambda+1)>72.93663238\cdot10^{-6}$, by testing the two opposite inequalities in a maximizing direction. For the four nearby cell centers $(84,53),(85,53),(85,52),(85,54)$ the pairs of knots $(142,1),(140,1),(140,8),(0,142)$ likewise give separate lower bounds $73.2185,73.1764,71.4194,72.2537$ ppm, rounded down.

In particular, even if the comparison metric is free, leaving every first derivative unchanged through all times near this label prevents 1 ppm. This calculation alone does not locate a point attaining $r_*$, nor does it exclude material remapping there.

## A uniform gap on every material point attaining the sharp radius

There is a compact union $U$ of 12120 closed material pairs such that

1. For every $p\in U$ a single positive tensor at $p$ incurs more than 1 ppm maximum relative error on the fixed physical history at $p$.
2. On the remaining 120 closed pairs the principal curvatures in absolute value are at most $1/.299122$ throughout the motion.

Thus any endpoint of any sequence of chords approaching the sharp whole-motion quotient $1/r_*$ has every material limit point in $U$, and in fact outside the union of the latter 120 closed pairs. Indeed, if the two endpoints coalesce, use the focal bound there. If distinct, apply the same shorter arc and opposite-normal arguments as in (1). This proves the gap on the actual limiting set, without needing to decide if the particular point in the preceding calculation attains $r_*$.

[Script](../scripts/r940_certify_a_nontrivial_metric_gap_or_a_surplus_of_curvature_radius_at_every_material_point.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/3427a64e9e7b40796a8348eed3dd950c078496eb/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 3427a64e9e7b40796a8348eed3dd950c078496eb, [run 49346409359](https://github.com/Rogerhu12/math-research-public/actions/runs/49346409359). The positions are again those of the 453-pair movie. Split the same 12240 pairs by the residue of the angular index modulo four. For each pair test all the knots
$$
             0,1,5,12,20,30,36,42,43,50,55,62,68,71
$$
and their reflections $t\mapsto142-t$. This finite subset suffices for a **lower** bound. At each spatial subbox consider the two material coordinate vectors and their sum and difference, in the same rescaled derivative convention at every time. For a fixed choice $w$ write $A=G_{t_1}(w,w)$, $B=G_{t_2}(w,w)$. At a reported level $p$ the verified inequality is
$$
                           10^6(A-B)-p(A+B)>0.
$$
Hence no comparison works to $p$ ppm on this subbox. A common positive denominator or scaling for the two knots cancels. The angular column and argument are reversed on the second half, with Cartesian axis exchange irrelevant.

More precisely the program uses the existing cubic angular approximation with its interval remainder and six meridian Bernstein controls for the derivative columns. It forms all 77 controls of each quadratic Gram entry by the Bernstein products of degrees $(3,5)$ with themselves. The central control only selects trial times, then **all** 77 lower endpoints for the displayed difference must be positive. The same test may be applied after de Casteljau subdivision and local recomputation of the angular approximation, with the times and direction chosen separately on each box. A positive level for the pair is the minimum over these boxes. In the unaccepted pairs the previous focal test at the new radius $.299122$ is required on both halves, with the full affine and cubic motion included. The polar degeneration is treated by the original divided columns. All comparisons extend over closed faces of the boxes.

|Part|Job|$>20$|$>10$|$>5$|$>1$|Focal test|Accepted metric boxes|
|---:|---:|---:|---:|---:|---:|---:|---:|
|0|151855348778|2993|23|14|0|30|3030|
|1|151855348534|2996|20|14|0|30|3030|
|2|151855348963|2995|22|12|1|30|3030|
|3|151855348081|2994|22|12|2|30|3032|
|Total||11978|87|52|3|120|12122|

Counts are disjoint, with each metric pair listed at just one level. All four parts had zero unresolved pairs. Since a strict finite two-knot inequality is open at the material point, a finite cover of the compact set $U$ even gives a uniform margin above 1 ppm. This applies to histories kept fixed in material coordinates through all times. It does not prohibit altering the registration or the physical positions at these labels.

| Output | SHA-256 |
|---|---|
| Archive 16785854037 | a814723e219dc284aae914b38af2984616d63bc144392599381f37fb0b16be93 |
| global-material-0.json | 1c5da851173a689f9afa401ea34c0a1693cd64ae1cafd54e767d43535f14afec |
| Archive 16788397617 | e87a72fda6cb85c56a4d4e06b93fb3905cb46ba7b9cf0be0e7f1597b668cc78c |
| global-material-1.json | aa8fce8ae492ceade92b7ef8ba11d985dfd97aad0584cae2ac049088ce7a26b0 |
| Archive 16789202731 | 6a3e1e386a2675ca14928d9fd21634e1c62ab12713405f3df5a0d93e54446e9e |
| global-material-2.json | b1aa1978ead373a7fa758a47c21c32b76ead1ba0c7146e5b714599d924cf0312 |
| Archive 16788142658 | ac85daca3c368c8eac28d990601890e99526d33d6ab423f60595a085e5acf0d0 |
| global-material-3.json | 6ee34537c0bb4c2c0c3c61f99bea83f01674f1d157d6b629b6c4945e390b662e |

## Strengthening the lower bound to 50 ppm

Keep the identical physical movie and labels. [The second sweep](../scripts/r940_measure_the_true_power_of_two_clock_gaps_around_every_restricting_curvature_of_the_thick_sphere.py) at cd367defc13a0004788b4d77845d4fb12d09238e with [its workflow](https://github.com/Rogerhu12/math-research-public/blob/cd367defc13a0004788b4d77845d4fb12d09238e/.github/workflows/angular-projection-at-seventeen-spheres.yml) ran as [49347914727](https://github.com/Rogerhu12/math-research-public/actions/runs/49347914727). It uses exactly the same knots, four trial directions and strict Bernstein test, with higher integer cutoffs. If the accepted level is below 50, including failure to establish any level, both half-motion focal tests at $.299122$ are run. A failed focal test would have appeared as unresolved or retained at a lower level. There were no such pairs.

|Part|Job|$>70$|$>65$|$>60$|$>55$|$>50$|Focal test|
|---:|---:|---:|---:|---:|---:|---:|---:|
|0|151860804942|258|852|728|504|317|401|
|1|151860804446|258|869|703|529|284|417|
|2|151860804742|272|840|704|524|292|428|
|3|151860805326|253|834|709|498|328|438|
|Total||1041|3395|2844|2055|1221|1684|

Again the counts are disjoint. Every sharp endpoint in the preceding sense lies in the 10556 closed pairs accepted by the two-clock tests and outside the union of the 1684 closed pairs accepted by the curvature tests. Consequently **every** sharp endpoint forces more than **50 ppm** error for any comparison when the current material derivatives are held fixed there throughout time. The strict lower bound also holds in an open neighborhood of these endpoints with a uniform margin. No claim is made that the same cutoff will survive a change of the motion.

| Output | SHA-256 |
|---|---|
| Archive 16790520039 | f2834f3082d16d6748cfa98b465152fa3eb1ff5920583c0e563913b7554b70a2 |
| global-material-0.json | f0ecb15e44fb457abfbc9040dfe63da8115147bf4eb6e8d6262d03d023bd7bbc |
| Archive 16788924754 | d1009e72e329aadcef72eee1b4c22e74ef0bf29e2bd85ec45deaacd80472ec07 |
| global-material-1.json | a9ba5d7373b2f9e884949ec4acd35b3a960b2ebf1a6cb433fbeb6003f4f80e87 |
| Archive 16790025072 | fbc815b7b5528752d864f9b78976b460404a776b76a861d0778f06fc8f7c08a3 |
| global-material-2.json | c23610239b56e567d0b5acb0bfabd1364e3f6ba0e2adf55a97f2126ced415bea |
| Archive 16788329977 | 300fb1c27df8df9c8d2b5a872aab6c8731748815eed598c9d8b5e3580305819a |
| global-material-3.json | 4df0e785a940ae82fa2955e03bcf33913d20dcbe63d00925ee626d7e1e6a2f61 |

## A physical change over the near-limiting witness, with a separate tube budget

The preceding lower bound of 72.93663238 ppm at the particular focal witness can be beaten on both entire adjacent cell pairs. **The new physical motion** has a strict upper bound of 72 ppm there while keeping the full 75.4 ppm upper bound. It is a separate branch from the 75.25 ppm movie. It uses the weaker reach threshold $.29866$ with a new check of the tube transfer below.

Use [the two local solves](../scripts/r940_a_local_physical_margin_at_the_actual_point_of_small_curvature_radius_with_eighty_covered_pairs.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/76496b96f280cab230317b9072375ed21e272ff1/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 76496b96f280cab230317b9072375ed21e272ff1, [run 49348744514](https://github.com/Rogerhu12/math-research-public/actions/runs/49348744514). For the first solve, job 151863814980, recover exactly the 453-pair positions from the beginning of this note. Apply one more compact Cartesian update on $80\le j<90$, $50\le k<58$, with both time sides and spatial reflections. Use the same angular quintic Hermite and bubble fields and radial quintic Hermite interpolation. They have zero two-jets across the support exterior. Their integer side-vertex coefficients are in units of $10^{-12}$, the central knot is unchanged and each added field is interpolated linearly in time on the original affine and cubic links, retaining the underlying cubic.

The search uses 12 temporal subdivisions of each half-motion link and a $13\times41$ grid per cell. If $(x,y)$ are the continuous cell indices, the score for selecting contacts is the empirical pointwise comparison price in ppm plus
$$
 4(1-d)_+^2,\qquad
 d=\max\left\{\frac{(|x-85|-1)_+}{3.95},
                  \frac{(|y-53.5|-.5)_+}{3}\right\}.
$$
This favors the two pairs $(84,53),(85,53)$ without relaxing the surrounding tests. The search uses a threshold of 75.05 for this weighted score. The **unweighted** interval tests on the retained integer positions give the claims. In this job there are 32 nonzero side-vertex records and the full increment, divisor 1, passes.

| Tested strict ppm bound | 70 | 71 | 72 | 73 | 74 | 75 |
|---|---:|---:|---:|---:|---:|---:|
| New disjoint pair counts | 2 | 1 | 10 | 11 | 25 | 31 |

There are 180 comparison boxes and 27049 final geometry leaves, with both specified pairs at the 72 level, all 142 links included. Use the same strict extension and partition construction at these local levels and the prior levels on untouched pairs to get a single smooth comparison. The additional endpoint displacement is below $1.345\cdot10^{-8}$ and the displacement in the 80-pair check is below $.000044474$. All other pairs retain their previous movement check.

| Output | SHA-256 |
|---|---|
| Archive 16791271397 | 940c574405dc1f0b626e9fc7007103c81422e356a14626885edbedbca73a6109 |
| global-vertices-8210.json | 2f8625d952b78b27555cdaf33784fb29d0476ade5044435d5b46807581df235d |
| global-comparisons.json | 72d3f999cc28dc26dcc44aa0f9bbc2df23ef6fc0d0f1fa363392b155c77b7213 |

The two focal signs at $.29866$ pass everywhere in this new motion. Its distance from the original [106 ppm motion](./R940-the-entire-fixed-middle-motion-is-within-106-ppm-including-all-56-cubics-at-96-ppm.md) is below $.00014$ throughout. The original numerical range of the position-only argument starts at $.2986651$, so recompute the geodesic bound for this new threshold. Along any unit-speed geodesic of the immersion the signed distance from the old surface has magnitude at most $.00014$ and second derivative bounded by
$$
           C=\frac1{.298773-.00014}+\frac1{.29866}<6.697 .
$$
The two-sided Taylor bound gives a tangential gradient of magnitude at most $\sqrt{2(.00014)C}$. After continuous choice of orientation, the chord of unit normals at the nearest old foot has length at most $2\sin(\tfrac12\arcsin\sqrt{2(.00014)C})<.04332$. Thus criterion (1) of [the anisotropic transfer](./R940-an-anisotropic-linear-flow-gives-a-larger-position-and-normal-window-on-all-142-links.md#transfer-inequality) holds, and its conclusion (2) at $.29866$ gives embedding and the full tube.

The endpoint bound from the base is below $1.247\cdot10^{-7}+1.345\cdot10^{-8}$. Hence $D_0<2.98646028$ and $.29866>.1D_0$. The new support misses all axis labels. The same marked half-chord and critical-value argument applies directly to the new initial surface since $.896484760639-.0000005>.30018(2.98646028)$. Thus the changed motion still gives $\delta_{\rm mat}>.30018D_0$ and $\delta_{\rm E}>0$ at one time. This does not show that its sharp focal locations are unchanged.


### Stronger weighting and an independently checked half-step

Job 151863815775 of the same run takes the same 453-pair input with weight $8$ instead of $4$. It does not superpose the two updates. On the first trial both near-focus pairs pass 68 ppm but $(80,54)$ and $(89,53)$ remain unresolved at 75.4 ppm. Retain instead the second trial, **divisor 2**, which passes all 80 pairs. Divide every entry of the saved undivided integer field (45 nonzero side-vertex records) by two and round to nearest with ties to even before applying the $10^{-12}$ unit.

| Tested strict ppm bound | 70 | 71 | 72 | 73 | 74 | 75 |
|---|---:|---:|---:|---:|---:|---:|
| New disjoint pair counts | 2 | 4 | 10 | 12 | 26 | 26 |

Both $(84,53)$ and $(85,53)$ now pass **71 ppm**, including all their links. The accepted check uses 194 comparison boxes and 27131 geometry leaves. It bounds the additional endpoint movement by $3.038\cdot10^{-8}$ and the total movement in the region by $.000044474$. The same strict extension of local comparisons applies, retaining 75.4 ppm globally. The same tube transfer at $.29866$ applies with $D_0<2.98646032$ by the endpoint sum $1.247\cdot10^{-7}+3.038\cdot10^{-8}$. The marked axis data still agree, and $.896484760639-.0000005>.30018(2.98646032)$, preserving the simultaneous motion conclusions.

| Output | SHA-256 |
|---|---|
| Archive 16791984433 | 6f6cafc16dbcd8d5564bed380f4e72b834d1862ee79092f5139e52eb03ddaa18 |
| global-vertices-8210.json | dc8513f6feae584c1df29e99d417f82da12017cc163982b3f28ab714aceeb3e2 |
| global-comparisons.json | 50feb85ef4325294b6e431107467ad37b79487914744d8ecd2b910913de3941f |