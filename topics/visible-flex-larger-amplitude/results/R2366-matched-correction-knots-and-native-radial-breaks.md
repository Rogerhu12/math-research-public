# R2366. Matching the two inherited radial correction grids on a fixed initial sphere

**Identical initial data and interpolant.** Take the R2246 Tile 3 physical initial surface with its own induced metric as in R2298. Retain all 21 positive moving nodes plus the exact initial coefficients in the cubic predictor. Refine the *additional* position solve. In the first three rows use radial grading .71 on both charts. The two 294 by 196 meshes contain every break of both inherited radial corrections (21 by 14 and 147 by 98). Increase the angular count separately there. In the last row put the additional correction directly on the native R2118 radial breaks. No refit of the reference or the old field is used.

For each positive time start the new unknown at zero and perform ten reweighted eight-block steps. For a signed first correction $y$ and its quadratic defect correction $d$, evaluate the exact weighted Gram cost of $z+h y+h^2d$ via the five residual coefficients. Average the eight dyadic step choices and zero with weights exponential in the negative excess cost divided by $.003$ times the current squared norm plus the specified regularization floor. Preserve the one waist constraint. The solve uses four radial probes per cell with offset $.5$, the audit six at $.283$. Recompute derivatives of the old and new fields at the latter points.

Independent spectral peaks in ppb, in time order $.015225383132953851,.26,.519,.622,.703125,.735,.776,1$. At time zero the new correction is identically zero.

|Counts|Early|.26|.519|.622|.703125|.735|.776|1|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|210,140,65|.060005|.076177|.134756|.192517|.362366|.213021|.281331|.294683|
|294,196,79|.046605|.047772|.087393|.170657|.325405|.154949|.252890|.211507|
|294,196,94|.043319|.047730|.087344|.170367|.325221|.155854|.252414|.213344|
|352,224,72|.070956|.069757|.122940|.169890|.325294|.198706|.252975|.265615|

The largest of these eight peaks is always at $45/64$. Its corresponding RMS values are $.229926,.229092,.229109,.233922$ ppb. In particular the difference between the two matched-break peaks there is less than $.000184$ ppb, while the RMS remains above $.229$ ppb. Matching knots and increasing angular resolution do not give a new full digit at this time. This is a section test, neither a lower bound on other physical corrections nor a time-uniform estimate. On these grids the sampled absolute principal curvatures stay below $3.014027$ and the position changes against the inherited physical baseline below $.000064$.

[rebuild.py](../scripts/r2366/rebuild.py) prints the exact source from the tracked inline program at `346af8a0dec3c00f3aa2fec763bc73301969db0d` with explicit edits. Fetch the commit for a shallow checkout. Use R2162 dependencies and SECTION 0 through 7. [Run 48922610640](https://github.com/Rogerhu12/math-research-public/actions/runs/48922610640), ZIP identifiers and SHA-256

~~~text
Nested 0 16595607288 dbcee51f3d7f882c7389287a27c9d68fb87c02c8083cdcc1a80556769baeadd0
Nested 1 16595527521 a8f753e85ed3050cdecceb64abb3e04209468ee871ab67fc3ba2971a76e22724
Nested 2 16598160803 02c5f31aa8b8c00f00765b4bd001372efe51c4821be07d4d5b4d72f09304eebd
Nested 3 16595104998 d69a260ef2923325874bb066570b56049b1c88cba4de98e3b1d13c6e519693a3
Nested 4 16596174604 43eed3bc2dac86f6e9daa2a03ebdcf4761d5e388c929e3b3a719c809c1975329
Nested 5 16596049325 b52f2dab00c4b377647e2c6e9d8a5aa6d137c1c51191f27862046fb0577b4d0a
Nested 6 16595134051 1e02123c7be5b65f90fd3dfbbdd3b2cece1fd09289a7c6a53e3df8e95081e306
Nested 7 16596178462 c68f26de43a4e34e02a99a5c0801cb7c5dd20486fea7150ffef64e1f2b3b3be3
~~~
