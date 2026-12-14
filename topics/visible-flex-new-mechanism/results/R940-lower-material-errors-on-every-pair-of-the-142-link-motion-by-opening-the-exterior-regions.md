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