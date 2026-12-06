# Actual cap-to-S4 boundary solves and fixed-metric refinement

2026-12-07, Astra-larger-6b811939-20261207.

These are numerical solutions on a regular polar disk and a full shoulder, with the required S4 parity rows included in the boundary solve. They are not yet a glued, continuously certified closed surface. A retained Fourier residual is always reported separately from the Cartesian seam and induced metric of the reconstructed chart. The S4 gluing criterion itself is already in R1231 and sibling R938; no new criterion is claimed here.

## Sources and cold commands

All independent geometric numbers are in the three source files. They need Node.js 18 or later and no packages or downloaded numerical input.

```bash
cd topics/visible-flex-larger-amplitude
node computations/overshooting_cap_shoot.js 3 .0001
node computations/larger_s4_cap_lobatto.js fixed 2.45740312 11
node computations/larger_s4_balanced.js fixed .0664045 20 .5804827337038532
```

The original source git blobs are respectively `fd09fa1dd0100a65a3278324a5c90ae3bc6f3d16`, `36c3849ecd6b93f89dbd8a0423fce21602a2c64b` and `17eb86093e5c885270ed8cfd77870a4d06e80242`. The final newline is part of these byte identities. The last two files share one block boundary solver and a spherical-mode convolution implementation of the nonlinear paraboloid Darboux equation. The convolution avoids cancellation of a degree-zero background before division by high polar powers.

## A real fixed-metric refinement on the over-equator design

The intrinsic paraboloid parameter k=.4, meridian apex 2.45740312, all piece formulas, and the remaining metric numbers are held unchanged. Every regular cap height is an unknown of the boundary problem. Refinement changes angular order, radial cap order and meridional resolution, not the prescribed apex.

| Angular order | Cells per meridional piece | Cap radial terms | Sampled physical shoulder Gram error |
|---:|---:|---:|---:|
| 5 | 20 | 5 | 6.514e-5 |
| 6 | 28 | 6 | 1.694e-5 |
| 7 | 36 | 6 | 5.047e-6 |
| 8 | 48 | 6 | 1.415e-6 |
| 9 | 60 | 7 | 4.140e-7 |
| 10 | 72 | 7 | 1.147e-7 |
| 11 | 88 | 8 | 3.526882354e-8 |

The restored native Node.js cold replay at order 11 returned leading height .0004001559180074752, retained equation residual below 5.3e-15, physical disk Gram error 6.16237e-11, raw S4 position mismatch 1.42239743e-9 and frame mismatch 1.31463116e-8. Its modeled curvature diagnostic is about 2.11165, twice the sampled centered radius is 4.54808, and the sampled quarter-phase ring gap is only .0156338104. These last quantities do not pay the macro target. Nor does the small raw seam constitute an explicit C² weld or a whole-domain certificate.

The independent Cauchy implementation integrates a polynomial Dirichlet cap through the entire shoulder. At its default order-three .0001 design it gives cap Gram about 1.10e-10, shoulder Gram about 8.65e-6, position seam about 4.49e-7 and frame mismatch about 8.69e-6. Refitting the apex at each Cauchy order is a design search, not the fixed-input refinement in the preceding table. At larger prescribed cap height its actual world mismatch grows despite tiny retained parity rows. Both independently implemented equations and the physical reconstruction expose this failure.

## A less concentrated signed-curvature return

The companion uses k=.20309... (the full number is in the source), three angle turns separated by two shelves and a terminal flat strip. Each turn has its curvature corners as exact cell interfaces. It first selects a branch and then freezes dip .5804827337038532 for the complete refinement. At order 20, 44 cells on each of its 12 pieces and cap radial order 8, the actual solve gives log-stretch .06642753048, physical shoulder Gram about 7.65308e-8, disk Gram about 4.46575e-12, raw S4 position mismatch 3.31240e-8 and frame mismatch 2.64487e-9. The model curvature diagnostic is .5137641, twice a sampled centered radius is 13.90565, and the sampled quarter-phase ring gap is .3162625.

This is a fixed-design convergence experiment on the same regular polar chart and whole shoulder. It still does not give a continuous error bound, a completed C² seam, whole-family reach, positive image displacement or one-fifth material motion. The curvature output comes from the supplied moving-frame shape operator; until its Cartesian compatibility is certified it must not be substituted for the true physical curvature. The sampled diameter diagnostics are not rigorous enclosures. Higher-amplitude designs and independently reconstructed geometry remain active tasks.

## Honest update on the previous closed sphere

The interrupted R1365 refinement resumed with the same width and radial metric. A condensed order-28 solve had collocation defect 2.44e-15, but the physical reconstruction's sampled Gram error was 5.843e-11 near s=.9591, above the order-24 value 3.111e-11. This does not prove convergence to the original 1e-11 target. The uniform material upper bound in R1365 already excludes that fixed body from the macro objective; further design work is therefore concentrated on the new bodies.

The public replay workflow is `.github/workflows/visible-larger-6b811939-s4-probes.yml`. It retains complete stdout as an Actions artifact only. Actual run identities are added only after reading their completed logs.

## Actual completed public replay

The push of 48c9cc1d1b647cafc5d89518bb904f8ff8bd95e4 triggered run **47707783638**. All three complete job logs were read. The actual outputs agree with the preceding native figures; this is a numerical replay, not a stronger mathematical certification.

| Branch | Job | Artifact | ZIP bytes | ZIP SHA256 |
|---|---:|---:|---:|---|
| Over-equator fixed | 146266196937 | 16011966886 | 2565 | 133d58df206aa31c5be1d9634a221c993bccb2e408448a5ab4decd03fb7d296c |
| Independent Cauchy | 146266197151 | 16011288985 | 1315 | 27da103c658822a18ad1cbdc36c9c9329a1bdd31127ef0f1fb8926a7f809973f |
| Balanced fixed | 146266197261 | 16012116105 | 2535 | c755fd9b6c335426c98487db91674790b0c00d1c9b33e9bab6ddceaa1c593547 |

The over-equator run gave retained residual 5.27499e−15, cap Gram 6.162372675e−11, shoulder Gram 3.5268823541938935e−8, raw position seam 1.422397428e−9 and frame mismatch 1.314631158e−8. The balanced run gave retained residual 1.79363e−16, cap Gram 4.465754535e−12, shoulder Gram 7.653078119732033e−8, position seam 3.312403326600848e−8 and frame mismatch 2.644874604632301e−9. Derived stdout is retained only as an Actions runtime artifact.
