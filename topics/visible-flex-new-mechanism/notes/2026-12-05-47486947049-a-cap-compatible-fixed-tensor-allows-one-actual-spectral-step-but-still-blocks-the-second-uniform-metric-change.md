# 47486947049: one cap-compatible general tensor, actual spectral adjoints, and one accepted complete-sphere step

## 1. Actual new work and the result

Run [47486947049](https://github.com/Rogerhu12/math-research-public/actions/runs/47486947049), job 145570670747, completed successfully. Trigger commit: `80e60ce2cb2b66bb5550a463042708da59180fee`. The scientific entry finished at 2026-12-05 06:31:15 UTC; the uploaded archive completed at 06:31:25. Elapsed time including imports was 1,627.493138142 seconds.

This run restored the selected physical world of 47484578519, evaluation 19, rather than repeating its three directions. It constructed one new general target tensor in the original shared cap coordinates, solved its one reference coordinate equation, and retained that target during both new Cartesian directions. The first direction accepted amplitude .16. Every amplitude of the second direction was rejected because its maximum sampled relative metric error increased. The sphere therefore remains incomplete.

The earlier receipt of 47484578519, read while restoring its archive, reports exactly 252 new two-coordinate forward systems, zero reused forward fields, and 27 new two-right-side adjoint systems. Its 28 nine-time evaluations and 27 adjoints were already registered; this receipt supplies the previously unavailable forward count. None of those systems was rerun here merely to obtain that count.

## 2. One reference compatible with the two retained physical caps

The reference construction is section 12 of [the full-tensor adjoint result](../results/R939-two-exact-cylinder-adjoints-give-the-whole-spherical-scale-mismatch-a-cartesian-shape-gradient.md). Averaging cap tensors after different registrations need not preserve their round intrinsic metric. Here the nine actual tensors are first combined in their original shared coordinates. The normalized power means with power 1400 return the same tensor when all inputs coincide, so the original exact common cap metric is retained.

A single reference map is then solved using that one original-coordinate tensor. Both the reference and all physical maps use zero post-chart constants. Its equation residual was `4.457599024302159e-15`. The whole-chart rational/Arb certificate covers 7,296 boxes, the 17 compact radial pieces, both entire harmonic ends, 48 angular sectors, and the registered eight time pieces. The reference map is static. Its determinant lower bound is
\[
 \frac{36362905009343081039030920062856148960}
 {340282366920938463463374607431768211456}
 >0.1068609735449.
\]
This proves the specified finite chart is regular everywhere. It does not certify the physical reach or the accuracy of the target's numerical physical-field evaluation.

The target two-jet formula uses the frozen anchor worlds' actual Cartesian two-jets and the reference inverse chart's two-jet. Independent centered coordinate differences gave:

| Coordinate | Difference step | Metric-scaled relative derivative error |
|---|---:|---:|
| axial | .00002 | 4.993723601223402e-7 |
| angular | .00002 | 2.1807986163809857e-6 |
| axial | .00001 | 4.990193650911362e-7 |
| angular | .00001 | 2.181026406491133e-6 |

These passed this run's registered 2e-4 derivative gate. The angular discrepancy is approximately 2.18e-6 and does not decrease on halving the difference step. It is not a proof of derivative accuracy below the task's 1e-6 final metric threshold. The frozen underlying physical ODE/periodic evaluation and its derivative must still undergo the required fixed-definition refinement before a completion claim.

## 3. Actual whole-tensor objective and physical differences

The reference was chosen once. The initial sampled error, including both entire-tail quadratures, was .7689752603079847. The exponential spectral temperature was then fixed at 40.5869583800254, with exponent shift 8. The physical basis has 378 coefficients: six compact radial basis functions, seven real angular modes, three time modes, and three actual Cartesian components. Its value and first two spatial derivatives vanish at both hard-cap seams.

Both exact Fourier tails contribute to each of the two adjoint loads. For the first new physical direction the analytic objective derivative was -0.00004141127111442815. Re-solving the two displaced physical worlds at step .0005 gave -0.0000414112269982224, a relative difference of 1.0653188024473215e-6.

| Actual state or trial | Objective | Maximum sampled relative metric error |
|---|---:|---:|
| Restored current world under the new fixed target | .00005783936699692077 | .7689752603079847 |
| Direction 0, amplitude 1, rejected | .00023554479421981306 | .9027126924985083 |
| Direction 0, amplitude .4, rejected | .00005251667344961335 | .8397989370595524 |
| Direction 0, amplitude .16, accepted | .00005327149612914733 | .7442116697320607 |
| Direction 1, amplitude 1, rejected | .00004878049277949947 | .9074079463126421 |
| Direction 1, amplitude .4, rejected | .000047215690319647055 | .7879866442428514 |
| Direction 1, amplitude .16, rejected | .00005034387313958606 | .7522219091893434 |
| Direction 1, amplitude .064, rejected | .00005200134097462507 | .7473880103080295 |
| Direction 1, amplitude .0256, rejected | .00005274655901402074 | .7454777901166165 |
| Direction 1, amplitude .01024, rejected | .000053058756340151654 | .7447174129437351 |
| Direction 1, amplitude .004096, rejected | .000053185953388877976 | .7444138543278009 |

There were two distinct new directions, ten distinct finite trial amplitudes, two finite-difference evaluations, and the initial nine-time evaluation: 13 complete nine-time tensor evaluations in all. Their logs show each reached the full tensor read after the configured dense bending and actual sampled geometry gates. The second direction's derivative is -0.000020957535999871904; a negative integrated derivative therefore did not produce a decrease in the uniform error.

The new target and zero post-chart constants change the comparison and material registration. The difference from the old .920961 tensor error is not a physical improvement under one unchanged reference. Only the .768975-to-.744212 comparison in this table uses the same new target.

## 4. Independent complete-world reads and all-time material chart

The selected world is evaluation 5, amplitude .16 in iteration 0. Two independent spatial layouts at 17 times gave:

| Layout | Maximum relative metric error | Maximum absolute principal curvature | Maximum of both ordered-ball residuals, radius .736 | Initial sampled diameter |
|---|---:|---:|---:|---:|
| 0 | .7635133591193903 | 1.3275330388615254 | -1.0643084494946412e-6 | 7.162441384790383 |
| 1 | .7906510640269875 | 1.3319918338895869 | -6.319498553456843e-7 | 7.159882039042029 |

These are finite sampled results, not continuous reach or diameter certificates. The error is far above 1e-6. The material-displacement witness must be read in the new common registration.

For the selected physical world's nine maps the all-time certificate again covers 7,296 boxes, including both entire ends:
\[
 \det D\chi_\tau\ge
 \frac{16810194609649251509239606803901467144}
 {340282366920938463463374607431768211456}
 >0.0494007219996.
\]
This is the exact finite spline/harmonic definition with rational endpoint reconstruction, not an assertion that the numerical Galerkin coordinates are exactly conformal.

## 5. Recovery and the next distinct finite problem

Archive `15919527573`, name `cap-compatible-reference-and-uniform-spectral-worlds-47486947049-1`, 397,115,149 bytes, SHA-256 `dcc6ace855f851c7cf0d627324e7dde5710c81f6b30f4124bf9a7ff76a2dbea3`. Its `summary.json` is 552,783 bytes, SHA-256 `5b15e50466ab001f987bca7ecd2ce72e0acf5d2a6198c0647940d8ea93578015`.

The selected complete fields are `field-005-iteration-00-amplitude-0.16-time-00.npz` through time-08. Their paired post-acceptance adjoints are `adjoint-accepted-00-time-00.npz` through time-08. The final definition is `final_cartesian_world_and_two_global_charts.npz`. The one fixed reference is separately saved in `fixed_hard_cap_compatible_reference.npz` and its manifest. Each new reference query, with coordinates, source coordinates, tensor, derivative and exact-query hash, is independently saved as `frozen-reference-query-*.npz`. Each forward system was saved before its nonlinear evaluation, with its own filename.

The exact entry blob is `064f77bf017f348098d9b77d7f84b6ce5e0652da`; reference helper `e5ae09ff0ed1f611219d762e5ebf56cb02162d29`; continuation base `0bf50926adf02d64cbd4f41de063665761ebbc61`; full tensor kernel `16a760d894fc0ba7e4ad76f2aba730094d442613`. Configuration SHA-256 `837b9dcad267fff6b261f1edd04e0a0c96fc16ecdbb367c2f9e1d6320d5464cb`. The configuration is [registered here](../computations/registered-cap-compatible-fixed-general-tensor-and-uniform-spectral-cartesian-sphere-20261205.json). The workflow under .github/workflows performs only this topic's scientific continuation and immutable source/archive restoration.

Do not repeat these two directions or their ten amplitudes. The already published all-column response kernel `caa7a9ea17d0874c9cba6075a6c6c773a9ddc6ca` supplies a distinct next problem: reuse each current forward factor for all Cartesian columns, form fixed-Rayleigh support cuts for both sides of the full metric band, and combine them with the actual bending and position gates. It has not yet been exercised numerically. Restore the chosen fields and target queries rather than reconstructing all earlier evaluations.

## 6. Counts recovered from the same preserved summary

The subsequent run 47490476933 read this run's retained summary without repeating its calculations: 108 new physical forward systems, nine reused current-world forward fields, eighteen two-right-side adjoint systems and scientific time 1,626.913604194 seconds. The single new reference solve is separately recorded above. These exact counts supplement the thirteen complete nine-time evaluations already listed.
