# R2272. Two consecutive strict reductions of the material metric maximum throughout an early shoulder interval

Use the fixed initial metric $g_*=F_0^*e$ and the physical position refinements from R2268. For $I=[.015225383132953851,5/256]$, write $D_j=\sup_{I\times M_{\mathrm{shoulder}}}\|g_j-g_*\|_{g_*}$. The maximum includes both radial boundaries and all nonzero tangent directions.

| Physical position level | Radial controls | Angular order | $D_j$, ppb |
|---|---:|---:|---:|
| 1 | 67 | 19 | [6.70252173, 7.55452996] |
| 2 | 97 | 26 | [4.68586895, 5.29551891] |
| 3 | 135 | 35 | [2.62377394, 2.99739763] |

The intervals give $D_2<.80D_1$ and $D_3<.64D_2$. The preceding increase is strict as well, since R2268 gives $D_0<6.34381$ ppb. On the second level-3 subinterval $[.017783923749965985,5/256]$ its own maximum is in [2.50490844, 2.86598945] ppb. These inequalities establish two successive decreases on the specified shoulder and time interval. Convergence over the whole closed sphere and all times remains open.

The verifier loads the immutable seven-pose degree-six interpolants from the original run. It reconstructs every original radial spline cell and every mirror copy. In the longitude-dependent whitened frame, the Gram difference has radial, angular and temporal degrees at most 118, 176 and 12. The directed radial approximation uses degrees 7, 14 and 28. The independent enclosure of the frame error converts both endpoints back to $g_*$. This verification uses 224 radial Lobatto intervals per cell, 512 angular intervals per quadrant and 56 temporal Lobatto intervals per saved time segment. The three levels respectively cover 392, 410 and 434 radial cells. [Exact verifier](https://github.com/Rogerhu12/math-research-public/blob/e158e4a235f15e91137522dd8887db28968e3ec2/.github/workflows/larger-6b811939-osc-frozen-metric.yml) · [Public run 48959307115](https://github.com/Rogerhu12/math-research-public/actions/runs/48959307115) · [Frozen position words, artifacts all-material-early-time-{1,2,3}](https://github.com/Rogerhu12/math-research-public/actions/runs/48956906126)

| Level | Job | SHA-256 of true-early-time-{level}.json |
|---|---:|---|
| 1 | 150584556966 | 4427aed2b3c1b6ea18eda10f5f947c21a9e305640a061f8b67b0e79c86187bdb |
| 2 | 150584556982 | e7762d195038110804f23039e7e17823250a7156bb99cccc77b5758b71f56e56 |
| 3 | 150584556751 | a74eb97aee9e7bbb78e4e4e264cee0cce3f6c2a4fc617b215de00b405a1e4bcd |
