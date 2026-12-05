# 47490476933: complete coordinate responses make two full uniform-tensor steps on the retained sphere

## Result and exact unchanged comparison

Run [47490476933](https://github.com/Rogerhu12/math-research-public/actions/runs/47490476933), job 145581831934, completed successfully. Trigger `1a2048f511028a1549596a4fba040732aa809017`. The entry took 445.559481024 seconds including imports. This run reused the selected world and the one cap-compatible reference of [47486947049](2026-12-05-47486947049-a-cap-compatible-fixed-tensor-allows-one-actual-spectral-step-but-still-blocks-the-second-uniform-metric-change.md); neither its two old directions nor its ten trial amplitudes was repeated. The reference definition, its coordinate map, zero post-chart constants, normalized power means and all physical parameters stayed fixed.

Two genuinely new directions were solved from both sides of the complete relative-tensor band. Both accepted amplitude one. On this unchanged reference the maximum sampled error decreased
\[
 .7442116697320607
 \longrightarrow .6712508757609679
 \longrightarrow .6103561258497954.
\]
This is a genuine comparison of two finite physical changes against the same tensor. It is still far from the required 1e-6 whole-surface error.

The previous exponential integrated objective increased on these accepted steps, from .00005327149612914733 to .00005407581645219288 and then .000058258207245670295. This run deliberately accepts using the actual maximum full-tensor error. It does not relabel the increasing integral as a decrease.

## Complete finite response and its physical difference

For each current world, the retained actual forward factor was applied to all 378 Cartesian columns, with two coordinate right-hand sides for each column. The physical changes vanish with their first two jets at the cap boundaries, but their global harmonic coordinate response is generally nonzero on both entire caps. The response therefore participates in the metric bands on the compact core and both infinite-tail quadratures.

Eighteen actual current-world factors were used across the two new directions. There were 13,608 new scalar response right-hand sides, 36 new physical forward systems, nine reused current-world forward fields and no new adjoints. The first new column system's relative residual was 4.0002807734962666e-16; the last was 4.2952499001036165e-16. Each response and its right-hand side was saved before optimization.

A centered physical difference with step .0005 re-solved both displaced complete worlds. The largest errors, with the tensor differences scaled by the frozen reference, were:

| Differentiated object | Largest reported error |
|---|---:|
| Global coordinate coefficients | 6.599944419981525e-11 |
| Actual induced tensor in common coordinates | 6.553054618947031e-12 |
| The fixed target evaluated at the moving coordinates | 3.901854419966163e-8 |

These checks use the matrices themselves and fixed support rays, so a repeated eigenvalue does not require differentiating an eigenvector. The fixed target's earlier independent derivative refinement remains a separate recorded limitation; this directional check does not replace it.

The exact finite formulas and implementation are [sections 13–14 of the full-tensor response result](../results/R939-two-exact-cylinder-adjoints-give-the-whole-spherical-scale-mismatch-a-cartesian-shape-gradient.md). Section 14 concerns a subsequent candidate design with an actual-frame reference; it was **not** used in this run.

## Uniform bands and actual finite acceptance

Each direction requested a .9 factor on the preceding sampled maximum. At each exchange the complete core and both entire tails were scanned. The physical coefficient bounds, dense bending blocks and pointwise position trust bounds are hard constraints. The common metric slack applies only to the affine first-variation bands.

| Direction | Requested affine error | Accumulated metric rows after its four solves | Final phase slack | Actual full-step error |
|---|---:|---:|---:|---:|
| 0 | .6697905027588547 | 22 | 0 | .6712508757609679 |
| 1 | .6041257881848711 | 23 | 0 | .6103561258497954 |

The eight quadratic solves passed their original-unit feasibility and KKT checks. The largest logged inequality violation was 1.1934897514720433e-15. Their 756 hard rows were the two signs of the 378 coefficient bounds; no additional bending or position support row was needed on these two particular directions. Their entire sampled bending and position scans still ran. A finite affine bound is not asserted to hold for the nonlinear finite step: the table shows the difference between the requested and actual errors.

Both actual finite candidates passed the complete working point clouds' curvature, both ordered-ball signs and initial-diameter gates before their full nonlinear tensor reads. Five nine-time tensor evaluations were performed: the restored initial state, the two physical-difference states and the two full steps. No line-search amplitude was repeated.

## Independent complete worlds and material-chart certificate

Two independent spatial layouts at seventeen material times gave:

| Layout | Maximum relative metric error | Maximum absolute principal curvature | Maximum of both ball residuals at radius .736 | Initial sampled diameter |
|---|---:|---:|---:|---:|
| 0 | .6284323760261779 | 1.3149390181345155 | -1.0643084494946412e-6 | 7.158579945832429 |
| 1 | .6557255075400217 | 1.315806519775299 | -6.319498553456843e-7 | 7.1576183085797656 |

The saved physical geometry bases were restored and changed by the new actual Cartesian coefficients; the earlier complete base worlds were not regenerated. These finite clouds do not prove continuous reach or an upper diameter bound.

The final nine finite coordinate maps have a rational/Arb determinant certificate on every time interval, all compact radial pieces, both entire harmonic ends and all 48 angular sectors, totaling 7,296 boxes:
\[
 \det D\chi_\tau\ge
 \frac{12651110231887583147168764368027630504}
      {340282366920938463463374607431768211456}
 >.0371782715230.
\]
This is an all-time certificate for the specified finite material maps. Physical reach, the required marked displacement in this common registration and fixed-definition convergence to solver precision remain open.

## Retained files, counts and continuation

Artifact `15920800445`, name `uniform-full-tensor-bands-and-complete-column-responses-47490476933-1`, 289,244,562 bytes, SHA-256 `de732c55a5084453a1f4f5c3096247049691010f0f6abf7d8afd54a26f10dd7f`. The summary is 1,163,320 bytes, SHA-256 `fa06c063f6fd9db92b5669553e4ac75effc9c8c450b6729abaa0d63be7664c96`. Raw arrays remain in the artifact.

The selected last world is evaluation 4: `field-004-uniform-iteration-01-amplitude-1-time-00.npz` through time-08. Its complete definition is `final_cartesian_world_and_two_global_charts.npz`. Every new forward field, response right-hand side, metric witness, quadratic master and finite candidate has an independent filename.

The same one reference NPZ and manifest were carried forward. Previously paid target queries are in `retained_reference_queries/`, named by their exact query hash. New queries remain separately named. The original 474825 world/operators are also carried in `retained-original-world/`, and all three complete geometry bases are present. The continuation can therefore recover from this one archive without repeating the earlier target construction or physical base solves.

Entry blob `6bdcfc8bc9fa3ad3d2400935a0ff83eca6de0c2c`; complete response kernel `a0896c3033715cf18efe409707845a1003e36dfb`; retained reference helper `1c50110b70e21daddf8b4e177ff4a85f226cc0a8`. Configuration SHA-256 `12d9b752cd7dc5f25075ebe8f6221802f94e9319dc86d10d952596df7e5178e6`, [registered configuration](../computations/registered-complete-sphere-uniform-full-tensor-bands-with-retained-reference-20261205.json). The workflow outside the topic directory serves only this actual topic computation, immutable-source restoration and artifact preservation.

Reading the previous retained summary also supplies the previously unavailable counts for 47486947049: 108 new physical forward systems, nine restored forward fields, eighteen two-right-side adjoint systems, and scientific time 1,626.913604194 seconds. Its original reference required one additional two-right-side reference solve, separately recorded. No earlier scientific calculation was repeated to read these counts.

The next distinct directions start from evaluation 4. Keep this reference fixed while it continues to give actual uniform progress; do not repeat these two directions or the matrix-difference check. A separately registered actual-anchor-reference formula is available if the fixed-reference continuation fails or a compatibility obstruction is established for this specific reference. The curvature exclusion proved for the global branch's two different pooled references does not apply to this one without a new argument.
