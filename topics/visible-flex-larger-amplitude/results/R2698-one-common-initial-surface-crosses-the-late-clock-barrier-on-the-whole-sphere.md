# R2698. One common initial surface crosses the late clock barrier on the whole sphere

**A change of common initial surface at the hardest late clock.** At $t=.972$ (the stored dyadic) the R2634 position with the R2530 B initial surface has whole-sphere spectral error **greater than** $.02295347$ ppb. With the one common initial change from R2646 index 1 and an actual recomputed position at the same time, the whole-sphere error is **less than** $1/152$ ppb. This passes even the $.0066$ ppb per-clock threshold of R2618. Both inequalities are strict on the true physical fields. The two input surfaces have different induced metrics. This is not a new stage of refinement of the old B input. In particular the earlier B proofs at ten other clocks are not counted as proofs on the new initial surface.

**New input.** Let $X_0$ be the B initial position. Add to it the physical Cartesian quintic field with configuration $(46,33,27)$, grading .76, and coefficients given by row 1 of W in the R2646 archive. The grading and all dyadic inputs have the R2506 interpretation. The choice comes from the joint thirteen-clock $H$ minimax problem with $\mu=10^{-6}$. Denote the resulting map by $X'_0$ and use exactly $g'=(X'_0)^*e$. No time-dependent scaling or measured reference tensor is used. At the positive clock start with the R2530 higher position and use the $(1229,768,92)$ space and eight steps of R2634 to solve for a new increment with this $g'$. In particular the common initial change is not independently added to every positive position. The continuous interpolation between positions is a separate problem.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/fa9b6dd0ff46ea4145bc15a3eb2089885bc2bf5c/.github/workflows/larger-6b811939-minimax-cost-for-the-thirteen-higher-spheres.yml) · [Public run 48962488388](https://github.com/Rogerhu12/math-research-public/actions/runs/48962488388) for the initial vector, [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/964fd9ccd45e3c6e1f8832ae1383b2c0f1e70c58/.github/workflows/larger-6b811939-one-new-reference-for-thirteen-full-fine-spheres.yml) · [Public run 48963611880](https://github.com/Rogerhu12/math-research-public/actions/runs/48963611880) part 0 for the fitted field. Both archives contain the same initial vector, checked elementwise. Rows give part, SHA-256 of coupled-state.npz, artifact ID and zip SHA-256.

```
0 e0c1f7c98a5651a7549a7e2bef01c3467d6b4e592d4b841cc80f4ef9b0cad8ec 16612365186 52d12b70220055725d4b5a0c77f7907cc2d721a1a53842fe6447276d948640eb
0 7887e1471c6e317bd0178bea373e107528ca7814b08dd02bc583f265c47a0558 16613504148 8ef39b8158ed447c5124638b6dfa680895f9de74dec649cbcce30cbcbe07eb4f
```

**Whole-sphere upper proof.** Form the two signed matrices
$$
 g'\pm152\cdot10^9\big((X'_{.972})^*e-g'\big)
$$
on the union of the breaks of both maps. Use the R2594 expansion for each tangent, including both sides of each seam and the exact pole limits. The new initial term enters the same local power expansion before convolution and does not increase the frequency cut-off. There are 1,278 shoulder intervals and 834 disk intervals. Apply R2626 with the smaller multiplier. The checks retain coefficient mass below ten per derivative component, the $5\cdot10^{-20}$ tail, $2^{-84}$ quantization, exact integer convolution, signed-form coefficient mass below 1,000 and the same $2\cdot10^{-5}$ reserve on top of the interpolation remainder. Both signs are positive, so their average also gives positive definite $g'$ everywhere. The least remaining margin is greater than $1.66\cdot10^{-5}$.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/ce30ae8e53b01881769001d63c71e00b74242c8c/.github/workflows/larger-6b811939-whole-material-sphere-on-the-common-initial-perturbation-otherone.yml) · [Public run 48967782848](https://github.com/Rogerhu12/math-research-public/actions/runs/48967782848) parts 0 and 1. Each record gives part, chart, cell count, least remaining margin, count and indices of open cells, SHA-256 of coupled-report.json.

```
0 0 1278 1.6615714282271608e-05 0 [] 53007229fc70ae68d0987ec42a0356330382658fd6f0efc1f4758228f57852fd
1 1 834 0.014972088921883585 0 [] 9d8b37c67a8da62db52c80077402f106ddb040a21a2f697232caf526268fb5d5
```

**Old-input lower proof.** At the shoulder point with $x=1.4723026278434723+2^{-40}$ and $q=1.5493926643791263$ evaluate the R2614 eigenvalue formula on the R2634 position and the original B initial metric. Here each printed decimal specifies a binary64 number, and the radial increment is an exact addition. The signed tangent test with 640-bit balls gives the absolute relative peak at that point within $10^{-15}$ ppb of $.02295347916205879$ ppb. The old maximum therefore exceeds the target at this clock without any assumption concerning the maximizing label.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/efb352828529bdd7b284df2c529ab2d27a0fe1b9/.github/workflows/larger-6b811939-streamed-native-hermite-and-exact-quadratic-restoration.yml) · [Public run 48954924037](https://github.com/Rogerhu12/math-research-public/actions/runs/48954924037) for the old position, [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/769036bee3946845b0c1b492ff69998388b1cf11/.github/workflows/larger-6b811939-exact-material-tests-of-the-remaining-five-triple-knot-positions.yml) · [Public run 48965982484](https://github.com/Rogerhu12/math-research-public/actions/runs/48965982484) part 6 for the independent witness, witnesses.json SHA-256 55c542a3e19406bb8b51997cabf3df20e72f0004c20e464b250915cc16b9c3da.
