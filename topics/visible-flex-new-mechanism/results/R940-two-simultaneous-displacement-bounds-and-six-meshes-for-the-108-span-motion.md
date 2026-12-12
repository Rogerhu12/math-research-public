# Two simultaneous displacement bounds and six meshes for the 108-span motion

**Proved.** For the [108-span sphere motion](./R940-a-closed-sphere-with-a-global-457-ppm-bound-on-108-cubic-time-spans.md) with one fixed metric, error below 457 ppm, $D_0<2.98818$ and reach at least $.298832$, we get the following simultaneous strict lower bounds. The rigid motions in the two infima are independent and may reverse orientation.

|time|approximate value|marked|marked over $D_0$|unmarked|unmarked over $D_0$|
|---|---:|---:|---:|---:|---:|
|$t_{27097}$|$.999563359654$|$.89645402963061$|$.30000000991594$|$.00012701934478$|$.0000425072602$|
|$t_{24387}$|$.999649320299$|$.89657869150957$|$.30004172824581$|$.00010159049053$|$.0000339974467$|

The separate unmarked bounds at $1/4$ and $1/2$ exceed $.0091507522D_0$ and $.0145689253D_0$.

## Calculation

Use [the physical evaluation and integration script](https://github.com/Rogerhu12/math-research-public/blob/0c46fcbd5e817ff056c6977b5302598d8737bc96/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/0c46fcbd5e817ff056c6977b5302598d8737bc96/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48994277039 in run 48994277039, archive 16629841656 SHA-256 50ae05901a130eb9dee42f6a01edb5b1ea70f14faab17b2c9b99ee88788ab95e. Set $u_p=(1-\cos(p\pi/108))/2$ and
$$
 t_k=1-u_p-(u_{p+1}-u_p)l/20000,\qquad k=20000p+l,\quad 0\le l<20000.
$$
Use exact cubic Bernstein weights at $l/20000$ on the actual position controls of span $p$ counting from zero. For both table entries this is the second span. At $1/4$ and $1/2$ the control numbers are 108 and 162. Signed quarter exchange at the late times takes the second intercept to the first. As in the linked proof, the opposite initial first-axis labels give at least the initial positive first intercept minus this new one. The two interval evaluations of this difference give the marked column. The first index was selected by scanning this discrete scale for loss of the strict test. We use only the individual tests in the table.

Use the [cell integration method](./R940-six-synchronized-meshes-and-two-simultaneous-witnesses-on-the-degree-eighteen-sphere-motion.md) with angular Taylor order 17 on 240 panels in a quadrant and the actual 53 radial spans. For each selected time first combine the nineteen parent fields and the physical correction using the time weights, retaining the whole-panel remainder. The determinant integral uses exact radial Bernstein product factors and independent interval enclosures on the two angle half-panels for odd terms. The initial volume is $8.212972838008014408510$ within $10^{-20}$ and the initial area is less than $24.24883014$ by local Cauchy–Schwarz. The volume gains for the table rows, middle and quarter respectively exceed
$$
 .00308137971697,\qquad .00246428802431,\qquad 1.20979950284503,\qquad .72382029636717 .
$$
For $h$ the Hausdorff distance after any alignment, either $h\ge R=.298832$ or the exterior tube inequality of the cited method gives
$$
 V_t-V_0\le A_0h(1+h/R)+4\pi h^3/3 .
$$
Bisection with the original enclosures gives the unmarked column and absolute lower bounds $.04353457126$ at the middle and $.02734409477$ at the quarter. These bounds apply to the infimum by uniformity.

## Mesh outputs

The six little-endian PLYs each have 91,842 material vertices, 183,680 triangular faces and 4,592,229 bytes. Their order is synchronized by the angular index shift and inverse rotation on the exchanged half. The script checks edge pairing, Euler characteristic, nondegeneracy and orientation. The estimates above use the smooth embeddings, independently of the mesh quadrature. The error in the fixed motion still exceeds the one ppm goal. Reproducing the meshes cannot establish convergence to exact isometry.

|file|time|SHA-256|
|---|---|---|
|first.ply|$0$|33de9c06993822117b90055e4c56b8e8a62de214c883286f5190eaa0cf765b5f|
|earlier.ply|$t_{27097}$|2ca0d6627765b0dd6a98bd93aefd2bd0367b798eb00056109df2b75e24f53bd9|
|witness.ply|$t_{24387}$|3801e4a119b2c9887720362f93334a7378a078d208d79e0b90252e4b43a1b518|
|middle.ply|$1/2$|0ccfa166dad0c51561fa0fb358dc12339396dadc8f5d460e9a74244c50dac949|
|quarter.ply|$1/4$|a8b06314afb8c792e507155731657ad254df1d5df9b6474c6fe042ad51d99575|
|last.ply|$1$|99eb1ae35e64ee3070d518bb00bb8053c4b30595b3468b79a0c52fe825d6114d|