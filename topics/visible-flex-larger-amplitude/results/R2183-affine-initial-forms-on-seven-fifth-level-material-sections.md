# R2183. Changing the affine initial metric barely alters the seven-section peak of the fifth-level physical motion

**Numerical result on R2265's fixed double-update positions.** On an independent material grid, at seven of the registered physical times, the unchanged peak is $1.57032622$ ppb. Fitting three ambient stretches at each time with fixed initial surface gives $1.57301492$ ppb. Also fitting a single shared affine initial surface gives $1.56887942$ ppb. Independently of numerical optimization accuracy, exact rational evaluations of selected *binary64 tangent readbacks* give joint lower bounds $1.5289190$ ppb for a fixed initial form and $.5091829$ ppb for a free affine initial form. The physical evaluations in this report are floating point. [R2191](R2191-affine-changes-of-both-images-cannot-repair-the-fourth-level-convex-hull.md) gives a directed physical proof on the separate fourth-level convex family. [R2265 fifth-level positions](R2265-two-guarded-material-mixes-improve-the-fifth-level-held-metric.md)

## The time and material measurements

Reuse the twelve positive-time physical position fields and the last saved R2265 weights at the chosen times. The training grid has 143 shoulder radii, 97 disk radii and 107 quadrant angles, with interior offset .313. The independent grid has 251 shoulder radii, 171 disk radii and 181 angles, offset .697. Both include the boundaries. The reported physical metric is the induced Gram matrix at the actual initial position, including the fitted initial affine change in the last column. The figures are the larger absolute generalized eigenvalue, in ppb. The two fitted columns are joint seven-time minimax fits, so a section that was originally far below the overall peak can become worse.

| Physical time | Original | Fix initial surface | Change one common initial surface |
|---:|---:|---:|---:|
| $5/256$ | 1.570326 | 1.573015 | 1.568879 |
| .015225383132953851 | 1.074521 | 1.540071 | 1.548166 |
| .2730435313490123 | .687704 | 1.543188 | 1.560989 |
| .5 | .427866 | 1.520933 | 1.539460 |
| .51953125 | .894057 | 1.543718 | 1.548502 |
| .7566990905482439 | .568298 | 1.564123 | 1.550642 |
| 1 | .545307 | 1.534997 | 1.553160 |

The measured reduction with the shared new initial surface is less than $.00145$ ppb. These seven times use a different spatial grid from the 519-time R2265 audit. The fitted states are seven slices. They do not define a new continuous movie between those slices.

## What the finite contact bounds measure

An affine position change $F\mapsto LF+c$ changes directional lengths through the symmetric form $B=L^TL$. The two independent mirror symmetries of the fine fields, retained by the R2265 reflected position bases, allow diagonal averaging as in R2191: every feasible affine pair on the complete symmetric material orbit gives a feasible diagonal pair. The same argument applies simultaneously to all seven times. Normalize the initial ambient form by $\operatorname{tr}B_0=3$. Let $u_0,u_t$ be corresponding world tangents in the original initial material frame. Write the diagonal entries of the transformed forms as $1+10^{-9}z_{0j}$ and $1+10^{-9}z_{tj}$, with $\sum_j z_{0j}=0$. For a fixed material test direction, the difference of squared lengths times $10^9$ is exactly affine in the remaining parameters:
$$
 10^9(|u_t|^2-|u_0|^2)+\sum_j z_{tj}u_{tj}^2-\sum_j z_{0j}u_{0j}^2.
$$
The fit first searches with each independent parameter in $[-3000,3000]$, finding contacts by the extreme eigenvalues of the two signed matrices at all training points. Releasing all parameter bounds in the finite-contact LP gives objectives $1.52892025$ and $1.52755089$ ppb in the original fitting frame. The latter objective is a surrogate for the error relative to the changing positive initial form. The independent evaluation uses the actual transformed initial Gram denominator at each point.

To obtain the separate finite lower bounds, reevaluate the recorded world tangents and selected real two-component test directions as exact rationals represented by their binary64 readings. Divide each directional constraint by its actual initial squared length before the change. Normalize the positive proposed dual masses exactly. If the relative error is below one, positivity, $\operatorname{tr} B_0=3$ and a measured tangent with large component on each ambient axis give an explicit bound on all diagonal parameters. Apply this bound to the absolute coefficient imbalance in the weighted contact sum. The remaining constant, rounded downward and divided by three if the initial form is free, gives the readback lower bounds above. This accounts for approximate LP dual stationarity. The last division uses $u_0^TB_0u_0\le3|u_0|^2$. The result encloses the finite binary64 data regarded as exact, with their reflected copies. An interval enclosure of the underlying R2265 physical spline derivatives is still needed to transfer these specific numbers to the exact positions.

[R2137](R2137-continuous-affine-changes-at-fixed-reference.md) tested diagonal changes of the earlier R2118 sphere while fixing its original form. The present data concern the later R2265 image positions and also permit changing a shared initial surface. Neither the small observed improvement nor the readback lower bounds constrain arbitrary spatially varying position fields.

## Reproduction

[Run 48890667062](https://github.com/Rogerhu12/math-research-public/actions/runs/48890667062) · [Pinned workflow with exact fitting and audit parameters](https://github.com/Rogerhu12/math-research-public/blob/dc89deeefa5a00a65574222320567ca82f6fc165/.github/workflows/larger-6b811939-affine-metric-contacts.yml) · [Artifact 16576507127](https://github.com/Rogerhu12/math-research-public/actions/runs/48890667062/artifacts/16576507127). The SHA-256 of the uncompressed affine-contacts.json is 222defe120ccb2dc51e3d144785219c8ddfe04c59cd09230fe848fffcaa80be6 and its ZIP SHA-256 is c5e3a9b3bcdcd69034d991ac2ebfbc8110e67f446a69ff7e354046056264e47b. The artifact includes the individual and shared parameter fits, material locations, signed directions and finite-readback certificates.
