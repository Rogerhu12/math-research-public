# R2197. Preserve angular spline cells in a native half-angle transfer

The finest R2161 spatial field transferred cell by cell to local quintics in $u=\tan(q/2)$ gives a sampled full-metric peak of **0.612361371 ppm** on 64 time intervals at one-quarter damping. The original angular spline measured on the same space-time grid gives **0.612353188 ppm**. Both use the same material $g_0$ and R2118 reference motion, whose measured peak is **0.802689366 ppm** on this grid.

## Construction and comparison

Use the three R2161 spatial shapes $(32,20,16),(48,32,23),(66,44,31)$. At each of the 257 saved phases evaluate the four recorded local time jets at the physical phase. Recompute the five soft weights from the archived trial scores and the true rational center indices $j/n$; clip the local interpolation coordinate to $[0,1]$ so all weights are nonnegative. The resulting field is a convex blend with the zero option. This also evaluates the coarse level for which R2189's check of the stored floating weights failed. The JSON records the minimum old weight, maximum negative weight mass, maximum change in an individual weight, and maximum time adjustment.

Preserve each original angular knot in the fundamental quadrant. On each new cell use the quintic Hermite interpolant in $u$, transferring values and the first two $q$ derivatives by $q'=2/(1+u^2)$ and $q''=-4u/(1+u^2)^2$. The endpoints are $u=0,1$ with their required component reflection parity. The polar terms retain their native harmonics. Radial jets at the physical radial knots are reinterpolated by the same quintic Hermite rule as R2189. For comparison, evaluate the original local spline directly at the same points. The coarse level also includes the order-13 global Fourier transfer that could not run in R2189.

The archive saves the 129 uniform source fields at times $j/128$. Choose all, every other, or every fourth field, producing 128, 64 or 32 time intervals. Between their endpoints use the R2189 positive-weight degree-25 Bernstein clock. The spatial grid has two shifted interior radii per original radial cell and 91 shifted interior angles per quadrant, with outer endpoints added. Test the 513 times $k/256$ and $(k+0.4381)/256$ in $[0,1]$. In each case compute the full quadratic relative metric at the indicated amplitude, including the quadratic term in the displacement gradient.

| Half-angle level | Time intervals | 1/8 | 1/4 | 1/2 | 3/4 | 1 |
|---|---:|---:|---:|---:|---:|---:|
| coarse | 32 | 0.797261 | 0.802084 | 0.829091 | 0.857302 | 0.921857 |
| coarse | 64 | 0.801104 | 0.799699 | 0.798643 | 0.798086 | 0.809463 |
| coarse | 128 | 0.801972 | 0.801284 | 0.801201 | 0.801193 | 0.809463 |
| middle | 32 | 0.784036 | 0.797017 | 0.919393 | 1.405713 | 1.899951 |
| middle | 64 | 0.767755 | 0.761582 | 0.755827 | 0.771529 | 0.804691 |
| middle | 128 | 0.756810 | 0.751953 | 0.751953 | 0.751953 | 0.751953 |
| fine | 32 | 0.783972 | 0.801050 | 1.261417 | 1.884337 | 2.549762 |
| fine | 64 | 0.707508 | 0.612361 | 0.649591 | 0.803973 | 0.962289 |
| fine | 128 | 0.733154 | 0.733154 | 0.733154 | 0.733154 | 0.733154 |

All entries are sampled maxima in ppm. The middle and fine full-step rows with 128 intervals attain 0.751953426 and 0.733153728 ppm. The finest full-step row with 32 intervals reaches 2.549762076 ppm. The coarse order-13 global Fourier transfer exceeds 1 ppm at all 15 tested interval counts and amplitudes, with the smallest peak 1.291195623 ppm. The spatial representation and the interpolation in time both affect the maximum. The archive contains both comparison bases at every tested phase, including all five damping fractions.

The 0.612361371 ppm value supplies a concrete candidate for continuous certification. A global continuous strain bound, reach, and both displacement conclusions for this transferred map still require estimates on the full space-time cells. The results in R2181 and R2185 apply to the constructions specified there.

## Reproduction

Run [48863389009](https://github.com/Rogerhu12/math-research-public/actions/runs/48863389009), job 150260079378, archive `spatial-meridians-178`, ID 16564701752, ZIP SHA-256 `6bcfc4abd15eab30f0289c6a0090a2d9320fc49e6c61ca6b15889985a4a52612`. Source [R2197](../notes/r2197-178.json) uses the immutable [R2189 evaluator](../notes/r2189-176.json) and the hashed source atlas, weights, and R2118 geometric data specified in the workflow.
