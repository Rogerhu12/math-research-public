# The entire required angular sweep in the two-lid fit

Numerical evidence. Use the [script](../scripts/r940_put_an_open_circular_sweep_in_the_actual_tilted_two_lid_seam_with_analytic_spatial_second_derivatives.py) and [parameters](../computations/20261210-true-revolution-seat-and-analytic-seam-in-the-physical-negative-tilted-mouth.json) for run 48664502961. The input is physical/free-inclination-1.npz of the free inclination solve as specified there. In the switch use $((1-x)J-.011)/.032$ on the true angle chart, including the added full half-quadrant missed in [the initial run](./2026-12-10-the-first-analytic-two-jet-run-keeps-an-undersized-sector-and-fails-the-literal-mark-sweep.md). At entry to each stage the full 2170-site test on each swept sector gives relative Gram peak below $1.23\cdot10^{-15}$ with scaled absolute curvature below .23362. This localization is protected also in the updates. The metric fits below include both rest-of-disk equations, seam terms and the use of the analytic second jet. The independent site count in the final test is 139929 per disk.

| stage | north Gram | south Gram | north focal | south focal | diameter sample | least reported pair radius |
|---|---:|---:|---:|---:|---:|---:|
| 0 | .10619103 | .10584523 | 2.43184669 | 2.42345838 | 2.92598997 | .29211119 |
| 1 | .10084565 | .10101556 | 1.00243635 | 1.12201628 | 2.92689721 | .27453706 |
| 2 | .06457665 | .06305176 | .98796158 | 1.00807688 | 2.92837536 | .29967914 |

The final southern focal site is at meridian fraction .0023004, angle coordinate 1.771484375. The largest relative metric errors on either side occur at the same angular sample .14208984375 and meridian fractions .139047 and .132885 respectively. This separates an almost-seam curvature failure from the much larger metric defect in the interior. The two sampled meridian lengths are 2.29449401 and 2.22035012. Pair-radius samples by themselves do not control the smaller scales. Even ignoring that issue the Gram tolerance fails. Stage 2 is input to a solve using both frame equations.

Generated fields in artifact 16463574308 (SHA-256 dfb1b79ff6cab00076b3ab6c1a0578595a34ed9d748060803ef95f14064123db), with individual SHA-256

- `literal-sweep-0.npz` ffd416a94d18dd3347b8a914772b34e7c7fc3d84ed615911baaad2a55e73637c
- `literal-sweep-1.npz` 45d5ee4f07928bf31fe902e11946424e3082d72c4b35ec7c9378dcf29c0a17c5
- `literal-sweep-2.npz` b3830d912148d894b37563e65b2a02f94e2996b4a0a1bb95d8eff5105f02a860
