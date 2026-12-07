# Complete actual cap prices at two lower exterior cuts

At the same R556 four-mode physical zero and its true R561 labels, the full R557 cap errors have the following directed bounds. The definition is the whole two-halfweight compression in [the wider-collar proof](2026-12-07-e68bc6c3-R557-wider-positive-langer.md). Both genuine raw caps and the designed-grip caps are included. The northern adjoint has the same norm.

| Exterior cut J | South, complete graph | North, complete graph |
|---:|---:|---:|
| 65536 | <2.011519392 | <733.667097067 |
| 131072 | <.954851619 | <156.270440233 |

For the unequal rectangle with H=1125899906842624, use the definition and complete termwise factorization in [the mixed-graph proof](2026-12-07-e68bc6c3-R557-mixed-actual-cap-blocks.md). The upper bounds apply in both directions.

| Lower cut L | South, complete mixed block | North, complete mixed block |
|---:|---:|---:|
| 65536 | <.015324260263 | <.505141544849 |
| 131072 | <.010587338892 | <.234807467724 |

These are new parameter evaluations of the already proved whole operators. No finite internal Sturm or angular complement is removed. The larger northern diagonal price is retained: at J=131072 its separate radial term is <155.126417178, its full positive-form, exact-moment and angular-kernel sum is <1.038035483, and the remaining complete angular principal term is <.105987573. At J=65536 the minimizing radial estimate uses the first-derivative column; at J=131072 it uses the second-derivative column. The minimum is taken between proved bounds, not between sampled physical solutions.

## Why the lower cuts are covered

The exterior Fourier leakage inequalities used in the cited proofs hold for every positive integer J. Their internal Sturm split still runs through the same orders 65536, 131072, 262144, 524288, 1048576, 2097152, 4194304 and 16777216. The condition lambda*A>=2 concerns that internal order, not the exterior Fourier cut. Thus the pre-existing internal monotonicity guards remain satisfied even at the two new exterior cuts. Every wider physical collar has its own previously enclosed potential and adverse Robin constant; the old and wider bounds are minimized only after their respective complete comparisons.

The positive form, exact moment, all four angular-kernel blocks, full radial impedance error, conformal remainder, bounded angular potential and exact gamma correction are all retained. The unequal rectangles use true two-column products for the first four terms and the complete bilinear dyadic kernel estimate for the conformal term. No geometric mean of arbitrary operator norm bounds is used.

The common price routine now accepts an optional array Js; the default array and all inequalities are unchanged. The wider-collar wrapper passes this option without changing its physical oracle. [The short runner](2026-12-07-e68bc6c3-R557-two-lower-cap-cuts.mjs) calls both complete routines with the two displayed cuts.

## Inputs and execution

The two existing short inputs are the R557 nonlinear whole-first receipt and the R556 current-two-turns receipt. The physical state is 27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203. The calculation ran in directed Q160 V8 arithmetic on 2026-12-07 at 14:53–14:54 UTC; it did not regenerate the immutable physical field, any prior solve, or any old successful proof run. The SHA256 of the complete single-line JSON output, including its final LF, is abf6ba8097741388d3fc0fe941e8db9b667558d80e31e5b209bf235f1603fe38. The runner regenerates that output from the named existing inputs; the output itself is not stored in the repository.

These graph prices supply the new five-band physical matching calculation. They do not by themselves invert the remaining finite boundary or solve the full nonlinear Gauss equation.
