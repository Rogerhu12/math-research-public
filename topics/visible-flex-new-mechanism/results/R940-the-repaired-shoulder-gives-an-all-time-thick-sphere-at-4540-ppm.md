# An all-time thick sphere after resolving the shoulder with the fixed central disk

> **Corrected certificate.** The [order-19 primitive and affected-panel retest](./R940-correct-half-turn-enclosures-for-the-end-disks-and-the-full-thick-paths.md) completes the interval proof below. Use its angular constants and retested panels in place of the original even-order half-turn step.

**Proved.** There is a continuous path in the $C^2$ topology of $C^2$ embeddings of one closed sphere with a single metric $g$ satisfying
$$
 (1-\varepsilon)g<F_t^*e<(1+\varepsilon)g,\quad
 \varepsilon=0.00454,\quad D_0<2.98524,\quad \operatorname{reach} F_t\ge0.29855
$$
for every material point and every $0\le t\le 1$. At a common time $t_*<1$ we have $\delta_{\rm mat}(0,t_*)>.3D_0$ for both rigid alignment signs and $\delta_{\rm E}(0,t_*)>0$. The tensor bound is still above the required one ppm. It gives no convergence claim.

## Physical maps and comparison

Use the exact construction, polar prescription and material conventions in [the all-time physical chord proof](./R940-a-single-fixed-full-tensor-on-an-entire-thick-motion-by-physical-chords.md). The new input is the shoulder correction on the existing central disk. The 0.00627 certificate for another path is not needed to bound this motion. Use half-1.npz of [the generating calculation](https://github.com/Rogerhu12/math-research-public/blob/73277ee99bd98780d1cabb2921ccf25ad0bc5d4f/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/73277ee99bd98780d1cabb2921ccf25ad0bc5d4f/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48892275446, with $K$ the binary number in its scalar field (approximately 0.16444795522367242). The output data for regeneration are archive 16582027071 SHA-256 8a853fe0c0e3e4e256ac17155d8cf5e5fc59a7afc5308dfcc7f470fffa058ee5. half-0.npz SHA-256 4e97de1aef33fc65af1c7b5021f4d5ee3109b676c1ca1459d873f6bd5de063b2, half-1.npz SHA-256 ed7ab9b16eedb07c0d9806b5058a95b0d89615d233874f3e6e2ccc7220bb347a.  The input to that calculation was annulus/half-1.npz SHA-256 948b227edd4d499f06328608a8f7dfef15378b783dbf426a8cf35b977634a749 from archive 16575715758 SHA-256 00d88a03c861b107dfcc8088794417e22ca0db66ae84c04c8d26d23fdf4742c5. The numerical solver is only used to specify controls.

Precisely, use the first nineteen rows of the saved physical coefficient field. Its nominal knots, length, waist scale, $K_0=-1/4$, degree-five radial basis and angular factors through order 41 have the same meanings as there. Impose the central logarithmic curvature as $\frac12\log K$ exactly. The central disk gives $g$ on the upper half and its reflection gives $g$ on the lower half. Every position uses this same tensor for comparison. The Cartesian *positions* interpolate by straight chords on the first eighteen time intervals, followed by the reversed quarter shift and the compensating spatial rotation for the remaining eighteen. The checked central symmetry, polar two-jet and waist reflection therefore give the claimed closed material and $C^2$ continuity, including the time joins.

## Full verification

Use [the interval verification](https://github.com/Rogerhu12/math-research-public/blob/0a7bc7f899f615429dd7fea90b952a65ff4449be/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/0a7bc7f899f615429dd7fea90b952a65ff4449be/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48899292169, archive 16585265467 SHA-256 fd2d861655f2a320f3dd8e3e753d0f3acd1134f45640133c13d3ac624b3790eb, line.json SHA-256 0282e7ec6ae6161e597fc9ad16e65bbcc34efd74122ee212ca2da173f8f2be0d. Apply the same angular Taylor bounds, radial Bernstein bounds, signed focal and cylindrical tests and the same proof of the quadratic-in-time tensor comparison from the linked construction, with the following data.

|quantity|value|
|---|---:|
|strict relative tensor threshold|0.00454|
|initial radius ceiling|1.49262|
|two-sided tube radius|0.29855|
|equal parts per chord for the lower tensor controls|5|
|initial quadrant panels|480|
|accepted spatial leaves summed over the first-half chords|2594094|
|maximum radial depth|8|
|maximum extra angular depth|3|
|unresolved cells|0|

All 18 first-half chords are included. In particular the two signed bounds use the same central Gram matrix on each entire material cell, and the cylinder and focal tests cover the intermediate times as well as the sampled poses. Since $5\cdot0.29855>1.49262$ the tube bound is stronger than $.1D_0$.

For the opposite marked pair $0,\pi$ at the waist the half-chord change at the end lies in $[0.897893182402063144742599335773091569829191 +/- 4.18e-43]$. This exceeds $.6\cdot1.49262$, so the triangle inequality gives the strict marked bound even for arbitrary orthogonal alignments, and continuity retains it near the end. The verifier also checks distinct first angle coefficients in the first two poses. As in the linked proof, in the interior of the reflected last chord this strictly shortens the perimeter of the waist relative to the initial one. The terminal waist has positive planar curvature and negative Gaussian curvature, persisting for sufficiently late times. Apply [mirror waist recovery](./R940-the-saddle-sign-recovers-the-moving-oval-from-any-closed-mirrored-image-without-a-common-metric.md) there. This gives the strict image change at the same late interior time. The endpoint itself is congruent as an unmarked set.

This verifies a single motion and its specified fixed $g$. A sequence converging at fixed data and the one-ppm full-tensor estimate remain open.
