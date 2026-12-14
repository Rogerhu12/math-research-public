# Seven simultaneous changes of real position on the thick 142-link motion

**Proved by interval arithmetic.** One continuous family of $C^2$ embeddings of the sphere admits a single smooth comparison metric with relative spectral error **strictly below 76.75 ppm** at every material point, time and direction. The initial diameter is below $2.98646$ and the reach throughout is at least $.298749$. At the same time $\delta_{\rm mat}>.30018D_0$ and $\delta_{\rm E}>0$. At the threshold 76.5 ppm a single paired cell remains unresolved. These are intermediate bounds, without a one ppm guarantee or a fixed-input refinement to an exact solution.

## Exact family

Use the [three-patch formulas and original 79 ppm physical input](./R940-three-disjoint-physical-patches-lower-the-uniform-price-of-the-entire-142-link-motion.md). Retain the two changes centered at $c=55,97$. Omit the change at $c=110$. Include the four additional fields at $c=36,65,73,60$ from the [seven-patch tests](../notes/R940-finding-and-moving-the-dominant-contacts-of-the-79-ppm-physical-family.md#seven-simultaneous-changes-and-two-remaining-pairs-at-765). The integer-vector files for those four fields are chosen-36.json, chosen-65.json, chosen-73.json and chosen-60.json from [run 49283724096](https://github.com/Rogerhu12/math-research-public/actions/runs/49283724096), job 151632844612. The six fields and their certificates are used without changes.

For the seventh field use the parameters $(c,w,l,a,b,r,v_*)=(111,4,73,76,77,79,.27443)$ and the **new** chosen.json specified here. This replaces the earlier choice at 111. As in the preceding proofs, each pair of spatial vectors is interpreted by multiplying the integers by $10^{-10}$ before the common spatial scale. The additional field is affine on each time link, implemented in the positions at affine vertices and the four controls of each incident cubic link. The two sides are evaluated in reversed angular coordinates in the physical first half. The second-half exchange and reversal are unchanged.

[Source](https://github.com/Rogerhu12/math-research-public/blob/cb36ac756573a9f9b5d662d51f3c7538d6f6c76b/topics/visible-flex-new-mechanism/scripts/r940_dense_local_sampling_and_interval_step_control_at_the_last_high_time_contact.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/cb36ac756573a9f9b5d662d51f3c7538d6f6c76b/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49285549312](https://github.com/Rogerhu12/math-research-public/actions/runs/49285549312), job 151639137923. Archive 16749799250 SHA-256 7ecfd66ce142bf7f9059fa11fff4c90449c45a818011fba22e6b1f6297db2bc1. The chosen.json SHA-256 is 2aadbb3074fceec848bd310e6d85a4ef4439e6c6d32ae21df84bf89296eacf97. The support.json SHA-256 is 4b40cd426b387f0bb90c2c052a533ff14a8ca1d76763c7b23935d9841d913280.

The search increases angular and radial density around radial cell 76 and uses 28 subintervals per link in the two- or four-direction fit. It allows the two independent vector fields at all 140 interior knot-side choices. Among nine scale trials no scale certified all four selected central pairs below 76.5 ppm. The subsequent full check uses the specified fallback of 110 percent followed by rounding, leaving three nonzero records. The archived integers already include the scaling. No property of the sampled optimizer is needed for the interval claim.

## Coverage of every point and time

For each $c$ use its entire closed support, with upper index limits in the table exclusive. Boundary positions and jets through order two agree with the underlying motion. The rectangles have disjoint interiors in the common label coordinates, including both members $j$ and $239-j$ of each comparison pair. Thus an individual test of a whole region is still a test of the combined physical object.

| $c$ | $j$ | $k$ | Pairs | Strict threshold in ppm |
|---:|---|---|---:|---:|
| 36 | $[32,40)$ | $[53,58)$ | 40 | 75.75 |
| 55 | $[49,61)$ | $[73,79)$ | 72 | 76.5 |
| 60 | $[56,64)$ | $[40,46)$ | 48 | 75.75 |
| 65 | $[61,69)$ | $[56,61)$ | 40 | 75.75 |
| 73 | $[69,77)$ | $[64,69)$ | 40 | 75.75 |
| 97 | $[92,102)$ | $[74,80)$ | 60 | 76.5 |
| 111 | $[105,117)$ | $[73,79)$ | 72 | 76.75 |

In the original [sublevel scan](https://github.com/Rogerhu12/math-research-public/actions/runs/49279578613), all pairs not certified at 76.5 ppm have $j=52,53,54,55,56$ and $k=76$, or $j=64,65$ and $k=58$, or $j=95,96,97$ and $k=76$, or $j=109,110,111,112$ and $k=76$. These all lie inside the table. The remaining $12240-372=11868$ exterior pairs therefore have the 76.5 ppm comparisons. The jobs, archive digests and controls of the exterior test and the six retained regions are given in the two linked records above.

For the new $c=111$ rectangle, the direct all-time checks of both signs of the common-tensor inequality pass with 143 angular boxes and 2625 radial tests. The maximum time subdivision depth is nine. The first passing levels are 75.95 ppm on 63 pairs, 76.15 on one, 76.35 on one, 76.5 on six, and 76.75 on $(111,76)$. Both curvature signs and movement tests pass on all 72 pairs with 10339 geometric leaves. The old tests and the new one enclose the actual position derivatives before forming the time-dependent Gram tensors. Their common trial at each spatial coefficient is checked by outward arithmetic on every time piece, with the same convex Bernstein reconstruction as in the three-patch proof.

These pointwise strict comparisons extend to neighborhoods by compactness in time. Positive convex interpolation by a smooth partition of unity gives a single metric globally. The closed union of pairs other than $(111,76)$ can retain the stronger strict threshold 76.5 ppm. Cover this compact union first by comparison neighborhoods at the stronger threshold and allow sets at the weaker threshold only in its complement. There is no lower bound claim for the last pair.

The unchanged exterior and every affected region have both curvature bounds for radius $.298749$ and the full movement bound $.00014$ from the same base. As in the three-patch proof, the [one-sided position criterion](./R940-an-anisotropic-linear-flow-gives-a-larger-position-and-normal-window-on-all-142-links.md) yields embedding and reach. The changes are interior to the angular quadrant and away from the waist and pole. They do not alter the initial and terminal surfaces, the three mirrors or their axial intercepts. The same initial diameter and simultaneous displacement argument therefore applies.

## A sharper threshold on the same family

**Proved.** The same seven physical changes give strict uniform relative error below **76.65 ppm**. All other geometric conclusions above are unchanged. Only the common comparison tensor may change.

Use the [source](https://github.com/Rogerhu12/math-research-public/blob/434cb86482f2a59d79d06d39be033f8b028a60d1/topics/visible-flex-new-mechanism/scripts/r940_recheck_each_remaining_pressure_above_76_on_the_whole_seven_perturbation_sphere.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/434cb86482f2a59d79d06d39be033f8b028a60d1/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml) and [run 49286800069](https://github.com/Rogerhu12/math-research-public/actions/runs/49286800069), job 151643497721. Archive 16750479119 SHA-256 25ffbf2c79d88449722e1b465a6934d15d844bd43dcf2a90323e7c60fed2c567. Its support.json SHA-256 is 58af2eb55bdb47f72e40d7a85b4a06dfaf1866466abe16ec9bc6c2ca984585c4.

The script reloads and hashes the exact integer records at $c=55,97,111$. It repeats the same rigorous interval test at more thresholds, allowing one more angular bisection. For $(111,76)$ the result at 76.65 is positive with four angular boxes, 246 radial tests and maximum time depth nine. The other sixteen selected pairs pass at or below 76.5. For the global inference take only the new test on $(111,76)$ and every other pair from the preceding proof, then use the same neighborhood construction. No geometry recheck is required because the trajectory is identical.

As a search diagnostic, 26 by 72 spatial subdivisions of that pair with 40 substeps per time link give a sampled pressure of 76.6098185 ppm near $x=111+6/13$, $v=.2853416667$. Its two main times are the initial pose and the opposite angular side at first-half clock 45.4. This last calculation does not certify a lower bound.

## Three meridian powers in the seventh region

**Proved by interval arithmetic.** A new physical motion admits one smooth comparison tensor with relative spectral error **strictly below 76.5 ppm** on the whole material sphere through all 142 links. The same tensor can attain strict error below 76.4 ppm on the union of the other 12238 closed pairs after omitting $(111,76),(112,76)$. The initial diameter remains below $2.98646$, the reach at all times is at least $.298749$ and at one time both $\delta_{\rm mat}>.30018D_0$ and $\delta_{\rm E}>0$. This remains short of one ppm. The successive trajectories change their physical fields and do not provide refinement on a fixed metric.

### Data and formula

Use exactly the six regions $c=36,55,60,65,73,97$ and unchanged exterior above. Discard the old $c=111$ change. The following field has the same spatial support. With the notation of the three-patch formulas take
$$
 h(x)=\sum_{i=107}^{115} B(x-i),\qquad
 j(x)=\sum_{i=107}^{115}\frac{i-111}{150}B(x-i),
 \qquad d=(v_{77}-v_{76})/2.
$$
On $[v_{76},v_{77}]$ set
$$
 P_n(v)=\frac{2.25(v-.2735)^n}{n d^{n-1}},\quad n=1,2,3,
 \qquad Q(v)=1.
$$
For each of these four functions continue by the unique quintics matching the inner two-jets and vanishing with two derivatives at $v_{73},v_{79}$, respectively, and extend by zero. For each nonzero side and vertex record $(s,t)$ of the new chosen.json with integer vectors $a,b,c',d'$ in the displayed order, add
$$
 10^{-10}\left[
 h(x_s)\big(a P_1(v)+c' P_2(v)+d' P_3(v)\big)+ b\,j(x_s)Q(v)
 \right]
$$
before scaling. Here $x_0=x$, $x_1=240-x$. As above, interpolate the change affinely on each link, adding it at the true affine vertices and with weights $i/3$ or $1-i/3$ at incident cubic controls. Mirror and reverse the second half as before. The endpoint poses, waist, pole and mirror intercept histories are unchanged.

[Source](https://github.com/Rogerhu12/math-research-public/blob/39764f472277d690068f2667a7d5ce425f48423e/topics/visible-flex-new-mechanism/scripts/r940_three_meridian_powers_and_one_angular_field_at_the_last_true_motion_contact.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/39764f472277d690068f2667a7d5ce425f48423e/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49287804220](https://github.com/Rogerhu12/math-research-public/actions/runs/49287804220), job 151647015755. Archive 16752185726 SHA-256 6467b29967c854b6648a58d392f89ed76779591a77da1b3d81270e82ea6070f1. The four nonzero records are in chosen.json SHA-256 0e6bcea43eea8441e6c1502cfdb09fda65fdc320243573cb0bbd6e7b4b550c5d. The support.json SHA-256 is cbd1e6811945d0ea2ac406d4fa68819833cd5fd98301412a2f3cba8867a4653c.

### Verification

The position correction has the same spatial degrees as before, at most three angularly and five meridionally. A search with 28 subdivisions per link estimates active directions and selects the four vector records. After integer rounding the verifier reconstructs the new position arrays from those records, independently of the sampled objective. It uses the same rigorous common-tensor acceptance test over all time coefficients, and the signed geometric tests on each physical member of the pair. On $105\le j<117$, $73\le k<79$ the job accepts all 72 pairs with 141 angular boxes, 2670 radial tests and maximum time depth ten. It accepts 10339 geometric leaves and the original $.00014$ movement window. The first successful comparison thresholds are

| Threshold in ppm | Pairs |
|---:|---|
| 76 | 65 other pairs |
| 76.3 | $(108,74),(109,74),(110,74),(111,74)$ |
| 76.4 | $(110,76)$ |
| 76.5 | $(111,76),(112,76)$ |

Outside this support the previous 76.5 ppm verification applies directly. For the stronger comparison there, the original exterior scan has only $(110,58),(119,66)$ outside the seven regions above the 76 ppm threshold. The previous tests inside the other six regions have only $(52,74),(50,75),(59,76)$ at $c=55$ and $(95,76),(96,76),(97,76)$ at $c=97$ above that threshold. Run 49286800069 above checks these eight pairs on the identical exterior and retained six regions at 76.4 ppm or better. Its tests at $c=111$ are not used here. The same neighborhood and partition construction thus gives both assertions on one metric. Unchanged exterior geometry together with the new enclosed region yields embedding and reach by the same position criterion, and the unchanged axial histories give the simultaneous displacements.

## Angular products and a verified endpoint change

**Proved by interval arithmetic.** A different family has one smooth comparison with maximum relative spectral error strictly below **76.4 ppm** on the complete sphere for all times. The threshold can be 76.3 ppm on all closed paired cells except $(59,76)$. The motion is continuous in $C^2$, all images are embedded, $D_0<2.9864602$ and the reach throughout is at least $.298749$. At a common time $\delta_{\rm mat}>.30018D_0$ and $\delta_{\rm E}>0$. This is another physical change. It leaves the one ppm target and the fixed-input refinement open.

### The new field

Keep the original six regions with $c\ne111$ and the unchanged exterior. Remove **all** previous fields at $111$. Retain the support of that region and replace the center in the meridian powers by $v_*=(v_{76}+v_{77})/2$. Thus in the central span
$$
 P_0=1,\qquad P_n=\frac{2.25(v-v_*)^n}{n d^{n-1}}\quad(n=1,2,3),
 \qquad d=(v_{77}-v_{76})/2 .
$$
Again extend to $v_{73},v_{79}$ by matching quintic two-jets with zero outer two-jets, and then by zero. With $B$ the same cardinal spline set
$$
 U_{n,k}(x,v)=P_n(v)\sum_{i=107}^{115} b_{n,k}(i)B(x-i),\qquad
 b_{n,0}=1,\qquad b_{n,k}(i)=\frac{(i-111)^k}{4^{k-1}c_n}\ (k\ge1),
 \quad c_0=150,\ c_{n>0}=4.
$$
Each record $(s,t)$ in the new chosen.json now gives eight integer vectors $a_{st,n,k}$ in order
$$
 (n,k)=(1,0),(0,1),(2,0),(3,0),(1,1),(0,2),(1,2),(2,1).
$$
Add $10^{-10}\sum_{n,k} a_{st,n,k}U_{n,k}(x_s,v)$ before physical scaling, with the same $x_0=x,x_1=240-x$ and affine interpolation of the addition. As before, sum both sides and reflect and reverse the whole corrected first half. Now $0\le t\le70$, allowing a change at the initial pose. The middle is unchanged. The support is disjoint from all three mirrors and the polar chart, and the two-jets agree at its outer edges.

[Source](https://github.com/Rogerhu12/math-research-public/blob/3278b856282b572f6afd8c6d57d10bff9c0cb67d/topics/visible-flex-new-mechanism/scripts/r940_free_angular_meridian_products_and_endpoint_motion_at_the_seven_change_pressure.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/3278b856282b572f6afd8c6d57d10bff9c0cb67d/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49290716259](https://github.com/Rogerhu12/math-research-public/actions/runs/49290716259), job 151657131456. Archive 16752028356 SHA-256 02e6e65e9ebf72d03d3baa04d7b98e261355ab0b8f85d8608be53ffd3cdb5da2. The 27 records in chosen.json have SHA-256 5dbcddfaec5f401468ba26cc603b3e9adbfda195c4b2821ac7291f5cd2b06a9e. The support.json SHA-256 is 7cef09bb37e53c28396374d4205047768f4e64e8cf6d9cd2239052ebf3f75c8b.

### Bounds

The numerical selection uses 40 time subintervals on links 0 to 2, 100 on links 44 and 45, 30 on 43 and 46, and seven on the remaining links. Each subsequent enclosure is on full time intervals. All 72 pairs of the new support pass at 75.8 ppm, with 130 angular boxes, 2012 radial tests and maximum time depth nine. The two curvature signs pass on 10339 leaves and the movement test passes everywhere. The spatial bounds for the true positions remain degree five in the meridian and three in the angle. Reuse only the eight unchanged pairs from run 49286800069 described above. They pass at or below 76.3 ppm except $(59,76)$ at 76.4. All other pairs outside the new support were already enclosed at 76 ppm or better. The same strict neighborhood argument supplies one smooth comparison tensor with the stated bounds.

The independent endpoint estimate uses the six radial Bernstein coefficients of each added Cartesian coordinate over the whole angular interval. Take the maximum absolute upper bound in each coordinate, combine by the Euclidean norm and restore the scale. Angular reversal does not change the interval. The supports of distinct sides are disjoint. This gives a pointwise change below $10^{-7}$ from the original initial position, hence $D_0<2.98646+2\cdot10^{-7}$. The full movement and curvature estimates give the same reach by the position criterion.

All axial half-chords are unchanged. The new initial radius function on the material sphere is $C^2$, with a measure-zero set of critical values. Choose a value outside that set in the same final half-micro-unit interval of axial half-chords as in the original proof. The same three mirrors and the uniqueness of the inversion center exclude congruence at that time. The marked pair still gives displacement above $.896484760639-.0000005>.30018(2.9864602)$.
