# Simultaneous physical corrections from the matched material directions on the sixteen-region sphere

**Proved by interval verification.** On the [sixteen-region sphere with the two single-cell corrections](./R940-sixteen-disjoint-physical-fields-on-the-entire-thick-motion.md), new position controls on disjoint supports preserve the global strict 75.75 ppm comparison and give **strictly below 75.5 ppm** over the full time interval on 171 of the 172 closed pairs at $55,97,110$. The remaining pair passes 75.6 ppm. In particular one of the new support tests includes the [old endpoint obstruction at 97](./R940-a-two-endpoint-bound-at-76-0248496-ppm-and-a-physical-update-below-it-on-the-entire-support.md). Its two differentials are allowed to change here. This is a local strengthening with a simultaneous global comparison, without claiming a global 75.5 ppm bound or fixed-metric convergence.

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

## Combined comparison

On each listed closed rectangle both signs at the stated strict tolerance have been verified over all 142 links. On the remainder keep the original verification and physical fields. The boundaries agree through the spatial two-jets, and different closed supports can meet only where the changes vanish through order two. First cover the closed stronger set by neighborhoods carrying a local comparison tensor meeting its strict tolerance at every time. Use compactness of the time interval to choose a single neighborhood for all times at each point. Cover the complement by weaker neighborhoods that avoid the closed stronger set, and take a subordinate smooth partition of unity. The two signs are affine in the comparison tensor. This produces a single smooth metric for both the stronger closed set and the entire sphere.

The [position criterion](./R940-an-anisotropic-linear-flow-gives-a-larger-position-and-normal-window-on-all-142-links.md) combines the movement and curvature tests on every support and the unchanged exterior, giving the stated embedding and reach. All endpoint changes are below $10^{-7}$ from the original 72-row input and do not add on different supports, so the diameter is below $2.98646+2\cdot10^{-7}$. The mirror and axis histories are unchanged. Apply the [critical-value selection](./R940-seven-simultaneous-changes-of-real-position-on-the-thick-142-link-motion.md#angular-products-and-a-verified-endpoint-change) to the new initial shape. With the unique inversion center still fixed, select an axial length avoiding the critical squared radii on that shape and retaining a marked gain over $.896484760639-.0000005>.30018(2.9864602)$. The selected image is then incongruent to the first at this same time.
