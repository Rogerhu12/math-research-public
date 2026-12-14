# A direct initial diameter for the quartic motions and a wider position test

**Interval result.** On all three complete physical motions with the two-grid coefficient table, the [unmodified array](./R940-an-all-time-interval-bound-for-the-two-grid-quartic-position-field.md) and the [five and eleven changes](./R940-disjoint-actual-quartic-controls-and-one-spectral-comparison-over-the-entire-motion.md), the initial diameter satisfies
$$
 D_0<2.986446 .
$$
Consequently their simultaneous displacement statements improve to $\delta_{\rm mat}>.300184D_0$ and $\delta_{\rm E}>0$. The proved reach is still at least $.298672$ and the respective all-time comparisons to one smooth metric per motion remain 75.25, 75 and 74.75 ppm. No new accuracy or fixed-input convergence is asserted here.

## What may change in the first frame

Use the original 142-link physical base $P$ of the tube criterion, with its original endpoint and vertex data. The displacement from this base includes the 123 compact terms, the new table and any additional changes to its positions. Of 24480 closed cells before mirror copying, 24377 satisfy the following stronger condition
$$
                  |P_0|<1.49308 .                                      \tag{1}
$$
Every one of the 240 angular cells at **each radial index from 0 through 78** satisfies (1). The same holds for both radial indices 79 and 80 at **all angular indices from 112 through 127**. On any of the 24377 cells a total initial displacement at most $.00014$ therefore ensures radius below $1.49322$. In particular the last two radial indices of the new footprint at angular center 116 are covered on both sides of the exchange. All other modifications among the eleven, and all five in the preceding motion, lie in the first 79 radial levels. The complete interval tests in the linked results give the required displacement bound on each changed region. On the other 103 cells the unmodified two-grid positions must be used for this argument, or separately checked.

The [source](https://github.com/Rogerhu12/math-research-public/blob/4c68ea3e04a6f56e21e3dd85cae842e320a9fac2/topics/visible-flex-new-mechanism/scripts/r940_check_the_full_angular_exchange_footprint_and_certify_the_absolute_initial_quartic_diameter.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/4c68ea3e04a6f56e21e3dd85cae842e320a9fac2/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml) use [run 49357848301](https://github.com/Rogerhu12/math-research-public/actions/runs/49357848301), job 151896481805. Archive 16792839719 has SHA-256 4046b9c7cc6b72877162c36fa884da07d74c79ad991a65f37d6277bacfb0cf53 and radius.json digest 3117bfb4db533dd25827985f1ea1007b5e7cedff0ce9505ad2141127c57b5528. The input array digest is 214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe.

## Direct check on the remaining cells

The initial unscaled affine formula is $X+D[0]$. The first field is the endpoint panel with id zero. The second is the first of the 44 line corrections. This follows by setting $t=0$ in the original affine assembler, which reads three poses, two ports, three auxiliary positions and then the lines. Restore the common physical scale. To get the actual initial position add the spatial map of row zero including its two polar profiles and angular cosine factor. Include the compact terms with left time address $-1$ at their actual initial weights. There are 772 such cell incidences. The other time windows vanish at zero. This is the same first control as in the full-motion tests. The [preliminary radius check](../notes/R940-complete-sector-audits-and-disjoint-repairs-of-the-two-grid-quartic-motion.md#first-pass-on-the-true-initial-radius) documents why this endpoint term matters.

For vector-valued angular polynomials $p_i$ representing the six radial Bernstein controls, form the eleven radial coefficients of squared radius
$$
 \sum_{i+j=l}\frac{\binom5i\binom5j}{\binom{10}l}\,p_i\cdot p_j .
$$
The source adds a doubled term for $i<j$ and a single term for $i=j$. Use interval angular coefficients including the Taylor remainders inherited from the original panel and the final-order cosine interval. Evaluate over a full angular interval or its bisected children. Radial midpoint subdivision by de Casteljau gives convex enclosures on both children, so every returned upper bound covers the parent. The recursion may return early with a coarser bound.

After checking (1), each of the other 103 cells has a hard outward test against $1.493223^2$ before any conversion to display numbers. **Every hard test passes.** A separate tighter probe at $1.49322160^2$ passes on 102 of these 103. The field named fail counts the one probe still unresolved, $(104,88)$, and has no role in the hard threshold. The EDGE record has no exception and the final index count checks each angular and radial pair exactly once. The diameter estimate follows by the triangle inequality and mirror symmetry.

As in the original [two-grid chord test](./R940-an-all-time-interval-bound-for-the-two-grid-quartic-position-field.md#simultaneous-displacement), the short-axis half-chord covers the indicated interval of width $.0000005$ on the last link. The additional changes leave those axis labels unchanged. Since
$$
 .89648629622149-.0000005 > .300184(2.986446),
$$
the same critical-value selection gives both displacement conclusions.

## Independent budget for the remaining times

Here is a sufficient condition for a future motion. Retain the initial radius estimate above. For each time take any spatial $C^2$ immersion of the compact connected material sphere, lying pointwise within distance $a=.0002175$ of the image of $P_t$. Require all absolute principal curvatures at most $1/b$ with $.298645\le b\le.30$. Then each immersion is embedded with reach at least $b>.1D_0$. The conditions for the displacements and the common metric must still be checked separately for any new motion.

Indeed the base reach is at least $.298773$ by the [original transfer proof](./R940-an-anisotropic-linear-flow-gives-a-larger-position-and-normal-window-on-all-142-links.md#transfer-inequality). The signed distance along every unit-speed geodesic of the candidate has absolute value at most $a$ and second derivative bounded by
$$
 C=\frac1{.298773-a}+\frac1{.298645}<6.6979182 .
$$
Taylor comparison at both offsets $\pm\sqrt{2a/C}$ bounds its first derivative by $\sqrt{2aC}$. This controls the entire tangential gradient of signed distance. Moreover
$$
 2aC<.0029135944171<.054^2(1-.054^2/4).
$$
The dot product of the two unit normals at each point and its nearest foot never vanishes. Orient by the positive sign, possible by connectedness. The last inequality bounds the chord of those normals by $.054$. Since $a<.0054$, conditions (1) and (2) of the linked anisotropic transfer give the claim. This uses the same normal argument as the [relaxed check on two physical cells](./R940-the-three-measurement-regions-at-75-4-ppm-are-separated-from-all-sharp-reach-events.md) with the displayed constants.
