# Six cardinal corrections give the whole tenth-diameter tube and preserve the central metric on the physical quartics

**Proved by interval arithmetic.** Use the [actual corrected sixteen pieces](./R940-both-principal-curvatures-and-the-whole-tube-throughout-the-corrected-quartic-sphere-motion.md) and add the six fields below. These $C^2$ positions are still quartic on each time piece. On the complete material sphere at every time, including all sixteen pieces and their junctions, they satisfy
$$
 D_0<2.9868,\qquad \operatorname{reach}X_t\ge .298699>.1D_0,\qquad
 (1-.000360)g<X_t^*e<(1+.000360)g .
$$
The metric $g$ is the [same central first form](./R940-a-single-explicit-central-metric-on-the-entire-corrected-motion-of-embedded-spheres.md). At every time $7+1023/1024\le s<8$ on the exchanged terminal piece the two simultaneous comparisons remain
$$
              \delta_{\rm mat}>.89640645>.30012268D_0,\qquad
              \delta_{\rm E}>0 .
$$
The target of one ppm over the complete motion remains open, as does convergence under refinement of one frozen input.

## Six explicit fields

Keep all five compact archive corrections from the preceding family. In the independent half index the sectors $j=0,\ldots,7$, writing $t=s-j\in[0,1]$. Let
$$
 b(z)=
 \begin{cases}
  2/3-z^2+|z|^3/2 & |z|\le1,\\
  (2-|z|)^3/6 & 1\le|z|\le2,\\
  0 & |z|\ge2.
 \end{cases}
$$
For every row of the table add in the fundamental region of sector $j$
$$
      10^{-12}A\,b(768v-r)\,b(960\theta/\pi-w)\,
           \sum_{k=0}^4 c_k\binom{4}{k}t^k(1-t)^{4-k}.
$$
Use the old material and spatial mirrors to extend. The five digits are $c_0,c_1,\ldots,c_4$. Two fields span a time junction, which accounts for eight rows.

| $j$ | $r$ | $w$ | $A$ | $c$ |
|---:|---:|---:|---|---|
| 3 | 12 | 33 | $(20068,1082,-306)$ | $01110$ |
| 7 | 6 | 5 | $(-2362,-42,-13)$ | $01110$ |
| 7 | 134 | 37 | $(34238,8321,-6006)$ | $01110$ |
| 6 | 92 | 185 | $(1868,4012,-1328)$ | $00011$ |
| 7 | 92 | 185 | $(1868,4012,-1328)$ | $11000$ |
| 2 | 15 | 457 | $(322,46473,-808)$ | $01110$ |
| 6 | 106 | 295 | $(-5939,-17041,13195)$ | $00011$ |
| 7 | 106 | 295 | $(-5939,-17041,13195)$ | $11000$ |

These are exact rational coefficients, irrespective of the optimization used to find them. All spatial supports lie strictly inside a quadrant of an open cap, away from the waist, axes and poles. The two adjacent-sector fields have identical endpoint vectors at their shared times. All other time endpoints of the corrections are zero. Thus the family remains continuous in $C^2$, and the initial surface and all the intercepts throughout the motion remain unchanged.

For each time the six spatial supports are disjoint. All lie in $v<.18$. We have $|b|\le2/3$, $|b'|\le2/3$, and each Cartesian amplitude is at most $5\cdot10^{-8}$. In the [cylindrical support test](./R940-the-five-compact-correction-files-retain-full-embedding-both-displacements-and-cylindrical-support.md) the extra perturbation in each of the eight components is thus at most
$$
   5\cdot10^{-8}\frac49\max\left\{
    \frac1{.82},\frac{768}{2\cdot .82},
       \frac{960}{3\cdot .82^2}\right\}<.000011 .
$$
Together with the old $.001501$ this is strictly within the $.003$ window. Thus the embedding, cylindrical support and both displacements persist by the old proof. The rolling-radius conclusion uses the additional verification of the two principal curvatures below.

## Checks on the full support

The combined mesh of the original verification includes all multiples of $1/768$ in $v$ and all multiples of $1/480$ in $2\theta/\pi$. The mask uses strict interior intersection with the open supports of the six tensors. At support boundaries the tensors and all first and second derivatives vanish. On each marked cell the branches of both cubics are constant. The program forms their power coefficients at 184-bit precision using the true scaled coordinates of the preceding verification and adds their product to the five Bernstein position controls in the same cell, before differentiation. Both the amplitude vector and the cubic product enter the previous outward interval operations. Only powers zero through three of either variable need any changes. The first and second derivatives are thus simultaneous derivatives of the actual new positions, even at the original and new knots.

The [curvature checker](https://github.com/Rogerhu12/math-research-public/blob/4e22cbfbaaf0009b1b4409b6f951a70077d042be/topics/visible-flex-new-mechanism/scripts/r940_curvature_on_the_whole_support_of_six_new_analytic_cardinal_fields.py) verifies that the mask contains all sixteen unresolved triples from the second pass in the [old tube computation](./R940-both-principal-curvatures-and-the-whole-tube-throughout-the-corrected-quartic-sphere-motion.md). All original boxes outside this mask have therefore passed at $.298699$. It uses the second angular enclosure on the mask itself. The optional floating peak search after an unsuccessful test gives no acceptance.

The [metric checker](https://github.com/Rogerhu12/math-research-public/blob/4e22cbfbaaf0009b1b4409b6f951a70077d042be/topics/visible-flex-new-mechanism/scripts/r940_same_one_material_metric_on_the_entire_support_of_the_last_six_cardinal_fields.py) uses the previous full material test with the first angular enclosure. It checks all radial cells of every pair consisting of one sector and a six-angle group meeting the mask. The comparison field is unchanged and so the previous proof covers the complement. The groups on the mask begin at angles indexed 0, 6, 12, 66, 72, 78, 84, 408, 414, 660, 666, 1020, 1026, 1032. The checker labels every cell that needs more than 300 ppm as a miss and records the first higher threshold that works. These values refer to the same comparison throughout.

The [joint workflow](https://github.com/Rogerhu12/math-research-public/blob/4e22cbfbaaf0009b1b4409b6f951a70077d042be/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml) checks out the original pinned sources and verifies all archived inputs. Both checks are from [the same run](https://github.com/Rogerhu12/math-research-public/actions/runs/49267000732).

- [Curvature job 151575222454](https://github.com/Rogerhu12/math-research-public/actions/runs/49267000732/job/151575222454) verified 604 support cells, split between sectors 2, 3, 6 and 7 as 72, 63, 140, 329. It visited 4935 accepted leaves and had zero unresolved cells. Archive 16741755222, SHA-256 210df4c8cc3a5b58dba12117bd62654877714788b028a3ee71933792c980b2b4, tube-ledger.json SHA-256 6c22fcb355a81f959d85df9e303c7f961d3f965515481f8448b7cb0557727fde.
- [Metric job 151575222869](https://github.com/Rogerhu12/math-research-public/actions/runs/49267000732/job/151575222869) reported 604 support cells. Of the 104436 cells tested on full radial lines, 104342 passed at 300 ppm. 14 passed at 301 ppm, 33 passed at 303 ppm, 43 passed at 307 ppm, 4 passed at 315 ppm. No cell was unresolved. Archive 16740118162, SHA-256 304cb870b635cc1ed4461023791c9217ab7e1b9a04e7cec491914bb63a993eab, metric-ledger.json SHA-256 65d75c7c1a5f3dfe6b4f705022469b5d5ea1f6881b3e41121c145dc0eb741116.

The six supports are the only regions changed. The global metric inequality follows with 360 ppm from the old proof on the complement. The cylinder estimates above and both signed curvature bounds give the entire normal tube by the [cylindrical criterion](./R940-a-cylindrical-radial-test-for-the-full-normal-tube-without-horizontal-convexity-or-a-bound-on-K-over-c.md).
