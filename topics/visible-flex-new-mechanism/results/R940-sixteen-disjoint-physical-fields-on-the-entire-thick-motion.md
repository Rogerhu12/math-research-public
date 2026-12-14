# Sixteen disjoint physical position fields on the full thick motion

**Proved by interval arithmetic.** There is a motion of an embedded sphere continuous in spatial $C^2$ and one smooth comparison metric with maximum relative spectral error **strictly below 75.8 ppm** over the entire sphere and time interval. On 12238 of the 12240 closed paired cells it is below **75.75 ppm**. The initial diameter satisfies $D_0<2.9864602$ and reach is at least $.298749$ throughout. At a common time $\delta_{\rm mat}>.30018D_0$ and $\delta_{\rm E}>0$. This new physical motion still leaves the one ppm target and the fixed-input refinement open.

## Reconstruction

Use the [original 72-row physical displacement table and compact terms](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md). The first 71 links are independent. Reflect the entire first half by axis exchange and reverse its time parameter to get the second half. Each support below is specified in the paired angular index $0\le j<120$ and radial index $0\le k<102$. Pair $j$ consists of the two actual cells $j$ and $239-j$. Cell intervals in this list give integer indices with the right endpoint excluded.

| Source | Centers | Pairs | Strict ppm threshold |
|---|---|---:|---:|
| [Four retained supports](./R940-seven-simultaneous-changes-of-real-position-on-the-thick-142-link-motion.md) | $36,60,65,73$ | 168 | 75.75 |
| [The field across the middle material angle](../notes/R940-finding-and-moving-the-dominant-contacts-of-the-79-ppm-physical-family.md#an-angular-field-crossing-the-middle-label-and-a-second-exterior-correction) | $120$ | 20 | 75.5 |
| [Seven new supports and the rechecked field at 111](../notes/R940-finding-and-moving-the-dominant-contacts-of-the-79-ppm-physical-family.md#sixteen-disjoint-changes-and-a-three-cell-angular-quintic) | $16,44,49,66,103,104,117,111$ | 319 | 75.75 |
| New $[49,61)\times[73,79)$ | $55$ | 72 | 75.8 |
| New $[92,102)\times[74,80)$ | $97$ | 60 | 75.75 |
| New $[106,114)\times[56,61)$ | $110$ | 40 | 75.75 |
| Unchanged exterior | | 11561 | 75.75 |

The linked records specify the original arrays, parameters, scripts and output digests. In the last three regions remove all older alterations, including the former two-field versions. Each chosen file below contains the **entire** increment from the 72-row motion on its region. There is no 285-control substitution. The same array is used for geometry and both signs of the metric comparison.

For these three regions use $(c,w,l,a,b,r,v_*)$ respectively
$$
 (55,4,73,76,77,79,.275425),\quad
 (97,3,74,76,78,80,.28435),\quad
 (110,2,56,58,59,61,(v_{58}+v_{59})/2).
$$
In particular the central span for 97 covers **two** radial cells. Let $d=(v_b-v_a)/2$. Use the [eight products in the stated order](./R940-seven-simultaneous-changes-of-real-position-on-the-thick-142-link-motion.md#angular-products-and-a-verified-endpoint-change). Explicitly, on $[v_a,v_b]$ take $P_0=1$, $P_n=2.25(v-v_*)^n/(n d^{n-1})$ for $n=1,2,3$. Continue by quintic Hermite spans with matching two-jets and zero outer two-jets at $v_l,v_r$, then by zero. With the same centered cubic cardinal spline $B$ the spatial functions are
$$
 P_n(v)\sum_{i=c-w}^{c+w} b_{n,k}(i)B(x_s-i),\qquad
 b_{n,0}=1,\qquad b_{n,k}(i)=\frac{(i-c)^k}{w^{k-1}C_n}\quad(k>0),
 \qquad C_0=150,\ C_{n>0}=w.
$$
Here the second subscript is the angular power, $x_0=480\varphi/\pi$ and $x_1=240-x_0$. Multiply each integer vector by $10^{-10}$ before physical scaling. At first-half vertex $0\le t\le70$ sum the records on both sides. The modification is zero at vertex 71. On each link interpolate the modifications affinely, including on the last 28 links where the underlying motion is cubic. The middle exchange is preserved.

[Source](https://github.com/Rogerhu12/math-research-public/blob/469d77c0699415a88b511fe8b1ef932fb89decc3/topics/visible-flex-new-mechanism/scripts/r940_continue_three_enclosed_spatial_fields_without_replacing_the_old_seed.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/469d77c0699415a88b511fe8b1ef932fb89decc3/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49301062336](https://github.com/Rogerhu12/math-research-public/actions/runs/49301062336), job 151693178879. Archive 16759284653 SHA-256 8a1dfff05425ced8c86de2b9545bbb1580d89a061e71f6d3abf54dca9e1a3a4f. The numerical proposals start at the archived coefficients, allow the first vertex to move and bound each additional component by $.55\cdot10^{-6}$ before integer rounding. Only the subsequent interval tests are used in the proof.

| Center | Records | chosen-$c$.json SHA-256 | support-$c$.json SHA-256 |
|---:|---:|---|---|
| 55 | 14 | 90097b21e3327fefd1845dd6107343f93fcbb3437591438541c9fde76a0a856d | da4a1ca48486dbb847e65af77b2711103869f134fc54321be6bdca706d111425 |
| 97 | 4 | 45d9f6a60c2190184e20017622bcc5dbb712f20a2a9c20ef95d248bc644d3e2e | 9259276715a391e48bb601d04f8c9f03f8e4c793babbb39f41b843a3d2ec8295 |
| 110 | 13 | 3a37ee8dcfe1c2d05cd50ff338d91935de02dd3838e95f07137fd2d2fd0c1d7d | 24167e64f3b6eb6fc2159411b2d3cdd880134730845901e25f1cdbfc140593b2 |

## Full interval comparisons and geometry

| Center | Angular boxes | Radial tests | Maximum time depth | Geometric leaves | Initial change upper bound |
|---:|---:|---:|---:|---:|---:|
| 55 | 147 | 2704 | 8 | 12617 | $2.61\cdot10^{-8}$ |
| 97 | 107 | 1967 | 9 | 9428 | $3.07\cdot10^{-8}$ |
| 110 | 78 | 1070 | 7 | 5955 | $6.91\cdot10^{-8}$ |

Every pair in these three rectangles passes at 75.75 ppm except $(59,74),(59,77)$, which pass at 75.8. These are verified upper limits, without any lower bound claim. Each pairing uses the [full first-half and exchanged Gram histories](./R940-a-single-physical-vertex-change-beats-the-four-direction-obstruction-on-the-entire-thick-motion.md). The 313 differential rows include the reference. Products are quadratic in time on the affine links and degree six on the cubic links. The two strict matrix signs are checked at one common trial tensor for each spatial coefficient by interval arithmetic and subdivision in time. Positive spatial Bernstein interpolation thus provides a comparison for every point over the full time interval.

The sixteen supports have disjoint interiors and zero outer two-jets. This includes the two unequal quintic angle spans of 103 in the three-cell gap and the parity matching at 120. Thus on the union of 679 pairs we can use the respective full support verifications, with no interference even along common boundaries. The [exterior count](../notes/R940-finding-and-moving-the-dominant-contacts-of-the-79-ppm-physical-family.md#sixteen-disjoint-changes-and-a-three-cell-angular-quintic) is unchanged because all three new rectangles have the same supports as their predecessors. By compactness in time the strict comparisons hold in neighborhoods. Cover the stronger closed set first and allow the weaker comparisons only off it. Interpolating the positive comparison tensors by a smooth partition gives a single smooth metric with both bounds.

Both signs of the curvature test at $.298749$ and the full movement bound $.00014$ from the uncorrected base hold in every altered cell and throughout the unchanged exterior. The [one-sided position criterion](./R940-an-anisotropic-linear-flow-gives-a-larger-position-and-normal-window-on-all-142-links.md) and the strict spectral bounds give embedding and the stated reach. The last column of the table bounds the pointwise movement of the first position relative to the 72-row motion by enclosing every component of the six radial coefficients over each angle interval. This and the retained bounds are all below $10^{-7}$, and do not add at any label. Thus $D_0<2.98646+2\cdot10^{-7}$.

The waist, the three mirrors and the marked axial histories are preserved. Apply the [initial critical-value argument](./R940-seven-simultaneous-changes-of-real-position-on-the-thick-142-link-motion.md#angular-products-and-a-verified-endpoint-change) to the new first image. Avoid its measure-zero set of critical squared radii when selecting the marked length in the final half-micro-unit interval. The inversion center is unique and unchanged. Hence the selected image is not congruent to the first and the material displacement exceeds $.896484760639-.0000005>.30018(2.9864602)$ at the same time.
