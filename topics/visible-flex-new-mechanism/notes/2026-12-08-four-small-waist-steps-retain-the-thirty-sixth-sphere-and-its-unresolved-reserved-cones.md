# Four small actual waist steps retain the thirty-sixth sphere and expose the unresolved reserved-cone problem

**可信度：数值证据；未达共同度量或连续管完成标准。**

This uses only the [actual thirty-second parent](2026-12-08-six-more-true-waist-steps-retain-the-complete-thirty-second-sphere-and-its-ball-center-barrier.md). Run 48028338969, job 147346619384, has trigger 1f9601a29f3792a393151193e5fb8c8718440d00, successive driver 60ec97226b60a5422cfe4b11c7bccbeb743e9ab6 and new ball-center child fe6fa5d3c1adc3a86b049a1d087420d2c9d9dc3a. Scientific time was 2581.227939235 s and outer time was 2581.321407429 s.

The new center proposal did not solve the observed finite-step barrier. All four reserved cones returned `InsufficientProgress` and were rejected by the original status rule. Each child preserved its preceding qualified pilot and accepted only a very small genuine nonlinear trial.

| Actual global step | Accepted factor | First whole objective | Second whole objective | Largest original actual geometry violation |
|---:|---:|---:|---:|---:|
| 33 | 0.00390625 | 0.37516465154546547 | 0.38393563061901836 | 0 |
| 34 | 0.001953125 | 0.37514903839277647 | 0.38391958845954044 | 5.556604065759529e-10 |
| 35 | 0.001953125 | 0.3751334713751073 | 0.3839036023027846 | 1.7074786029525058e-9 |
| 36 | 0.0009765625 | 0.3751257038201621 | 0.38389562221594353 | 1.991971032566653e-9 |


Eight new cones and fifty-six new hard-target evaluations were performed; all hard evaluations returned. The accepted factors were 1/256, 1/512, 1/512 and 1/1024. These are true finite evaluations, not replacements by tangent hard displacements. Their forty recorded actual line trials remain in the native artifact. The two whole physical-area objectives are distinct from the singular Green objective and from the old fixed-coordinate common-metric diagnostic.

## The actual endpoint

The last full finite values are
$
 D=9.524023042807697,\quad r=0.9534023042807697,\quad
 \max|\kappa|=1.0487849320254847 .
$
The minimum actual focal pencil eigenvalue is 0.00008602910976166224. The point diameter is 9.523752474526399 and the inside-ball diameter is 9.524023044799668. Thus the inside-ball violation, 1.991971032566653e-9, almost reaches the original 2e-9 numerical acceptance tolerance. This is not a positive rigorous clearance and is not a continuous tube certificate. Every actual physical and coordinate mesh still has positive orientation.

The true waist parameters are [0.01133522089774288, 0.009953681725545518]. The four positive-cap parameters remain [0.9024649508921656, 0.010038027009455717, -0.0019250231262414545, -0.0008977196110030782], with exactly zero positive-cap world displacement. The working sets contain 13,268 metric sites and 16,189 geometry sites. The original physical count ten, earlier joint count twenty-six and this global-physical count thirty-six remain separate.

The old coordinate diagnostic continues to worsen: log peak 1.8258685946768052 and relative Gram peak 5.208185074387556. No fixed common metric is selected.

## What the four failed optimizations actually say

Each reserved problem had 282 active physical/waist/diameter parameters and two separate sets of 15,329–16,011 epigraph variables. The last matrix had 971,767 rows and 23,029,202 nonzeros. The four normalized primal solver residuals were approximately 4.17e-11, 5.84e-9, 3.08e-11 and 2.76e-11, but the dual residuals were approximately 6.45e-7 to 9.14e-7 and the primal-dual objective gaps were about 7.4e-5 to 1.1e-4. The statuses therefore do not certify an optimizer, and the old program correctly did not label their vectors solved.

Those optimizer status failures do not prove that every direction represented by the saved vectors is infeasible at a later actual parent. A different input can scale such a vector, reinterpret it in the actual current basis, and verify every current primal inequality on the entire field before trying any nonlinear target. That new current-base primal check, followed by the unchanged actual endpoint checks, is mathematically different from reclassifying the old failed optimization as successful. The next input uses that distinction explicitly and retains both provenances. It does not repeat the old cone.

Artifact **16155848943**, named `actual-successive-waist-after-the-thirty-second-parent-48028338969-1`, is 1,102,969,850 bytes with SHA256 **292c81b8d65ad6ce36752aaac6cef9d380021704c230235b2871c9a99ff7777f**. The new physical parent is the four actual checkpoint files in `step-03/` together with the complete target template. The unused direction hint is separately in `step-03/joint-hard-raw-cone-001.npz`; it belongs to the preceding thirty-fifth cone base and must never be treated as a current thirty-sixth certificate without a new full current-base check.

The continuous common metric, the entire tube and the frozen-input refinement required by the topic remain open.
