# Wide whole-surface result and a genuinely frozen reference metric

Source17433408780b6658ec8d7ff84840a8995c28c0d7, [Actions47194161338](https://github.com/Rogerhu12/math-research-public/actions/runs/47194161338), strong job144567480579. The new actual surface still fails the common-metric condition.

The denser output is:

|Actual whole-surface quantity|Measured value|
|---|---:|
|material eight-label lower bound|.5200000000000102|
|sample full diameter|2.550022015675687|
|material lower bound / sample diameter|.203919808065745|
|independent arclength-clock spectral error|.01415743508899836|
|sample maximum absolute principal curvature|3.892405591510347|
|curvature times sample diameter|9.92571995229053|
|sample minimum support|.250149295760743|
|sample ordered-normal-chord reach upper bound|.256990202096474|
|maximum true end2jet residual|2.83e-13|

The old input was reevaluated with49 collar stations. Its actual curvature peak4.75509441 occurs at physical distance.0425 from the cap and angle0, inside the old short lifting collar. With width.38 and saturating extension scale.08, the peak moves to the waist-side shoulder, at material t=.0708333, distance1.66773043 and angle4.77783883. The output's worst Gram point is at t=1/24,angle0. This actual result supports changing the collar; the remaining metric error is not a claim about seam discontinuity.

The geometry samples clear several necessary screens but are not a reach certificate. In particular support .250149 is smaller than .1 times the sampled diameter .255002. The full global sufficient condition from [R1182](../results/R1182-uniform-star-support-reduces-the-returning-two-cap-sphere-to-its-true-focal-curvatures.md), also exact-nearby/R342, would require a true uniform support margin above rho and a true global curvature bound below1/rho. A sampled pair radius is an upper bound, not the missing lower bound.

## Frozen input and actual receipt

Strong artifact15767778908 is10333B with ZIP SHA256
`386a00f3f1c2d5854b7a6b4832f360c2006893d8008ae9123628a0d7fef6e21d`.
Its `wide.json` is31521B, SHA256
`7172666242cbf7cc4c3c5e029d1b0a74fb4d48bb66b0046eb042a5c005c75dcd`.
The final911B audit has SHA256
`db11b0b99d371f6a43ac2cfcca74816f26050c3dff36461a82d2f8214a0dfce5`.
The medium artifact15770571059 is10148B, ZIP SHA256
`896ad6e14dad74d12cd6ff9572b01a52140b4bcc3596efbe848919b4d7ee81e7`.

## Same g, same actual material angle

Let each parallel be parameterized by its true normalized arclength v. For the frozen wide reference, define the single radial metric
`g*=E_ref(l) dl²+r_ref(l)² dv²`
by the actual angular integrals of that reference. The new source `bbc97128_fixed_clock.py` retains that reference file throughout all levels. Its output stores and checks the original file SHA256; the physical meridian chart, material anchor latitude and true cap parameters also remain the same.

For a trial surface at the same material clock, the three relative world-metric entries are
`A=e/E_ref−1`,
`B=r p/(r_ref sqrt(E_ref))`,
`C=r²/r_ref²−1`,
where p is the actual normalized mixed tangent product after the clock correction. Both the tangent change and angular-radius change enter the analytic Jacobian. A finite-difference derivative check runs before solving, and the independent audit reports the difference between reference angular integrations with nu and2nu.

The old gauge term and angular fairness term are both zero in this branch. They are auxiliary design penalties, not the required metric equation. Curvature, true mirror-pair, support and radius penalties remain explicit, with the latter two reduced. K24/J33 toK28/J39 is a test against the same original g*, not a refreeze after each step. The selected averaged reference metric has not been proved realizable; failure will not be described as a general obstruction.

## Separate changes to the geometric input

A second arm starts from the same actual wide file but allows its radial metric to change, with gauge/fairness penalties zero and weaker fixed-origin support/radius costs. It is explicitly a design calculation, not part of the frozen-g convergence sequence.

The three previous free-five-label arms found actual material ratios around.23 but retained 5–8% Gram errors. The two transferred arms put the witness at the old mirror waist and finished with h close to zero (.00208 and.000498), paying almost entirely through the transverse radius difference. The new saddle arm selects a genuine latitude away from that waist and activates a signed h condition through.07,.13,.18 while retaining the true full-E3 five-point bound. Only the y/z mirror pairs remain necessary in this asymmetric sphere; the x mirror-ball term is removed. The other point positions and the two end shapes are not pinned.

The source `bbc97128_material_orbits.py` separately evaluates actual material orbits throughout each three-mirror surface, using the true angular clock. At a rational latitude outside the lifting support it records the exact rational four-axis/eight-label witness. It does not replace whole-surface metric or reach checks.
