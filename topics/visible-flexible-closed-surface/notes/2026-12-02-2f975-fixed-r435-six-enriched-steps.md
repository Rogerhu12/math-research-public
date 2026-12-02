# A nested 512-span, 97-angular-order 53d descendant with six nonlinear improvements

**Numerical evidence.** Hold fixed the complete R435 target and the entire marked
phase series. The incoming field is the [eighth localized step](2026-12-02-2f975-fixed-r435-eight-localized-steps.md),
`03cc8e40819619d9406a0e121b3d82c0af795d5f4d3e5eeec3ba905df2d9cefd`.
The position representation goes from 256 to 512 radial spans, and from 91 to 97 native
angular orders. Insert the actual quintic knots, preserve the triple equator knot,
and extend the spectrum by zero at transfer. The new native representation has
50,274 available scalar Cartesian controls under the original D3 symmetry.
The six accepted fields in this computation do use both new types of coefficients.

The reduced search uses 42 radial localizations of six physical history differences. The real trust
box permits either sign for every coefficient. Each chosen material contact contributes two different inverse Sobolev
representers with length scales .044 and .095. There are 26 selected material
contacts in every accepted step and therefore 94 priced columns. The six grids
include every one of the five grids used in the preceding solve. Add the
(757 radial bins, 157 sector angular bins, .417 shift) grid in both the LP and
the nonlinear acceptance. The signed contact pool retains whole four-by-seven
blocks whose largest defect reaches 70% of their corresponding mesh peak.
The LP starts on 160 rows and adds up to 32 priced rows per sweep for at
most ten sweeps. Acceptance rechecks the actual Gram, physical gates and
equatorial material bound. The other angular and radial control values also
enter the physical evaluation.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -u scripts/2026-12-02-2f975-fixed-enriched-green.py \
  R435/positions/contact256.npz R435/positions/waist-design.npz \
  proj256 local54 green512-6 --steps 6
```

| Step | Grid 1 (ppm) | Grid 2 | Grid 3 | Grid 4 | Grid 5 | Grid 6 | Absolute material bound | Coefficient SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| 0 | 37.9189084 | 38.8246514 | 37.9508031 | 38.6568914 | 38.6277261 | 38.6653721 | 0.1960081880 | `626633950cd47f4eb67dcac3579291ced0c754f07cf61ebea33a2df4ee657a25` |
| 1 | 37.7416216 | 38.1983043 | 37.7383390 | 38.3561651 | 38.2292552 | 38.3645283 | 0.1960088409 | `5bfb0ff7fee6ff3d61fadc1185a76a84b629f66d36c473e645564089f409f7e6` |
| 2 | 37.6472346 | 38.1342680 | 37.6854399 | 38.2955892 | 38.0590885 | 38.2240855 | 0.1960089034 | `3a67dc3788b95c305fef0703d15a5f24a72029e3172b559132476be3f85e1142` |
| 3 | 37.6059753 | 38.0787565 | 37.6693501 | 38.2468193 | 38.0107072 | 38.1674865 | 0.1960089047 | `3a405634ca418320607e519959c35cf8e796969427d6ffc3f0bbc322bbc30c18` |
| 4 | 37.5830720 | 38.0291238 | 37.6003874 | 38.2030335 | 37.9121236 | 38.1254271 | 0.1960089279 | `03e2042647c602e6b34340b57d6e988d2684f05b1b753dfcc20bc6f6bbd196f3` |
| 5 | 37.5363492 | 37.9697733 | 37.5502934 | 38.1496825 | 37.8686133 | 38.0822906 | 0.1960089373 | `64bf43f3822149ef0cbecbcf537acebae475428cf1fd0de6eacf9dd45516bffd` |
| 6 | 37.5360749 | 37.9508416 | 37.5348802 | 38.1329488 | 37.8553055 | 38.0688822 | 0.1960089291 | `e7439399692cfd0c1e889647db0764c3d881a7010143736f385fc18682000165` |

The first accepted field has new angular control magnitude 9.15757279e-11
and radial residual 1.65445772e-07. At step six these values
are 1.1754615e-10 and 3.40385281e-07. The angular statistic
is the largest absolute control in orders 92 through 97. The radial statistic is
the maximum component of the coefficient increment remaining after projection
onto the exact coarse-knot-insertion column space (floating-point QR). The second
statistic is a numerical diagnostic. It does not change the metric or geometry.

The sixth archive SHA-256 is `c4906ff71724bdf2c761c86668de4f2d703148f8a36b5e6f1848f708b3197ef8`. The producer SHA-256 is
`67dec4599169ed9c4738ec4d3c4b98e41373539e1f21a8ea12b6972b11584007`, full stdout
`a4761bacd53e631eee79f1997e553267ae0f778e24dead65b47b26657e5718a0`. The first accepted field was also
produced before a memory-allocation fix with identical coefficient SHA-256.
The recorded six-step run used the fixed producer throughout, with a 580000 KiB
virtual memory cap and 293804 KiB peak RSS. The largest sampled absolute
curvature at step six is 2.615847114.
The original fixed marked regions live in the closed family. Their whole geometry
and the new active field's whole reach, size, image separation and full Gram
defect are separate from these grid observations.
