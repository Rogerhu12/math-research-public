# Complete comparison counts and eight reconstructed material meridians

The R580 comparison uses every physical cosine through degree 354, both cap
graphs, the metric and frozen curvature columns, and both gauge tests. On
the 4,119 radial cells the scalar nodal and interior dimension is 8,773,825.
The correct target count for both augmented dilations is 8,773,827.

## First ordered counts

Run 47956136607, jobs 147106459994 and 147106459510, gave 50,593 and 50,585
negative scalar directions at the lower and upper ends of the complete
comparison in [the dilation proof](2026-12-08-e68bc6c3-R581-continuous-material-dilation.md).
After the [signed complementary loads](2026-12-08-e68bc6c3-R581-signed-complementary-loads.md),
the four border diagonal allowances are bounded by .00010872881,
.00000034938, .0000000003 and .0000000003. The lower border has one negative
direction and the upper border has three. The resulting counts are
8,773,834 and 8,773,820, each seven away from the target. These are
floating-point factorizations of the complete physical envelopes. They
do not certify singularity of the physical operator. Neither endpoint
uses an angular truncation inside the material space being tested.

## Frozen meridian fields

Run 47958852789 saved all physical nodal values of eight neighboring
unbordered reference modes. Run 47962796091 recovered all five P6 radial
interiors on each of the 4,119 cells using the same signed forms. The
nodal trace and value files have SHA256
`83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff`
and `7a79be04eac725c993d56b7f459c6248565dcc6e5306f30a65c758922519eaad`.
The following entries are floating Gram centers on those frozen
meridians. The normalization is unit terminal trace in the R581
weight. The last two columns evaluate two different complete majorants
on each same trial.

| Reference mode | Material H1 squared | Separate endpoint majorant | Mean and half-jump majorant |
| ---: | ---: | ---: | ---: |
| 0 | 0.362167036 | 0.0496222780 | 1.41848796e-8 |
| 1 | 64.6229119 | 0.000107032763 | 0.00000256735332 |
| 2 | 0.149215724 | 0.0147797137 | 9.47513142e-9 |
| 3 | 61.3930552 | 0.000122110229 | 0.00000250125031 |
| 4 | 75.7873902 | 0.0000955134684 | 0.00000288535355 |
| 5 | 15.6757902 | 0.000349823812 | 7.74243341e-7 |
| 6 | 62.8992282 | 0.000110505527 | 0.00000258745383 |
| 7 | 45.9334457 | 0.000131147310 | 0.00000196152599 |

In particular the common-trace cancellation changes mode 1 from about
.00010703 to .0000025674. Nonzero off-diagonal costs between different
waves and all couplings to the remaining meridians enter the actual
dilation. A diagonal entry by itself supplies no whole-space spectral gap.
The [mean and half-jump comparison](2026-12-08-e68bc6c3-R581-midpoint-radial-complement.md)
changes only the lower order endpoint of the previous complete comparison.
Its new full lower scalar count is a separate calculation. The next
[signed scalar test](2026-12-08-e68bc6c3-R581-signed-material-hessian-tests.md)
uses the physical P24 perturbation and its H1 bound before majorizing the
perturbed principal form.
