# Nested material tolerances over all real links after a full spatial sweep

**Proved by interval verification.** On the [689-pair physical modification](./R940-simultaneous-physical-corrections-from-the-matched-material-directions-on-the-sixteen-region-sphere.md#one-reconstruction-and-all-levels-on-the-689-pairs) of the forty-span sphere motion, there is a single smooth comparison metric with relative spectral error strictly below 75.75 ppm globally, below 75.5 ppm on 12224 of 12240 closed pairs of cells, and below 75 ppm on 11990 of them. Every bound includes all times. Only 16 exterior pairs remain outside the 75.5 ppm sublevel established here.

These are simultaneous upper bounds on the **same** family. The comparison can be changed from that in the preceding result. The physical positions, $D_0<2.9864602$, reach at least $.298749$, and the simultaneous $\delta_{\rm mat}>.30018D_0$ and $\delta_{\rm E}>0$ do not change. The sublevel counts describe the stated closed cell pairs. They do not estimate fractions of surface area.

## All paired material cells before the altered terms

Use $j=0,\ldots,119$, pairing each angular cell with $239-j$, and $k=0,\ldots,101$ for the physical meridian spans. These $12240$ pairs on the [forty-span base motion](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md) include all labels by the prescribed reflections. Each job fixes one residue class of $j$ modulo four and verifies the spectral inequalities through all 142 time links. The compared position is the original base, including the forty-span corrections. At this stage it has none of the sixteen later region changes.

[Script](../scripts/r940_lower_the_material_ceiling_on_all_12240_paired_exterior_cells_before_knot_recovery.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/41eb63b2ec97911cda8ee1946ec5115c3a8ec72b/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 41eb63b2ec97911cda8ee1946ec5115c3a8ec72b, [run 49307083150](https://github.com/Rogerhu12/math-research-public/actions/runs/49307083150). Use the complete restored inputs and the [full interval matrix test](./R940-simultaneous-physical-corrections-from-the-matched-material-directions-on-the-sixteen-region-sphere.md#interval-verification). At a fixed pair the verifier proposes a spatial comparison tensor for all times. The tensor used to normalize the matrices is not prescribed as the answer. The decisive tests are the two strict interval matrix signs, with Bernstein subdivision as in the preceding calculation. Test first at 70 ppm and, if needed, search the higher levels by bisection. Record only a level where the strict test succeeded. The raw value zero denotes no such success. No negative test supplies a lower bound on the optimum.

Each row below lists counts by the **recorded level**. At most 75 implies at most 75.25, and likewise at the other levels.

| Residue | Job | 70 | 72 | 74 | 75 | 75.25 | 75.5 | 75.75 | Unresolved |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 151714331125 | 571 | 212 | 921 | 1288 | 34 | 10 | 7 | 17 |
| 1 | 151714331715 | 588 | 212 | 877 | 1319 | 29 | 18 | 7 | 10 |
| 2 | 151714331729 | 612 | 189 | 870 | 1324 | 29 | 19 | 9 | 8 |
| 3 | 151714331529 | 588 | 188 | 891 | 1324 | 36 | 14 | 9 | 10 |

| Output | SHA-256 |
|---|---|
| Archive 16778210854 | e695dae42b5a98cb9369d210fc9d1dc33367620988aa7f2f285ecca8503aab7a |
| levels-0.json | e04094e514f34e524f18e18a9f1d1f638bd3ffd574002dea33fecbb8a37c10a2 |
| Archive 16774475128 | e76d77617d5bd9c6c84afdb7c4235c385c6dedd9668632edfc887a20fffc9193 |
| levels-1.json | 3e3fd83b2a137bc9f3bc77a9f22356c1acae959ec5b26b162fea2ee308e4c377 |
| Archive 16771725874 | 691efec81aa7de3a2323b6d6f122811d85db7eb29c9ad77223f8f7242d8871f8 |
| levels-2.json | 05b158d0cf681453fc0c4d6a6da3b5cba3017652280e944489348688693f9c6a |
| Archive 16775132786 | 5e3aeb7898dc94f68ca2775f35699e4c6d6b3f5efba4cc5da77aff8e149c9980 |
| levels-3.json | 771d3b7de984df799d03c914a6fb7de28fb339a8cc2a23f415c456cbff6d8e19 |

## Combining the two complete sweeps

For each of the 689 pairs in the modified support take the new [reconstructed levels](./R940-simultaneous-physical-corrections-from-the-matched-material-directions-on-the-sixteen-region-sphere.md#one-reconstruction-and-all-levels-on-the-689-pairs) in full-levels.json. Discard the corresponding original prices in the four lists. The exterior cardinality is $12240-689=11551$. The function `old_support` in the [exterior correction script](../scripts/r940_fit_the_disjoint_exterior_components_of_the_lower_142_link_price_with_shared_corner_jets.py) lists the exact half-open index bounds for this subtraction. They select the closed cells with those integer indices. The physical support of each change can meet an exterior cell only through a zero spatial two-jet. Every remaining exterior pair has a positive record.

| Upper bound in ppm | Exterior | Modified | Total |
|---:|---:|---:|---:|
| 75 | 11395 | 595 | 11990 |
| 75.25 | 11495 | 660 | 12155 |
| 75.4 | 11495 | 687 | 12182 |
| 75.5 | 11535 | 689 | 12224 |
| 75.75 | 11551 | 689 | 12240 |

The sixteen pairs that use the largest tolerance are exactly

* $k=50$, $j=19,30$,
* $k=71$, $j=48,49,74$,
* $k=73$, $j=36,37$,
* $k=76$, $29\le j\le32$, $78\le j\le80$ or $88\le j\le89$.

At any label the strongest assigned tolerance on a closed pair containing it is achieved strictly in a local frame by a single tensor for all times. Keep that tensor in the local frame on a small neighborhood. This remains feasible by continuity and compactness in time. All strictly stronger closed sets miss the point, so the neighborhood can also avoid their union. A smooth partition of unity over such neighborhoods preserves the two strict signs and all stated tolerances simultaneously. The [geometric proof](./R940-simultaneous-physical-corrections-from-the-matched-material-directions-on-the-sixteen-region-sphere.md#combined-comparison) now gives the remaining claims since no physical input in that proof has changed.

## Global 75.5 ppm after eight exterior corrections

**Proved by interval verification.** There is a closed $C^2$ motion continuous in spatial $C^2$, with a single smooth comparison metric and relative spectral error strictly below **75.5 ppm on the whole sphere at every time**. The diameter, reach and simultaneous displacement bounds in the first paragraph remain valid. The following physical changes replace only exterior positions of the 689-pair motion.

## Compact physical support on an arbitrary set of pairs

Use the same integer coordinates and position units as in the [joined-jet construction](./R940-simultaneous-physical-corrections-from-the-matched-material-directions-on-the-sixteen-region-sphere.md#opening-the-internal-angular-boundary-and-passing-755-ppm-on-all-689-pairs). Write $x=x_s$ on side $s$, $H=C\pi/480$. For an anchor $r$ between two adjacent meridian spans let $\Delta=v_{r'}-v_r$ where $r'$ is the opposite endpoint of the span under consideration. Use
$$
 J(y,d)=\left(1-10y^3+15y^4-6y^5,\ d(y-6y^3+8y^4-3y^5),\
 \frac{d^2}{2}(y^2-3y^3+3y^4-y^5)\right).
$$
There are two types of functions on a component $U$ of material pairs.

* If all four pairs incident to $(i,r)$ belong to $U$, put a corner at that point. On the adjacent spans towards $i+\delta$ and $r'$, $\delta=\pm1$, its functions are
$$
 H J_a((x-i)/\delta,\delta)\ J_b((v-v_r)/\Delta,L\Delta/H).
$$
* If both pairs at $r$ in the single angular span $[i,i+1]$ belong to $U$, put a second family there. With $z=2x-2i-1$, its functions are
$$
 .12H(1-z^2)^3 z^a J_b((v-v_r)/\Delta,L\Delta/H).
$$

Here $a,b=0,1,2$. In each case extend by zero beyond the indicated support. The three entries of $J$ have respectively values, first derivatives and second derivatives of unit size at the anchor in the scaled coordinate, with all other entries zero through order two. At the opposite end all vanish through order two. The extra angular polynomial in the second family also vanishes through order two at the ends. These properties prove spatial $C^2$ regularity across all active and exterior boundaries, even where components meet only at a corner. The changes cannot move the mirrors or the symmetry axes. The computed supports stay off the last meridian span.

Order columns by (type, $i,r,a,b$), with corners first. Each integer record $(s,t,X)$ adds $10^{-12}X$ in unscaled Cartesian position. On the other side evaluate at the reversed angular coordinate. The middle vertex $t=71$ has no increment. Along each of the 43 affine and 28 cubic links per side use the affine interpolation of the increments at the vertices. In particular, on a cubic link use the affine values at its four Bernstein indices. Thus every label receives an actual physical position history continuous in the spatial $C^2$ topology, whose two derivatives are computed from that same history.

For each nonempty component define the region index to be the minimum of $102j+k$ in it. Retain a component only if the [interval verification](./R940-simultaneous-physical-corrections-from-the-matched-material-directions-on-the-sixteen-region-sphere.md#interval-verification) succeeds throughout it, including both physical members at every time. The two curvature signs use $.298749$ and the total position differences from the original position window use $.00014$. These tests use the full polynomial enclosing the angular argument. In particular the higher powers of the angular factor are included. Only the integer search uses sampled directions and truncated numerical coefficients.

[Script](../scripts/r940_fit_the_disjoint_exterior_components_of_the_lower_142_link_price_with_shared_corner_jets.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/728ce639993ec802310ee70ff3f725b3cfbc61fe/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 728ce639993ec802310ee70ff3f725b3cfbc61fe, [run 49332465851](https://github.com/Rogerhu12/math-research-public/actions/runs/49332465851). Use the preceding four full level lists. Take the indicated sixteen residual pairs, include every exterior neighbor with both index differences at most one, then split by edge connectivity. This gives eight components with 96 pairs in total. Every one stays in $18\le j\le90$, $49\le k\le77$. In particular all changes are in the interior of the octant. Sort components by decreasing size and break ties by their minimum region index. Worker $p$ takes the zero-based indices congruent to $p$ modulo four.

Start on the original exterior. Use the [directional selection rule](./R940-simultaneous-physical-corrections-from-the-matched-material-directions-on-the-sixteen-region-sphere.md) on 16 time samples per link and an eleven by 41 spatial grid on each closed cell, with sparse guards and at most 500 current directional rows. Use the fixed selection target 75.19 ppm and at most fourteen evaluations. Each accepted integer decision is passed separately to the entire interval test.

| Part | Job | Archive | Component | Pairs | Columns | Nonzero vertex records | ppm |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 151805084509 | 16779085513 | 1885 | 9 | 90 | 10 | 75.25 |
| 0 | 151805085406 | 16776504678 | 2931 | 18 | 198 | 12 | 75.5 |
| 2 | 151805085024 | 16780175571 | 3007 | 9 | 90 | 7 | 75.5 |
| 2 | 151805085024 | 16780175571 | 3642 | 12 | 126 | 6 | 75.25 |
| 3 | 151805085225 | 16779020599 | 4864 | 12 | 126 | 13 | 75.5 |
| 3 | 151805085225 | 16779020599 | 7516 | 9 | 90 | 3 | 75.25 |
| 1 | 151805084509 | 16779085513 | 7929 | 15 | 162 | 4 | 75.25 |
| 0 | 151805085406 | 16776504678 | 8949 | 12 | 126 | 8 | 75.25 |

The archive contains exterior-vertices and exterior-support JSON files indexed by component. The recap indexed by worker part lists their individual SHA-256 values.

| Output | SHA-256 |
|---|---|
| Archive 16776504678 | 41f1cbb834d9dc8cee2894006c932e866ed6400213b623b17db70a85d5e704d1 |
| exterior-recap-0.json | 62b3ff8870e2822614879bffe5f55d4d4b1c10b13ce0e9b11cc0895152b1f7fd |
| Archive 16779085513 | 92f90ea44b224bc3ac02f125c4eca8ecb909309c7e50fb0ec70b076fb46b8ac1 |
| exterior-recap-1.json | 45d54fcd1df74c0e210a987c26a5d0712c52ca9d9982166db303bd357bd29a4e |
| Archive 16780175571 | 9a8ea33c955e58a60985125e0efa27fb1f459d3a374b7472acc66694da7516f2 |
| exterior-recap-2.json | 67e64fe73ccd1b748122dd765e3976c5774d869ee72c25e898762dd1fa322453 |
| Archive 16779020599 | d5ede8f0110650c00fd70b7f8ebffc2c2b31bd42a646b7ab70672a2d8e861134 |
| exterior-recap-3.json | 54307c18d4f7bff73ffbc404b9856aec293c85c00657ec192d71a5065f88bd7d |

The 63 nonzero side-vertex records pass the tests on all 96 pairs. The entire-link comparisons have 231 spatial boxes, with 89 pairs passing at 75.25 ppm and the other seven passing at 75.5 ppm. Both signed focal tests and the movement test pass with 18115 final leaves and no rejected cell. On each endpoint and each altered cell the six meridian Bernstein coefficients of each Cartesian increment are enclosed on its full angular interval, then the component bounds are combined by the Euclidean norm and multiplied by the physical scale. The largest result is below $2.240\cdot10^{-8}$.

All sixteen pairs that previously used 75.75 ppm have been replaced. Leave each of the remaining $12240-96$ closed pairs unchanged. The revised cumulative counts are 11928 at 75 ppm, 12173 at 75.25 ppm, 12200 at 75.4 ppm and 12240 at 75.5 ppm. The first count decreases since an old 75 ppm bound is discarded wherever the position changes. Apply the same local extension and partition argument to these revised closed sets.

The old and new increments have disjoint interiors with zero two-jets along their common boundaries. In particular the endpoint allowance relative to the original position is the larger of the two allowances, still below $10^{-7}$. The [anisotropic transfer](./R940-an-anisotropic-linear-flow-gives-a-larger-position-and-normal-window-on-all-142-links.md) yields global embedding and reach at least $.298749$. The initial diameter is below $2.9864602$. The entire axis history is unchanged. Repeat the [critical-value choice](./R940-seven-simultaneous-changes-of-real-position-on-the-thick-142-link-motion.md#angular-products-and-a-verified-endpoint-change) on this new initial sphere, using the fixed unique inversion center. Choose the axial length away from the critical radii while retaining the marked gain $.896484760639-.0000005>.30018(2.9864602)$. At that same instant the new image cannot be congruent to the initial one.

## Joint positions across the old support boundary at 75.4 ppm

Start afresh from the 689-pair position, without the 96-pair correction. Take all 85 pairs on the entire sphere whose preceding 689-pair level was unproved or above 75.25. Enlarge by all horizontal, vertical and diagonal immediate neighbors in the paired grid and take side-connected components. This gives 453 pairs, with $9\le j\le115$ and $10\le k\le80$. Use exactly the preceding compact position functions. They may now cross the boundaries of the original 689-pair support. Every new component boundary has the same vanishing two-jets, and no new function touches a mirror or the axis labels.

[Script](../scripts/r940_reopen_every_high_full_time_label_on_the_entire_sphere_with_sparse_cartesian_jet_corrections.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/3f59d83c8e162a964405436f9bf99da32ff74216/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 3f59d83c8e162a964405436f9bf99da32ff74216, [run 49333374484](https://github.com/Rogerhu12/math-research-public/actions/runs/49333374484). Use 16 temporal substeps for the contact search, a nominal target of 74.93 ppm, up to 24 updates and the same independent all-time and spatial interval tests. The tests use the sum of the underlying 689-pair position and the new component position before taking any derivatives.

| Part | Job | Archive | Component | Pairs | Columns | Nonzero vertex records | ppm |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 151808391851 | 16781628731 | 972 | 12 | 126 | 8 | 75.25 |
| 1 | 151808392608 | 16780941538 | 1294 | 12 | 126 | 5 | 75.25 |
| 2 | 151808392541 | 16781367670 | 1438 | 15 | 180 | 10 | 75.25 |
| 2 | 151808392541 | 16781367670 | 1885 | 12 | 126 | 15 | 75.25 |
| 3 | 151808392322 | 16781591161 | 2803 | 15 | 162 | 18 | 75.25 |
| 2 | 151808392541 | 16781367670 | 2931 | 66 | 837 | 26 | 75.25 |
| 0 | 151808391851 | 16781628731 | 3727 | 9 | 90 | 15 | 75.25 |
| 1 | 151808392608 | 16780941538 | 4204 | 9 | 90 | 7 | 75.25 |
| 0 | 151808391851 | 16781628731 | 4558 | 94 | 1080 | 45 | 75.4 |
| 2 | 151808392541 | 16781367670 | 4945 | 9 | 90 | 5 | 75.25 |
| 3 | 151808392322 | 16781591161 | 6867 | 12 | 135 | 3 | 75.25 |
| 3 | 151808392322 | 16781591161 | 7011 | 51 | 621 | 22 | 75.25 |
| 1 | 151808392608 | 16780941538 | 7210 | 18 | 198 | 9 | 75.25 |
| 3 | 151808392322 | 16781591161 | 8213 | 9 | 90 | 5 | 75.25 |
| 1 | 151808392608 | 16780941538 | 8539 | 83 | 1044 | 51 | 75.25 |
| 0 | 151808391851 | 16781628731 | 11177 | 27 | 324 | 27 | 75.25 |

The archive contains global-vertices and global-support JSON files indexed by component. The recap indexed by worker part lists their individual SHA-256 values.

| Output | SHA-256 |
|---|---|
| Archive 16781628731 | 4aa6dcc3faaa8022af04fa32ead70b6f3e80f24c119b79a0db08668aaedbdc46 |
| global-recap-0.json | f88aa52bb543ed78d3ebff5fd1638ce3dc60bf8bef337d38e38b6368cde00067 |
| Archive 16780941538 | 477e6291b36fb16820dc7d11e26bccaa9cb7b0e2d72853d0789d30c7e8047cad |
| global-recap-1.json | 4a5d092cdb9ce7936e6885ba65849d7f5bb1248f7ff38f92568914c5c07e732b |
| Archive 16781367670 | 923f0eff2b679b96941df5496d32d9be797aced6cee18afd97edf610a1be729f |
| global-recap-2.json | 1502377d29f421b48121f208bfa0ff6fc1c2209380c0d32262e184b343c14e59 |
| Archive 16781591161 | 20f78b629a1dde4c9d00e51020f7c0494b09f47d88e5ac53cfef488092e38cd3 |
| global-recap-3.json | f3a2dadd691bbbbe1677251d90db00e13f583b4bb2b08769c71036e37604276c |

There are 271 nonzero new side-vertex records. All 453 pairs pass with 1036 comparison boxes and 88509 final leaves for the two focal signs and the movement bound. The verified levels are 74.5 ppm on 199 pairs, 75.25 on 251, and 75.4 on $(48,71),(54,76),(55,76)$. The six-coefficient endpoint test above bounds the additional endpoint displacement strictly below $2.462\cdot10^{-8}$. Here the two allowances must be **added**, since both fields may be present on the same pair.

On the untouched $12240-453$ pairs retain the earlier 689-pair motion's tests. This yields one smooth comparison by the same extension and partition argument, with a whole-motion bound strictly below **75.4 ppm**. The simultaneous cumulative counts are 11879 pairs at 75 ppm and 12237 at 75.25. The total initial displacement from the base is below $1.247\cdot10^{-7}$ and $D_0<2.98646025$. Both focal signs and the full movement window still pass with the same global transfer to reach at least $.298749$. The initial sphere has the same symmetries and the entire marked axial motion is unchanged. The critical-value argument above applies anew, with $.896484760639-.0000005>.30018(2.98646025)$ and strictly positive image distance at that same time.

## The 1034-pair modification including a mirror and a middle angular line

This separate movie starts again from the 689-pair position. Apply the same one-step enlargement to all 250 pairs without a bound of 75 ppm. Use all 27 components of the resulting 1034 pairs. The meridian indices are between 6 and 85 inclusive.

In addition to the compact functions above, include the same corner jets at $i=0$ and $i=120$ if the two adjacent meridian spans are included in the first or last angular interval of the paired half-grid. Use the one-sided functions there. At $i=0$ on side zero, the second world component has odd reflection parity and the other two are even. On side one the first world component is odd and the other two even. Zero out any coefficient whose angular derivative order has the wrong parity. At $i=120$ identify the corner coefficients on side one with those on side zero times $(-1)^a$, where $a$ is the angular jet order. Reversal of angular coordinate contributes exactly the same sign to the actual derivative. Thus every angular, meridian and mixed jet through order two agrees. The arithmetic ties are asserted on the final integer arrays before verification. The angular bubbles still vanish through order two at both ends. These rules allow physical movement at the vertical mirror and on the $i=120$ line. The marked axis labels, angular reflection symmetries, waist and polar chart are preserved.

[Script](../scripts/r940_compressed_temporal_controls_and_cartesian_smoothing_on_all_250_remaining_pairs_above_75.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/5e98661181b8f391f11c859e9ad596ca38d61586/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 5e98661181b8f391f11c859e9ad596ca38d61586, [run 49335484682](https://github.com/Rogerhu12/math-research-public/actions/runs/49335484682). Use 12 substeps per time link during the search, nominal target 74.76 ppm, up to 22 updates. To reduce memory each selected spatial label stores the 72 endpoint derivatives and the quarter and three-quarter derivatives on each true cubic. These 128 time samples per side are used only to recover the affine and cubic searches. The verification starts again from the exact position coefficients and covers the full continuous time interval and each entire spatial cell.

| Part | Job | Archive | Component | Pairs | Columns | Nonzero vertex records | ppm |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 151816055416 | 16781124275 | 75 | 27 | 324 | 11 | 75 |
| 2 | 151816056078 | 16779924360 | 763 | 31 | 387 | 14 | 75 |
| 1 | 151816056636 | 16782557622 | 1192 | 27 | 306 | 10 | 75 |
| 2 | 151816056078 | 16779924360 | 1434 | 9 | 90 | 7 | 75 |
| 1 | 151816056636 | 16782557622 | 1438 | 18 | 225 | 10 | 75 |
| 3 | 151816055416 | 16781124275 | 1783 | 19 | 225 | 21 | 75 |
| 2 | 151816056078 | 16779924360 | 2314 | 18 | 216 | 11 | 75 |
| 3 | 151816055416 | 16781124275 | 2505 | 9 | 90 | 2 | 75 |
| 2 | 151816056078 | 16779924360 | 2803 | 65 | 801 | 39 | 75 |
| 1 | 151816056636 | 16782557622 | 2824 | 93 | 1269 | 39 | 75.25 |
| 1 | 151816056636 | 16782557622 | 2915 | 9 | 90 | 5 | 75 |
| 2 | 151816056078 | 16779924360 | 3323 | 9 | 90 | 9 | 75 |
| 3 | 151816055416 | 16781124275 | 4204 | 9 | 90 | 7 | 75 |
| 0 | 151816056074 | 16784746624 | 4252 | 475 | 6615 | 93 | 75.75 |
| 1 | 151816056636 | 16782557622 | 4315 | 9 | 90 | 6 | 75 |
| 1 | 151816056636 | 16782557622 | 4435 | 39 | 450 | 27 | 75 |
| 2 | 151816056078 | 16779924360 | 4461 | 9 | 90 | 7 | 75 |
| 3 | 151816055416 | 16781124275 | 6373 | 9 | 90 | 10 | 75 |
| 1 | 151816056636 | 16782557622 | 6867 | 12 | 135 | 3 | 75 |
| 1 | 151816056636 | 16782557622 | 7612 | 9 | 90 | 5 | 75 |
| 2 | 151816056078 | 16779924360 | 8213 | 27 | 333 | 6 | 75.1 |
| 2 | 151816056078 | 16779924360 | 9535 | 9 | 90 | 11 | 75 |
| 3 | 151816055416 | 16781124275 | 9943 | 9 | 90 | 10 | 75 |
| 3 | 151816055416 | 16781124275 | 10767 | 51 | 684 | 42 | 75 |
| 1 | 151816056636 | 16782557622 | 11593 | 9 | 90 | 5 | 75 |
| 3 | 151816055416 | 16781124275 | 11711 | 15 | 162 | 11 | 75 |
| 2 | 151816056078 | 16779924360 | 12011 | 9 | 108 | 11 | 75 |

The archive contains global-vertices and global-support JSON files indexed by component. The recap indexed by worker part lists their individual SHA-256 values.

| Output | SHA-256 |
|---|---|
| Archive 16784746624 | 888785880fdab4bcff6ae29436e0c11e4cd16541d1c3e8e637fe6c75db2237a9 |
| global-recap-0.json | 8aedd56f97e4149fef12a45968d291ac2090ab1ae1324fa5e1ba04d3884d7379 |
| Archive 16782557622 | 7be2485a5b822e5b25ce2a44d6ab67c65c9618724166cfddcc224dba97c19756 |
| global-recap-1.json | 00dfc74591f17c8d90fcc1eefa1e9dd86bae94e6aa5554c9631d22c3b2003053 |
| Archive 16779924360 | d5d6ef6a488f7d8e5d65b4566a8732d9be615bca7af32f593bd90876d07ba5d9 |
| global-recap-2.json | 50d47918f51d8bbd62e2bdeb8e8c2ce1354f3295d1bcd069e062c2780d720f83 |
| Archive 16781124275 | e529a39a37d5d98462423e5a984390fbc12feacb680d80278b3d1adaba6b7824 |
| global-recap-3.json | 06ef28c9d0e794a0f533baa087d06f965d9610f28f479a49da7f4495397c23ab |

There are 432 nonzero side-vertex records. The two focal signs and displacement pass on all 1034 pairs with 232928 leaves. The additional endpoint bound from the same six-coefficient test is below $3.369\cdot10^{-8}$, giving a total below $1.337\cdot10^{-7}$ from the base. In particular $D_0<2.98646027$. The same global transfer gives reach at least $.298749$ and the same axial and image argument gives $\delta_{\rm mat}>.30018D_0$ with strictly positive image distance at that time.

The whole metric test took 2532 boxes on the changed region. The following counts include all unchanged pairs with their previous 689-pair tests, using a single smooth comparison for the new movie.

| ppm | Changed pairs at the indicated level | All pairs at or below the level |
|---:|---:|---:|
| 75 | 1007 | 12213 |
| 75.1 | 15 | 12228 |
| 75.25 | 6 | 12234 |
| 75.4 | 2 | 12236 |
| 75.5 | 2 | 12238 |
| 75.75 | 2 | 12240 |

The first row pools 490 changed pairs at 74.5 and 517 at 75. The two requiring the last row in this verification are $(58,76)$ and $(59,76)$. In particular the largest component had a sampled optimization value of about 74.9571 ppm, which was insufficient to obtain a verified 75 ppm estimate on that component. The best whole-sphere upper bound remains 75.4 ppm on the preceding movie. This new computation advances the coverage at 75 ppm. Each reported level is only an upper bound.

## An overlapping layer over the eight exterior contacts

[Script](../scripts/r940_nested_physical_contact_corrections_on_all_118_neighbors_of_the_next_eight_outer_contacts.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/cf57076fc1b27dbb3beeaf86866668d4b8bf389f/.github/workflows/angular-projection-at-seventeen-spheres.yml) at cf57076fc1b27dbb3beeaf86866668d4b8bf389f, [run 49341247299](https://github.com/Rogerhu12/math-research-public/actions/runs/49341247299). Use the 1034-pair physical changes just reconstructed. The eight pairs above 75 ppm outside its 475-pair component generate two new components when extended by two pairs in each coordinate direction, diagonals included. These 118 pairs are disjoint from the 475-pair component, as checked by intersecting the two lists of indices. Hence only the updated positions on the other 559 pairs have to be loaded for this computation. Their three archive and individual vertex hashes are checked before use.

| Part | Job | Archive | Component | Pairs | Columns | Nonzero vertex records | ppm |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 151836821119 | 16787899593 | 2828 | 93 | 1341 | 28 | 75 |
| 1 | 151836820198 | 16783803265 | 8110 | 25 | 324 | 5 | 75 |

The archive contains global-vertices and global-support JSON files indexed by component. The recap indexed by worker part lists their individual SHA-256 values.

| Output | SHA-256 |
|---|---|
| Archive 16787899593 | 0e443250b6fee4eb6f2eb4d1dfad12de65dc7f9047a6ea849ccf33aa500bbf1e |
| global-recap-0.json | 792c8b7c1f161b956aa8b3719b13305bf75a8f618d9626963cf9036f76188c79 |
| Archive 16783803265 | c35edd0aa6de801ca034c1061bd547afae53d861f34901a3145931dee7e7f281 |
| global-recap-1.json | 72332e1e8357ee9a4ef05f54bec6f6c275aae9be849f3766e6a16be798986914 |

The same field space is used with integer scale $10^{-12}$ and the old positions retained. The search uses 24 temporal subdivisions of each link, a $21\times81$ grid per spatial pair, a target of 74.79 ppm and up to 30 rounds. Certification afterward uses the full time and spatial intervals. For each of the 118 pairs the two principal curvature signs at $.298749$ and the movement bound of $.00014$ pass with all original and new updates present. The check used 27526 leaves and the metric verifier used 302 boxes. Of the 118 pairs, 50 pass at 74.5 and 68 at 75. Both new outer boundaries have zero two-jets.

The extra endpoint bound is below $2.555\cdot10^{-9}$, hence the accumulated endpoint displacement from the base stays below $1.363\cdot10^{-7}$. The full transfer gives $D_0<2.98646028$, reach at least $.298749$, unchanged signed axial positions and $\delta_{\rm mat}>.30018D_0$ with positive image distance at the same time by the preceding argument. The same smooth comparison procedure on this new motion now covers 12221 of 12240 pairs strictly below 75 ppm. The remaining 19 pairs are all in the previously unchanged 475-pair component. The whole-sphere bound for this motion remains 75.75 ppm.

## A strict whole-motion bound of 75.25 ppm after both nested changes

[Script](../scripts/r940_nested_position_changes_on_every_remaining_pair_after_the_full_1034_pair_reconstruction.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/feb353110490a66dbfcd05afa0cfa0b5c45461a1/.github/workflows/angular-projection-at-seventeen-spheres.yml) at feb353110490a66dbfcd05afa0cfa0b5c45461a1, [run 49341871213](https://github.com/Rogerhu12/math-research-public/actions/runs/49341871213). Restore all four archives of the 1034-pair computation, including component 4252. Among those 475 pairs, the 19 previously not verified at 75 ppm generate 195 by the same two-pair enlargement. Their union is disjoint from the 118-pair union of the preceding section, by direct comparison of the reported component lists. Thus the two new changes can be applied simultaneously. Their fields vanish through two derivatives at all exterior boundaries. Both new rounds are evaluated over the same older positions wherever present.

| Part | Job | Archive | Component | Pairs | Columns | Nonzero vertex records | ppm |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 151839100968 | 16791295931 | 4766 | 120 | 1692 | 53 | 75.25 |
| 1 | 151839101039 | 16786400477 | 7515 | 25 | 324 | 8 | 75 |
| 2 | 151839100264 | 16786056121 | 9356 | 25 | 324 | 28 | 75 |
| 0 | 151839100968 | 16791295931 | 9968 | 25 | 324 | 26 | 75 |

The archive contains global-vertices and global-support JSON files indexed by component. The recap indexed by worker part lists their individual SHA-256 values.

| Output | SHA-256 |
|---|---|
| Archive 16791295931 | f5451fed1353f94bbd53f1361b76f16eb619a4b9cb84a1f1302d9d1314881bcc |
| global-recap-0.json | 2a4356244e4536fc9a89e1371cfd93e0606ce178d4d1da98ac0fae291f1c773a |
| Archive 16786400477 | 729a52f2a406551520c5b20b13a0efebe275c7e51d7229dd8028fc39959c7033 |
| global-recap-1.json | fa7b7fe0fda26905404ba9157b8ae6444db7f5b2006560c13d9a23360e7ad25e |
| Archive 16786056121 | fa15ec29fc1544e2fb235de6624ef177f0b71fc1eefd418e4c7c6f5209167fcf |
| global-recap-2.json | 9099b119de9c64ee5a4b1fc1a58f3091f8ada32afe1ceab3fbfbb22e1c305f6b |

Use the preceding 24-step, $21\times81$ spatial search with 30 rounds and integer units $10^{-12}$. The four new components have 115 nonzero side-vertex records in total. The subsequent full interval test gives 510 comparison boxes and 32708 leaves on those 195 pairs, with both signs of the curvature condition at $.298749$ and the movement bound of $.00014$ throughout. It gives 73 pairs below 74.5 ppm, another 118 below 75, three below 75.1 and the last one below 75.25.

The additional endpoint displacement is below $2.727\cdot10^{-8}$. Since the two latest updates are disjoint in the interiors, only the larger of their endpoint bounds needs to be added to $1.337\cdot10^{-7}$. The accumulated bound from the base is below $1.610\cdot10^{-7}$ and therefore $D_0<2.98646033$. Neither of the two latest supports touches the axis labels. With the preceding displacement transfer and axial critical-value argument, the new movie satisfies
$$
     \operatorname{reach}(Y_t)\ge .298749,\qquad
     \delta_{\rm mat}>.30018D_0,\qquad \delta_{\rm E}>0
$$
with the reach condition throughout and the two displacement conditions at one common time. In particular $.896484760639-.0000005>.30018(2.98646033)$.

On the remaining pairs use the preceding certificates for their unchanged positions. Choosing one smooth comparison as above, the resulting simultaneous counts for the **whole sphere over the full motion** are

| Strict bound in ppm | Pairs at or below this test level |
|---:|---:|
|75|12236|
|75.1|12239|
|75.25|12240|

The four pairs left above the first test level are $(55,76),(56,76),(57,76),(64,76)$, and only $(57,76)$ needs the largest bound. These are verification levels, not lower bounds on the errors. The resulting strict **75.25 ppm** estimate pertains to this new material history. The focal and lower-bound witnesses of the 453-pair movie are not used to assert lower bounds on this one.


## Both remaining regions changed and a strict 75 ppm over the whole motion

[Script](../scripts/r940_testing_deeper_labels_and_changing_actual_positions_on_the_last_four_pairs_of_the_75_25_ppm_movie.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/b843423eb8a8600a50098caf151bb0e19ab1fa58/.github/workflows/angular-projection-at-seventeen-spheres.yml) at b843423eb8a8600a50098caf151bb0e19ab1fa58, [run 49351937677](https://github.com/Rogerhu12/math-research-public/actions/runs/49351937677). Take the entire 75.25 ppm motion above. Apply two more physical fields on the closed rectangles indexed by $53\le j\le59$, $74\le k\le78$ and $62\le j\le66$, $74\le k\le78$. These are the unions of pairs within two index steps of the four outstanding pairs. Direct comparison of the component lists places all 60 pairs inside component 4766, with no overlap with any other component of the 195-pair or 118-pair stages. Hence the new check needs the four original archives of the 1034-pair correction and the archive containing 4766. On the complement keep every earlier change, including the other components in both later stages.

| Part | Job | Archive | Component | Pairs | Columns | Nonzero vertex records | ppm |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 151875279210 | 16794855860 | 5480 | 35 | 468 | 17 | 75 |
| 1 | 151875278439 | 16794940169 | 6398 | 25 | 324 | 20 | 75 |

The archive contains global-vertices and global-support JSON files indexed by component. The recap indexed by worker part lists their individual SHA-256 values.

| Output | SHA-256 |
|---|---|
| Archive 16794855860 | 24188842397691ec2a9b17b255cdba6f75c3da5f3dc336ca22ed62dd19af8843 |
| global-recap-0.json | 0680e3a51597ffab91e8a22dc56b01ab2426892936cd341046baa68a0cc0b13e |
| Archive 16794940169 | f9d9ba1830446faa16744e99737e405dbeff28dcc1b106cc625b22febd2701e8 |
| global-recap-1.json | bc1c35ab2437ade9d497f7b9d79e233fa17f79d5d16e267f1204f871af8d7012 |

Before changing the positions, the extended common-comparison test with limits 14 on radial and temporal recursion and 5 on angular restart left each of $(55,76)$ and $(64,76)$ unresolved. Each worker stops its preliminary scan on its first unresolved pair. Then search on a grid with 33 angular and 129 meridional sites per cell, using 24 temporal subdivisions per half-motion link for proposing contacts. Use the same Cartesian two-jet fields and interior bubbles, with integer units $10^{-12}$, up to 30 rounds and a final search target of 74.76 ppm. There are 37 nonzero side-vertex records. As before they give piecewise linear changes to physical positions on top of the true cubic and affine links and vanish to order two at the spatial support exterior.

For the retained physical positions all **60** pairs pass the full interval test at 75 ppm, including 18 passing 74.5 ppm. The check uses 154 comparison boxes and 9875 geometry leaves. It also verifies the two signed curvature bounds at $.298749$ and movement below $.000028037$ on these pairs. The additional endpoint movement is below $1.258\cdot10^{-8}$, so the accumulated endpoint bound from the original base is below $1.736\cdot10^{-7}$ and $D_0<2.98646035$. No axis label changed. In particular $.896484760639-.0000005>.30018(2.98646035)$.

Every pair outside these rectangles retains its earlier 75 ppm test, because all four previously outstanding pairs lie inside them. The same strict local comparison and smooth partition argument gives **one** smooth tensor on the sphere with strict relative error below **75 ppm** on all 12240 pairs over all 142 links, including the polar and mirror identifications. The movement bound of $.00014$ everywhere and the two-sided focal tests imply the full tube by the preceding transfer. The initial axis and regular-value argument again gives at one common time
$$
                \delta_{\rm mat}>.30018D_0,\quad \delta_{\rm E}>0,
                  \qquad \inf_t\operatorname{reach}(Y_t)\ge.298749 .
$$
This is a change of physical positions with a new common comparison. A bound of one ppm and convergence under refinement of one fixed target remain open.

## Localizing every sharp contact of the 75.25 ppm input

This audit concerns the motion **before** the final 60-pair update. Write $r_*=\min_t\operatorname{reach}(Y_t)$. Then
$$
                    .298749\le r_*<.298753529 .
$$
Every point where a principal curvature has absolute value $1/r_*$ belongs to the first physical side of $(4,19)$ or $(4,20)$, with the stipulated reflections and exchange of axes and time. A sequence approaching the sharp normal chord quotient over the whole motion must also have all limit endpoints there. In particular these neighborhoods are disjoint from all four higher comparison pairs of that input.

[Audit script](../scripts/r940_both_focal_signs_and_true_labelled_curvature_extrema_on_all_material_pairs_at_75_25_ppm.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/a35b0245e43b7a91d88b8db072011f4ab1981d33/.github/workflows/angular-projection-at-seventeen-spheres.yml) at a35b0245e43b7a91d88b8db072011f4ab1981d33, [run 49353511361](https://github.com/Rogerhu12/math-research-public/actions/runs/49353511361). Restore all physical layers of the 75.25 ppm motion including the 1034, 195 and 118 pairs. Test each of 24480 sides separately over its entire 71 links with both signed matrices, trying $.299122$, then $.299$, $.2989$ and $.2988$ if needed, retaining the previous $.298749$ when none of these succeeds. The last column counts leaves at the new accepted bounds only.

| Part | Job | .299122 | .299 | .298749 retained | New leaves |
|---:|---:|---:|---:|---:|---:|
| 0 | 151880940155 | 6117 | 1 | 2 | 993620 |
| 1 | 151880940015 | 6119 | 1 | 0 | 990422 |
| 2 | 151880939747 | 6119 | 1 | 0 | 1000444 |
| 3 | 151880940086 | 6117 | 3 | 0 | 995608 |

| Output | SHA-256 |
|---|---|
| Archive 16793356677 | cc21e26d087a5c55caaa7ccbdfa2f4452908a5e2376905c88bc8e3cd31d3208b |
| global-radius-0.json | ba82f0bb5e3ab242b60ea6249c566ce7d17bd857f73503b2f89f12924fdb7786 |
| Archive 16794680470 | 850db4ae74a1d42df377da06f34319c7b566bdc4e11c04f64c4045fc14034dc2 |
| global-radius-1.json | 4815364918a70a97561e0918eb4fa93e95567bab7710b881be6694252a692a09 |
| Archive 16791859473 | cb88fad88e13a77950298f69028149894356072b6ad8fbd4e35aac94e4b66e28 |
| global-radius-2.json | a8abf78380e928b4496792fcf9eb7a3f31b7b28509bd9d81d8605acd7cefd1e4 |
| Archive 16791364825 | 6f4a096a0e853c99d187a10049c4f73a13859b56fe71112b56802b89543adb3b |
| global-radius-3.json | a6bda69696b45c6253e6adc0cf770900231f40e7f170829bdd653e232030d659 |

The eight sides outside the first column of radius tests are side zero at $(4,19),(4,20),(11,15),(11,16),(84,53),(85,53)$ and side one at $(58,46),(59,46)$. Only the two with angular index 4 need the old bound. All 24478 remaining sides pass at least $.299$, using 3980094 new leaves. For an upper witness, evaluate the first and second forms by the [same interval formula as on the earlier input](./R940-the-three-measurement-regions-at-75-4-ppm-are-separated-from-all-sharp-reach-events.md#two-focal-estimates-on-the-actual-motion), now at vertex $31$, first physical side of $(4,19)$, local angular coordinate $-1/2$ in $[-1,1]$, local meridional coordinate $1$ in $[0,1]$. The reciprocal maximum absolute principal curvature is in
$$
            [\, .298753528874388567170\ \mathord\pm\ 8.11\cdot10^{-22}\,] .
$$
The same label at the start of meridian span 20 has the same center value with radius $9.49\cdot10^{-22}$.

The lower bound on $r_*$ follows from the prior tube proof. The witness gives the upper bound. The position movement throughout is below $.00014$, so [anisotropic transversality](./R940-an-anisotropic-linear-flow-gives-a-larger-position-and-normal-window-on-all-142-links.md#transfer-inequality) holds at every radius up to $.30$. As in the [prior sharp-contact proof](./R940-the-three-measurement-regions-at-75-4-ppm-are-separated-from-all-sharp-reach-events.md#excluding-nonlocal-contact-with-either-endpoint-in-the-high-regions), this excludes coincident centers of opposite normals at the sharp radius. Any contact with two distinct points at smaller separation would include a circular arc of that radius on the surface, giving an extremal principal curvature at each endpoint. For coalescing endpoints use spatial $C^2$ continuity uniformly in time. Thus no sharp endpoint can be on any of the 24478 sides just bounded, including their edges.

## Every limiting label on the strict 75 ppm motion costs more than 69 ppm if frozen

[Full reconstruction and check](../scripts/r940_reprice_frozen_derivatives_and_refine_curvature_margins_on_every_candidate_limiting_cell.py) with [workflow](https://github.com/Rogerhu12/math-research-public/blob/2d91fda4261e9fd5b7a3528b428646a5daf57951/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 2d91fda4261e9fd5b7a3528b428646a5daf57951, [run 49358932941](https://github.com/Rogerhu12/math-research-public/actions/runs/49358932941), job 151900320205. Archive 16794567047 has SHA-256 4bcd3fe03392626bd0bdb8f270800cfd17d449831dd90643c0a05ff88154008e and global-contact.json has SHA-256 f6613588f58f0cacb6e047bd0a3e62857007b0b54615d0c7cafb5b49d89d2e14.

Load all layers of the strict 75 ppm position including both new components from the 60-pair correction. Recover the preceding four radius tables, and recheck both physical sides of all 60 changed pairs and of the eight other pairs not already fully verified at $.299122$. All 120 changed sides pass at $.299122$. Of all 136 sides in the new check, 128 pass $.299122$, four other sides pass $.29908$, two others pass $.299$, and two retain $.298749$. The 134 new successes use 13406 leaves. This proves that the preceding localization and interval for $r_*$ still hold.

On the eight earlier pairs test the true material first derivatives at the knots
$$
  0,1,2,3,4,5,8,12,16,20,25,30,32,34,36,38,40,42,43,
       45,47,50,52,55,58,61,64,68,71
$$
and their reflections about knot 71. Use the same strict [two-knot Bernstein inequality](./R940-the-three-measurement-regions-at-75-4-ppm-are-separated-from-all-sharp-reach-events.md#a-uniform-gap-on-every-material-point-attaining-the-sharp-radius) on each subbox, with the two rescaled coordinate directions and the sixteen oblique choices $(i,\pm4)$, $1\le i\le8$. The trial directions are fixed across the two times in each test, and may vary between subboxes. For $A,B$ the two squared speeds, the accepted integer $p$ requires **all** lower endpoints of the 77 controls of $10^6(A-B)-p(A+B)$ to be strictly positive, including the angular remainder. Use up to six binary subdivisions of the product table and up to two angular restarts. The search for these lower bounds does not need to include knot 31 where the upper witness for the radius was found.

| Pair | Physical side in the radius table | Verified radius | Strict lower bound in ppm | Subboxes |
|---|---:|---:|---:|---:|
| $(4,19)$ | 0 | .298749 | 69 | 192 |
| $(4,20)$ | 0 | .298749 | 69 | 256 |
| $(11,15)$ | 0 | .29908 | 70 | 57 |
| $(11,16)$ | 0 | .29908 | 70 | 19 |
| $(58,46)$ | 1 | .299 | 71 | 1 |
| $(59,46)$ | 1 | .299 | 71 | 3 |
| $(84,53)$ | 0 | .29908 | 67 | 177 |
| $(85,53)$ | 0 | .29908 | 69 | 54 |

In particular every limiting material endpoint of sharp normal chord quotients has this obstruction at its fixed label, even allowing **any** one positive comparison tensor at that label. It applies to a new motion only if the directional derivative data used for the lower bound are retained. The proof does not exclude changes of material maps or physical positions there.

## Changing the actual limiting foot gives a strict 75 ppm motion with tube .299

**Proved with interval arithmetic.** Modify the preceding strict 75 ppm motion only in the twelve pairs $3\le j\le5$, $18\le k\le21$ and their reflected copies. The support misses all 689 original correction pairs, the 1034-pair layer, and each of the subsequent 195, 118 and 60 pairs by direct comparison of their index sets. Thus within this rectangle the physical base of the preceding section is available before the extra layers. As usual a shared edge on the exterior of a correction support carries its unchanged two-jet.

[Position solve and full check](../scripts/r940_change_principal_curvatures_at_the_actual_limiting_foot_with_a_compact_cartesian_two_jet.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/d8b319e0203d38e0e41c3e8625631e3553980da3/.github/workflows/angular-projection-at-seventeen-spheres.yml) at d8b319e0203d38e0e41c3e8625631e3553980da3, [run 49359494653](https://github.com/Rogerhu12/math-research-public/actions/runs/49359494653), job 151902340341. Archive 16793407674 has SHA-256 c82be32997466b28a0a6cb6b98086ec601c37cb418fade458a6a715086cf1ccb. The vertex and verification files are global-focus.json, SHA-256 cad05108ffe230944abf74ae50342196cc1ee29e3ef61cdacf2d19a1a40e33da, and global-focus-check.json, SHA-256 cff4f97b149588429c4d4c37b485878f0b627904013f1e36cdc5cfd4537e048d.

Use 135 scalar columns from the same interior corner jets and angular bubbles, in three independent Cartesian coordinates. For the search take 25 sites on each spatial axis in each pair, counting repeated boundary sites. At the 7500 sites let $D$ have the two derivative vectors as columns, $G=D^TD$, and $N$ be the unit normal. For a $G$-unit principal direction $v$ let $H$ be the second derivative in that direction and $k=N\cdot H$. The frame of the focal test allows fixed tangential corrections to $H$. Use the same corrections for the variation. At a simple principal value,
$$
                \dot k=N\cdot(\dot H-\dot D G^{-1}D^T H)
                                          -2k(Dv)\cdot(\dot Dv).
$$
Indeed $\dot N=-DG^{-1}\dot D^T N$, and the last term differentiates the squared speed in the denominator. For selecting a trial the directional quotient derivative is also defined with a chosen $v$ held fixed at a tie. Penalize the three whitened Gram variations, the first derivatives and the coefficients in a quadratic objective. Project the active directional tests to a proposed radius $.299035$ and round to the usual integer units of $10^{-12}$. These computations only propose positions.

The resulting field has a single nonzero side-vertex record, on side zero at knot 31, with the usual linear interpolation on the two neighboring links. In particular it changes no initial or terminal point, and leaves the second physical side and every time used in the preceding two-knot lower bounds unchanged. The sampled proposal has smallest focal radius $.2990349872$ and maximum relative Gram change at that knot about $.001565$ ppm. The interval conclusions use the following independent tests.

* All twelve pairs pass **75 ppm** over all their links in 22 comparison boxes. The two signed focal matrices of the modified first side pass at $.299$ on all its links, with 1363 leaves. The displacement check from the original physical base is below $.000038895$ there.
* The other side and all pairs outside the support retain their preceding metric and geometry tests. The preceding audit shows that all those untouched sides pass at least $.299$ because both exceptional sides lie in this support.
* Keep the global displacement window $.00014$ and apply the [position-only anisotropic transfer](./R940-an-anisotropic-linear-flow-gives-a-larger-position-and-normal-window-on-all-142-links.md#a-position-only-version-and-the-marks) with $b=.299$. The initial diameter and endpoint marks are unchanged, and the same critical-value argument works on the unchanged end interval. Use the same smooth partition procedure for a single comparison.

This yields a continuous $C^2$ movie on the closed sphere with
$$
 D_0<2.98646035,\qquad
       \inf_t\operatorname{reach}(Y_t)\ge .299>.10011852D_0,\qquad
       \delta_{\rm mat}>.30018D_0,\quad \delta_{\rm E}>0
$$
and the two displacement conditions simultaneous. Its spectral error on one smooth comparison is strictly below **75 ppm** over all positions and times. The upper witness on side one at $(58,46)$ from the four-part check is untouched. Its knot is 0 in the side convention, local angular coordinate $-1/2$, and local meridional coordinate $1/5$. The interval reciprocal maximum absolute curvature is
$$
         [\, .29908873676317898059668137053\ \mathord\pm\ 3.61\cdot10^{-30}\,].
$$
Thus the sharp whole-motion radius of this new position is below $.299088737$. The sharper localization to two pairs in the previous sections concerns the **previous** motion. Reaching one ppm and fixed-parameter convergence remain open.

## Global levels after the radius correction

**Proved by interval verification.** On the last motion, including the change at knot 31, one smooth comparison gives the following simultaneous strict bounds on all times in the listed numbers of closed cell pairs.

| ppm | New pairs at this level | Cumulative |
|---:|---:|---:|
| 70 | 2331 | 2331 |
| 72 | 765 | 3096 |
| 74 | 3266 | 6362 |
| 74.5 | 4855 | 11217 |
| 74.75 | 508 | 11725 |
| 74.9 | 446 | 12171 |
| 75 | 69 | 12240 |

The [reconstruction and interval check](../scripts/r940_intermediate_bounds_on_the_full_sphere_with_every_layer_of_the_seventy_five_ppm_movie.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/93990fbc3d3f7ebacfbc5ddab296b20b94555efa/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 93990fbc3d3f7ebacfbc5ddab296b20b94555efa reproduce [run 49360621933](https://github.com/Rogerhu12/math-research-public/actions/runs/49360621933). Use $j$ modulo three as the part number, with all 102 meridian spans per angular pair. Each file global-prices-i.json for $i=0,1,2$ lists the level and source of each closed pair in that part. The output hashes are SHA-256.

| Part | Job | Archive | Archive hash | Price file hash |
|---:|---:|---:|---|---|
| 0 | 151906407537 | 16798334962 | 70430dc64d4b14bd911fddb69d2b5096ab637020add8330b7b34faadd715d4a1 | 13f2deed5adfa76dec238c80f3d21e63ea13f7cc4951ec31e3afee35f413169d |
| 1 | 151906408194 | 16796533844 | 9ae53fce50bee0262fa04509f82002e86286f48abeca9ec8ce721233e41cd43b | 785be2f1e855526f1cd320d2ff5579c7cf46134006402b7707c1606e0da7b3a4 |
| 2 | 151906408202 | 16798802056 | 25754c65a2e27a5e3984fc9b238deaad4f8825fdeb0e65d264cc7dd846a7ed7f | 65e0f26771b6363890439f43d7fab2e651c338fee13315075fb868388729bb1b |

For the 6362 pairs with original positive upper bounds through 74 ppm and untouched by the 689, 1034, 195, 118, 60 and final 12 pairs, keep the original interval tests above. Reconstruct all positions on the remaining 5878 pairs by adding every relevant layer in order. For each pair run the full two-sign matrix check on both sides and all affine and cubic links, trying 74.5, 74.75 and 74.9 in order. Exactly 5809 pass at one of these levels, using 13533 comparison boxes in total. Use the preceding strict 75 ppm bound on the remaining 69. These 69 are candidates for improvement. The calculation supplies no matching lower bound.

To see simultaneity even at shared boundaries, at each material point take the smallest level prescribed by the closed cells containing it. A strictly feasible tensor at that level works on a neighborhood by compactness of time, after smooth local extension in an ordinary tangent chart. Shrink the neighborhood to avoid all cells missing the point. The resulting tensor therefore satisfies every bound prescribed there. A smooth partition of unity preserves the two strict matrix inequalities at every applicable level. This does not change the physical motion, its tube, or either displacement.

## Retesting all 27 smaller connected regions at 74.75 ppm

**Proved by interval verification.** Start with the last 75 ppm motion of tube radius at least $.299$. Take the 515 pairs listed above 74.75 ppm and add their eight neighbors when available, retaining angular indices in $[0,119]$ and meridional indices in $[1,100]$. None of the 515 pairs is excluded. The 1731 pairs split under edge adjacency into 28 components of sizes 969 and a further 27 totaling 762. For this result retain the original positions throughout the component of size 969. It contains 364 of the original 515 pairs. All 762 pairs in the other components now pass 74.75 ppm over *all* positions and times. Together with the exterior this gives 11876 pairs at 74.75 ppm and all 12240 at 75 ppm, with one smooth comparison on the modified movie.

On each component allow the Cartesian corner jets in the preceding calculations wherever all adjacent cells are present. Use mirrored continuation at angular index zero and tie the two sides at index 120 with alternating signs in the angular jet order. Also allow three compact angular polynomials $.12(1-z^2)^3 z^i$ for $i=0,1,2$ on a single angular span $-1\le z\le1$, times the three radial jets of the quintic interpolant on a pair of neighboring meridian spans. This gives $C^2$ fields even across external boundaries and corner-only contacts between components. A field is specified at the time vertices in units $10^{-12}$ on each physical side with the central time vertex 71 unchanged. Interpolate the change affinely on each link, adding its degree-three elevation on a cubic link. There is no endpoint change of the axis labels since all supports avoid meridian spans 0 and 101.

Use a directional separation search on sampled times to propose integer fields. The interval test is independent of the search. Load the full physical position including the earlier correction at vertex 31. At each changed pair use the full two-sided matrix test, both signed focal tests at $.299$, the old displacement test relative to the original physical base and the separate endpoint test for the new correction. Choose complete regions exactly as indicated below, without mixing two sets of jets on one region. The region index is $102j+k$ at the lexicographically first pair.

| Script | Workflow | Run and job | Part retained | Archive | Archive SHA-256 | Recap SHA-256 |
|---|---|---|---|---:|---|---|
| [Source](../scripts/r940_separate_real_times_and_refit_all_contacts_in_the_515_pairs_above_74_75.py) | [fde3a4ba](https://github.com/Rogerhu12/math-research-public/blob/fde3a4ba91759991ecf60e77f5de732edc3e0ce3/.github/workflows/angular-projection-at-seventeen-spheres.yml) | [49370644939 / 151942189968](https://github.com/Rogerhu12/math-research-public/actions/runs/49370644939/job/151942189968) | 1 except 8213 | 16800923171 | 818918eaf2238552581613531a1abeb297185b4159121479bb2c5a0bba518af2 | e95891162acbfcfbb2599aadd149dd29223e7e7e5465789c18cfd133ca13b183 |
| [Source](../scripts/r940_separate_real_times_and_refit_all_contacts_in_the_515_pairs_above_74_75.py) | [fde3a4ba](https://github.com/Rogerhu12/math-research-public/blob/fde3a4ba91759991ecf60e77f5de732edc3e0ce3/.github/workflows/angular-projection-at-seventeen-spheres.yml) | [49370644939 / 151942190074](https://github.com/Rogerhu12/math-research-public/actions/runs/49370644939/job/151942190074) | 2 except 1430 | 16799644431 | bb48b64a6162a3d5b6c48cedf4fb3fba41771d51f419467ecf1be6f6daf1729e | f0eaa12924536ecae19d53c1576a1a18c78ced098ad368d618cd6dc1ba9e2978 |
| [Source](../scripts/r940_refit_the_84_pairs_at_the_two_smaller_residual_regions_on_a_finer_time_grid.py) | [e1e06013](https://github.com/Rogerhu12/math-research-public/blob/e1e06013af6498476da9798e0749205b10b5769f/.github/workflows/angular-projection-at-seventeen-spheres.yml) | [49375437455 / 151959351300](https://github.com/Rogerhu12/math-research-public/actions/runs/49375437455/job/151959351300) | 0 only 8213 | 16802318187 | a510bad9f2a6129abd67da5b8e05260a1c692e9e43c632cf8922bab2f783d766 | beca274bb2aeb59aba337b591349a6a99058dcaaed9f7f1b9b00548fd61086e4 |
| [Source](../scripts/r940_retest_before_the_large_curvature_response_on_the_48_pairs_next_to_the_waist.py) | [348261c7](https://github.com/Rogerhu12/math-research-public/blob/348261c7ea355b48da2f1f770d6dd99188ff4de7/.github/workflows/angular-projection-at-seventeen-spheres.yml) | [49378259798 / 151969512842](https://github.com/Rogerhu12/math-research-public/actions/runs/49378259798/job/151969512842) | 0 only 1430 | 16803736570 | bbdef7bb00e7c74e71ea93e07d4eb80e44ea5db6b3445e321907caead1833215 | 0bbd744532ff4706c515829e121e7bfc674bf14405d0dbc96ade788c1c638644 |

Each global-recap file specifies the SHA-256 of each region's global-vertices file with positions and global-support file with the interval tests. In the second calculation for region 1430 the later candidate had two pairs failing even the attempted 76 ppm test. Use the third calculation for this region, which stops at the earlier step. Region 8213 uses the second calculation. These choices give 536 successes at 74.5 ppm and another 226 at 74.75 ppm in 1865 comparison boxes and 313794 geometry leaves. In the new supports the displacement from the original base is below $.000082145$. On either endpoint the added displacement is below $2.174\cdot10^{-8}$, using the maximum across disjoint interiors. Thus the initial diameter is below $2.98646035+2(2.174\cdot10^{-8})<2.98646040$.

Keep the same $.00014$ whole-motion displacement bound and apply the same tube transfer as for the 75 ppm input. In particular $.299>.10011852 D_0$. The unchanged axis labels and $.896484760639-.0000005>.30018(2.98646040)$ give the same simultaneous strict material and image conditions, by the preceding choice of a noncritical radius. The smooth partition argument above applies with the new levels. These levels are certified upper bounds only.

## All 28 components and the 17 remaining pairs

**Proved by interval verification.** Use the 27 regions just retained and add the entire remaining component, number 75. The additional [source](../scripts/r940_separate_real_times_and_refit_all_contacts_in_the_515_pairs_above_74_75.py) uses [part zero](https://github.com/Rogerhu12/math-research-public/actions/runs/49370644939/job/151942189241) of the [same workflow](https://github.com/Rogerhu12/math-research-public/blob/fde3a4ba91759991ecf60e77f5de732edc3e0ce3/.github/workflows/angular-projection-at-seventeen-spheres.yml). Archive 16804537039 has SHA-256 08b55bc1db0f7ba1a3d11bdad7d0531191827d7b3cb7b885a8bfbbd3e99b26bd. Its global-recap-0.json has SHA-256 a88fe95f7f304692191ff1fb5637f122491526aeb7be25bfd80184f092ebdf0d. Use the 98 vertex records of global-vertices-75.json with SHA-256 94a953a5f2f668325b0d2fa939f3f122b98446049fb929d9de89a8a78ffa7b3c.

Of these 969 pairs, 405 pass 74.5 ppm, 547 more pass 74.75 ppm, 15 more pass 74.9 ppm and the remaining two pass 75 ppm. This uses 2866 comparison boxes and 189388 geometry leaves. The only pairs needing the two higher levels in these tests are
$$
\begin{array}{c|l}
 k&j\\ \hline
 66&73\\
 71&27,45,47\\
 73&44\\
 76&1,28,29,55,56,57,58,65,67,68,69,91 .
\end{array}
$$
Only $(65,76)$ and $(68,76)$ need the last level. The signed focal bounds hold over all 969 pairs at $.299$. Displacement on this component from the original physical base is below $.000099024$ and the additional endpoint displacement is below $3.27\cdot10^{-8}$. The supports of the preceding 27 regions have disjoint interiors from this one. Thus
$$
  D_0<2.98646035+2(3.27\cdot10^{-8})<2.98646042,\qquad
              .896484760639-.0000005>.30018(2.98646042).
$$
Apply exactly the preceding tube and marked-axis arguments, with the motion unchanged outside these 28 components. For one smooth comparison, all 12240 pairs are strictly below 75 ppm, **12238** strictly below 74.9 ppm and **12223** strictly below 74.75 ppm. The whole tube has radius at least $.299$, and at one common time $\delta_{\rm mat}>.30018D_0$ and $\delta_{\rm E}>0$.

## A second correction covering all seventeen pairs

**Proved by interval verification.** Use the complete preceding choice on 1731 pairs, including its replacement records for 8213 and 1430. The [program](https://github.com/Rogerhu12/math-research-public/blob/f0ec2e010c3c718071ac445cc7cc3a9ff14a9356/topics/visible-flex-new-mechanism/scripts/r940_close_the_seventeen_remaining_pairs_on_both_sides_of_the_142_links_at_radius_299.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/f0ec2e010c3c718071ac445cc7cc3a9ff14a9356/.github/workflows/angular-projection-at-seventeen-spheres.yml) restore those physical fields with the earlier fields including the change at vertex 31. Run part zero at f0ec2e010c3c718071ac445cc7cc3a9ff14a9356, [run 49381560140, job 151981299186](https://github.com/Rogerhu12/math-research-public/actions/runs/49381560140/job/151981299186). Archive 16806848296 has SHA-256 71f4fd335fc892b48f81ddad7fee031f18da9f7051eac58df3e17cdc8d253696. The global-recap-0.json SHA-256 is 0087fb8572bdd04b006f80bf376c22c7e2fbdc2ebb99627e7d35a89b9e550cd1.

For each of the seventeen listed pairs include every pair at coordinate distances at most two, intersecting with $0\le j<120$ and $0<k<101$. Use all seven edge-connected components of the union. On top of the restored positions add the corresponding global-vertices file from this run. The nine-column fields at each interior corner and compact angular field use the same quintic radial interpolation, units $10^{-12}$ and parity restrictions as above. Only the first 71 vertices on each side can change. The added fields interpolate affinely over each link, including over the cubic positions. Outside this union the additions vanish with their spatial derivatives through order two at all free boundaries. At the two angular reflection edges use the existing parity constraints and the reflected polynomial. The components have disjoint interiors. Their new supports may cross previous boundaries, so test the *sum* of all actual fields throughout each new support.

The table lists the numbers of pairs accepted at each level among the tests made on that component. The final column identifies the additional integer field in global-vertices for that region by SHA-256.

| Region | Vertex records | 74.5 | 74.75 | 74.9 | Additional field |
|---:|---:|---:|---:|---:|---|
| 2619 | 18 | 18 | 37 | 0 | c65251ea91a652906323d22fd4229a96d4c3be395d31f6ac04747778820d41e2 |
| 4355 | 52 | 13 | 35 | 0 | d6c25040240542485f9345763dfe232a78d031bc2f206709b4ee1c6505c90c04 |
| 6500 | 31 | 8 | 37 | 0 | d7e3ed1fda8dc65d598eb77c6c0334b172201ca98a41cc17dc5e05fac0822a25 |
| 5480 | 47 | 14 | 24 | 2 | 0c98da02e2ffebcddd0f0a28881bce4c42562e2ec4010aedb2c8b0b0a6cf6024 |
| 7306 | 11 | 20 | 5 | 0 | 37ba74a8c6c907d0634521b77d80b46b694c208559ca62be6a4eacfd4f73507e |
| 9152 | 15 | 17 | 8 | 0 | d7a58bd346e1aa1f6b9b1fb9e20bc299af8ac0de4e61f785edf13a12d73ee2c2 |
| 74 | 8 | 16 | 3 | 1 | 6be19de5e86a938075abe7d99e4b97a61cfa10b3e9bc421e8f2d5a453fff5293 |

All 258 pairs pass, in 794 successful comparison boxes and 45536 geometry leaves. Of these pairs 106 pass at 74.5 ppm, another 149 at 74.75 ppm and the remaining $(3,76),(54,76),(57,76)$ at 74.9 ppm. The full curvature check on the 142 links in the changed regions uses $.299$, with no failures and displacement below $.000097749$ from the original base. Thus the previous $.00014$ bound survives globally. At the endpoints the maximum further physical displacement is below $5.524\cdot10^{-8}$. Therefore
$$
 D_0<2.98646042+2(5.524\cdot10^{-8})<2.98646054,\qquad
 .299>.10011851D_0,\qquad
 .896484760639-.0000005>.30018D_0 .
$$
The same axis and noncritical-value argument applies because no waist points changed. The tube transfer and smooth common comparison construction give one closed motion with reach at least $.299$, simultaneous $\delta_{\rm mat}>.30018D_0$ and $\delta_{\rm E}>0$, and **all 12240 pairs below 74.9 ppm**. Of these, 12237 are below 74.75 ppm. As before, failure to certify a lower level is not a lower bound.

## Every pair below 74.75 ppm with radius 0.299

**Proved by interval verification.** Restore all seven preceding additions, including the three pairs previously certified only to 74.9 ppm. The [program](https://github.com/Rogerhu12/math-research-public/blob/0ff1b33b184d19eb628ccbe832ba65fe84ad0d23/topics/visible-flex-new-mechanism/scripts/r940_check_the_last_three_motion_cells_on_the_common_74_75_ppm_level_at_radius_299.py) at 0ff1b33b184d19eb628ccbe832ba65fe84ad0d23 adds two fields using the [same interpolation and proof routines](../scripts/r940_close_the_seventeen_remaining_pairs_on_both_sides_of_the_142_links_at_radius_299.py). Only the search changes, with finer material and time grids and more contact rows. Use [part zero of the workflow](https://github.com/Rogerhu12/math-research-public/blob/0ff1b33b184d19eb628ccbe832ba65fe84ad0d23/.github/workflows/angular-projection-at-seventeen-spheres.yml) in [run 49387910217, job 152003878795](https://github.com/Rogerhu12/math-research-public/actions/runs/49387910217/job/152003878795). Archive 16807747627 SHA-256 cf8a759441197320973304e9278c7d41275fef0d779e323ed3a5ea560651186e. The global-recap-0.json SHA-256 is d3a9c862a182cbf117e9510e9396183bb6ed1a86607a6474ac5cf0701203cf7b.

Both new supports use the meridional indices $75,76,77$. The angular indices are $2,3,4$ and $53,\ldots,58$ respectively. The additions are the integer records in the following global-vertices files, in the same units $10^{-12}$ as before.

| Region | Records | SHA-256 | 74.5 ppm | Further 74.75 ppm | Comparison boxes | Geometry leaves |
|---:|---:|---|---:|---:|---:|---:|
| 279 | 5 | 250fd6383461404c1b38295195e6c5b62fe6754650579466f1f3dcdc2ee56e52 | 6 | 3 | 23 | 1887 |
| 5481 | 21 | 3ee241b30f71e53b0828946260e2bacd698b24bb3d3bec6a974f765c9fcbf99a | 8 | 10 | 61 | 3085 |

The proof includes all 27 pairs after adding the new actual fields, over every point and all 142 links. Neither the comparison nor the two signed curvature bounds at radius $.299$ had an unresolved box. The new displacement from the physical base is below $.000016745$ in this union. The additional endpoint displacement is below $4.064\cdot10^{-9}$. The preceding argument outside the union, with the same tube transfer, smooth comparison and unchanged axis labels, now gives
$$
 D_0<2.98646054+2(4.064\cdot10^{-9})<2.98646055,\qquad
 .299>.10011851 D_0,\qquad
 .896484760639-.0000005>.30018285 D_0.
$$
In particular all **12240 pairs pass 74.75 ppm** on one smooth comparison. The whole tube has radius at least $.299$ and $\delta_{\rm mat}>.30018285 D_0$ and $\delta_{\rm E}>0$ hold at the same time.

One can additionally make the [symmetric physical middle change](./R940-a-physical-change-of-the-middle-turn-with-a-full-bridge-under-0-128-ppm.md) with its full conclusion on the short turn. These 27 pairs are disjoint from its four material pairs, so their entire time histories on the latter stay as in that proof. In particular the local comparison bound $74.378$ ppm on the actual middle bridge still lies strictly below $74.75$. Repeat the compactness and partition argument there with this new global threshold. For all sufficiently small time supports the motion with that replacement has the same guarantees just proved, and its error specifically against the new induced metric $H_1$ is below
$$
            \frac{2(74.75\cdot10^{-6})}{1-74.75\cdot10^{-6}}
                       <149.512\cdot10^{-6}.
$$
The smooth comparison yielding 74.75 ppm is chosen independently of this last induced metric.

## Evaluating the first position in the physical chart

For reuse in numerical solves, the [coefficient reader](https://github.com/Rogerhu12/math-research-public/blob/084c7dcdc69ee460a84720de4d7f54125b2d0ec1/topics/visible-flex-new-mechanism/scripts/r940_the_initial_physical_displacement_and_both_angular_halves_after_all_74_75_ppm_updates.py) at 084c7dcdc69ee460a84720de4d7f54125b2d0ec1 restores the additional first-position field relative to the forty-interval motion **including** lifted-pressure.npz and the earlier compact and successive terms. Use its [workflow](https://github.com/Rogerhu12/math-research-public/blob/084c7dcdc69ee460a84720de4d7f54125b2d0ec1/.github/workflows/angular-projection-at-seventeen-spheres.yml), [run 49391124272, job 152015321771](https://github.com/Rogerhu12/math-research-public/actions/runs/49391124272/job/152015321771). Archive 16809571508 has SHA-256 44fe7ba7c4628156ede99de1ebd2f7d57de3f5da2ef03b5ae67e63f446e6a95e. The initial-extra.npz SHA-256 is 010f8716d8e63694a14cad2042855ec50c8aded259cdf73b7b29f93761cc9ccf. The array of coefficients, in little-endian row-major binary64, has SHA-256 dd674966213db8c80232b7341217218a45457d3a7eec6bd1469e70dde99d8687.

All later additions depend linearly on their individual vertex fields. Select time index zero in the sparse records and dense fields, replace the underlying position by zero, and apply the same physical additions on their actual cells. This is exactly the additional position before rounding. The reader keeps the two angular halves separately. There are 3031 nonzero cells. For $v_k\le v\le v_{k+1}$ and $j\le480\phi/\pi\le j+1$, write $r=(v-v_k)/(v_{k+1}-v_k)$ and $u=960\phi/\pi-2j-1$. The correction in physical world coordinates is
$$
           \sum_{i=0}^5 \binom5i r^i(1-r)^{5-i}
                 \sum_{b=0}^8 \mathrm{coeff}[j,k,:,i,b]\,u^b .
$$
The six rows returned by evaluate are its value and derivatives in order $v,\phi,vv,v\phi,\phi\phi$. Optional $L,M$ divide the corresponding first derivatives and divide the second derivatives by $L^2,LM,M^2$. The default returns the literal derivatives. The remaining axes are the three coordinates followed by the broadcast shape of the inputs. These are derivatives of the piecewise polynomials. Sampling was used only for a diagnostic. The first and last radial spans have exactly zero correction, so the two marked half-chords and the true pole treatment remain those of the [forty-interval input](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md). In particular $1.3352075316787336<X_0<1.3352075316787337$ and $.4387227710397193<Y_0<.4387227710397194$.

The numerical archive converts coefficient interval midpoints to binary64. The certified tube and spectrum above refer to the unrounded definitions and their interval enclosures.
