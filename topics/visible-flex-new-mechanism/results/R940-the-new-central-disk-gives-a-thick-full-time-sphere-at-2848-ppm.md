# An entire thick motion of a closed sphere with a fixed relative tensor bound of 2848 ppm

> **Corrected certificate.** The [order-19 primitive and affected-panel retest](./R940-correct-half-turn-enclosures-for-the-end-disks-and-the-full-thick-paths.md) completes the interval proof below. Use its angular constants and retested panels in place of the original even-order half-turn step.

**Proved.** There is a continuous path in the $C^2$ topology of $C^2$ embeddings of one closed sphere with a single metric $g$ satisfying
$$
 (1-\varepsilon)g<F_t^*e<(1+\varepsilon)g,\quad
 \varepsilon=0.002848,\quad D_0<2.98624,\quad \operatorname{reach} F_t\ge0.29866
$$
for every point and every $0\le t\le 1$. At a common time $t_*<1$ we have $\delta_{\rm mat}(0,t_*)>.3D_0$ for both rigid alignment signs and $\delta_{\rm E}(0,t_*)>0$. The tensor estimate remains above one ppm.

## Physical maps and comparison

Use the exact construction, polar prescription and material conventions in [the all-time physical chord proof](./R940-a-single-fixed-full-tensor-on-an-entire-thick-motion-by-physical-chords.md). This uses the joint center of all 37 positions, subsequently held fixed while correcting the full set of chords at the shoulder. Use half-1.npz of [the generating calculation](https://github.com/Rogerhu12/math-research-public/blob/4e714ad4387e0303159c2b9c5fa0ffae6caf433e/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/4e714ad4387e0303159c2b9c5fa0ffae6caf433e/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48895796870, with $K$ the binary number in its scalar field (approximately 0.16444795522367242). The output data for regeneration are archive 16580679748 SHA-256 adb69c4367dbaa7eaa31469b1451b80722b5d97c7fbe331212299050db0937a7. half-0.npz SHA-256 5fa9af66e7d8706d6efe029618934da25b274a38af2d3e7e08dc595af3e39ada, half-1.npz SHA-256 a433bb77041ca313834fc5ceb8d53c0d099c0a3fa6a27c45c46683f60c797ebf.  The input to that calculation was annulus/half-1.npz SHA-256 1c39b01667ac4ae155ec97c3b52d9f97e5bd66e3b24b193a10bae34e751e1c71 from archive 16578909487 SHA-256 3f3ce15210d3bf4f6eecd14d99bd97f3d8c9d0a529017bba8cf712fcbf5ac742. The numerical solver is only used to specify controls.

Precisely, use the first nineteen rows of the saved physical coefficient field. Its nominal knots, length, waist scale, $K_0=-1/4$, degree-five radial basis and angular factors through order 41 have the same meanings as there. Impose the central logarithmic curvature as $\frac12\log K$ exactly. The central disk gives $g$ on the upper half and its reflection gives $g$ on the lower half. Every position uses this same tensor for comparison. The Cartesian positions interpolate by straight chords on the first eighteen time intervals, followed by the reversed quarter shift and the compensating spatial rotation for the remaining eighteen. The checked central symmetry, polar two-jet and waist reflection therefore give the claimed closed material and $C^2$ continuity, including the time joins.

## Full verification

Use [the interval verification](https://github.com/Rogerhu12/math-research-public/blob/0ff6477a24b84458965e1ba779117ff4dc07659c/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/0ff6477a24b84458965e1ba779117ff4dc07659c/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48900105864, archive 16588317476 SHA-256 9c342217394d117856f084ae7233160ff6c1736aca283aa656fbb9ba3006bace, line.json SHA-256 39443af3c4e493f3331c69290cb69af848d4322598dfcf6e9afd574e85efc3c7. Apply the same angular Taylor bounds, radial Bernstein bounds, signed focal and cylindrical tests and the same proof of the quadratic-in-time tensor comparison from the linked construction, with the following data.

|quantity|value|
|---|---:|
|strict relative tensor threshold|0.002848|
|initial radius ceiling|1.49312|
|two-sided tube radius|0.29866|
|equal parts per chord for the lower tensor controls|5|
|initial quadrant panels|480|
|accepted spatial leaves summed over the first-half chords|7237636|
|maximum radial depth|9|
|maximum extra angular depth|4|
|unresolved cells|0|

All 18 first-half chords are included. In particular the two signed bounds use the same central Gram matrix on each entire material cell, and the cylinder and focal tests cover the intermediate times as well as the sampled poses. Since $5\cdot0.29866>1.49312$ the tube bound is stronger than $.1D_0$.

For the opposite marked pair $0,\pi$ at the waist the half-chord change at the end lies in $[0.898165011367937161992613694572992126549315 +/- 2.15e-43]$. This exceeds $.6\cdot1.49312$, so the triangle inequality gives the strict marked bound even for arbitrary orthogonal alignments, and continuity retains it near the end. The verifier also checks distinct first angle coefficients in the first two poses. As in the linked proof, in the interior of the reflected last chord this strictly shortens the perimeter of the waist relative to the initial one. The terminal waist has positive planar curvature and negative Gaussian curvature, persisting for sufficiently late times. Apply [mirror waist recovery](./R940-the-saddle-sign-recovers-the-moving-oval-from-any-closed-mirrored-image-without-a-common-metric.md) there. This gives the strict image change at the same late interior time. The endpoint itself is congruent as an unmarked set.

This verifies a single motion and its specified fixed $g$. A sequence converging at fixed data and the one-ppm full-tensor estimate remain open.
