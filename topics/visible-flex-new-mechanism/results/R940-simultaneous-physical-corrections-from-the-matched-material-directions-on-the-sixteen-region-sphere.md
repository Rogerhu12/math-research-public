# Simultaneous physical corrections from the matched material directions on the sixteen-region sphere

**Proved by interval verification.** On the [sixteen-region sphere with the two single-cell corrections](./R940-sixteen-disjoint-physical-fields-on-the-entire-thick-motion.md), new position controls on disjoint supports preserve the global strict 75.75 ppm comparison and give **strictly below 75.5 ppm** over the full time interval on all 689 changed closed pairs after joining two angular regions and including ten more pairs. The preceding version keeps the original sixteen supports and passes 75.6 ppm on all 679 of their pairs. In particular one of the new support tests includes the [old endpoint obstruction at 97](./R940-a-two-endpoint-bound-at-76-0248496-ppm-and-a-physical-update-below-it-on-the-entire-support.md). Its two differentials are allowed to change here. This is a local strengthening with a simultaneous global comparison, without claiming a global 75.5 ppm bound or fixed-metric convergence.

The new family is continuous in spatial $C^2$ with $D_0<2.9864602$ and reach at least $.298749$ over every time link. The same physical time realizes $\delta_{\rm mat}>.30018D_0$ and $\delta_{\rm E}>0$.

## Construction

Start with the [sixteen-region sphere](./R940-sixteen-disjoint-physical-fields-on-the-entire-thick-motion.md). The baseline for each of $c=55,97,110$ is the complete eight-product increment in archive 16759284653, SHA-256 8a1dfff05425ced8c86de2b9545bbb1580d89a061e71f6d3abf54dca9e1a3a4f, with the per-file hashes and the scales in that proof. For any newly accepted region take this baseline **before** any later single-cell changes. Add the new integer table for that region. Keep the input physical array and reference positions, scales and all other small fields on the same support convention.

Use $x_0=480\phi/\pi$, $x_1=240-x_0$. Use the [independent radial two-jets](./R940-two-disjoint-position-fits-give-a-76-1-ppm-comparison-throughout-the-thick-sphere-motion.md#physical-amplitudes-at-interior-meridian-knots) with centering at each interior radial knot of the rectangle, not its two-region coefficients. The angular basis consists of centered cardinal cubics, with the first center two cells after the left boundary and the last center two before the right. Each record $(s,t,A)$ in strain-vertices adds the Cartesian coefficients $10^{-12}A$ in the stated order **before** physical scaling. This includes $t=0$ on both sides. The table vanishes at $t=71$. Add the changes affinely on every link, using the corresponding affine controls inside the cubic links. Reflect and reverse the second half as before. The compact two-jets vanish through order two on every boundary of the rectangle. Thus the new fields give a continuous family in spatial $C^2$.

## Accumulating the pressure rows

This section determines the integer proposal. Only the interval tests below enter the upper bound. On every paired cell start with 11 angular by 41 meridian positions including the true knots and sixteen subdivisions per time link. Retain at most 60 high labels with the separation test in the source, plus 15 guard positions. Evaluate the actual updated Cartesian differential $F$ in a frame normalized by the reference. For each material label consider two groups of observed clocks and directions $v_i$, with nonnegative weights $a_i,b_i$ of sum one in each group such that
$$
 \sum a_i v_iv_i^\top=\sum b_i v_iv_i^\top .
$$
Use the same-direction pair or crossing chords of the [material test](./R940-two-real-contact-witnesses-above-78-13867-and-76-36529-ppm-before-and-after-the-physical-changes.md). Let $A=\sum a_i|F_i v_i|^2$ and $B=\sum b_i|F_i v_i|^2$. Holding this particular test fixed, its value $(A-B)/(A+B)$ has differential
$$
 \sum_i \frac{4(Ba_i-Ab_i)}{(A+B)^2}\,\langle F_i v_i,\delta F_i v_i\rangle.
$$
Each increment in this formula includes the true time weights of the displacement coefficients. Hence a single row can involve two or four directions and several distinct position vertices. Up to 300 such rows per iteration are retained from the most expensive labels and added to all previous rows. Both the local comparison and the rows are recomputed on the updated physical positions.

Write the stored affine excesses in ppm as $M x+b$, with the coefficient unit $10^{-6}$ before rescaling. Multiply the columns at vertex zero by $.45$ when passing to variables with uniform quadratic regularization. With this rescaled matrix solve approximately for a nonnegative $z$ minimizing
$$
 \tfrac12\|M^\top z\|^2+\tfrac\eta2\|z\|^2-b^\top z .
$$
Use $-M^\top z$ as a proposal in the rescaled variables. Here $\eta=.022$ for the first six iterations and $.006$ thereafter. Undo the column scaling in the primal position, blend with the best sampled incumbent, and round to the stated $10^{-12}$ increment. The source fixes the step sizes and stopping rules. The affine rows have no role as bounds on a finite displacement.

## Interval verification

Use the [joint comparison and geometry test](./R940-a-physical-displacement-fitted-to-all-three-strains-on-the-high-rectangle.md#acceptance-of-the-finite-update) on both physical members of each pair. The common comparison has two strict signs against **all** time links. Its spatial Bernstein combinations give a tensor at every point. Both curvature signs are tested at radius $.298749$ and movements against the original base at $.00014$. For the initial displacement, add the archived and the new fields at vertex zero before enclosing each Cartesian component of its six meridian coefficients over the normalized angular interval. Take the Euclidean bound and apply the true scale. The second side reverses the angular variable on the same enclosing interval. The test uses the entire field at each endpoint, and does not sum maxima over disjoint regions.

[Source](../scripts/r940_accumulate_the_true_directional_prices_with_independent_radial_jets_on_the_three_endpoint_fields.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/3dafadb8f3d4afe127f622fe7d75821e94c6c46e/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 3dafadb8f3d4afe127f622fe7d75821e94c6c46e, [run 49307620811](https://github.com/Rogerhu12/math-research-public/actions/runs/49307620811), selection threshold 75.31 ppm.

| Center | Job | Records | Pairs | Strict ppm | Angular boxes | Geometry leaves | Endpoint bound |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 97 | 151716240065 | 25 | 60 | 75.5 | 124 | 9428 | 3.0517e-8 |
| 110 | 151716240080 | 11 | 40 | 75.4 | 96 | 5955 | 6.9014e-8 |

| Output | SHA-256 |
|---|---|
| Archive 16761714597 | 8485a4d54e12bf147aca98b0f59fba50d3f000b170cff4f185a9f464554035c3 |
| strain-vertices-97.json | a3226616016adea86498fc7af8566699f62228b6cf4fb1a23075d5f5ec73ba10 |
| strain-support-97.json | c43c52388cd92c743bded68ab80d83193e5df555b85584094de9c28f4da6ef4a |
| Archive 16763151425 | fc2de225f865bde8e0058d9bbef93d8a9ffe76c8e56bbff8d84c45e04270c898 |
| strain-vertices-110.json | e21aa14f3617d78bee82415572706c6623353a48cafd68ed2704ddaee64a3eb1 |
| strain-support-110.json | 12231a03c347c855ebfd3296b0843028ff6011ff5dc427cbe3fae0be94a0aa4b |

The 60 pairs at 97 have respective counts $46,3,10,1$ at $75,75.25,75.4,75.5$ ppm. The last pair is $(96,76)$. The 40 pairs at 110 have counts $26,10,4$ at the first three levels. The sampled price histories alone went from about $75.59531$ to $75.32020$ and from $75.61359$ to $75.32253$ ppm. The stated regional tests use the full interval enclosures. 

## Extension to the rectangle at 55

Also use the same source and workflow in the same run with center 55. Keep its archived eight-product field, omit both later single-cell corrections, and add the following independent-knot increments instead.

| Center | Job | Records | Pairs | Strict ppm | Angular boxes | Geometry leaves | Endpoint bound |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 55 | 151716239863 | 32 | 72 | 75.6 | 163 | 12617 | 2.6085e-8 |

| Output | SHA-256 |
|---|---|
| Archive 16761374403 | 2de7f8d9fc29cb64d4b423197349d275b4910c64e036b66fdca8d2ce0480f37a |
| strain-vertices-55.json | a3cbc669f71c34f1ffd7ea88157b70f898967d4f3c3761e7e5fdc2b28744b45f |
| strain-support-55.json | 5e8373d46ae94db4436663b30e29506c0b9ff793c1886d479cf7a1e04735975f |

The sampled peak before the fit was 75.75681 ppm to within .00002, and the best of the fourteen sampled iterates had 75.53046 ppm to within .00002. The independent full comparison checks gave counts $34,13,6,18,1$ at $75,75.25,75.4,75.5,75.6$ ppm respectively. In particular the only pair without the 75.5 ppm certificate in this rectangle is $(60,76)$, touching the edge $x=61$.

For the three updates together use the 75.5 ppm comparison on the 171 successful pairs and the 75.6 ppm comparison on the remaining pair. Keep the [313 complete pairs in the eight further regions](../notes/R940-finding-and-moving-the-dominant-contacts-of-the-79-ppm-physical-family.md#sixteen-disjoint-changes-and-a-three-cell-angular-quintic) already passing 75.5 ppm and the [20 across the middle angle](../notes/R940-finding-and-moving-the-dominant-contacts-of-the-79-ppm-physical-family.md#an-angular-field-crossing-the-middle-label-and-a-second-exterior-correction) at the same threshold. Thus one may impose the stronger strict bound on at least 504 of the 679 altered pairs.


## Full coverage of the sixteen changed regions at 75.6 ppm

Apply the same pressure update and strict checks to the five further supports in the following table. For $36,65,73,60$ start from the [four old two-field inputs](../notes/R940-finding-and-moving-the-dominant-contacts-of-the-79-ppm-physical-family.md), archive 16750356960 SHA-256 2b6278e25f37f8df6c66e3980d7b0e03f14724c56e5905ea8360b0ea3674e09d. Their first two fields are precisely the first two in the eight-product description. Pad the remaining six coefficients by zero. For 66 start from its [eight-product input](../notes/R940-finding-and-moving-the-dominant-contacts-of-the-79-ppm-physical-family.md#sixteen-disjoint-changes-and-a-three-cell-angular-quintic) in archive 16759181838 SHA-256 686bb32ccf54326be44fda9f1c12a33c01dce483873cd9b1d0fe81b4a1f61436. The unchanged support parameters $(c,w,l,a,b,r,v_*)$ are as follows.

| Center | Width parameter | Four meridian indices | $v_*$ |
|---:|---:|---|---|
| 36 | 2 | 53, 55, 56, 58 | .1549625 |
| 65 | 2 | 56, 58, 59, 61 | .17225 |
| 73 | 2 | 64, 66, 67, 69 | .21202 |
| 60 | 2 | 40, 42, 44, 46 | .097 |
| 66 | 3 | 74, 76, 77, 79 | $(v_{76}+v_{77})/2$ |

The additional tables use the same support convention, order, scale $10^{-12}$ and affine interpolation as above. Only center 36 required a nonempty new table to obtain the following bounds. The column of record counts measures the **additional** tables only. Zero records mean that the archived physical field was retained and retested at the new thresholds.

[Source](../scripts/r940_apply_the_paired_pressure_jets_to_all_five_remaining_interior_supports.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/72fdd71b9875fa4dcb310a28fc1c5c4111578c4e/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 72fdd71b9875fa4dcb310a28fc1c5c4111578c4e, [run 49308687186](https://github.com/Rogerhu12/math-research-public/actions/runs/49308687186), selection threshold 75.19 ppm. In the table an endpoint bound of zero denotes no change from the original 72-row movie at the endpoints in that region.

| Center | Job | Records | Pairs | Strict ppm | Angular boxes | Geometry leaves | Endpoint bound |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 36 | 151720029650 | 14 | 40 | 75.4 | 96 | 15140 | 5.25e-10 |
| 65 | 151720029650 | 0 | 40 | 75 | 72 | 9223 | 0 |
| 73 | 151720029650 | 0 | 40 | 75.25 | 78 | 5680 | 0 |
| 60 | 151720030409 | 0 | 48 | 75 | 94 | 14696 | 0 |
| 66 | 151720030409 | 0 | 50 | 75.6 | 103 | 7860 | 3.047e-9 |

| Output | SHA-256 |
|---|---|
| Archive 16763386100 | 9a3d197c26d3da808b9fb1fe3b6fde0ec4c2d9c5d8833621cbd15f0ec1fda396 |
| strain-vertices-36.json | 84fd4d38e0178ff4d5b8b856486fc42cbb7bfd41b01643e8e8ac25f1f5dc06d9 |
| strain-support-36.json | f23fa731a0efe891e59ee8375992863c4b831a12d5876ccdbbeb6a7b0a346388 |
| strain-vertices-65.json | 4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945 |
| strain-support-65.json | 2a0d006648cd2763b427f440f845bd0b4f192a2adbea40d50ad653dc2b9ae4a9 |
| strain-vertices-73.json | 4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945 |
| strain-support-73.json | 2311027293df741b7afcac562b4b3c1b05d9056570478b447521a9b31fece682 |
| Archive 16762884211 | 08b06aaf0212e42616675615522c24284340c906ca81602e227ffb26d76228ec |
| strain-vertices-60.json | 4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945 |
| strain-support-60.json | f643c72feef43f3e1d54903bcdf689beed0add8909a95eb3583efb1b6c5fa080 |
| strain-vertices-66.json | 4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945 |
| strain-support-66.json | 293976d1f2e7141a82c69fdb61993730d4dea70dc848f14c4021c686b0583cb9 |

Every tested pair passes at 75.5 ppm except $(j,76)$ for $j=61,62,67,68,69,70$, all belonging to center 66. Those six pass at 75.6 ppm. Together with the single pair $(60,76)$ above, these are the only seven needing 75.6 among the 679 altered pairs. The other 672 pass at 75.5. To see the count without duplicating a region, the first three rectangles contribute 172 pairs, these five add 218, the eight-region calculation contributes $319-50=269$ after removing its row at 66, and the region straddling the middle angle contributes 20. Use each latest table once. No change to the earlier 11561 exterior comparisons is needed.


## Opening the internal angular boundary and passing 75.5 ppm on all 689 pairs

Use a new rectangle $49\le j<71$, $73\le k<79$. This replaces the previous corrections at 55 and 66, including the single-cell changes. On the two old regions start from the archived eight products of the respective centers. There is **no** old increment on the ten additional pairs $61\le j<71$, $k=73$. The other fourteen regions retain the preceding tests. In particular keep the 36, 97 and 110 increments and their complete checks above.

Use independent tensor products of two-jets at every interior knot $(i,r)$ with $50\le i\le70$, $74\le r\le78$. In the previous separated construction all additional fields had zero two-jet at $x=61$. The new basis includes this line. Define
$$
 J(y,d)=\left(1-10y^3+15y^4-6y^5,\ d(y-6y^3+8y^4-3y^5),\
 \frac{d^2}{2}(y^2-3y^3+3y^4-y^5)\right).
$$
On the adjacent angular span from $i$ to $i+\delta$, $\delta=\pm1$, and the adjacent meridian span from $v_r$ to $v_{r'}$, $\Delta=v_{r'}-v_r$, the nine functions at this corner are
$$
 H\,J_a((x_s-i)/\delta,\delta)\ J_b((v-v_r)/\Delta,L\Delta/H),
 \qquad a,b=0,1,2,\qquad H=C\pi/480 .
$$
Use them on all four incident cells and extend by zero. The one-sided jets agree through second order, with outer two-jets zero, by direct differentiation. Order the 945 columns lexicographically by $(i,r,a,b)$, with the same $10^{-12}$ units, side reversal and affine time rule as above.

[Script](../scripts/r940_recover_joined_angular_and_meridian_jets_across_the_previous_55_66_boundary.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/8a8f2240ca313434ac559dc56318ad5829992969/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 8a8f2240ca313434ac559dc56318ad5829992969, [run 49308246084](https://github.com/Rogerhu12/math-research-public/actions/runs/49308246084), job 151718456227. The selection threshold was 75.22 ppm. Keep at most 500 coupled rows per round and use $\eta=.012$ through the first six rounds and $.003$ afterward. The sampled peak fell from about 75.75680 ppm to 75.28838 ppm. The independently checked integer field has 46 side-vertex records in a single file for the joined support.

| Center | Job | Records | Pairs | Strict ppm | Angular boxes | Geometry leaves | Endpoint bound |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 55 | 151718456227 | 46 | 132 | 75.5 | 338 | 22786 | 2.6085e-8 |

| Output | SHA-256 |
|---|---|
| Archive 16762109346 | 41c13d9c19b286c141749168c5abf288c4ebd18d1d44215e58f30c1a8be1b3c8 |
| strain-vertices-55.json | b86274806b3d7348bdd06788a9ce867ce50df148caea792fdbdfd92e7e42ce93 |
| strain-support-55.json | 2f1e31f903f926f8160a74180b1ff8d2ca49c87d99b74161068e801fad1ad261 |

Of the **132** paired cells in this rectangle, 79 pass at 75 ppm, 40 more at 75.25, 12 more at 75.4, and $(56,76)$ passes at 75.5. All use the full time comparisons. The maximum movement bound from the uncorrected base is below $.00005343$. As the preceding seven exceptions are inside this rectangle and only ten more cells are included, all $679+10=689$ altered pairs now pass at 75.5 ppm. The outside still has 11551 pairs. The entire rectangle, including the additional strip, is disjoint in its interior from every retained correction.

## Moving the contact off the boundary at 71

A separate enlarged variant passes **75.25 ppm** throughout all twelve pairs at angular indices 70 and 71, meridian indices 73 through 78. This includes the [label at 71](./R940-four-directions-on-the-material-line-61-forced-the-joined-update-and-a-second-contact-remains-at-71.md) where **every** comparison tensor previously required more than 75.2754578 ppm. This variant passes 75.5 ppm on 725 pairs and 75.75 ppm over the entire sphere for the same comparison metric within this variant.

Replace the joined rectangle in the preceding section with $47\le j<75,\ 73\le k<79$. Retain the original eight-product baselines of 55 and 66 only where they were present. Use the original unaltered motion on the newly included exterior spans before adding the new fields. The same formula for $J$ now gives $27\cdot5\cdot9=1215$ independent columns, in the same order and with the same physical units. The new rectangle has 36 more pairs and meets none of the other fourteen retained modifications in its interior.

[Script](../scripts/r940_open_the_outer_line_at_71_and_advance_a_moving_directional_threshold_on_both_sides.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/e1dc91f25834eec1af337dd523053bb86ddc5678/.github/workflows/angular-projection-at-seventeen-spheres.yml) at e1dc91f25834eec1af337dd523053bb86ddc5678, [run 49311661017](https://github.com/Rogerhu12/math-research-public/actions/runs/49311661017), job 151730571679. Use 20 iterations with up to 720 rows each. At iteration $i$ starting at zero the penalty threshold is $\max(74.72,75.33-.061i)$ ppm. The best sampled price fell from about 75.75680 to 75.39794 ppm. Use the integer output from this search in place of the preceding joined table.


| Center | Job | Records | Pairs | Strict ppm | Angular boxes | Geometry leaves | Endpoint bound |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 55 | 151730571679 | 48 | 168 | 75.5 | 406 | 28971 | 2.6085e-8 |

| Output | SHA-256 |
|---|---|
| Archive 16766688281 | d646e9fef24b21567bd4645ebe3489dec1c2c6df4a6dd666120440b015c916ac |
| strain-vertices-55.json | 0699a849bc245383e4f0aa0645772d86956ebaadf871bb46446c8ff690a3b0dd |
| strain-support-55.json | 4ca6cf9d646373c7dea48d7da9517cef8b4901f5a3268f910c06676de9aea320 |

The strict interval levels for this rectangle are 111 pairs at 75 ppm, ten more at 75.1, thirty more at 75.25, fifteen more at 75.4 and the remaining two, $(56,76)$ and $(74,76)$, at 75.5. Thus only 151 pairs are certified here below 75.25 ppm. A failed finer test is not a lower bound. All curvature and movement tests passed, with the movement below $.00005621$. To use all three strict bounds on one metric, first cover the twelve stronger closed pairs by neighborhoods meeting their tolerance. Then cover the rest of the 725 pairs by neighborhoods meeting 75.5 ppm and avoiding the stronger set. Cover the complement with neighborhoods avoiding both closed sets. Finish by the partition argument below.

## One reconstruction and all levels on the 689 pairs

The following stronger tests apply to the first joined region $49\le j<71$, before the expansion across 71. The [reconstruction script](../scripts/r940_reconstruct_every_control_of_the_689_pair_motion_and_price_all_tightening_levels.py) at 576e19d0d1535739ff7b6c0412076c922dbae2e3 reads the eight tables below. The [workflow](https://github.com/Rogerhu12/math-research-public/blob/576e19d0d1535739ff7b6c0412076c922dbae2e3/.github/workflows/angular-projection-at-seventeen-spheres.yml) restores the original positions, the choices of the sixteen fields and the four updates. Its routine `position(raw,k,j)` adds the nonzero records with the factors $10^{-10}$ for the original controls and $10^{-12}$ for the new controls. It does so before computing the matrix of derivatives. The old single-cell changes are absent. All cubic control points receive the same affine-in-time increments as in the construction above, including the reflected panels. The physical family therefore has the same curvature and position bounds already proved here.

| Centers | Input table | Archive ID | SHA-256 |
|---|---|---|---|
| 36, 65, 73, 60 | chosen | 16750356960 | 2b6278e25f37f8df6c66e3980d7b0e03f14724c56e5905ea8360b0ea3674e09d |
| 120 | chosen | 16759155255 | b9f3eb74746d7f33515a1ed0d92401ef82bc3fcb5cdd4eff3f4f0a65bfae0d6f |
| 16, 44, 49, 66, 103, 104, 117, 111 | chosen | 16759181838 | 686bb32ccf54326be44fda9f1c12a33c01dce483873cd9b1d0fe81b4a1f61436 |
| 55, 97, 110 | chosen | 16759284653 | 8a1dfff05425ced8c86de2b9545bbb1580d89a061e71f6d3abf54dca9e1a3a4f |
| 36 | strain-vertices | 16763386100 | 9a3d197c26d3da808b9fb1fe3b6fde0ec4c2d9c5d8833621cbd15f0ec1fda396 |
| 55 | strain-vertices | 16762109346 | 41c13d9c19b286c141749168c5abf288c4ebd18d1d44215e58f30c1a8be1b3c8 |
| 97 | strain-vertices | 16761714597 | 8485a4d54e12bf147aca98b0f59fba50d3f000b170cff4f185a9f464554035c3 |
| 110 | strain-vertices | 16763151425 | fc2de225f865bde8e0058d9bbef93d8a9ffe76c8e56bbff8d84c45e04270c898 |

Use the interval verification above on each full closed pair. Test 70 first. If it fails, use bisection on the remaining seven levels, retaining only a successful level. [Run 49312735122](https://github.com/Rogerhu12/math-research-public/actions/runs/49312735122), job 151734383282, produced the following counts.

| Strict ppm | 70 | 72 | 74 | 74.5 | 75 | 75.25 | 75.4 | 75.5 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Recorded | 12 | 22 | 141 | 260 | 160 | 65 | 27 | 2 |
| Cumulative | 12 | 34 | 175 | 435 | 595 | 660 | 687 | 689 |

The last two pairs are $(56,76)$ and $(96,76)$. The counts concern upper bounds only. The comparison construction below applies to these nested closed sets by taking successively weaker neighborhoods disjoint from all previously covered stronger closed sets. In particular a single smooth metric suffices for every entry of the cumulative row and for the original global comparison.

| Output | SHA-256 |
|---|---|
| Archive 16772471221 | 3d3c183374c4a9735e446aa31f2ddef98f81b5724ee546b9a5b234467535eaa6 |
| full-levels.json | c327b8030e6901d76f0c505c15d8a8dd388c9d530b518e7583bf79d3e48d6710 |

## Combined comparison

On each listed closed rectangle both signs at the stated strict tolerance have been verified over all 142 links. On the remainder keep the original verification and physical fields. The boundaries agree through the spatial two-jets, and different closed supports can meet only where the changes vanish through order two. First cover the closed stronger set by neighborhoods carrying a local comparison tensor meeting its strict tolerance at every time. Use compactness of the time interval to choose a single neighborhood for all times at each point. Cover the complement by weaker neighborhoods that avoid the closed stronger set, and take a subordinate smooth partition of unity. The two signs are affine in the comparison tensor. This produces a single smooth metric for both the stronger closed set and the entire sphere.

The [position criterion](./R940-an-anisotropic-linear-flow-gives-a-larger-position-and-normal-window-on-all-142-links.md) combines the movement and curvature tests on every support and the unchanged exterior, giving the stated embedding and reach. All endpoint changes are below $10^{-7}$ from the original 72-row input and do not add on different supports, so the diameter is below $2.98646+2\cdot10^{-7}$. The mirror and axis histories are unchanged. Apply the [critical-value selection](./R940-seven-simultaneous-changes-of-real-position-on-the-thick-142-link-motion.md#angular-products-and-a-verified-endpoint-change) to the new initial shape. With the unique inversion center still fixed, select an axial length avoiding the critical squared radii on that shape and retaining a marked gain over $.896484760639-.0000005>.30018(2.9864602)$. The selected image is then incongruent to the first at this same time.
