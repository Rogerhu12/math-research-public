# R2434. Jointly moving the initial rim and the whole sphere at eighteen times

**Shared initial shape, with the seam represented explicitly.** Take the R2246 Tile 3 layer, then the indicated R2354 section, each with all coefficients and not-a-knot cubic predictors. Make one further initial displacement. Project 108 vertical and 16 first Cartesian coefficient vectors near the join into the admissible normal tile space, using the existing three rim jet constraints. Pivoted QR retains 124 directions in all six builds. Add independent directions from the adjoint initial response to the moving residuals left after one and three projected solves, also using radial Gaussian smoothing of the last responses with widths 1.25 and 3.5 controls. Remove the rim span from these additions, keep at most 184 columns in all and enforce the waist row.

Build at update 0 and rebuild at update 4. Use two individual prediction steps and seven coupled steps, with powers $2,2,2,2.4,2.9,3.4,4$ and successive quadratic re-projections on the same factors. Four radial probes per cell at offset .5 in the solve. The table uses seven at offset .173 and $4L+9$ interior angles plus the two axes, checking physical positions against the induced metric of that row's own returned initial map. Errors in ppb.

|R2354 section|Shared grid|Moving grid|Grading|Audit peak|Time|At .703125|At 1|Max RMS|Max curvature|
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|
|1|34,25,16|136,100,54|.842|.484879|.916|.363788|.272057|.097528|3.020127|
|0|35,25,17|140,100,55|.891|.345761|.594|.309666|.336235|.047567|3.022942|
|1|38,29,16|152,116,58|.798|.234731|.697|.232781|.195220|.050994|3.020044|

The third row moves the global sampled maximum to the shoulder at $(1.31640971,.36612590)$. From .814 onward all seven maxima are on disk row 1823, including normalized radius .98441966 and angle $\pi/2$ at time 1. Both contacts matter. Its initial displacement from R2151 measures 80.230 microunits. It needs independent geometry checks. These are separate choices of metric, each with eighteen measured times. No continuous-time estimate follows from the table.

The [program and inputs](https://github.com/Rogerhu12/math-research-public/blob/30e77521a885b0ba9808188ded105ba83d45f361/.github/workflows/larger-6b811939-free-coupled-shoulder.yml) and [run 48932426974](https://github.com/Rogerhu12/math-research-public/actions/runs/48932426974) include the exact clocks, basis choices and initial state identities. SECTION 0 through 2 in order. Regenerate the layers via R2246 and R2354. SHA-256 of coupled-state.npz, artifact ID and ZIP SHA-256 follow.

~~~text
709e07a40b072074bce3768f775ac118ed00384f3dc1267b91527b7e46ec0bf6 16601128989 8e8becafc31974785283d3146a07492007db88a81a64ffee4c93646a2a97f166
4f3c4153b85ae8b6c6b9cc6e992374c0b77cafb511471a48da1f2e584b47f1ac 16600502360 558bd4aad68ff2622125506dc58dc6493156c816723e069f4a7ad0ebe99ca6dd
8645a1a036bd62e57e3e870a703b8d51677a04336881292c866a28fe852a3cb2 16601690593 2c96c81d65498de7a2357615cfe075a5a6061f496c189fd7c6779d38cdc1c8dd
~~~
