# Two retained complete shoulders: simultaneous angular Gram and physical geometry still fail

**Status: numerical evidence.** This is the full record of the original completed joint run. It does not give a common-metric closed family. The old lower-pole input is not being refined further after the independent forced-geodesic obstruction was found.

## Exactly what was changed

The source fields are physical-stage-0 and physical-stage-2 from the original complete geometric solve **47743081454**. Both include the entire Enneper-to-lower-pole shoulder, with the original $q=1.15$ donor and the flat $a=.25$, $H=-2.5$ lower disk.

The retained actual two-jets were restored, with component error $5.33\,10^{-15}$ against their own saved fields. Boehm insertion then prolonged the same physical spline functions from 18 to 36 radial spans and added zero coefficients to extend angular order 6 to 10. Checks at 235 new radial points and 101 shifted angular points found maximum six-jet prolongation errors $1.49\,10^{-14}$ and $1.64\,10^{-14}$. All hard end two-jets remain fixed.

Each new field has $35\times21\times3=2205$ free physical coefficients. The nonlinear work mesh is $109\times96$. All reported independent evaluations use the same coefficients evaluated directly on $217\times192$, with both entire hard disks and 127,488 closed-mesh triangles. No original seed calculation or geometry-only optimization was repeated.

The joint objective contains the exact angular-mean-projected Gram residual; both true focal spectra; both ordered point balls; opposite-sign center balls; the complete point and inside-ball diameters; actual orthogonal-length penalties; and the complete angular-mean area budget. The actual closed area and the angular-mean area are reported separately.

The mean radial metric was free throughout. The area condition is a necessary screen for a future common metric, not a declaration that the current angle-dependent field induces its mean.

## Differential evidence

The full tensor two-jet transpose errors were at most $3.48\,10^{-16}$; the angular Gram transpose errors were at most $1.22\,10^{-15}$. Centered Gram differences at steps $10^{-3},10^{-4},10^{-5}$ show the expected roundoff growth for this exactly quadratic operator.

Independent directional differences of the **entire joint objective**, including the physical geometry, gave normalized errors at step $2\,10^{-6}$:
$8.55\,10^{-10}$ and $1.28\,10^{-8}$ for the first source;
$8.13\,10^{-10}$ and $7.06\,10^{-10}$ for the second.
The finite maximum and nearest-pair terms are differentiated at the evaluated active branches.

These checks justify using the implemented differential. They do not certify convergence or feasibility.

## Complete independent outcomes

Levels 0, 1, 2 took respectively 60, 90, and 120 L-BFGS iterations, for each of the two source fields. The angular weights were 5, 50, and 500. Increasing these weights did not make the actual angular error small.

| Original physical stage | Joint level | Angular spectral error | Maximum $|\kappa|$ | Opposite-ball violation | Inside-ball diameter | Mean quotient length | Actual full area | Mean-metric full area |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 1.470088813 | 5.379673 | 0.140982382 | 4.902866645 | 4.480868769 | 58.201367 | 72.051735 |
| 0 | 1 | 1.614808564 | 17.097392 | 0.360287155 | 4.905058126 | 4.165337604 | 54.843137 | 63.222938 |
| 0 | 2 | 1.586278815 | 85.618377 | 0.489992337 | 5.091726316 | 4.494628666 | 65.778705 | 67.665674 |
| 2 | 0 | 1.407971898 | 6.852853 | 0.164440834 | 4.918992609 | 4.813059257 | 58.717693 | 77.000499 |
| 2 | 1 | 1.762343520 | 12.563212 | 0.342812274 | 4.942711406 | 4.286723638 | 55.981068 | 64.534718 |
| 2 | 2 | 2.029903343 | 63.859725 | 0.468396388 | 5.086441481 | 4.505262499 | 66.416635 | 68.705175 |

Every independent finite triangle audit reported zero nonadjacent triangle intersections. This finite observation does not imply the requested continuous reach. The actual focal and normal-ball failures in the table already prevent a positive conclusion.

The joint solver shortened the mean quotient length to roughly $4.2$–$4.8$, while the independently derived geometric requirements for this hard input require more. At the final large angular weight, curvature and ball violations grew substantially. The smaller fixed-reference objective therefore cannot be reported as convergence of the common metric or as progress through a refinement requirement.

Both complete final fields and all intermediate levels are retained. They are not a reason to continue the same failed hard receiver after a separate necessary condition has excluded it.

## Reproduction

- Source: `scripts/r940_solve_the_entire_actual_enneper_shoulder_for_angular_gram_independence_with_full_focal_balls_diameter_and_area.py`
- Source commit/blob: `751f7bfd1854f4f2292caf3fd1821a63b26df823` / `41fa27a462142eed84865b733d0065d56ed67617`.
- Source SHA-256: `f688776b23e5ab1c4501ec0def788bf8bbc6b704282c226d606967fc6b26d8d2`.
- Configuration: `computations/20261207-enneper-two-retained-shoulders-joint-angle-gram-and-full-geometry.json`
- Unique trigger: `303e7ec8c2b60017bdba66a89bdee94fb889adb2`.
- Original run/job: **47744217254 / 146382196512**, attempt 1, completed successfully; scientific wall time **488.822260361 seconds**.
- Artifact: **16027747411**, 46,269,757 bytes; SHA-256 `24045f9c59715efb0146a93b6184bbb1cc0d2c899b1c55986f6a7dc8bb6e1482`.
- The artifact contains all complete physical six-jets, coefficients, actual retained-input hashes, independent fields, means, diagnostics, and source receipt. Regenerable arrays are not committed.
- Machine record: `computations/20261207-enneper-two-retained-shoulders-joint-angle-gram-and-full-geometry-summary.json`.

The reusable exact physical tensor and projected angular Gram operator survive this failure. A new hard geometry must first pass the relevant whole-surface necessary conditions, then be solved as a genuinely new input.
