# R2229. Full-time curvature on three complete annuli of the fine sphere

Both absolute principal curvatures of the fixed R2142 physical sphere are strictly below 3.0229 at every time, at every material angle, and throughout each of these three entire native radial cells. Cell labels use the unchanged binary native knots of R2118. Regions 0 and 2 lie on the shoulder, with reflected partners on the opposite half. Region 1 lies on the disk, with its reflected partner.

| Region | Native cell | Lower endpoint (approximately) | Upper endpoint (approximately) |
|---|---:|---:|---:|
| 0, shoulder | 116 | .7952864760182011 | .8069455017062315 |
| 1, disk | 213 | 1.15900333277686 | 1.1613553480370455 |
| 2, shoulder | 123 | .8785866924239722 | .8907995897611163 |

These annuli contain the spatial labels of the largest R2209 measurements on its three different time slabs. The current calculation covers the Cartesian product of the three bands with all three time slabs, as well as all radial and angular labels between their endpoints. The remaining radial cells still require a global curvature argument.

**Exact body and radial approximation.** Use R2151's binary bases and coefficients, both actual barycentric clocks and only the prescribed shoulder Hermite repair. R2221 builds homogeneous tangent and ordinary second-derivative components of the form $\sum_{i,m,j} c_{imj}\cos(i\theta) e_m(q)s^j+E$ with $0\le i\le137$, $0\le m\le57$, $0\le j\le2$. Here $e_m$ is the appropriate sine or cosine, $s$ is the signed normalized radius, and the supremum of the full higher radial tail $E$ is certified. Its diagonal three coefficient sets are reused. The six other sets use the identical radial construction and apply time-cardinal DCT maps recovered with Arb. In these six products the remaining short real matrix multiplies use a coordinatewise error bound $e_A|B|+|A|e_B+e_Ae_B+10^{-13}|A||B|$, plus the accumulation reserves. The common original and two barycentric denominators give a strictly positive homogeneous denominator $D$.

**Joint first-order enclosure.** On a clock-angle, material-angle and radial box, write each entry and $D$ as its midpoint plus three first-derivative terms times independent normalized coordinates in $[-1,1]$, plus an absolute remainder. Bound the pure second derivatives and the three mixed derivatives of the retained sum by coefficient-modulus sums with the exact differentiation factors. Taylor's formula on a line gives one half the sum of the three pure terms and all three mixed terms scaled by the half widths. Add the full radial truncation bound as a value error and the coefficient/trigonometric and short contraction reserves. This keeps the three signed first derivatives correlated between the tangent, normal and second-derivative entries.

For two models $(a_0,a',e_a)$ and $(b_0,b',e_b)$, multiplication retains $a_0b_0$ and $a_0b'+b_0a'$. Include $|a_0|e_b+|b_0|e_a+(\|a'\|_1+e_a)(\|b'\|_1+e_b)$ in its remainder. Propagate sums and scalar multiples likewise. Let $z$ be the cross product of the two homogeneous tangent rows, and $d=z\cdot z$. Require $d$ and $D$ strictly positive throughout the box. At midpoint $c$ of the model for $d$ and total variation $v$, enclose $\sqrt d$ using derivative $1/(2\sqrt c)$, scaling the incoming remainder by the same factor, and add $v^2/(8(c-v)^{3/2})$. All operations use the explicit outward reserves in affine.py.

The two symmetric forms $3.02279\sqrt d\,g\pm D H$ use the Gram matrix $g$ of the homogeneous tangents and $H_{ij}=z\cdot U_{ij}$. For each sign test the affine symmetric matrix at all eight corners, subtracting the matrix remainder and the eigenvalue arithmetic reserve. Affinity and convexity of the positive-semidefinite cone then control the entire box. Ordinary coordinate second derivatives suffice throughout these positive-radius bands. Subdivision continues in clock angle, material angle and normalized radius until the whole starting cover passes. All nine jobs returned zero open boxes. Angular reflection and the material mirror extend the fundamental quadrant to the reported surfaces.

Restore [the two source fragments](../notes/r2229-188.json), R2221's three programs and its coefficient archives. Run fast.py with each time slab and region below. The public run is 48875956029.

| Time slab | Region | Boxes tested | Artifact | Report SHA-256 |
|---|---|---:|---:|---|
| 0 | 0 | 355716 | 16568348933 | 4b56635579e62b15b0ed5476d19e494c1782e036f816cbaddc5930daa10bbdb0 |
| 0 | 1 | 85292 | 16569638201 | b9a8698a4645ce0b3af47d143fe7bd8132311482816b17965feeea502e78e69e |
| 0 | 2 | 31988 | 16570275673 | 2e1f3b4abff129c6a66c7ee0005d8db28ad693560975b4010120e53051048599 |
| 1 | 0 | 20128 | 16568773449 | 42f376b6b455c6d01a9617cd8cd5a7c43faeb7dd07d784fade6ddc4ad83988be |
| 1 | 1 | 136072 | 16568857979 | ad041ad2be97ec7b8f8e0511605116b2e5fc1ce8843db59d9f6b27834eb627be |
| 1 | 2 | 19332 | 16570190812 | ff975d35463ceb065f716a089e28b1f17b23b7facaf8f0a4e6b7ad4883c8f639 |
| 2 | 0 | 349636 | 16569153212 | d83ac1561e26ccf494d8578fd8be5325a6c84bce66190e4f706a697a3de4fbef |
| 2 | 1 | 21052 | 16568339730 | b3d0844fc89ea3f70019c683319bd3bcb235871456c5db2c3835a20b4835b280 |
| 2 | 2 | 488084 | 16570135700 | 3bc0b23ebd3c18e206c392c61c5242ea41123f9173d2b00f75319ccbf1217a87 |
