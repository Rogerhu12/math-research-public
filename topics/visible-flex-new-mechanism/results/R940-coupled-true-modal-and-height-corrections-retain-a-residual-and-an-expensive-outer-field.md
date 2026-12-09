# R940 — Coupling the true modal equations to height improves but does not close the returned physical profile

## Actual outcome

The new source started directly at the actual 89-step profile, without replaying its earlier physical iterations. It accepted ten further true-ODE/height corrections. It did not solve its three target equations.

The final independent small-step evaluation gives

\[
(-5.0953063447\,10^{-7},\ 3.1104797776\,10^{-6})
\]

for the two normalized modal boundary residuals, with height

\[
h=2.549966420594499,
\]

instead of the requested 2.549. The actual third-equation discrepancy remains about .00096642. All three equations met is explicitly false in the returned report.

The first two accepted fractions were 1/64, the next was 1/2048, and later accepted fractions became still smaller. The calculation stopped after no tested step decreased its actual merit while respecting the imposed physical gates. This is a failure of this continuation, not an impossibility theorem for this physical-profile class.

## Independent quantities and the amplitude issue

| Quantity | Actual final value |
|---|---:|
| Whole height by independent quadrature | 2.549966420593287 |
| Maximum sampled normal slope | .9999498546603562 |
| Maximum sampled meridian curvature | 2.7054325048056533 |
| Maximum sampled parallel curvature | 2.286838818469447 |
| True two-row Jacobian singular values | 1567.66087970, .761290507 |
| Smaller-step normalized residuals | −5.0953063e-7, 3.1104798e-6 |

None of these sampled geometry quantities is a continuous whole-profile certificate.

The complete forward fields were also integrated independently and normalized by their actual whole-field maximum sqrt(A²+f²):

| Field quantity | j=2 | j=3 |
|---|---:|---:|
| Raw whole-field maximum | 168317.370273 | 50238012.2295 |
| Radius of that maximum | .997812651951 | .501458769531 |
| Normalized height at the cut | −1 | .852601303001 |
| Normalized horizontal field at the cut | −1.4996911e-8 | 7.5591008e-9 |
| Maximum sampled physical meridian first derivative | 4.00641272527 | 7.68268591179 |
| Maximum sampled physical angular first derivative | 2.00438428606 | 5.32619207562 |
| Independent forward p/f at the cut | 3.95500926795 | 8.92907258506 |

The forward cut ratios differ visibly from the true infinite-tail targets near 4.0012617001434357 and 9.0075735820221481. A small normalized-state residual at the positive cut must therefore be interpreted together with the state conversion and its conditioning. It is not itself a same-sized error in p/f.

The second field's cut amplitude is lower than in the earlier returned world, but both cut heights remain substantial fractions of their whole-field amplitudes. The short flat tail consequently retains the derivative and height-confinement issue already identified in the whole-field result. No large-amplitude nonlinear conclusion is drawn from this linear price.

## The next independent continuation

The exact infinite-tail targets have now been enclosed by [the directed physical-prefix theorem](R940-directed-physical-prefix-transfer-encloses-the-actual-infinite-morse-cut-lines.md). The next source uses those intervals as the mathematical input and records the rounding price of their double-precision representatives.

The actual latest 21 coefficients are frozen in computations/20261209-two-sided-interior-polar-shooting-at-the-actual-infinite-tail-lines.json. The new script r940_match_the_actual_flat_tail_by_two_sided_interior_polar_shooting.py integrates the regular-polar line from the left and the flat-tail line from the right to an interior radius. It differentiates both integrations, and first compares the true modal and height derivatives against centered physical coefficient changes.

This changes the matching location and the numerical conditioning. It does not rename the existing cut residual a successful solution. The solver keeps the actual whole-profile controls and physical gates. If a small retreat from the exact returned coefficient vector is needed to restore height room, it records that physical change. Any retained state is checked again at three independent interior radii.

The new numerical run still cannot establish an interval root, all-angular inversion or the requested finite nonlinear closed family. Those remain separate obligations after actual numerical matching.

## Reproducibility receipt

Trigger: 31203b7f80a4f7cf9391007be5b0f8a3239524d1.

- Run 48327591992, job 148386855140, completed execution.
- Source r940_couple_the_true_mode_lines_and_height_on_the_actual_89th_polar_profile.py, blob 69c59d0f2f515d9176c3269d8591af6ebcea257e.
- Configuration 20261209-coupled-true-lines-and-height-on-the-actual-89th-polar-profile.json, blob 919dd692a461967993772f2037106c78abfe583b.
- Configuration SHA-256 2fa77ee3df6a9f21c95b9c6381cef704a327138a0a933eb19625276a885280a4.
- Summary SHA-256 c5babc514227df4c5d58607033e9776bb16ba6f255020706330eb5c0b47463ae.
- Actual field array 741374 bytes, SHA-256 433a5b0a5611735f9d1c702f6758197f333e8049cc9861680691dbef5689bbb0.
- Artifact 16298412811, 746494 bytes, archive SHA-256 4cf2bdc47230247777471a27257dc6986412cbd77b56685bf2aead017c9e8785.
- Actual calculation time 1430.778649336 seconds.

All earlier source/input identities remain in the native receipt. The actual coefficients and checkpoint are retained; no failed state is discarded or replaced by the previous reference.
