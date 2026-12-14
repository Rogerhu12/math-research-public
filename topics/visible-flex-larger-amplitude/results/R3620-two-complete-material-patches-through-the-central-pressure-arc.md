# R3620. Two complete pressure patches through the central arc

Keep R3608 and add either one of the fields from [49214163581](https://github.com/Rogerhu12/math-research-public/actions/runs/49214163581) on 36. In local.npz use the full-angle physical cubic convention of R3516 on the stored $x,q$ grids, using each moving row and the fitted vectors of the same row. Use $t-36$ for the local clock from the stored absolute index $t$. Interpolate the **physical increment** affinely, extending it by zero outside the supplied interval. The endpoint rows vanish, as do the first two jets at the radial cutoff $.348$. Use the same mirrors and angle dilation. In particular the initial metric, knots at 36 and 37 and frozen joins do not change.

Both motions retain all R3532 geometry and cost less than 311 ppb over the whole surface and motion. The test is independent of the improvement observed at held points.

## Geometry

[49215956590](https://github.com/Rogerhu12/math-research-public/actions/runs/49215956590) adds the separate derivative hulls of R3524's moving field and this new increment on every old radial strip overlapping the latter. Each uses its own mesh, taking all overlapping rectangles and all its time nodes, so the two clocks need not coincide. The maxima for the added part in R3516 order are bounded by

| Part | Value | $x$ | $q$ | $xx$ | $xq$ | $qq$ |
|---|---:|---:|---:|---:|---:|---:|
| 1 | $1.196\cdot10^{-10}$ | $6.083\cdot10^{-8}$ | $2.201\cdot10^{-8}$ | $.00005290$ | $.000004526$ | $.000006158$ |
| 2 | $1.312\cdot10^{-10}$ | $6.893\cdot10^{-8}$ | $4.868\cdot10^{-8}$ | $.00008608$ | $.000005567$ | $.00002090$ |

Both tests at full size on all 238 affected strips pass with remaining margin above $.016718$ at $3.0238$. Elsewhere use the old tests. The two additions individually keep the R3532 comparisons with R2151 since all support is inside the R3719 piece with position and regular derivative costs below $.000103,.000988,.002653$ before R3524.

## Price

[49217944908](https://github.com/Rogerhu12/math-research-public/actions/runs/49217944908) applies R3576 to the additional fields on their own cells. Use $.2247$ for initial B stretch, and $.001$ for the unpatched moving differential distance from R2151 by R3719 and R3524. The additional prices in B units are below $7.933,8.158$ ppb respectively, with the same absolute rounding allowances and the new angular tables checked against Arb. Use $168.50$ from R3576 as the previous transfer bound on this arc. The sum is below $298$ and so the old ratio still suffices. This conclusion does not imply that either patch decreases the actual maximum.

SHA-256 of the two physical fields, joint geometry and two prices

    7220f4bd7f159701737cf2e2446037c454c49deaacc94cc55b5d2a56a82d66be
    4499df63c86e168160782aeddefabe5d2a0fc1117ac41acc4bade9500303f968
    ddd83a908ee476fe605bc0cb4484fba0db2e462a2d5a54472c57fcc0f2a65950
    daaf213b00d5927533484bb01490d5258680d17af93834a39aa5c996c65bf06e
    fb595ce931483c03fb847c51d7733ecfa168f1c6c47645bb3ad1abafe2f30ef9
